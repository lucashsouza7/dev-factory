#!/usr/bin/env python3
"""Dev Factory GitHub PR, Preflight & CI Helper (Python 3 stdlib only).

Enables:
- Stages 01 & 03 (`preflight`): automatic git fetch + open-PR check so agents never ask
  the user whether a previous PR was merged; safely fast-forwards main and optionally
  creates the next branch from origin/main when zero PRs are open.
- Stage 07 (`create-pr`, `wait-checks`): always create Pull Requests and wait for
  GitHub Actions checks to pass 100% green even when `gh` CLI is not installed, using
  existing Git credentials (e.g. osxkeychain / git credential fill) or GH_TOKEN.

Security:
- Never prints or logs credentials.
- Only talks to https://api.github.com.
- Never merges or approves PRs (Human-Only Merge law).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Callable

GITHUB_API_BASE = "https://api.github.com"
PASSING_CONCLUSIONS = {"success", "neutral", "skipped"}
PROTECTED_BRANCHES = {"main", "master"}


def parse_github_remote(remote_url: str) -> tuple[str, str]:
    """Extract (owner, repo) from an HTTPS or SSH GitHub remote URL."""
    cleaned = remote_url.strip()
    patterns = (
        r"^https?://(?:[^@/]+@)?github\.com/([^/]+)/([^/]+?)(?:\.git)?/?$",
        r"^git@github\.com:([^/]+)/([^/]+?)(?:\.git)?$",
        r"^ssh://git@github\.com/([^/]+)/([^/]+?)(?:\.git)?/?$",
    )
    for pattern in patterns:
        match = re.match(pattern, cleaned)
        if match:
            return match.group(1), match.group(2)
    raise ValueError(f"Unsupported GitHub remote URL: {remote_url}")


def _git(args: list[str], repo_dir: str | None = None, timeout: int = 20) -> str:
    cmd = ["git"]
    if repo_dir:
        cmd.extend(["-C", repo_dir])
    cmd.extend(args)
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False, timeout=timeout)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or f"git {' '.join(args)} failed")
    return proc.stdout.strip()


def _git_ok(args: list[str], repo_dir: str | None = None, timeout: int = 10) -> bool:
    cmd = ["git"]
    if repo_dir:
        cmd.extend(["-C", repo_dir])
    cmd.extend(args)
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False, timeout=timeout)
    return proc.returncode == 0


def get_github_token() -> str:
    """Resolve GitHub token from env or `git credential fill` without ever printing it."""
    for env_key in ("GH_TOKEN", "GITHUB_TOKEN"):
        val = os.environ.get(env_key, "").strip()
        if val:
            return val

    proc = subprocess.run(
        ["git", "credential", "fill"],
        input="protocol=https\nhost=github.com\n\n",
        capture_output=True,
        text=True,
        check=False,
        timeout=10,
    )
    if proc.returncode == 0:
        for line in proc.stdout.splitlines():
            if line.startswith("password="):
                token = line.split("=", 1)[1].strip()
                if token:
                    return token
    raise RuntimeError(
        "No GitHub authentication found (checked GH_TOKEN, GITHUB_TOKEN, and git credential fill)."
    )


def github_request(
    method: str,
    path: str,
    token: str,
    payload: dict | None = None,
) -> tuple[int, dict | list]:
    """Perform an authenticated JSON request against https://api.github.com."""
    url = f"{GITHUB_API_BASE}{path}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "dev-factory-pr-helper/1.4",
    }
    if data is not None:
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = resp.read().decode("utf-8")
            return resp.status, json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="ignore")
        try:
            parsed = json.loads(err_body)
            msg = parsed.get("message", err_body)
        except ValueError:
            msg = err_body
        raise RuntimeError(f"GitHub API {method} {path} failed (HTTP {exc.code}): {msg}") from None


def list_open_prs(owner: str, repo: str, token: str) -> list[dict]:
    """Return normalized summaries of all open Pull Requests in owner/repo."""
    query = urllib.parse.urlencode({"state": "open", "per_page": 100})
    _, data = github_request("GET", f"/repos/{owner}/{repo}/pulls?{query}", token)
    if not isinstance(data, list):
        return []
    return [
        {
            "number": pr.get("number"),
            "title": str(pr.get("title", "")),
            "head": str((pr.get("head") or {}).get("ref", "")),
            "base": str((pr.get("base") or {}).get("ref", "")),
            "draft": bool(pr.get("draft", False)),
            "html_url": str(pr.get("html_url", "")),
            "head_sha": str((pr.get("head") or {}).get("sha", "")),
        }
        for pr in data
    ]


def evaluate_check_runs(check_runs: list[dict]) -> tuple[str, list[dict]]:
    """Classify a list of GitHub check-run objects into ('pending'|'pass'|'fail', summary)."""
    summaries = [
        {
            "name": str(run.get("name", "unknown")),
            "status": str(run.get("status", "unknown")),
            "conclusion": run.get("conclusion"),
            "html_url": str(run.get("html_url", "")),
            "source": "check_run",
        }
        for run in check_runs
    ]
    if not summaries:
        return "pending", summaries

    if any(item["status"] != "completed" for item in summaries):
        return "pending", summaries

    if all(item["conclusion"] in PASSING_CONCLUSIONS for item in summaries):
        return "pass", summaries

    return "fail", summaries


def evaluate_combined_checks(
    check_runs: list[dict],
    commit_statuses: list[dict] | None = None,
) -> tuple[str, list[dict]]:
    """Combine GitHub check-runs and legacy commit statuses into ('pending'|'pass'|'fail', summary)."""
    _, run_summaries = evaluate_check_runs(check_runs)
    status_summaries: list[dict] = []
    for st in commit_statuses or []:
        raw_state = str(st.get("state", "pending")).lower()
        if raw_state == "success":
            norm_status = "completed"
            conclusion: str | None = "success"
        elif raw_state in ("failure", "error"):
            norm_status = "completed"
            conclusion = "failure"
        else:
            norm_status = "in_progress"
            conclusion = None
        status_summaries.append(
            {
                "name": str(st.get("context", "unknown")),
                "status": norm_status,
                "conclusion": conclusion,
                "html_url": str(st.get("target_url") or ""),
                "source": "commit_status",
            }
        )

    combined = run_summaries + status_summaries
    if not combined:
        return "pending", combined
    if any(item["status"] != "completed" for item in combined):
        return "pending", combined
    if all(item["conclusion"] in PASSING_CONCLUSIONS for item in combined):
        return "pass", combined
    return "fail", combined


def _fetch_all_check_runs(
    owner: str,
    repo: str,
    token: str,
    sha: str,
    request_fn: Callable[[str, str, str], tuple[int, dict | list]],
    max_pages: int = 10,
) -> list[dict]:
    """Fetch paginated GitHub check-runs using per_page=100."""
    all_runs: list[dict] = []
    for page in range(1, max_pages + 1):
        query = urllib.parse.urlencode({"per_page": 100, "page": page})
        _, data = request_fn("GET", f"/repos/{owner}/{repo}/commits/{sha}/check-runs?{query}", token)
        if not isinstance(data, dict):
            break
        batch = data.get("check_runs", [])
        if not isinstance(batch, list):
            break
        all_runs.extend(batch)
        total_count = int(data.get("total_count", len(all_runs)) or 0)
        if len(batch) < 100 or len(all_runs) >= total_count:
            break
    return all_runs


def _fetch_commit_statuses(
    owner: str,
    repo: str,
    token: str,
    sha: str,
    request_fn: Callable[[str, str, str], tuple[int, dict | list]],
) -> list[dict]:
    """Fetch legacy GitHub commit statuses (/commits/{sha}/status)."""
    query = urllib.parse.urlencode({"per_page": 100})
    _, data = request_fn("GET", f"/repos/{owner}/{repo}/commits/{sha}/status?{query}", token)
    if not isinstance(data, dict):
        return []
    statuses = data.get("statuses", [])
    return statuses if isinstance(statuses, list) else []


def create_or_get_pr(
    owner: str,
    repo: str,
    token: str,
    head: str,
    base: str,
    title: str,
    body: str,
) -> dict:
    """Return existing open PR for (head, base), or create a new one."""
    query = urllib.parse.urlencode({"state": "open", "head": f"{owner}:{head}", "base": base})
    _, existing = github_request("GET", f"/repos/{owner}/{repo}/pulls?{query}", token)
    if isinstance(existing, list) and existing:
        pr = existing[0]
        return {
            "created": False,
            "number": pr["number"],
            "html_url": pr["html_url"],
            "head_sha": pr["head"]["sha"],
            "title": pr["title"],
        }

    _, created = github_request(
        "POST",
        f"/repos/{owner}/{repo}/pulls",
        token,
        payload={"title": title, "body": body, "head": head, "base": base},
    )
    assert isinstance(created, dict)
    return {
        "created": True,
        "number": created["number"],
        "html_url": created["html_url"],
        "head_sha": created["head"]["sha"],
        "title": created["title"],
    }


def wait_for_checks(
    owner: str,
    repo: str,
    token: str,
    sha: str,
    interval: int = 10,
    timeout: int = 300,
    no_checks_grace: int = 45,
    stabilization_polls: int = 2,
    *,
    request_fn: Callable[[str, str, str], tuple[int, dict | list]] | None = None,
    sleep_fn: Callable[[float], None] | None = None,
    monotonic_fn: Callable[[], float] | None = None,
) -> tuple[str, list[dict]]:
    """Poll GitHub check-runs and legacy commit statuses until stable pass, fail, or timeout."""
    req = request_fn or github_request
    sleeper = sleep_fn or time.sleep
    clock = monotonic_fn or time.monotonic

    start = clock()
    last_summary: list[dict] = []
    required_stable = max(1, stabilization_polls)
    consecutive_pass = 0
    last_pass_signature: list[tuple[str, str]] | None = None

    while True:
        runs = _fetch_all_check_runs(owner, repo, token, sha, req)
        statuses = _fetch_commit_statuses(owner, repo, token, sha, req)
        state, last_summary = evaluate_combined_checks(runs, statuses)
        elapsed = clock() - start

        if state == "fail":
            return state, last_summary

        if state == "pass":
            sig = sorted((item["name"], str(item.get("source", "check_run"))) for item in last_summary)
            if sig == last_pass_signature:
                consecutive_pass += 1
            else:
                last_pass_signature = sig
                consecutive_pass = 1
            if consecutive_pass >= required_stable:
                return "pass", last_summary
        else:
            consecutive_pass = 0
            last_pass_signature = None
            if not last_summary and elapsed >= no_checks_grace:
                return "no_checks", last_summary

        if elapsed >= timeout:
            return "timeout", last_summary

        sleeper(max(1, interval))


def run_preflight(
    repo_dir: str | None,
    base: str = "main",
    create_branch: str | None = None,
    *,
    fetch: bool = True,
    token: str | None = None,
    pr_fetcher: Callable[[str, str], list[dict]] | None = None,
) -> tuple[int, dict]:
    """Fetch origin, check open PRs, fast-forward base, and optionally create a new branch.

    Exit codes:
      0 -> ready (0 open PRs, base synced, branch created if requested)
      2 -> blocked by local git state (dirty worktree, diverged base, invalid branch name)
      3 -> open PRs exist on GitHub (pause for human review/merge)
    """
    if create_branch is not None and create_branch in PROTECTED_BRANCHES:
        return 2, {
            "status": "invalid_branch",
            "message": f"Refusing to create protected branch '{create_branch}'. Use feat/..., fix/..., or chore/....",
        }

    remote_url = _git(["remote", "get-url", "origin"], repo_dir)
    owner, repo = parse_github_remote(remote_url)

    if fetch:
        _git(["fetch", "origin", "--prune"], repo_dir)

    if pr_fetcher is not None:
        open_prs = pr_fetcher(owner, repo)
    else:
        resolved_token = token if token is not None else get_github_token()
        open_prs = list_open_prs(owner, repo, resolved_token)

    if open_prs:
        return 3, {
            "status": "open_prs_found",
            "owner": owner,
            "repo": repo,
            "base": base,
            "open_prs": open_prs,
            "message": (
                f"Found {len(open_prs)} open Pull Request(s). "
                "Review and merge or close them before starting a new branch."
            ),
        }

    dirty = _git(["status", "--porcelain"], repo_dir)
    if dirty:
        return 2, {
            "status": "dirty_worktree",
            "owner": owner,
            "repo": repo,
            "base": base,
            "open_prs": [],
            "message": (
                "Working tree has uncommitted changes. Commit, stash, or discard them "
                "before syncing main or creating a new branch."
            ),
        }

    if not _git_ok(["show-ref", "--verify", "--quiet", f"refs/remotes/origin/{base}"], repo_dir):
        return 2, {
            "status": "missing_remote_base",
            "owner": owner,
            "repo": repo,
            "base": base,
            "open_prs": [],
            "message": f"Remote branch 'origin/{base}' was not found.",
        }

    has_local_base = _git_ok(["show-ref", "--verify", "--quiet", f"refs/heads/{base}"], repo_dir)
    if has_local_base:
        _git(["checkout", base], repo_dir)
        try:
            _git(["merge", "--ff-only", f"origin/{base}"], repo_dir)
        except RuntimeError:
            return 2, {
                "status": "non_ff_base",
                "owner": owner,
                "repo": repo,
                "base": base,
                "open_prs": [],
                "message": (
                    f"Local '{base}' has diverged from 'origin/{base}' and cannot fast-forward safely. "
                    "Inspect local commits before proceeding."
                ),
            }
    else:
        _git(["checkout", "-b", base, f"origin/{base}"], repo_dir)

    active_branch = base
    if create_branch:
        if _git_ok(["show-ref", "--verify", "--quiet", f"refs/heads/{create_branch}"], repo_dir):
            return 2, {
                "status": "branch_exists",
                "owner": owner,
                "repo": repo,
                "base": base,
                "branch": create_branch,
                "open_prs": [],
                "message": f"Branch '{create_branch}' already exists locally. Choose a fresh branch name or switch explicitly.",
            }
        _git(["checkout", "-b", create_branch, f"origin/{base}"], repo_dir)
        active_branch = create_branch

    head_sha = _git(["rev-parse", "HEAD"], repo_dir)
    return 0, {
        "status": "ready",
        "owner": owner,
        "repo": repo,
        "base": base,
        "branch": active_branch,
        "head_sha": head_sha,
        "open_prs": [],
        "message": f"Preflight passed (0 open PRs). Active branch: {active_branch} ({head_sha[:7]}).",
    }


def cmd_preflight(args: argparse.Namespace) -> int:
    code, payload = run_preflight(
        args.repo_dir,
        base=args.base,
        create_branch=args.create_branch,
        fetch=not args.no_fetch,
    )
    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"Preflight [{payload['status'].upper()}]: {payload['message']}")
        for pr in payload.get("open_prs", []):
            draft_tag = " [DRAFT]" if pr.get("draft") else ""
            print(
                f"  - PR #{pr['number']}{draft_tag}: {pr['title']} "
                f"({pr['head']} -> {pr['base']})\n    {pr['html_url']}"
            )
    return code


def cmd_create_pr(args: argparse.Namespace) -> int:
    remote_url = _git(["remote", "get-url", "origin"], args.repo_dir)
    owner, repo = parse_github_remote(remote_url)
    head = args.head or _git(["branch", "--show-current"], args.repo_dir)
    if head in PROTECTED_BRANCHES:
        print("Error: Cannot create a PR from main/master.", file=sys.stderr)
        return 2

    body = args.body
    if args.body_file:
        with open(args.body_file, encoding="utf-8") as fh:
            body = fh.read()

    token = get_github_token()
    result = create_or_get_pr(owner, repo, token, head, args.base, args.title, body or "")
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        action = "Created" if result["created"] else "Found existing"
        print(f"{action} PR #{result['number']}: {result['html_url']} (head {result['head_sha'][:7]})")
    return 0


def cmd_wait_checks(args: argparse.Namespace) -> int:
    remote_url = _git(["remote", "get-url", "origin"], args.repo_dir)
    owner, repo = parse_github_remote(remote_url)
    sha = args.sha or _git(["rev-parse", "HEAD"], args.repo_dir)
    token = get_github_token()

    state, summary = wait_for_checks(
        owner,
        repo,
        token,
        sha,
        interval=args.interval,
        timeout=args.timeout,
        no_checks_grace=args.no_checks_grace,
        stabilization_polls=args.stabilization_polls,
    )
    payload = {"state": state, "sha": sha, "checks": summary}
    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"Check status for {sha[:7]}: {state.upper()}")
        for item in summary:
            print(f"  - {item['name']}: status={item['status']}, conclusion={item['conclusion']}")
            if item["html_url"]:
                print(f"    {item['html_url']}")

    return 0 if state == "pass" else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Dev Factory GitHub PR, Preflight, and CI check helper.")
    parser.add_argument("--repo-dir", default=None, help="Git repository directory (default: cwd).")
    sub = parser.add_subparsers(dest="command", required=True)

    p_preflight = sub.add_parser(
        "preflight",
        help="Fetch origin, verify zero open PRs, fast-forward base, and optionally create a new branch.",
    )
    p_preflight.add_argument("--base", default="main", help="Base branch (default: main).")
    p_preflight.add_argument(
        "--create-branch",
        default=None,
        help="Optional new branch name to create from origin/<base> when zero PRs are open.",
    )
    p_preflight.add_argument(
        "--no-fetch",
        action="store_true",
        help="Skip `git fetch origin --prune` (useful only for offline tests).",
    )
    p_preflight.add_argument("--json", action="store_true", help="Output JSON.")
    p_preflight.set_defaults(func=cmd_preflight)

    p_create = sub.add_parser("create-pr", help="Create (or reuse) a GitHub Pull Request.")
    p_create.add_argument("--title", required=True, help="PR title (English, humanized).")
    p_create.add_argument("--body", default="", help="PR body markdown.")
    p_create.add_argument("--body-file", default=None, help="Read PR body markdown from file.")
    p_create.add_argument("--base", default="main", help="Base branch (default: main).")
    p_create.add_argument("--head", default=None, help="Head branch (default: current branch).")
    p_create.add_argument("--json", action="store_true", help="Output JSON.")
    p_create.set_defaults(func=cmd_create_pr)

    p_wait = sub.add_parser("wait-checks", help="Wait for all GitHub Actions check runs to pass.")
    p_wait.add_argument("--sha", default=None, help="Commit SHA (default: HEAD).")
    p_wait.add_argument("--interval", type=int, default=10, help="Poll interval in seconds.")
    p_wait.add_argument("--timeout", type=int, default=300, help="Max wait time in seconds.")
    p_wait.add_argument("--no-checks-grace", type=int, default=45, help="Grace period for checks to register.")
    p_wait.add_argument(
        "--stabilization-polls",
        type=int,
        default=2,
        help="Consecutive identical passing polls required before declaring pass (default: 2).",
    )
    p_wait.add_argument("--json", action="store_true", help="Output JSON.")
    p_wait.set_defaults(func=cmd_wait_checks)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
