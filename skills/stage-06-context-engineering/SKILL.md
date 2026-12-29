---
name: stage-06-context-engineering
description: >-
  Dev Factory Stage 06 (Context Engineering & AI-First Memory Sync). Updates
  compact AI-first memory files (PRODUCT, ARCHITECTURE, DESIGN, SECURITY,
  DELIVERIES, REGRESSION_MATRIX, LESSONS_LEARNED, BACKLOG, AI_PROPOSALS), syncs
  bilingual READMEs (EN + PT-BR) with humanizer, and trims temporary sprint
  noise to minimize tokens in future iterations.
---

# Stage 06 — Context Engineering & AI-First Memory Sync

**Role:** Context Engineer / Knowledge Ops.

## Goal
Keep the project's compressed "source of truth" in `docs/ai-context/` 100% accurate and token-lean so future sprints hydrate full knowledge in seconds without reading dozens of source files.

## Mandatory Procedure
1. **Post-HITL Full Reconciliation Audit (Required Before Editing Docs):**
   After HITL approval in Stage 05 and **before** entering Stage 07:
   - Review the **full conversation fix history**, including every bug fix, UI/copy tweak, config change, and contract adjustment made during Stages 03–05.
   - Inspect the **final branch git diff** against `main` (`git log origin/main..HEAD --oneline`, `git diff origin/main...HEAD --stat`, and key file diffs) so no last-minute HITL fix is missed.
   - Map every shipped change to the exact documentation files it affects.
2. **Reconcile Present-State Memory (AI-First, English, Replace Obsolete Info):**
   - `docs/ai-context/PRODUCT.md`: Update current capabilities and business rules to match the final branch diff (overwrite outdated rules; no dead history).
   - `docs/ai-context/ARCHITECTURE.md`: Update folder map, tech stack, active platform surfaces, `Release Management` setting, key entrypoints, data/API boundaries, observability, and locale/i18n/timezone standards.
   - `docs/ai-context/DESIGN.md` & `docs/ai-context/prototypes/` (if UI): Sync any finalized visual tokens, component patterns, or new platform surface overrides (`DF-008`). Whenever Stage `2.2b` produced an approved prototype (`DF-013`), archive **ONLY the winning approved prototype** cleanly into `docs/ai-context/prototypes/<surface-or-flow>.html` (verifying zero external tracking scripts, real secrets, or PII), delete rejected draft files from `docs/sprints/sprint-XX/prototypes/`, and update the `## 10. Approved Living Prototypes` index table in `DESIGN.md`.
   - `docs/ai-context/SECURITY.md`: Update `Repository Visibility` (`PUBLIC`/`PRIVATE`), auth model, secrets storage, security controls, and Legal & Compliance baseline (`DF-007`).
   - `docs/ai-context/LESSONS_LEARNED.md`: Confirm all Stage 05 HITL bug root causes and lessons are recorded concisely and accurately.
3. **Hindsight `Reflect` Pass (`DF-018` — Promote Recurring Lessons to Permanent Invariants):**
   - Review `docs/ai-context/LESSONS_LEARNED.md` alongside this sprint's fix history to identify **recurring failure classes** (2+ occurrences or high-severity root causes).
   - Consolidate those recurring lessons into permanent, actionable **Architectural Invariants** in `docs/ai-context/ARCHITECTURE.md` (or `SECURITY.md` / `DESIGN.md` when security or visual), and promote any Stage 02 Multi-Path Decision Matrix winner (`DF-017`) into the `ADR Log`.
   - Prune obsolete or superseded lessons so `LESSONS_LEARNED.md` stays crisp and high-signal.
4. **Reconcile Past-State Ledger & Living Regression Matrix (1:1 Parity):**
   - `docs/ai-context/DELIVERIES.md`: Append a compact entry for Sprint XX reflecting the exact final shipped state (date, branch, shipped features, key files, major decisions).
   - `docs/ai-context/REGRESSION_MATRIX.md` (`DF-009`): Append a row for **every** newly shipped feature in `DELIVERIES.md` with its permanent automated test file/command, CI job, and verification date, plus any Bug-First Red-Green regression tests added during HITL. Verify **strict 1:1 parity** between `DELIVERIES.md` and `REGRESSION_MATRIX.md`.
5. **Reconcile Future-State Queues:**
   - `docs/ai-context/BACKLOG.md`: Mark Sprint XX items as `DONE` (do NOT add unapproved items or reorder remaining items; pass any new text through `humanizer`).
   - `docs/ai-context/AI_PROPOSALS.md`: Consolidate any new ideas/refactors captured during Sprint XX (ready for Stage 01 committee review next cycle).
6. **Reconcile Professional Bilingual READMEs (`DF-011` + `archify-diagrams` + Mandatory `humanizer_lint.py`):**
   - Update `README.md` (English, primary) and `README.pt-BR.md` (Portuguese, secondary) to reflect every final user-visible feature, multi-OS Quick Start command, config/env variable, project layout, test/CI command, and license/contributing footer. *(Note: final SemVer bump, `CHANGELOG.md` / `CHANGELOG.pt-BR.md`, and the latest-3 `Recent Releases` / `Versões Recentes` entries are finalized immediately next in **Stage 07** by `release-manager` when `Release Management: ENABLED`.)*
   - Update architecture or workflow diagrams via `skills/archify-diagrams/SKILL.md` (exported SVG/PNG in `docs/assets/` or clean GitHub-native Mermaid fallback) whenever architecture changed.
   - Ensure cross-language links remain intact at the top of both files, apply the 2-pass `humanizer` skill, and run `python3 ~/.gemini/config/plugins/dev-factory/scripts/humanizer_lint.py README.md README.pt-BR.md docs/ai-context/BACKLOG.md` verifying exit code `0`.
7. **Token Hygiene & Optional Session Handoff (`DF-017`):**
   - Keep `docs/ai-context/*.md` crisp and non-redundant. Remove scratch/temporary files that don't belong in version control. If pausing before Stage 07 or handing off to a new conversation, generate a compact `SESSION_HANDOFF.md` from `templates/sprint/SESSION_HANDOFF.md`.

## Exit Gate
- [ ] Full conversation fix history and final branch git diff (`origin/main...HEAD`) were reviewed before finalizing docs.
- [ ] All affected `docs/ai-context/` files (`PRODUCT.md`, `ARCHITECTURE.md`, `DESIGN.md` if UI, `SECURITY.md`, `DELIVERIES.md`, `REGRESSION_MATRIX.md`, `LESSONS_LEARNED.md`, `BACKLOG.md`, `AI_PROPOSALS.md`) accurately reflect the exact final software state.
- [ ] `REGRESSION_MATRIX.md` has 1:1 coverage for every shipped feature in `DELIVERIES.md`.
- [ ] If Stage `2.2b` ran, only the winning approved prototype is archived in `docs/ai-context/prototypes/` and indexed in `DESIGN.md` (rejected drafts removed).
- [ ] `README.md` (EN) and `README.pt-BR.md` (PT-BR) are synced, linked, match `DF-011`, and pass `scripts/humanizer_lint.py` (exit code `0`).
- [ ] Proceed to **Stage 07 (Git, Release Manager, PR & CI Specialist)**.
