#!/usr/bin/env python3
"""Zero-dependency SVG safety & text-overflow layout linter for Dev Factory.

Detects:
- Malformed SVG XML or embedded <script> / javascript: handlers.
- Text elements overflowing their enclosing <rect> container or SVG viewBox.

Standard library only (Python 3.9+).
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple


CSS_RULE_RE = re.compile(r"\.([A-Za-z0-9_-]+)\s*\{([^}]*)\}")
FONT_SIZE_RE = re.compile(r"font-size\s*:\s*([0-9.]+)")
FONT_WEIGHT_RE = re.compile(r"font-weight\s*:\s*([0-9]+|bold)", re.IGNORECASE)
FONT_FAMILY_RE = re.compile(r"font-family\s*:\s*([^;]+)", re.IGNORECASE)


@dataclass(frozen=True)
class RectBox:
    x: float
    y: float
    width: float
    height: float
    css_class: str

    @property
    def right(self) -> float:
        return self.x + self.width

    @property
    def bottom(self) -> float:
        return self.y + self.height

    @property
    def area(self) -> float:
        return self.width * self.height


@dataclass(frozen=True)
class Finding:
    file: str
    code: str
    message: str


def _local_tag(tag: str) -> str:
    if "}" in tag:
        return tag.split("}", 1)[1]
    return tag


def _parse_float(value: Optional[str]) -> Optional[float]:
    if value is None:
        return None
    cleaned = value.strip().removesuffix("px")
    try:
        return float(cleaned)
    except ValueError:
        return None


def _parse_css_classes(root: ET.Element) -> Dict[str, Dict[str, object]]:
    styles: Dict[str, Dict[str, object]] = {}
    for elem in root.iter():
        if _local_tag(elem.tag) != "style":
            continue
        css_text = "".join(elem.itertext())
        for class_name, body in CSS_RULE_RE.findall(css_text):
            info: Dict[str, object] = styles.setdefault(class_name, {})
            fs = FONT_SIZE_RE.search(body)
            if fs:
                info["font_size"] = float(fs.group(1))
            fw = FONT_WEIGHT_RE.search(body)
            if fw:
                raw_fw = fw.group(1).lower()
                info["bold"] = raw_fw == "bold" or (raw_fw.isdigit() and int(raw_fw) >= 600)
            ff = FONT_FAMILY_RE.search(body)
            if ff:
                fam = ff.group(1).lower()
                info["monospace"] = any(
                    tok in fam for tok in ("mono", "menlo", "consolas", "courier", "sfmono")
                )
    return styles


def estimate_text_width(text: str, font_size: float, bold: bool = False, monospace: bool = False) -> float:
    """Conservatively estimate rendered SVG text width in pixels."""
    if not text:
        return 0.0
    if monospace:
        factor = 0.62 if bold else 0.60
        return len(text) * font_size * factor

    total_em = 0.0
    for ch in text:
        if ch in "ilIjtf1.,:;|!' ":
            total_em += 0.34
        elif ch in "-/()[]{}r":
            total_em += 0.41
        elif ch in "WMmw@%&":
            total_em += 0.82
        elif ch.isupper():
            total_em += 0.68
        else:
            total_em += 0.56
    if bold:
        total_em *= 1.06
    return total_em * font_size


def _canvas_size(root: ET.Element) -> Tuple[Optional[float], Optional[float]]:
    view_box = root.attrib.get("viewBox")
    if view_box:
        parts = re.split(r"[\s,]+", view_box.strip())
        if len(parts) == 4:
            w = _parse_float(parts[2])
            h = _parse_float(parts[3])
            if w and h:
                return w, h
    return _parse_float(root.attrib.get("width")), _parse_float(root.attrib.get("height"))


def audit_svg_content(content: str, label: str, min_padding: float = 4.0) -> List[Finding]:
    findings: List[Finding] = []
    lowered = content.lower()
    if "<script" in lowered or "javascript:" in lowered:
        findings.append(
            Finding(
                file=label,
                code="SVG_UNSAFE_SCRIPT",
                message="Embedded <script> or javascript: handler found in SVG.",
            )
        )

    try:
        root = ET.fromstring(content)
    except ET.ParseError as exc:
        findings.append(Finding(file=label, code="SVG_INVALID_XML", message=f"Malformed XML: {exc}"))
        return findings

    canvas_w, canvas_h = _canvas_size(root)
    css_classes = _parse_css_classes(root)

    rects: List[RectBox] = []
    for elem in root.iter():
        if _local_tag(elem.tag) != "rect":
            continue
        x = _parse_float(elem.attrib.get("x")) or 0.0
        y = _parse_float(elem.attrib.get("y")) or 0.0
        w = _parse_float(elem.attrib.get("width"))
        h = _parse_float(elem.attrib.get("height"))
        if w is None or h is None or w <= 0 or h <= 0:
            continue
        # Ignore full-canvas background or outer frame rects when matching inner cards
        if canvas_w and canvas_h and w >= canvas_w * 0.90 and h >= canvas_h * 0.90:
            continue
        rects.append(RectBox(x=x, y=y, width=w, height=h, css_class=elem.attrib.get("class", "")))

    for elem in root.iter():
        if _local_tag(elem.tag) != "text":
            continue
        text = " ".join("".join(elem.itertext()).split())
        if not text:
            continue
        tx = _parse_float(elem.attrib.get("x"))
        ty = _parse_float(elem.attrib.get("y"))
        if tx is None or ty is None:
            continue

        cls = elem.attrib.get("class", "").strip()
        cls_style = css_classes.get(cls, {})
        font_size = _parse_float(elem.attrib.get("font-size")) or float(cls_style.get("font_size", 12.0))
        bold = bool(cls_style.get("bold", False))
        if elem.attrib.get("font-weight", "").lower() in ("bold", "700", "800", "900"):
            bold = True
        monospace = bool(cls_style.get("monospace", False))
        if "mono" in elem.attrib.get("font-family", "").lower():
            monospace = True

        est_w = estimate_text_width(text, font_size=font_size, bold=bold, monospace=monospace)
        anchor = elem.attrib.get("text-anchor", "start").strip().lower()
        if anchor == "middle":
            start_x = tx - est_w / 2.0
            end_x = tx + est_w / 2.0
        elif anchor == "end":
            start_x = tx - est_w
            end_x = tx
        else:
            start_x = tx
            end_x = tx + est_w

        if canvas_w and (end_x > canvas_w - min_padding or start_x < 0):
            findings.append(
                Finding(
                    file=label,
                    code="SVG_CANVAS_OVERFLOW",
                    message=(
                        f"Text '{text[:45]}' (est. x={start_x:.1f}..{end_x:.1f}) overflows "
                        f"SVG canvas width {canvas_w:.0f}."
                    ),
                )
            )

        # Find smallest enclosing container rect around the text anchor point
        probe_y = ty - font_size * 0.35
        enclosing = [
            r for r in rects
            if r.x <= tx <= r.right and r.y <= probe_y <= r.bottom
        ]
        if enclosing:
            container = min(enclosing, key=lambda r: r.area)
            effective_padding = 2.0 if container.height <= 24.0 else min_padding
            if end_x > container.right - effective_padding:
                overflow_px = end_x - (container.right - effective_padding)
                findings.append(
                    Finding(
                        file=label,
                        code="SVG_CONTAINER_OVERFLOW",
                        message=(
                            f"Text '{text[:50]}' (est. end x={end_x:.1f}) overflows container "
                            f"rect(x={container.x:.0f}, w={container.width:.0f}, right={container.right:.0f}) "
                            f"by ~{overflow_px:.1f}px."
                        ),
                    )
                )

    return findings


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate SVG safety and detect text overflow outside containers or canvas."
    )
    parser.add_argument("files", nargs="+", help="SVG files to lint.")
    parser.add_argument(
        "--min-padding",
        type=float,
        default=4.0,
        help="Minimum right-edge safety padding in pixels inside containers (default: 4.0).",
    )
    parser.add_argument("--json", action="store_true", help="Output findings as JSON.")
    args = parser.parse_args(argv)

    all_findings: List[Finding] = []
    for raw_path in args.files:
        path = pathlib.Path(raw_path)
        if not path.is_file():
            all_findings.append(Finding(file=raw_path, code="SVG_NOT_FOUND", message="File does not exist."))
            continue
        content = path.read_text(encoding="utf-8")
        all_findings.extend(audit_svg_content(content, label=raw_path, min_padding=args.min_padding))

    if args.json:
        print(
            json.dumps(
                {
                    "status": "PASS" if not all_findings else "FAIL",
                    "files": args.files,
                    "findings": [f.__dict__ for f in all_findings],
                },
                indent=2,
            )
        )
    else:
        if not all_findings:
            print(f"SVG layout lint PASS ({len(args.files)} file(s), 0 findings).")
        else:
            print(f"SVG layout lint FAIL ({len(all_findings)} finding(s)):")
            for f in all_findings:
                print(f"  - {f.file} [{f.code}] {f.message}")

    return 0 if not all_findings else 1


if __name__ == "__main__":
    sys.exit(main())
