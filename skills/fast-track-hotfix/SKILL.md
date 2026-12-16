---
name: fast-track-hotfix
description: >-
  Dev Factory Fast-Track mode for urgent bugs or micro-adjustments. Keeps
  isolated fix/ branch, automated tests, Security & Humanizer gates, quick
  HITL, context sync, and human-only PR merge while skipping heavy sprint
  planning ceremonies.
---

# Fast-Track Hotfix Mode

Use ONLY for urgent bugs, broken flows, or tiny copy/style fixes where full Stage 01–02 sprint ceremonies would be overkill.

## Mandatory Procedure
1. **Confirm Scope & Branch:**
   - State the bug/fix in 3 lines and verify no conflict with `docs/ai-context/PRODUCT.md`.
   - Create isolated branch `fix/<short-slug>` from latest `main` (NEVER edit on `main`).
2. **Minimal Fix & Tests (`ponytail-minimalism`):**
   - Implement the smallest safe fix in English.
   - Add a regression test proving the bug is fixed and run existing tests.
3. **Quick Quality Gates (Stage 04):**
   - Check security (no leaked secrets, safe input handling).
   - Apply `humanizer` to any modified user-facing text.
4. **Quick HITL (Checkpoint):**
   - Give the user a 2–3 step verification guide and wait for approval.
   - Record root cause in `docs/ai-context/LESSONS_LEARNED.md` so the bug class never recurs.
5. **Context Sync & PR (Stages 06–07):**
   - Log the fix in `docs/ai-context/DELIVERIES.md` (and update `PRODUCT.md`/`ARCHITECTURE.md` if behavior changed).
   - Commit (`fix(...): ...`), push branch, open humanized PR, confirm GitHub Actions pass, and **STOP for human-only merge**.
