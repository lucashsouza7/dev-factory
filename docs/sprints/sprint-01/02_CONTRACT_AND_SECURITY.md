# Sprint 01 — Contracts, Readiness, Design & Compliance (Stage 02)

## 2.1 Readiness, Knowledge Discovery & Regression Impact Audit
- **Layers Touched:** `[x] Infra/CI  [x] Backend/CLI (Python stdlib scripts)  [ ] Frontend  [ ] UX/UI  [x] Docs/SVG  [x] QA`
- **Skills / Docs / Free API Discovery (`DF-017` + `DF-018`):** Zero external dependencies (Python 3.9+ stdlib only). `skills/archify-diagrams/SKILL.md` (`tt-a1i/archify`) + `scripts/svg_layout_lint.py` + rendered PNG Visual Eyes inspection apply to `docs/assets/*.svg`.
- **Optional Critical-Domain TDD (`DF-017`):** `ENABLED -> scripts/secret_and_merge_guard.py, scripts/git_privacy_hygiene.py` (security & privacy guardrails: write failing tests reproducing every bypass/blind-spot first, then implement minimal stdlib fixes until green).
- **GitHub Actions / Release / `.gitignore` Updates Needed:** Add a free 3-OS unit-test matrix job (`cross-os-tests` on `ubuntu-latest`, `macos-latest`, `windows-latest`) in `.github/workflows/ci.yml` while preserving exact `validate-plugin` and `secret-scan` job names required by the `Protect main` ruleset.
- **Regression Impact Check (`REGRESSION_MATRIX.md`):**
  - **Existing Feature IDs Sharing Code/Schema/UI:** `DF-000`, `DF-001`, `DF-010`, `DF-011`, `DF-014`, `DF-016`, `DF-020`, `DF-021`.
  - **Shared Core Paths Changed (triggers Stage 05 HITL Smoke Check)?** `YES` (`hooks.json`, `scripts/secret_and_merge_guard.py`, `scripts/git_privacy_hygiene.py`, `.github/workflows/ci.yml`, `README*.md`, `docs/assets/*.svg`).

### Multi-Path Architecture Decision Matrix (`DF-017` — Cross-OS `hooks.json` Python Resolution)
| Option (Free / OSS) | Alignment w/ Priority Drivers | Key Trade-Offs & Risks | Verdict |
| :--- | :--- | :--- | :---: |
| **Path A:** Inline `sh -c` / `cmd /c` fallback chain (`python3 scripts/secret_and_merge_guard.py \|\| python scripts/secret_and_merge_guard.py \|\| py -3 scripts/secret_and_merge_guard.py`) | **High** (Zero extra files, zero deps, POSIX + Windows `cmd /c` compatible) | Works cleanly because `secret_and_merge_guard.py` always exits `0` on both `allow` and `deny`, so `\|\|` only fires when the Python binary is absent/stubbed (exit `127`/`9009`); stderr redirected/suppressed only if needed without touching stdout JSON. | `CHOSEN` |
| **Path B:** Separate `.sh` and `.cmd` wrapper scripts | **Low** (`hooks.json` only accepts a single `command` string) | Cannot execute `.sh` on Windows `cmd /c` or `.cmd` on macOS/Linux `sh -c`. | `REJECTED` |
| **Path C:** Require users to edit `hooks.json` per OS | **Low** (Breaks zero-config cross-platform ergonomics) | High risk of silent fail-open on Windows hosts. | `REJECTED` |

- **Sub-Stage Activation Plan:** `3.1 Infra/CI` (`.github/workflows/ci.yml`, `hooks.json`) + `3.2 Backend/CLI` (`scripts/secret_and_merge_guard.py`, `scripts/git_privacy_hygiene.py`, unit tests) + `3.3 Docs/SVG` (`SECURITY.md`, `README*.md`, `docs/assets/*.svg`, `docs/ai-context/*`, `templates/*`) + `3.5 Automated QA` (cumulative regression + Visual Eyes).

## 2.2 UX/UI Design & Interactive Prototype Gate (`DF-008` + `DF-013`)
- **`docs/ai-context/DESIGN.md` Status:** `N/A (no Web/Mobile UI — static SVG architecture diagrams audited via archify-diagrams + svg_layout_lint.py + rendered PNG Visual Eyes)`
- **Stage 2.2b Prototype Gate (Checkpoint #1.5):** `N/A (no UI screens/flows)`

## 2.3 Exact Technical Contracts (`DF-001a`–`DF-001h`)

### `DF-001a` & `DF-001b` — `scripts/secret_and_merge_guard.py`
1. **Binary & Path Normalization (macOS + Linux + Windows):**
   - Recognize `git` and `git.exe` (case-insensitive basename match, stripping `.exe`, handling Windows `\` and POSIX `/` paths).
   - Recognize `gh` and `gh.exe` in `BLOCKED_PR_PATTERNS` AND add blocks for `gh api` calls targeting `/pulls/<n>/merge` or PR review approvals (`-f event=APPROVE` / `--raw-field event=APPROVE` / `"event":"APPROVE"` on `/pulls/<n>/reviews`).
   - Resolve working directory across `git -C <dir>`, POSIX `cd <dir>`, Windows `cmd` `cd /d <dir>`, and PowerShell `Set-Location <dir>` / `sl <dir>` in preceding segments of a command chain.
2. **Staged + Unstaged Secret Scanning on Chained/Direct Commits:**
   - Keep `scan_staged_changes(repo_dir)` for `git diff --cached`.
   - When a command chain contains `git add <paths...> && git commit ...` (or `git add -A` / `git add .` / `git add -u`), inspect those candidate files (normalizing `\` -> `/` for `SENSITIVE_FILENAME_PATTERNS` and scanning file contents / unstaged diffs for `SECRET_CONTENT_PATTERNS`) BEFORE the shell runs `git add`.
   - When `git commit` includes `-a` / `--all` (including combined short flags like `-am`), scan tracked modified working-tree diffs (`git diff --unified=0`) in addition to staged changes.
3. **Protected Push & Fail-Safe Parsing:**
   - Block `git push --all` (alongside `--mirror`, direct `main`/`master` pushes, and unsafe `--force`/`-f`).
   - If `shlex` raises `ValueError` on malformed quotes, do NOT fail open silently: run regex fallback checks for `git push`, `git commit`, `gh pr merge`, `gh pr review --approve`, and `gh api ... /merge` — denying with a clear message if a high-risk git/gh mutation cannot be safely parsed.

### `DF-001c` — `hooks.json`, `.github/workflows/ci.yml` & `rules/AGENTS.md`
- Update `hooks.json` command to cross-OS fallback chain:
  `python3 scripts/secret_and_merge_guard.py || python scripts/secret_and_merge_guard.py || py -3 scripts/secret_and_merge_guard.py`
  *(Works identically on macOS `sh -c`, Linux `sh -c`, and Windows `cmd /c` because `secret_and_merge_guard.py` always exits `0` on both `allow` and `deny`, so `||` only triggers when the interpreter binary is absent or fails to launch.)*
- Add `cross-os-tests` job to `.github/workflows/ci.yml` (`strategy.matrix.os: [ubuntu-latest, macos-latest, windows-latest]`, `permissions: { contents: read }`) running `python -m unittest discover -s tests -v` via `actions/setup-python@v5` (`python-version: "3.11"`). Keep `validate-plugin` and `secret-scan` job names untouched.
- Add concise cross-OS CLI note (`python3` on macOS/Linux; `python` or `py -3` and `%USERPROFILE%\.gemini\config\plugins\dev-factory\...` on Windows) in `rules/AGENTS.md`.

### `DF-001d` & `DF-001e` — `scripts/git_privacy_hygiene.py`
- Expand `TEXT_EXTENSIONS` with: `.tsx`, `.jsx`, `.mjs`, `.cjs`, `.sql`, `.go`, `.rs`, `.java`, `.kt`, `.rb`, `.php`, `.vue`, `.svelte`, `.xml`, `.csv`, `.tf`, `.example`, `.sample`, `.conf`, `.properties`.
- Expand `local_windows_path` to catch `C:\Users\<name>`, `C:/Users/<name>`, and JSON-escaped `C:\\Users\\<name>` (while preserving `Public`/`Default`/`<`/`...` exclusions).
- In `audit_repository(..., include_history=True)`, change `git log` format to `COMMIT_HEADER:%h|%an|%ae|%cn|%ce|%s|%b` and scan author/committer name & email fields (reporting `commit:<hash>:<author/committer>`).
- In `transform_fast_export_stream()`, also apply compiled replacements to `author ` and `committer ` header lines in the fast-export stream (not only `data <N>` payloads), updating `total_replacements` accurately.

### `DF-001f`, `DF-001g`, `DF-001h` — `SECURITY.md`, Bilingual READMEs, Archify SVGs & Governance
- `SECURITY.md`: Update `Supported Versions` to `1.x` (`v1.0.x` active) and remove stale `2.x` references.
- `README.md` & `README.pt-BR.md`: Add `scripts/svg_layout_lint.py` to Architecture, Helper CLIs, and Testing sections; update `<repo-url>` to `https://github.com/lucashsouza7/dev-factory.git` + live CI badge; sync EN/PT-BR workflow table (Stage 02 Decision Matrix, Stage 06 `Reflect`, 3-OS CI) and `docs/sprints/` layout; pass `humanizer_lint.py` (`exit 0`).
- `docs/assets/workflow-pipeline.svg` & `docs/assets/multi-agent-architecture.svg`: Update following `skills/archify-diagrams/SKILL.md` (`tt-a1i/archify` visual standard, zero `<script>`, crisp light/dark background) to include `svg_layout_lint.py`, Stage 06 `Reflect`, `knowledge-discovery`, and 3-OS CI; verify with `scripts/svg_layout_lint.py` (`exit 0`) AND render PNGs inspected via `read_file` (Visual Eyes).
- Governance & Templates (`DF-001h`): Standardize `DELIVERIES.md` (`Sprint / Release` column), newest-first `LESSONS_LEARNED.md`, `REGRESSION_MATRIX.md` (`## Maintenance Rules` + `svg_layout_lint.py` in 1-command suite), `.github/PULL_REQUEST_TEMPLATE.md` (`svg_layout_lint.py`), and reusable `templates/ai-context/{BACKLOG,DELIVERIES,LESSONS_LEARNED,REGRESSION_MATRIX,AI_PROPOSALS}.md` + `templates/sprint/01_SCOPE.md`.

### Files to Create / Modify
- `scripts/secret_and_merge_guard.py`, `tests/test_secret_and_merge_guard.py`
- `scripts/git_privacy_hygiene.py`, `tests/test_git_privacy_hygiene.py`
- `hooks.json`, `.github/workflows/ci.yml`, `.github/PULL_REQUEST_TEMPLATE.md`, `rules/AGENTS.md`
- `SECURITY.md`, `README.md`, `README.pt-BR.md`, `docs/assets/workflow-pipeline.svg`, `docs/assets/multi-agent-architecture.svg`
- `docs/ai-context/{BACKLOG,DELIVERIES,LESSONS_LEARNED,REGRESSION_MATRIX,AI_PROPOSALS}.md`
- `templates/ai-context/{BACKLOG,DELIVERIES,LESSONS_LEARNED,REGRESSION_MATRIX,AI_PROPOSALS}.md`, `templates/sprint/01_SCOPE.md`
- `docs/sprints/sprint-01/{01_SCOPE,02_CONTRACT_AND_SECURITY,04_QA_AND_SECURITY_REPORT,05_HITL_TEST_GUIDE}.md`

## 2.4 Security, Visibility Profile & Legal Compliance by Design (`DF-007`, `DF-014` & `DF-015`)
- **Repository Visibility Profile:** `PUBLIC (Hardened)`
- **Trust Boundaries & Entrypoints Touched:** Local shell command parser (`secret_and_merge_guard.py`), `hooks.json` invocation, Git fast-export/fast-import history scrubber (`git_privacy_hygiene.py`), GitHub Actions CI (`ci.yml`), static SVG assets (`docs/assets/*.svg`).
- [x] Zero new dependencies (100% Python 3 stdlib; MIT compatible)
- [x] All `subprocess.run` calls strictly list-based (`shell=False`) with zero credential logging
- [x] Public-repo privacy hygiene (`git_privacy_hygiene.py audit`) + Gitleaks full-history scan preserved
- [x] Legal triggers evaluated: `PUBLIC` repo + `SECURITY.md` update — zero copyleft/PII/ToS risks introduced.
