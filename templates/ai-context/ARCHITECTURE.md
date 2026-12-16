# Architecture Map (AI-First)
> Compact map to prevent unnecessary file crawling and token waste.

## Stack (100% Free / Open-Source)
- **Backend:** <framework / version>
- **Frontend / CLI:** <framework / version>
- **Database / Storage:** <engine>
- **Infra / CI:** <Docker, GitHub Actions>

## Repository Layout
```text
<root>/
├── <dir>/   # <exact responsibility>
```

## Key Entrypoints & Boundaries
- **API Entrypoint:** `<path>`
- **UI Entrypoint:** `<path>`
- **One-Command Local Run:** `<exact command>`

## Observability & Logging Standard
- **Logger (Free / OSS, stdlib-first):** `<e.g., stdlib logging / pino / slog>`
- **Format:** `<JSON or key=value structured logs>`
- **Levels:** `DEBUG` | `INFO` | `WARN` | `ERROR`
- **Required Fields:** `timestamp`, `level`, `service`, `event`, `correlation_id`
- **Sink & View Command:** `<stdout/stderr — e.g., docker compose logs -f api>`
- **Redaction Policy:** Never log secrets, API keys, passwords, tokens, or raw PII.

## Locale, Date/Time & Timezone Standard
- **Active UI Language & Locale Lock:** `<e.g., en-US — all UI labels, dates, numbers, and error messages must match the active UI language with zero mixed-language output>`
- **Storage / API Timestamps:** Always store and exchange timestamps in UTC ISO-8601 (`YYYY-MM-DDTHH:MM:SSZ`).
- **Admin / Technical Display Format:** `YYYY-MM-DD HH:MM:SS <TZ>` rendered in the user's detected local machine/browser timezone (e.g., `Intl.DateTimeFormat().resolvedOptions().timeZone` or OS local TZ).
- **Formatter Discipline:** Pass the explicit active UI locale to all date/number formatters; never rely on implicit browser/OS locale defaults that can mix languages.

## Architectural Decisions (ADR Log)
| Date | Decision | Rationale |
| :--- | :--- | :--- |
| YYYY-MM-DD | <decision> | <why> |
