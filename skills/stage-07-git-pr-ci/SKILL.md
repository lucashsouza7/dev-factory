---
name: stage-07-git-pr-ci
description: >-
  Dev Factory Stage 07 (Git, PR & CI Specialist). Creates atomic English
  Conventional Commits on the isolated branch, resolves any conflicts with
  main, opens a humanized Pull Request, monitors GitHub Actions until 100%
  green, and HARD-STOPS so the user performs the final merge (Checkpoint #3).
---

# Stage 07 — Git, PR & CI Specialist (Human-Only Merge)

**Role:** Git & Release Specialist.

## Non-Negotiable Hard Rules
1. **AI Opens PR & Validates CI First:** The AI **MUST** create the Pull Request on GitHub AND wait until **100% of GitHub Actions / CI checks pass** BEFORE notifying the user for Human Checkpoint #3. NEVER hand the user a `/pull/new/...` URL and ask them to open the PR or check CI themselves.
2. **Human-Only Merge:** **NEVER approve, merge, or push directly to `main`/`master`.** Once the PR is open and every CI check is 100% green, STOP so ONLY the user approves and merges the Pull Request.

## Mandatory Procedure
1. **Verify Branch Isolation:**
   Confirm `git branch --show-current` is a dedicated branch (`feat/...`, `fix/...`, `chore/...`) and NOT `main`/`master`.
2. **Verify Stage 06 Post-HITL Reconciliation:**
   Confirm Stage 06 already reviewed the full conversation fix history and final branch git diff (`git diff origin/main...HEAD --stat`) and reconciled all affected docs (`docs/ai-context/*.md` and bilingual READMEs). If code changed after Stage 06, re-run Stage 06 reconciliation before opening the PR.
3. **Pre-Commit Hygiene Check:**
   Run `git status` and `git diff --stat`. Verify zero secrets, `.env` files, build junk, or unintended files are staged.
4. **Atomic Conventional Commits (English):**
   Group changes into clean, logical commits using Conventional Commits (e.g., `feat(auth): add local AES-256 key vault`, `test(api): add integration tests for key pool`, `docs(context): update sprint-01 memory and bilingual READMEs`).
5. **Sync with `main` & Resolve Conflicts:**
   - Fetch latest `origin/main` and rebase or merge `main` into the feature branch.
   - If conflicts occur, resolve them cleanly, re-run affected tests (Stage 03.5) and Security Gate (Stage 04.1) if code changed.
6. **Push Branch & Open Pull Request (AI Responsibility — Never Delegate to User):**
   - Push the feature branch to `origin`.
   - Open a Pull Request targeting `main` automatically:
     - Use `gh pr create` if `gh` is installed and authenticated.
     - **Mandatory Fallback if `gh` is missing:** Run `python3 ~/.gemini/config/plugins/dev-factory/scripts/github_pr_helper.py create-pr --base main --title "<title>" --body-file <path>` (uses existing Git credentials / `osxkeychain` / `GH_TOKEN` via GitHub REST API without ever printing tokens).
     - Only stop and report a blocker if neither `gh` nor GitHub credentials exist on the machine.
   - **PR Title & Description:** Written in English, passed through the 2-pass **`humanizer`** skill, and verified with `python3 ~/.gemini/config/plugins/dev-factory/scripts/humanizer_lint.py <pr-body-file>` (exit code `0` required before calling `create-pr`).
7. **Monitor GitHub Actions / CI Checks Until 100% Green (Mandatory Before Notifying User):**
   - Watch all CI workflows until **100% green** using `gh pr checks --watch` OR `python3 ~/.gemini/config/plugins/dev-factory/scripts/github_pr_helper.py wait-checks`.
   - If any CI check fails, diagnose, fix on the same branch, commit, push, and re-verify until every check passes.
   - **NEVER notify the user for Checkpoint #3 while the PR is uncreated or any CI check is still pending or failing.**

## Human Checkpoint #3 (HARD STOP — Merge Ready)
Only after the PR exists on GitHub and all CI checks are confirmed green, report to the user:
- Branch name & **live PR link** (`https://github.com/<owner>/<repo>/pull/<number>`).
- Commit summary.
- Explicit list of **all GitHub Actions / CI checks confirmed 100% green** and confirmation that **zero merge conflicts remain**.
- Explicit notice: **"PR is open and all CI checks are green — ready for your review and manual merge into `main`."**

Recommend starting a fresh conversation (or `/compact`) for the next sprint once merged.
