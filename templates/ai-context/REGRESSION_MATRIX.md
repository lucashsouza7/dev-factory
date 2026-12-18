# Automated Regression & Smoke Matrix (AI-First)
> Owned by `qa-integrator`. Mapped **1:1** to every shipped capability in `docs/ai-context/DELIVERIES.md`.
> Stage 3.5 (`qa-integrator`) and GitHub Actions CI MUST execute the full cumulative suite below on every sprint and hotfix — never only new tests.

## Cumulative Smoke & Regression Command
- **Local 1-Command Full Suite:** `<exact single command, e.g., pytest -q && npm test>`
- **CI Workflow Job:** `<e.g., .github/workflows/ci.yml -> test / regression>`

## Shipped Feature Coverage (1:1 with `DELIVERIES.md`)
| Feature ID | Delivered In | Critical User Flow / Invariant | Automated Test File / Command | CI Job | Last Verified |
| :--- | :--- | :--- | :--- | :--- | :--- |
| — | — | *(No shipped features yet — populate on Sprint 1 in Stage 06)* | — | — | — |

## Maintenance Rules
1. **Stage 02 (Impact Check):** Before coding, list every `Feature ID` above sharing code, schemas, APIs, or UI with the upcoming sprint. Flag shared core paths for the Stage 05 HITL smoke check.
2. **Stage 03.5 (Execution & Evidence):** Run the full cumulative suite and record per-feature `PASS`/`FAIL` evidence in `docs/sprints/sprint-XX/04_QA_AND_SECURITY_REPORT.md`.
3. **Stage 05 / Fast-Track (Bug-First Red-Green):** Whenever a bug escapes to HITL or production, add a permanent regression test reproducing it (RED -> GREEN) and link it in the row above.
4. **Stage 06 (1:1 Parity):** Every newly shipped feature in `DELIVERIES.md` MUST have a matching row here before entering Stage 07.
