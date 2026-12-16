# Dev Factory — Product Backlog (PO-Approved Only)
> Governance: Only items explicitly approved and prioritized by the Product Owner belong here.

## Up Next
| ID | Priority | Title & Value (Humanized) | Depends On | Status |
| :--- | :--- | :--- | :--- | :--- |
| DF-004 | P1 | Add an Ollama local-model advisor check that detects the host machine's hardware specs (RAM, CPU/GPU, and safe memory headroom for the OS and Docker), checks newly released Ollama models against locally installed ones (such as `qwen3:14b`), and recommends the best balanced model update for the machine | — | READY |
| DF-005 | P1 | Enforce UI language, locale, date/time, and timezone consistency across development and automated QA: prevent mixed-language UI/date outputs (such as Portuguese dates inside an English interface), standardize admin/technical timestamps to `YYYY-MM-DD HH:MM:SS <TZ>` using the user's detected local machine/browser timezone, and require automated tests and Stage 04 checks to verify locale and timezone consistency | — | READY |
| DF-006 | P1 | Require Stage 06 (Context Engineering) after HITL approval to review the full conversation fix history and final branch git diff before Stage 07, automatically reconciling all affected project docs (`PRODUCT.md`, `ARCHITECTURE.md`, `SECURITY.md`, `DELIVERIES.md`, `LESSONS_LEARNED.md`, `BACKLOG.md`, and bilingual READMEs) so every doc reflects the exact final software state before opening the PR | — | READY |

## Completed
| ID | Release | Summary |
| :--- | :--- | :--- |
| DF-003 | v1.2.1 | Granted explicit file-write, file-edit, and shell execution tools (`tools:` + `subagent: true`) to all 4 Dev Factory subagents (promoted from `DF-PROP-001`) and added CI validation to prevent read-only regressions. |
| DF-002 | v1.2.0 | Added a structured observability and logging standard across Stages 00, 02, 03, 04, and 05, the backend and QA subagents, and the architecture, contract, and HITL templates. |
| DF-001 | v1.1.0 | Added local `hooks.json` secret-and-merge guardrail with unit tests, CI validation, and documented how to evolve `dev-factory` in `AGENTS.md` and bilingual READMEs. |
| DF-000 | v1.0.0 | Initial release of `dev-factory` global plugin (rules, Stages 00-07, Fast-Track, humanizer, ponytail-minimalism, 4 subagents, AI-first templates, and free CI). |
