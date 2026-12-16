[English](./README.md) | [Português](./README.pt-BR.md)

# Dev Factory

A reusable Antigravity plugin for building and evolving software through an 8-stage, AI-first workflow. It keeps technical decisions disciplined, token usage low, and control firmly in the hands of the Product Owner.

## What It Includes

- **Global rules (`rules/AGENTS.md`):** English-only engineering, zero-cost open-source tooling, strict human-only PR merges, scope guard, and dual-track writing (compact AI-first internal docs vs. humanized user-facing copy).
- **On-demand stage skills (`skills/`):** Stages `00` through `07`, `fast-track-hotfix`, `ollama-model-advisor` (hardware and OS/Docker memory headroom advisor for local Ollama models), `humanizer` for natural user-facing writing, and `ponytail-minimalism` to prevent code bloat.
- **Specialized subagents (`agents/`):** Backend, Frontend, QA/Integration, and Security Auditor definitions synced through shared sprint contracts.
- **Lifecycle guardrails (`hooks.json`):** Automatic local `PreToolUse` check that blocks accidental `gh pr merge` / `gh pr review --approve` calls and stops `git commit` / `git push` if staged files contain `.env` files, private keys, or API tokens.
- **Templates (`templates/`):** Ready-to-copy `docs/ai-context/` memory files (including `BACKLOG.md`, `AI_PROPOSALS.md`, the Observability & Logging Standard, and the Locale, Date/Time & Timezone Standard in `ARCHITECTURE.md`) and per-sprint handoff and HITL artifacts.

## Workflow Overview

1. **Stage 00 — Bootstrap:** Set up `docs/ai-context/` (including the structured logging and locale/timezone standards), free GitHub Actions, `.gitignore`, and the initial backlog.
2. **Stage 01 — Intake & Backlog (Checkpoint #1):** Triage new requests alongside `AI_PROPOSALS.md`, check for conflicts with shipped features, and get PO approval on priority and sprint scope.
3. **Stage 02 — Readiness, Contracts & Security:** Audit needed skills, tools, and CI checks; run `ollama-model-advisor` when using local LLMs; write `CONTRACT.md` (including observability and locale/timezone contracts) and the sprint security checklist.
4. **Stage 03 — Multi-Agent Build:** Create a separate branch and run only the needed sub-stages (Infra/Data, Backend, Frontend, Integration, Automated QA) against `CONTRACT.md`, verifying structured logs, `correlation_id` propagation, and locale/timezone consistency tests.
5. **Stage 04 — Quality Gates:** Run the Security Gate (including log and error redaction checks), pass all user-facing text through `humanizer`, and verify zero mixed-language UI/date outputs and `YYYY-MM-DD HH:MM:SS <TZ>` local-timezone timestamps.
6. **Stage 05 — Guided HITL & Retro (Checkpoint #2):** Provide a one-command setup, a one-command log-viewing tip for troubleshooting, and a plain-language test script; fix issues and feed root causes back into `LESSONS_LEARNED.md`.
7. **Stage 06 — Context Engineering:** After HITL approval, review the full conversation fix history and final branch git diff, reconciling every affected doc in `docs/ai-context/` and both bilingual READMEs before Stage 07.
8. **Stage 07 — Git, PR & CI (Checkpoint #3):** Create clean commits, resolve conflicts with `main`, open the PR automatically (`gh` or built-in `scripts/github_pr_helper.py`), verify all GitHub Actions checks are 100% green, and only then stop for your manual merge.

## Evolving Dev Factory (Living Product)

`dev-factory` follows its own lifecycle so your workflow improves over time without breaking active projects:

1. **Capture global lessons:** When a bug or gap found during Stage 05 (HITL) in any project applies to all future software, the agent logs it in `docs/ai-context/AI_PROPOSALS.md` inside this plugin.
2. **Review and prioritize:** Whenever you want to evolve `dev-factory`, review `docs/ai-context/AI_PROPOSALS.md` and `docs/ai-context/BACKLOG.md` here and approve what should enter the next update.
3. **Ship safely via PR:** Every change to `dev-factory` happens on its own branch (`feat/...`, `fix/...`, `chore/...`), bumps `version` in `plugin.json`, passes `Dev Factory CI` (manifest validation, hook unit tests, and Gitleaks), and waits for your manual merge on GitHub.
4. **Pull on other machines:** After merging, run `git -C /Users/lucashsouza7/Documents/DevFactory pull` (or `git -C ~/.gemini/config/plugins/dev-factory pull` via the symlink) on any other machine.

## Local Workspace & Syncing Across Machines

Keep the canonical Git repository at `/Users/lucashsouza7/Documents/DevFactory` and link it into Antigravity's global plugins folder (`~/.gemini/config/plugins/dev-factory`). On a new machine, clone and symlink it with:

```bash
git clone https://github.com/<your-user>/dev-factory.git /Users/lucashsouza7/Documents/DevFactory
ln -s /Users/lucashsouza7/Documents/DevFactory ~/.gemini/config/plugins/dev-factory
```
