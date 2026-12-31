---
name: stage-00-bootstrap
description: >-
  Dev Factory Stage 00 (Project Bootstrap & GitHub Setup). Run once when
  initializing a new software project from an initial specification to confirm
  Public/Private visibility and Release Management preferences, create
  docs/ai-context/ (including DESIGN.md if UI and REGRESSION_MATRIX.md),
  free/open-source GitHub Actions CI (+ release.yml & bilingual CHANGELOGs when
  enabled), .gitignore, templates, and the initial humanized BACKLOG.md.
---

# Stage 00 — Project Bootstrap & GitHub Setup

**Run once per new project.** Everything created here is later reviewed and evolved during Stages `01`, `02.1`, `06`, and `07`.

## Inputs
- Initial project documentation / specification provided by the user.

## Mandatory Procedure
1. **Parse Initial Spec + Confirm Repository Visibility & Release Governance (`DF-014` & `DF-016`):**
   - Extract core value proposition, target platforms/surfaces (Web, Mobile, Browser Extension, Desktop, CLI), tech stack, architecture boundaries, security/privacy/license constraints, supported UI languages, and non-goals.
   - **Always ask the Product Owner two mandatory governance questions on initialization (never assume):**
     1. **Repository Visibility (`DF-014`):** Will this repository be **`PUBLIC`** or **`PRIVATE`**?
     2. **Release Management (`DF-016`):** Do you want automated **Release Management (`ENABLED` or `DISABLED`)** (Semantic Versioning, mirrored `CHANGELOG.md` + `CHANGELOG.pt-BR.md`, latest 3 releases in both READMEs, and post-merge `.github/workflows/release.yml`)?
   - If key architectural, platform, or compliance requirements are genuinely ambiguous, run a brief focused **Grill-Me Ambiguity Check** (resolve one decision branch at a time with the user) before generating bootstrap artifacts.
2. **Initialize AI-First Memory (`docs/ai-context/`):**
   Copy and populate the templates from this plugin's `templates/ai-context/` directory:
   - `PRODUCT.md` (vision, core business rules, scope boundaries — AI-first, English)
   - `ARCHITECTURE.md` (stack, active platform surfaces, **Project Priority Drivers (`DF-017`)**, `Release Management: ENABLED | DISABLED`, planned folder map, data/service boundaries, Architectural Invariants, Observability & Logging Standard, and Locale / Multi-Language i18n / Date-Time / Timezone Standard — AI-first, English)
   - `SECURITY.md` (`Repository Visibility: PUBLIC | PRIVATE` + Public-Repo Hardening baseline when `PUBLIC`, secrets model, auth, threat surface, privacy/LGPD-GDPR baseline, project `LICENSE`, and dependency license policy — AI-first, English)
   - `DESIGN.md` (**only if the project has UI** — multi-platform visual source of truth with Core Brand Tokens + Platform Surface Adapters; skip for pure CLI/backend libs)
   - `REGRESSION_MATRIX.md` (empty living regression & smoke matrix ready to map 1:1 to `DELIVERIES.md`, including the 1-command cumulative regression command)
   - `DELIVERIES.md` (empty delivery ledger ready for Sprint 1)
   - `AI_PROPOSALS.md` (empty committee intake queue for future AI suggestions)
   - `LESSONS_LEARNED.md` (empty project-specific lessons log)
   - `BACKLOG.md` (initial vertical slices ordered by dependency + value; MUST pass `humanizer` skill!)
3. **GitHub, Public-Repo Hardening & Zero-Cost CI/CD Setup (GitHub Specialist):**
   Evaluate the project stack and configure only free/open-source tooling:
   - `.gitignore` & `.gitattributes` (enforce LF line endings for cross-platform safety, and ignore local log/backup artifacts such as `*.log`, `logs/`, and `*.bundle`).
   - `.github/PULL_REQUEST_TEMPLATE.md` (checklist: tests, cumulative regression, security/privacy/legal, humanizer, release notes if enabled, human merge).
   - `.github/workflows/ci.yml` (lint, **full cumulative unit/regression/smoke test command**, free secret scanning with `gitleaks` using `fetch-depth: 0` and minimal `permissions:`, free dependency audit like `pip-audit`/`npm audit`/`trivy`, plus personal-path/email anti-leak checks whenever `Repository Visibility: PUBLIC`).
   - **Grouped Dependabot Config (`DF-002e`):** Copy `templates/github/dependabot.yml` -> `.github/dependabot.yml` (keeping grouped weekly `github-actions` updates enabled and uncommenting only ecosystems used by this project).
   - **When `Repository Visibility: PUBLIC` (`DF-014` + `DF-002d`):** Ensure `LICENSE` and `SECURITY.md` (plus `THIRD_PARTY_NOTICES.md` if adapting OSS) are created before the first public push, run `python3 ~/.gemini/config/plugins/dev-factory/scripts/git_privacy_hygiene.py audit --include-history` to confirm zero local paths or personal emails exist, and present the concrete zero-cost **Public-Repository GitHub Settings Checklist** (also tracked in `docs/ai-context/SECURITY.md`) for the PO to enable on GitHub:
     - **Branch Ruleset (`Protect main`):** Require Pull Request before merging, require passing CI status checks, block force pushes and branch deletions, and enforce human-only merge.
     - **Actions:** Require approval for all outside collaborators / external fork PR workflows, and set default `GITHUB_TOKEN` permissions to **read-only**.
     - **General:** Enable **Release immutability** (when Release Management is enabled), suggest updating pull request branches, and automatically delete head branches after merge.
     - **Code Security (Free on Public Repos):** Enable **Private Vulnerability Reporting**, **Dependency Graph**, **Dependabot alerts**, **Dependabot grouped security updates**, **Malware alerts**, **Secret Protection**, and **Push Protection**.
   - **When `Repository Visibility: PRIVATE`:** Recommend enabling free Branch Protection / Ruleset on `main` (require PR + passing CI checks) and read-only default Actions token permissions.
   - **When `Release Management: ENABLED` (`DF-016`):** Copy `templates/CHANGELOG.md` -> `CHANGELOG.md`, `templates/CHANGELOG.pt-BR.md` -> `CHANGELOG.pt-BR.md`, and `templates/github/workflows/release.yml` -> `.github/workflows/release.yml`.
4. **Professional Bilingual READMEs (`DF-011` & `DF-016`):**
   - Copy and populate `templates/README.md` (English, primary) and `templates/README.pt-BR.md` (Portuguese, secondary) with top cross-links, CI/license/stack badges, concrete value summary, architecture diagram (`archify-diagrams` SVG/PNG in `docs/assets/` or Mermaid fallback), screenshot slots, prerequisites, multi-OS 1-command Quick Start, config table, project layout, test/CI commands, `Recent Releases` / `Versões Recentes` (latest 3 releases when `Release Management: ENABLED`, or remove that section when `DISABLED`), and contributing/license footer.
   - Run `python3 ~/.gemini/config/plugins/dev-factory/scripts/humanizer_lint.py README.md README.pt-BR.md docs/ai-context/BACKLOG.md` (plus `CHANGELOG.md CHANGELOG.pt-BR.md` if enabled) and confirm exit code `0`.
5. **Project-Local Skills Check:**
   - Check if stack-specific skills or rules should live in `<repo>/.agents/skills/` or `.agents/rules/`.

## Exit Gate
- [ ] `Repository Visibility` (`PUBLIC` or `PRIVATE`) and `Release Management` (`ENABLED` or `DISABLED`) were explicitly confirmed by the PO and recorded in `SECURITY.md` and `ARCHITECTURE.md`.
- [ ] All required files in `docs/ai-context/` exist in English (`BACKLOG.md` humanized; `ARCHITECTURE.md` includes Observability + Locale/i18n + Release Management setting; `SECURITY.md` includes Visibility + Legal/Compliance baseline; `REGRESSION_MATRIX.md` exists; `DESIGN.md` exists if project has UI).
- [ ] `.gitignore`, `.gitattributes`, PR template, `.github/dependabot.yml`, and initial free CI workflow (plus `release.yml` and mirrored `CHANGELOG*.md` when enabled, and `LICENSE`/`SECURITY.md` + `git_privacy_hygiene.py audit` PASS + Public-Repo GitHub Settings Checklist presented when `PUBLIC`) are in place.
- [ ] `README.md`, `README.pt-BR.md` (and `CHANGELOG*.md` if enabled) follow `DF-011`/`DF-016`, include cross-links, and pass `scripts/humanizer_lint.py` with exit code `0`.
- [ ] Present the initial `BACKLOG.md` to the user and invite them to proceed to **Stage 01** to approve Sprint 1.
