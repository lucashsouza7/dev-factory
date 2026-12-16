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
1. **Update Present-State Memory (AI-First, English, Replace Obsolete Info):**
   - `docs/ai-context/PRODUCT.md`: Update current capabilities and business rules (overwrite outdated rules; no dead history).
   - `docs/ai-context/ARCHITECTURE.md`: Update folder map, tech stack, key entrypoints, and data/API boundaries.
   - `docs/ai-context/SECURITY.md`: Update auth model, secrets storage, and new security controls.
   - `docs/ai-context/LESSONS_LEARNED.md`: Confirm any Stage 05 lessons are concise and actionable.
2. **Update Past-State Ledger:**
   - `docs/ai-context/DELIVERIES.md`: Append a compact entry for Sprint XX (date, branch, shipped features, key files, major decisions).
3. **Update Future-State Queues:**
   - `docs/ai-context/BACKLOG.md`: Mark Sprint XX items as `DONE` (do NOT add unapproved items or reorder remaining items; pass any new text through `humanizer`).
   - `docs/ai-context/AI_PROPOSALS.md`: Consolidate any new ideas/refactors captured during Sprint XX (ready for Stage 01 committee review next cycle).
4. **Sync Bilingual READMEs (Mandatory `humanizer`):**
   - Update `README.md` (English, primary) and `README.pt-BR.md` (Portuguese, secondary) to reflect user-visible features, setup commands, or architecture changes.
   - Ensure cross-language links remain intact at the top of both files and both pass the `humanizer` skill.
5. **Token Hygiene:**
   - Keep `docs/ai-context/*.md` crisp and non-redundant. Remove scratch/temporary files that don't belong in version control.

## Exit Gate
- [ ] All `docs/ai-context/` files accurately reflect the shipped state.
- [ ] `README.md` (EN) and `README.pt-BR.md` (PT-BR) are synced, linked, and humanized.
- [ ] Proceed to **Stage 07 (Git, PR & CI Specialist)**.
