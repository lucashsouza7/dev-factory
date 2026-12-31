---
name: fast-track-hotfix
description: >-
  Dev Factory Fast-Track mode for urgent bugs or micro-adjustments. Runs
  automatic Git/PR preflight to create an isolated fix/ branch, enforces
  Bug-First Red-Green tests, 3-Strike debugging circuit breaker, Security &
  Humanizer gates, quick HITL, context, REGRESSION_MATRIX & PATCH release sync,
  and human-only PR merge while skipping heavy sprint planning ceremonies.
---

# Fast-Track Hotfix Mode

Use ONLY for urgent bugs, broken flows, or tiny copy/style fixes where full Stage 01–02 sprint ceremonies would be overkill.

## Mandatory Procedure
1. **Confirm Scope, Prior Lessons & Automatic Preflight Branch (`DF-010` + `DF-002a`):**
   - Before editing any code, read `docs/ai-context/LESSONS_LEARNED.md`, `docs/ai-context/ARCHITECTURE.md` (Architectural Invariants), `docs/ai-context/SECURITY.md` (`Repository Visibility`), and `docs/ai-context/PRODUCT.md` so prior pitfalls, invariants, and Public-Repo Hardening rules are never violated.
   - State the bug/fix in 3 lines and verify no conflict with `docs/ai-context/PRODUCT.md`.
   - Run automatic preflight to verify zero open PRs, fast-forward `main`, and create an isolated branch from `origin/main` (NEVER edit on `main`):
     ```bash
     python3 ~/.gemini/config/plugins/dev-factory/scripts/github_pr_helper.py preflight --create-branch fix/<short-slug>
     ```
     If open PRs exist (exit code `3`), list them and pause for the PO before branching.
2. **Bug-First Red-Green Minimal Fix (`ponytail-minimalism` + `DF-009`):**
   - First write a **failing automated test (RED)** reproducing the bug.
   - Implement the smallest safe fix in English.
   - Run the new test AND the **full cumulative regression suite** from `docs/ai-context/REGRESSION_MATRIX.md` (fresh output after final edit — **Verification-Before-Completion**).
   - **3-Strike Circuit Breaker:** If 2–3 fix attempts fail consecutively, STOP and surface the root architectural blocker instead of blindly patching.
3. **Quick Quality Gates (Stage 04):**
   - Check security (no leaked secrets, safe input handling, plus `scripts/git_privacy_hygiene.py audit` when `Repository Visibility: PUBLIC`) and legal triggers (`DF-007`, if touching deps/data/ToS).
   - Apply `humanizer` to any modified user-facing text, run `scripts/humanizer_lint.py` on any modified user-facing Markdown/PR body (exit code `0`), and verify locale/i18n/visual consistency (`DESIGN.md`) if UI changed.
4. **Quick HITL (Checkpoint):**
   - Give the user a 2–3 step verification guide and wait for approval.
   - Record root cause in `docs/ai-context/LESSONS_LEARNED.md` so the bug class never recurs.
5. **Context, PATCH Release & PR (Stages 06–07):**
   - Log the fix in `docs/ai-context/DELIVERIES.md`, add/update the regression test row in `docs/ai-context/REGRESSION_MATRIX.md`, and update `PRODUCT.md`/`ARCHITECTURE.md` if behavior changed.
   - When `Release Management: ENABLED` in `ARCHITECTURE.md`, invoke `release-manager` (`skills/release-management/SKILL.md`) to prepare a `PATCH` bump across manifest(s), `CHANGELOG.md`, `CHANGELOG.pt-BR.md`, and top-3 README releases, verifying `humanizer_lint.py` and `release_notes_helper.py verify`.
   - Commit (`fix(...): ...`), push branch, create the humanized PR automatically (`gh pr create` or `scripts/github_pr_helper.py create-pr`), wait until **100% of GitHub Actions checks pass** (`gh pr checks --watch` or `scripts/github_pr_helper.py wait-checks`), and ONLY THEN **STOP for human-only merge** (never ask the user to open the PR manually).
