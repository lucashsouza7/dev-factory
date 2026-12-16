---
name: stage-04-quality-gates
description: >-
  Dev Factory Stage 04 (Quality Gates: Security Audit + Mandatory Humanizer
  Pass). Runs AppSec checks (secrets, OWASP, auth, dependencies) and forces all
  user-facing copy (UI, CLI, API messages, READMEs, BACKLOG) through the
  humanizer skill before HITL.
---

# Stage 04 — Quality Gates (Security + Humanizer)

**Must pass 100% before reaching the user in Stage 05 (HITL).**

## 4.1 Security Gate (`security-auditor`)
Verify against `02_CONTRACT_AND_SECURITY.md` and `docs/ai-context/SECURITY.md`:
1. **Zero Exposed Secrets:** Scan diff and repo for API keys, tokens, passwords, private keys, or committed `.env` files.
2. **Input Validation & Injection Safety:** Check SQL/NoSQL injection, XSS, command injection, path traversal, and SSRF on all new/modified entry points.
3. **Auth & Permissions:** Confirm access controls and least-privilege checks cannot be bypassed.
4. **Log & Error Hygiene:** Confirm structured logs match the Observability Contract in `02_CONTRACT_AND_SECURITY.md` (no stray debug `print`/`console.log`, required fields present) and that stack traces, PII, tokens, and secrets are never leaked in logs or API responses.
5. **Dependencies & Config:** Run free/OSS dependency/vulnerability checks (e.g., `pip-audit`, `npm audit`, `gitleaks` if installed) and review container/runtime permissions.
6. Append findings and PASS/FAIL status to `docs/sprints/sprint-XX/04_QA_AND_SECURITY_REPORT.md`.

*If FAIL:* Return immediately to Stage 03 to fix before continuing.

## 4.2 Mandatory Humanizer & Locale/Timezone Consistency Gate
Load and apply the **`humanizer`** skill to **every** human-facing text created or modified in this sprint:
- Frontend UI labels, headings, empty states, tooltips, onboarding copy.
- Terminal / CLI output messages and help text.
- API error and status messages shown to users.
- `README.md` (English) and `README.pt-BR.md` (Portuguese) updates.
- `docs/ai-context/BACKLOG.md` updates.

Verify:
1. **Humanized Copy:** Zero AI clichés, natural tone, and intact technical accuracy/links/code.
2. **UI Language & Locale Consistency:** Zero mixed-language UI or date/number outputs (for example, no Portuguese dates inside an English interface); all formatters receive an explicit locale matching the active UI language.
3. **Timestamp & Timezone Standard:** Admin/technical timestamps render as `YYYY-MM-DD HH:MM:SS <TZ>` in the user's detected local machine/browser timezone, backed by automated tests from Stage 3.5.

## Exit Gate
- [ ] Security Gate = **PASS** recorded in `04_QA_AND_SECURITY_REPORT.md`.
- [ ] Humanizer Gate = **PASS** on all user-facing strings and docs.
- [ ] Locale, Date/Time & Timezone Consistency = **PASS** recorded in `04_QA_AND_SECURITY_REPORT.md`.
- [ ] Proceed to **Stage 05 (HITL)**.
