---
name: legal-compliance
description: >-
  Dev Factory Legal & Compliance Specialist skill (DF-007). Supports two paths:
  automatic activation by Stages 01, 02, and 04 whenever legal triggers apply,
  or manual standalone invocation by the user to audit open-source licenses,
  copyright/IP, LGPD/GDPR privacy, third-party API/scraping ToS, and legal notices.
---

# Legal & Compliance Specialist (`DF-007`)

> **Guardrail Disclaimer:** This review is a preventive engineering compliance check, **not formal legal advice**. Whenever a high-risk legal issue appears (copyleft license conflict, sensitive regulated data, commercial scraping ambiguity, or IP ownership doubt), **STOP and escalate to the human PO** for explicit decision or formal legal counsel.

## Dual Invocation Paths
1. **Automatic Pipeline Path (Stages 01, 02, 04):** Evaluate the **Legal Trigger Matrix** below.
   - If **zero triggers apply** (e.g., internal refactor, styling tweak, bug fix with no new deps/data): record `Legal Check: N/A (no legal triggers)` in one line — zero wasted tokens.
   - If **one or more triggers apply**: run this full checklist (or dispatch the `legal-compliance` subagent for deep audits) and record findings in `01_SCOPE.md`, `02_CONTRACT_AND_SECURITY.md`, or `04_QA_AND_SECURITY_REPORT.md`.
2. **Manual On-Demand Path (User-Triggered):** Anytime the user asks for a legal, license, privacy, ToS, or compliance review (on a feature, dependency, PR, or full repository), run the full 5-area audit below immediately and deliver a structured risk report with concrete mitigations.

## Legal Trigger Matrix (Auto-Activation Criteria)
Activate automatically when a request, sprint, or diff touches ANY of:
- [ ] **New Dependencies / Bundled Code / Fonts / Icons:** License compatibility or third-party attribution impact.
- [ ] **Personal Data / Accounts / Telemetry / Analytics / Cookies:** LGPD / GDPR privacy, consent, retention, or deletion obligations.
- [ ] **External APIs, Webhooks, Scraping, or Browser Automation:** Third-party Terms of Service, `robots.txt`, rate limits, or data-use restrictions.
- [ ] **AI-Generated Content, Trademarks, Brand Assets, or Scraped Content:** Copyright, IP ownership, or disclosure obligations.
- [ ] **Public Release, Payments, Auth, Health, or Financial Domains:** Mandatory notices (`LICENSE`, `THIRD_PARTY_NOTICES.md`, Privacy Policy, Terms of Use) or regulatory boundaries.

## 5-Area Compliance Checklist

### 1. Open-Source License Compatibility (SPDX)
- Identify the project's declared `LICENSE` (flag if missing on a public repository).
- Inspect new or changed packages using free/OSS tools where available (`pip-licenses`, `license-checker`, Cargo/Go license lists, or manifest inspection).
- Flag **copyleft conflicts** (e.g., `GPL`, `AGPL`, `SSPL`, or non-commercial/proprietary licenses inside an `MIT`/`Apache-2.0` project) and require explicit PO sign-off before adding.
- Confirm bundled or adapted external code/skills preserve original license text and attribution in `THIRD_PARTY_NOTICES.md`.

### 2. Copyright, IP & Asset Rights
- Confirm icons, fonts, sample media, and datasets come from permissive/free licenses (e.g., SIL OFL, MIT, Apache-2.0, CC0) — never copy proprietary assets, brand logos, or copyrighted reference screenshots into production code.
- If the app generates or transforms user content with AI models, document ownership and AI-disclosure notices where relevant.

### 3. Privacy & Data Protection (LGPD / GDPR)
- **Data Minimization:** Collect only personal fields strictly required by the feature.
- **Legal Basis & Consent:** Explicit user consent / opt-in before collecting optional telemetry, cookies, emails, or sensitive personal data.
- **Retention & User Rights:** Define data storage location (local vs. cloud), retention window, and clear export/deletion paths (`right to erasure`).
- **Log & Backup Hygiene:** Confirm zero raw PII in structured logs, error responses, or public fixtures (cross-check with Stage 4.1 Security Gate).

### 4. Third-Party APIs, Scraping & Terms of Service (ToS)
- Confirm official APIs are used wherever available instead of unauthorized scraping.
- Never bypass authentication walls, paywalls, CAPTCHAs, rate limits, or explicit `robots.txt` / ToS prohibitions.
- Respect third-party attribution, caching, and data-redistribution limits specified in provider ToS.

### 5. Required Legal Notices & Public Artifacts
- Verify public repositories include `LICENSE` and, when adapting third-party open-source work, `THIRD_PARTY_NOTICES.md`.
- For user-facing web/mobile apps handling personal data, confirm Privacy Policy / Terms links and consent disclosures exist before shipping.

## Output Format (Compact, AI-First)
Record in the sprint artifact (or return directly on manual invocation):
- **Verdict:** `PASS` | `PASS WITH NOTES` | `ESCALATE TO PO (HIGH RISK)` | `FAIL`
- **Triggers Fired:** `<list or None>`
- **Findings by Area:** Severity (`Blocker` / `High` / `Medium` / `Low`) + exact file/dependency + concrete remediation.
- **Disclaimer:** Preventive engineering check only; not formal legal advice.
