# Dev Factory — Automated Regression & Smoke Matrix (AI-First)
> Owned by `qa-integrator`. Mapped **1:1** to every shipped release/feature in `docs/ai-context/DELIVERIES.md`.
> Every change to `dev-factory` runs the full cumulative suite below locally and in GitHub Actions CI.

## Cumulative Smoke & Regression Command
- **Local 1-Command Full Suite:** `python3 -m unittest discover -s tests -v && python3 scripts/humanizer_lint.py README.md README.pt-BR.md LEGAL_NOTICE.md LEGAL_NOTICE.pt-BR.md CONTRIBUTING.md SECURITY.md docs/ai-context/BACKLOG.md templates/README.md templates/README.pt-BR.md`
- **CI Workflow Job:** `.github/workflows/ci.yml` -> `validate-plugin` + `secret-scan`

## Shipped Feature Coverage (1:1 with `DELIVERIES.md`)
| Feature ID | Delivered In | Critical Behavior / Invariant | Automated Test File / Command | CI Job | Last Verified |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DF-000` | `v1.0.0` | Valid `plugin.json`, `rules/AGENTS.md`, YAML frontmatter on every `skills/*/SKILL.md`, and bilingual `README.md` + `README.pt-BR.md` with top cross-links | `.github/workflows/ci.yml` (`Validate plugin, docs, links, SVG safety & anti-leak`) | `validate-plugin` | 2026-12-18 |
| `DF-001` | `v1.1.0` | Local `hooks.json` blocks `gh pr merge`, `gh pr review --approve`, direct `git push` to `main`/`master`, unsafe `--force`/`-f`/`--mirror`, staged `.env`/private keys, and 9 secret patterns | `tests/test_secret_and_merge_guard.py` | `validate-plugin` + `secret-scan` | 2026-12-18 |
| `DF-002` | `v1.2.0` | Structured observability & logging standard present across Stages 00/02/03/04/05, subagents, and templates | `.github/workflows/ci.yml` (`validate-plugin`) | `validate-plugin` | 2026-12-18 |
| `DF-003` | `v1.2.1` | Every `agents/*.md` declares `subagent: true`, `mainAgent: false`, and explicit `read_file`/`edit_file`/`write_file`/`run_command` tools | `.github/workflows/ci.yml` (`validate-plugin`) | `validate-plugin` | 2026-12-18 |
| `DF-004` | `v1.3.0` | `ollama_model_advisor.py` detects hardware, reserves OS+Docker memory headroom, compares installed models, and outputs CLI/JSON recommendations | `tests/test_ollama_model_advisor.py` | `validate-plugin` | 2026-12-18 |
| `DF-005` | `v1.3.0` | Active UI locale lock and `YYYY-MM-DD HH:MM:SS <TZ>` local-timezone timestamp standard enforced across Stages 00/02/03/04, subagents, and templates | `.github/workflows/ci.yml` (`validate-plugin`) | `validate-plugin` | 2026-12-18 |
| `DF-006` | `v1.3.0` | Stage 06 post-HITL full conversation & git diff reconciliation + `github_pr_helper.py` `create-pr`/`wait-checks` | `tests/test_github_pr_helper.py` | `validate-plugin` | 2026-12-18 |
| `DF-007` | `v1.4.0` | Dual-path Legal & Compliance skill (`skills/legal-compliance/SKILL.md`) + on-demand subagent (`agents/legal-compliance.md`) integrated across Stages 01/02/04 and `SECURITY.md` | `.github/workflows/ci.yml` (`validate-plugin`) | `validate-plugin` | 2026-12-18 |
| `DF-008` | `v1.4.0` | UX/UI Designer subagent (`agents/ux-ui-designer.md`) + multi-platform `templates/ai-context/DESIGN.md` with free/OSS reference catalog integrated across Stages 00/01/02/03/04 | `.github/workflows/ci.yml` (`validate-plugin`) | `validate-plugin` | 2026-12-18 |
| `DF-009` | `v1.4.0` | Living `REGRESSION_MATRIX.md` template & lifecycle enforcement across Stages 00/02/03.5/05/06, Fast-Track, and `qa-integrator` | `.github/workflows/ci.yml` (`validate-plugin`) | `validate-plugin` | 2026-12-18 |
| `DF-010` | `v1.4.0` | Automatic Git & GitHub PR preflight (`github_pr_helper.py preflight`) blocks on open PRs/dirty worktree/diverged base, fast-forwards `main`, and creates branches from `origin/main` | `tests/test_github_pr_helper.py` | `validate-plugin` | 2026-12-18 |
| `DF-012` | `v1.4.0` | Multi-language (i18n) key/placeholder parity, longest-locale viewport resilience, and live switching validation harmonized with `DF-005` across Stages 02/03/04/05 | `.github/workflows/ci.yml` (`validate-plugin`) | `validate-plugin` | 2026-12-18 |
| `DF-011` | `v2.0.0` | Pro bilingual multi-OS README standard & templates, deterministic `scripts/humanizer_lint.py` (EN/PT-BR), `archify-diagrams` + static zero-JS SVGs, MIT `LICENSE` + bilingual `LEGAL_NOTICE*.md`, governance/self-docs, and CI anti-leak/link checks | `tests/test_humanizer_lint.py` + `scripts/humanizer_lint.py` + `.github/workflows/ci.yml` | `validate-plugin` | 2026-12-18 |
| `DF-013` | `v2.1.0` | Dedicated `ui-prototyper` subagent, dual-path `ui-prototyping` skill, Stage 2.2b Prototype Approval Gate (Checkpoint #1.5), `02_PROTOTYPE_REVIEW.md`, and on-demand `docs/ai-context/prototypes/` archival indexed in `DESIGN.md` | `.github/workflows/ci.yml` (`validate-plugin`: 15 skills, 7 agents, template & SVG checks) | `validate-plugin` | 2026-12-18 |
