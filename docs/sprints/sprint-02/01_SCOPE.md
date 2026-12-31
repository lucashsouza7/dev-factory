# Sprint 02 Scope — Continuous Learning Loop & Public-Repo Governance

> **Stage 01 Status:** APPROVED — PO Roadmap & Kickoff Confirmed (2026-12-31)  
> **Git/PR Preflight (`DF-010`):** `READY (0 open PRs on GitHub; PR #20 merged as v1.1.0)` — `main` fast-forwarded to `origin/main` (`eb102ce`) and isolated branch `feat/sprint-02-learning-loop-public-governance` created cleanly from `origin/main`.  
> **Governance:** `Repository Visibility: PUBLIC` (`DF-014` Hardening Active) | `Release Management: ENABLED` (`DF-016`)

## 1. Sprint Goal
Close the continuous learning loop so urgent hotfixes, security audits, and UX/UI reviews always consult `LESSONS_LEARNED.md` before acting, and harden public/private repository governance with a concrete zero-cost GitHub security checklist, grouped Dependabot updates, a Repository Settings Drift & Sync Gate across Stages 02/04/07, and a free unused-dependency audit gate.

## 2. In-Scope Items
| ID | Title | Scope Summary |
| :--- | :--- | :--- |
| **`DF-002a`** | **Read `LESSONS_LEARNED.md` Before Patching in `fast-track-hotfix`** | Update Step 1 of `skills/fast-track-hotfix/SKILL.md` so urgent fixes read `docs/ai-context/LESSONS_LEARNED.md`, `ARCHITECTURE.md` invariants, and `SECURITY.md` repository visibility before editing code. |
| **`DF-002b`** | **Read `LESSONS_LEARNED.md` in Stage 04.1 and `security-auditor`** | Add `docs/ai-context/LESSONS_LEARNED.md` to Phase 1 Reconnaissance in `skills/stage-04-quality-gates/SKILL.md` and `agents/security-auditor.md` so past security, privacy, and CI pitfalls never repeat. |
| **`DF-002c`** | **Read `LESSONS_LEARNED.md` in `ux-ui-designer`** | Require `agents/ux-ui-designer.md` (Stage 02.2a and Stage 04.3) and `skills/stage-04-quality-gates/SKILL.md` (Stage 4.3) to consult `docs/ai-context/LESSONS_LEARNED.md` before designing interfaces or running the ordered 9-pass visual review. |
| **`DF-002d`** | **Public-Repository GitHub Settings Checklist in Bootstrap** | Add the concrete zero-cost GitHub security checklist (Branch Ruleset `Protect main`, Actions fork approval and read-only default token, release immutability, Private Vulnerability Reporting, Dependency Graph, Dependabot/Malware alerts, Secret Protection, and Push Protection) to `skills/stage-00-bootstrap/SKILL.md`, `templates/ai-context/SECURITY.md`, and `docs/ai-context/SECURITY.md`. |
| **`DF-002e`** | **Grouped `.github/dependabot.yml` and Bootstrap Template** | Add `.github/dependabot.yml` for grouped weekly `github-actions` updates in `dev-factory`, provide a reusable `templates/github/dependabot.yml` template for new repositories, wire it into `skills/stage-00-bootstrap/SKILL.md`, and validate both files in `.github/workflows/ci.yml`. |
| **`DF-002f`** | **GitHub Repository Settings Drift and Sync Gate (`PUBLIC` and `PRIVATE`)** | Embed a mandatory repository-settings sync check across Stage 02.1 (`skills/stage-02-readiness-contracts/SKILL.md`, `templates/sprint/02_CONTRACT_AND_SECURITY.md`), Stage 04.1 (`skills/stage-04-quality-gates/SKILL.md`, `agents/security-auditor.md`, `templates/sprint/04_QA_AND_SECURITY_REPORT.md`), and Stage 07 (`skills/stage-07-git-pr-ci/SKILL.md` before Checkpoint #3) that notifies the PO whenever workflow jobs, visibility, GHCR packages, or permissions require updating GitHub rulesets or repository settings. |
| **`DF-002g`** | **Unused Dependency and Manifest Bloat Audit Gate** | Add a free, open-source unused-dependency check (`deptry` or stdlib import audit for Python, `knip`/`depcheck` for Node/TS, `go mod tidy` for Go, `cargo-machete` for Rust) to Stage 04.1 (`skills/stage-04-quality-gates/SKILL.md`, `agents/security-auditor.md`, `agents/qa-integrator.md`, `templates/sprint/04_QA_AND_SECURITY_REPORT.md`) so removed features never leave unused packages in manifests. |

## 3. Explicit Out-of-Scope Items
- **`DF-003a`–`DF-003d` (Sprint 03):** `github_pr_helper.py` check polling hardening, `svg_layout_lint.py` left/vertical/transform/XSS upgrades, `release_notes_helper.py` strict README section & TOML parsing, and `plugin.json` optional metadata fields.
- Modifying Python helper scripts in `scripts/` (none of `DF-002a`..`DF-002g` require runtime script changes).

## 4. 5-Discipline Committee Review
| Discipline | Assessment |
| :--- | :--- |
| **Product & Conflict Check** | Zero conflicts with `PRODUCT.md`, `ARCHITECTURE.md`, `SECURITY.md`, or `DELIVERIES.md`. Also reconciles carried-over `AI_PROPOSALS.md` Traceability Ledger (marking Sprint 01 PR `#20` as `Merged: YES`, `2026-12-31`). |
| **Engineering** | Pure Markdown/YAML skill, agent, template, and CI validation updates; zero external dependencies added; keeps Dev Factory 100% stdlib and token-lean. |
| **Security (`DF-014` / `DF-015`)** | High-value preventive governance: codifies zero-cost GitHub Public-Repo hardening settings, grouped Dependabot supply-chain updates, settings drift detection across Stages 02/04/07, and unused-dependency bloat removal. |
| **UX/UI (`DF-008`)** | Strengthens `ux-ui-designer` and Stage 4.3 by ensuring past visual/layout lessons in `LESSONS_LEARNED.md` are checked before designing or reviewing interfaces. No Web/Mobile UI built in this sprint (`Prototype Gate: N/A`). |
| **Legal & Compliance (`DF-007`)** | `PUBLIC` repository trigger active; zero new dependencies or license changes; strengthens supply-chain and vulnerability disclosure readiness via Dependabot and Private Vulnerability Reporting guidance. |

## 5. `AI_PROPOSALS.md` Status
- Zero open proposals pending triage.
- Carried-over `AI_PROPOSALS.md` Traceability Ledger (`docs/ai-context/AI_PROPOSALS.md` + `templates/ai-context/AI_PROPOSALS.md`) updated with Sprint 01 PR `#20` merge status (`YES`, `2026-12-31`).

## 6. Acceptance Criteria (Plain Language)
1. **Continuous Learning Loop (`DF-002a`, `DF-002b`, `DF-002c`):** `skills/fast-track-hotfix/SKILL.md`, `skills/stage-04-quality-gates/SKILL.md` (Stages 4.1 & 4.3), `agents/security-auditor.md`, and `agents/ux-ui-designer.md` explicitly require consulting `docs/ai-context/LESSONS_LEARNED.md` before patching, auditing, or designing/reviewing UI.
2. **Public-Repo GitHub Settings Checklist (`DF-002d`):** `skills/stage-00-bootstrap/SKILL.md`, `templates/ai-context/SECURITY.md`, and `docs/ai-context/SECURITY.md` document the concrete zero-cost GitHub security checklist (Branch Ruleset `Protect main`, Actions fork approval & read-only default token, release immutability, Private Vulnerability Reporting, Dependency Graph, Dependabot/Malware alerts, Secret Protection, and Push Protection).
3. **Grouped Dependabot Config & Template (`DF-002e`):** `.github/dependabot.yml` configures grouped weekly `github-actions` updates for `dev-factory`, `templates/github/dependabot.yml` provides a reusable bootstrap template wired into `stage-00-bootstrap`, and `.github/workflows/ci.yml` validates both files exist.
4. **GitHub Settings Drift & Sync Gate (`DF-002f`):** Stage 02.1, Stage 04.1 (`security-auditor`), Stage 07 (before Checkpoint #3), and sprint templates (`02_CONTRACT_AND_SECURITY.md`, `04_QA_AND_SECURITY_REPORT.md`) enforce checking and reporting any required GitHub ruleset or repository settings updates to the PO.
5. **Unused Dependency & Manifest Bloat Audit Gate (`DF-002g`):** Stage 04.1 (`skills/stage-04-quality-gates/SKILL.md`, `agents/security-auditor.md`), `agents/qa-integrator.md`, and `templates/sprint/04_QA_AND_SECURITY_REPORT.md` require running free/OSS unused-dependency checks (`deptry`/import audit, `knip`/`depcheck`, `go mod tidy`, `cargo-machete`) across touched manifests.
6. **Cumulative Quality & CI Green:** Full local regression suite (unit tests, privacy audit, SVG lint, release notes verify, humanizer lint) passes with exit code `0`, and GitHub Actions CI (`validate-plugin`, `cross-os-tests`, `secret-scan`) is 100% green on the PR.
