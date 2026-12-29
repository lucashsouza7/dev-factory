---
name: release-management
description: >-
  Dev Factory Bilingual Release Management skill (DF-016). Triggered at Stage
  00/01 to confirm release-tracking preference and executed strictly at Stage 07
  (PR creation time) via release-manager to select the right Semantic Version,
  maintain mirrored humanized CHANGELOG.md (EN) and CHANGELOG.pt-BR.md (PT-BR),
  sync the latest 3 releases in bilingual READMEs, and publish automated GitHub
  Releases after human PR merge.
---

# Bilingual Release Management (`DF-016`)

Manage software versions, humanized bilingual changelogs (`CHANGELOG.md` + `CHANGELOG.pt-BR.md`), recent-release tables in bilingual READMEs, and post-merge GitHub Releases without breaking Human-Only Merge.

## 1. Project Opt-In Check (Stage 00 & Stage 01 Fallback)
- On the first execution of a project (**Stage 00**, or **Stage 01** if `Release Management` is not yet recorded in `docs/ai-context/ARCHITECTURE.md`), **ask the Product Owner explicitly**:
  > *"Do you want automated Release Management enabled for this repository (Semantic Versioning, mirrored `CHANGELOG.md` + `CHANGELOG.pt-BR.md`, latest 3 releases in both READMEs, and `.github/workflows/release.yml`)?"*
- Record `Release Management: ENABLED` or `Release Management: DISABLED` in `docs/ai-context/ARCHITECTURE.md`.
- When `ENABLED` during Stage 00:
  1. Copy `templates/CHANGELOG.md` -> `CHANGELOG.md` and `templates/CHANGELOG.pt-BR.md` -> `CHANGELOG.pt-BR.md`.
  2. Copy `templates/github/workflows/release.yml` -> `.github/workflows/release.yml`.
  3. Include `## Recent Releases` (latest 3 releases, linked to `./CHANGELOG.md`) in `README.md` and `## Versões Recentes` (latest 3 releases, linked to `./CHANGELOG.pt-BR.md`) in `README.pt-BR.md`.

## 2. Stage 07 Execution Rules (`release-manager` — PR Time Only)
Never update release notes mid-sprint. Run **strictly in Stage 07 right before opening the Pull Request**, once Stage 05 HITL is approved and Stage 06 reconciled all docs against the final diff.

### Step 1 — Inspect Full Shipped Diff & Choose SemVer (`MAJOR.MINOR.PATCH`)
1. Inspect `git log origin/main..HEAD --oneline`, `git diff origin/main...HEAD --stat`, `docs/ai-context/DELIVERIES.md`, and the current manifest version.
2. Apply strict Semantic Versioning:
   - **`MAJOR` (`X.0.0`):** Breaking API, CLI flag, schema, contract, or workflow changes requiring user migration.
   - **`MINOR` (`0.Y.0`):** Backward-compatible new capabilities, endpoints, UI flows, skills, or subagents.
   - **`PATCH` (`0.0.Z`):** Backward-compatible bug fixes, security hardening, documentation fixes, or `fast-track-hotfix` changes.
3. Bump the project's version manifest (`plugin.json`, `package.json`, `pyproject.toml`, `Cargo.toml`, or `VERSION`) and any version badges in `README.md` / `README.pt-BR.md`.

### Step 2 — Write Mirrored, Humanized Bilingual Changelogs
1. Keep line 1 of both files identical:
   ```markdown
   [English](./CHANGELOG.md) | [Português](./CHANGELOG.pt-BR.md)
   ```
2. Prepend `## [vX.Y.Z] - YYYY-MM-DD` (using the current release date) to **both** files:
   - **`CHANGELOG.md` (English):** Group concrete user-visible changes under `### Added`, `### Changed`, `### Fixed`, or `### Security` (include only non-empty headings).
   - **`CHANGELOG.pt-BR.md` (Português):** Mirror the exact same version, date, and scope in natural Brazilian Portuguese under `### Adicionado`, `### Alterado`, `### Corrigido`, or `### Segurança`.
3. Write concrete engineering facts ("Added `scripts/git_privacy_hygiene.py` to scan commits for local paths", never "Empowered developers with seamless cutting-edge privacy"). Avoid stacking 4+ `- **Label:**` bullets in a row; use plain bullets or concise sub-headings so `humanizer_lint.py` passes cleanly.

### Step 3 — Sync the Latest 3 Releases in Both READMEs
- In `README.md`, keep `## Recent Releases` updated with the **latest 3 releases** from `CHANGELOG.md` (Version, Date, plain-language summary) plus a link to `[CHANGELOG.md](./CHANGELOG.md)`.
- In `README.pt-BR.md`, keep `## Versões Recentes` updated with the **latest 3 releases** from `CHANGELOG.pt-BR.md` plus a link to `[CHANGELOG.pt-BR.md](./CHANGELOG.pt-BR.md)`.
- Trim any 4th older row from the README table so the README stays compact while `CHANGELOG*.md` retains the full history.

### Step 4 — Mandatory Deterministic Verification (Before Committing)
Run both checks *after the final edit* and require exit code `0`:
```bash
python3 ~/.gemini/config/plugins/dev-factory/scripts/humanizer_lint.py CHANGELOG.md CHANGELOG.pt-BR.md README.md README.pt-BR.md
python3 ~/.gemini/config/plugins/dev-factory/scripts/release_notes_helper.py verify --top-n 3
```

## 3. Automated Post-Merge Publication (`.github/workflows/release.yml`)
- `.github/workflows/release.yml` triggers **only on `push` to `main`** (immediately after the human PO merges the PR).
- It reads the active version, checks idempotently whether tag/release `vX.Y.Z` already exists (exiting `0` cleanly if already published), extracts the bilingual `English` + `Português (PT-BR)` notes for `vX.Y.Z` from `CHANGELOG.md` and `CHANGELOG.pt-BR.md`, creates tag `vX.Y.Z`, and publishes the GitHub Release via `gh release create` using scoped `GITHUB_TOKEN` (`permissions: contents: write`).
