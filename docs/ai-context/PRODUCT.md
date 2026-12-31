# Dev Factory — Product Source of Truth (AI-First)
> Keep current only. Replace obsolete rules instead of appending dead history.

## Value Proposition
- **Problem:** Ad-hoc AI coding drifts out of scope, burns tokens re-reading repositories, introduces regressions, ships generic UIs, leaves robotic AI copy in docs, and risks unsafe git/secret/privacy actions.
- **Solution:** A zero-dependency Antigravity plugin enforcing an 8-stage gated lifecycle (`00`–`07`), compact AI-first memory, contract-synced subagents, deterministic local guardrails, and human-only decision checkpoints.
- **Target Users:** Solo developers, technical founders, Product Owners, and engineering teams building living software products with AI coding agents across macOS, Linux, and Windows.

## Current Shipped Capabilities (`v1.3.0`)
- **8-Stage Gated Lifecycle (`skills/stage-00..07` + `fast-track-hotfix`):** Structured flow from project bootstrap (confirming `PUBLIC`/`PRIVATE` visibility, concrete zero-cost GitHub Public-Repo security settings checklist, grouped `.github/dependabot.yml`, Release Management opt-in, and Project Priority Drivers) through intake, contracts + Multi-Path Architecture Decision Matrix + GitHub Settings Drift & Sync Gate + interactive UI prototype approval (`Checkpoint #1.5`), multi-agent build (optional critical-domain TDD, Context7 live docs fallback, concise output discipline), quality gates (4-phase AppSec + unused-dependency bloat audit + 9-pass UX/UI review + optional `agent-browser` + prior `LESSONS_LEARNED.md` consultation), guided HITL, context reconciliation (with Hindsight `Reflect`), and Stage 07 release prep + automated PR/CI monitoring + PO settings-sync notice.
- **8 Specialized Subagents (`agents/`):** `ui-prototyper` (zero-build interactive multi-platform HTML prototypes with `Name the Default -> Anchor -> Pivot` framing), `release-manager` (Stage 07 SemVer, humanized mirrored `CHANGELOG.md` & `CHANGELOG.pt-BR.md`, and top-3 README summaries), `backend-engineer`, `frontend-engineer`, `ux-ui-designer` (multi-platform `DESIGN.md`, ordered 9-pass UI review, and optional `agent-browser` CLI visual QA), `qa-integrator` (living cumulative `REGRESSION_MATRIX.md` & i18n parity), `security-auditor` (4-phase Trust-Boundary Coverage Ledger, Independent Adversarial Disprove Pass, 3-state verdicts, and Public-Repo Hardening), and on-demand `legal-compliance`.
- **Automatic Git/PR Preflight & CI Helper (`scripts/github_pr_helper.py`):** Verifies zero open PRs, safely fast-forwards `main`, creates isolated branches, opens PRs automatically, and polls paginated GitHub check-runs (`per_page=100`) plus legacy Commit Status (`/commits/{sha}/status`) with workflow-registration stabilization until 100% green.
- **Public-Repo Privacy Hygiene (`scripts/git_privacy_hygiene.py`):** Scans tracked files and full commit history for local user paths, personal consumer emails, private LAN IPs, and custom terms; prunes merged remote branches; and performs backup-first (`git bundle`) history scrubbing.
- **Bilingual Release Verification & Post-Merge Publishing (`scripts/release_notes_helper.py` + `.github/workflows/release.yml`):** Enforces SemVer (with section-aware `[project]`/`[package]` TOML parsing), 1:1 parity across `CHANGELOG.md` and `CHANGELOG.pt-BR.md`, exact top-3 caps inside the dedicated Recent Releases section of both READMEs, cross-OS `RUNNER_TEMP`/`tempfile` handling, and post-merge bilingual GitHub Releases.
- **Deterministic Humanizer Gate (`skills/humanizer` + `scripts/humanizer_lint.py`):** 2-pass writing protocol plus automated EN/PT-BR linter blocking AI clichés, artificial contrasts, em-dash overuse, mechanical bold-lead lists, and emoji spam across READMEs, changelogs, backlog, and PR bodies.
- **Local Safety Guardrail (`hooks.json` + `scripts/secret_and_merge_guard.py`):** Blocks automated PR merges/approvals, direct pushes to `main`/`master`, unsafe force pushes, sensitive filenames, and 9 secret patterns.
- **On-Demand Specialists:** `knowledge-discovery` (`skills.sh` behind `DF-015`/`DF-007` gates, curated `awesome-*`, `public-apis/public-apis` with ToS check, optional `upstash/context7`), `ui-prototyping`, `release-management`, `legal-compliance`, `ollama-model-advisor`, and `archify-diagrams`.
- **Public Open-Source Governance:** MIT License (`Lucas Souza`), bilingual legal/LGPD notices (`LEGAL_NOTICE.md` + `LEGAL_NOTICE.pt-BR.md`), Maintainer-Driven `CONTRIBUTING.md`, `SECURITY.md`, `THIRD_PARTY_NOTICES.md`, reusable pro bilingual README/CHANGELOG templates, and hardened CI.

## Core Business Rules & Invariants
1. Human-Only Merge: AI agents never merge, approve, or push directly to `main`/`master`.
2. Zero-Cost & Zero-Dependency Core: Core plugin scripts use Python 3 stdlib only; all recommended tools, scanners, and UI references must be free/open-source.
3. English-Only Engineering + Bilingual Public Docs: All code, rules, commits, and internal docs are English; public READMEs, changelogs, and legal notices stay synced in EN and PT-BR.
4. Zero Personal Data / Telemetry: No hardcoded host paths, personal emails, private project names, or telemetry anywhere in tracked files.
5. Evidence Before Claims: No gate, fix, or release is marked PASS without fresh verification output after the final edit.

## Explicit Non-Goals
- Never run external paid SaaS scanners, closed design tools, or telemetry services.
- Never replace formal legal counsel (automated `legal-compliance` checks are preventive engineering guardrails only).
- Never merge Pull Requests automatically without human PO authorization.
