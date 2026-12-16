---
name: stage-05-hitl-retro
description: >-
  Dev Factory Stage 05 (Human-in-the-Loop Guided Validation & Process
  Improvement). Produces a 1-command startup and layperson-friendly Guided Test
  Script, runs fix loops when issues occur, updates LESSONS_LEARNED.md and
  upstream checklists, and waits at Human Checkpoint #2.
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
   - **Where to View Logs (Troubleshooting):** Exact 1-line command (or log path) so the user can view or copy error logs if any scenario fails, without reading source code.
   - **How to Stop:** Exact command to stop local services cleanly.
2. **Present to User (Human Checkpoint #2 — HARD STOP):**
   Share the Guided Test Script in the user's conversation language and wait for their validation results.

## When Issues or Adjustments Are Reported (Mandatory Feedback Loop)
1. **Fix the Product:** Route back to the affected Stage 03 sub-stage -> re-run Stage 04 (Security + Humanizer) -> re-present only the affected test steps.
2. **Fix the Process (Root-Cause Analysis):**
   For every real bug or mismatch that reached HITL, answer: *"Why did Stages 01–04 miss this?"*
3. **Persist the Lesson:**
   - Project-specific lesson -> append concise rule to `docs/ai-context/LESSONS_LEARNED.md`.
   - Universal lesson (applies to any software) -> log a proposal in `~/.gemini/config/plugins/dev-factory/docs/ai-context/AI_PROPOSALS.md` (and never push directly to `dev-factory`'s `main`; when you approve promoting it, evolve `dev-factory` via its own feature/chore branch, CI checks, and human-only PR merge).

## Exit Gate
- [ ] User explicitly confirms **Approved** on all HITL scenarios.
- [ ] Any bugs fixed, re-tested, and root causes recorded in `LESSONS_LEARNED.md`.
- [ ] Proceed to **Stage 06** to reconcile the full conversation fix history and final branch git diff across all project docs before opening the PR.
