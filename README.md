[English](./README.md) | [Português](./README.pt-BR.md)

# Dev Factory

![Version](https://img.shields.io/badge/version-1.3.0-0F172A)
![License: MIT](https://img.shields.io/badge/License-MIT-15803D)
![Python: 3.9+ stdlib](https://img.shields.io/badge/Python-3.9%2B%20stdlib-2563EB)
[![CI: Dev Factory](https://github.com/lucashsouza7/dev-factory/actions/workflows/ci.yml/badge.svg)](https://github.com/lucashsouza7/dev-factory/actions/workflows/ci.yml)
![OS: macOS | Linux | Windows](https://img.shields.io/badge/OS-macOS%20%7C%20Linux%20%7C%20Windows-475569)

Dev Factory is a zero-dependency plugin for Antigravity that structures AI-assisted software delivery into 8 gated stages (`00` through `07`). It replaces ad-hoc prompting with shared contracts, automated quality checks, low token consumption, and strict human approval over backlog priority, acceptance testing, and Pull Request merges.

## Why It Exists

AI coding agents move fast, but without clear guardrails they drift out of scope, produce generic interfaces, break older features, write robotic copy, or push risky git commands. Dev Factory solves this by separating internal AI context from user-facing writing, locking changes behind explicit sprint contracts, and enforcing mechanical local hooks plus GitHub Actions CI before any merge.

## Workflow Overview

![Dev Factory 8-Stage Gated Lifecycle](./docs/assets/workflow-pipeline.svg)

| Stage | Purpose | Key Output | Human Gate |
| :--- | :--- | :--- | :---: |
| **00 Bootstrap** | Confirm `PUBLIC`/`PRIVATE` visibility & Release Management, optional Grill-Me check, `docs/ai-context/`, `DESIGN.md`, `REGRESSION_MATRIX.md`, CI (+ `release.yml` & `CHANGELOG*.md`), bilingual READMEs | `docs/ai-context/*`, `.github/workflows/*` | Next: Stage 01 |
| **01 Intake & Backlog** | Auto Git/PR preflight, governance fallback check, 5-discipline committee (Product, Eng, Sec, UX/UI, Legal), conflict check | `01_SCOPE.md`, updated `BACKLOG.md` | **Checkpoint #1** |
| **02 Contracts & Design** | Layer/CI/Ollama audit, Multi-Path Architecture Decision Matrix, regression impact, multi-platform `DESIGN.md`, interactive UI prototypes (`ui-prototyper`), trust-boundary AppSec/Legal contracts | `02_CONTRACT_AND_SECURITY.md`, `DESIGN.md`, `02_PROTOTYPE_REVIEW.md` | **Checkpoint #1.5 (Prototype)** |
| **03 Multi-Agent Build** | Verify prototype approval, auto preflight branch, Infra/Backend/Frontend aligned to contract & prototype, full cumulative regression & i18n QA | `03_HANDOFF_*.md`, QA section of `04_REPORT` | Automated |
| **04 Quality Gates** | 4-Phase AppSec (Coverage Ledger + Disprove Pass + Public-Repo audit) + Legal + Spec Diff (`4.1`), `humanizer_lint.py` + locale/i18n (`4.2`), 9-pass UX/UI + SVG Visual Eyes compliance (`4.3`) | `04_QA_AND_SECURITY_REPORT.md` (100% PASS) | Automated |
| **05 Guided HITL & Retro** | 1-command start & logs, existing-flow smoke check, live language switch, Bug-First Red-Green fixes, lessons log | `05_HITL_TEST_GUIDE.md`, `LESSONS_LEARNED.md` | **Checkpoint #2** |
| **06 Context Engineering** | Post-HITL full git diff & fix-history audit, Hindsight `Reflect` invariants, archive winning prototype in `docs/ai-context/prototypes/`, 1:1 `DELIVERIES.md`/`REGRESSION_MATRIX.md`, bilingual READMEs | Updated `docs/ai-context/*`, `README*.md` | Automated |
| **07 Release, PR & CI** | `release-manager` (SemVer + mirrored `CHANGELOG*.md` + top-3 README releases), atomic English commits, auto PR creation, wait for 100% green 3-OS CI | Live GitHub PR + post-merge `release.yml` | **Checkpoint #3 (Merge)** |

Two auxiliary lanes complement the main lifecycle:
- **Fast-Track Hotfix (`skills/fast-track-hotfix`):** Urgent bug lane with automatic preflight `fix/` branch, Bug-First Red-Green regression test, 3-Strike root-cause circuit breaker, quick HITL, `PATCH` release update (if enabled), and automated PR creation.
- **On-Demand Specialists:** Users can invoke `knowledge-discovery` (`skills.sh`, `awesome-*`, `public-apis`, optional `upstash/context7`), `ui-prototyping` (zero-build interactive multi-platform HTML prototypes before coding), `release-management` (bilingual SemVer release notes), `legal-compliance` (SPDX licenses, IP, LGPD/GDPR, ToS), `ollama-model-advisor` (host RAM/VRAM and OS+Docker headroom advisor), or `archify-diagrams` (SVG/PNG architecture diagrams with Mermaid fallback) at any time outside a sprint.

## Multi-Agent Architecture & Guardrails

![Contract-Synced Multi-Agent Architecture and Guardrails](./docs/assets/multi-agent-architecture.svg)

| Component | Responsibility |
| :--- | :--- |
| `rules/AGENTS.md` | Global laws: English-only code/docs, zero-cost OSS policy, `PUBLIC`/`PRIVATE` repo hardening, auto Git/PR preflight, human-only merge, Scope Guard, `Verification-Before-Completion`, `3-Strike Root-Cause Circuit Breaker`, and `Bug-First Red-Green`. |
| `agents/` (8 subagents) | `ui-prototyper` (interactive HTML prototypes before coding), `release-manager` (Stage 07 SemVer & humanized bilingual changelogs), `backend-engineer`, `frontend-engineer`, `ux-ui-designer` (multi-platform `DESIGN.md`), `qa-integrator` (living `REGRESSION_MATRIX.md` & i18n parity), `security-auditor` (4-phase Coverage Ledger & Disprove Pass), and on-demand `legal-compliance`. |
| `hooks.json` + `scripts/secret_and_merge_guard.py` | Cross-OS `PreToolUse` guardrail (macOS, Linux, Windows) blocking `gh`/`gh.exe` PR merge/approve and `gh api` merge/approve calls, direct `git push` to `main`/`master`, `--force`/`-f`/`--mirror`/`--all`, and `.env`/keys/9 secret patterns across staged, chained `git add`, and `git commit -a` changes. |
| `scripts/github_pr_helper.py` | Python stdlib CLI for `preflight` (fetch + open PR check + safe fast-forward + branch creation), `create-pr`, and `wait-checks` using `GH_TOKEN`, `GITHUB_TOKEN`, or local Git credentials. |
| `scripts/git_privacy_hygiene.py` | Python stdlib CLI for `audit` (worktree + commit history personal-path/email/LAN-IP and author/committer scan across POSIX and Windows paths), `prune-remotes` (merged remote branch cleanup), and backup-first `rewrite-history`. |
| `scripts/release_notes_helper.py` | Python stdlib CLI verifying SemVer, mirrored `CHANGELOG.md` + `CHANGELOG.pt-BR.md` parity, and top-3 README release entries, plus extracting bilingual notes for `.github/workflows/release.yml`. |
| `scripts/humanizer_lint.py` | Deterministic zero-dependency linter (EN + PT-BR) catching AI clichés, artificial contrasts, em-dash overuse, mechanical bold-lead lists, and emoji spam across READMEs, changelogs, backlog, and PR bodies. |
| `scripts/svg_layout_lint.py` | Deterministic zero-dependency SVG safety and layout linter catching malformed XML, embedded scripts, and text overflowing containers or canvas bounds. |
| `scripts/ollama_model_advisor.py` | Hardware and OS/Docker memory-headroom calculator recommending balanced local Ollama models (`general`, `coding`, `reasoning`). |

## Prerequisites

- **Antigravity** (with local plugins directory at `~/.gemini/config/plugins/` on macOS/Linux or `%USERPROFILE%\.gemini\config\plugins\` on Windows).
- **Git** and **Python 3.9+** (standard library only; zero `pip install` needed).
- **GitHub authentication** (either `gh` CLI, `GH_TOKEN`/`GITHUB_TOKEN`, or standard Git credential manager) for automated `preflight`, `create-pr`, and `wait-checks`.
- **Optional:** **Node.js 18+** if you want to install `tt-a1i/archify` (`npx -y skills@latest add tt-a1i/archify`) for interactive HTML/SVG diagram generation. Without Node.js, `archify-diagrams` automatically falls back to GitHub-native Mermaid.

## Installation (macOS, Linux & Windows)

Clone the repository into a folder you control and link (or copy) it into Antigravity's global plugins folder.

### macOS & Linux

```bash
git clone https://github.com/lucashsouza7/dev-factory.git ~/dev-factory
mkdir -p ~/.gemini/config/plugins
ln -s ~/dev-factory ~/.gemini/config/plugins/dev-factory
```

To update later on macOS or Linux:

```bash
git -C ~/.gemini/config/plugins/dev-factory pull
```

### Windows (PowerShell)

Option A: Create a directory junction (does not require Administrator privileges on Windows 10/11):

```powershell
git clone https://github.com/lucashsouza7/dev-factory.git "$HOME\dev-factory"
New-Item -ItemType Directory -Force -Path "$HOME\.gemini\config\plugins" | Out-Null
New-Item -ItemType Junction -Path "$HOME\.gemini\config\plugins\dev-factory" -Target "$HOME\dev-factory"
```

Option B: If your environment blocks junctions or symlinks, clone directly into the plugins folder:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.gemini\config\plugins" | Out-Null
git clone https://github.com/lucashsouza7/dev-factory.git "$HOME\.gemini\config\plugins\dev-factory"
```

To update later on Windows:

```powershell
git -C "$HOME\.gemini\config\plugins\dev-factory" pull
```

*(Note for Windows: if `python3` is not mapped in your `PATH`, replace `python3` with `python` or `py -3` when invoking helper scripts manually.)*

#### Optional Windows Shell Acceleration (`fastsh`)

If POSIX-style shell startup feels slow on Windows, you can optionally evaluate [QwinkleTee/fastsh](https://github.com/QwinkleTee/fastsh) for faster command execution. Always verify the official release SHA-256 checksum before running any downloaded binary (`Get-FileHash <downloaded-file> -Algorithm SHA256`). Keep `git` and `gh` commands routed through the standard shell path so `hooks.json` (`scripts/secret_and_merge_guard.py`) continues to block unsafe pushes, merges, and secret leaks.

## Quick Start: Everyday Prompts

Once installed, open any software workspace in Antigravity and start with direct commands:

| Goal | Example Prompt |
| :--- | :--- |
| Bootstrap a new project | `"Run Stage 00 (Bootstrap) for this project using the attached specification"` |
| Triage requests & pick Sprint scope | `"Run Stage 01 (Intake & Backlog) to triage these new requests and AI_PROPOSALS.md"` |
| Build the next approved sprint | `"Start the next approved sprint from BACKLOG.md following Dev Factory stages"` |
| Urgent bug fix | `"Run Fast-Track Hotfix to fix the broken CSV export"` |
| Build interactive UI prototypes first | `"Run ui-prototyping to build interactive multi-platform prototypes before coding"` |
| Manual legal & license check | `"Run a Legal & Compliance review on this feature and our dependencies"` |
| Check best local Ollama model | `"Run ollama-model-advisor for coding models on this machine"` |
| Generate architecture diagram | `"Use archify-diagrams to generate an architecture diagram for README.md"` |

## Configuration & Helper CLIs

All helper scripts run locally with zero external packages and zero telemetry:

| Script / Config | Key Flags / Environment | Purpose |
| :--- | :--- | :--- |
| `scripts/github_pr_helper.py` | `preflight [--create-branch <name>]`, `create-pr`, `wait-checks`; reads `GH_TOKEN`, `GITHUB_TOKEN`, or `git credential fill` | Automates open-PR verification, safe `main` sync, branch creation, PR opening, and CI polling. |
| `scripts/git_privacy_hygiene.py` | `audit [--include-history]`, `prune-remotes [--apply]`, `rewrite-history --replace OLD=NEW [--apply]` | Audits personal paths/emails/LAN IPs, prunes merged remote branches, and scrubs commit history safely after creating a `.bundle` backup. |
| `scripts/release_notes_helper.py` | `verify [--top-n 3]`, `extract [--version <X.Y.Z>]`, `current-version` | Enforces SemVer parity across manifest, `CHANGELOG.md`, `CHANGELOG.pt-BR.md`, and top-3 README releases, and extracts bilingual GitHub Release notes. |
| `scripts/humanizer_lint.py` | `<files...> [--max-bold-list-run 3] [--max-em-dashes 3] [--json]` | Deterministic EN/PT-BR writing gate blocking AI clichés in user-facing docs, changelogs, and PR bodies. |
| `scripts/svg_layout_lint.py` | `<files...> [--min-padding 4.0] [--json]` | Validates SVG XML safety (zero scripts) and flags text overflowing container or canvas bounds. |
| `scripts/ollama_model_advisor.py` | `[--use-case general\|coding\|reasoning\|all] [--no-docker] [--offline] [--json]` | Recommends local Ollama models within safe RAM/VRAM + OS/Docker headroom. |
| `scripts/secret_and_merge_guard.py` | Configured automatically in `hooks.json` (`PreToolUse`, macOS/Linux/Windows) | Blocks PR merges/approvals (`gh` and `gh api`), direct `main`/`master` pushes, `--force`/`-f`/`--all`, and leaked secrets across staged, chained `git add`, and `git commit -a`. |

## Project Layout

```text
dev-factory/
├── plugin.json                  # Antigravity plugin manifest
├── hooks.json                   # PreToolUse secret and merge guardrail binding
├── rules/AGENTS.md              # Global operating laws and lifecycle map
├── skills/                      # 17 on-demand skills (Stages 00-07, Fast-Track, Knowledge Discovery, Prototyping, Release, Legal, Humanizer, Archify, Minimalism, Ollama)
├── agents/                      # 8 specialized subagents (Prototyper, Release, Backend, Frontend, UX/UI, QA, Security, Legal)
├── scripts/                     # Zero-dependency Python 3 stdlib CLIs & hook guardrail
├── tests/                       # Cumulative unittest suite covering all scripts and guardrails
├── templates/                   # Reusable AI-context, sprint, bilingual README/CHANGELOG, and workflow templates
├── docs/
│   ├── ai-context/              # Dev Factory's living memory (PRODUCT, ARCHITECTURE, SECURITY, REGRESSION_MATRIX, BACKLOG, DELIVERIES, LESSONS_LEARNED, AI_PROPOSALS)
│   ├── assets/                  # Publication-grade SVG diagrams for READMEs
│   └── sprints/                 # Per-sprint scopes, contracts, QA/security reports, and HITL guides
├── .github/workflows/           # Free CI (ci.yml) and post-merge bilingual GitHub Release publisher (release.yml)
├── CHANGELOG.md                 # English release history (mirrored with CHANGELOG.pt-BR.md)
├── LICENSE                      # Official MIT License (Copyright (c) 2026 Lucas Souza)
├── LEGAL_NOTICE.md              # Bilingual legal disclaimers, AI responsibility, and LGPD/GDPR privacy notice
├── CONTRIBUTING.md              # Maintainer-driven open-source governance and fork validation guide
├── SECURITY.md                  # Responsible vulnerability disclosure policy
└── THIRD_PARTY_NOTICES.md       # Open-source attributions and reference credits
```

## Testing & Local Verification

Run the full cumulative suite locally (identical to GitHub Actions CI):

```bash
# 1. Cumulative unit test suite
python3 -m unittest discover -s tests -v

# 2. Privacy & local-path anti-leak check
python3 scripts/git_privacy_hygiene.py audit

# 3. SVG safety & text-overflow layout lint
python3 scripts/svg_layout_lint.py docs/assets/*.svg

# 4. Bilingual changelog & top-3 README release parity check
python3 scripts/release_notes_helper.py verify --top-n 3

# 5. Automated Humanizer lint gate on user-facing docs
python3 scripts/humanizer_lint.py README.md README.pt-BR.md CHANGELOG.md CHANGELOG.pt-BR.md docs/ai-context/BACKLOG.md templates/README.md templates/README.pt-BR.md templates/CHANGELOG.md templates/CHANGELOG.pt-BR.md

# 6. Python syntax check
python3 -m py_compile scripts/*.py tests/*.py
```

On Windows PowerShell, replace `python3` with `python` (or `py -3`) if needed.

## Recent Releases

| Version | Date | Highlights |
| :--- | :--- | :--- |
| `v1.3.0` | `2026-12-31` | Sprint 03 (`DF-003a`..`DF-003d`): hardened `github_pr_helper.py` check polling (`per_page=100`, legacy Commit Status `/commits/{sha}/status`, and workflow-registration stabilization); upgraded `svg_layout_lint.py` with left-edge/vertical overflow detection, nested `<g transform="translate(x, y)">` offset accumulation, and inline SVG XSS checks (`on*=`, `data:text/html`); tightened `release_notes_helper.py` and release workflows with dedicated Recent Releases top-3 cap enforcement, cross-OS `RUNNER_TEMP`/`tempfile` handling, and clean `[project]`/`[package]` TOML parsing; and added `author`, `homepage`, and `repository` metadata to `plugin.json`. |
| `v1.2.0` | `2026-12-31` | Sprint 02 (`DF-002a`..`DF-002g`): closed the continuous learning loop by requiring `LESSONS_LEARNED.md` consultation in `fast-track-hotfix`, Stage 04.1/`security-auditor`, and `ux-ui-designer`/Stage 4.3; added the zero-cost Public-Repo GitHub Settings Checklist to bootstrap and `SECURITY.md`; added grouped `.github/dependabot.yml` + `templates/github/dependabot.yml`; embedded the GitHub Repository Settings Drift & Sync Gate across Stages 02.1, 04.1, and 07; and added a free unused-dependency audit gate (`deptry`, `knip`/`depcheck`, `go mod tidy`, `cargo-machete`). |
| `v1.1.0` | `2026-12-31` | Sprint 01 (`DF-001a`..`DF-001h`): hardened `secret_and_merge_guard.py` and `hooks.json` across macOS/Linux/Windows, added a free 3-OS GitHub Actions test matrix (`ubuntu`, `macos`, `windows`), expanded `git_privacy_hygiene.py` to `.tsx`/`.sql`/author-committer history, updated `SECURITY.md` to `1.x`, audited bilingual READMEs and Archify SVGs, and adopted Sprint-aligned `docs/ai-context/` governance and templates. |

Read the complete release history in [CHANGELOG.md](./CHANGELOG.md).

## Governance, Privacy & Legal

- **License:** Released under the [MIT License](./LICENSE) (`Copyright (c) 2026 Lucas Souza`).
- **Disclaimers & Privacy (LGPD / GDPR):** Runs 100% locally with zero telemetry or data collection. Read [LEGAL_NOTICE.md](./LEGAL_NOTICE.md) ([versão em Português](./LEGAL_NOTICE.pt-BR.md)) for warranty disclaimers, AI-assisted execution responsibility, and legal-check boundaries.
- **Repository Governance:** Free to use and fork under MIT; the official upstream repository is maintainer-driven (see [CONTRIBUTING.md](./CONTRIBUTING.md), [SECURITY.md](./SECURITY.md), and [THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md)).
