---
name: stage-07-git-pr-ci
description: >-
  Dev Factory Stage 07 (Git, Bilingual Release Manager, PR & CI Specialist).
  Runs release-manager at PR time when Release Management is ENABLED (SemVer +
  mirrored humanized CHANGELOG.md & CHANGELOG.pt-BR.md + latest 3 README
  releases), creates atomic English Conventional Commits on the isolated branch,
  resolves conflicts with main, opens a humanized Pull Request, monitors GitHub
  Actions until 100% green, and HARD-STOPS for human merge (Checkpoint #3).
---

# Stage 07 — Git, Release Manager, PR & CI Specialist (Human-Only Merge)

**Role:** Git & Release Specialist (+ `release-manager` subagent when Release Management is `ENABLED`).

## Non-Negotiable Hard Rules
1. **Release Notes Only at PR Time (`DF-016`):** When `Release Management: ENABLED` in `docs/ai-context/ARCHITECTURE.md`, run `release-manager` (`skills/release-management/SKILL.md`) **right here in Stage 07 before opening the PR** — never earlier — so the SemVer version and bilingual release notes reflect 100% of shipped changes and HITL fixes.
2. **AI Opens PR & Validates CI First:** The AI **MUST** create the Pull Request on GitHub AND wait until **100% of GitHub Actions / CI checks pass** BEFORE notifying the user for Human Checkpoint #3. NEVER hand the user a `/pull/new/...` URL and ask them to open the PR or check CI themselves.
3. **Human-Only Merge:** **NEVER approve, merge, or push directly to `main`/`master`.** Once the PR is open and every CI check is 100% green, STOP so ONLY the user approves and merges the Pull Request (triggering `.github/workflows/release.yml` automatically post-merge when enabled).

## Mandatory Procedure
1. **Verify Branch Isolation:**
   Confirm `git branch --show-current` is a dedicated branch (`feat/...`, `fix/...`, `chore/...`) and NOT `main`/`master`.
2. **Verify Stage 06 Post-HITL Reconciliation:**
   Confirm Stage 06 already reviewed the full conversation fix history and final branch git diff (`git diff origin/main...HEAD --stat`) and reconciled all affected docs (`docs/ai-context/*.md` and bilingual READMEs). If code changed after Stage 06, re-run Stage 06 reconciliation first.
3. **Bilingual Release Preparation (`DF-016` — when `Release Management: ENABLED`):**
   Invoke `release-manager` (following `skills/release-management/SKILL.md`):
   - Inspect the complete finalized branch diff and select the exact Semantic Version (`MAJOR.MINOR.PATCH`).
   - Update version manifest(s) (`plugin.json`, `package.json`, `pyproject.toml`, `Cargo.toml`, or `VERSION`) and README version badges.
   - Prepend humanized, 100% mirrored entries (`## [vX.Y.Z] - YYYY-MM-DD`) to `CHANGELOG.md` (English) and `CHANGELOG.pt-BR.md` (Portuguese), keeping bilingual cross-links on line 1.
   - Update `## Recent Releases` in `README.md` and `## Versões Recentes` in `README.pt-BR.md` to showcase the **latest 3 releases** from their respective changelogs.
   - Run deterministic verification and confirm exit code `0`:
     ```bash
     python3 ~/.gemini/config/plugins/dev-factory/scripts/humanizer_lint.py CHANGELOG.md CHANGELOG.pt-BR.md README.md README.pt-BR.md docs/ai-context/BACKLOG.md
     python3 ~/.gemini/config/plugins/dev-factory/scripts/release_notes_helper.py verify --top-n 3
     ```
4. **Pre-Commit & Public-Repo Hygiene Check (`DF-014`):**
   - Run `git status` and `git diff --stat`. Verify zero secrets, `.env` files, backup `.bundle` files, build junk, or unintended files are staged.
   - When `Repository Visibility: PUBLIC` in `docs/ai-context/SECURITY.md`, run `python3 ~/.gemini/config/plugins/dev-factory/scripts/git_privacy_hygiene.py audit` and require exit code `0`.
5. **Atomic Conventional Commits (English):**
   Group changes into clean, logical commits using Conventional Commits (e.g., `feat(security): add trust-boundary coverage ledger and adversarial audit`, `docs(release): prepare v2.2.0 bilingual changelogs and README summaries`).
6. **Sync with `main` & Resolve Conflicts:**
   - Fetch latest `origin/main` and rebase or merge `main` into the feature branch.
   - If conflicts occur, resolve them cleanly, re-run affected tests (Stage 03.5), Security Gate (Stage 04.1), and `release_notes_helper.py verify` if release docs changed.
7. **Push Branch & Open Pull Request (AI Responsibility — Never Delegate to User):**
   - Push the feature branch to `origin`.
   - Open a Pull Request targeting `main` automatically:
     - Use `gh pr create` if `gh` is installed and authenticated.
     - **Mandatory Fallback if `gh` is missing:** Run `python3 ~/.gemini/config/plugins/dev-factory/scripts/github_pr_helper.py create-pr --base main --title "<title>" --body-file <path>` (uses existing Git credentials / `osxkeychain` / `GH_TOKEN` via GitHub REST API without ever printing tokens).
     - Only stop and report a blocker if neither `gh` nor GitHub credentials exist on the machine.
   - **PR Title & Description:** Written in English, passed through the 2-pass **`humanizer`** skill, and verified with `python3 ~/.gemini/config/plugins/dev-factory/scripts/humanizer_lint.py <pr-body-file>` (exit code `0` required before calling `create-pr`).
8. **Monitor GitHub Actions / CI Checks Until 100% Green (Mandatory Before Notifying User):**
   - Watch all CI workflows until **100% green** using `gh pr checks --watch` OR `python3 ~/.gemini/config/plugins/dev-factory/scripts/github_pr_helper.py wait-checks`.
   - If any CI check fails, diagnose, fix on the same branch, commit, push, and re-verify until every check passes.
   - **NEVER notify the user for Checkpoint #3 while the PR is uncreated or any CI check is still pending or failing.**

## Human Checkpoint #3 (HARD STOP — Merge Ready)
Only after the PR exists on GitHub and all CI checks are confirmed green, report to the user:
- Branch name, prepared SemVer release (`vX.Y.Z` if Release Management is enabled), & **live PR link** (`https://github.com/<owner>/<repo>/pull/<number>`).
- Commit summary.
- Explicit list of **all GitHub Actions / CI checks confirmed 100% green** and confirmation that **zero merge conflicts remain**.
- **GitHub Repository Settings Sync Notice (`DF-002f`):** Surface any required GitHub ruleset or repository settings updates flagged in `04_QA_AND_SECURITY_REPORT.md` (new/renamed required CI jobs, visibility changes, GHCR package settings, or workflow permission changes) so the PO can update them alongside merging the PR — or explicitly confirm `GitHub Settings Sync: None required`.
- Explicit notice: **"PR is open and all CI checks are green — ready for your review and manual merge into `main`."**

Recommend starting a fresh conversation (or `/compact`) for the next sprint once merged.
