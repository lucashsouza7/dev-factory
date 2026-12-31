# Dev Factory — Architecture Map (AI-First)
> Compact map of the plugin repository itself to keep future evolution token-lean.

## Stack & Governance (100% Free / Open-Source, Zero External Dependencies)
- **Plugin Host:** Antigravity Plugin System (`plugin.json`, `hooks.json`, `rules/`, `skills/`, `agents/`)
- **Helper CLIs & Hooks:** Python `3.9+` standard library only (`scripts/*.py`)
- **Test Runner:** Python `unittest` (`tests/test_*.py`)
- **Diagrams:** Publication-grade static SVGs in `docs/assets/` + optional `tt-a1i/archify` (MIT) / GitHub-native Mermaid fallback
- **CI / AppSec / Releases:** GitHub Actions (`.github/workflows/ci.yml` + `.github/workflows/release.yml`) + `gitleaks/gitleaks-action@v2`
- **Repository Visibility (`DF-014`):** `PUBLIC` (Public-Repo Hardening active)
- **Release Management (`DF-016`):** `ENABLED` (mirrored `CHANGELOG.md` + `CHANGELOG.pt-BR.md`, top-3 releases in `README*.md`, `release-manager` at Stage 07, and post-merge `release.yml`)

## Project Priority Drivers (`DF-017`)
1. **Zero-Cost & Zero-Dependency Core:** Python 3 stdlib only; no paid SaaS or mandatory third-party binaries.
2. **Security, Privacy & Human Control:** Human-only merge, local PreToolUse hooks, Public-Repo Hardening, and gated external discovery.
3. **Low Token Overhead & High Signal:** Compact AI-first memory, bounded tool outputs, and on-demand skill loading.
4. **Cross-Platform Ergonomics:** Works cleanly on macOS, Linux, and Windows PowerShell.

## Architectural Invariants (`DF-018` — Promoted via Stage 06 `Reflect`)
- Every GitHub Actions job running `gitleaks-action@v2` MUST declare explicit `permissions: { contents: read, pull-requests: read }`.
- Stage 07 MUST open the PR and wait for 100% green CI automatically (falling back to `scripts/github_pr_helper.py` when `gh` is absent) before Checkpoint #3.
- Every user-facing Markdown surface MUST pass deterministic `scripts/humanizer_lint.py` (exit code `0`) locally and in CI.
- All subprocess invocations across `scripts/` MUST use argument lists with `shell=False` and zero credential logging.
- Every added or modified SVG diagram or UI surface MUST pass "Visual Eyes" verification (`scripts/svg_layout_lint.py` in CI for SVGs + rendered PNG/screenshot inspection via `read_file`) before approval.
- Urgent patches (`fast-track-hotfix`), security audits (Stage 04.1 / `security-auditor`), and UX/UI design/reviews (`ux-ui-designer` / Stage 4.3) MUST read `docs/ai-context/LESSONS_LEARNED.md` before acting so prior failure classes never repeat.
- Every sprint touching CI jobs, visibility, GHCR packages, or workflow permissions MUST run the GitHub Repository Settings Drift & Sync Gate (Stages 02.1, 04.1, and 07 Checkpoint #3) to notify the PO of required GitHub ruleset/settings updates.

## Repository Layout
```text
dev-factory/
├── plugin.json                  # Plugin manifest & suggested prompts
├── hooks.json                   # PreToolUse hook binding -> scripts/secret_and_merge_guard.py
├── rules/AGENTS.md              # Global operating laws
├── skills/                      # 17 on-demand SKILL.md modules
├── agents/                      # 8 subagent definitions with explicit tool grants
├── scripts/                     # github_pr_helper, git_privacy_hygiene, release_notes_helper, humanizer_lint, svg_layout_lint, ollama_model_advisor, secret_and_merge_guard
├── tests/                       # Cumulative unittest suite (1:1 coverage for scripts/)
├── templates/                   # Reusable ai-context/, sprint/, github/workflows/, and bilingual README & CHANGELOG templates
├── CHANGELOG.md                 # English release history (mirrored 1:1 with CHANGELOG.pt-BR.md)
├── CHANGELOG.pt-BR.md           # Brazilian Portuguese release history
├── docs/ai-context/             # Dev Factory's own living memory & REGRESSION_MATRIX.md
├── docs/assets/                 # Light/dark-safe static SVG architecture diagrams (zero JS)
└── .github/workflows/           # ci.yml (validation, privacy, release parity, humanizer, tests, Gitleaks) + release.yml (post-merge GitHub Release)
```

## Key Entrypoints & Boundaries
- **Manifest Entrypoint:** `plugin.json`
- **Hook Entrypoint:** `hooks.json` -> `scripts/secret_and_merge_guard.py`
- **One-Command Cumulative Regression Suite:** `python3 -m unittest discover -s tests -v && python3 scripts/git_privacy_hygiene.py audit && python3 scripts/svg_layout_lint.py docs/assets/*.svg && python3 scripts/release_notes_helper.py verify --top-n 3 && python3 scripts/humanizer_lint.py README.md README.pt-BR.md CHANGELOG.md CHANGELOG.pt-BR.md LEGAL_NOTICE.md LEGAL_NOTICE.pt-BR.md CONTRIBUTING.md SECURITY.md docs/ai-context/BACKLOG.md templates/README.md templates/README.pt-BR.md templates/CHANGELOG.md templates/CHANGELOG.pt-BR.md`

## Observability, Privacy & Locale Standard
- **CLI Output:** Deterministic plain-text human messages by default and `--json` structured output across helper CLIs; zero credential/token logging.
- **Documentation Language Policy:** English primary across code/rules/skills/agents/internal docs; synced EN + PT-BR for `README*.md`, `CHANGELOG*.md`, `LEGAL_NOTICE*.md`, and their `templates/` counterparts.
- **Cross-Platform Support:** macOS, Linux, and Windows (`PowerShell` junction or direct clone; `python3` / `python` / `py -3`).

## Architectural Decisions (ADR Log)
| Date | Decision | Rationale |
| :--- | :--- | :--- |
| 2026-12-15 | Zero external Python dependencies (stdlib only) | Instant install on macOS/Linux/Windows without `pip` or virtualenv friction. |
| 2026-12-18 | Hybrid Legal & Compliance (`SKILL.md` + on-demand subagent) | Zero token waste when no legal triggers fire; deep isolated audit when triggered automatically or manually. |
| 2026-12-18 | Option A for `tt-a1i/archify` (wrapper skill + Mermaid fallback) | Preserves zero-dependency plugin core while supporting Archify SVG/HTML output when Node 18+ is available. |
| 2026-12-18 | Deterministic `scripts/humanizer_lint.py` enforced in CI & Stages 04/06/07 | Mechanical guarantee that AI clichés, em-dash overuse, and bold-list spam never regress in user-facing docs. |
| 2026-12-18 | Interactive `ui-prototyper` (`Stage 2.2b` HARD STOP) + `docs/ai-context/prototypes/` on-demand archive | Validates real UX ergonomics, performance budgets, and multi-platform layouts in zero-build HTML before coding, keeping only the winning prototype indexed in `DESIGN.md` with zero default token bloat. |
| 2026-12-29 | Mandatory `PUBLIC`/`PRIVATE` visibility prompt + `git_privacy_hygiene.py` (`DF-014`) & 4-phase Cloudflare-style `security-auditor` (`DF-015`) | Enforces generic PII/path anti-leak hygiene without exposing private project names in CI, adds backup-first commit-history scrubbing, and cuts false positives via Trust-Boundary Coverage Ledgers and Adversarial Disprove validation. |
| 2026-12-29 | Stage-07-only `release-manager` + 100% mirrored `CHANGELOG.md` & `CHANGELOG.pt-BR.md` + post-merge `release.yml` (`DF-016`) | Ensures SemVer and bilingual release notes reflect 100% of final HITL changes, pass `humanizer_lint.py`, feed each README's top-3 table, and publish GitHub Releases automatically only after human PR merge. |
| 2026-12-29 | Wave 2 (`DF-017`–`DF-020`): gated `knowledge-discovery`, MIT-only Context Engineering v2 + Stage 06 `Reflect`, 9-pass UX/UI review (CC BY 4.0) + optional `agent-browser`, and optional Windows `fastsh` note | Expands discovery, decision rigor, token discipline, and visual craft while keeping core runtime 100% stdlib, zero ELv2 code, and `hooks.json` guardrails intact. |
| 2026-12-31 | Sprint 01 (`DF-001a`–`DF-001h`): cross-OS `hooks.json` fallback chain (`python3`/`python`/`py -3`), 3-OS GitHub Actions matrix (`ubuntu`/`macos`/`windows`), `posix=False` Windows-safe shell tokenization in `secret_and_merge_guard.py`, expanded `git_privacy_hygiene.py` extensions + author/committer history scrubbing, and CareerGraph-grade Sprint governance templates | Guarantees zero silent fail-open on Windows hosts, mechanically verifies all 45 tests across macOS/Linux/Windows on every PR, catches real leaks in `.tsx`/`.sql` and commit headers, and aligns Dev Factory's own management docs with its best-in-class Sprint model. |
| 2026-12-31 | Sprint 02 (`DF-002a`–`DF-002g`): mandatory `LESSONS_LEARNED.md` consultation in `fast-track-hotfix`, Stage 04.1/`security-auditor`, and `ux-ui-designer`/Stage 4.3; zero-cost GitHub Public-Repo checklist in Stage 00 + `SECURITY.md`; grouped `.github/dependabot.yml` + `templates/github/dependabot.yml`; GitHub Settings Drift & Sync Gate across Stages 02/04/07; and free unused-dependency audit gate (`deptry`/`knip`/`go mod tidy`/`cargo-machete`) | Closes the continuous learning loop across hotfixes, security, and UX/UI, standardizes free public-repo GitHub hardening and supply-chain updates, prevents silent ruleset/settings drift, and blocks manifest bloat after feature removals. |
| 2026-12-31 | Sprint 03 (`DF-003a`–`DF-003d`): paginated `per_page=100` check-run + legacy Commit Status + workflow-registration stabilization in `github_pr_helper.py`; left-edge/vertical/`<g transform="translate(x, y)">`/inline XSS (`on*=`, `data:text/html`) checks in `svg_layout_lint.py`; dedicated Recent Releases top-3 cap, cross-OS `RUNNER_TEMP`/`tempfile`, and `tomllib` + section-aware fallback (`[project]`/`[package]`) in `release_notes_helper.py` and release workflows; standard `author`/`homepage`/`repository` metadata in `plugin.json` | Eliminates silent check misses on multi-workflow/legacy-status repos, closes SVG XSS and translated-group layout blind spots, removes `/tmp` portability bugs across macOS/Linux/Windows, prevents wrong-section TOML version reads, and completes public plugin manifest metadata. |
