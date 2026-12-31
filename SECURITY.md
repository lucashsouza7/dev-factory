# Security Policy

## Supported Versions

| Version | Supported |
| :--- | :---: |
| `1.x` (`v1.0.x`) | Yes |
| `< 1.0` | Upgrade to latest `1.x` |

## Reporting a Vulnerability
If you find a security issue in `Dev Factory` (for example, a bypass in `scripts/secret_and_merge_guard.py`, unsafe credential handling in `scripts/github_pr_helper.py`, or a command injection flaw), please report it privately through **GitHub Security Advisories** ("Security" tab -> "Report a vulnerability") rather than opening a public Issue.

Please include:
1. Affected file and script/skill name.
2. Minimal steps to reproduce the issue.
3. Suggested mitigation, if you have one.

## Security Design Scope
- Local helper scripts rely solely on the Python 3 standard library and never log or print credentials.
- `hooks.json` runs `scripts/secret_and_merge_guard.py` before shell commands to block automated PR merges/approvals, direct pushes to `main`/`master`, unsafe force pushes, and high-confidence leaked secrets in staged changes.
- Local hooks are a defense-in-depth guardrail, not a replacement for GitHub Branch Protection rules and human review before merging.
