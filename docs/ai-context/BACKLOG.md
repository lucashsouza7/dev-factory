# Dev Factory — Product Backlog (PO-Approved Only)
> Governance: Only items explicitly approved and prioritized by the Product Owner belong here.

## Up Next
| ID | Priority | Title & Value (Humanized) | Depends On | Status |
| :--- | :--- | :--- | :--- | :--- |
| DF-007 | P1 | Add a Legal & Compliance Specialist role to the Stage 01 committee (alongside Product, Engineering, Security, and UX/UI) and lightweight compliance checks in Stages 02 and 04 to catch open-source license conflicts, copyright/IP risks, LGPD/GDPR privacy and consent obligations, third-party API/scraping Terms of Service, and required legal notices before building or shipping | — | READY |
| DF-008 | P1 | Add a UX/UI Design Specialist role/subagent across Stage 01 (committee review), Stage 02 (creating and maintaining `docs/ai-context/DESIGN.md` as the visual source of truth using curated style references from `https://styles.refero.design/` and the `DESIGN.md` design-system method from `https://example-project.local/sites-com-cara-de-ia` to avoid generic AI-looking interfaces), Stage 03 (working with `frontend-engineer` to enforce typography, color tokens, spacing, grid, and component patterns), and Stage 04 (pre-HITL visual compliance check) | — | READY |
| DF-009 | P1 | Enforce a living Automated Regression & Smoke Test Suite owned by `qa-integrator` across the lifecycle: maintain a growing `docs/ai-context/REGRESSION_MATRIX.md` mapped 1:1 to every shipped feature in `DELIVERIES.md`, require a Stage 02 regression-impact check, require Stage 03.5 (`qa-integrator`) and GitHub Actions CI to run the full cumulative regression/smoke suite (not only new sprint tests) with recorded per-feature PASS evidence in `04_QA_AND_SECURITY_REPORT.md`, add a quick existing-flow smoke check to Stage 05 HITL when shared core paths change, and update the regression matrix in Stage 06 on every delivery | — | READY |
| DF-010 | P1 | Add an automatic Git & GitHub PR preflight check (across `rules/AGENTS.md`, Stage 01, Stage 03, and `scripts/github_pr_helper.py`) so agents never ask the user whether a previous PR was merged: automatically run `git fetch origin` and check open PRs via `gh` / GitHub API — if open PRs exist, list them with status/URL and pause asking the user to finish/merge them; if none are open, automatically fast-forward `main`, create the next sprint branch from `origin/main`, and proceed without interrupting the user | — | READY |

## Completed
| ID | Release | Summary |
| :--- | :--- | :--- |
| DF-006 | v1.3.0 | Required Stage 06 (Context Engineering) after HITL approval to review the full conversation fix history and final branch git diff before Stage 07, reconciling all affected project docs and bilingual READMEs before opening the PR. |
| DF-005 | v1.3.0 | Enforced UI language, locale, date/time, and timezone consistency across Stages 00, 02, 03, and 04, subagents, and templates (zero mixed-language UI/dates, `YYYY-MM-DD HH:MM:SS <TZ>` admin/technical timestamps in the detected local timezone, and automated QA verification). |
| DF-004 | v1.3.0 | Added the zero-dependency `ollama-model-advisor` skill and Python CLI (`scripts/ollama_model_advisor.py`) with unit tests to detect host hardware specs and OS/Docker memory headroom, check locally installed Ollama models, and recommend the best balanced model update. |
| DF-003 | v1.2.1 | Granted explicit file-write, file-edit, and shell execution tools (`tools:` + `subagent: true`) to all 4 Dev Factory subagents (promoted from `DF-PROP-001`) and added CI validation to prevent read-only regressions. |
| DF-002 | v1.2.0 | Added a structured observability and logging standard across Stages 00, 02, 03, 04, and 05, the backend and QA subagents, and the architecture, contract, and HITL templates. |
| DF-001 | v1.1.0 | Added local `hooks.json` secret-and-merge guardrail with unit tests, CI validation, and documented how to evolve `dev-factory` in `AGENTS.md` and bilingual READMEs. |
| DF-000 | v1.0.0 | Initial release of `dev-factory` global plugin (rules, Stages 00-07, Fast-Track, humanizer, ponytail-minimalism, 4 subagents, AI-first templates, and free CI). |
