# Dev Factory — Delivery History Ledger

| Date | Version | Branch | Summary | Key Files |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-16 | v1.2.0 | `feat/df-002-observability-logging` | Added structured observability and logging standard (JSON/`key=value`, standard levels, `correlation_id`, redaction, and 1-command HITL log inspection) across Stages 00, 02, 03, 04, 05, backend/QA subagents, and templates. | `plugin.json`, `skills/stage-{00,02,03,04,05}-*/SKILL.md`, `agents/{backend-engineer,qa-integrator}.md`, `templates/ai-context/ARCHITECTURE.md`, `templates/sprint/{02_CONTRACT_AND_SECURITY,05_HITL_TEST_GUIDE}.md`, `README.md`, `README.pt-BR.md` |
| 2026-12-15 | v1.1.0 | `feat/df-001-secret-guard-hooks` | Added `hooks.json` + Python stdlib guardrail blocking secret leaks on commit/push and automated PR merges/approvals, added unit tests to CI, and documented the `dev-factory` evolution process. | `hooks.json`, `scripts/secret_and_merge_guard.py`, `tests/test_secret_and_merge_guard.py`, `rules/AGENTS.md`, `README.md`, `README.pt-BR.md` |
| 2026-12-15 | v1.0.0 | `main` (initial) | Initial global plugin: `AGENTS.md`, 11 skills, 4 subagents, AI-first templates, bilingual READMEs, and GitHub Actions CI. | `plugin.json`, `rules/AGENTS.md`, `skills/*`, `agents/*`, `templates/*` |
