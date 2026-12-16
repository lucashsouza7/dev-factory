---
name: stage-02-readiness-contracts
description: >-
  Dev Factory Stage 02 (Readiness Audit, Contracts, UX Sketch & Security by
  Design). Audits skills, tools, and free GitHub Actions across all affected
  layers, then produces CONTRACT.md and the sprint AppSec checklist before any
  code is written.
---

# Stage 02 — Readiness Audit, Contracts & Security by Design

**Role:** Tech Lead / Architect + AppSec + GitHub/DevOps Specialist.

## Inputs
- Approved `docs/sprints/sprint-XX/01_SCOPE.md`
- `docs/ai-context/ARCHITECTURE.md`, `SECURITY.md`, `LESSONS_LEARNED.md`

## Mandatory Sub-Stages

### 2.1 Layer, Skills & DevOps Readiness Audit
Review **every layer** touched by this sprint (Infra, Data, Backend, Frontend/CLI, AI/Agents, Security, Docs):
1. **Skills & Rules Check:** Do we have all needed global + project-local skills (`.agents/skills/`) for this sprint's stack? If a gap exists, propose/add a free/open-source skill or local rule before coding.
2. **Zero-Cost Dependency Check:** Any new library/tool must be free/open-source and justified by the `ponytail-minimalism` ladder (do not add a library if stdlib or existing code solves it).
3. **GitHub / CI Evolution Check:** Did this sprint introduce a new language, framework, container, or security requirement? If YES, include updating `.github/workflows/ci.yml`, `.gitignore`, or branch protection recommendations in this sprint's Infra/DevOps scope.
4. **Local LLM / Ollama Advisor Check (if project uses Ollama):** Run the `ollama-model-advisor` skill (`python3 ~/.gemini/config/plugins/dev-factory/scripts/ollama_model_advisor.py`) to detect host hardware specs (RAM, CPU/GPU, and safe OS + Docker headroom), compare locally installed models against newer releases, and record the recommended balanced model in `02_CONTRACT_AND_SECURITY.md`.
5. **Sub-Stage Activation Plan:** Explicitly declare which Stage 03 sub-stages are needed (`3.1 Infra/Data`, `3.2 Backend`, `3.3 Frontend/CLI`, `3.4 Integration`, `3.5 Automated QA`). Skip sub-stages not touched by this sprint.

### 2.2 UX Mini-Sketch (only if sprint adds/changes UI)
- Provide a concise ASCII/text layout + user flow of new or changed screens in `02_CONTRACT_AND_SECURITY.md`.
- If the visual change is major/ambiguous, briefly confirm the layout with the user before Stage 03 to avoid HITL rework.

### 2.3 Sprint Contracts & Security by Design
Write `docs/sprints/sprint-XX/02_CONTRACT_AND_SECURITY.md` (English, AI-first, ultra-precise):
- **API / Interface Contracts:** Exact endpoints, HTTP methods, request/response JSON schemas, SSE events, error codes, and CLI flags.
- **Data / Schema Contracts:** Tables, columns, migrations, rollback strategy, and seed/test data for HITL.
- **Observability & Logging Contract:** Key business/error events to log, log levels (`DEBUG`/`INFO`/`WARN`/`ERROR`), `correlation_id`/`request_id` propagation across layers, health/readiness check (if applicable), and exact command to view local logs during HITL.
- **Locale, Date/Time & Timezone Contract:** Active UI language/locale lock (zero mixed-language UI or date outputs), UTC ISO-8601 backend/API timestamps, and `YYYY-MM-DD HH:MM:SS <TZ>` formatting for admin/technical timestamps using the user's detected local machine/browser timezone.
- **Security by Design Checklist (AppSec):** Secrets handling, auth/authz checks, input validation, injection/XSS/SSRF risks, privacy/PII/secret redaction in structured logs.
- **Files Touched Map:** Exact files to create or modify (prevents scope creep).

## Exit Gate
- [ ] `docs/sprints/sprint-XX/02_CONTRACT_AND_SECURITY.md` exists and is complete.
- [ ] Readiness Audit completed (skills, free tools, GitHub Actions updates accounted for).
- [ ] Proceed to **Stage 03**.
