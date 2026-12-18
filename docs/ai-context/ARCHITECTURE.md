# Dev Factory — Architecture Map (AI-First)
> Compact map of the plugin repository itself to keep future evolution token-lean.

## Stack (100% Free / Open-Source, Zero External Dependencies)
- **Plugin Host:** Antigravity Plugin System (`plugin.json`, `hooks.json`, `rules/`, `skills/`, `agents/`)
- **Helper CLIs & Hooks:** Python `3.9+` standard library only (`scripts/*.py`)
- **Test Runner:** Python `unittest` (`tests/test_*.py`)
- **Diagrams:** Publication-grade static SVGs in `docs/assets/` + optional `tt-a1i/archify` (MIT) / GitHub-native Mermaid fallback
- **CI / AppSec:** GitHub Actions (`.github/workflows/ci.yml`) + `gitleaks/gitleaks-action@v2`

## Repository Layout
```text
dev-factory/
├── plugin.json                  # Plugin manifest & suggested prompts
├── hooks.json                   # PreToolUse hook binding -> scripts/secret_and_merge_guard.py
├── rules/AGENTS.md              # Global operating laws
├── skills/                      # 15 on-demand SKILL.md modules
├── agents/                      # 7 subagent definitions with explicit tool grants
├── scripts/                     # github_pr_helper.py, humanizer_lint.py, ollama_model_advisor.py, secret_and_merge_guard.py
├── tests/                       # Cumulative unittest suite (1:1 coverage for scripts/)
├── templates/                   # Reusable ai-context/, sprint/, and bilingual README templates
├── docs/ai-context/             # Dev Factory's own living memory & REGRESSION_MATRIX.md
├── docs/assets/                 # Light/dark-safe static SVG architecture diagrams (zero JS)
└── .github/workflows/ci.yml     # Automated manifest, anti-leak, humanizer, link, SVG, unittest & Gitleaks CI
```

## Key Entrypoints & Boundaries
- **Manifest Entrypoint:** `plugin.json`
- **Hook Entrypoint:** `hooks.json` -> `scripts/secret_and_merge_guard.py`
- **One-Command Cumulative Regression Suite:** `python3 -m unittest discover -s tests -v && python3 scripts/humanizer_lint.py README.md README.pt-BR.md LEGAL_NOTICE.md LEGAL_NOTICE.pt-BR.md CONTRIBUTING.md SECURITY.md docs/ai-context/BACKLOG.md templates/README.md templates/README.pt-BR.md`

## Observability, Privacy & Locale Standard
- **CLI Output:** Deterministic plain-text human messages by default and `--json` structured output across helper CLIs; zero credential/token logging.
- **Documentation Language Policy:** English primary across code/rules/skills/agents/internal docs; synced EN + PT-BR for `README*.md`, `templates/README*.md`, and `LEGAL_NOTICE*.md`.
- **Cross-Platform Support:** macOS, Linux, and Windows (`PowerShell` junction or direct clone; `python3` / `python` / `py -3`).

## Architectural Decisions (ADR Log)
| Date | Decision | Rationale |
| :--- | :--- | :--- |
| 2026-12-15 | Zero external Python dependencies (stdlib only) | Instant install on macOS/Linux/Windows without `pip` or virtualenv friction. |
| 2026-12-18 | Hybrid Legal & Compliance (`SKILL.md` + on-demand subagent) | Zero token waste when no legal triggers fire; deep isolated audit when triggered automatically or manually. |
| 2026-12-18 | Option A for `tt-a1i/archify` (wrapper skill + Mermaid fallback) | Preserves zero-dependency plugin core while supporting Archify SVG/HTML output when Node 18+ is available. |
| 2026-12-18 | Deterministic `scripts/humanizer_lint.py` enforced in CI & Stages 04/06/07 | Mechanical guarantee that AI clichés, em-dash overuse, and bold-list spam never regress in user-facing docs. |
| 2026-12-18 | Interactive `ui-prototyper` (`Stage 2.2b` HARD STOP) + `docs/ai-context/prototypes/` on-demand archive | Validates real UX ergonomics, performance budgets, and multi-platform layouts in zero-build HTML before coding, keeping only the winning prototype indexed in `DESIGN.md` with zero default token bloat. |
