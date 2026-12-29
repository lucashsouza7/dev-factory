---
name: stage-03-build-orchestrator
description: >-
  Dev Factory Stage 03 (Multi-Agent Engineering in an Isolated Branch). Runs
  automatic Git/PR preflight to create a dedicated branch from origin/main,
  then orchestrates only the required sub-stages (Infra/Data, Backend,
  Frontend/CLI, Integration, Automated QA) strictly synced via CONTRACT.md and
  DESIGN.md with Scope Guard, cumulative regression, and minimalism enforced.
---

# Stage 03 — Multi-Agent Engineering (Branch-Isolated)

**Role:** Engineering Orchestrator coordinating specialized subagents.

## Pre-Build Guardrails (Mandatory)
0. **Verify Prototype Approval Gate (`DF-013`):** If Stage `2.2b` applied (new UI screens, new platform surfaces, or UI redesign), confirm `docs/sprints/sprint-XX/02_PROTOTYPE_REVIEW.md` is explicitly `APPROVED` by the PO before creating code edits. Never code unapproved UI designs.
1. **Automatic Git/PR Preflight & Branch Creation (`DF-010` — NEVER Ask the User):**
   Before editing any code file, run:
   ```bash
   python3 ~/.gemini/config/plugins/dev-factory/scripts/github_pr_helper.py preflight --create-branch feat/sprint-XX-<short-slug>
   ```
   (Use `fix/<short-slug>` or `chore/<short-slug>` when appropriate. Never edit directly on `main`/`master`.)
   - If open PRs exist (exit code `3`), STOP and list them for the PO to finish/merge first.
   - If zero PRs are open and the worktree is clean (exit code `0`), `main` is synced and the new branch is created from `origin/main` automatically.
2. **Apply `ponytail-minimalism`:** Write the smallest, cleanest diff that fulfills `02_CONTRACT_AND_SECURITY.md`.
3. **Enforce Scope Guard:** If any subagent spots a nice-to-have refactor or extra feature outside `01_SCOPE.md`, **do NOT implement it**. Append it to `docs/ai-context/AI_PROPOSALS.md` with category, rationale, and suggested sprint timing.
4. **English-Only:** All code, identifiers, comments, logs, and tests in English.
5. **3-Strike Root-Cause Circuit Breaker, Optional Critical-Domain TDD & Verification-Before-Completion:**
   - Never claim a sub-stage, build, or test passes without executing the actual command *after the final edit* and recording real output.
   - If `02_CONTRACT_AND_SECURITY.md` enables **Critical-Domain TDD (`DF-017`)** for high-risk modules (auth, billing, parsers, state machines, migrations), write failing specification tests first (Red -> Green -> Refactor) before implementing those modules.
   - If a bug or failing test persists after 2–3 fix attempts, **STOP** blind patching, trace the root cause systematically, and re-evaluate `02_CONTRACT_AND_SECURITY.md` before writing another edit.
6. **Live Docs & Concise Tool-Output Discipline (`DF-018` — 100% MIT, Zero ELv2):**
   - For library/framework API lookups, prefer optional `upstash/context7` MCP (`resolve-library-id` -> `query-docs` with tight queries) with automatic graceful fallback to `search_web` / official docs when Context7 is unavailable.
   - Keep command outputs compact: use bounded flags (`--short`, `-q`, `--stat`, `tail -n`), redirect verbose test/build dumps to temporary scratch logs rather than flooding the context window, and return crisp structured summaries in `03_HANDOFF_*.md`.

## Sub-Stages (Run Only Those Declared in Stage 02.1)

- **3.1 Infra & Data:** Docker, DB schema/migrations (with safe rollback), seed data for 1-command HITL, and any GitHub Actions (running the full cumulative regression suite) / `.gitignore` updates from Stage 02.1.
- **3.2 Backend (`backend-engineer`):** Implement business logic, APIs, agents, structured logging (matching the Observability Contract; zero raw debug `print`/`console.log`), and unit tests strictly matching `02_CONTRACT_AND_SECURITY.md`. Write `docs/sprints/sprint-XX/03_HANDOFF_BACK.md`.
- **3.3 Frontend / CLI (`frontend-engineer` + `ux-ui-designer` alignment):**
  - Strictly enforce `docs/ai-context/DESIGN.md` tokens, typography, spacing, grid, component states (`default`, `hover`, `focus-visible`, `disabled`, `loading`, `empty`, `error`), active platform surface constraints (`DF-008`), AND the PO-approved prototype layout, flows, and Performance-by-Design budget in `02_PROTOTYPE_REVIEW.md` (`DF-013`). Never copy throwaway prototype HTML directly into production `src/`.
  - Enforce explicit UI locale/date/timezone formatting (`DF-005`: zero mixed-language UI/date outputs; admin/technical timestamps as `YYYY-MM-DD HH:MM:SS <TZ>` in detected local timezone).
  - For multi-language apps (`DF-012`), enforce 100% translation-key and placeholder parity (zero hardcoded UI strings or raw keys) and expansion-resilient layouts across viewports.
  - May run in parallel with 3.2. Write `docs/sprints/sprint-XX/03_HANDOFF_FRONT.md`.
- **3.4 Integration (`qa-integrator`):** Read both handoffs + `02_CONTRACT_AND_SECURITY.md`, wire Front <-> Back <-> Infra end-to-end, and verify zero contract drift (payloads, SSE, error handling, structured logs with `correlation_id`, locale/timezone & i18n rendering, 1-command startup, and 1-command log inspection).
- **3.5 Automated QA & Cumulative Regression (`qa-integrator`):**
  - Run linters, type checks, unit tests, integration/E2E tests, AND the **entire cumulative regression & smoke suite** in `docs/ai-context/REGRESSION_MATRIX.md` (never only new sprint tests!).
  - Confirm happy and error paths emit clean structured logs without leaking secrets or stack traces.
  - Confirm automated tests verify `DF-005` locale/timezone consistency AND, for multi-language apps (`DF-012`), verify 100% translation-key/placeholder parity, longest-locale layout stability across `375px`/`768px`/`1280px+`, and functional/live-switch parity in every supported locale.
  - Record fresh command outputs and **per-feature PASS evidence** mapped 1:1 to `REGRESSION_MATRIX.md` in `docs/sprints/sprint-XX/04_QA_AND_SECURITY_REPORT.md` (QA section).

## Subagent Synchronization Rule
- Pass each subagent ONLY: `02_CONTRACT_AND_SECURITY.md`, `DESIGN.md` and `02_PROTOTYPE_REVIEW.md` (for frontend/UX, plus the approved prototype HTML path on demand), `REGRESSION_MATRIX.md` (for QA), `LESSONS_LEARNED.md`, and the exact file paths it owns. Do not dump the whole repo.
- If a subagent discovers a contract flaw, pause and update `02_CONTRACT_AND_SECURITY.md` first so all other subagents stay aligned.

## Exit Gate
- [ ] All work is on a dedicated feature/fix branch created via preflight (never `main`).
- [ ] All active sub-stages completed with handoffs written and fresh verification output recorded.
- [ ] Full cumulative regression suite (`REGRESSION_MATRIX.md`), lint, and i18n/locale tests pass with per-feature evidence recorded.
- [ ] Out-of-scope ideas logged in `AI_PROPOSALS.md` (not implemented).
- [ ] Proceed to **Stage 04**.
