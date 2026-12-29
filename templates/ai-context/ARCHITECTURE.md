# Architecture Map (AI-First)
> Compact map to prevent unnecessary file crawling and token waste.

## Stack & Governance (100% Free / Open-Source)
- **Backend:** <framework / version>
- **Frontend / CLI / Surfaces:** <framework / version + active platforms: Web / Mobile / Extension / Desktop>
- **Database / Storage:** <engine>
- **Infra / CI:** <Docker, GitHub Actions>
- **Release Management (`DF-016`):** `ENABLED` | `DISABLED` *(when `ENABLED`: SemVer + mirrored `CHANGELOG.md` & `CHANGELOG.pt-BR.md` + latest 3 releases in `README*.md` + `.github/workflows/release.yml` prepared at Stage 07)*

## Project Priority Drivers (`DF-017`)
> Ranked top 3–5 drivers used by Stage 02 Multi-Path Architecture Decision Matrices (e.g., Security/Compliance, Simplicity/Zero-Cost, Latency/Performance, Maintainability, Time-to-Market).
1. `<Primary Driver>` — `<concise constraint>`
2. `<Secondary Driver>` — `<concise constraint>`
3. `<Tertiary Driver>` — `<concise constraint>`

## Architectural Invariants (`DF-018` — Promoted via Stage 06 `Reflect`)
> Permanent rules consolidated from recurring `LESSONS_LEARNED.md` patterns so past failure classes never recur.
- `<Invariant — e.g., Every subprocess call uses shell=False and explicit argument lists>`

## Repository Layout
```text
<root>/
├── <dir>/   # <exact responsibility>
```

## Key Entrypoints & Boundaries
- **API Entrypoint:** `<path>`
- **UI Entrypoint:** `<path>`
- **Design System Source of Truth (if UI):** `docs/ai-context/DESIGN.md`
- **Regression Matrix:** `docs/ai-context/REGRESSION_MATRIX.md`
- **One-Command Local Run:** `<exact command>`
- **One-Command Cumulative Regression Suite:** `<exact command>`

## Observability & Logging Standard
- **Logger (Free / OSS, stdlib-first):** `<e.g., stdlib logging / pino / slog>`
- **Format:** `<JSON or key=value structured logs>`
- **Levels:** `DEBUG` | `INFO` | `WARN` | `ERROR`
- **Required Fields:** `timestamp`, `level`, `service`, `event`, `correlation_id`
- **Sink & View Command:** `<stdout/stderr — e.g., docker compose logs -f api>`
- **Redaction Policy:** Never log secrets, API keys, passwords, tokens, or raw PII.

## Locale, Multi-Language (i18n), Date/Time & Timezone Standard
- **Language Mode:** `Single-Language` (`<e.g., en-US>`) | `Multi-Language (i18n)` (`<e.g., en-US (default), pt-BR, es-ES>`)
- **Active UI Locale Lock (`DF-005`):** All visible labels, dates, numbers, and error messages must match the currently active UI language with zero mixed-language output. Always pass the active UI locale explicitly to date/number formatters (never rely on implicit browser/OS locale defaults).
- **Multi-Language Parity (`DF-012`, when >= 2 locales):**
  - **100% Key & Placeholder Parity:** All locale catalogs share identical keys and interpolation placeholders (zero raw keys or untranslated fallbacks in rendered UI).
  - **Layout Expansion Resilience:** Components tolerate `25%–35%` text expansion across mobile (`375px`), tablet (`768px`), and desktop (`1280px+`) without clipping, awkward wrapping, or overflow.
  - **Live Language Switch & Functional Parity:** Switching languages updates copy and date/number formatters immediately, and all core flows work identically in every supported locale.
- **Storage / API Timestamps:** Always store and exchange timestamps in UTC ISO-8601 (`YYYY-MM-DDTHH:MM:SSZ`).
- **Admin / Technical Display Format:** `YYYY-MM-DD HH:MM:SS <TZ>` rendered in the user's detected local machine/browser timezone (e.g., `Intl.DateTimeFormat().resolvedOptions().timeZone` or OS local TZ).

## Architectural Decisions (ADR Log)
| Date | Decision | Rationale |
| :--- | :--- | :--- |
| YYYY-MM-DD | <decision> | <why> |
