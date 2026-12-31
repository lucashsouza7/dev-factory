# Sprint 03 — Human-in-the-Loop (HITL) Guided Validation

> **Stage 05 Status:** READY FOR PO APPROVAL (Human Checkpoint #2)  
> **Branch:** `feat/sprint-03-helper-hardening-metadata`

## 1. One-Command Verification Suite (Existing-Flow Smoke Check Included)
Run this single command from the repository root to verify all 54 unit tests, privacy hygiene, upgraded SVG geometry/XSS linting, strict README Recent Releases verification, Humanizer linting, and Python syntax:

```bash
python3 -m unittest discover -s tests -v && python3 scripts/git_privacy_hygiene.py audit && python3 scripts/svg_layout_lint.py docs/assets/*.svg && python3 scripts/release_notes_helper.py verify --top-n 3 && python3 scripts/humanizer_lint.py README.md README.pt-BR.md CHANGELOG.md CHANGELOG.pt-BR.md LEGAL_NOTICE.md LEGAL_NOTICE.pt-BR.md CONTRIBUTING.md SECURITY.md docs/ai-context/BACKLOG.md templates/README.md templates/README.pt-BR.md templates/CHANGELOG.md templates/CHANGELOG.pt-BR.md
```

## 2. Guided Validation Checklist (Plain Language)
1. **Check Polling Hardening (`DF-003a`):**
   - Confirm `scripts/github_pr_helper.py` uses `per_page=100` pagination, combines legacy `/commits/{sha}/status`, and stabilizes workflow registration (`--stabilization-polls`, default `2`).
   - Verified by 3 new unit tests in `tests/test_github_pr_helper.py`.
2. **SVG Geometry & XSS Checks (`DF-003b`):**
   - Confirm `scripts/svg_layout_lint.py` detects left-edge and vertical container overflows, accumulates `<g transform="translate(x, y)">` group offsets, and flags inline XSS handlers (`onload=`, `onerror=`, `onclick=`, `data:text/html`).
   - Verified by 3 new unit tests in `tests/test_svg_layout_lint.py` and `PASS (2 file(s), 0 findings)` on `docs/assets/*.svg`.
3. **Release Verification, Cross-OS Temp Paths & TOML Parsing (`DF-003c`):**
   - Confirm `scripts/release_notes_helper.py` validates only the dedicated `## Recent Releases` / `## Versões Recentes` section (enforcing the exact top-3 cap), uses `RUNNER_TEMP`/`tempfile.gettempdir()` (`--output-temp`) with zero hardcoded `/tmp/release_notes.md` in `.github/workflows/release.yml` or `templates/github/workflows/release.yml`, and reads `[project]`/`[package]` versions cleanly in `pyproject.toml` and `Cargo.toml`.
   - Verified by 3 new unit tests in `tests/test_release_notes_helper.py` and `release_notes_helper.py verify --top-n 3`.
4. **Public Plugin Metadata (`DF-003d`):**
   - Inspect `plugin.json` and confirm `author`, `homepage`, and `repository` are populated cleanly (`Lucas Souza`, `https://github.com/lucashsouza7/dev-factory`).

## 3. Approval (Human Checkpoint #2)
Reply **"Aprovado"** (or report any adjustment) to proceed to **Stage 06 (Context Engineering & AI-First Memory Sync)** and **Stage 07 (Bilingual Release `v1.3.0`, Atomic Commits, PR & 100% Green CI)**.
