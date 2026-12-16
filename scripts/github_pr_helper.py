#!/usr/bin/env python3
"""Dev Factory GitHub PR & CI Helper (Python 3 stdlib only).

Enables Stage 07 to ALWAYS create Pull Requests and wait for GitHub Actions
checks to pass 100% green even when the `gh` CLI is not installed, using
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

GITHUB_API_BASE = "https://api.github.com"
PASSING_CONCLUSIONS = {"success", "neutral", "skipped"}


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


def _git(args: list[str], repo_dir: str | None = None) -> str:
    cmd = ["git"]
    if repo_dir:
        cmd.extend(["-C", repo_dir])
    cmd.extend(args)
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False, timeout=10)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or f"git {' '.join(args)} failed")
    return proc.stdout.strip()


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
        "User-Agent": "dev-factory-pr-helper/1.3",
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


def evaluate_check_runs(check_runs: list[dict]) -> tuple[str, list[dict]]:
    """Classify a list of GitHub check-run objects into ('pending'|'pass'|'fail', summary)."""
    summaries = [
        {
            "name": str(run.get("name", "unknown")),
            "status": str(run.get("status", "unknown")),
            "conclusion": run.get("conclusion"),
            "html_url": str(run.get("html_url", "")),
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
) -> tuple[str, list[dict]]:
    """Poll GitHub check-runs until all complete and pass/fail or timeout expires."""
    start = time.monotonic()
    last_summary: list[dict] = []

    while True:
        _, data = github_request("GET", f"/repos/{owner}/{repo}/commits/{sha}/check-runs", token)
        runs = data.get("check_runs", []) if isinstance(data, dict) else []
        state, last_summary = evaluate_check_runs(runs)
        elapsed = time.monotonic() - start

        if state in ("pass", "fail"):
            return state, last_summary
        if not runs and elapsed >= no_checks_grace:
            return "no_checks", last_summary
        if elapsed >= timeout:
            return "timeout", last_summary

        time.sleep(max(1, interval))


def cmd_create_pr(args: argparse.Namespace) -> int:
    remote_url = _git(["remote", "get-url", "origin"], args.repo_dir)
    owner, repo = parse_github_remote(remote_url)
    head = args.head or _git(["branch", "--show-current"], args.repo_dir)
    if head in ("main", "master"):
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
    parser = argparse.ArgumentParser(description="Dev Factory GitHub PR and CI check helper.")
    parser.add_argument("--repo-dir", default=None, help="Git repository directory (default: cwd).")
    sub = parser.add_subparsers(dest="command", required=True)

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
