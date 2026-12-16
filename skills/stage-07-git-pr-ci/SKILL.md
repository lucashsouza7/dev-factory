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

## Non-Negotiable Hard Rule
**NEVER approve, merge, or push directly to `main`/`master`.**
The AI prepares everything until all checks are green; **ONLY the user approves and merges the Pull Request.**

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
6. **Push Branch & Open Pull Request:**
   - Push the feature branch to `origin`.
   - Open a Pull Request targeting `main` (via `gh pr create` if available, or provide exact PR title/body if remote/CLI is unavailable).
   - **PR Title & Description:** Written in English and passed through **`humanizer`** (summary, what changed, how it was tested, security/humanizer checkmarks).
7. **Monitor GitHub Actions / CI Checks:**
   - Watch all CI workflows (`gh pr checks` or GitHub status) until **100% green**.
   - If any CI check fails, diagnose, fix on the same branch, commit, push, and re-verify until all checks pass.

## Human Checkpoint #3 (HARD STOP — Merge Ready)
Report to the user:
- Branch name & PR link.
- Commit summary.
- Confirmation that **all GitHub Actions / CI checks are green** and **zero merge conflicts remain**.
- Explicit notice: **"Ready for your review and manual merge into `main`."**

Recommend starting a fresh conversation (or `/compact`) for the next sprint once merged.
