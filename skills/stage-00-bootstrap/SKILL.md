---
name: stage-00-bootstrap
description: >-
  Dev Factory Stage 00 (Project Bootstrap & GitHub Setup). Run once when
  initializing a new software project from an initial specification to create
  docs/ai-context/ (including DESIGN.md if UI and REGRESSION_MATRIX.md),
  free/open-source GitHub Actions CI, .gitignore, templates, and the initial
  humanized BACKLOG.md.
---

# Stage 00 — Project Bootstrap & GitHub Setup

**Run once per new project.** Everything created here is later reviewed and evolved during Stages `01`, `02.1`, `06`, and `07`.

## Inputs
- Initial project documentation / specification provided by the user.

## Mandatory Procedure
1. **Parse Initial Spec (+ Optional Grill-Me Check):**
   - Extract core value proposition, target platforms/surfaces (Web, Mobile, Browser Extension, Desktop, CLI), tech stack, architecture boundaries, security/privacy/license constraints, supported UI languages, and non-goals.
   - If key architectural, platform, or compliance requirements are genuinely ambiguous, run a brief focused **Grill-Me Ambiguity Check** (resolve one decision branch at a time with the user) before generating bootstrap artifacts.
2. **Initialize AI-First Memory (`docs/ai-context/`):**
   Copy and populate the templates from this plugin's `templates/ai-context/` directory:
   - `PRODUCT.md` (vision, core business rules, scope boundaries — AI-first, English)
   - `ARCHITECTURE.md` (stack, active platform surfaces, planned folder map, data/service boundaries, Observability & Logging Standard, and Locale / Multi-Language i18n / Date-Time / Timezone Standard — AI-first, English)
   - `SECURITY.md` (secrets model, auth, threat surface, privacy/LGPD-GDPR baseline, project `LICENSE`, and dependency license policy — AI-first, English)
   - `DESIGN.md` (**only if the project has UI** — multi-platform visual source of truth with Core Brand Tokens + Platform Surface Adapters; skip for pure CLI/backend libs)
   - `REGRESSION_MATRIX.md` (empty living regression & smoke matrix ready to map 1:1 to `DELIVERIES.md`, including the 1-command cumulative regression command)
   - `DELIVERIES.md` (empty delivery ledger ready for Sprint 1)
   - `AI_PROPOSALS.md` (empty committee intake queue for future AI suggestions)
   - `LESSONS_LEARNED.md` (empty project-specific lessons log)
   - `BACKLOG.md` (initial vertical slices ordered by dependency + value; MUST pass `humanizer` skill!)
3. **GitHub & Zero-Cost CI/CD Setup (GitHub Specialist):**
   Evaluate the project stack and configure only free/open-source tooling:
   - `.gitignore` & `.gitattributes` (enforce LF line endings for cross-platform safety, and ignore local log artifacts such as `*.log` and `logs/`).
   - `.github/PULL_REQUEST_TEMPLATE.md` (checklist: tests, cumulative regression, security/legal, humanizer, human merge).
   - `.github/workflows/ci.yml` (if applicable: lint, **full cumulative unit/regression/smoke test command**, free secret scanning like `gitleaks`, free dependency audit like `pip-audit`/`npm audit`/`trivy`).
   - Recommend free GitHub Branch Protection settings on `main` (require PR + passing CI checks) for the user to enable on GitHub.
4. **Professional Bilingual READMEs (`DF-011`):**
   - Copy and populate `templates/README.md` (English, primary) and `templates/README.pt-BR.md` (Portuguese, secondary) with top cross-links, CI/license/stack badges, concrete value summary, architecture diagram (`archify-diagrams` SVG/PNG in `docs/assets/` or Mermaid fallback), screenshot slots, prerequisites, multi-OS 1-command Quick Start, config table, project layout, test/CI commands, and contributing/license footer.
   - Run `python3 ~/.gemini/config/plugins/dev-factory/scripts/humanizer_lint.py README.md README.pt-BR.md docs/ai-context/BACKLOG.md` and confirm exit code `0`.
5. **Project-Local Skills Check:**
   - Check if stack-specific skills or rules should live in `<repo>/.agents/skills/` or `.agents/rules/`.

## Exit Gate
- [ ] All required files in `docs/ai-context/` exist in English (`BACKLOG.md` humanized; `ARCHITECTURE.md` includes Observability + Locale/i18n standards; `SECURITY.md` includes Legal/Compliance baseline; `REGRESSION_MATRIX.md` exists; `DESIGN.md` exists if project has UI).
- [ ] `.gitignore`, `.gitattributes`, PR template, and initial free CI workflow (running the cumulative regression suite) are in place.
- [ ] `README.md` and `README.pt-BR.md` follow the `DF-011` standard, include cross-links, and pass `scripts/humanizer_lint.py` with exit code `0`.
- [ ] Present the initial `BACKLOG.md` to the user and invite them to proceed to **Stage 01** to approve Sprint 1.
