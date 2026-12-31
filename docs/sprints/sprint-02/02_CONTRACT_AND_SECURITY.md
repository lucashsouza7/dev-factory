# Sprint 02 — Contracts, Readiness, Design & Compliance (Stage 02)

## 2.1 Readiness, Knowledge Discovery & Regression Impact Audit
- **Layers Touched:** `[x] Infra/CI (.github/dependabot.yml, .github/workflows/ci.yml)  [ ] Backend  [ ] Frontend/CLI  [ ] UX/UI  [x] Skills/Agents/Templates  [x] QA`
- **Skills / Docs / Free API Discovery (`DF-017` + `DF-018`):** Zero external runtime dependencies added. All recommended tools in `DF-002e` and `DF-002g` (GitHub Dependabot, `deptry`, `knip`, `depcheck`, `go mod tidy`, `cargo-machete`) are 100% free and open-source.
- **Optional Critical-Domain TDD (`DF-017`):** `N/A` (no runtime code/parsers/auth modules modified; CI validation checks verify required files, frontmatter, links, and YAML structure).
- **GitHub Actions / Release / `.gitignore` Updates Needed:**
  - Add `.github/dependabot.yml` (grouped weekly `github-actions` updates).
  - Add `.github/dependabot.yml` and `templates/github/dependabot.yml` to `required_files` in `.github/workflows/ci.yml` (`validate-plugin` job). Preserve exact CI job names (`validate-plugin`, `cross-os-tests`, `secret-scan`).
  - **GitHub Repository Settings Sync Check (`DF-002f` — dogfooded on Sprint 02):** No CI job names added/renamed, no visibility change (`PUBLIC`), no GHCR packages added, and no workflow permission expansions. Existing `Protect main` ruleset and Dependabot settings remain aligned; Dependabot version updates activate automatically once `.github/dependabot.yml` merges to `main`.
- **Regression Impact Check (`REGRESSION_MATRIX.md`):**
  - **Existing Feature IDs Sharing Code/Schema/UI:** `DF-000`, `DF-008`, `DF-009`, `DF-014`, `DF-015`, `DF-016`, `DF-019`, `DF-001h`.
  - **Shared Core Paths Changed (triggers Stage 05 HITL Smoke Check)?** `YES` (core lifecycle skills `stage-00`, `stage-02`, `stage-04`, `stage-07`, `fast-track-hotfix`, core subagents `security-auditor`, `ux-ui-designer`, `qa-integrator`, and `.github/workflows/ci.yml`).
- **Sub-Stage Activation Plan:** `3.1 Infra/CI` (`.github/dependabot.yml`, `templates/github/dependabot.yml`, `.github/workflows/ci.yml`) + `3.3 Skills/Agents/Templates` (`skills/*`, `agents/*`, `templates/*`, `docs/ai-context/SECURITY.md`) + `3.5 Automated QA` (cumulative regression + `validate-plugin` check + humanizer + privacy audit).

## 2.2 UX/UI Design & Interactive Prototype Gate (`DF-008` + `DF-013`)
- **`docs/ai-context/DESIGN.md` Status:** `N/A (no Web/Mobile UI built in Sprint 02)`
- **Stage 2.2b Prototype Gate (Checkpoint #1.5):** `N/A (no UI screens/flows)`

## 2.3 Exact Technical Contracts (`DF-002a`–`DF-002g`)

### `DF-002a` — `skills/fast-track-hotfix/SKILL.md`
- Update Step 1 (`Confirm Scope, Lessons & Automatic Preflight Branch`) to read `docs/ai-context/LESSONS_LEARNED.md`, `docs/ai-context/ARCHITECTURE.md` (Architectural Invariants), and `docs/ai-context/SECURITY.md` (`Repository Visibility`) alongside `docs/ai-context/PRODUCT.md` before editing any code.

### `DF-002b` — `skills/stage-04-quality-gates/SKILL.md` & `agents/security-auditor.md`
- In Phase 1 Reconnaissance (`skills/stage-04-quality-gates/SKILL.md` Stage 4.1 + `agents/security-auditor.md`), require reading `docs/ai-context/LESSONS_LEARNED.md` (and `ARCHITECTURE.md` invariants) alongside `docs/ai-context/SECURITY.md` before hunting so prior security, privacy, and CI pitfalls never repeat.

### `DF-002c` — `agents/ux-ui-designer.md` & `skills/stage-04-quality-gates/SKILL.md`
- In `agents/ux-ui-designer.md` (Stage 02.2a Design Contract + Stage 04.3 Visual Compliance Gate) and `skills/stage-04-quality-gates/SKILL.md` (Stage 4.3), require consulting `docs/ai-context/LESSONS_LEARNED.md` before designing interfaces or running the Ordered 9-Pass UI Review Sequence.

### `DF-002d` — `skills/stage-00-bootstrap/SKILL.md`, `templates/ai-context/SECURITY.md`, `docs/ai-context/SECURITY.md`
- Add the concrete zero-cost GitHub Security Settings Checklist for `PUBLIC` repositories:
  1. **Branch Ruleset (`Protect main`):** Require Pull Request before merging, require passing CI status checks (e.g., `validate-plugin`, `secret-scan`), block force pushes and branch deletions, and keep human-only merge.
  2. **GitHub Actions:** Require approval for all outside collaborators / external fork PR workflows, and set default `GITHUB_TOKEN` permissions to **Read repository contents and packages permissions** (read-only).
  3. **General Repository Settings:** Enable **Release immutability** (when Release Management is enabled), suggest updating pull request branches, and automatically delete head branches after merge.
  4. **Code Security (Free on Public Repos):** Enable **Private Vulnerability Reporting**, **Dependency Graph**, **Dependabot alerts**, **Dependabot grouped security updates**, **Malware alerts**, **Secret Protection**, and **Push Protection**.

### `DF-002e` — `.github/dependabot.yml`, `templates/github/dependabot.yml`, `skills/stage-00-bootstrap/SKILL.md`, `.github/workflows/ci.yml`
- Create `.github/dependabot.yml` with `version: 2` and a grouped weekly `github-actions` update entry (`open-pull-requests-limit: 5`, `groups: { github-actions: { patterns: ["*"] } }`).
- Create `templates/github/dependabot.yml` with grouped weekly `github-actions` updates active by default plus commented zero-cost examples for `pip`, `npm`, `gomod`, `cargo`, and `docker`.
- Wire copying `templates/github/dependabot.yml` -> `.github/dependabot.yml` into `skills/stage-00-bootstrap/SKILL.md` Step 3 and Exit Gate.
- Add `.github/dependabot.yml` and `templates/github/dependabot.yml` to `required_files` in `.github/workflows/ci.yml`.

### `DF-002f` — GitHub Repository Settings Drift & Sync Gate (`PUBLIC` & `PRIVATE`)
- **Stage 02.1 (`skills/stage-02-readiness-contracts/SKILL.md` + `templates/sprint/02_CONTRACT_AND_SECURITY.md`):** Check whether the sprint adds/renames CI workflow jobs, changes `Repository Visibility` (`PUBLIC` <-> `PRIVATE`), publishes GHCR/container packages, or expands workflow `permissions:`. Record planned GitHub ruleset/settings changes in `02_CONTRACT_AND_SECURITY.md`.
- **Stage 04.1 (`skills/stage-04-quality-gates/SKILL.md` + `agents/security-auditor.md` + `templates/sprint/04_QA_AND_SECURITY_REPORT.md`):** Audit `.github/workflows/*`, `docs/ai-context/SECURITY.md`, and package/container configs for settings drift against the active GitHub ruleset and security baseline. Record `GitHub Settings Sync Required: NO | YES -> <exact actions>` in `04_QA_AND_SECURITY_REPORT.md`.
- **Stage 07 (`skills/stage-07-git-pr-ci/SKILL.md`):** Before Human Checkpoint #3, read the Stage 04.1 settings-sync status and explicitly notify the PO of any GitHub ruleset or repository settings updates needed upon merge (or confirm `None required`).

### `DF-002g` — Unused Dependency & Manifest Bloat Audit Gate
- **Stage 04.1 (`skills/stage-04-quality-gates/SKILL.md`, `agents/security-auditor.md`) & Stage 3.5 (`agents/qa-integrator.md`) + `templates/sprint/04_QA_AND_SECURITY_REPORT.md`:**
  - Whenever a sprint adds, updates, or removes features or dependency manifests (`requirements*.txt`, `pyproject.toml`, `package.json`, `go.mod`, `Cargo.toml`), run a free/OSS unused-dependency check:
    - **Python:** `deptry .` (if installed) or a stdlib import audit comparing declared packages against actual imports.
    - **Node / TypeScript:** `npx knip` or `npx depcheck` against `package.json`.
    - **Go:** `go mod tidy -diff` (or clean working tree after `go mod tidy`) against `go.mod`.
    - **Rust:** `cargo machete` (or `cargo udeps`) against `Cargo.toml`.
    - **Zero-dependency repos:** Confirm no unused external dependency manifests were introduced (`N/A — zero external dependencies`).
  - Record verdict (`PASS` | `FAIL` | `N/A`) and command evidence in `04_QA_AND_SECURITY_REPORT.md`.

### Files to Create / Modify
- **Create:** `.github/dependabot.yml`, `templates/github/dependabot.yml`, `docs/sprints/sprint-02/{01_SCOPE,02_CONTRACT_AND_SECURITY,04_QA_AND_SECURITY_REPORT,05_HITL_TEST_GUIDE}.md`
- **Modify:** `skills/fast-track-hotfix/SKILL.md`, `skills/stage-00-bootstrap/SKILL.md`, `skills/stage-02-readiness-contracts/SKILL.md`, `skills/stage-04-quality-gates/SKILL.md`, `skills/stage-07-git-pr-ci/SKILL.md`, `agents/security-auditor.md`, `agents/ux-ui-designer.md`, `agents/qa-integrator.md`, `templates/ai-context/SECURITY.md`, `templates/sprint/02_CONTRACT_AND_SECURITY.md`, `templates/sprint/04_QA_AND_SECURITY_REPORT.md`, `docs/ai-context/SECURITY.md`, `docs/ai-context/BACKLOG.md`, `docs/ai-context/AI_PROPOSALS.md`, `templates/ai-context/AI_PROPOSALS.md`, `.github/workflows/ci.yml`

## 2.4 Security, Visibility Profile & Legal Compliance by Design (`DF-007`, `DF-014` & `DF-015`)
- **Repository Visibility Profile:** `PUBLIC (Hardened)`
- **Trust Boundaries & Entrypoints Touched:** `.github/dependabot.yml` (automated dependency PR config), `.github/workflows/ci.yml` (CI validation), agent/skill instruction files.
- [x] Zero new runtime dependencies (100% stdlib core preserved; all recommended tools free/OSS)
- [x] Zero personal paths, personal emails, LAN IPs, or secrets introduced
- [x] Existing CI job names (`validate-plugin`, `cross-os-tests`, `secret-scan`) and minimal `permissions:` preserved
- [x] Legal triggers evaluated: `PUBLIC` repo — zero new license/PII/ToS risks introduced; strengthens vulnerability reporting and supply-chain hygiene.
