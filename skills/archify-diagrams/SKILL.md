---
name: archify-diagrams
description: >-
  Generates publication-grade architecture, workflow, sequence, data-flow, and
  state diagrams for READMEs and technical docs using the open-source MIT
  tt-a1i/archify skill when Node.js 18+ is available (exporting GitHub-safe
  SVG/PNG assets and optional interactive HTML), with clean automatic fallback
  to GitHub-native Mermaid when Archify is not installed.
---

# Archify Professional Diagrams (`DF-011`)

Use this skill during **Stage 00** (initial architecture diagram), **Stage 02** (complex sequence or data-flow visuals), and **Stage 06** (syncing public `README.md` / `README.pt-BR.md` diagrams before release).

> Attribution: Integrates with the open-source [tt-a1i/archify](https://github.com/tt-a1i/archify) skill (MIT License). See `THIRD_PARTY_NOTICES.md`.

## Output Strategy (GitHub-Safe + Token-Lean)
GitHub strips raw interactive HTML/JS inside `README.md`, so match the output format to its destination:
1. **Public READMEs (`README.md`, `README.pt-BR.md`) & Release Posts:** Embed crisp exported **SVG or PNG** files stored in `docs/assets/<name>.svg` (or `.png`), OR clean GitHub-native Mermaid (` ```mermaid `) when static export is unnecessary.
2. **Interactive Deep-Dive Docs (Optional):** Save Archify's standalone interactive HTML viewer in `docs/diagrams/<name>.html` (light/dark toggle, node search, path tracing) and link to it cleanly without cluttering `docs/ai-context/`.
3. **Internal AI Memory (`docs/ai-context/ARCHITECTURE.md`):** Keep text/Mermaid compact so future sprints consume minimal tokens.

## Procedure

### 1. Check Environment & Optional Archify Availability
- Check if `node -v` is `>= 18` and whether `archify` is installed locally (either in agent skills or via `npx`).
- **Optional 1-command installation (free/open-source MIT):**
  ```bash
  npx -y skills@latest add tt-a1i/archify
  ```
- **Zero Lock-In Rule:** Never force `npm install` or block a sprint if Node.js 18+, Chrome/Chromium, or `archify` is unavailable on the host machine.

### 2. Generate with Archify (Preferred When Installed)
1. Ground every node and arrow strictly in real files, entrypoints, and contracts from the repository (never invent components).
2. Choose the matching diagram type (`architecture`, `workflow`, `sequence`, `data-flow`, `state`).
3. Run Archify validation checks (schema, label clearance, layout crossings) and export static **SVG/PNG** into `docs/assets/` (plus optional interactive HTML into `docs/diagrams/`).
4. Verify exported SVGs contain **zero inline `<script>` tags** (security hygiene) and remain legible on both GitHub light and dark themes (include an explicit crisp background canvas inside the SVG).

### 3. Automatic Mermaid Fallback (Zero-Dependency)
When `archify` or Node.js 18+ is not installed:
1. Generate a clean GitHub-native `mermaid` block (`flowchart TD`, `flowchart LR`, `sequenceDiagram`, `stateDiagram-v2`, or `erDiagram`).
2. Quote any node labels containing parentheses or brackets (`A["Stage 01 (Intake)"]`) to avoid GitHub Mermaid parse errors.
3. Keep diagrams scannable (6 to 12 focused nodes; split into two diagrams rather than creating spaghetti graphs).

## Quality Checklist & Mandatory Visual Eyes Verification
- [ ] Every node matches real files, modules, or stages in the current branch diff.
- [ ] Exported SVGs have explicit readable backgrounds (safe in light & dark GitHub themes) and zero embedded JavaScript.
- [ ] **Deterministic SVG Layout Lint:** Run `python3 ~/.gemini/config/plugins/dev-factory/scripts/svg_layout_lint.py docs/assets/*.svg` and confirm exit code `0` (zero text-to-container or canvas overflows).
- [ ] **Rendered Visual Inspection ("Visual Eyes"):** Never approve an SVG from raw XML alone. Render the SVG to PNG (e.g., `qlmanage -t -s 1600 -o <scratch_dir> <file.svg>` on macOS, `rsvg-convert`/`inkscape` on Linux, or browser screenshot) and visually inspect the rendered image with `read_file` to verify zero clipping, overlaps, or cramped labels.
- [ ] Both `README.md` and `README.pt-BR.md` reference valid existing asset paths in `docs/assets/`.
