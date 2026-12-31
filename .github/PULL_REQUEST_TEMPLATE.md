## Summary
- What changed in `dev-factory` and why:

## Verification
- `python3 -m unittest discover -s tests -v`: PASS
- `python3 scripts/git_privacy_hygiene.py audit`: PASS
- `python3 scripts/svg_layout_lint.py docs/assets/*.svg`: PASS
- `python3 scripts/release_notes_helper.py verify --top-n 3`: PASS
- `python3 scripts/humanizer_lint.py README.md README.pt-BR.md CHANGELOG.md CHANGELOG.pt-BR.md docs/ai-context/BACKLOG.md`: PASS

## Checklist
- [ ] Written in English (with `README.pt-BR.md` and `CHANGELOG.pt-BR.md` synced for user-facing changes)
- [ ] Passed 2-pass `humanizer` + `scripts/humanizer_lint.py` (exit code 0) on user-facing docs, changelogs, and PR description
- [ ] Zero hardcoded personal paths (`/Users/`, `/home/`, `C:\Users\`), personal consumer emails, private LAN IPs, or secrets (`scripts/git_privacy_hygiene.py audit`)
- [ ] Free/open-source tooling and references only (Legal & Compliance verified)
- [ ] `docs/ai-context/REGRESSION_MATRIX.md` and `DELIVERIES.md` updated in 1:1 parity
- [ ] `plugin.json`, `CHANGELOG.md`, `CHANGELOG.pt-BR.md`, and top-3 README releases synced via `release-manager` if behavior changed
- [ ] CI checks green — **ready for human-only merge**
