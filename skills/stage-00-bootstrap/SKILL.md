---
name: stage-00-bootstrap
description: >-
  Dev Factory Stage 00 (Project Bootstrap & GitHub Setup). Run once when
  initializing a new software project from an initial specification to create
  docs/ai-context/, free/open-source GitHub Actions CI, .gitignore, templates,
  and the initial humanized BACKLOG.md.
---

# Stage 00 — Project Bootstrap & GitHub Setup

**Run once per new project.** Everything created here is later reviewed and evolved during Stages `01`, `02.1`, `06`, and `07`.

## Inputs
- Initial project documentation / specification provided by the user.

## Mandatory Procedure
1. **Parse Initial Spec:** Extract core value proposition, tech stack, architecture boundaries, security constraints, and non-goals.
2. **Initialize AI-First Memory (`docs/ai-context/`):**
   Copy and populate the templates from this plugin's `templates/ai-context/` directory:
   - `PRODUCT.md` (vision, core business rules, scope boundaries — AI-first, English)
   - `ARCHITECTURE.md` (stack, planned folder map, data/service boundaries, Observability & Logging Standard — structured JSON or `key=value`, levels `DEBUG`/`INFO`/`WARN`/`ERROR`, fields `timestamp`, `level`, `service`, `event`, `correlation_id`, `stdout`/`stderr` sink, stdlib/free OSS logger first, zero-PII/secret redaction — and Locale, Date/Time & Timezone Standard — explicit UI locale lock preventing mixed-language UI/date outputs, UTC ISO-8601 storage, and `YYYY-MM-DD HH:MM:SS <TZ>` admin/technical timestamps in the user's detected local timezone — AI-first, English)
   - `SECURITY.md` (secrets model, auth, threat surface, privacy rules — AI-first, English)
   - `DELIVERIES.md` (empty delivery ledger ready for Sprint 1)
   - `AI_PROPOSALS.md` (empty committee intake queue for future AI suggestions)
   - `LESSONS_LEARNED.md` (empty project-specific lessons log)
   - `BACKLOG.md` (initial vertical slices ordered by dependency + value; MUST pass `humanizer` skill!)
3. **GitHub & Zero-Cost CI/CD Setup (GitHub Specialist):**
   Evaluate the project stack and configure only free/open-source tooling:
   - `.gitignore` & `.gitattributes` (enforce LF line endings for cross-platform safety, and ignore local log artifacts such as `*.log` and `logs/`).
   - `.github/PULL_REQUEST_TEMPLATE.md` (checklist: tests, security, humanizer, human merge).
   - `.github/workflows/ci.yml` (if applicable: lint, unit tests, free secret scanning like `gitleaks`, free dependency audit like `pip-audit`/`npm audit`/`trivy`).
   - Recommend free GitHub Branch Protection settings on `main` (require PR + passing CI checks) for the user to enable on GitHub.
4. **Bilingual README Skeleton:**
   - Create `README.md` (English, primary) and `README.pt-BR.md` (Portuguese, secondary) with top cross-links (`[English](./README.md) | [Português](./README.pt-BR.md)`), both passed through `humanizer`.
5. **Project-Local Skills Check:**
   - Check if stack-specific skills or rules should live in `<repo>/.agents/skills/` or `.agents/rules/`.

## Exit Gate
- [ ] All 7 files in `docs/ai-context/` exist in English (`BACKLOG.md` humanized; `ARCHITECTURE.md` includes the Observability & Logging Standard).
- [ ] `.gitignore`, `.gitattributes`, PR template, and initial free CI workflow (if needed) are in place.
- [ ] `README.md` and `README.pt-BR.md` exist with cross-links and humanized prose.
- [ ] Present the initial `BACKLOG.md` to the user and invite them to proceed to **Stage 01** to approve Sprint 1.
