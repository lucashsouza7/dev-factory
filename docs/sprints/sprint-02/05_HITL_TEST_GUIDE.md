# Sprint 02 — Guided HITL Validation & Smoke Check (Stage 05)

## 1. One-Command Local Verification
Run the full cumulative regression, privacy, SVG, release-parity, and humanizer suite from the repository root:
```bash
python3 -m unittest discover -s tests -v && python3 scripts/git_privacy_hygiene.py audit && python3 scripts/svg_layout_lint.py docs/assets/*.svg && python3 scripts/release_notes_helper.py verify --top-n 3 && python3 scripts/humanizer_lint.py README.md README.pt-BR.md CHANGELOG.md CHANGELOG.pt-BR.md LEGAL_NOTICE.md LEGAL_NOTICE.pt-BR.md CONTRIBUTING.md SECURITY.md docs/ai-context/BACKLOG.md templates/README.md templates/README.pt-BR.md templates/CHANGELOG.md templates/CHANGELOG.pt-BR.md
```

## 2. Existing-Flow Smoke Check (`Shared Core Paths Changed = YES`)
1. Confirm `git status` shows only Sprint 02 files (`skills/`, `agents/`, `templates/`, `.github/`, `docs/ai-context/`, `docs/sprints/sprint-02/`) on branch `feat/sprint-02-learning-loop-public-governance`.
2. Confirm all 45 existing unit tests (`test_secret_and_merge_guard`, `test_git_privacy_hygiene`, `test_github_pr_helper`, `test_humanizer_lint`, `test_ollama_model_advisor`, `test_release_notes_helper`, `test_svg_layout_lint`) pass with zero regressions.

## 3. Guided Acceptance Check (Plain Language)
1. **Continuous Learning Loop (`DF-002a`, `DF-002b`, `DF-002c`):**
   - Check `skills/fast-track-hotfix/SKILL.md` (Step 1), `skills/stage-04-quality-gates/SKILL.md` (Stages 4.1 & 4.3), `agents/security-auditor.md` (Phase 1), and `agents/ux-ui-designer.md` (Stage Responsibilities) — confirm all explicitly require reading `docs/ai-context/LESSONS_LEARNED.md` before acting.
2. **Public-Repo GitHub Settings Checklist (`DF-002d`):**
   - Check `skills/stage-00-bootstrap/SKILL.md`, `templates/ai-context/SECURITY.md`, and `docs/ai-context/SECURITY.md` — confirm all zero-cost GitHub security settings are listed (Branch Ruleset `Protect main`, Actions fork approval & read-only default token, Release immutability, Private Vulnerability Reporting, Dependency Graph, Dependabot/Malware alerts, Secret Protection, Push Protection).
3. **Grouped Dependabot Config & Template (`DF-002e`):**
   - Check `.github/dependabot.yml` and `templates/github/dependabot.yml` — confirm weekly grouped `github-actions` updates are active and commented multi-ecosystem examples are ready for new repos.
4. **GitHub Settings Drift & Sync Gate (`DF-002f`):**
   - Check `skills/stage-02-readiness-contracts/SKILL.md`, `skills/stage-04-quality-gates/SKILL.md`, `agents/security-auditor.md`, `skills/stage-07-git-pr-ci/SKILL.md`, and `templates/sprint/{02_CONTRACT_AND_SECURITY,04_QA_AND_SECURITY_REPORT}.md` — confirm settings drift is audited and surfaced to the PO before Checkpoint #3.
5. **Unused Dependency & Manifest Bloat Audit Gate (`DF-002g`):**
   - Check `skills/stage-04-quality-gates/SKILL.md`, `agents/security-auditor.md`, `agents/qa-integrator.md`, and `templates/sprint/04_QA_AND_SECURITY_REPORT.md` — confirm free/OSS checks (`deptry`/import audit, `knip`/`depcheck`, `go mod tidy -diff`, `cargo-machete`) are enforced.
6. **Carried-Over `AI_PROPOSALS.md` Traceability Ledger:**
   - Check `docs/ai-context/AI_PROPOSALS.md` and `templates/ai-context/AI_PROPOSALS.md` — confirm Sprint 01 items (`PROP-005`..`PROP-014`) show `Merged: YES` and `Merged Date: 2026-12-31`.

## 4. Human Checkpoint #2
Reply **"Aprovado"** (or share any adjustments) to proceed to **Stage 06 (Context Engineering & Reflect)** and **Stage 07 (v1.2.0 Release Prep, PR & CI Monitoring)**.
