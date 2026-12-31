#!/usr/bin/env python3
"""Dev Factory PreToolUse guardrail for run_command (macOS, Linux & Windows).

Blocks:
1. Automated PR merges or approvals (`gh` / `gh.exe` `pr merge`, `pr review --approve`,
   and `gh api` pull-request merge/approval calls).
2. Direct pushes to main/master and unsafe pushes (`git push --force / -f / --mirror / --all`),
   resolving `-C`, POSIX `cd`, Windows `cd /d`, and PowerShell `Set-Location`.
3. `git commit` / `git push` (including chained `git add ... && git commit` and `git commit -a`)
   when staged or pending files contain sensitive filenames or high-confidence leaked secrets.
4. Malformed-quote commands invoking high-risk `git push` or `gh` merge/approve actions.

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

GH_BIN_RE = r"(?:^|[\s;&|\"'/\\])gh(?:\.exe)?\b"

BLOCKED_PR_PATTERNS = (
    (
        re.compile(rf"{GH_BIN_RE}\s+pr\s+merge\b", re.IGNORECASE),
        "Automated PR merges are prohibited by Dev Factory. Only the human PO may merge PRs.",
    ),
    (
        re.compile(rf"{GH_BIN_RE}\s+pr\s+review\b[^\n]*--approve\b", re.IGNORECASE),
        "Automated PR approvals are prohibited by Dev Factory. Only the human PO may approve PRs.",
    ),
    (
        re.compile(rf"{GH_BIN_RE}\s+api\b[^\n]*/pulls/\d+/merge\b", re.IGNORECASE),
        "Automated PR merges via gh api are prohibited by Dev Factory. Only the human PO may merge PRs.",
    ),
    (
        re.compile(
            rf"{GH_BIN_RE}\s+api\b[^\n]*/pulls/\d+/reviews\b[^\n]*\bAPPROVE\b",
            re.IGNORECASE,
        ),
        "Automated PR approvals via gh api are prohibited by Dev Factory. Only the human PO may approve PRs.",
    ),
)

RISKY_UNPARSEABLE_RE = re.compile(
    r"\b(?:git(?:\.exe)?\s+(?:[^\n]*\s)?(?:push|commit)|gh(?:\.exe)?\s+(?:pr\s+(?:merge|review)|api))\b",
    re.IGNORECASE,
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
CD_COMMANDS = {"cd", "chdir", "set-location", "sl", "pushd", "push-location"}


def _normalize_exe_name(token: str) -> str:
    """Extract lowercase executable stem handling both POSIX `/` and Windows `\\` paths."""
    cleaned = token.strip().strip('"').strip("'")
    name = re.split(r"[/\\]", cleaned)[-1].lower()
    if name.endswith(".exe"):
        name = name[:-4]
    return name


def _normalize_rel_path(raw_path: str) -> str:
    """Normalize path separators to forward slashes for cross-OS pattern matching."""
    return raw_path.strip().strip('"').strip("'").replace("\\", "/")


def _split_shell_segments(command: str) -> tuple[list[list[str]], bool]:
    """Split a shell command into token lists per logical command segment.

    Returns (segments, parse_ok). Uses `posix=False` so Windows backslashes inside
    paths (e.g., `C:\\Program Files\\Git\\bin\\git.exe` or `config\\.env`) are preserved,
    then strips matched outer quotes from each token.
    """
    try:
        lexer = shlex.shlex(command, posix=False, punctuation_chars=";&|")
        lexer.whitespace_split = True
        raw_tokens = list(lexer)
    except ValueError:
        return [], False

    segments: list[list[str]] = []
    current: list[str] = []
    for raw_tok in raw_tokens:
        if raw_tok in (";", "&&", "||", "|", "&"):
            if current:
                segments.append(current)
                current = []
        else:
            tok = raw_tok
            if len(tok) >= 2 and tok[0] == tok[-1] and tok[0] in ("'", '"'):
                tok = tok[1:-1]
            current.append(tok)
    if current:
        segments.append(current)
    return segments, True


def _resolve_cd_target(tokens: list[str], current_dir: str) -> str | None:
    """Return new directory if segment is `cd`, `cd /d`, `Set-Location`, or `pushd`."""
    if not tokens:
        return None
    cmd = _normalize_exe_name(tokens[0])
    if cmd not in CD_COMMANDS:
        return None

    args = tokens[1:]
    idx = 0
    while idx < len(args):
        tok = args[idx]
        low = tok.lower()
        if low in ("/d", "-l", "-p", "--", "-path", "-literalpath"):
            idx += 1
            continue
        target = tok
        p = pathlib.Path(target)
        if not p.is_absolute() and current_dir:
            return str(pathlib.Path(current_dir) / p)
        return str(p)
    return None


def _parse_git_segment(tokens: list[str], default_cwd: str) -> tuple[str, str, list[str]] | None:
    """Return (repo_dir, subcommand, subcommand_args) if segment invokes git/git.exe."""
    idx = 0
    while idx < len(tokens) and "=" in tokens[idx] and not tokens[idx].startswith("-"):
        idx += 1
    if idx >= len(tokens) or _normalize_exe_name(tokens[idx]) != "git":
        return None

    idx += 1
    repo_dir = default_cwd
    while idx < len(tokens):
        tok = tokens[idx]
        if tok == "-C" and idx + 1 < len(tokens):
            target = tokens[idx + 1]
            p = pathlib.Path(target)
            repo_dir = str(pathlib.Path(repo_dir) / p) if (not p.is_absolute() and repo_dir) else str(p)
            idx += 2
        elif tok in GIT_GLOBAL_VALUE_FLAGS and idx + 1 < len(tokens):
            idx += 2
        elif tok.startswith("-"):
            idx += 1
        else:
            return repo_dir, tok, tokens[idx + 1 :]
    return None


def _iter_git_segments(segments: list[list[str]], default_cwd: str) -> list[tuple[str, str, list[str]]]:
    """Walk shell segments tracking `cd`/`Set-Location` directory changes and yield parsed git calls."""
    active_cwd = default_cwd
    results: list[tuple[str, str, list[str]]] = []
    for seg in segments:
        new_dir = _resolve_cd_target(seg, active_cwd)
        if new_dir is not None:
            active_cwd = new_dir
            continue
        parsed = _parse_git_segment(seg, active_cwd)
        if parsed is not None:
            results.append(parsed)
    return results


def extract_git_repo_dir(command: str, default_cwd: str) -> str:
    """Resolve -C <dir> or leading cd/Set-Location from a command, else return default_cwd."""
    segments, ok = _split_shell_segments(command)
    if not ok:
        return default_cwd
    git_calls = _iter_git_segments(segments, default_cwd)
    if git_calls:
        return git_calls[-1][0]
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


def check_protected_push(segments: list[list[str]], default_cwd: str) -> str | None:
    """Return a denial reason if command attempts a direct push to main/master or unsafe push."""
    for repo_dir, subcmd, args in _iter_git_segments(segments, default_cwd):
        if subcmd != "push":
            continue

        positionals: list[str] = []
        has_repo_flag = False
        has_unsafe_force = False
        has_mirror = False
        has_all = False
        idx = 0
        while idx < len(args):
            tok = args[idx]
            if tok == "--":
                positionals.extend(args[idx + 1 :])
                break
            if tok == "--mirror":
                has_mirror = True
                idx += 1
            elif tok == "--all":
                has_all = True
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

        if has_all:
            return (
                "Pushing all branches (git push --all) is blocked by Dev Factory because it can push "
                "protected branches like main/master. Push your specific feature/fix branch instead."
            )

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


def _scan_filename(rel_path: str, findings: list[str]) -> None:
    normalized = _normalize_rel_path(rel_path)
    for pattern in SENSITIVE_FILENAME_PATTERNS:
        if pattern.search(normalized):
            findings.append(f"Sensitive file staged: {normalized}")
            break


def _scan_added_text(text: str, findings: list[str]) -> None:
    for label, pattern in SECRET_CONTENT_PATTERNS:
        if pattern.search(text):
            findings.append(f"Potential secret detected ({label}) in staged diff")


def _scan_diff_output(diff_stdout: str, findings: list[str]) -> None:
    for line in diff_stdout.splitlines():
        if not line.startswith("+") or line.startswith("+++"):
            continue
        _scan_added_text(line[1:], findings)


def _scan_file_path(repo_path: pathlib.Path, rel_or_abs: str, findings: list[str]) -> None:
    norm = _normalize_rel_path(rel_or_abs)
    _scan_filename(norm, findings)
    target = pathlib.Path(norm)
    full_path = target if target.is_absolute() else (repo_path / target)
    if full_path.is_dir():
        for child in full_path.rglob("*"):
            if ".git" in child.parts or not child.is_file():
                continue
            try:
                rel = child.relative_to(repo_path).as_posix()
            except ValueError:
                rel = child.as_posix()
            _scan_filename(rel, findings)
            if child.stat().st_size <= 512 * 1024:
                _scan_added_text(child.read_text(encoding="utf-8", errors="ignore"), findings)
    elif full_path.is_file():
        if full_path.stat().st_size <= 512 * 1024:
            _scan_added_text(full_path.read_text(encoding="utf-8", errors="ignore"), findings)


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
        _scan_filename(filename, findings)

    diff_proc = subprocess.run(
        ["git", "-C", repo_dir, "diff", "--cached", "--unified=0"],
        capture_output=True,
        text=True,
        check=False,
    )
    if diff_proc.returncode == 0:
        _scan_diff_output(diff_proc.stdout, findings)

    return list(dict.fromkeys(findings))


def scan_pending_commit_changes(
    repo_dir: str,
    *,
    include_tracked_unstaged: bool = False,
    add_targets: list[str] | None = None,
    add_all: bool = False,
) -> list[str]:
    """Scan staged changes plus any unstaged/untracked changes about to be committed."""
    findings = scan_staged_changes(repo_dir)
    if not repo_dir or not pathlib.Path(repo_dir).exists():
        return findings

    repo_path = pathlib.Path(repo_dir)

    if include_tracked_unstaged or add_all:
        unstaged_names = subprocess.run(
            ["git", "-C", repo_dir, "diff", "--name-only"],
            capture_output=True,
            text=True,
            check=False,
        )
        if unstaged_names.returncode == 0:
            for filename in unstaged_names.stdout.splitlines():
                _scan_filename(filename, findings)

        unstaged_diff = subprocess.run(
            ["git", "-C", repo_dir, "diff", "--unified=0"],
            capture_output=True,
            text=True,
            check=False,
        )
        if unstaged_diff.returncode == 0:
            _scan_diff_output(unstaged_diff.stdout, findings)

    if add_all:
        untracked = subprocess.run(
            ["git", "-C", repo_dir, "ls-files", "--others", "--exclude-standard"],
            capture_output=True,
            text=True,
            check=False,
        )
        if untracked.returncode == 0:
            for filename in untracked.stdout.splitlines():
                _scan_file_path(repo_path, filename, findings)

    for target in add_targets or []:
        _scan_file_path(repo_path, target, findings)

    return list(dict.fromkeys(findings))


def _commit_has_all_flag(args: list[str]) -> bool:
    for tok in args:
        if tok == "--":
            break
        if tok == "--all":
            return True
        if tok.startswith("-") and not tok.startswith("--") and "a" in tok[1:]:
            return True
    return False


def _parse_add_targets(args: list[str]) -> tuple[bool, list[str]]:
    add_all = False
    targets: list[str] = []
    after_double_dash = False
    for tok in args:
        if not after_double_dash and tok == "--":
            after_double_dash = True
            continue
        if not after_double_dash and tok.startswith("-"):
            if tok in ("-A", "--all", "-u", "--update"):
                add_all = True
            continue
        norm = _normalize_rel_path(tok)
        if norm in (".", "./", "*"):
            add_all = True
        else:
            targets.append(norm)
    return add_all, targets


def evaluate_payload(payload: dict) -> dict:
    """Evaluate a PreToolUse hook payload and return a valid Antigravity decision."""
    tool_call = payload.get("toolCall") or {}
    args = tool_call.get("args") or {}
    command = str(args.get("CommandLine") or "")
    cwd = str(payload.get("cwd") or "")

    for pattern, reason in BLOCKED_PR_PATTERNS:
        if pattern.search(command):
            return {"decision": "deny", "reason": reason}

    segments, parse_ok = _split_shell_segments(command)
    if not parse_ok:
        if RISKY_UNPARSEABLE_RE.search(command):
            return {
                "decision": "deny",
                "reason": (
                    "Blocked by Dev Factory guard: shell command contains malformed quotes "
                    "around a git/gh mutation and cannot be safely verified."
                ),
            }
        return {"decision": "allow"}

    push_denial = check_protected_push(segments, cwd)
    if push_denial:
        return {"decision": "deny", "reason": push_denial}

    git_calls = _iter_git_segments(segments, cwd)
    pending_adds_by_repo: dict[str, tuple[bool, list[str]]] = {}
    for repo_dir, subcmd, sub_args in git_calls:
        if subcmd == "add":
            cur_all, cur_targets = pending_adds_by_repo.get(repo_dir, (False, []))
            new_all, new_targets = _parse_add_targets(sub_args)
            pending_adds_by_repo[repo_dir] = (cur_all or new_all, cur_targets + new_targets)
        elif subcmd in ("commit", "push"):
            add_all, add_targets = pending_adds_by_repo.get(repo_dir, (False, []))
            include_tracked = subcmd == "commit" and _commit_has_all_flag(sub_args)
            findings = scan_pending_commit_changes(
                repo_dir,
                include_tracked_unstaged=include_tracked,
                add_targets=add_targets,
                add_all=add_all,
            )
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
