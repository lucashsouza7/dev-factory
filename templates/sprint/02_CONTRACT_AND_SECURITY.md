# Sprint XX — Contracts, Readiness & Security by Design (Stage 02)

## 2.1 Readiness Audit
- **Layers Touched:** `[ ] Infra/Data  [ ] Backend  [ ] Frontend/CLI  [ ] Integration  [ ] QA`
- **Skills / Tools Gap Check:** <All present / New free OSS skill or tool added>
- **GitHub Actions / `.gitignore` Updates Needed:** <None / Exact updates>

## 2.2 UX Mini-Sketch (if UI touched)
```text
<Simple ASCII wireframe + state transitions, or N/A>
```

## 2.3 Interface & Data Contracts
- **Endpoints / CLI / Events:** `<Exact schemas, status codes, error shapes>`
- **Data / Migrations / Rollback:** `<Schema changes + safe rollback + HITL seed data>`
- **Observability & Logging:** `<Key events, log levels, correlation_id propagation, healthcheck (if any), and 1-command local log view>`
- **Locale, Date/Time & Timezone:** `<Active UI locale lock (zero mixed-language UI/dates), UTC ISO-8601 API timestamps, admin/technical format YYYY-MM-DD HH:MM:SS <TZ> in detected local timezone>`
- **Local LLM / Ollama Model (if applicable):** `<Host safe memory budget after OS+Docker headroom + recommended balanced model>`
- **Files to Create / Modify:** `<Exact file paths>`

## 2.4 Security by Design Checklist
- [ ] Secrets handling verified (no hardcoded keys / `.env` leaks)
- [ ] Input validation & injection defenses specified
- [ ] Auth / access control boundaries specified
- [ ] Structured log & error redaction verified (no secrets, PII, tokens, or raw stack traces)
