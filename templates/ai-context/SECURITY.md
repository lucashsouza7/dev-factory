# Security & Legal Compliance Baseline (AI-First)
> Updated whenever repository visibility, auth, secrets, data handling, licenses, privacy obligations, or CI security controls change.

## Repository Visibility & Hardening Profile (`DF-014`)
- **Repository Visibility:** `PUBLIC` | `PRIVATE` *(confirm explicitly with PO at Stage 00/01; never assume)*
- **Public-Repo Hardening (Mandatory when `PUBLIC`):**
  - Zero local machine paths (`/Users/<name>`, `/home/<name>`, `C:\Users\<name>`), personal consumer emails, private LAN IPs, or private client identifiers in tracked files or commit history (`scripts/git_privacy_hygiene.py audit`).
  - Full-history secret scanning (`gitleaks` with `fetch-depth: 0`) and minimal `permissions:` blocks in GitHub Actions workflows.
  - Zero real PII or customer data in seeds, fixtures, screenshots, or HTML prototypes.
  - Mandatory `LICENSE`, `SECURITY.md`, and `THIRD_PARTY_NOTICES.md` (when adapting OSS) verified before public release.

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
- [ ] Secret scan (`gitleaks` with `fetch-depth: 0` / local PreToolUse hook)
- [ ] Public privacy & path anti-leak scan (`scripts/git_privacy_hygiene.py audit` when `PUBLIC`)
- [ ] Dependency audit (`pip-audit` / `npm audit` / `trivy`) & unused-dependency audit (`deptry` / `knip` / `go mod tidy` / `cargo-machete`)
- [ ] Grouped Dependabot updates (`.github/dependabot.yml`)
- [ ] License check (`pip-licenses` / `license-checker` / manifest audit)

## GitHub Repository Settings Checklist (`DF-002d` — Zero-Cost Hardening)
> Verify these settings on GitHub (mandatory when `Repository Visibility: PUBLIC`; apply applicable Branch/Actions rules when `PRIVATE`).
- [ ] **Branch Ruleset (`Protect main`):** Require Pull Request before merging, require passing CI status checks, block force pushes and branch deletions, human-only merge
- [ ] **Actions Permissions:** Require approval for external fork PR workflows + set default `GITHUB_TOKEN` to **read-only**
- [ ] **General Settings:** Enable **Release immutability** (if Release Management is `ENABLED`), suggest updating PR branches, and auto-delete head branches
- [ ] **Code Security (Free on `PUBLIC` repos):** Enable **Private Vulnerability Reporting**, **Dependency Graph**, **Dependabot alerts**, **Dependabot grouped security updates**, **Malware alerts**, **Secret Protection**, and **Push Protection**
