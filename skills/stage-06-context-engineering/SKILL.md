---
name: stage-06-context-engineering
description: >-
  Dev Factory Stage 06 (Context Engineering & AI-First Memory Sync). Updates
  compact AI-first memory files (PRODUCT, ARCHITECTURE, SECURITY, DELIVERIES,
  BACKLOG, AI_PROPOSALS), syncs bilingual READMEs (EN + PT-BR) with humanizer,
  and trims temporary sprint noise to minimize tokens in future iterations.
---

# Stage 06 — Context Engineering & AI-First Memory Sync

**Role:** Context Engineer / Knowledge Ops.

## Goal
Keep the project's compressed "source of truth" in `docs/ai-context/` 100% accurate and token-lean so future sprints hydrate full knowledge in seconds without reading dozens of source files.

## Mandatory Procedure
1. **Post-HITL Full Reconciliation Audit (Required Before Editing Docs):**
   After HITL approval in Stage 05 and **before** entering Stage 07:
   - Review the **full conversation fix history**, including every bug fix, UI/copy tweak, config change, and contract adjustment made during Stage 03–05.
   - Inspect the **final branch git diff** against `main` (`git log origin/main..HEAD --oneline`, `git diff origin/main...HEAD --stat`, and key file diffs) so no last-minute HITL fix is missed.
   - Map every shipped change to the exact documentation files it affects.
2. **Reconcile Present-State Memory (AI-First, English, Replace Obsolete Info):**
   - `docs/ai-context/PRODUCT.md`: Update current capabilities and business rules to match the final branch diff (overwrite outdated rules; no dead history).
   - `docs/ai-context/ARCHITECTURE.md`: Update folder map, tech stack, key entrypoints, data/API boundaries, observability, and locale/timezone standards.
   - `docs/ai-context/SECURITY.md`: Update auth model, secrets storage, and new security controls.
   - `docs/ai-context/LESSONS_LEARNED.md`: Confirm all Stage 05 HITL bug root causes and lessons are recorded concisely and accurately.
3. **Reconcile Past-State Ledger:**
   - `docs/ai-context/DELIVERIES.md`: Append a compact entry for Sprint XX reflecting the exact final shipped state (date, branch, shipped features, key files, major decisions).
4. **Reconcile Future-State Queues:**
   - `docs/ai-context/BACKLOG.md`: Mark Sprint XX items as `DONE` (do NOT add unapproved items or reorder remaining items; pass any new text through `humanizer`).
   - `docs/ai-context/AI_PROPOSALS.md`: Consolidate any new ideas/refactors captured during Sprint XX (ready for Stage 01 committee review next cycle).
5. **Reconcile Bilingual READMEs (Mandatory `humanizer`):**
   - Update `README.md` (English, primary) and `README.pt-BR.md` (Portuguese, secondary) to reflect every final user-visible feature, setup command, or architecture change.
   - Ensure cross-language links remain intact at the top of both files and both pass the `humanizer` skill.
6. **Token Hygiene:**
   - Keep `docs/ai-context/*.md` crisp and non-redundant. Remove scratch/temporary files that don't belong in version control.

## Exit Gate
- [ ] Full conversation fix history and final branch git diff (`origin/main...HEAD`) were reviewed before finalizing docs.
- [ ] All affected `docs/ai-context/` files (`PRODUCT.md`, `ARCHITECTURE.md`, `SECURITY.md`, `DELIVERIES.md`, `LESSONS_LEARNED.md`, `BACKLOG.md`, `AI_PROPOSALS.md`) accurately reflect the exact final software state.
- [ ] `README.md` (EN) and `README.pt-BR.md` (PT-BR) are synced, linked, and humanized.
- [ ] Proceed to **Stage 07 (Git, PR & CI Specialist)**.
