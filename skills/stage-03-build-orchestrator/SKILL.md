---
name: stage-03-build-orchestrator
description: >-
  Dev Factory Stage 03 (Multi-Agent Engineering in an Isolated Branch). Creates
  a dedicated Git branch before coding, then orchestrates only the required
  sub-stages (Infra/Data, Backend, Frontend/CLI, Integration, Automated QA)
  strictly synced via CONTRACT.md with Scope Guard and minimalism enforced.
---

# Stage 03 — Multi-Agent Engineering (Branch-Isolated)

**Role:** Engineering Orchestrator coordinating specialized subagents.

## Pre-Build Guardrails (Mandatory)
1. **Create Separate Branch FIRST:**
   Before editing any code file, create and switch to a clean branch from latest `main` (e.g., `feat/sprint-XX-<short-slug>` or `fix/<short-slug>`). Never edit directly on `main`.
2. **Apply `ponytail-minimalism`:** Write the smallest, cleanest diff that fulfills `02_CONTRACT_AND_SECURITY.md`.
3. **Enforce Scope Guard:** If any subagent spots a nice-to-have refactor or extra feature outside `01_SCOPE.md`, **do NOT implement it**. Append it to `docs/ai-context/AI_PROPOSALS.md` with category, rationale, and suggested sprint timing.
4. **English-Only:** All code, identifiers, comments, logs, and tests in English.

## Sub-Stages (Run Only Those Declared in Stage 02.1)

- **3.1 Infra & Data:** Docker, DB schema/migrations (with safe rollback), seed data for 1-command HITL, and any GitHub Actions / `.gitignore` updates from Stage 02.1.
- **3.2 Backend (`backend-engineer`):** Implement business logic, APIs, agents, structured logging (matching the Observability Contract; zero raw debug `print`/`console.log`), and unit tests strictly matching `02_CONTRACT_AND_SECURITY.md`. Write `docs/sprints/sprint-XX/03_HANDOFF_BACK.md`.
- **3.3 Frontend / CLI (`frontend-engineer`):** Implement UI/CLI flows, states, explicit UI locale/date/timezone formatting (zero mixed-language UI/date outputs; admin/technical timestamps as `YYYY-MM-DD HH:MM:SS <TZ>` in the user's detected local timezone), and component/UI tests strictly matching `02_CONTRACT_AND_SECURITY.md`. May run in parallel with 3.2. Write `docs/sprints/sprint-XX/03_HANDOFF_FRONT.md`.
- **3.4 Integration (`qa-integrator`):** Read both handoffs + `02_CONTRACT_AND_SECURITY.md`, wire Front <-> Back <-> Infra end-to-end, and verify zero contract drift (payloads, SSE, error handling, structured logs with `correlation_id`, locale/timezone rendering, 1-command startup, and 1-command log inspection).
- **3.5 Automated QA (`qa-integrator`):** Run unit tests, integration/E2E tests, linters, AND regression tests for previously shipped features (`DELIVERIES.md`), confirming happy and error paths emit clean structured logs and verifying automated tests cover UI language/locale consistency (no mixed-language dates or copy) and `YYYY-MM-DD HH:MM:SS <TZ>` local-timezone timestamps. Record command outputs in `docs/sprints/sprint-XX/04_QA_AND_SECURITY_REPORT.md` (QA section).

## Subagent Synchronization Rule
- Pass each subagent ONLY: `02_CONTRACT_AND_SECURITY.md`, `LESSONS_LEARNED.md`, and the exact file paths it owns. Do not dump the whole repo.
- If a subagent discovers a contract flaw, pause and update `02_CONTRACT_AND_SECURITY.md` first so all other subagents stay aligned.

## Exit Gate
- [ ] All work is on a dedicated feature/fix branch (never `main`).
- [ ] All active sub-stages completed with handoffs written.
- [ ] All unit, integration, lint, and regression tests pass with recorded evidence.
- [ ] Out-of-scope ideas logged in `AI_PROPOSALS.md` (not implemented).
- [ ] Proceed to **Stage 04**.
