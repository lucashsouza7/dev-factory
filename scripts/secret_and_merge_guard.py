#!/usr/bin/env python3
"""Dev Factory PreToolUse guardrail for run_command.

Blocks:
1. Automated PR merges or approvals (gh pr merge / gh pr review --approve).
2. git commit / git push when staged files contain sensitive filenames or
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
    ("OpenAI / Anthropic Key", re.compile(r"\b(sk-proj-[A-Za-z0-9_-]{20,}|sk-ant-[A-Za-z0-9_-]{20,})\b")),
    ("Google API Key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("Slack Token", re.compile(r"\bxox[baprs]-[0-9A-Za-z-]{10,}\b")),
)


def extract_git_repo_dir(command: str, default_cwd: str) -> str:
    """Resolve -C <dir> from a git command if provided, otherwise return default_cwd."""
    try:
        tokens = shlex.split(command)
    except ValueError:
        return default_cwd

    for idx, token in enumerate(tokens):
        if token == "git" and idx + 2 < len(tokens) and tokens[idx + 1] == "-C":
            return tokens[idx + 2]
    return default_cwd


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
