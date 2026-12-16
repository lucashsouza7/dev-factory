# Security & Compliance Baseline (AI-First)
> Updated whenever auth, secrets, data handling, or CI security controls change.

## Secrets & Credentials Model
- **Storage:** <e.g., encrypted local vault, no committed .env>
- **Redaction:** <where logs/traces strip secrets>

## Auth & Access Control
- <Roles, session model, local-only vs. multi-user boundaries>

## Threat Surface & Controls
| Surface | Risk | Mitigation |
| :--- | :--- | :--- |
| <e.g., URL ingestion> | <SSRF / XSS> | <validation / sanitization> |

## Active Free Security Checks (CI / Local)
- [ ] Secret scan (`gitleaks` / regex check)
- [ ] Dependency audit (`pip-audit` / `npm audit` / `trivy`)
- [ ] Branch protection on `main` (human-only merge)
