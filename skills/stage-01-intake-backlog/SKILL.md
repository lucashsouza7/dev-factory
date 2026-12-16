---
name: stage-01-intake-backlog
description: >-
  Dev Factory Stage 01 (Living Intake, Committee Review, Backlog Prioritization
  & Conflict Check). Run whenever starting a new sprint, receiving new user
  requests/feedback, or triaging AI_PROPOSALS.md. Ends at Human Checkpoint #1.
---

# Stage 01 — Intake, Backlog & Conflict Check

**Role:** Product + Engineering + Security Committee.

## Mandatory Procedure
1. **Hydrate Context (Low Tokens):**
   Read ONLY `docs/ai-context/PRODUCT.md`, `ARCHITECTURE.md`, `DELIVERIES.md`, `BACKLOG.md`, `AI_PROPOSALS.md`, and `LESSONS_LEARNED.md`. Do NOT crawl the full codebase unless a specific conflict requires verifying a file.
2. **Collect All Inputs:**
   - New user requests, user feedback, bug reports, or priority changes.
   - Pending items in `docs/ai-context/AI_PROPOSALS.md` from previous sprints.
3. **Impact & Conflict Check (Mandatory):**
   For every incoming item (user or AI proposal), explicitly check:
   - Does it contradict or alter any existing rule in `PRODUCT.md`, `ARCHITECTURE.md`, `SECURITY.md`, or shipped features in `DELIVERIES.md`?
   - If YES, surface the exact conflict and propose clear resolution options.
4. **Committee Triage & Sequencing:**
   - Recommend where each item should fit in `BACKLOG.md` (considering technical dependencies, risk, and value).
   - For `AI_PROPOSALS.md` items, clearly label each with: **Recommendation** (`Accept & Schedule`, `Defer`, or `Discard`) and **Why**.
   - Slice the top priority into a **vertical, end-to-end testable sprint** (never a "big bang" or untestable backend-only slice unless impossible).
5. **Draft Sprint Scope Artifact:**
   Prepare `docs/sprints/sprint-XX/01_SCOPE.md` (in English) with:
   - Goal, in-scope items, explicit out-of-scope items, conflicts resolved, and plain-language Acceptance Criteria.
6. **Humanizer Check on Backlog:**
   Ensure all proposed `BACKLOG.md` descriptions pass the `humanizer` skill.

## Human Checkpoint #1 (HARD STOP)
Present to the user (in their conversation language):
1. Any **conflicts** found with existing features/rules.
2. **Committee recommendations** on new requests + `AI_PROPOSALS.md` items.
3. Proposed updated **`BACKLOG.md` order** and **Sprint XX scope + Acceptance Criteria**.

**STOP and wait for explicit PO approval.**
Only after approval:
- Commit the approved order to `docs/ai-context/BACKLOG.md`.
- Clear triaged items from `docs/ai-context/AI_PROPOSALS.md`.
- Finalize `docs/sprints/sprint-XX/01_SCOPE.md` and proceed to **Stage 02**.
