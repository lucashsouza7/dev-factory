---
name: stage-04-quality-gates
description: >-
  Dev Factory Stage 04 (Quality Gates: 4-Phase Security, Privacy, Legal & Spec
  Diff Review + Mandatory Humanizer, Locale/Timezone & Multi-Language i18n Gate
  + UX/UI Visual Compliance Gate). Must pass 100% with real evidence before HITL.
---

# Stage 04 — Quality Gates (Security, Privacy, Legal, Humanizer, i18n & Visual)

**Must pass 100% with recorded verification evidence before reaching the user in Stage 05 (HITL).**

## 4.1 4-Phase Security, Privacy, Legal & Spec Diff Gate (`security-auditor` + `legal-compliance`, `DF-014` & `DF-015`)
Execute the structured 4-phase audit against `02_CONTRACT_AND_SECURITY.md` and `docs/ai-context/SECURITY.md`:
1. **Phase 1 — Reconnaissance & Trust-Boundary Coverage Ledger (`DF-002b`):**
   - Read `docs/ai-context/SECURITY.md` (`Repository Visibility`: `PUBLIC` or `PRIVATE`), `docs/ai-context/LESSONS_LEARNED.md`, and `docs/ai-context/ARCHITECTURE.md` (Architectural Invariants) before hunting so prior security, privacy, and CI pitfalls never repeat.
   - Record a **Coverage Ledger** in `04_QA_AND_SECURITY_REPORT.md` listing `Audited Surfaces / Files` AND `Explicit Coverage Gaps` (any out-of-diff modules, runtime layers, or external systems not audited).
2. **Phase 2 — Coverage-Led Hunting:**
   - **Zero Exposed Secrets & Public-Repo Hygiene (`DF-014`):** Scan diff and repo for API keys, tokens, passwords, private keys, or committed `.env` files. When `Repository Visibility: PUBLIC`, run `python3 ~/.gemini/config/plugins/dev-factory/scripts/git_privacy_hygiene.py audit` to verify zero personal local paths (`/Users/<name>`, `/home/<name>`, `C:\Users\<name>`), personal consumer emails, or private LAN IPs, and confirm CI enforces `gitleaks` (`fetch-depth: 0`) with minimal workflow `permissions:`.
   - **Input Validation & Injection Safety:** Check SQL/NoSQL injection, XSS (including SVG/HTML sinks), command injection (`shell=False`), path traversal, and SSRF on all new/modified entry points.
   - **Auth & Permissions:** Confirm access controls and least-privilege checks cannot be bypassed.
   - **Log & Error Hygiene:** Confirm structured logs match the Observability Contract (no stray debug `print`/`console.log`, required fields present) and never leak stack traces, PII, tokens, or secrets.
   - **Dependencies, Unused-Package Bloat, Config & Third-Party Agent Skills (`DF-002g`):** Run free/OSS vulnerability scanners (`pip-audit`, `npm audit`, `gitleaks` if installed), run a free/OSS unused-dependency audit across touched manifests (`deptry .` or stdlib import audit for Python `requirements*.txt`/`pyproject.toml`, `knip`/`depcheck` for Node/TS `package.json`, `go mod tidy -diff` for Go `go.mod`, `cargo-machete` for Rust `Cargo.toml`, or confirm `N/A — zero external dependencies`) so removed features never leave unused packages behind, review container/runtime permissions, and audit any added/modified external `.agents/skills/` or MCP files against prompt injection or hidden shell/network calls.
   - **GitHub Repository Settings Drift & Sync Check (`DF-002f` — `PUBLIC` & `PRIVATE`):** Inspect `.github/workflows/*`, `docs/ai-context/SECURITY.md`, and container/package configs against the repository's active GitHub ruleset and security baseline. Flag any added/renamed CI jobs, visibility changes, GHCR packages, or permission expansions as `GitHub Settings Sync Required: YES -> <exact PO actions>` (or `NO`) in `04_QA_AND_SECURITY_REPORT.md` for Stage 07 Checkpoint #3.
   - **Spec & Contract Diff Review:** Inspect `git diff` against `02_CONTRACT_AND_SECURITY.md` to confirm zero unintended scope creep, leftover debug code, or dead files.
3. **Phase 3 — Independent Adversarial Disprove Pass (`DF-015`):**
   - Challenge every candidate issue by tracing `source -> validation/guard -> sink` to eliminate false positives before reporting (running an isolated verification pass on high-risk or public-repo audits).
4. **Phase 4 — Strict 3-State Verdicts & Legal Gate (`DF-007` & `DF-015`):**
   - Classify findings strictly as `confirmed` (with unbroken `file:line` trace + bounded impact + severity), `needs_validation` (unresolved runtime fact, no inflated severity), or `rejected` (disproved).
   - Re-evaluate the Legal Trigger Matrix in `skills/legal-compliance/SKILL.md` on the final diff (mandatory on `PUBLIC` repos or when touching dependencies/SPDX, LGPD/GDPR PII, API/scraping ToS, IP, or notices). **High-risk legal issues require hard escalation to the human PO.**
   - Append the complete report and PASS/FAIL verdict to `docs/sprints/sprint-XX/04_QA_AND_SECURITY_REPORT.md`.

*If FAIL:* Return immediately to Stage 03 to fix before continuing.

## 4.2 Mandatory Humanizer, Locale/Timezone & Multi-Language (i18n) Gate
Load and apply the **`humanizer`** skill (2-pass anti-slop audit) to **every** human-facing text created or modified in this sprint:
- Frontend UI labels, headings, empty states, tooltips, onboarding copy.
- Terminal / CLI output messages and help text.
- API error and status messages shown to users.
- `README.md` (English), `README.pt-BR.md` (Portuguese), and `CHANGELOG.md` / `CHANGELOG.pt-BR.md` (if already present).
- `docs/ai-context/BACKLOG.md` updates.

Run the deterministic Humanizer CLI gate on all user-facing Markdown files before claiming PASS:
```bash
python3 ~/.gemini/config/plugins/dev-factory/scripts/humanizer_lint.py README.md README.pt-BR.md docs/ai-context/BACKLOG.md
```
*(Include `CHANGELOG.md CHANGELOG.pt-BR.md` whenever present in the repository.)*

Verify with real test/code evidence:
1. **Humanized Copy (Automated + Manual):** `scripts/humanizer_lint.py` exits with code `0` (zero banned AI clichés, artificial contrasts, em-dash overuse, mechanical bold-lead lists, or emoji spam), and UI/CLI/API strings read naturally with intact technical accuracy.
2. **UI Language & Locale Consistency (`DF-005`):** Zero mixed-language UI or date/number outputs; all formatters receive an explicit locale matching the active UI language.
3. **Timestamp & Timezone Standard (`DF-005`):** Admin/technical timestamps render as `YYYY-MM-DD HH:MM:SS <TZ>` in the user's detected local machine/browser timezone, backed by passing tests from Stage 3.5.
4. **Multi-Language (i18n) Parity (`DF-012` — when project supports >= 2 locales):**
   - **100% Key & Placeholder Parity:** Automated check passes across every locale catalog (zero raw keys or untranslated leftovers).
   - **Layout Resilience:** Longest supported language renders cleanly across mobile (`375px`), tablet (`768px`), and desktop (`1280px+`) with zero broken wrapping, clipping, or overflow on buttons, navbars, cards, or forms.
   - **Functional & Live-Switch Parity:** Core interactive flows and live language switching work identically across every supported locale.

## 4.3 UX/UI Visual Compliance Gate (`ux-ui-designer`, `DF-008` + `DF-013` + `DF-019` + `DF-002c` — skip if sprint has no UI)
Consult `docs/ai-context/LESSONS_LEARNED.md` first so prior visual, layout, and rendering pitfalls never repeat, then verify built screens against `docs/ai-context/DESIGN.md` AND the PO-approved prototype in `02_PROTOTYPE_REVIEW.md` (when Stage `2.2b` ran) using the **Ordered 9-Pass UI Review Sequence** (CC BY 4.0 attributed in `THIRD_PARTY_NOTICES.md`):
1. **Information Hierarchy & Focal Point:** Primary task is unmistakable; visual weight follows real user priority.
2. **Layout, Grid & Spacing Rhythm:** Consistent spacing tokens, alignment, and multi-platform surface rules (Web, Mobile, Browser Extension, Desktop).
3. **Typography & Readability:** 100% `DESIGN.md` type scale, readable measure, line-height, and clean truncation rules.
4. **Color, Surface Roles & Contrast:** Zero off-palette hex values; WCAG AA contrast (`>= 4.5:1`) verified.
5. **Interactive States & Perceived Performance (`DF-013`):** `default`, `hover`, `focus-visible`, `disabled`, `loading` (`CLS = 0` skeletons), `empty`, and `error` states exist; `<100ms` interaction feedback and pagination/debounce budgets match `02_PROTOTYPE_REVIEW.md`.
6. **Copy & Humanizer Alignment:** Direct, natural UI microcopy (zero Lorem Ipsum, zero AI clichés).
7. **Responsive & Longest-Locale Resilience (`DF-012`):** Clean rendering across `375px`, `768px`, and `1280px+` with zero clipping or overflow under text expansion.
8. **Accessibility & Keyboard Ergonomics:** Semantic landmarks, full `Tab`/`Enter`/`Esc` keyboard navigation, visible `:focus-visible`, and `>= 44x44px` mobile touch targets.
9. **Structural Anti-Slop & Hardening (`DF-019`):** Zero generic AI visual clichés (gratuitous purple/blue gradients, low-contrast grey cards everywhere, emoji icons, decorative blobs, orphaned DOM wrappers), and GPU-only transitions respecting `prefers-reduced-motion`.
- **Mandatory Visual Eyes & Optional CLI Visual QA (`vercel-labs/agent-browser`):** Never approve UI screens, HTML prototypes, or SVG diagrams from source markup alone. Run `python3 ~/.gemini/config/plugins/dev-factory/scripts/svg_layout_lint.py` on any added/modified SVGs, render SVGs or live UI screens to PNG/screenshots (via `agent-browser` when installed, browser subagent, or `qlmanage`/`rsvg-convert`), and inspect the rendered image directly via `read_file` across `375px`, `768px`, and `1280px+` to confirm zero clipping, text overflow, or element collision.
- Record Verdict (`PASS`/`FAIL`) in `04_QA_AND_SECURITY_REPORT.md`. If `FAIL`, return to Stage 3.3 before HITL.

## Exit Gate
- [ ] 4-Phase Security, Privacy, Spec Diff & Legal Gate = **PASS** (or Legal `N/A`) with Coverage Ledger and 3-state verdicts recorded in `04_QA_AND_SECURITY_REPORT.md`.
- [ ] Humanizer, Locale/Timezone & Multi-Language (i18n) Gate = **PASS** with fresh evidence.
- [ ] UX/UI Visual Compliance Gate = **PASS** (or `N/A` if no UI) recorded in `04_QA_AND_SECURITY_REPORT.md`.
- [ ] Proceed to **Stage 05 (HITL)**.
