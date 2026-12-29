---
name: stage-01-intake-backlog
description: >-
  Dev Factory Stage 01 (Living Intake, Auto Git/PR Preflight, Governance
  Fallback Check, 5-Discipline Committee Review, Backlog Prioritization &
  Conflict Check). Run whenever starting a new sprint, receiving new user
  requests/feedback, or triaging AI_PROPOSALS.md. Ends at Human Checkpoint #1.
---

# Stage 01 — Intake, Backlog & Conflict Check

**Role:** 5-Discipline Committee (**Product + Engineering + Security + UX/UI + Legal & Compliance**).

## Mandatory Procedure
0. **Automatic Git & GitHub PR Preflight (`DF-010` — NEVER Ask the User):**
   - Before reading context or planning a new sprint, run:
     ```bash
     python3 ~/.gemini/config/plugins/dev-factory/scripts/github_pr_helper.py preflight
     ```
     (Or `git fetch origin --prune` + `gh pr list --state open` if `gh` is configured.)
   - **If open PRs exist (exit code `3`):** List every open PR with its `#number`, title, branch, draft status, and URL, and **PAUSE** asking the human PO to finish/merge or close them first. Never merge PRs yourself.
   - **If working tree is dirty or `main` diverged (exit code `2`):** Report the exact local git blocker safely without discarding work.
   - **If zero PRs are open (exit code `0`):** Local `main` is fast-forwarded to `origin/main` automatically — proceed without interrupting the user.
1. **Hydrate Context & Verify Governance Settings (Low Tokens):**
   - Read ONLY `docs/ai-context/PRODUCT.md`, `ARCHITECTURE.md`, `SECURITY.md`, `DESIGN.md` (if present), `DELIVERIES.md`, `REGRESSION_MATRIX.md`, `BACKLOG.md`, `AI_PROPOSALS.md`, and `LESSONS_LEARNED.md`. Do NOT crawl the full codebase unless a specific conflict requires verifying a file.
   - **Governance Fallback Check (`DF-014` & `DF-016`):** Check whether `Repository Visibility` (`PUBLIC` | `PRIVATE`) is explicitly set in `docs/ai-context/SECURITY.md` AND whether `Release Management` (`ENABLED` | `DISABLED`) is explicitly set in `docs/ai-context/ARCHITECTURE.md`. If either is missing or still a placeholder (e.g., an older repo entering Stage 01), include asking the PO in Human Checkpoint #1 so it is locked before Stage 02.
2. **Collect All Inputs (+ Optional Grill-Me Ambiguity Check):**
   - New user requests, user feedback, bug reports, or priority changes.
   - Pending items in `docs/ai-context/AI_PROPOSALS.md` from previous sprints.
   - If a new request has open design, platform, or compliance ambiguities, briefly interrogate one decision branch at a time (**Grill-Me mode**) before locking scope.
3. **Impact, Conflict & 5-Discipline Committee Check (Mandatory):**
   For every incoming item (user or AI proposal), explicitly review across all 5 roles:
   - **Product & Conflict Check:** Does it contradict or alter any existing rule in `PRODUCT.md`, `ARCHITECTURE.md`, `SECURITY.md`, `DESIGN.md`, or shipped features in `DELIVERIES.md`? If YES, surface the exact conflict and propose resolution options.
   - **Engineering:** Feasibility, dependencies, and regression impact against `REGRESSION_MATRIX.md`.
   - **Security (`DF-014` & `DF-015`):** Initial threat surface, trust boundaries, auth/secrets impact, third-party skill risks, and Public-Repo Hardening requirements when `Repository Visibility: PUBLIC`.
   - **UX/UI (`DF-008`):** Screen flow friction, multi-platform consistency (`DESIGN.md`), and multi-language (`DF-012`) impact (or `N/A` if no UI).
   - **Legal & Compliance (`DF-007`):** Evaluate the Legal Trigger Matrix in `skills/legal-compliance/SKILL.md` (mandatory on `PUBLIC` repositories or when touching OSS licenses, LGPD/GDPR personal data, third-party API/scraping ToS, copyright/IP, legal notices). If ANY trigger fires, run the Legal & Compliance review now and surface risks; if none fire, record `N/A (no legal triggers)`.
4. **Committee Triage & Sequencing:**
   - Recommend where each item should fit in `BACKLOG.md` (considering technical dependencies, risk, and value).
   - For `AI_PROPOSALS.md` items, clearly label each with: **Recommendation** (`Accept & Schedule`, `Defer`, or `Discard`) and **Why**.
   - Slice the top priority into a **vertical, end-to-end testable sprint** (never a "big bang" or untestable backend-only slice unless impossible).
5. **Draft Sprint Scope Artifact:**
   Prepare `docs/sprints/sprint-XX/01_SCOPE.md` (in English) with:
   - Preflight status, Goal, 5-Discipline Committee summary, in-scope items, explicit out-of-scope items, conflicts resolved, and plain-language Acceptance Criteria.
6. **Humanizer Check on Backlog:**
   Ensure all proposed `BACKLOG.md` descriptions pass the `humanizer` skill (`scripts/humanizer_lint.py`).

## Human Checkpoint #1 (HARD STOP)
Present to the user (in their conversation language):
1. Any missing governance settings (`PUBLIC` vs. `PRIVATE` repository; `Release Management: ENABLED | DISABLED`) and any **conflicts** found with existing features/rules (including Legal or UX/UI risks).
2. **5-Discipline Committee recommendations** on new requests + `AI_PROPOSALS.md` items.
3. Proposed updated **`BACKLOG.md` order** and **Sprint XX scope + Acceptance Criteria**.

**STOP and wait for explicit PO approval.**
Only after approval:
- Record confirmed governance settings in `SECURITY.md` / `ARCHITECTURE.md` (if updated) and commit the approved order to `docs/ai-context/BACKLOG.md`.
- Clear triaged items from `docs/ai-context/AI_PROPOSALS.md`.
- Finalize `docs/sprints/sprint-XX/01_SCOPE.md` and proceed to **Stage 02**.
