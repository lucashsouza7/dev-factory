# Sprint 03 Contract & Security Design — Helper Hardening, SVG/Release Verification & Plugin Metadata

> **Stage 02 Status:** COMPLETE (2026-12-31)  
> **Repository Visibility:** `PUBLIC` (`DF-014` Public-Repo Hardening Active) | **Release Management:** `ENABLED` (`DF-016`)  
> **Prototype Gate (`DF-013`):** `N/A` (CLI helper scripts, workflow templates, and JSON manifest only; no Web/Mobile UI surfaces).  
> **Critical-Domain TDD (`DF-017`):** `ENABLED` for parser and security-gate logic (`svg_layout_lint.py`, `release_notes_helper.py`, `github_pr_helper.py`).

## 1. Readiness Audit & Sub-Stage Activation Plan (Stage 2.1)
- **Skills & Tools:** All required Dev Factory skills and Python `3.9+` stdlib tools are present locally. Zero external packages or binaries needed.
- **GitHub Repository Settings Drift Check (`DF-002f`):** `NO DRIFT` — Sprint 03 does not add or rename CI jobs, change repository visibility, add GHCR packages, or expand workflow `permissions:`. Existing `Protect main` ruleset (`validate-plugin`, `secret-scan`) remains valid.
- **Regression Impact Check (`DF-009`):**
  - **Shared Core Paths Changed:** `YES` (touches `scripts/github_pr_helper.py`, `scripts/svg_layout_lint.py`, `scripts/release_notes_helper.py`, `.github/workflows/release.yml`, `templates/github/workflows/release.yml`, and `plugin.json`).
  - **Affected Shipped Features (`REGRESSION_MATRIX.md`):** `DF-000`, `DF-006`, `DF-010`, `DF-016`, `DF-021`, `DF-001c`, `DF-001g`.
  - **Required Stage 05 Smoke Check:** Run the full 1-command cumulative regression suite across all existing SVGs, bilingual READMEs/changelogs, and unit tests.
- **Multi-Path Architecture Decision Matrix (`DF-017` — TOML Parsing in `DF-003c`):**

| Option | Zero-Dep Core | Py 3.9–3.13 Compat | Accuracy | Selected |
| :--- | :---: | :---: | :---: | :---: |
| A: Require `tomli` pip package | Fail | Pass | High | No |
| B: Global regex `version = ...` | Pass | Pass | Low (grabs wrong section) | No |
| C: `tomllib` (Py 3.11+) with section-aware stdlib fallback (`[project]` / `[package]`) | Pass | Pass | High | **YES** |

- **Sub-Stage Activation Plan (Stage 03):**
  - `3.1 Infra/Data`: **SKIP** (no DB/infra changes)
  - `3.2 Backend / CLI Scripts`: **ACTIVE** (`DF-003a`, `DF-003b`, `DF-003c`, `DF-003d`)
  - `3.3 Frontend/CLI UI`: **SKIP**
  - `3.4 Integration`: **ACTIVE** (verify `.github/workflows/release.yml`, `templates/github/workflows/release.yml`, `plugin.json`, and `docs/assets/*.svg`)
  - `3.5 Automated QA`: **ACTIVE** (full cumulative unittest suite + `git_privacy_hygiene.py` + `svg_layout_lint.py` + `release_notes_helper.py` + `humanizer_lint.py`)

## 2. Interface & Behavioral Contracts (Stage 2.3)

### 2.1 `DF-003a` — `scripts/github_pr_helper.py`
- **Check-Run Pagination:** Fetch `/repos/{owner}/{repo}/commits/{sha}/check-runs?per_page=100&page={page}` iterating pages while `len(batch) == 100` and total collected `< total_count` (bounded safely to max 10 pages / 1000 runs).
- **Legacy Commit Status Support:** Fetch `/repos/{owner}/{repo}/commits/{sha}/status?per_page=100` and normalize `statuses` items into `{name, status, conclusion, html_url, source}`:
  - `state == "success"` -> `status="completed"`, `conclusion="success"`
  - `state in ("failure", "error")` -> `status="completed"`, `conclusion="failure"`
  - `state == "pending"` -> `status="in_progress"`, `conclusion=None`
- **Combined Evaluation:** Add `evaluate_combined_checks(check_runs, commit_statuses=None) -> tuple[str, list[dict]]` while preserving `evaluate_check_runs(check_runs)` for backward compatibility.
- **Workflow-Registration Stabilization:** Add `stabilization_polls: int = 2` parameter to `wait_for_checks()` (and `--stabilization-polls` CLI flag, default `2`). When `state == "pass"`, require `stabilization_polls` consecutive polls with the same passing check set (`sorted((c["name"], c.get("source", "check_run")) for c in summary)`) before returning `"pass"` (if `state == "fail"`, return `"fail"` immediately; if `elapsed >= timeout`, return `"timeout"`). Support injectable `request_fn`, `sleep_fn`, and `monotonic_fn` for deterministic offline unit tests.

### 2.2 `DF-003b` — `scripts/svg_layout_lint.py`
- **XSS & Unsafe Handler Detection:**
  - Keep `SVG_UNSAFE_SCRIPT` for `<script` tags and `javascript:` URIs.
  - Add `SVG_UNSAFE_XSS` for any inline SVG event handler attribute (`^on[a-z]+$` case-insensitive, e.g., `onload=`, `onerror=`, `onclick=`, `onmouseover=`) on any element and any `data:text/html` URI (case-insensitive) in attributes or raw content.
- **Group Transform Offset Accumulation:**
  - Recursively walk the XML tree accumulating `translate(dx[, dy])` offsets from `<g>` ancestors and from `<rect>` / `<text>` elements themselves (supporting comma or whitespace separators and negative/decimal floats).
  - Apply accumulated `(dx, dy)` to both `RectBox` coordinates and `<text>` coordinates before bounds checks.
- **Container & Canvas Geometry Checks:**
  - **Right-edge overflow:** `end_x > container.right - effective_padding` -> `SVG_CONTAINER_OVERFLOW`.
  - **Left-edge overflow:** `start_x < container.x + effective_padding` -> `SVG_CONTAINER_LEFT_OVERFLOW`.
  - **Vertical container overflow:** Compute approximate text top/bottom from `ty`, `font_size`, and `dominant-baseline` (`middle`/`central` -> `ty ± 0.5*fs`; `hanging`/`text-before-edge` -> `ty .. ty + fs`; default alphabetic -> `ty - 0.85*fs .. ty + 0.25*fs`). Flag `SVG_CONTAINER_VERTICAL_OVERFLOW` if `text_top < container.y - 1.0` or `text_bottom > container.bottom + 1.0`.
  - **Canvas vertical/horizontal overflow:** Flag `SVG_CANVAS_OVERFLOW` if `start_x < 0`, `end_x > canvas_w - min_padding`, `text_top < 0`, or `text_bottom > canvas_h`.

### 2.3 `DF-003c` — `scripts/release_notes_helper.py` & Release Workflows
- **Dedicated README Recent Releases Section Parsing:**
  - Locate section under `## Recent Releases` (`README.md`) or `## Versões Recentes` (`README.pt-BR.md`) up to the next `## ` heading or EOF.
  - Fail if section is missing.
  - Extract listed release versions from markdown table rows (`| \`vX.Y.Z\` | ...`) or bullet items (`- \`vX.Y.Z\` ...`) within that section only.
  - Enforce exact top-N cap: fail if more than `top_n` releases are listed, or if any of the expected `min(top_n, total_releases)` latest versions is missing from that section.
- **Cross-OS Temp Path Handling:**
  - Add `default_release_notes_path(filename: str = "release_notes.md") -> pathlib.Path` using `os.environ.get("RUNNER_TEMP")` if set, else `tempfile.gettempdir()`.
  - Add `--output-temp` flag to `extract` subcommand (writes to `default_release_notes_path()` and prints the resolved path).
  - Replace hardcoded `/tmp/release_notes.md` in `.github/workflows/release.yml` with `${{ runner.temp }}/release_notes.md` and in `templates/github/workflows/release.yml` with `pathlib.Path(os.environ.get("RUNNER_TEMP") or tempfile.gettempdir()) / "release_notes.md"`.
- **Clean Section-Aware TOML Version Parsing:**
  - Read `pyproject.toml` (`[project].version`, fallback `[tool.poetry].version`) and `Cargo.toml` (`[package].version`, string only) using `tomllib` on Python 3.11+ with a section-aware stdlib fallback on Python 3.9/3.10.
  - Apply the same section-aware TOML helper inside `templates/github/workflows/release.yml`.

### 2.4 `DF-003d` — `plugin.json`
- Populate optional Antigravity public metadata fields:
  - `"author": "Lucas Souza"`
  - `"homepage": "https://github.com/lucashsouza7/dev-factory"`
  - `"repository": "https://github.com/lucashsouza7/dev-factory"`
- Keep `"version": "1.2.0"` until Stage 07 (`release-manager` will bump to `1.3.0`).

## 3. Observability, Locale & Files Touched Map
- **Observability:** Deterministic plain-text and `--json` output across all 3 scripts; zero credential/token logging.
- **Locale/Timezone:** English CLI/code output; bilingual README section matching (`Recent Releases` + `Versões Recentes`).
- **Files Touched:**
  - `scripts/github_pr_helper.py`, `tests/test_github_pr_helper.py`
  - `scripts/svg_layout_lint.py`, `tests/test_svg_layout_lint.py`
  - `scripts/release_notes_helper.py`, `tests/test_release_notes_helper.py`
  - `.github/workflows/release.yml`, `templates/github/workflows/release.yml`
  - `plugin.json`
  - `docs/sprints/sprint-03/*` and `docs/ai-context/*` (Stage 06)

## 4. Security, Visibility & Legal Compliance by Design (Stage 2.4)
- **Trust Boundaries:**
  1. GitHub REST API responses (`/check-runs`, `/status`) -> untrusted JSON fields parsed defensively with `.get()`, hardcoded `https://api.github.com` host, zero token logging.
  2. Untrusted SVG input files -> parsed with `xml.etree.ElementTree` plus case-insensitive XSS attribute/URI checks (`<script`, `javascript:`, `on*=`, `data:text/html`).
  3. Local README / TOML / temp filesystem paths -> `RUNNER_TEMP`/`tempfile.gettempdir()` instead of hardcoded `/tmp/`, `shell=False` everywhere.
- **Public-Repo Hardening (`DF-014`):** Zero personal local paths, consumer emails, or LAN IPs; `git_privacy_hygiene.py audit` and `gitleaks` must pass 100%.
- **Legal & Compliance (`DF-007`):** Verdict `PASS` (no new dependencies/licenses; official GitHub API only; `plugin.json` metadata matches MIT `LICENSE`).
