#!/usr/bin/env python3
"""Dev Factory Bilingual Release Notes & Changelog Helper (Python 3 stdlib only).

Supports DF-016 (Release Manager Specialist, Mirrored Bilingual Changelogs & Automated Releases):
- `verify`: Deterministically verifies:
  1. Valid Semantic Version (`MAJOR.MINOR.PATCH`) resolved from `--version`, `plugin.json`,
     `package.json`, `pyproject.toml`, `Cargo.toml`, or `VERSION`.
  2. `CHANGELOG.md` (English) and `CHANGELOG.pt-BR.md` (Portuguese) both exist and declare
     bilingual cross-links (`[English](./CHANGELOG.md) | [Português](./CHANGELOG.pt-BR.md)`) on line 1.
  3. Ordered release headings (`## [vX.Y.Z] - YYYY-MM-DD`) match 1:1 between `CHANGELOG.md`
     and `CHANGELOG.pt-BR.md`, with the latest release matching `v<active_version>`.
  4. `README.md` and `README.pt-BR.md` showcase the latest `min(top_n, total_releases)` versions.
- `extract`: Extracts the `vX.Y.Z` release notes from `CHANGELOG.md` and `CHANGELOG.pt-BR.md`
  (when present) to assemble a clean bilingual GitHub Release body for `.github/workflows/release.yml`.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$")
RELEASE_HEADING_RE = re.compile(
    r"^##\s+\[v?(\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?)\]\s*-\s*(\d{4}-\d{2}-\d{2})\s*$"
)
BILINGUAL_CROSSLINK_EN = "[English](./CHANGELOG.md)"
BILINGUAL_CROSSLINK_PT = "[Português](./CHANGELOG.pt-BR.md)"


def normalize_version(raw: str) -> str:
    cleaned = raw.strip()
    if cleaned.startswith("v"):
        cleaned = cleaned[1:]
    if not SEMVER_RE.match(cleaned):
        raise ValueError(f"Invalid Semantic Version '{raw}' (expected MAJOR.MINOR.PATCH).")
    return cleaned


def detect_project_version(repo_dir: pathlib.Path) -> str:
    """Resolve active SemVer version from common project manifests."""
    plugin_json = repo_dir / "plugin.json"
    if plugin_json.is_file():
        data = json.loads(plugin_json.read_text(encoding="utf-8"))
        if data.get("version"):
            return normalize_version(str(data["version"]))

    package_json = repo_dir / "package.json"
    if package_json.is_file():
        data = json.loads(package_json.read_text(encoding="utf-8"))
        if data.get("version"):
            return normalize_version(str(data["version"]))

    for toml_name in ("pyproject.toml", "Cargo.toml"):
        toml_path = repo_dir / toml_name
        if toml_path.is_file():
            m = re.search(
                r'^\s*version\s*=\s*["\']([^"\']+)["\']',
                toml_path.read_text(encoding="utf-8"),
                re.MULTILINE,
            )
            if m:
                return normalize_version(m.group(1))

    version_file = repo_dir / "VERSION"
    if version_file.is_file():
        return normalize_version(version_file.read_text(encoding="utf-8").splitlines()[0])

    changelog = repo_dir / "CHANGELOG.md"
    if changelog.is_file():
        entries = parse_changelog_sections(changelog.read_text(encoding="utf-8"))
        if entries:
            return entries[0][0]

    raise RuntimeError("Could not detect project version from plugin.json, package.json, pyproject.toml, Cargo.toml, VERSION, or CHANGELOG.md.")


def parse_changelog_sections(markdown_text: str) -> list[tuple[str, str, str]]:
    """Return ordered list of `(version_without_v, date_str, section_body)`."""
    lines = markdown_text.splitlines()
    headings: list[tuple[int, str, str]] = []
    for idx, line in enumerate(lines):
        m = RELEASE_HEADING_RE.match(line.strip())
        if m:
            headings.append((idx, m.group(1), m.group(2)))

    sections: list[tuple[str, str, str]] = []
    for pos, (start_idx, ver, date_str) in enumerate(headings):
        end_idx = headings[pos + 1][0] if pos + 1 < len(headings) else len(lines)
        body_lines = lines[start_idx + 1 : end_idx]
        while body_lines and body_lines[-1].strip() in ("", "---"):
            body_lines.pop()
        while body_lines and not body_lines[0].strip():
            body_lines.pop(0)
        sections.append((ver, date_str, "\n".join(body_lines).strip()))
    return sections


def verify_release_docs(
    repo_dir: pathlib.Path,
    *,
    expected_version: str | None = None,
    top_n: int = 3,
    require_bilingual: bool = True,
) -> list[str]:
    """Return a list of validation errors (empty list means PASS)."""
    errors: list[str] = []
    try:
        active_ver = normalize_version(expected_version) if expected_version else detect_project_version(repo_dir)
    except Exception as exc:
        return [str(exc)]

    en_path = repo_dir / "CHANGELOG.md"
    pt_path = repo_dir / "CHANGELOG.pt-BR.md"
    if not en_path.is_file():
        errors.append("Missing CHANGELOG.md.")
        return errors

    en_text = en_path.read_text(encoding="utf-8")
    en_sections = parse_changelog_sections(en_text)
    if not en_sections:
        errors.append("CHANGELOG.md contains no valid `## [vX.Y.Z] - YYYY-MM-DD` headings.")
        return errors

    if en_sections[0][0] != active_ver:
        errors.append(
            f"Top release in CHANGELOG.md is v{en_sections[0][0]}, expected active version v{active_ver}."
        )

    for ver, _, body in en_sections:
        if not body:
            errors.append(f"CHANGELOG.md section for v{ver} is empty.")

    if require_bilingual:
        if not pt_path.is_file():
            errors.append("Missing CHANGELOG.pt-BR.md (bilingual release parity required).")
        else:
            en_first = en_text.splitlines()[0] if en_text.splitlines() else ""
            pt_text = pt_path.read_text(encoding="utf-8")
            pt_first = pt_text.splitlines()[0] if pt_text.splitlines() else ""
            for name, first_line in (("CHANGELOG.md", en_first), ("CHANGELOG.pt-BR.md", pt_first)):
                if BILINGUAL_CROSSLINK_EN not in first_line or BILINGUAL_CROSSLINK_PT not in first_line:
                    errors.append(f"{name} missing bilingual cross-links on line 1.")

            pt_sections = parse_changelog_sections(pt_text)
            en_keys = [(v, d) for v, d, _ in en_sections]
            pt_keys = [(v, d) for v, d, _ in pt_sections]
            if en_keys != pt_keys:
                errors.append(
                    f"Version/date parity mismatch between CHANGELOG.md ({en_keys}) and CHANGELOG.pt-BR.md ({pt_keys})."
                )
            for ver, _, body in pt_sections:
                if not body:
                    errors.append(f"CHANGELOG.pt-BR.md section for v{ver} is empty.")

    latest_versions = [ver for ver, _, _ in en_sections[: max(1, top_n)]]
    readme_checks = [("README.md", "./CHANGELOG.md")]
    if require_bilingual:
        readme_checks.append(("README.pt-BR.md", "./CHANGELOG.pt-BR.md"))

    for readme_name, changelog_link in readme_checks:
        readme_path = repo_dir / readme_name
        if not readme_path.is_file():
            errors.append(f"Missing {readme_name}.")
            continue
        r_text = readme_path.read_text(encoding="utf-8")
        if changelog_link not in r_text:
            errors.append(f"{readme_name} does not link to {changelog_link}.")
        for ver in latest_versions:
            if f"v{ver}" not in r_text and ver not in r_text:
                errors.append(
                    f"{readme_name} Recent Releases section is missing latest version v{ver}."
                )

    return errors


def extract_bilingual_release_notes(repo_dir: pathlib.Path, version: str) -> str:
    """Assemble clean English (+ Portuguese if present) release notes for GitHub Releases."""
    target_ver = normalize_version(version)
    en_path = repo_dir / "CHANGELOG.md"
    if not en_path.is_file():
        raise FileNotFoundError("CHANGELOG.md not found.")

    en_map = {v: (d, b) for v, d, b in parse_changelog_sections(en_path.read_text(encoding="utf-8"))}
    if target_ver not in en_map:
        raise ValueError(f"Version v{target_ver} not found in CHANGELOG.md.")

    en_date, en_body = en_map[target_ver]
    pt_path = repo_dir / "CHANGELOG.pt-BR.md"
    if pt_path.is_file():
        pt_map = {v: (d, b) for v, d, b in parse_changelog_sections(pt_path.read_text(encoding="utf-8"))}
        if target_ver in pt_map:
            _, pt_body = pt_map[target_ver]
            return (
                f"## English (`v{target_ver}` - {en_date})\n\n"
                f"{en_body}\n\n"
                f"---\n\n"
                f"## Português - PT-BR (`v{target_ver}` - {en_date})\n\n"
                f"{pt_body}\n"
            )

    return f"## Release `v{target_ver}` ({en_date})\n\n{en_body}\n"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Dev Factory Bilingual Release Notes & Changelog Helper (stdlib only)."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_verify = sub.add_parser("verify", help="Verify SemVer, bilingual changelogs, and README top-N releases.")
    p_verify.add_argument("--repo", default=".", help="Repository directory (default: .).")
    p_verify.add_argument("--version", default=None, help="Explicit expected SemVer version.")
    p_verify.add_argument("--top-n", type=int, default=3, help="Number of latest releases required in READMEs (default: 3).")
    p_verify.add_argument("--single-language", action="store_true", help="Allow English-only CHANGELOG.md.")
    p_verify.add_argument("--json", action="store_true", help="Emit JSON output.")

    p_extract = sub.add_parser("extract", help="Extract release notes for a version (EN + PT-BR when present).")
    p_extract.add_argument("--repo", default=".", help="Repository directory (default: .).")
    p_extract.add_argument("--version", default=None, help="Version to extract (defaults to detected project version).")
    p_extract.add_argument("--output", default=None, help="Write extracted notes to file instead of stdout.")

    p_ver = sub.add_parser("current-version", help="Print the detected project SemVer version.")
    p_ver.add_argument("--repo", default=".", help="Repository directory (default: .).")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    repo_dir = pathlib.Path(args.repo)

    try:
        if args.command == "current-version":
            print(detect_project_version(repo_dir))
            return 0

        if args.command == "verify":
            errors = verify_release_docs(
                repo_dir,
                expected_version=args.version,
                top_n=args.top_n,
                require_bilingual=not args.single_language,
            )
            if args.json:
                print(
                    json.dumps(
                        {
                            "status": "pass" if not errors else "fail",
                            "errors": errors,
                        },
                        indent=2,
                    )
                )
            else:
                if not errors:
                    ver = normalize_version(args.version) if args.version else detect_project_version(repo_dir)
                    print(f"Release verification PASS (active version v{ver}, top {args.top_n} synced).")
                else:
                    print(f"Release verification FAIL ({len(errors)} issue(s)):")
                    for err in errors:
                        print(f"  - {err}")
            return 0 if not errors else 1

        if args.command == "extract":
            ver = normalize_version(args.version) if args.version else detect_project_version(repo_dir)
            notes = extract_bilingual_release_notes(repo_dir, ver)
            if args.output:
                out_path = pathlib.Path(args.output)
                out_path.parent.mkdir(parents=True, exist_ok=True)
                out_path.write_text(notes, encoding="utf-8")
            else:
                sys.stdout.write(notes)
            return 0

    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
