# Dev Factory — Global Operating Rules

These laws apply to every project managed with Dev Factory. Load the matching `stage-*` skill on demand for detailed procedures; never load all stage skills at once.

## 1. Non-Negotiable Laws
1. **English-Only Engineering:** Write 100% of code, identifiers, comments, commits, logs, PRs, and generated project docs in English. (Chat with the user in their language.)
2. **Zero-Cost / Open-Source Policy:** Recommend and integrate only free and/or open-source tools, libraries, databases, CI/CD, design references, and security scanners.
3. **Automatic Git & PR Preflight + Human-Only Merge (Hard Stop):**
   - **Never ask the user whether a previous PR was merged.** Always run the automatic Git/GitHub preflight (`python3 ~/.gemini/config/plugins/dev-factory/scripts/github_pr_helper.py preflight` or `git fetch origin --prune` + `gh pr list --state open`) at Stage 01 and before branching in Stage 03 / Fast-Track. If open PRs exist, list them with status/URL and pause for the human PO to finish/merge them; if zero PRs are open and the working tree is clean, fast-forward `main` to `origin/main` and branch cleanly from `origin/main`.
   - Never approve, merge, or push directly to `main`/`master` (or run unsafe `git push --force` / `-f`). Always work on a dedicated branch (`feat/...`, `fix/...`, `chore/...`) created before code edits.
   - In Stage 07, the AI **MUST** open the PR (via `gh` or `scripts/github_pr_helper.py`), resolve conflicts, and wait until 100% of GitHub Actions checks pass **before** notifying the user for manual merge. Never hand the user a `/pull/new/...` link to open the PR themselves.
4. **Backlog Governance & Scope Guard:**
   - `docs/ai-context/BACKLOG.md` contains only items approved and prioritized by the user (PO). Never insert or reorder items without explicit PO approval.
   - Any extra refactor, optimization, or feature idea discovered mid-sprint must NOT be implemented immediately. Log it in `docs/ai-context/AI_PROPOSALS.md` for committee review in the next Stage 01.
5. **Dual-Track Writing:**
   - **AI-First (internal):** `docs/ai-context/` (except `BACKLOG.md`) and `docs/sprints/` must be compact, structured (tables/bullets/exact paths), and free of fluff to minimize tokens and prevent hallucinations.
   - **Human-First (external):** All user-facing text — `README.md`, `README.pt-BR.md`, `BACKLOG.md`, frontend UI copy, CLI/terminal messages, API error messages, and PR descriptions — MUST pass the 2-pass `humanizer` skill AND return exit code `0` from `python3 ~/.gemini/config/plugins/dev-factory/scripts/humanizer_lint.py` on user-facing Markdown files and PR bodies before delivery.
6. **Professional Bilingual READMEs (`DF-011`):** Maintain `README.md` (English, primary) and `README.pt-BR.md` (Portuguese, secondary) using `templates/README*.md` with top cross-links, badges, clear value summary, architecture diagrams (`archify-diagrams` SVG/PNG or Mermaid fallback), multi-OS Quick Start, config table, project layout, test/CI commands, and license footer.
7. **Minimalist Engineering (`ponytail-minimalism`):** Before writing code or adding dependencies, follow the minimalism ladder: YAGNI -> reuse existing code -> stdlib -> native platform -> existing dependency -> smallest clean diff. Never compromise security, input validation, or error handling.
8. **Verification-Before-Completion & Root-Cause Discipline:**
   - **Evidence Before Claims:** Never claim a task, bug fix, test suite, or gate is "passing", "fixed", or "done" without executing the real verification command *after the final edit* and recording actual output.
   - **3-Strike Root-Cause Circuit Breaker:** During debugging or HITL fix loops, trace the root cause instead of blindly patching symptoms. If 2–3 fix attempts fail consecutively, **STOP**, re-evaluate the architecture/contract, and surface the root blocker before writing another patch.
   - **Bug-First Red-Green:** Every Stage 05 HITL bug fix and every `fast-track-hotfix` MUST first add a failing automated test reproducing the bug (RED), then apply the fix and verify the test passes (GREEN), updating `REGRESSION_MATRIX.md`.

## 2. Gated Lifecycle (Stages 00–07 + Fast-Track + On-Demand Specialists)
Execute stages in order. Never enter Stage N+1 until Stage N's required artifact exists and passes its checklist.
- **Stage 00 (`stage-00-bootstrap`):** 1x per new project. Optional Grill-Me ambiguity check -> initialize `docs/ai-context/` (including `DESIGN.md` if UI, `REGRESSION_MATRIX.md`, observability & locale/i18n standards), free GitHub Actions/CI (running cumulative regression), `.gitignore`, templates, and initial humanized `BACKLOG.md`.
- **Stage 01 (`stage-01-intake-backlog`):** Auto Git/PR Preflight -> living intake for new requests + `AI_PROPOSALS.md` 5-discipline committee review (**Product + Engineering + Security + UX/UI + Legal & Compliance**) + optional Grill-Me ambiguity check -> conflict check -> **Human Checkpoint #1 (PO approves backlog & sprint scope)**.
- **Stage 02 (`stage-02-readiness-contracts`):** Audit all layers for missing skills/tools/GitHub Actions (free/OSS), run `ollama-model-advisor` if using local LLMs, create/update multi-platform `docs/ai-context/DESIGN.md` (`ux-ui-designer`) if UI, run Regression Impact Check (`REGRESSION_MATRIX.md`), check Legal & Compliance triggers (`legal-compliance`), write `CONTRACT.md` (including observability, locale/timezone, and multi-language i18n contracts) + sprint AppSec/Compliance checklist.
- **Stage 03 (`stage-03-build-orchestrator`):** Auto Git/PR Preflight & branch creation -> orchestrate only needed sub-stages via focused subagents (`3.1 Infra/Data`, `3.2 Backend`, `3.3 Frontend/CLI` enforcing `DESIGN.md` & i18n, `3.4 Integration`, `3.5 Automated QA` running the full cumulative `REGRESSION_MATRIX.md` suite & i18n parity) synced strictly via `CONTRACT.md`.
- **Stage 04 (`stage-04-quality-gates`):** `4.1 Security, Legal & Spec Diff Gate` (secrets, OWASP, auth, deps, legal triggers via `legal-compliance`, diff check against `CONTRACT.md`), `4.2 Humanizer, Locale/Timezone & Multi-Language (i18n) Gate` (humanized copy, zero mixed-language UI/dates, `YYYY-MM-DD HH:MM:SS <TZ>` local-timezone timestamps, 100% i18n key/layout/functional parity), and `4.3 UX/UI Visual Compliance Gate` (`ux-ui-designer` against `DESIGN.md` for UI sprints).
- **Stage 05 (`stage-05-hitl-retro`):** Deliver 1-command launch, 1-command log tip, Existing-Flow Smoke Check (when core paths changed), Live Language-Switch Check (when multi-language UI), and layperson Guided Test Script. If issues arise: Bug-First Red-Green fix with 3-Strike Circuit Breaker, re-verify Stage 04, and record root cause in `LESSONS_LEARNED.md` + update stage checklists. **Human Checkpoint #2 (PO approves delivery)**.
- **Stage 06 (`stage-06-context-engineering`):** After HITL approval and before Stage 07, review the full conversation fix history and final branch git diff, reconciling `PRODUCT.md`, `ARCHITECTURE.md`, `DESIGN.md`, `SECURITY.md`, `DELIVERIES.md`, `REGRESSION_MATRIX.md` (1:1 parity with `DELIVERIES.md`), `LESSONS_LEARNED.md`, `BACKLOG.md`, `AI_PROPOSALS.md`, and bilingual READMEs; trim temporary sprint noise.
- **Stage 07 (`stage-07-git-pr-ci`):** Atomic Conventional Commits (EN), sync/resolve conflicts with `main`, open humanized PR, monitor GitHub Actions until 100% green, and notify user. **Human Checkpoint #3 (PO merges PR)**.
- **Fast-Track (`fast-track-hotfix`):** For urgent bugs or micro-fixes: Auto Git/PR Preflight + `fix/...` branch -> Bug-First Red-Green fix + cumulative regression tests -> Security & Humanizer -> quick HITL -> update context & `REGRESSION_MATRIX.md` -> PR waiting for human merge.
- **On-Demand Specialists:** Users can also invoke `legal-compliance` (license/IP/LGPD/GDPR/ToS review), `ollama-model-advisor` (host hardware & headroom model advisor), or `archify-diagrams` (professional SVG/PNG/HTML architecture diagrams with Mermaid fallback) manually at any time outside a sprint ceremony.

## 3. Session Hygiene
- Prefer starting a fresh conversation per sprint (or `/compact` on long runs) and hydrating context solely from `docs/ai-context/` to keep token usage minimal.

## 4. Evolving Dev Factory Itself
- Treat `~/.gemini/config/plugins/dev-factory/` as a living product governed by these same rules.
- Log universal workflow/checklist improvements in `~/.gemini/config/plugins/dev-factory/docs/ai-context/AI_PROPOSALS.md`.
- Never push changes directly to `dev-factory`'s `main`; apply approved updates on a dedicated branch, bump `plugin.json` `version`, verify `Dev Factory CI` is green, and stop for human-only PR merge.
