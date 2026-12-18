#!/usr/bin/env python3
"""Dev Factory Automated Humanizer Linter (Python 3 stdlib only).

Deterministically catches common AI-generated writing clichés (inspired by
blader/humanizer and Wikipedia: Signs of AI writing) in English and Brazilian
Portuguese user-facing documentation: READMEs, BACKLOG.md, PR bodies, and
release notes.

Checks:
- H1: Banned AI vocabulary & significance inflation (EN + PT-BR).
- H2: Artificial contrast clichés ("not just X, but Y", "não apenas X, mas Y").
- H3: Excessive em-dash (`—`) usage per line or per document.
- H4: Mechanical bold-lead-in list spam (`- **Label:** ...` repeated consecutively).
- H5: Decorative emoji spam in headings or lines.

Ignores fenced code blocks, inline code spans, and markdown link/URL targets.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from dataclasses import asdict, dataclass

INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
MD_LINK_TARGET_RE = re.compile(r"\]\([^)\n]+\)")
URL_RE = re.compile(r"https?://\S+")
BOLD_LEAD_LIST_RE = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+\*\*[^*\n]{2,80}:\*\*")
EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F64F"
    "\U0001F680-\U0001F6FF"
    "\U0001F900-\U0001FAFF"
    "\u2600-\u27BF"
    "]"
)

BANNED_PHRASE_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    # English AI vocabulary & significance inflation
    ("delve into", re.compile(r"\bdelve\s+into\b", re.IGNORECASE)),
    ("in today's fast-paced world", re.compile(r"\bin\s+today'?s\s+(?:fast-paced|digital|modern)\s+world\b", re.IGNORECASE)),
    ("at its core", re.compile(r"\bat\s+its\s+core\b", re.IGNORECASE)),
    ("testament to", re.compile(r"\b(?:serves?\s+as\s+a|stands?\s+as\s+a|is\s+a)\s+testament\s+to\b", re.IGNORECASE)),
    ("underscores importance", re.compile(r"\bunderscores?\s+(?:its|the)\s+importance\b", re.IGNORECASE)),
    ("pivotal/vital/crucial role", re.compile(r"\bplays?\s+a\s+(?:pivotal|vital|crucial)\s+role\b", re.IGNORECASE)),
    ("setting the stage for", re.compile(r"\bsetting\s+the\s+stage\s+for\b", re.IGNORECASE)),
    ("unlock the power", re.compile(r"\bunlock\s+the\s+(?:full\s+)?power\b", re.IGNORECASE)),
    ("game-changer", re.compile(r"\bgame[-\s]changer\b", re.IGNORECASE)),
    ("revolutionize", re.compile(r"\brevolutioniz(?:e|es|ing|ed)\b", re.IGNORECASE)),
    ("cutting-edge", re.compile(r"\bcutting[-\s]edge\b", re.IGNORECASE)),
    ("seamless(ly)", re.compile(r"\bseamless(?:ly)?\b", re.IGNORECASE)),
    ("effortless(ly)", re.compile(r"\beffortless(?:ly)?\b", re.IGNORECASE)),
    ("firmly in the hands of", re.compile(r"\bfirmly\s+in\s+the\s+hands\s+of\b", re.IGNORECASE)),
    ("unparalleled", re.compile(r"\bunparalleled\b", re.IGNORECASE)),
    ("transformative", re.compile(r"\btransformative\b", re.IGNORECASE)),
    ("tapestry", re.compile(r"\btapestry\b", re.IGNORECASE)),
    ("ever-evolving", re.compile(r"\bever[-\s]evolving\b", re.IGNORECASE)),
    ("it is worth noting", re.compile(r"\bit(?:'s|\s+is)\s+worth\s+noting\b", re.IGNORECASE)),
    ("it is important to remember", re.compile(r"\bit(?:'s|\s+is)\s+important\s+to\s+(?:remember|note)\b", re.IGNORECASE)),
    ("let's dive in", re.compile(r"\blet'?s\s+dive\s+in\b", re.IGNORECASE)),
    ("elevate/empower/leverage cliché", re.compile(r"\b(?:elevate|empower|empowers|empowering|leverage)\s+(?:your|users|teams|the\s+power)\b", re.IGNORECASE)),
    ("robust and scalable", re.compile(r"\brobust\s+and\s+scalable\b", re.IGNORECASE)),
    ("fast, scalable, and intuitive", re.compile(r"\bfast,\s+scalable,\s+and\s+intuitive\b", re.IGNORECASE)),
    ("more than just a", re.compile(r"\bmore\s+than\s+just\s+a\b", re.IGNORECASE)),
    # Brazilian Portuguese AI vocabulary & significance inflation
    ("no mundo acelerado de hoje", re.compile(r"\bno\s+mundo\s+(?:acelerado|digital)\s+de\s+hoje\b", re.IGNORECASE)),
    ("em sua essência", re.compile(r"\bem\s+sua\s+ess[eê]ncia\b", re.IGNORECASE)),
    ("serve como testemunho", re.compile(r"\bserve\s+como\s+(?:um\s+)?testemunho\b", re.IGNORECASE)),
    ("desbloqueie o poder", re.compile(r"\bdesbloquei[ea]\s+o\s+poder\b", re.IGNORECASE)),
    ("revolucione", re.compile(r"\brevolucion(?:e|a|ar|ando)\b", re.IGNORECASE)),
    ("divisor de águas", re.compile(r"\bdivisor\s+de\s+[aá]guas\b", re.IGNORECASE)),
    ("vale ressaltar que", re.compile(r"\bvale\s+ressaltar\s+que\b", re.IGNORECASE)),
    ("é importante lembrar que", re.compile(r"\b[eé]\s+importante\s+(?:lembrar|notar)\s+que\b", re.IGNORECASE)),
    ("vamos mergulhar", re.compile(r"\b(?:vamos\s+mergulhar|mergulhe\s+em)\b", re.IGNORECASE)),
    ("eleve o nível", re.compile(r"\belev(?:e|a|ar)\s+o\s+n[ií]vel\b", re.IGNORECASE)),
    ("potencialize", re.compile(r"\bpotencializ(?:e|a|ar)\b", re.IGNORECASE)),
    ("robusto e escalável", re.compile(r"\brobusto\s+e\s+escal[aá]vel\b", re.IGNORECASE)),
    ("mais do que apenas", re.compile(r"\bmais\s+do\s+que\s+apenas\s+um[a]?\b", re.IGNORECASE)),
)

CONTRAST_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "Artificial contrast (not just X, but Y)",
        re.compile(r"\bnot\s+(?:just|only|merely)\b[^.!?\n]{1,80}\bbut\s+(?:also\s+)?\b", re.IGNORECASE),
    ),
    (
        "Artificial contrast (it's not about X; it's about Y)",
        re.compile(r"\bit(?:'s|\s+is)\s+not\s+about\b[^.!?\n]{1,60}[;,]?\s*it(?:'s|\s+is)\s+about\b", re.IGNORECASE),
    ),
    (
        "Artificial contrast PT-BR (não apenas X, mas Y)",
        re.compile(r"\bn[aã]o\s+(?:[eé]\s+)?(?:apenas|s[oó]|somente)\b[^.!?\n]{1,80}\bmas\s+(?:tamb[eé]m\s+)?\b", re.IGNORECASE),
    ),
)


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    rule: str
    message: str


def strip_non_prose(line: str) -> str:
    """Remove inline code spans, markdown link destinations, and raw URLs before scanning prose."""
    cleaned = INLINE_CODE_RE.sub(" ", line)
    cleaned = MD_LINK_TARGET_RE.sub("]()", cleaned)
    cleaned = URL_RE.sub(" ", cleaned)
    return cleaned


def lint_text(
    text: str,
    filename: str = "<stdin>",
    *,
    max_bold_list_run: int = 3,
    max_em_dashes_per_line: int = 1,
    max_em_dashes_per_doc: int = 3,
) -> list[Finding]:
    """Scan markdown/text content and return deterministic AI-writing findings."""
    findings: list[Finding] = []
    in_fence = False
    fence_char = ""
    ignore_block = False

    bold_list_run = 0
    bold_run_start_line = 0
    em_dash_lines: list[int] = []

    lines = text.splitlines()
    for line_no, raw_line in enumerate(lines, start=1):
        stripped = raw_line.strip()

        if "humanizer-lint: ignore-block-start" in stripped:
            ignore_block = True
            continue
        if "humanizer-lint: ignore-block-end" in stripped:
            ignore_block = False
            continue
        if ignore_block or "humanizer-lint: disable-line" in stripped:
            bold_list_run = 0
            continue

        # Track fenced code blocks (``` or ~~~)
        if not in_fence and (stripped.startswith("```") or stripped.startswith("~~~")):
            in_fence = True
            fence_char = stripped[:3]
            bold_list_run = 0
            continue
        if in_fence:
            if stripped.startswith(fence_char):
                in_fence = False
                fence_char = ""
            continue

        # Track consecutive mechanical bold-lead-in list items (`- **Label:** ...`)
        if BOLD_LEAD_LIST_RE.match(raw_line):
            if bold_list_run == 0:
                bold_run_start_line = line_no
            bold_list_run += 1
            if bold_list_run == max_bold_list_run + 1:
                findings.append(
                    Finding(
                        file=filename,
                        line=bold_run_start_line,
                        rule="H4",
                        message=(
                            f"Mechanical bold-lead list run ({bold_list_run}+ consecutive '- **Label:**' items). "
                            "Use a compact table, short prose, or plain bullets instead."
                        ),
                    )
                )
        elif stripped == "" or stripped.startswith("#") or stripped.startswith("|") or stripped.startswith(">"):
            bold_list_run = 0
        elif re.match(r"^\s*(?:[-*+]|\d+\.)\s+", raw_line):
            bold_list_run = 0

        # Skip markdown table separator rows and pure HTML comments
        if re.match(r"^\|?[\s:|-]+\|?$", stripped) or stripped.startswith("<!--"):
            continue

        prose = strip_non_prose(raw_line)

        # H1: Banned AI vocabulary & significance inflation
        for label, pattern in BANNED_PHRASE_PATTERNS:
            if pattern.search(prose):
                findings.append(
                    Finding(
                        file=filename,
                        line=line_no,
                        rule="H1",
                        message=f"AI cliché or inflated phrasing detected ({label}). Replace with concrete, direct wording.",
                    )
                )

        # H2: Artificial contrasts
        for label, pattern in CONTRAST_PATTERNS:
            if pattern.search(prose):
                findings.append(
                    Finding(
                        file=filename,
                        line=line_no,
                        rule="H2",
                        message=f"{label}. State directly what it does without contrastive filler.",
                    )
                )

        # H3: Em-dash overuse (ignore standalone table cell placeholder `—`)
        prose_without_table_dash = re.sub(r"\|\s*—\s*(?=\|)", "| ", prose)
        em_count = prose_without_table_dash.count("—")
        if em_count > 0:
            em_dash_lines.extend([line_no] * em_count)
            if em_count > max_em_dashes_per_line:
                findings.append(
                    Finding(
                        file=filename,
                        line=line_no,
                        rule="H3",
                        message=f"Too many em-dashes ({em_count}) on one line. Split sentences or use colons/parentheses.",
                    )
                )

        # H5: Decorative emoji spam
        emoji_count = len(EMOJI_RE.findall(prose))
        if emoji_count >= 3:
            findings.append(
                Finding(
                    file=filename,
                    line=line_no,
                    rule="H5",
                    message=f"Excessive emojis on one line ({emoji_count}). Keep formatting clean and restrained.",
                )
            )

    if len(em_dash_lines) > max_em_dashes_per_doc:
        findings.append(
            Finding(
                file=filename,
                line=em_dash_lines[max_em_dashes_per_doc],
                rule="H3",
                message=(
                    f"Em-dash overuse across document ({len(em_dash_lines)} found; max {max_em_dashes_per_doc}). "
                    "Replace em-dashes with periods, colons, or parentheses."
                ),
            )
        )

    return findings


def lint_path(
    target: pathlib.Path,
    *,
    max_bold_list_run: int = 3,
    max_em_dashes_per_line: int = 1,
    max_em_dashes_per_doc: int = 3,
) -> list[Finding]:
    """Lint a single file or recursively lint .md/.txt files in a directory."""
    if target.is_file():
        return lint_text(
            target.read_text(encoding="utf-8"),
            filename=str(target),
            max_bold_list_run=max_bold_list_run,
            max_em_dashes_per_line=max_em_dashes_per_line,
            max_em_dashes_per_doc=max_em_dashes_per_doc,
        )
    if target.is_dir():
        all_findings: list[Finding] = []
        for child in sorted(target.rglob("*")):
            if child.is_file() and child.suffix.lower() in {".md", ".txt"}:
                all_findings.extend(
                    lint_text(
                        child.read_text(encoding="utf-8"),
                        filename=str(child),
                        max_bold_list_run=max_bold_list_run,
                        max_em_dashes_per_line=max_em_dashes_per_line,
                        max_em_dashes_per_doc=max_em_dashes_per_doc,
                    )
                )
        return all_findings
    raise FileNotFoundError(f"Path not found: {target}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Deterministic AI-writing cliché linter (Dev Factory Humanizer Gate)."
    )
    parser.add_argument("paths", nargs="+", help="Markdown/text files or directories to lint.")
    parser.add_argument(
        "--max-bold-list-run",
        type=int,
        default=3,
        help="Max consecutive '- **Label:**' items allowed (default: 3).",
    )
    parser.add_argument(
        "--max-em-dashes",
        type=int,
        default=3,
        help="Max prose em-dashes (`—`) allowed per document (default: 3).",
    )
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    all_findings: list[Finding] = []
    try:
        for raw_path in args.paths:
            all_findings.extend(
                lint_path(
                    pathlib.Path(raw_path),
                    max_bold_list_run=args.max_bold_list_run,
                    max_em_dashes_per_doc=args.max_em_dashes,
                )
            )
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(
            json.dumps(
                {
                    "status": "pass" if not all_findings else "fail",
                    "count": len(all_findings),
                    "findings": [asdict(item) for item in all_findings],
                },
                indent=2,
            )
        )
    else:
        if not all_findings:
            print(f"Humanizer lint PASS ({len(args.paths)} target(s), 0 findings).")
        else:
            print(f"Humanizer lint FAIL ({len(all_findings)} finding(s)):")
            for item in all_findings:
                print(f"  - {item.file}:{item.line} [{item.rule}] {item.message}")

    return 0 if not all_findings else 1


if __name__ == "__main__":
    raise SystemExit(main())
