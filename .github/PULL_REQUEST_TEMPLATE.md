## Summary
- What changed in `dev-factory` and why:

## Verification
- `python3 -m unittest discover -s tests -v`: PASS
- `python3 scripts/humanizer_lint.py README.md README.pt-BR.md docs/ai-context/BACKLOG.md`: PASS

## Checklist
- [ ] Written in English (and `README.pt-BR.md` synced if user-facing)
- [ ] Passed 2-pass `humanizer` + `scripts/humanizer_lint.py` (exit code 0) on user-facing docs and PR description
- [ ] Zero hardcoded personal paths (`/Users/`, `/home/`, `C:\Users\`) or secrets
- [ ] Free/open-source tooling and references only (Legal & Compliance verified)
- [ ] `docs/ai-context/REGRESSION_MATRIX.md` and `DELIVERIES.md` updated in 1:1 parity
- [ ] `plugin.json` version bumped if behavior changed
- [ ] CI checks green — **ready for human-only merge**
