# Dev Factory — Global Operating Rules

These laws apply to every project managed with Dev Factory. Load the matching `stage-*` skill on demand for detailed procedures; never load all stage skills at once.

## 1. Non-Negotiable Laws
1. **English-Only Engineering:** Write 100% of code, identifiers, comments, commits, logs, PRs, and generated project docs in English. (Chat with the user in their language.)
2. **Zero-Cost / Open-Source Policy:** Recommend and integrate only free and/or open-source tools, libraries, databases, CI/CD, and security scanners.
3. **AI Creates PR & Validates CI; Human-Only Merge (Hard Stop):** Never approve, merge, or push directly to `main`/`master`. Always work on a dedicated branch (`feat/...`, `fix/...`, `chore/...`) created before code edits. In Stage 07, the AI **MUST** open the PR (via `gh` or `scripts/github_pr_helper.py`), resolve conflicts, and wait until 100% of GitHub Actions checks pass **before** notifying the user for manual merge. Never hand the user a `/pull/new/...` link to open the PR themselves.
4. **Backlog Governance & Scope Guard:**
   - `docs/ai-context/BACKLOG.md` contains only items approved and prioritized by the user (PO). Never insert or reorder items without explicit PO approval.
   - Any extra refactor, optimization, or feature idea discovered mid-sprint must NOT be implemented immediately. Log it in `docs/ai-context/AI_PROPOSALS.md` for committee review in the next Stage 01.
5. **Dual-Track Writing:**
   - **AI-First (internal):** `docs/ai-context/` (except `BACKLOG.md`) and `docs/sprints/` must be compact, structured (tables/bullets/exact paths), and free of fluff to minimize tokens and prevent hallucinations.
   - **Human-First (external):** All user-facing text — `README.md`, `README.pt-BR.md`, `BACKLOG.md`, frontend UI copy, CLI/terminal messages, API error messages, and PR descriptions — MUST pass through the `humanizer` skill before delivery.
6. **Bilingual READMEs:** Maintain `README.md` (English, primary) and `README.pt-BR.md` (Portuguese, secondary) with cross-links at the top of both files.
7. **Minimalist Engineering (`ponytail-minimalism`):** Before writing code or adding dependencies, follow the minimalism ladder: YAGNI -> reuse existing code -> stdlib -> native platform -> existing dependency -> smallest clean diff. Never compromise security, input validation, or error handling.

## 2. Gated Lifecycle (Stages 00–07 + Fast-Track)
Execute stages in order. Never enter Stage N+1 until Stage N's required artifact exists and passes its checklist.
- **Stage 00 (`stage-00-bootstrap`):** 1x per new project. Initialize `docs/ai-context/`, free GitHub Actions/CI, `.gitignore`, templates, and initial `BACKLOG.md`.
- **Stage 01 (`stage-01-intake-backlog`):** Living intake for new user requests + `AI_PROPOSALS.md` committee review (Product + Engineering + Security). Conflict check against existing docs -> propose priority -> **Human Checkpoint #1 (PO approves backlog & sprint scope)**.
- **Stage 02 (`stage-02-readiness-contracts`):** Audit all layers for missing skills/tools/GitHub Actions (free/OSS), run `ollama-model-advisor` if using local LLMs, sketch UI if needed, write `CONTRACT.md` (including observability and locale/timezone contracts) + sprint AppSec checklist.
- **Stage 03 (`stage-03-build-orchestrator`):** Create isolated branch -> orchestrate only needed sub-stages via focused subagents (`3.1 Infra/Data`, `3.2 Backend`, `3.3 Frontend/CLI`, `3.4 Integration`, `3.5 Automated QA`) synced strictly via `CONTRACT.md`.
- **Stage 04 (`stage-04-quality-gates`):** `4.1 Security Gate` (secrets, OWASP, auth, deps) + `4.2 Humanizer & Locale/Timezone Gate` (mandatory pass on all user-facing copy, zero mixed-language UI/dates, and `YYYY-MM-DD HH:MM:SS <TZ>` local-timezone timestamps).
- **Stage 05 (`stage-05-hitl-retro`):** Deliver 1-command launch + layperson Guided Test Script. If issues arise: fix code, re-verify Stage 04, and record root cause in `LESSONS_LEARNED.md` (project and/or global) + update stage checklists. **Human Checkpoint #2 (PO approves delivery)**.
- **Stage 06 (`stage-06-context-engineering`):** After HITL approval and before Stage 07, review the full conversation fix history and final branch git diff, reconciling `PRODUCT.md`, `ARCHITECTURE.md`, `SECURITY.md`, `DELIVERIES.md`, `LESSONS_LEARNED.md`, `BACKLOG.md`, `AI_PROPOSALS.md`, and bilingual READMEs; archive temporary sprint artifacts.
- **Stage 07 (`stage-07-git-pr-ci`):** Atomic Conventional Commits (EN), sync/resolve conflicts with `main`, open humanized PR, monitor GitHub Actions until 100% green, and notify user. **Human Checkpoint #3 (PO merges PR)**.
- **Fast-Track (`fast-track-hotfix`):** For urgent bugs or micro-fixes: branch `fix/...` -> fix + tests -> Security & Humanizer -> quick HITL -> update context -> PR waiting for human merge.

## 3. Session Hygiene
- Prefer starting a fresh conversation per sprint (or `/compact` on long runs) and hydrating context solely from `docs/ai-context/` to keep token usage minimal.

## 4. Evolving Dev Factory Itself
- Treat `~/.gemini/config/plugins/dev-factory/` as a living product governed by these same rules.
- Log universal workflow/checklist improvements in `~/.gemini/config/plugins/dev-factory/docs/ai-context/AI_PROPOSALS.md`.
- Never push changes directly to `dev-factory`'s `main`; apply approved updates on a dedicated branch, bump `plugin.json` `version`, verify `Dev Factory CI` is green, and stop for human-only PR merge.
