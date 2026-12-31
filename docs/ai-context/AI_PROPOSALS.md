# Dev Factory — Global AI Proposals Queue & Traceability Ledger
> Scope Guard Inbox: Universal improvements discovered during Stage 05 (HITL), Dependabot reviews, or other projects are logged here.
> Never implemented without PO approval. Open items stay in **Open Proposals** until promoted to a `BACKLOG.md` item, and move to **Done / Resolved Proposals** once delivered.

## Open Proposals (Pending Committee Triage)

| Prop ID | Source Sprint | Category | Proposal | Rationale & Risk | Suggested Timing |
| :--- | :--- | :--- | :--- | :--- | :--- |
| — | — | — | *(No pending proposals)* | — | — |

## Done / Resolved Proposals
> Ordered from most recent to oldest, linking each resolved proposal to its `BACKLOG.md` item, merge status, and PR merge date.

| Prop ID | Backlog ID | Sprint | Summary | Merged | Merged Date |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `PROP-016` | `DF-003d` | Sprint 03 | Populated optional public Antigravity manifest metadata (`author`, `homepage`, `repository`) in `plugin.json`. | PENDING (Sprint 03 PR) | — |
| `PROP-012` | `DF-003c` | Sprint 03 | Tightened `release_notes_helper.py` and release workflows with dedicated Recent Releases top-3 cap, cross-OS `RUNNER_TEMP`/`tempfile` handling, and section-aware `[project]`/`[package]` TOML parsing. | PENDING (Sprint 03 PR) | — |
| `PROP-011` | `DF-003b` | Sprint 03 | Upgraded `svg_layout_lint.py` to detect left-edge and vertical overflows, accumulate `<g transform="translate(x, y)">` offsets, and flag inline SVG XSS (`on*=`, `data:text/html`). | PENDING (Sprint 03 PR) | — |
| `PROP-010` | `DF-003a` | Sprint 03 | Hardened `github_pr_helper.py` `wait_for_checks()` with `per_page=100` pagination, legacy Commit Status (`/commits/{sha}/status`) support, and workflow-registration stabilization. | PENDING (Sprint 03 PR) | — |
| `PROP-015` | `DF-002e` | Sprint 02 | Added grouped `.github/dependabot.yml` for `github-actions` updates, created reusable `templates/github/dependabot.yml` wired into `stage-00-bootstrap`, and validated both in CI. | YES | 2026-12-31 |
| `PROP-004` | `DF-002d` | Sprint 02 | Added the zero-cost Public-Repository GitHub Settings Checklist to `stage-00-bootstrap`, `templates/ai-context/SECURITY.md`, and `docs/ai-context/SECURITY.md`. | YES | 2026-12-31 |
| `PROP-003` | `DF-002c` | Sprint 02 | Required `agents/ux-ui-designer.md` and Stage 4.3 to consult `LESSONS_LEARNED.md` before designing interfaces or running the 9-pass visual review. | YES | 2026-12-31 |
| `PROP-002` | `DF-002b` | Sprint 02 | Added `LESSONS_LEARNED.md` and architectural invariants to Phase 1 Reconnaissance in Stage 04.1 and `agents/security-auditor.md`. | YES | 2026-12-31 |
| `PROP-001` | `DF-002a` | Sprint 02 | Updated Step 1 of `skills/fast-track-hotfix/SKILL.md` to read `LESSONS_LEARNED.md`, invariants, and repository visibility before editing code. | YES | 2026-12-31 |
| `PROP-014` | `DF-001g`, `DF-001h` | Sprint 01 | Reconciled `DF-021` (`v1.0.1`) and `scripts/svg_layout_lint.py` across `BACKLOG.md`, `REGRESSION_MATRIX.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `README.md`, `README.pt-BR.md`, and `docs/assets/*.svg`, and upgraded Sprint governance templates. | YES | 2026-12-31 |
| `PROP-013` | `DF-001f` | Sprint 01 | Updated `SECURITY.md` `Supported Versions` from stale `2.x` to the active `1.x` (`v1.0.x`) public release line. | YES | 2026-12-31 |
| `PROP-009` | `DF-001e` | Sprint 01 | Extended `scripts/git_privacy_hygiene.py` to scan `%an/%ae/%cn/%ce` commit author/committer metadata in `audit --include-history` and scrub matching headers in `rewrite-history`. | YES | 2026-12-31 |
| `PROP-008` | `DF-001d` | Sprint 01 | Expanded `TEXT_EXTENSIONS` in `scripts/git_privacy_hygiene.py` (`.tsx`, `.jsx`, `.mjs`, `.cjs`, `.sql`, `.go`, `.rs`, `.java`, `.kt`, `.rb`, `.php`, `.vue`, `.svelte`, `.xml`, `.csv`, `.tf`, `.example`, `.sample`, `.conf`) and added `C:/Users/...` and JSON-escaped `C:\\Users\\...` path detection. | YES | 2026-12-31 |
| `PROP-007` | `DF-001c` | Sprint 01 | Made `hooks.json` Python execution resilient across macOS, Linux, and Windows (`python3` -> `python` -> `py -3`) and added a free 3-OS GitHub Actions unit-test matrix (`ubuntu-latest`, `macos-latest`, `windows-latest`). | YES | 2026-12-31 |
| `PROP-006` | `DF-001b` | Sprint 01 | Hardened `scripts/secret_and_merge_guard.py` to block `git push --all`, `gh`/`gh.exe` `api` merge/approval calls, and fail-open malformed-quote parsing across all OSes. | YES | 2026-12-31 |
| `PROP-005` | `DF-001a` | Sprint 01 | Closed staged-secret and working-directory bypasses in `scripts/secret_and_merge_guard.py` for chained `git add && git commit`, `git commit -a`, `git.exe`, Windows backslashes, and `cd`/`cd /d`/`Set-Location`. | YES | 2026-12-31 |
| `DF-PROP-001` | `DF-003` | Pre-Sprint (`v0.3.1`) | Granted explicit file-write, file-edit, and shell execution `tools:` plus `subagent: true` to Dev Factory subagents and enforced validation in CI. | YES | 2026-12-16 |
