# Dev Factory — Global Lessons Learned
> Universal engineering and workflow rules promoted from real projects so mistakes never repeat across software.

| Date | Source Project | What Escaped / Failed | Root Cause | Permanent Global Rule |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-15 | `dev-factory` | `gitleaks-action@v2` failed with HTTP 403 on `pull_request` events | Workflow job lacked explicit `pull-requests: read` permission | Always declare `permissions: { contents: read, pull-requests: read }` on GitHub Actions jobs running `gitleaks-action@v2`. |
