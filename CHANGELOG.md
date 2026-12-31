[English](./CHANGELOG.md) | [Português](./CHANGELOG.pt-BR.md)

# Changelog

All notable changes to `Dev Factory` are documented in this file. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions adhere to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [v1.3.0] - 2026-12-31
### Security
- Upgraded `scripts/svg_layout_lint.py` to flag inline SVG XSS event handlers (`onload=`, `onerror=`, `onclick=`, and any `on*=` attribute) and `data:text/html` URIs alongside `<script>` and `javascript:` checks, backed by unit tests (`DF-003b`).
- Replaced hardcoded `/tmp/release_notes.md` paths in `scripts/release_notes_helper.py`, `.github/workflows/release.yml`, and `templates/github/workflows/release.yml` with cross-OS `RUNNER_TEMP` and `tempfile.gettempdir()` handling (`DF-003c`).

### Added
- Hardened `wait_for_checks()` in `scripts/github_pr_helper.py` with `per_page=100` check-run pagination, legacy Commit Status (`/commits/{sha}/status`) support via `evaluate_combined_checks()`, and workflow-registration stabilization (`--stabilization-polls`, default `2`), with deterministic unit tests (`DF-003a`).
- Added standard public Antigravity manifest fields (`author`, `homepage`, `repository`) to `plugin.json` (`DF-003d`).

### Changed
- Upgraded `scripts/svg_layout_lint.py` geometry checks to detect left-edge and vertical container overflows and accumulate nested `<g transform="translate(x, y)">` offsets (`DF-003b`).
- Tightened `scripts/release_notes_helper.py` and `templates/github/workflows/release.yml` to parse only the dedicated `## Recent Releases` and `## Versões Recentes` sections in both READMEs (enforcing the exact top-3 cap) and read `[project]` or `[package]` versions cleanly in `pyproject.toml` and `Cargo.toml` using `tomllib` with a Python 3.9/3.10 section-aware fallback (`DF-003c`).

## [v1.2.0] - 2026-12-31
### Added
- Added a concrete zero-cost Public-Repository GitHub Settings Checklist to `skills/stage-00-bootstrap/SKILL.md`, `templates/ai-context/SECURITY.md`, and `docs/ai-context/SECURITY.md` covering `Protect main` rulesets, external fork approval, read-only default tokens, release immutability, Private Vulnerability Reporting, Dependency Graph, Dependabot/Malware alerts, Secret Protection, and Push Protection (`DF-002d`).
- Added grouped weekly `.github/dependabot.yml` for `github-actions` updates and a reusable `templates/github/dependabot.yml` template wired into `stage-00-bootstrap` and validated in `.github/workflows/ci.yml` (`DF-002e`).
- Embedded a mandatory GitHub Repository Settings Drift and Sync Gate (`PUBLIC` and `PRIVATE`) across Stage 02.1, Stage 04.1 (`security-auditor`), Stage 07 (before Checkpoint #3), and sprint templates so workflow job, visibility, GHCR package, or permission changes surface clear PO update notices (`DF-002f`).
- Added a free, open-source Unused Dependency and Manifest Bloat Audit Gate (`deptry` or stdlib import audit for Python, `knip`/`depcheck` for Node/TS, `go mod tidy -diff` for Go, `cargo-machete` for Rust) to Stage 04.1 (`security-auditor`), `qa-integrator`, and `templates/sprint/04_QA_AND_SECURITY_REPORT.md` (`DF-002g`).

### Changed
- Updated `skills/fast-track-hotfix/SKILL.md` (Step 1), `skills/stage-04-quality-gates/SKILL.md` (Stages 4.1 and 4.3), `agents/security-auditor.md` (Phase 1), and `agents/ux-ui-designer.md` to require reading `docs/ai-context/LESSONS_LEARNED.md` before patching, auditing, designing, or running the 9-pass visual review (`DF-002a`, `DF-002b`, `DF-002c`).
- Upgraded `docs/ai-context/AI_PROPOSALS.md` and `templates/ai-context/AI_PROPOSALS.md` to a two-section Traceability Ledger tracking both Open Proposals and Done / Resolved Proposals with merge status and merge dates.

## [v1.1.0] - 2026-12-31
### Security
- Hardened `scripts/secret_and_merge_guard.py` across macOS, Linux, and Windows (`DF-001a`, `DF-001b`): inspects files referenced by chained `git add && git commit` and tracked edits on `git commit -a`, normalizes Windows backslashes (`config\.env`), recognizes `git.exe` and `gh.exe`, resolves POSIX `cd`, Windows `cd /d`, and PowerShell `Set-Location`, blocks `git push --all` and `gh api` pull-request merge/approval calls, and blocks malformed-quote `git`/`gh` mutations instead of failing open.
- Made `hooks.json` Python execution resilient across macOS, Linux, and Windows (`python3` -> `python` -> `py -3`) so missing `python3` or the Windows Store alias stub never silently disables the local guard (`DF-001c`).
- Expanded `scripts/git_privacy_hygiene.py` (`DF-001d`, `DF-001e`) to audit `.tsx`, `.jsx`, `.mjs`, `.cjs`, `.sql`, `.go`, `.rs`, `.java`, `.kt`, `.rb`, `.php`, `.vue`, `.svelte`, `.xml`, `.csv`, `.tf`, `.example`, `.sample`, and `.conf` files, detect `C:/Users/...` and JSON-escaped `C:\\Users\\...` paths, and scan/scrub Git commit `author` and `committer` metadata in `audit --include-history` and `rewrite-history`.
- Updated `SECURITY.md` `Supported Versions` from stale `2.x` to the active `1.x` (`v1.0.x`) public release line (`DF-001f`).

### Added
- Added a free 3-OS GitHub Actions unit-test matrix (`ubuntu-latest`, `macos-latest`, `windows-latest`) in `.github/workflows/ci.yml` plus cross-OS CLI guidance in `rules/AGENTS.md` (`DF-001c`).
- Adopted Sprint-aligned governance across `docs/ai-context/*`, `.github/PULL_REQUEST_TEMPLATE.md`, and reusable `templates/ai-context/*` and `templates/sprint/01_SCOPE.md` (`DF-001h`): Sprint-grouped `BACKLOG.md` (`DF-<sprint><letter>` IDs, UPPERCASE status standard, reverse-chronological Completed table with merge dates), `Sprint / Release` column in `DELIVERIES.md`, newest-first `LESSONS_LEARNED.md`, and `REGRESSION_MATRIX.md` Maintenance Rules.

### Changed
- Audited `README.md`, `README.pt-BR.md`, and both SVG diagrams (`docs/assets/workflow-pipeline.svg`, `docs/assets/multi-agent-architecture.svg`) (`DF-001g`): documented `scripts/svg_layout_lint.py` across architecture, CLI, and testing sections, replaced `<repo-url>` placeholders with the live public repository URL and CI badge, synced EN/PT-BR workflow tables, and verified both SVGs with `svg_layout_lint.py` and full-width rendered Visual Eyes inspection.

## [v1.0.1] - 2026-12-29
### Fixed
- Fixed text overflow in the `FAST-TRACK` lane of `docs/assets/workflow-pipeline.svg` so both bottom cards (`FAST-TRACK` and `ON-DEMAND`) fit with generous right-edge padding and zero border collision.

### Added
- Added zero-dependency `scripts/svg_layout_lint.py` (with unit tests in `tests/test_svg_layout_lint.py`) wired into `.github/workflows/ci.yml` to detect SVG text-to-container and canvas overflows automatically alongside XML/XSS checks.
- Enforced mandatory "Visual Eyes" verification across `skills/archify-diagrams/SKILL.md`, `skills/stage-04-quality-gates/SKILL.md`, `agents/ux-ui-designer.md`, `docs/ai-context/ARCHITECTURE.md`, and `docs/ai-context/LESSONS_LEARNED.md` requiring rendered PNG/screenshot inspection via `read_file` plus automated layout linting before approving SVGs or UI surfaces.

## [v1.0.0] - 2026-12-29
### Added
- First public stable release of `Dev Factory`, consolidating the full 8-stage gated lifecycle (`00`–`07`), 8 contract-synced subagents, 17 on-demand skills, local `hooks.json` guardrails, Public-Repo Hardening, and bilingual release management.
- Added `skills/knowledge-discovery/SKILL.md` (`DF-017`) for safe on-demand discovery of `skills.sh` packages (behind `DF-015` prompt-injection and `DF-007` SPDX license gates), curated `awesome-*` language lists, and free APIs from `public-apis/public-apis` (with Terms of Service checks).
- Added Project Priority Drivers in `templates/ai-context/ARCHITECTURE.md`, Stage 02 Multi-Path Architecture Decision Matrices, optional critical-domain TDD, and compact cross-session handoffs via `templates/sprint/SESSION_HANDOFF.md` (`DF-017`).
- Added optional `upstash/context7` live library documentation lookups with graceful web fallback, 100% MIT concise tool-output and scratch-log discipline across subagents (zero ELv2 code), and a Stage 06 Hindsight `Reflect` pass that promotes recurring lessons into permanent architectural invariants (`DF-018`).
- Documented `QwinkleTee/fastsh` as an optional Windows shell acceleration tool in `README.md`, `README.pt-BR.md`, and Stage 02.1, including mandatory SHA-256 checksum verification and a warning to keep `git` and `gh` routed through `hooks.json` (`DF-020`).

### Changed
- Refined `agents/ux-ui-designer.md`, `agents/ui-prototyper.md`, `skills/ui-prototyping/SKILL.md`, Stage 4.3, and `templates/sprint/04_QA_AND_SECURITY_REPORT.md` (`DF-019`) with `Name the Default -> Anchor -> Pivot` divergent framing, an ordered 9-pass UI review sequence (CC BY 4.0 attributed in `THIRD_PARTY_NOTICES.md`), structural anti-slop hardening, and optional CLI visual QA via `vercel-labs/agent-browser`.

## [v0.8.0] - 2026-12-29
### Added
- Added mandatory `PUBLIC` vs. `PRIVATE` repository governance in Stages 00 and 01 (`DF-014`), automatically activating the Public-Repo Hardening Profile when a repository is public.
- Added `scripts/git_privacy_hygiene.py` (with unit tests) for working-tree and commit-history privacy audits, merged remote-branch pruning, and backup-first (`git bundle`) history scrubbing.
- Added the 8th specialized subagent `agents/release-manager.md`, `skills/release-management/SKILL.md`, `scripts/release_notes_helper.py` (with unit tests), mirrored `CHANGELOG.md` and `CHANGELOG.pt-BR.md`, top-3 release tables in both READMEs, and post-merge `.github/workflows/release.yml` (`DF-016`).

### Security
- Upgraded `agents/security-auditor.md` and Stages 02.4 and 04.1 (`DF-015`) with 4-phase Trust-Boundary Coverage Ledgers, explicit Coverage Gaps, Independent Adversarial Disprove validation, 3-state verdicts (`confirmed`, `needs_validation`, `rejected`), and third-party skill prompt-injection checks.
- Removed hardcoded private domain references from `.github/workflows/ci.yml` and enforced generic personal-path, personal-email, and private LAN-IP anti-leak checks with least-privilege workflow `permissions:`.

## [v0.7.0] - 2026-12-18
### Added
- Added the `ui-prototyper` subagent and `skills/ui-prototyping/SKILL.md` (`DF-013`) with Stage 2.2b Prototype Approval Gate (Checkpoint #1.5) before Stage 03 production coding.
- Added zero-build offline clickable HTML prototype rules with a built-in Review Toolbar (variants, active platform viewports, `Default`/`Loading`/`Empty`/`Error`/`Stress` states, and live locale switcher).
- Added on-demand winning prototype archival under `docs/ai-context/prototypes/` indexed in `DESIGN.md` so raw HTML never bloats default sprint context.

## [v0.6.0] - 2026-12-18
### Added
- Added deterministic `scripts/humanizer_lint.py` (EN and PT-BR) with unit tests enforced across Stages 00, 04, 06, 07, Fast-Track, and GitHub Actions CI (`DF-011`).
- Added `skills/archify-diagrams/SKILL.md`, static zero-JS SVG diagrams in `docs/assets/`, and reusable bilingual `templates/README*.md`.
- Added MIT `LICENSE`, bilingual `LEGAL_NOTICE.md` and `LEGAL_NOTICE.pt-BR.md` (Brazil/LGPD/GDPR), `CONTRIBUTING.md`, `SECURITY.md`, and `THIRD_PARTY_NOTICES.md`.

### Security
- Hardened `.github/workflows/ci.yml` with personal-path anti-leak checks, SVG XML zero-script validation, and Markdown link integrity checks.

## [v0.5.0] - 2026-12-18
### Added
- Added dual-path `legal-compliance` skill and subagent (`DF-007`), `ux-ui-designer` subagent with multi-platform `DESIGN.md` (`DF-008`), and living `REGRESSION_MATRIX.md` mapped 1:1 to `DELIVERIES.md` (`DF-009`).
- Added automatic Git and PR preflight in `scripts/github_pr_helper.py` (`DF-010`) and multi-language i18n layout and live-switching QA (`DF-012`).
- Added `3-Strike Root-Cause Circuit Breaker`, `Verification-Before-Completion`, `Bug-First Red-Green`, optional `Grill-Me` checks, and Stage 4.1 Spec Diff Review.

## [v0.4.0] - 2026-12-16
### Added
- Added `scripts/ollama_model_advisor.py` and `skills/ollama-model-advisor/SKILL.md` (`DF-004`) to calculate safe RAM/VRAM and OS/Docker headroom for local Ollama models.
- Enforced UI locale lock and `YYYY-MM-DD HH:MM:SS <TZ>` local-timezone display formatting (`DF-005`), plus mandatory post-HITL full git diff doc reconciliation in Stage 06 (`DF-006`).
- Added `create-pr` and `wait-checks` subcommands to `scripts/github_pr_helper.py` so Stage 07 always opens PRs and verifies green CI automatically.

## [v0.3.1] - 2026-12-16
### Fixed
- Granted explicit `subagent: true`, `mainAgent: false`, and file/shell `tools:` declarations across all plugin subagents (`DF-003`) with CI frontmatter enforcement.

## [v0.3.0] - 2026-12-16
### Added
- Added the structured observability and logging standard (`correlation_id`, log levels, secret redaction, and 1-command local log inspection) across Stages 00–05 and templates (`DF-002`).

## [v0.2.0] - 2026-12-15
### Security
- Added `hooks.json` and `scripts/secret_and_merge_guard.py` (`DF-001`) to block automated PR merges/approvals, direct pushes to `main`/`master`, unsafe force pushes, and leaked secrets in staged changes.

## [v0.1.0] - 2026-12-15
### Added
- Initial pre-release of `Dev Factory` (`DF-000`) with `rules/AGENTS.md`, gated Stages 00–07, `fast-track-hotfix`, `humanizer`, `ponytail-minimalism`, 4 contract-synced subagents, AI-first context templates, and GitHub Actions CI.
