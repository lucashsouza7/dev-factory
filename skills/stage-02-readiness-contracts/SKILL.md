---
name: stage-02-readiness-contracts
description: >-
  Dev Factory Stage 02 (Readiness Audit, Multi-Platform DESIGN.md, Interactive
  UI Prototyping Approval Gate, Regression Impact Check, Contracts, i18n,
  Security & Legal by Design). Audits skills, tools, and free GitHub Actions,
  validates interactive prototypes with the PO for UI sprints (Checkpoint #1.5),
  and produces 02_CONTRACT_AND_SECURITY.md before any code is written.
---

# Stage 02 — Readiness Audit, Contracts, Design & Compliance

**Role:** Tech Lead / Architect + AppSec + UX/UI Designer + Legal & Compliance + GitHub/DevOps Specialist.

## Inputs
- Approved `docs/sprints/sprint-XX/01_SCOPE.md`
- `docs/ai-context/ARCHITECTURE.md`, `SECURITY.md`, `DESIGN.md` (if UI), `REGRESSION_MATRIX.md`, `LESSONS_LEARNED.md`

## Mandatory Sub-Stages

### 2.1 Layer, Knowledge Discovery, Regression Impact & DevOps Readiness Audit
Review **every layer** touched by this sprint (Infra, Data, Backend, Frontend/CLI, UX/UI, AI/Agents, Security, Legal, Docs):
1. **Skills, Live Docs & Knowledge Discovery (`DF-017` + `DF-018`):**
   - Check whether all needed global + project-local skills (`.agents/skills/`) exist for this sprint's stack.
   - When discovering external skills (`skills.sh`), curated `awesome-*` OSS libraries, free APIs (`public-apis/public-apis`), or live library APIs (`upstash/context7` MCP with graceful `search_web` fallback), follow `skills/knowledge-discovery/SKILL.md`: verify SPDX license & ToS (`DF-007`) and audit external skill files for prompt injection, hidden shell commands, or credential reads (`DF-015`) before adopting.
2. **Zero-Cost Dependency Check & Multi-Path Architecture Decision Matrix (`DF-017`):**
   - Any new library/tool must be free/open-source, license-compatible (`DF-007`), and justified by the `ponytail-minimalism` ladder.
   - For non-trivial architectural choices, score **2–3 viable free/OSS paths** against `docs/ai-context/ARCHITECTURE.md`'s **Project Priority Drivers** in `02_CONTRACT_AND_SECURITY.md` before locking the chosen approach.
3. **Optional Critical-Domain TDD (`DF-017`):**
   - If the sprint touches high-risk logic (auth/permissions, billing/ledger, parsers, state machines, cryptography, or destructive data migrations), mark `Critical-Domain TDD: ENABLED` in `02_CONTRACT_AND_SECURITY.md` so Stage 03 writes failing specification tests first (Red-Green-Refactor) for those modules.
4. **GitHub / CI / Settings Sync / Release Workflow & Optional Windows Shell Note (`DF-020` + `DF-002f`):**
   - Did this sprint introduce a new language, framework, container, or security requirement? If YES, include updating `.github/workflows/ci.yml` (confirming the **full cumulative regression suite** runs in CI), `.github/dependabot.yml`, `.gitignore`, or branch protection recommendations in Stage 3.1.
   - **GitHub Repository Settings Drift Check (`DF-002f` — `PUBLIC` and `PRIVATE`):** Check whether this sprint adds or renames required CI workflow jobs, changes `Repository Visibility` (`PUBLIC` <-> `PRIVATE`), adds GHCR/container packages, or expands workflow `permissions:`. Record any required GitHub ruleset or repository settings updates in `02_CONTRACT_AND_SECURITY.md` so Stage 04.1 and Stage 07 notify the PO clearly before merge.
   - If `Release Management: ENABLED` in `ARCHITECTURE.md` and `.github/workflows/release.yml` or `CHANGELOG*.md` do not exist yet, schedule initializing them from `templates/` in Stage 3.1.
   - **Optional Windows Shell Acceleration (`DF-020`):** On Windows workstations experiencing slow POSIX-style shell startup, developers may optionally evaluate `QwinkleTee/fastsh` after verifying its official release **SHA-256 checksum** (`Get-FileHash <file> -Algorithm SHA256`). **Security Warning:** Always keep `git` and `gh` commands routed through the standard shell/hook path so `hooks.json` (`scripts/secret_and_merge_guard.py`) guardrails remain 100% active.
5. **Regression Impact Check (`DF-009`):** Inspect `docs/ai-context/REGRESSION_MATRIX.md` and explicitly list every previously shipped `Feature ID` sharing code, schemas, APIs, or UI paths with this sprint. Mark **`Shared Core Paths Changed = YES/NO`** (when `YES`, Stage 05 HITL MUST include an Existing-Flow Smoke Check).
6. **Local LLM / Ollama Advisor Check (if project uses Ollama):** Run `python3 ~/.gemini/config/plugins/dev-factory/scripts/ollama_model_advisor.py` and record the safe memory budget and balanced model recommendation in `02_CONTRACT_AND_SECURITY.md`.
7. **Sub-Stage Activation Plan:** Explicitly declare which Stage 03 sub-stages are needed (`3.1 Infra/Data`, `3.2 Backend`, `3.3 Frontend/CLI`, `3.4 Integration`, `3.5 Automated QA`). Skip sub-stages not touched by this sprint.

### 2.2a UX/UI Design Contract & Multi-Platform `DESIGN.md` (`DF-008`, only if sprint adds/changes UI)
Engage `ux-ui-designer` to prevent generic AI-looking interfaces:
- **Create or Update `docs/ai-context/DESIGN.md`:** Anchor visual direction in the curated 100% free/open-source catalog (`https://styles.refero.design/`, `VoltAgent/awesome-design-md`, `google-labs-code/design.md`, `component.gallery`, `checklist.design`, `godly.website`, `land-book.com`).
- **Multi-Platform Consistency:** Define shared **Core Brand Tokens** (colors + WCAG AA contrast, typography, spacing, radii, elevation, motion, anti-AI-slop rules) plus explicit **Platform Surfaces & Overrides** for every surface the product ships (Web, Mobile iOS/Android, Browser Extension, Desktop, etc.). When adding a new surface later, inherit 100% of core tokens.
- **Sprint UI Sketch:** Add a concise flow/state overview (`default`, `loading`, `empty`, `error`) to `02_CONTRACT_AND_SECURITY.md`.

### 2.2b Interactive UI Prototyping & Prototype Approval Gate (`DF-013` — `ui-prototyper` — HARD STOP Checkpoint #1.5)
- **Auto-Trigger:** Mandatory whenever the sprint creates **new UI screens/flows**, adds a **new platform surface**, or performs a **UI/UX redesign**.
- **Skip Rule:** Mark `Prototype Gate: N/A` for backend/API/CLI/infra sprints or trivial 1-line copy/color bug fixes with no layout or flow change.
- **Procedure (follow `skills/ui-prototyping/SKILL.md`):**
  1. **Dynamic Variant Count:** If `DESIGN.md` does not exist yet OR this is a UI/platform redesign, **ask the PO how many distinct options they want** before generating, and prototype **every active platform surface** (Web, Mobile, Extension, Desktop). If `DESIGN.md` already exists and the sprint adds a screen inside the established visual identity (no redesign), build 1 faithful functional prototype across all touched surfaces (or ask if the PO wants flow variations when genuine UX trade-offs exist).
  2. Build a zero-build, 100% offline clickable HTML prototype at `docs/sprints/sprint-XX/prototypes/index.html` with the interactive Review Toolbar (Variants, Active Platform Viewports, `Default`/`Loading`/`Empty`/`Error`/`Stress` states, and Live Locale Switcher if i18n) plus the UX & Performance-by-Design budget (`CLS = 0`, `<100ms` feedback, keyboard/a11y, realistic data — zero Lorem Ipsum).
  3. Record options, UX trade-offs, and performance budget in `docs/sprints/sprint-XX/02_PROTOTYPE_REVIEW.md` and give the PO a 1-click browser preview command.
  4. **HARD STOP (Human Checkpoint #1.5):** Do **NOT** proceed to Stage 03 production coding until the PO explicitly approves a winning prototype (or hybrid direction). Lock the approved choice in `02_PROTOTYPE_REVIEW.md` and `02_CONTRACT_AND_SECURITY.md`.

### 2.3 Sprint Contracts, Observability & Multi-Language (i18n)
Write `docs/sprints/sprint-XX/02_CONTRACT_AND_SECURITY.md` (English, AI-first, ultra-precise):
- **API / Interface Contracts:** Exact endpoints, HTTP methods, request/response JSON schemas, SSE events, error codes, and CLI flags.
- **Data / Schema Contracts:** Tables, columns, migrations, rollback strategy, and seed/test data for HITL.
- **Observability & Logging Contract:** Key business/error events, log levels (`DEBUG`/`INFO`/`WARN`/`ERROR`), `correlation_id`/`request_id` propagation across layers, health/readiness check (if applicable), and exact 1-command local log view for HITL.
- **Locale, Multi-Language (i18n), Date/Time & Timezone Contract (`DF-005` + `DF-012`):**
  - Declare single-language lock OR all supported UI locales (e.g., `en-US`, `pt-BR`, `es-ES`).
  - For multi-language apps (`>= 2` locales), specify translation catalog structure, 100% key & placeholder parity requirement, longest-locale layout budget (`25%–35%` expansion across `375px`/`768px`/`1280px+`), and live language switching behavior.
  - Require UTC ISO-8601 API/storage timestamps and `YYYY-MM-DD HH:MM:SS <TZ>` admin/technical timestamps in the detected local timezone.
- **Files Touched Map:** Exact files to create or modify (prevents scope creep).

### 2.4 Security, Visibility Profile & Legal Compliance by Design (`DF-007`, `DF-014` & `DF-015`)
- **Repository Visibility Profile (`DF-014`):** Confirm `PUBLIC` or `PRIVATE` from `docs/ai-context/SECURITY.md`. When `PUBLIC`, require Public-Repo Hardening (zero personal paths/emails/LAN IPs, full-history secret scanning, minimal workflow permissions, zero real PII in fixtures/prototypes, and mandatory legal notices).
- **Trust-Boundary & AppSec Checklist (`DF-015`):** Identify new/changed trust boundaries and entrypoints, secrets handling, auth/authz checks, input validation, injection/XSS/SSRF risks, third-party skill safety, and PII/secret redaction in structured logs.
- **Legal & Compliance Check:** Evaluate the Trigger Matrix in `skills/legal-compliance/SKILL.md`. If ANY trigger fires (new dependencies/SPDX licenses, LGPD/GDPR PII/consent/retention/deletion, third-party API/scraping ToS, copyright/IP, public-repo notices), run `legal-compliance` and record requirements/mitigations in `02_CONTRACT_AND_SECURITY.md` (escalating any high-risk blocker to the PO before coding).

## Exit Gate
- [ ] `docs/sprints/sprint-XX/02_CONTRACT_AND_SECURITY.md` exists and is complete (including `PUBLIC`/`PRIVATE` security profile and trust boundaries).
- [ ] Readiness Audit, Regression Impact Check (`REGRESSION_MATRIX.md`), and Legal Trigger check completed.
- [ ] `docs/ai-context/DESIGN.md` created/updated if the sprint touches UI.
- [ ] **Prototype Approval Gate (Checkpoint #1.5):** `02_PROTOTYPE_REVIEW.md` marked `APPROVED` by the PO (or `N/A` if no new UI screens/surfaces/redesign).
- [ ] Proceed to **Stage 03**.
