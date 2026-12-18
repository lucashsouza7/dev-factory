#!/usr/bin/env python3
"""Dev Factory PreToolUse guardrail for run_command.

Blocks:
1. Automated PR merges or approvals (gh pr merge / gh pr review --approve).
2. Direct pushes to main/master and unsafe force pushes (git push --force / -f / --mirror).
3. git commit / git push when staged files contain sensitive filenames or
   high-confidence leaked secrets.

Protocol: reads Antigravity PreToolUse JSON from stdin, writes JSON decision to stdout.
"""

from __future__ import annotations

import json
import pathlib
import re
import shlex
import subprocess
import sys

PROTECTED_BRANCHES = {"main", "master"}

BLOCKED_PR_PATTERNS = (
    (re.compile(r"\bgh\s+pr\s+merge\b"), "Automated PR merges are prohibited by Dev Factory. Only the human PO may merge PRs."),
    (re.compile(r"\bgh\s+pr\s+review\b[^\n]*--approve\b"), "Automated PR approvals are prohibited by Dev Factory. Only the human PO may approve PRs."),
)

SENSITIVE_FILENAME_PATTERNS = (
    re.compile(r"(^|/)\.env($|\.(?!example$|sample$|template$))"),
    re.compile(r"(^|/)(id_rsa|id_ed25519)$"),
    re.compile(r"\.(pem|key|p12|pfx)$", re.IGNORECASE),
)

SECRET_CONTENT_PATTERNS = (
    ("Private Key Header", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub Token", re.compile(r"\b(ghp_[A-Za-z0-9]{36}|gho_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("GitLab Token", re.compile(r"\bglpat-[A-Za-z0-9_-]{20,}\b")),
    ("OpenAI / Anthropic Key", re.compile(r"\b(sk-proj-[A-Za-z0-9_-]{20,}|sk-ant-[A-Za-z0-9_-]{20,})\b")),
    ("Stripe Live Key", re.compile(r"\b(?:sk|rk)_live_[0-9A-Za-z]{24,}\b")),
    ("Google API Key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("Slack Token", re.compile(r"\bxox[baprs]-[0-9A-Za-z-]{10,}\b")),
    (
        "Database Credential URI",
        re.compile(
            r"\b(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis)://"
            r"[^:\s/]+:(?!password\b|changeme\b|example\b|your[-_]|placeholder|<)[^\s@]{10,}"
            r"@(?!localhost\b|127\.0\.0\.1\b)[^\s/]+",
            re.IGNORECASE,
        ),
    ),
)

GIT_GLOBAL_VALUE_FLAGS = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--super-prefix"}
GIT_PUSH_VALUE_FLAGS = {"--repo", "--receive-pack", "--exec", "-o", "--push-option"}


def _split_shell_segments(command: str) -> list[list[str]]:
    """Split a shell command into token lists per logical command segment."""
    try:
        lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|")
        lexer.whitespace_split = True
        tokens = list(lexer)
    except ValueError:
        return []

    segments: list[list[str]] = []
    current: list[str] = []
    for token in tokens:
        if token in (";", "&&", "||", "|", "&"):
            if current:
                segments.append(current)
                current = []
        else:
            current.append(token)
    if current:
        segments.append(current)
    return segments


def _parse_git_segment(tokens: list[str], default_cwd: str) -> tuple[str, str, list[str]] | None:
    """Return (repo_dir, subcommand, subcommand_args) if segment invokes git."""
    idx = 0
    while idx < len(tokens) and "=" in tokens[idx] and not tokens[idx].startswith("-"):
        idx += 1
    if idx >= len(tokens) or pathlib.Path(tokens[idx]).name != "git":
        return None

    idx += 1
    repo_dir = default_cwd
    while idx < len(tokens):
        tok = tokens[idx]
        if tok == "-C" and idx + 1 < len(tokens):
            repo_dir = tokens[idx + 1]
            idx += 2
        elif tok in GIT_GLOBAL_VALUE_FLAGS and idx + 1 < len(tokens):
            idx += 2
        elif tok.startswith("-"):
            idx += 1
        else:
            return repo_dir, tok, tokens[idx + 1 :]
    return None


def extract_git_repo_dir(command: str, default_cwd: str) -> str:
    """Resolve -C <dir> from a git command if provided, otherwise return default_cwd."""
    for segment in _split_shell_segments(command):
        parsed = _parse_git_segment(segment, default_cwd)
        if parsed is not None:
            return parsed[0]
    return default_cwd


def _current_branch(repo_dir: str) -> str:
    if not repo_dir or not pathlib.Path(repo_dir).exists():
        return ""
    proc = subprocess.run(
        ["git", "-C", repo_dir, "branch", "--show-current"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        return ""
    return proc.stdout.strip()


def _target_branch_from_refspec(refspec: str) -> str:
    target = refspec.split(":", 1)[-1].lstrip("+")
    if target.startswith("refs/heads/"):
        target = target[len("refs/heads/") :]
    return target


def check_protected_push(command: str, default_cwd: str) -> str | None:
    """Return a denial reason if command attempts a direct push to main/master or unsafe force push."""
    for segment in _split_shell_segments(command):
        parsed = _parse_git_segment(segment, default_cwd)
        if parsed is None:
            continue
        repo_dir, subcmd, args = parsed
        if subcmd != "push":
            continue

        positionals: list[str] = []
        has_repo_flag = False
        has_unsafe_force = False
        has_mirror = False
        idx = 0
        while idx < len(args):
            tok = args[idx]
            if tok == "--":
                positionals.extend(args[idx + 1 :])
                break
            if tok == "--mirror":
                has_mirror = True
                idx += 1
            elif tok == "--force" or (tok.startswith("-") and not tok.startswith("--") and "f" in tok[1:]):
                has_unsafe_force = True
                idx += 1
            elif tok.startswith("--repo="):
                has_repo_flag = True
                idx += 1
            elif tok in GIT_PUSH_VALUE_FLAGS:
                if tok == "--repo":
                    has_repo_flag = True
                idx += 2
            elif tok.startswith("-"):
                idx += 1
            else:
                positionals.append(tok)
                idx += 1

        if has_mirror:
            return "Mirror pushes (git push --mirror) are blocked by Dev Factory to protect repository branches."

        refspecs = positionals if has_repo_flag else positionals[1:]
        for spec in refspecs:
            if _target_branch_from_refspec(spec) in PROTECTED_BRANCHES:
                return (
                    "Direct pushes to main/master are prohibited by Dev Factory. "
                    "Work on a dedicated feature/fix branch and open a Pull Request."
                )

        if not refspecs:
            current = _current_branch(repo_dir)
            if current in PROTECTED_BRANCHES:
                return (
                    f"Direct pushes from protected branch '{current}' are prohibited by Dev Factory. "
                    "Create a dedicated feature/fix branch and open a Pull Request."
                )

        if has_unsafe_force:
            return (
                "Unsafe force pushes (git push --force / -f) are blocked by Dev Factory. "
                "Use a clean branch or --force-with-lease on a non-protected branch only when required."
            )

    return None


def scan_staged_changes(repo_dir: str) -> list[str]:
    """Return human-readable findings for staged filenames and added lines."""
    if not repo_dir or not pathlib.Path(repo_dir).exists():
        return []

    findings: list[str] = []

    names_proc = subprocess.run(
        ["git", "-C", repo_dir, "diff", "--cached", "--name-only"],
        capture_output=True,
        text=True,
        check=False,
    )
    if names_proc.returncode != 0:
        return []

    for filename in names_proc.stdout.splitlines():
        for pattern in SENSITIVE_FILENAME_PATTERNS:
            if pattern.search(filename):
                findings.append(f"Sensitive file staged: {filename}")
                break

    diff_proc = subprocess.run(
        ["git", "-C", repo_dir, "diff", "--cached", "--unified=0"],
        capture_output=True,
        text=True,
        check=False,
    )
    if diff_proc.returncode == 0:
        for line in diff_proc.stdout.splitlines():
            if not line.startswith("+") or line.startswith("+++"):
                continue
            added = line[1:]
            for label, pattern in SECRET_CONTENT_PATTERNS:
                if pattern.search(added):
                    findings.append(f"Potential secret detected ({label}) in staged diff")

    return list(dict.fromkeys(findings))


def evaluate_payload(payload: dict) -> dict:
    """Evaluate a PreToolUse hook payload and return a valid Antigravity decision."""
    tool_call = payload.get("toolCall") or {}
    args = tool_call.get("args") or {}
    command = str(args.get("CommandLine") or "")
    cwd = str(payload.get("cwd") or "")

    for pattern, reason in BLOCKED_PR_PATTERNS:
        if pattern.search(command):
            return {"decision": "deny", "reason": reason}

    push_denial = check_protected_push(command, cwd)
    if push_denial:
        return {"decision": "deny", "reason": push_denial}

    if re.search(r"\bgit\b[^\n]*\b(commit|push)\b", command):
        repo_dir = extract_git_repo_dir(command, cwd)
        findings = scan_staged_changes(repo_dir)
        if findings:
            summary = "; ".join(findings[:3])
            return {
                "decision": "deny",
                "reason": (
                    f"Blocked by Dev Factory secret guard: {summary}. "
                    "Remove or unstage sensitive files/secrets before committing or pushing."
                ),
            }

    return {"decision": "allow"}


def main() -> int:
    raw = sys.stdin.read().strip()
    if not raw:
        print(json.dumps({"decision": "allow"}))
        return 0

    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        print(json.dumps({"decision": "allow"}))
        return 0

    result = evaluate_payload(payload)
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
