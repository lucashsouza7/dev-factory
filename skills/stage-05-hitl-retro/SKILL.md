---
name: stage-05-hitl-retro
description: >-
  Dev Factory Stage 05 (Human-in-the-Loop Guided Validation & Process
  Improvement). Produces a 1-command startup, Existing-Flow Smoke Check,
  Multi-Language Switching Check, and layperson Guided Test Script; runs
  Bug-First Red-Green fix loops with a 3-Strike Circuit Breaker, updates
  LESSONS_LEARNED.md, and waits at Human Checkpoint #2.
---

# Stage 05 — Guided HITL Validation & Continuous Learning

**Role:** QA Facilitator & Process Improvement Lead.

## Mandatory Procedure
1. **Build the Guided Test Script (`docs/sprints/sprint-XX/05_HITL_TEST_GUIDE.md`):**
   Write for a **non-technical Product Owner** (never ask the user to read code):
   - **One-Command Start:** Exact command to launch the app + URL to open + any pre-seeded test data/credentials.
   - **Numbered Click-by-Click Scenarios:** Mapped 1:1 to every Acceptance Criterion in `01_SCOPE.md`:
     - *Action:* Exact button/input/command.
     - *Expected Result:* Exact visible behavior.
   - **Edge / Error Check:** 1–2 quick negative tests (e.g., invalid input shows clean humanized message).
   - **Existing-Flow Smoke Check (`DF-009`):** Whenever Stage 02 flagged `Shared Core Paths Changed = YES`, include 1–3 quick clicks covering critical previously shipped flows from `REGRESSION_MATRIX.md`.
   - **Multi-Language Switching Check (`DF-012`):** Whenever the sprint touches multi-language UI, include a quick live language-switching check confirming instant updates, zero mixed languages, and intact layout.
   - **Where to View Logs (Troubleshooting):** Exact 1-line command (or log path) so the user can view or copy error logs if any scenario fails, without reading source code.
   - **How to Stop:** Exact command to stop local services cleanly.
2. **Present to User (Human Checkpoint #2 — HARD STOP):**
   Share the Guided Test Script in the user's conversation language and wait for their validation results.

## When Issues or Adjustments Are Reported (Mandatory Feedback Loop)
1. **Bug-First Red-Green Fix + 3-Strike Circuit Breaker:**
   - First trace the root cause and write a **failing automated test (RED)** that reproduces the reported bug.
   - Route back to the affected Stage 03 sub-stage, apply the minimal clean fix, prove the new test and the **full cumulative regression suite (`REGRESSION_MATRIX.md`)** turn **GREEN** (fresh run after final edit), and link the new regression test in `REGRESSION_MATRIX.md`.
   - **3-Strike Circuit Breaker:** If 2–3 fix attempts fail consecutively, **STOP** patching symptoms, re-examine the contract/architecture, and report the root cause to the PO before another edit.
   - Re-run Stage 04 gates -> re-present only the affected HITL steps.
2. **Fix the Process (Root-Cause Analysis):**
   For every real bug or mismatch that reached HITL, answer: *"Why did Stages 01–04 miss this?"*
3. **Persist the Lesson:**
   - Project-specific lesson -> append concise rule to `docs/ai-context/LESSONS_LEARNED.md`.
   - Universal lesson (applies to any software) -> log a proposal in `~/.gemini/config/plugins/dev-factory/docs/ai-context/AI_PROPOSALS.md` (never push directly to `dev-factory`'s `main`; evolve `dev-factory` via its own feature/chore branch, CI checks, and human-only PR merge).

## Exit Gate
- [ ] User explicitly confirms **Approved** on all HITL scenarios (including smoke & i18n checks when applicable).
- [ ] Any bugs fixed via Bug-First Red-Green, re-tested against the cumulative suite, and root causes recorded in `LESSONS_LEARNED.md`.
- [ ] Proceed to **Stage 06** to reconcile the full conversation fix history and final branch git diff across all project docs before opening the PR.
