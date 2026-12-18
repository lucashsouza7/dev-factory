---
name: stage-04-quality-gates
description: >-
  Dev Factory Stage 04 (Quality Gates: Security, Legal & Spec Diff Review +
  Mandatory Humanizer, Locale/Timezone & Multi-Language i18n Gate + UX/UI
  Visual Compliance Gate). Must pass 100% with real evidence before HITL.
---

# Stage 04 — Quality Gates (Security, Legal, Humanizer, i18n & Visual)

**Must pass 100% with recorded verification evidence before reaching the user in Stage 05 (HITL).**

## 4.1 Security, Legal & Spec Diff Gate (`security-auditor` + `legal-compliance`)
Verify against `02_CONTRACT_AND_SECURITY.md` and `docs/ai-context/SECURITY.md`:
1. **Zero Exposed Secrets:** Scan diff and repo for API keys, tokens, passwords, private keys, or committed `.env` files.
2. **Input Validation & Injection Safety:** Check SQL/NoSQL injection, XSS, command injection, path traversal, and SSRF on all new/modified entry points.
3. **Auth & Permissions:** Confirm access controls and least-privilege checks cannot be bypassed.
4. **Log & Error Hygiene:** Confirm structured logs match the Observability Contract (no stray debug `print`/`console.log`, required fields present) and never leak stack traces, PII, tokens, or secrets.
5. **Dependencies & Config:** Run free/OSS vulnerability scanners (`pip-audit`, `npm audit`, `gitleaks` if installed) and review container/runtime permissions.
6. **Spec & Contract Diff Review:** Inspect the branch `git diff` against `02_CONTRACT_AND_SECURITY.md` to confirm zero unintended scope creep, leftover debug code, or dead files.
7. **Legal & Compliance Gate (`DF-007`):** Re-evaluate the Legal Trigger Matrix in `skills/legal-compliance/SKILL.md` on the final diff.
   - If zero triggers apply: record `Legal Gate: N/A (no legal triggers)`.
   - If any trigger applies (new dependencies/SPDX licenses, LGPD/GDPR personal data, API/scraping ToS, copyright/IP, notices): run `skills/legal-compliance/SKILL.md` (or dispatch `legal-compliance` subagent) and record the verdict. **High-risk legal issues require hard escalation to the human PO.**
8. Append findings and PASS/FAIL status to `docs/sprints/sprint-XX/04_QA_AND_SECURITY_REPORT.md`.

*If FAIL:* Return immediately to Stage 03 to fix before continuing.

## 4.2 Mandatory Humanizer, Locale/Timezone & Multi-Language (i18n) Gate
Load and apply the **`humanizer`** skill (2-pass anti-slop audit) to **every** human-facing text created or modified in this sprint:
- Frontend UI labels, headings, empty states, tooltips, onboarding copy.
- Terminal / CLI output messages and help text.
- API error and status messages shown to users.
- `README.md` (English) and `README.pt-BR.md` (Portuguese) updates.
- `docs/ai-context/BACKLOG.md` updates.

Run the deterministic Humanizer CLI gate on all user-facing Markdown files before claiming PASS:
```bash
python3 ~/.gemini/config/plugins/dev-factory/scripts/humanizer_lint.py README.md README.pt-BR.md docs/ai-context/BACKLOG.md
```

Verify with real test/code evidence:
1. **Humanized Copy (Automated + Manual):** `scripts/humanizer_lint.py` exits with code `0` (zero banned AI clichés, artificial contrasts, em-dash overuse, mechanical bold-lead lists, or emoji spam), and UI/CLI/API strings read naturally with intact technical accuracy.
2. **UI Language & Locale Consistency (`DF-005`):** Zero mixed-language UI or date/number outputs; all formatters receive an explicit locale matching the active UI language.
3. **Timestamp & Timezone Standard (`DF-005`):** Admin/technical timestamps render as `YYYY-MM-DD HH:MM:SS <TZ>` in the user's detected local machine/browser timezone, backed by passing tests from Stage 3.5.
4. **Multi-Language (i18n) Parity (`DF-012` — when project supports >= 2 locales):**
   - **100% Key & Placeholder Parity:** Automated check passes across every locale catalog (zero raw keys or untranslated leftovers).
   - **Layout Resilience:** Longest supported language renders cleanly across mobile (`375px`), tablet (`768px`), and desktop (`1280px+`) with zero broken wrapping, clipping, or overflow on buttons, navbars, cards, or forms.
   - **Functional & Live-Switch Parity:** Core interactive flows and live language switching work identically across every supported locale.

## 4.3 UX/UI Visual Compliance Gate (`ux-ui-designer`, `DF-008` + `DF-013` — skip if sprint has no UI)
Verify built screens against `docs/ai-context/DESIGN.md` AND the PO-approved prototype in `02_PROTOTYPE_REVIEW.md` (when Stage `2.2b` ran):
1. **Token Adherence:** 100% of colors, typography, spacing, grid rhythm, and border radii come from `DESIGN.md` (zero off-palette values).
2. **Approved Prototype & UX Performance Fidelity (`DF-013`):** Built flows, hierarchy, skeletons (`CLS = 0`), interaction feedback (`<100ms` perceived response), pagination/debounce budgets, and reduced-motion rules match `02_PROTOTYPE_REVIEW.md`.
3. **Zero Generic AI Look:** No anti-AI-slop violations (gratuitous purple/blue gradients, low-contrast grey cards, emoji icons, missing hierarchy).
4. **State & Accessibility Completeness:** `default`, `hover`, `focus-visible`, `disabled`, `loading`, `empty`, and `error` states exist; WCAG AA contrast and keyboard navigation pass.
5. **Multi-Platform Surface Compliance:** Active platform surface rules (Web, Mobile, Browser Extension, Desktop) are respected.
6. Record Verdict (`PASS`/`FAIL`) in `04_QA_AND_SECURITY_REPORT.md`. If `FAIL`, return to Stage 3.3 before HITL.

## Exit Gate
- [ ] Security, Spec Diff & Legal Gate = **PASS** (or Legal `N/A`) recorded in `04_QA_AND_SECURITY_REPORT.md`.
- [ ] Humanizer, Locale/Timezone & Multi-Language (i18n) Gate = **PASS** with fresh evidence.
- [ ] UX/UI Visual Compliance Gate = **PASS** (or `N/A` if no UI) recorded in `04_QA_AND_SECURITY_REPORT.md`.
- [ ] Proceed to **Stage 05 (HITL)**.
