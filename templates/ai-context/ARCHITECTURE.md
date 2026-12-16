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

## Architectural Decisions (ADR Log)
| Date | Decision | Rationale |
| :--- | :--- | :--- |
| YYYY-MM-DD | <decision> | <why> |
