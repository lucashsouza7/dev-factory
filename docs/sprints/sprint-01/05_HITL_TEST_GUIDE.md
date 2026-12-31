# Sprint 01 — Guided HITL Validation Script (Stage 05)

## 1. Run Full Verification Suite (1 Command)
```bash
python3 -m unittest discover -s tests -v && python3 scripts/git_privacy_hygiene.py audit && python3 scripts/svg_layout_lint.py docs/assets/*.svg && python3 scripts/release_notes_helper.py verify --top-n 3 && python3 scripts/humanizer_lint.py README.md README.pt-BR.md CHANGELOG.md CHANGELOG.pt-BR.md LEGAL_NOTICE.md LEGAL_NOTICE.pt-BR.md CONTRIBUTING.md SECURITY.md docs/ai-context/BACKLOG.md templates/README.md templates/README.pt-BR.md templates/CHANGELOG.md templates/CHANGELOG.pt-BR.md
```
*(On Windows PowerShell, substitute `python` or `py -3` if `python3` is not mapped.)*

## 2. Step-by-Step Validation (Sprint 01 Scope)
1. **Local Guardrail Hardening (`DF-001a`, `DF-001b`, `DF-001c`):**
   - **Do:** Review the `test_secret_and_merge_guard.py` output in the command above and inspect `hooks.json` + `.github/workflows/ci.yml` (`cross-os-tests` matrix on `ubuntu-latest`, `macos-latest`, `windows-latest`).
   - **Expect:** All 14 guard tests pass (blocking chained `git add && git commit`, `git commit -a`, `cd`/`cd /d`/`Set-Location`, `git.exe`/`gh.exe`, `git push --all`, `gh api` merge/approve, and malformed quotes), while normal feature-branch workflows pass.
2. **Privacy Hygiene Expansion (`DF-001d`, `DF-001e`):**
   - **Do:** Review the `test_git_privacy_hygiene.py` output (5 tests) and `Privacy audit PASS (worktree, 0 findings)`.
   - **Expect:** `.tsx`, `.sql`, `.env.example`, `C:/Users/...`, `C:\\Users\\...`, and commit `author`/`committer` emails are detected and scrubbed cleanly.
3. **Public `SECURITY.md` (`DF-001f`):**
   - **Do:** Open `SECURITY.md`.
   - **Expect:** `Supported Versions` lists `1.x` (`v1.0.x`) as supported (no stale `2.x` reference).
4. **Bilingual READMEs & Archify SVG Diagrams (`DF-001g`):**
   - **Do:** Open `README.md`, `README.pt-BR.md`, `docs/assets/workflow-pipeline.svg`, and `docs/assets/multi-agent-architecture.svg` (e.g., `open docs/assets/workflow-pipeline.svg docs/assets/multi-agent-architecture.svg`).
   - **Expect:** Both READMEs list all 7 scripts (including `scripts/svg_layout_lint.py`), point directly to `https://github.com/lucashsouza7/dev-factory.git` with the live CI badge, and both SVGs render cleanly with zero text overflow.
5. **CareerGraph-Grade Management & Templates (`DF-001h`):**
   - **Do:** Open `docs/ai-context/BACKLOG.md`, `DELIVERIES.md`, `LESSONS_LEARNED.md`, `REGRESSION_MATRIX.md`, `AI_PROPOSALS.md`, and `templates/ai-context/BACKLOG.md`.
   - **Expect:** Sprint-aligned `DF-001a`..`DF-003d` structure, newest-first `LESSONS_LEARNED.md`, `REGRESSION_MATRIX.md` Maintenance Rules + `svg_layout_lint.py`, and zero Humanizer lint findings.

## 3. Existing-Flow Smoke Check (`DF-009`)
- **Do:** Confirm all 45 unit tests (including `github_pr_helper`, `humanizer_lint`, `release_notes_helper`, `svg_layout_lint`, `ollama_model_advisor`) pass in the 1-command suite above.
- **Expect:** `Ran 45 tests ... OK` and exit code `0` across all checks.

## 4. Stop Cleanly
- No local background services are started by Dev Factory; nothing to stop.

- **PO Checkpoint #2 Result:** `APPROVED (2026-12-31)`
- **Issues Found & Lessons Logged:** None
