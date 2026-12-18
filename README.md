[English](./README.md) | [Português](./README.pt-BR.md)

# Dev Factory

A reusable Antigravity plugin for building and evolving software through an 8-stage, AI-first workflow. It keeps engineering decisions disciplined, token usage low, and product/merge control firmly in the hands of the Product Owner.

## What It Includes

- **Global rules (`rules/AGENTS.md`):** English-only engineering, zero-cost open-source tooling, automatic Git/PR preflight, strict human-only PR merges, scope guard, Verification-Before-Completion, 3-Strike root-cause debugging, Bug-First Red-Green fixes, and dual-track writing (compact AI-first internal docs vs. humanized user-facing copy).
- **On-demand skills (`skills/`):** Stages `00` through `07`, `fast-track-hotfix`, `legal-compliance` (automatic trigger-based or manual SPDX license, IP, LGPD/GDPR, and ToS review), `ollama-model-advisor` (hardware and OS/Docker memory headroom advisor for local Ollama models), `humanizer` for natural user-facing writing, and `ponytail-minimalism` to prevent code bloat.
- **Specialized subagents (`agents/`):** Backend, Frontend, UX/UI Designer (multi-platform `DESIGN.md` with curated free/OSS references), QA/Integration (owning the cumulative `REGRESSION_MATRIX.md` and i18n parity QA), Security Auditor, and on-demand Legal & Compliance Specialist.
- **Lifecycle guardrails (`hooks.json` & `scripts/`):**
  - `secret_and_merge_guard.py`: Local `PreToolUse` hook blocking `gh pr merge`, `gh pr review --approve`, direct `git push` to `main`/`master`, unsafe `git push --force`/`-f`, staged `.env`/private keys, and high-confidence secrets.
  - `github_pr_helper.py`: Zero-dependency Python stdlib CLI for automatic Git/PR preflight (`preflight`), automated PR creation (`create-pr`), and CI check polling (`wait-checks`).
- **Templates (`templates/`):** Ready-to-copy `docs/ai-context/` memory files (`PRODUCT.md`, `ARCHITECTURE.md`, multi-platform `DESIGN.md`, `SECURITY.md`, `DELIVERIES.md`, `REGRESSION_MATRIX.md`, `BACKLOG.md`, `AI_PROPOSALS.md`, `LESSONS_LEARNED.md`) and per-sprint handoff, QA/compliance, and HITL artifacts.

## Workflow Overview

1. **Stage 00 — Bootstrap:** Optional Grill-Me ambiguity check, then set up `docs/ai-context/` (including `DESIGN.md` for UI projects, `REGRESSION_MATRIX.md`, structured logging, locale/i18n, and legal baselines), free GitHub Actions CI, `.gitignore`, and the initial backlog.
2. **Stage 01 — Intake & Backlog (Checkpoint #1):** Run automatic Git/PR preflight (never ask if the last PR was merged), triage requests and `AI_PROPOSALS.md` with a 5-discipline committee (Product, Engineering, Security, UX/UI, Legal & Compliance), check conflicts, and wait for PO approval.
3. **Stage 02 — Readiness, Contracts, Design & Compliance:** Audit layers, skills, CI, and regression impact (`REGRESSION_MATRIX.md`); run `ollama-model-advisor` for local LLMs; create or update multi-platform `DESIGN.md` (`ux-ui-designer`); run Legal triggers when applicable; write `02_CONTRACT_AND_SECURITY.md`.
4. **Stage 03 — Multi-Agent Build:** Run automatic preflight to fast-forward `main` and create an isolated branch from `origin/main`; execute only the needed sub-stages enforcing `DESIGN.md`, structured logs, i18n parity, and the full cumulative regression suite (`REGRESSION_MATRIX.md`) with per-feature PASS evidence.
5. **Stage 04 — Quality Gates:** Run Security + Legal + Spec Diff checks (`4.1`), Humanizer + Locale/Timezone + Multi-Language i18n parity (`4.2`), and UX/UI Visual Compliance against `DESIGN.md` (`4.3`).
6. **Stage 05 — Guided HITL & Retro (Checkpoint #2):** Provide a 1-command start, 1-command log inspection, Existing-Flow Smoke Check (when core paths changed), Live Language-Switch Check (when multi-language), and a plain-language test script; fix reported bugs via Bug-First Red-Green with a 3-Strike circuit breaker and log lessons learned.
7. **Stage 06 — Context Engineering:** After HITL approval, reconcile the full conversation fix history and final branch git diff across `docs/ai-context/` (maintaining 1:1 parity between `DELIVERIES.md` and `REGRESSION_MATRIX.md`) and both bilingual READMEs.
8. **Stage 07 — Git, PR & CI (Checkpoint #3):** Create clean commits, sync with `main`, open the PR automatically (`gh` or `scripts/github_pr_helper.py`), verify all GitHub Actions checks are 100% green, and stop for your manual merge.

## Evolving Dev Factory (Living Product)

`dev-factory` follows its own lifecycle so your workflow improves safely without breaking active projects:

1. **Capture global lessons:** When a gap discovered during Stage 05 (HITL) applies to all future software, log it in `docs/ai-context/AI_PROPOSALS.md` inside this plugin.
2. **Review and prioritize:** Review `docs/ai-context/AI_PROPOSALS.md` and `docs/ai-context/BACKLOG.md` and approve what enters the next release.
3. **Ship safely via PR:** Every update happens on a dedicated branch (`feat/...`, `fix/...`, `chore/...`), bumps `version` in `plugin.json`, passes `Dev Factory CI` (manifest/agent/skill validation, unit tests, and Gitleaks), and waits for your manual merge on GitHub.
4. **Pull on other machines:** After merging, run `git -C ~/.gemini/config/plugins/dev-factory pull` on any other machine.

## Local Setup & Syncing Across Machines

Clone the repository anywhere on your machine (for example `~/dev-factory`) and link it into Antigravity's global plugins folder (`~/.gemini/config/plugins/dev-factory`):

```bash
git clone https://github.com/<your-user>/dev-factory.git ~/dev-factory
ln -s ~/dev-factory ~/.gemini/config/plugins/dev-factory
```
