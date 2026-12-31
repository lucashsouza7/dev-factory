# Sprint 03 Scope — Helper Hardening, SVG/Release Verification & Plugin Metadata

> **Stage 01 Status:** APPROVED — PO Roadmap & Kickoff Confirmed (2026-12-31)  
> **Git/PR Preflight (`DF-010`):** `READY (0 open PRs on GitHub; main at a3727fc)` — isolated branch `feat/sprint-03-helper-hardening-metadata` created cleanly from `origin/main`.  
> **Governance:** `Repository Visibility: PUBLIC` (`DF-014` Hardening Active) | `Release Management: ENABLED` (`DF-016`)

## 1. Sprint Goal
Harden Dev Factory's zero-dependency Python helper scripts and public plugin manifest by upgrading GitHub check polling (`per_page=100`, legacy Commit Status, workflow-registration stabilization), SVG geometry and XSS linting (left-edge, vertical, `<g transform="translate(x, y)">`, inline event handlers), release verification and cross-OS temp/TOML handling, and standard public metadata in `plugin.json`.

## 2. In-Scope Items
| ID | Title | Scope Summary |
| :--- | :--- | :--- |
| **`DF-003a`** | **Harden GitHub Check Polling (`github_pr_helper.py`)** | Add `per_page=100` (with pagination), legacy Commit Status (`/commits/{sha}/status`) support, and workflow-registration stabilization in `wait_for_checks()`, plus unit tests in `tests/test_github_pr_helper.py`. |
| **`DF-003b`** | **Upgrade SVG Layout Geometry and XSS Checks (`svg_layout_lint.py`)** | Detect left-edge and vertical container overflows, accumulate `<g transform="translate(x, y)">` group offsets, and flag inline SVG XSS event handlers (`onload=`, `onerror=`, `onclick=`, `data:text/html`), plus unit tests in `tests/test_svg_layout_lint.py`. |
| **`DF-003c`** | **Tighten Release Verification, Cross-OS Temp Paths, and TOML Parsing (`release_notes_helper.py`)** | Parse the dedicated Recent Releases / Versões Recentes section in both READMEs (enforcing the exact top-3 cap), replace hardcoded `/tmp/release_notes.md` with cross-OS `RUNNER_TEMP`/`tempfile` handling across macOS/Linux/Windows in script and release workflows (`.github/workflows/release.yml`, `templates/github/workflows/release.yml`), and read `[project]`/`[package]` versions cleanly in `pyproject.toml` and `Cargo.toml`, plus unit tests in `tests/test_release_notes_helper.py`. |
| **`DF-003d`** | **Add Standard Public Metadata to `plugin.json`** | Populate optional Antigravity manifest fields (`author`, `homepage`, `repository`) in `plugin.json`. |

## 3. Explicit Out-of-Scope Items
- Adding external Python dependencies (must remain 100% Python `3.9+` stdlib).
- Modifying Web/Mobile UI surfaces or generating prototypes (`Prototype Gate: N/A`).
- Adding new CI workflow jobs or altering GitHub repository rulesets.

## 4. 5-Discipline Committee Review
| Discipline | Assessment |
| :--- | :--- |
| **Product & Conflict Check** | Zero conflicts with `PRODUCT.md`, `ARCHITECTURE.md`, `SECURITY.md`, or `DELIVERIES.md`. All 4 items are `READY` in `BACKLOG.md` and strengthen core shipped helpers (`DF-010`, `DF-021`, `DF-016`, `DF-001g`). |
| **Engineering** | 100% Python `3.9+` stdlib (uses `tomllib` when available on Python 3.11+ with a section-aware stdlib fallback for 3.9/3.10). Regression impact on `DF-000`, `DF-006`, `DF-010`, `DF-016`, `DF-021`, `DF-001c`, `DF-001g`. |
| **Security (`DF-014` / `DF-015`)** | Closes inline SVG XSS vectors (`on*=` handlers, `data:text/html`), removes hardcoded `/tmp/release_notes.md`, and prevents missed failing checks due to pagination or legacy Commit Status. Preserves `shell=False` and zero token logging. |
| **UX/UI (`DF-008`)** | No Web/Mobile UI surfaces (`Prototype Gate: N/A`). Strengthens SVG visual diagram linting for left-edge, vertical, and translated-group overflows. |
| **Legal & Compliance (`DF-007`)** | Verdict: `PASS` (triggers: `PUBLIC` repo + official `api.github.com`). Zero new dependencies or license changes; `DF-003d` aligns `plugin.json` public metadata with MIT `LICENSE`. |

## 5. `AI_PROPOSALS.md` Status
- Zero open proposals pending triage.
- Sprint 02 resolved ledger rows (`PROP-001`..`PROP-004`, `PROP-015`) will be reconciled to `YES` (`2026-12-31`) during Stage 06.

## 6. Acceptance Criteria (Plain Language)
1. `github_pr_helper.py` paginates check runs with `per_page=100`, combines legacy Commit Status (`/commits/{sha}/status`), and stabilizes workflow registration before returning `pass`, verified by unit tests.
2. `svg_layout_lint.py` detects left-edge and vertical container overflows, accumulates `<g transform="translate(x, y)">` offsets, and flags inline SVG XSS event handlers (`onload=`, `onerror=`, `onclick=`, `data:text/html`), with all existing `docs/assets/*.svg` passing and unit tests green.
3. `release_notes_helper.py` parses only the dedicated Recent Releases / Versões Recentes section in `README.md` and `README.pt-BR.md` (enforcing the exact top-3 cap), uses cross-OS `RUNNER_TEMP`/`tempfile` paths across script and release workflows (zero hardcoded `/tmp/release_notes.md`), and reads `[project]`/`[package]` versions cleanly in `pyproject.toml` and `Cargo.toml`, verified by unit tests.
4. `plugin.json` includes valid `author`, `homepage`, and `repository` fields and passes CI validation.
5. Full cumulative regression suite and GitHub Actions CI (`validate-plugin`, `cross-os-tests`, `secret-scan`) pass 100% green.
