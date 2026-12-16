# Dev Factory — Global Lessons Learned
> Universal engineering and workflow rules promoted from real projects so mistakes never repeat across software.

| Date | Source Project | What Escaped / Failed | Root Cause | Permanent Global Rule |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-15 | `dev-factory` | `gitleaks-action@v2` failed with HTTP 403 on `pull_request` events | Workflow job lacked explicit `pull-requests: read` permission | Always declare `permissions: { contents: read, pull-requests: read }` on GitHub Actions jobs running `gitleaks-action@v2`. |
| 2026-12-16 | `dev-factory` | Agent stopped without creating the PR or verifying GitHub Actions when `gh` CLI was not installed | Stage 07 allowed falling back to a manual `/pull/new/...` link instead of calling the GitHub API with existing Git credentials | Stage 07 MUST create the PR and wait for 100% green CI before notifying the user for Checkpoint #3. Always fall back to `scripts/github_pr_helper.py` (GitHub REST API via `git credential fill` / `GH_TOKEN`) when `gh` is unavailable. |
