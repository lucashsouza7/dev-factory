# Sprint XX — Contracts, Readiness, Design & Compliance (Stage 02)

## 2.1 Readiness & Regression Impact Audit
- **Layers Touched:** `[ ] Infra/Data  [ ] Backend  [ ] Frontend/CLI  [ ] UX/UI  [ ] Integration  [ ] QA`
- **Skills / Tools Gap Check (+ Third-Party Skill Safety Audit):** <All present / New free OSS skill audited for license & prompt-injection safety>
- **GitHub Actions / Release / `.gitignore` Updates Needed:** <None / Exact updates (confirm cumulative regression suite runs in CI; check release.yml if Release Management is ENABLED)>
- **Regression Impact Check (`REGRESSION_MATRIX.md`):**
  - **Existing Feature IDs Sharing Code/Schema/UI:** `<None / List IDs from REGRESSION_MATRIX.md>`
  - **Shared Core Paths Changed (triggers Stage 05 HITL Smoke Check)?** `YES` | `NO`

## 2.2 UX/UI Design & Interactive Prototype Gate (`DF-008` + `DF-013`, if UI touched)
- **`docs/ai-context/DESIGN.md` Status:** `N/A (no UI)` | `CREATED` | `UPDATED` | `UNCHANGED (tokens bound)`
- **Active Platform Surfaces:** `[ ] Web  [ ] Mobile  [ ] Browser Extension  [ ] Desktop`
- **Stage 2.2b Prototype Gate (Checkpoint #1.5):** `N/A (no new screens/redesign)` | `PENDING` | `APPROVED -> docs/sprints/sprint-XX/02_PROTOTYPE_REVIEW.md`
- **Approved Prototype & UX Performance Budget:** `<Winning option + CLS=0 skeletons, <100ms feedback, debounce/pagination rules>`
- **Screen / State Flow Mini-Sketch:**
```text
<Simple ASCII wireframe + default/loading/empty/error state transitions, or N/A>
```

## 2.3 Interface, Data, Observability & i18n Contracts
- **Endpoints / CLI / Events:** `<Exact schemas, status codes, error shapes>`
- **Data / Migrations / Rollback:** `<Schema changes + safe rollback + HITL seed data>`
- **Observability & Logging:** `<Key events, log levels, correlation_id propagation, healthcheck (if any), and 1-command local log view>`
- **Locale, Multi-Language (i18n), Date/Time & Timezone (`DF-005` + `DF-012`):**
  - **Supported UI Locales:** `<e.g., en-US only | en-US (default), pt-BR, es-ES>`
  - **i18n Parity Rules (if >= 2 locales):** `100% key/placeholder parity, longest-locale layout check (375px/768px/1280px+), live switcher & functional parity`
  - **Timestamps:** `UTC ISO-8601 API/storage; admin/technical display YYYY-MM-DD HH:MM:SS <TZ> in detected local timezone`
- **Local LLM / Ollama Model (if applicable):** `<Host safe memory budget after OS+Docker headroom + recommended balanced model>`
- **Files to Create / Modify:** `<Exact file paths>`

## 2.4 Security, Visibility Profile & Legal Compliance by Design (`DF-007`, `DF-014` & `DF-015`)
- **Repository Visibility Profile:** `PUBLIC (Hardened)` | `PRIVATE (Standard)`
- **Trust Boundaries & Entrypoints Touched:** `<List HTTP/CLI/file/subprocess/skill boundaries>`
- [ ] Secrets & privacy hygiene verified (no hardcoded keys / `.env` leaks; zero local paths/personal emails/real PII when `PUBLIC`)
- [ ] Input validation & injection defenses specified
- [ ] Auth / access control boundaries specified
- [ ] Third-party agent skills / MCP configs audited against prompt injection & unauthorized execution (if applicable)
- [ ] Structured log & error redaction verified (no secrets, PII, tokens, or raw stack traces)
- [ ] **Legal Triggers Evaluated (`skills/legal-compliance/SKILL.md`):** `N/A (no triggers)` | `TRIGGERED -> checks below`
  - [ ] Open-source license compatibility (SPDX) & attribution verified
  - [ ] LGPD/GDPR privacy, consent, retention, and deletion path specified (if PII)
  - [ ] Third-party API / scraping Terms of Service & IP/asset rights verified
  - [ ] Required legal notices (`LICENSE`, `THIRD_PARTY_NOTICES.md`, Privacy/Terms) accounted for
