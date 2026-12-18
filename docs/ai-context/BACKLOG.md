# Dev Factory — Product Backlog (PO-Approved Only)
> Governance: Only items explicitly approved and prioritized by the Product Owner belong here.

## Up Next
| ID | Priority | Title & Value (Humanized) | Depends On | Status |
| :--- | :--- | :--- | :--- | :--- |
| — | — | *(No pending backlog items. Run Stage 01 to triage new requests or proposals.)* | — | — |

## Completed
| ID | Release | Summary |
| :--- | :--- | :--- |
| DF-013 | v2.1.0 | Added the dedicated `ui-prototyper` subagent and dual-path `ui-prototyping` skill (automatic Stage 2.2b Prototype Approval Gate Checkpoint #1.5 before Stage 03 coding + manual on-demand invocation), supporting PO-chosen variant counts for new/redesigned multi-platform UIs, zero-build offline clickable HTML with Review Toolbar (variants, viewports, `Default`/`Loading`/`Empty`/`Error`/`Stress` states, live i18n switcher), UX ergonomics & `CLS = 0` performance budgets, and on-demand archival of winning prototypes in `docs/ai-context/prototypes/` indexed in `DESIGN.md`. |
| DF-011 | v2.0.0 | Shipped Public Release v2.0.0: reusable pro bilingual README templates (`templates/README*.md`), multi-OS bilingual READMEs (macOS, Linux, Windows PowerShell), deterministic `scripts/humanizer_lint.py` enforced across Stages 00/04/06/07 and CI, `archify-diagrams` skill with publication-grade SVG diagrams, MIT `LICENSE` (`Lucas Souza`), bilingual `LEGAL_NOTICE*.md` (Brazil/LGPD/AI responsibility), Maintainer-Driven `CONTRIBUTING.md`, `SECURITY.md`, `THIRD_PARTY_NOTICES.md`, full self-docs (`PRODUCT`, `ARCHITECTURE`, `SECURITY`), and hardened CI with anti-leak, SVG safety, and link integrity checks. |
| DF-012 | v1.4.0 | Added multi-language (i18n) translation-key/placeholder parity, longest-locale layout resilience across viewports, and live language-switching QA harmonized with `DF-005` across Stages 02–05, `frontend-engineer`, `qa-integrator`, and templates. |
| DF-010 | v1.4.0 | Added automatic Git & GitHub PR preflight (`scripts/github_pr_helper.py preflight`) with unit tests across `AGENTS.md`, Stages 01/03, and Fast-Track, plus hardened `secret_and_merge_guard.py` blocking direct pushes to `main`/`master`, unsafe force pushes, and additional secret formats. |
| DF-009 | v1.4.0 | Enforced a living cumulative regression & smoke suite (`templates/ai-context/REGRESSION_MATRIX.md` + Dev Factory's own `docs/ai-context/REGRESSION_MATRIX.md`) mapped 1:1 to `DELIVERIES.md`, with Stage 02 impact checks, Stage 3.5 per-feature PASS evidence, Stage 05 smoke checks, and Stage 06 parity sync. |
| DF-008 | v1.4.0 | Added the `ux-ui-designer` subagent and multi-platform `templates/ai-context/DESIGN.md` (shared Core Brand Tokens + Platform Surface Adapters for Web, Mobile, Extension, Desktop, anti-AI-slop rules, and a 100% free/OSS reference catalog centered on `styles.refero.design`) across Stages 00–04. |
| DF-007 | v1.4.0 | Added the dual-path Legal & Compliance Specialist (`skills/legal-compliance/SKILL.md` + on-demand `agents/legal-compliance.md` subagent) supporting automatic trigger-based reviews in Stages 01/02/04 and standalone manual audits for SPDX licenses, copyright/IP, LGPD/GDPR privacy, API/scraping ToS, and legal notices. |
| DF-006 | v1.3.0 | Required Stage 06 (Context Engineering) after HITL approval to review the full conversation fix history and final branch git diff before Stage 07, reconciling all affected project docs and bilingual READMEs before opening the PR. |
| DF-005 | v1.3.0 | Enforced UI language, locale, date/time, and timezone consistency across Stages 00, 02, 03, and 04, subagents, and templates (zero mixed-language UI/dates, `YYYY-MM-DD HH:MM:SS <TZ>` admin/technical timestamps in the detected local timezone, and automated QA verification). |
| DF-004 | v1.3.0 | Added the zero-dependency `ollama-model-advisor` skill and Python CLI (`scripts/ollama_model_advisor.py`) with unit tests to detect host hardware specs and OS/Docker memory headroom, check locally installed Ollama models, and recommend the best balanced model update. |
| DF-003 | v1.2.1 | Granted explicit file-write, file-edit, and shell execution tools (`tools:` + `subagent: true`) to all 4 Dev Factory subagents (promoted from `DF-PROP-001`) and added CI validation to prevent read-only regressions. |
| DF-002 | v1.2.0 | Added a structured observability and logging standard across Stages 00, 02, 03, 04, and 05, the backend and QA subagents, and the architecture, contract, and HITL templates. |
| DF-001 | v1.1.0 | Added local `hooks.json` secret-and-merge guardrail with unit tests, CI validation, and documented how to evolve `dev-factory` in `AGENTS.md` and bilingual READMEs. |
| DF-000 | v1.0.0 | Initial release of `dev-factory` global plugin (rules, Stages 00-07, Fast-Track, humanizer, ponytail-minimalism, 4 subagents, AI-first templates, and free CI). |
