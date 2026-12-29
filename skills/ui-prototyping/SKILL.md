---
name: ui-prototyping
description: >-
  Dev Factory Interactive UI Prototyping skill (DF-013). Dual-path: triggered
  automatically at Stage 2.2b (HARD STOP before Stage 03 coding) whenever a
  sprint introduces new screens, new platform surfaces, or UI redesigns, or
  invoked manually by the user anytime. Produces zero-build, offline clickable
  HTML prototypes covering all active platforms, real UX ergonomics, and
  performance-by-design budgets before a single line of production code is written.
---

# Interactive UI Prototyping (`DF-013`)

Build functional, high-performance, clickable HTML prototypes **before Stage 03 writes production code**, so the Product Owner inspects real interactions across every platform surface and approves the winning direction first.

> Open-source methodological inspirations (see `THIRD_PARTY_NOTICES.md`): divergent multi-variant pickers (`emilkowalski/skills`), zero-build clickable HTML prototypes (`plannotator/effective-html`, `oil-oil/oil-ui`), UX ergonomics & anti-slop heuristics (`nextlevelbuilder/ui-ux-pro-max-skill`), content-first task flows (`jpoindexter/wireframe-skills`), `DESIGN.md` binding (`google-labs-code/stitch-skills`), and optional external canvas bridges (`penpot/penpot-mcp`, Stitch MCP).

## Dual Invocation Paths
1. **Automatic Pipeline Path (Stage `2.2b` — HARD STOP Before Stage 03):**
   - **Activate automatically** whenever a sprint introduces **new UI screens/flows**, adds a **new platform surface** (Web, Mobile, Browser Extension, Desktop), or performs a **UI/UX redesign**.
   - **Skip automatically** (`Prototype Gate: N/A`) when the sprint touches zero UI (backend/API/CLI/infra only) or makes trivial 1-line copy/color bug fixes with no layout or flow changes.
2. **Manual On-Demand Path (User-Triggered):**
   - Anytime the user asks to prototype a screen, flow, or multi-platform redesign (*"Prototype the onboarding flow"*, *"Create options for the mobile + extension dashboard"*), run this procedure directly.

## Dynamic Variant Count & Multi-Platform Rule (Mandatory)
Never hardcode a fixed number of variants when exploring visual identity:
1. **Mode A — No `docs/ai-context/DESIGN.md` yet OR Redesigning the UI/Platform:**
   - **Ask the user first how many distinct visual/UX versions they want** (for example: 2, 3, or 4 options) before generating prototypes.
   - Apply **`Name the Default -> Anchor -> Pivot` (`DF-019`)**: explicitly name the generic AI default layout for the domain, anchor in real user tasks and constraints, and pivot so every variant is **genuinely distinct** in layout hierarchy, navigation architecture, information density, or interaction flow (never just swapping an accent color or adding decorative AI clutter).
   - **Cover EVERY active platform surface** where the product runs (Web App, Mobile iOS/Android, Browser Extension popup/sidepanel, Desktop App) so the user validates the full cross-platform experience cohesively.
2. **Mode B — `DESIGN.md` Already Exists & Adding a New Screen/Flow (No Redesign):**
   - Inherit 100% of the locked tokens and platform adapters from `docs/ai-context/DESIGN.md`.
   - Produce **1 faithful functional prototype** covering all platform surfaces affected by the sprint (or ask the user if they want multiple flow/layout alternatives when genuine UX trade-offs exist).

## Mandatory Prototype Engineering Standards (Functional + Fast, Not Just Pretty)

### 1. Zero-Build, Self-Contained Interactive HTML
- Write a single offline-playable file (or cleanly organized folder) at `docs/sprints/sprint-XX/prototypes/index.html` using pure HTML5, CSS custom properties (mapped 1:1 to `DESIGN.md`), and vanilla JS — **zero `npm install`, zero build step, zero external tracking/CDNs, zero real secrets or API keys**.
- Real interactive flows must work in memory: clickable navigation, tabs, modals, drawers, search/filter inputs, form validation errors, and state updates.

### 2. Built-In Interactive Review Harness Toolbar
Include a compact, unobtrusive top Review Bar (collapsible so the user can also view the pure UI) offering:
- **Variant Picker** *(Mode A or multi-option requests)*: Instant switch across all requested options with a 1-line UX trade-off summary per option.
- **Platform / Viewport Simulator:** One-click switching across every active surface declared in `DESIGN.md` (`Desktop 1280px`, `Tablet 768px`, `Mobile 375px`, `Browser Extension 380px`).
- **Real State Simulator:** Toggle live between:
  - `Default` (realistic domain data — **NEVER Lorem Ipsum!**)
  - `Loading` (exact-dimension skeleton loaders proving `CLS = 0`)
  - `Empty` (clear first-time onboarding state with concrete CTA)
  - `Error` (humanized failure state with recovery action)
  - `Stress / Long Text` (25%–35% longer copy for `DF-012` i18n resilience + dense list stress test)
- **Live Locale Switcher** *(when project supports >= 2 locales per `DF-012`)*: Switch between every supported language live inside the prototype.

### 3. UX Ergonomics & Performance-by-Design Budget
Every prototype MUST embed real usability and performance discipline:
- **Perceived Performance & `CLS = 0`:** Reserve layout space for async elements and media, use skeletons instead of full-page blocking spinners, define optimistic UI / `<100ms` interaction feedback, specify debounce on live search/filters, and plan pagination or virtualization for lists exceeding 50 items.
- **Motion Hygiene:** GPU-composited transitions (`transform`, `opacity`) only, `150ms–220ms ease-out`, respecting `prefers-reduced-motion: reduce`.
- **Ergonomics & Cognitive Load:** Apply Nielsen's 10 Usability Heuristics, Fitts's Law (`>= 44x44px` mobile touch targets, clear primary CTA separation), Hick's Law (progressive disclosure for secondary/advanced options), and minimize clicks for the primary user task.
- **Accessibility & Keyboard-First:** Semantic HTML (`<main>`, `<nav>`, `<button>`, `<label>`), complete `Tab` / `Enter` / `Escape` keyboard support, visible `:focus-visible` outlines, and WCAG AA contrast (`>= 4.5:1`).
- **Humanized Copy:** Pass all visible prototype copy through `skills/humanizer/SKILL.md` (zero AI clichés, zero Lorem Ipsum).

## Prototype Approval Gate (HARD STOP — Checkpoint #1.5)
1. Save draft prototype(s) in `docs/sprints/sprint-XX/prototypes/index.html` and record options + UX/performance rationale in `docs/sprints/sprint-XX/02_PROTOTYPE_REVIEW.md`.
2. Give the user a 1-click path/command to open the prototype in their browser (e.g., `open docs/sprints/sprint-XX/prototypes/index.html` on macOS, `xdg-open` on Linux, `Start-Process` on Windows, or browser preview).
3. **STOP and wait for explicit PO approval** of a winning option (or hybrid adjustments). Iterate quickly on the HTML prototype until approved — **NEVER enter Stage 03 production coding while the prototype is unapproved**.

## Living Prototype Archival & Token Hygiene (Stage 06)
- Keep prototype HTML strictly isolated from production `src/` (throwaway prototype code is never copy-pasted blindly into `src/`).
- After PO approval and Stage 06 reconciliation:
  1. Copy **ONLY the winning approved prototype** to `docs/ai-context/prototypes/<surface-or-flow>.html` (strip temporary variant-comparison drafts if multi-variant, or freeze the winning option cleanly) and delete rejected sprint draft files.
  2. Index the approved file in `docs/ai-context/DESIGN.md` under `## 10. Approved Living Prototypes (On-Demand Reference)`.
  3. **Token Hygiene Law:** Future sprints load `docs/ai-context/DESIGN.md` by default and open `docs/ai-context/prototypes/*.html` **only on demand** when designing, modifying, or auditing that specific UI surface.
