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
TRANSLATE_RE = re.compile(
    r"translate\(\s*([+-]?(?:\d+\.?\d*|\.\d+))(?:\s*[\s,]\s*([+-]?(?:\d+\.?\d*|\.\d+)))?\s*\)"
)
EVENT_ATTR_RE = re.compile(r"^on[a-z]+$", re.IGNORECASE)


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


def _parse_translate(transform: Optional[str]) -> Tuple[float, float]:
    if not transform:
        return 0.0, 0.0
    dx_total = 0.0
    dy_total = 0.0
    for match in TRANSLATE_RE.finditer(transform):
        dx_total += float(match.group(1))
        if match.group(2) is not None:
            dy_total += float(match.group(2))
    return dx_total, dy_total


def _collect_geometry_and_xss(
    elem: ET.Element,
    label: str,
    offset_x: float,
    offset_y: float,
    canvas_w: Optional[float],
    canvas_h: Optional[float],
    rects: List[RectBox],
    texts: List[Tuple[ET.Element, float, float]],
    findings: List[Finding],
    seen_xss: set[str],
) -> None:
    tag = _local_tag(elem.tag)
    for attr_name, attr_val in elem.attrib.items():
        local_attr = _local_tag(attr_name)
        if EVENT_ATTR_RE.match(local_attr):
            key = f"event:{tag}:{local_attr.lower()}"
            if key not in seen_xss:
                seen_xss.add(key)
                findings.append(
                    Finding(
                        file=label,
                        code="SVG_UNSAFE_XSS",
                        message=f"Inline SVG event handler '{local_attr}=' found on <{tag}>.",
                    )
                )
        if "data:text/html" in attr_val.lower() and "data:text/html" not in seen_xss:
            seen_xss.add("data:text/html")
            findings.append(
                Finding(
                    file=label,
                    code="SVG_UNSAFE_XSS",
                    message=f"Unsafe 'data:text/html' URI found in '{local_attr}' on <{tag}>.",
                )
            )

    dx, dy = _parse_translate(elem.attrib.get("transform"))
    cur_x = offset_x + dx
    cur_y = offset_y + dy

    if tag == "rect":
        rx = (_parse_float(elem.attrib.get("x")) or 0.0) + cur_x
        ry = (_parse_float(elem.attrib.get("y")) or 0.0) + cur_y
        rw = _parse_float(elem.attrib.get("width"))
        rh = _parse_float(elem.attrib.get("height"))
        if rw is not None and rh is not None and rw > 0 and rh > 0:
            if not (canvas_w and canvas_h and rw >= canvas_w * 0.90 and rh >= canvas_h * 0.90):
                rects.append(
                    RectBox(x=rx, y=ry, width=rw, height=rh, css_class=elem.attrib.get("class", ""))
                )
    elif tag == "text":
        texts.append((elem, cur_x, cur_y))

    for child in elem:
        _collect_geometry_and_xss(
            child,
            label,
            cur_x,
            cur_y,
            canvas_w,
            canvas_h,
            rects,
            texts,
            findings,
            seen_xss,
        )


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
    seen_xss: set[str] = set()
    lowered = content.lower()
    if "<script" in lowered or "javascript:" in lowered:
        findings.append(
            Finding(
                file=label,
                code="SVG_UNSAFE_SCRIPT",
                message="Embedded <script> or javascript: handler found in SVG.",
            )
        )
    if "data:text/html" in lowered:
        seen_xss.add("data:text/html")
        findings.append(
            Finding(
                file=label,
                code="SVG_UNSAFE_XSS",
                message="Unsafe 'data:text/html' payload found in SVG.",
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
    texts: List[Tuple[ET.Element, float, float]] = []
    _collect_geometry_and_xss(root, label, 0.0, 0.0, canvas_w, canvas_h, rects, texts, findings, seen_xss)

    for elem, off_x, off_y in texts:
        text = " ".join("".join(elem.itertext()).split())
        if not text:
            continue
        raw_x = _parse_float(elem.attrib.get("x"))
        raw_y = _parse_float(elem.attrib.get("y"))
        if raw_x is None or raw_y is None:
            continue
        tx = raw_x + off_x
        ty = raw_y + off_y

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

        dominant = elem.attrib.get("dominant-baseline", "").strip().lower()
        if dominant in ("middle", "central"):
            text_top = ty - font_size * 0.50
            text_bottom = ty + font_size * 0.50
            probe_y = ty
        elif dominant in ("hanging", "text-before-edge"):
            text_top = ty
            text_bottom = ty + font_size
            probe_y = ty + font_size * 0.50
        else:
            text_top = ty - font_size * 0.85
            text_bottom = ty + font_size * 0.25
            probe_y = ty - font_size * 0.35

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
        if canvas_h and (text_top < 0 or text_bottom > canvas_h):
            findings.append(
                Finding(
                    file=label,
                    code="SVG_CANVAS_OVERFLOW",
                    message=(
                        f"Text '{text[:45]}' (est. y={text_top:.1f}..{text_bottom:.1f}) overflows "
                        f"SVG canvas height {canvas_h:.0f}."
                    ),
                )
            )

        # Find smallest enclosing container rect around the text anchor point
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
            if start_x < container.x + effective_padding:
                overflow_px = (container.x + effective_padding) - start_x
                findings.append(
                    Finding(
                        file=label,
                        code="SVG_CONTAINER_LEFT_OVERFLOW",
                        message=(
                            f"Text '{text[:50]}' (est. start x={start_x:.1f}) overflows left edge of container "
                            f"rect(x={container.x:.0f}, w={container.width:.0f}) by ~{overflow_px:.1f}px."
                        ),
                    )
                )
            if text_top < container.y - 1.0 or text_bottom > container.bottom + 1.0:
                findings.append(
                    Finding(
                        file=label,
                        code="SVG_CONTAINER_VERTICAL_OVERFLOW",
                        message=(
                            f"Text '{text[:50]}' (est. y={text_top:.1f}..{text_bottom:.1f}) overflows vertical bounds "
                            f"of container rect(y={container.y:.0f}, h={container.height:.0f}, bottom={container.bottom:.0f})."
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
