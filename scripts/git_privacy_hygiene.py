#!/usr/bin/env python3
"""Dev Factory Git Privacy & Public-Repository Hygiene Helper (Python 3 stdlib only).

Supports DF-014 (Pre-Publication PII Hygiene & Public-Repo Hardening):
- `audit`: Scans tracked files (and optionally full Git commit history via `--include-history`)
  for local user paths (/Users/<name>, /home/<name>, C:\\Users\\<name>), personal consumer
  email addresses, private LAN IPv4 addresses, and caller-supplied `--redact-term` strings.
- `prune-remotes`: Lists (dry-run) or deletes (`--apply`) remote branches already fully
  merged into `<remote>/<base>`, never touching `main`, `master`, `HEAD`, or the active branch.
- `rewrite-history`: Dry-runs or rewrites (`--apply`) Git commit history across blobs and
  commit messages using byte-length-aware `git fast-export` / `git fast-import` after
  creating and verifying a full `git bundle` backup. Never force-pushes automatically,
  preserving Dev Factory's Human-Only Merge / Human-Only Force-Push rule.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import sys
from dataclasses import asdict, dataclass

TEXT_EXTENSIONS = {
    ".md",
    ".py",
    ".json",
    ".yml",
    ".yaml",
    ".svg",
    ".txt",
    ".toml",
    ".ini",
    ".cfg",
    ".conf",
    ".properties",
    ".sh",
    ".ps1",
    ".html",
    ".css",
    ".js",
    ".ts",
    ".tsx",
    ".jsx",
    ".mjs",
    ".cjs",
    ".sql",
    ".go",
    ".rs",
    ".java",
    ".kt",
    ".rb",
    ".php",
    ".vue",
    ".svelte",
    ".xml",
    ".csv",
    ".tf",
    ".example",
    ".sample",
    "",
}

PROTECTED_BRANCHES = {"main", "master", "HEAD"}

DEFAULT_PRIVACY_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "local_macos_path",
        re.compile(r"/Users/(?!\.\.\.|<|Shared\b)[A-Za-z0-9._-]+"),
    ),
    (
        "local_linux_path",
        re.compile(r"/home/(?!\.\.\.|<|runner\b|ubuntu\b|debian\b|nonroot\b)[A-Za-z0-9._-]+"),
    ),
    (
        "local_windows_path",
        re.compile(
            r"[A-Za-z]:(?:\\\\|\\|/)Users(?:\\\\|\\|/)(?!\.\.\.|<|Public\b|Default\b)[A-Za-z0-9._-]+",
            re.IGNORECASE,
        ),
    ),
    (
        "personal_email",
        re.compile(
            r"\b[A-Za-z0-9._%+-]+@"
            r"(?:gmail\.com|googlemail\.com|hotmail\.com|outlook\.com|live\.com|"
            r"yahoo\.com|icloud\.com|me\.com|proton\.me|protonmail\.com)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "private_lan_ip",
        re.compile(
            r"\b(?:192\.168\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})\b"
        ),
    ),
)

FAST_EXPORT_DATA_HEADER_RE = re.compile(rb"^data (\d+)\n$")


@dataclass(frozen=True)
class PrivacyFinding:
    source: str
    location: str
    rule: str
    match: str


def _run_git(
    repo_dir: pathlib.Path,
    args: list[str],
    *,
    timeout: int = 60,
    input_bytes: bytes | None = None,
) -> subprocess.CompletedProcess[bytes]:
    cmd = ["git", "-C", str(repo_dir), *args]
    return subprocess.run(
        cmd,
        input=input_bytes,
        capture_output=True,
        check=False,
        timeout=timeout,
    )


def _git_text(repo_dir: pathlib.Path, args: list[str], *, timeout: int = 60) -> str:
    proc = _run_git(repo_dir, args, timeout=timeout)
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(err or f"git {' '.join(args)} failed")
    return proc.stdout.decode("utf-8", errors="replace")


def build_patterns(redact_terms: list[str] | None = None) -> list[tuple[str, re.Pattern[str]]]:
    patterns = list(DEFAULT_PRIVACY_PATTERNS)
    for term in redact_terms or []:
        cleaned = term.strip()
        if cleaned:
            patterns.append(
                (f"custom_term:{cleaned}", re.compile(re.escape(cleaned), re.IGNORECASE))
            )
    return patterns


def audit_repository(
    repo_dir: pathlib.Path,
    *,
    include_history: bool = False,
    redact_terms: list[str] | None = None,
) -> list[PrivacyFinding]:
    """Scan tracked working-tree files and optionally full Git commit history."""
    patterns = build_patterns(redact_terms)
    findings: list[PrivacyFinding] = []
    seen: set[tuple[str, str, str, str]] = set()

    def _record(source: str, location: str, rule: str, match: str) -> None:
        key = (source, location, rule, match)
        if key not in seen:
            seen.add(key)
            findings.append(PrivacyFinding(source=source, location=location, rule=rule, match=match))

    tracked = _git_text(
        repo_dir, ["ls-files", "--cached", "--others", "--exclude-standard"]
    ).splitlines()
    for rel_path in sorted(tracked):
        file_path = repo_dir / rel_path
        if not file_path.is_file():
            continue
        if file_path.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        text = file_path.read_text(encoding="utf-8", errors="ignore")
        for line_no, line in enumerate(text.splitlines(), start=1):
            for rule, pat in patterns:
                for m in pat.finditer(line):
                    _record("worktree", f"{rel_path}:{line_no}", rule, m.group(0))

    if include_history:
        log_text = _git_text(
            repo_dir,
            ["log", "--all", "--format=COMMIT_HEADER:%h|%an|%ae|%cn|%ce|%s|%b", "-p", "--no-color"],
            timeout=120,
        )
        cur_commit = "unknown"
        cur_file = "<commit-message>"
        for raw_line in log_text.splitlines():
            if raw_line.startswith("COMMIT_HEADER:"):
                parts = raw_line[len("COMMIT_HEADER:") :].split("|", 6)
                cur_commit = parts[0]
                cur_file = "<commit-message>"
                meta_text = " ".join(parts[1:5]) if len(parts) >= 5 else ""
                msg_text = " ".join(parts[5:]) if len(parts) >= 6 else ""
                for rule, pat in patterns:
                    for m in pat.finditer(meta_text):
                        _record("history", f"commit:{cur_commit}:<author/committer>", rule, m.group(0))
                    for m in pat.finditer(msg_text):
                        _record("history", f"commit:{cur_commit}:{cur_file}", rule, m.group(0))
            elif raw_line.startswith("+++ b/"):
                cur_file = raw_line[6:]
            elif raw_line.startswith("+") and not raw_line.startswith("+++"):
                added_line = raw_line[1:]
                for rule, pat in patterns:
                    for m in pat.finditer(added_line):
                        _record("history", f"commit:{cur_commit}:{cur_file}", rule, m.group(0))

    return findings


def list_merged_remote_branches(
    repo_dir: pathlib.Path,
    *,
    remote: str = "origin",
    base: str = "main",
) -> list[str]:
    """Return remote branch names (without `<remote>/` prefix) already merged into `<remote>/<base>`."""
    current = _git_text(repo_dir, ["branch", "--show-current"]).strip()
    raw = _git_text(repo_dir, ["branch", "-r", "--merged", f"{remote}/{base}"])
    prefix = f"{remote}/"
    candidates: list[str] = []
    for line in raw.splitlines():
        entry = line.strip()
        if not entry or "->" in entry or not entry.startswith(prefix):
            continue
        branch = entry[len(prefix) :]
        if branch in PROTECTED_BRANCHES or branch == base or branch == current:
            continue
        candidates.append(branch)
    return sorted(set(candidates))


def prune_merged_remote_branches(
    repo_dir: pathlib.Path,
    *,
    remote: str = "origin",
    base: str = "main",
    apply: bool = False,
) -> dict[str, object]:
    """Dry-run or delete remote branches already merged into `<remote>/<base>`."""
    candidates = list_merged_remote_branches(repo_dir, remote=remote, base=base)
    deleted: list[str] = []
    if apply:
        for branch in candidates:
            _git_text(repo_dir, ["push", remote, "--delete", branch], timeout=60)
            deleted.append(branch)
    return {
        "remote": remote,
        "base": base,
        "apply": apply,
        "eligible_branches": candidates,
        "deleted_branches": deleted,
    }


def transform_fast_export_stream(
    stream: bytes,
    replacements: list[tuple[str, str]],
) -> tuple[bytes, int]:
    """Apply UTF-8 replacements inside `data <byte_count>` payloads, updating byte counts."""
    compiled = [(re.compile(re.escape(old), re.IGNORECASE), new) for old, new in replacements if old]
    if not compiled:
        return stream, 0

    out = bytearray()
    total_replacements = 0
    pos = 0
    length = len(stream)

    while pos < length:
        nl = stream.find(b"\n", pos)
        if nl == -1:
            out.extend(stream[pos:])
            break
        line = stream[pos : nl + 1]
        pos = nl + 1

        m = FAST_EXPORT_DATA_HEADER_RE.match(line)
        if not m:
            if line.startswith((b"author ", b"committer ")):
                try:
                    decoded_hdr = line.decode("utf-8")
                    updated_hdr = decoded_hdr
                    for pattern, replacement in compiled:
                        updated_hdr, count = pattern.subn(replacement, updated_hdr)
                        total_replacements += count
                    out.extend(updated_hdr.encode("utf-8"))
                    continue
                except UnicodeDecodeError:
                    pass
            out.extend(line)
            continue

        byte_count = int(m.group(1))
        payload = stream[pos : pos + byte_count]
        pos += byte_count

        try:
            decoded = payload.decode("utf-8")
        except UnicodeDecodeError:
            out.extend(line)
            out.extend(payload)
            continue

        updated = decoded
        for pattern, replacement in compiled:
            updated, count = pattern.subn(replacement, updated)
            total_replacements += count

        encoded = updated.encode("utf-8")
        out.extend(f"data {len(encoded)}\n".encode("ascii"))
        out.extend(encoded)

    return bytes(out), total_replacements


def parse_replacements(raw_pairs: list[str]) -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for item in raw_pairs:
        if "=" not in item:
            raise ValueError(f"Invalid --replace value '{item}' (expected OLD=NEW).")
        old, new = item.split("=", 1)
        if not old:
            raise ValueError(f"Empty OLD token in --replace '{item}'.")
        pairs.append((old, new))
    return pairs


def rewrite_git_history(
    repo_dir: pathlib.Path,
    *,
    replacements: list[tuple[str, str]],
    backup_bundle: pathlib.Path | None = None,
    apply: bool = False,
) -> dict[str, object]:
    """Dry-run or scrub strings across all Git commits/blobs after creating a backup bundle."""
    export_proc = _run_git(repo_dir, ["fast-export", "--all"], timeout=120)
    if export_proc.returncode != 0:
        err = export_proc.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(err or "git fast-export --all failed")

    transformed_stream, count = transform_fast_export_stream(export_proc.stdout, replacements)
    bundle_path_str = ""

    if apply:
        status = _git_text(repo_dir, ["status", "--porcelain"]).strip()
        if status:
            raise RuntimeError("Refusing to rewrite history on a dirty working tree. Commit or stash changes first.")

        resolved_repo = repo_dir.resolve()
        target_bundle = (
            backup_bundle.resolve()
            if backup_bundle is not None
            else resolved_repo.parent / f"{resolved_repo.name}-pre-rewrite-backup.bundle"
        )
        target_bundle.parent.mkdir(parents=True, exist_ok=True)
        _git_text(repo_dir, ["bundle", "create", str(target_bundle), "--all"], timeout=120)
        _git_text(repo_dir, ["bundle", "verify", str(target_bundle)], timeout=60)
        bundle_path_str = str(target_bundle)

        if count > 0:
            import_proc = _run_git(
                repo_dir,
                ["fast-import", "--force", "--quiet"],
                input_bytes=transformed_stream,
                timeout=120,
            )
            if import_proc.returncode != 0:
                err = import_proc.stderr.decode("utf-8", errors="replace").strip()
                raise RuntimeError(err or "git fast-import --force failed")

            _git_text(repo_dir, ["reset", "--hard", "HEAD"])
            _git_text(repo_dir, ["reflog", "expire", "--expire=now", "--all"])
            _git_text(repo_dir, ["gc", "--prune=now", "--quiet"], timeout=120)

    return {
        "apply": apply,
        "replacements_applied": count,
        "backup_bundle": bundle_path_str,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Dev Factory Git Privacy & Public-Repository Hygiene Helper (stdlib only)."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_audit = sub.add_parser("audit", help="Scan working tree (and optionally git history) for PII/path leaks.")
    p_audit.add_argument("--repo", default=".", help="Path to Git repository (default: current directory).")
    p_audit.add_argument("--include-history", action="store_true", help="Also scan all Git commits and diffs.")
    p_audit.add_argument(
        "--redact-term",
        action="append",
        default=[],
        help="Additional case-insensitive term to flag (repeatable).",
    )
    p_audit.add_argument("--json", action="store_true", help="Emit JSON output.")

    p_prune = sub.add_parser("prune-remotes", help="List or delete remote branches already merged into base.")
    p_prune.add_argument("--repo", default=".", help="Path to Git repository.")
    p_prune.add_argument("--remote", default="origin", help="Remote name (default: origin).")
    p_prune.add_argument("--base", default="main", help="Protected base branch (default: main).")
    p_prune.add_argument("--apply", action="store_true", help="Delete merged remote branches (default is dry-run).")
    p_prune.add_argument("--json", action="store_true", help="Emit JSON output.")

    p_rewrite = sub.add_parser(
        "rewrite-history",
        help="Scrub strings across Git commit history after creating a full backup bundle.",
    )
    p_rewrite.add_argument("--repo", default=".", help="Path to Git repository.")
    p_rewrite.add_argument(
        "--replace",
        action="append",
        required=True,
        help="Replacement rule in OLD=NEW format (repeatable, case-insensitive).",
    )
    p_rewrite.add_argument("--backup-bundle", default=None, help="Custom path for pre-rewrite .bundle backup.")
    p_rewrite.add_argument("--apply", action="store_true", help="Execute history rewrite (default is dry-run).")
    p_rewrite.add_argument("--json", action="store_true", help="Emit JSON output.")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    repo_dir = pathlib.Path(args.repo)

    try:
        if args.command == "audit":
            findings = audit_repository(
                repo_dir,
                include_history=args.include_history,
                redact_terms=args.redact_term,
            )
            if args.json:
                print(
                    json.dumps(
                        {
                            "status": "pass" if not findings else "fail",
                            "include_history": args.include_history,
                            "count": len(findings),
                            "findings": [asdict(item) for item in findings],
                        },
                        indent=2,
                    )
                )
            else:
                scope = "worktree + git history" if args.include_history else "worktree"
                if not findings:
                    print(f"Privacy audit PASS ({scope}, 0 findings).")
                else:
                    print(f"Privacy audit FAIL ({scope}, {len(findings)} finding(s)):")
                    for f in findings:
                        print(f"  - [{f.source}] {f.location} ({f.rule}): {f.match}")
            return 0 if not findings else 1

        if args.command == "prune-remotes":
            result = prune_merged_remote_branches(
                repo_dir,
                remote=args.remote,
                base=args.base,
                apply=args.apply,
            )
            if args.json:
                print(json.dumps(result, indent=2))
            else:
                mode = "APPLIED" if args.apply else "DRY-RUN"
                branches = result["deleted_branches"] if args.apply else result["eligible_branches"]
                print(f"Remote branch prune [{mode}]: {len(branches)} merged branch(es).")
                for b in branches:  # type: ignore[union-attr]
                    print(f"  - {args.remote}/{b}")
            return 0

        if args.command == "rewrite-history":
            pairs = parse_replacements(args.replace)
            bundle = pathlib.Path(args.backup_bundle) if args.backup_bundle else None
            result = rewrite_git_history(
                repo_dir,
                replacements=pairs,
                backup_bundle=bundle,
                apply=args.apply,
            )
            if args.json:
                print(json.dumps(result, indent=2))
            else:
                mode = "APPLIED" if args.apply else "DRY-RUN"
                print(
                    f"History rewrite [{mode}]: {result['replacements_applied']} replacement(s)."
                )
                if result["backup_bundle"]:
                    print(f"Backup bundle verified at: {result['backup_bundle']}")
            return 0

    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
