# Contributing & Repository Governance

`Dev Factory` is **open source under the [MIT License](./LICENSE)** and follows a **maintainer-driven** governance model.

## What You Can Do Freely
- Clone, use, and adapt `Dev Factory` on personal or commercial projects.
- Fork the repository into your own GitHub account and customize rules, skills, subagents, or templates for your workflow.
- Open a GitHub Issue to report bugs, share workflow friction, or suggest improvements.

## Official Repository Policy
Only the repository owner merges changes into the official `main` branch. Unsolicited external Pull Requests may be closed or used as reference only, so please open an Issue first before investing time in a PR intended for upstream.

## Running Local Validation in Your Fork
If you customize `Dev Factory` in your own fork, run the same checks enforced by GitHub Actions CI before committing:

```bash
# Run all unit tests (Python 3 stdlib only, zero external packages)
python3 -m unittest discover -s tests -v

# Check user-facing docs for AI writing clichés
python3 scripts/humanizer_lint.py README.md README.pt-BR.md docs/ai-context/BACKLOG.md

# Verify Python syntax across scripts and tests
python3 -m py_compile scripts/*.py tests/*.py
```

## Fork Customization Guidelines
1. Keep all code, rules, skills, subagents, commit messages, and internal docs in English.
2. Keep `README.md` (EN) and `README.pt-BR.md` (PT-BR) synced if you maintain bilingual documentation.
3. Integrate only free and open-source tools, references, and security checks.
4. Bump `version` in `plugin.json` whenever plugin behavior changes.
5. Never commit secrets, `.env` files, or personal local machine paths (`/Users/...`, `/home/...`, `C:\Users\...`).
