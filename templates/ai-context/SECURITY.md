# Security & Legal Compliance Baseline (AI-First)
> Updated whenever auth, secrets, data handling, licenses, privacy obligations, or CI security controls change.

## Secrets & Credentials Model
- **Storage:** <e.g., encrypted local vault, no committed .env>
- **Redaction:** <where logs/traces strip secrets and PII>

## Auth & Access Control
- <Roles, session model, local-only vs. multi-user boundaries>

## Threat Surface & Controls
| Surface | Risk | Mitigation |
| :--- | :--- | :--- |
| <e.g., URL ingestion> | <SSRF / XSS> | <validation / sanitization> |

## Legal & Compliance Baseline (`DF-007`)
- **Project License:** `<e.g., MIT / Apache-2.0 — verify LICENSE file exists>`
- **Dependency License Policy:** `<Allowed SPDX families, e.g., MIT, Apache-2.0, BSD, ISC; flag copyleft GPL/AGPL for PO review>`
- **Privacy / LGPD / GDPR Scope:** `<None (local-only, zero PII) | Personal data fields, legal basis/consent, retention, export/delete path>`
- **Third-Party API / Scraping ToS Boundaries:** `<Official APIs only, rate limits, robots.txt & attribution rules>`
- **Required Notices:** `<LICENSE, THIRD_PARTY_NOTICES.md, Privacy Policy / Terms / AI disclosure if applicable>`

## Active Free Security & Compliance Checks (CI / Local)
- [ ] Secret scan (`gitleaks` / regex check)
- [ ] Dependency audit (`pip-audit` / `npm audit` / `trivy`)
- [ ] License check (`pip-licenses` / `license-checker` / manifest audit)
- [ ] Branch protection on `main` (human-only merge)
