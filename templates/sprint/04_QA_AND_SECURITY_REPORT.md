# Sprint XX — Automated QA, Security, Compliance & Visual Report (Stages 3.5 & 04)

## Automated QA & Cumulative Regression (Stage 3.5 — `qa-integrator`)
- **Integration Contract Check:** `PASS` | `FAIL`
- **Commands Executed (Fresh Run After Final Edit):**
  - `<exact cumulative regression/lint/build command>` -> `PASS`
- **Per-Feature Cumulative Regression Evidence (`REGRESSION_MATRIX.md`):**

| Feature ID | Test File / Command Executed | Result | Notes |
| :--- | :--- | :---: | :--- |
| `<BL-XXX>` | `<test path / command>` | `PASS` | `<concise verification>` |

## Security, Legal & Spec Diff Gate (Stage 4.1)
- **Security Gate Verdict (`security-auditor`):** `PASS` | `FAIL`
- **Security Checks Run:** Secrets scan, OWASP review, Auth/Permissions, Log redaction, Free dependency audit.
- **Spec & Contract Diff Review (`git diff` vs. `02_CONTRACT_AND_SECURITY.md`):** `PASS` | `FAIL` *(zero scope drift or dead code)*
- **Legal & Compliance Verdict (`DF-007`):** `N/A (no triggers)` | `PASS` | `PASS WITH NOTES` | `ESCALATE TO PO` | `FAIL`
  - **Triggers Evaluated:** `<None / licenses, PII, ToS, IP, notices>`
  - **Findings:** `<None / List by severity — preventive check only, not formal legal advice>`

## Humanizer, Locale/Timezone & Multi-Language (i18n) Gate (Stage 4.2)
- **Humanizer Verdict:** `PASS` | `FAIL`
- **Automated Linter (`scripts/humanizer_lint.py`):** `<exact command>` -> `EXIT 0 (0 findings)`
- **Surfaces Checked:** `[ ] Frontend UI  [ ] CLI/Terminal  [ ] API Messages  [ ] README (EN/PT-BR)  [ ] BACKLOG.md`
- **Locale, Date/Time & Timezone Verdict (`DF-005`):** `PASS` | `FAIL` | `N/A`
  - `[ ] Zero mixed-language UI/date outputs  [ ] Explicit locale passed to formatters  [ ] Admin/technical timestamps use YYYY-MM-DD HH:MM:SS <TZ> in detected local timezone  [ ] Automated tests passing`
- **Multi-Language (i18n) Parity Verdict (`DF-012`):** `PASS` | `FAIL` | `N/A (single-language)`
  - `[ ] 100% translation-key & placeholder parity (zero raw keys or untranslated leftovers)`
  - `[ ] Longest-locale layout verified across 375px / 768px / 1280px+ (zero clipping, overlap, or overflow)`
  - `[ ] Core interactive flows & live language switching verified identically across every supported locale`

## UX/UI Visual Compliance Gate (Stage 4.3 — `ux-ui-designer`)
- **Visual Compliance Verdict (`DF-008` + `DF-013`):** `PASS` | `FAIL` | `N/A (no UI)`
- **Checks Verified against `docs/ai-context/DESIGN.md` & `02_PROTOTYPE_REVIEW.md`:**
  - `[ ] 100% color, typography, spacing, and radius tokens match DESIGN.md`
  - `[ ] Built flows, skeletons (CLS=0), perceived performance, and layouts match approved prototype (or N/A)`
  - `[ ] Zero generic AI-slop patterns (cliché gradients, low-contrast cards, emoji icons)`
  - `[ ] All interactive states present (default, hover, focus-visible, disabled, loading, empty, error)`
  - `[ ] WCAG AA contrast, keyboard navigation, and active platform surface constraints verified`
