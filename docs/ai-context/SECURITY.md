# Dev Factory — Security & Legal Compliance Baseline (AI-First)
> Internal AI-first baseline for evolving Dev Factory safely as a public open-source repository.

## Repository Visibility & Hardening Profile (`DF-014`)
- **Repository Visibility:** `PUBLIC`
- **Public-Repo Hardening Active:**
  - `scripts/git_privacy_hygiene.py audit` enforced in `.github/workflows/ci.yml` to block personal local machine paths (`/Users/<name>`, `/home/<name>`, `C:\Users\<name>`), personal consumer emails, and private LAN IPs across all tracked files (with zero hardcoded private project names in CI).
  - Full-history `gitleaks/gitleaks-action@v2` (`fetch-depth: 0`) and explicit least-privilege `permissions:` blocks on every GitHub Actions job.
  - Pre-publication history scrubber (`scripts/git_privacy_hygiene.py rewrite-history`) and merged remote-branch pruner (`prune-remotes`) backed by mandatory `.bundle` backups.

## Secrets & Credentials Model
- **Credentials Handling:** `scripts/github_pr_helper.py` reads `GH_TOKEN`/`GITHUB_TOKEN` or `git credential fill` in memory only, communicates exclusively with `https://api.github.com`, and never prints, writes, or logs credentials.
- **Local PreToolUse Guardrail:** `hooks.json` executes `scripts/secret_and_merge_guard.py` before shell commands to block `gh pr merge`, `gh pr review --approve`, direct `git push` to `main`/`master`, unsafe `--force`/`-f`/`--mirror`, staged `.env`/private keys, and 9 secret patterns.

## Threat Surface & Controls
| Surface | Risk | Mitigation |
| :--- | :--- | :--- |
| GitHub API / Ollama library HTTP calls | Credential leakage or SSRF | Hardcoded official base URLs (`api.github.com`, `ollama.com/library`), stdlib `urllib`, zero token logging. |
| Shell command execution in hooks/scripts | Command injection | List-based `subprocess.run([...])` with `shell=False` everywhere; `shlex` tokenization in hook parser. |
| Static SVG assets in `docs/assets/` | Stored XSS via embedded scripts or inline handlers | CI XML check + `scripts/svg_layout_lint.py` verify zero `<script>` tags, `javascript:` URIs, `data:text/html` payloads, or `on*=` event handlers (`onload`, `onerror`, `onclick`) in every SVG. |
| Public repository leak | Personal local paths, personal emails, or secrets | `scripts/git_privacy_hygiene.py audit` in CI + Gitleaks full-history scan. |
| Automated post-merge release workflow | Unauthorized tag/release creation or predictable `/tmp` paths | `.github/workflows/release.yml` runs strictly `on: push: branches: [main]` (after human PR merge) with idempotent tag check, scoped `GITHUB_TOKEN`, and cross-OS `RUNNER_TEMP`/`tempfile` paths. |

## Legal & Compliance Baseline (`DF-007`)
- **Project License:** Official verbatim MIT License (`LICENSE`, `Copyright (c) 2026 Lucas Souza`).
- **Disclaimers & Privacy (Brazil / LGPD / GDPR):** Bilingual `LEGAL_NOTICE.md` + `LEGAL_NOTICE.pt-BR.md` clarify free volunteer distribution (no SLA/commercial consumer supply), zero telemetry/data collection, sole user responsibility for AI-assisted actions, and non-legal-advice scope of `legal-compliance`.
- **Governance:** Maintainer-Driven Open Source (`CONTRIBUTING.md`) — free use/fork under MIT; upstream `main` merges restricted to repository owner.
- **Attributions:** All open-source inspirations and free web references credited in `THIRD_PARTY_NOTICES.md`.

## Active Free Security & Compliance Checks (CI / Local)
- [x] Gitleaks full-history secret scan (`.github/workflows/ci.yml` -> `secret-scan`)
- [x] Local PreToolUse secret & merge guardrail (`tests/test_secret_and_merge_guard.py`)
- [x] Generic privacy & local-path anti-leak check (`scripts/git_privacy_hygiene.py audit` + `tests/test_git_privacy_hygiene.py`)
- [x] SVG zero-script XML check + Markdown link integrity check (`.github/workflows/ci.yml`)
- [x] Bilingual changelog & README release parity check (`scripts/release_notes_helper.py verify` + `tests/test_release_notes_helper.py`)
- [x] Deterministic Humanizer lint gate (`scripts/humanizer_lint.py` in CI & Stages 04/06/07)
- [x] Grouped Dependabot updates for `github-actions` (`.github/dependabot.yml`)

## GitHub Repository Settings Checklist (`DF-002d` — Verified on `PUBLIC` Repo)
- [x] **Branch Ruleset (`Protect main`):** Require PR, require passing CI checks (`validate-plugin`, `secret-scan`), block force pushes/deletions, human-only merge
- [x] **Actions Permissions:** External fork PR workflow approval required + read-only default `GITHUB_TOKEN`
- [x] **General Settings:** Release immutability enabled, suggest updating PR branches, auto-delete head branches
- [x] **Code Security:** Private Vulnerability Reporting, Dependency Graph, Dependabot alerts, Dependabot grouped security updates, Malware alerts, Secret Protection, and Push Protection enabled
