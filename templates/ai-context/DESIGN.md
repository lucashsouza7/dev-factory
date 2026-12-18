# Design System Source of Truth (`DESIGN.md` — Multi-Platform)
> Single visual source of truth for all product surfaces (Web, Mobile, Browser Extension, Desktop, etc.).
> Treat every token and rule below as binding during Stage 03 (`frontend-engineer`) and Stage 04.3 (`ux-ui-designer`).
> Never invent off-palette hex codes, ad-hoc spacing, or generic AI template styles.

## 1. Visual Theme, Atmosphere & Anti-AI-Slop Rules
- **Reference Anchors (Free/OSS):** `<e.g., https://styles.refero.design/ style name, VoltAgent/awesome-design-md reference, component.gallery pattern>`
- **Atmosphere & Density:** `<e.g., Calm editorial SaaS / Crisp utilitarian dashboard — balanced density, strong typographic hierarchy>`
- **Explicit Anti-AI-Slop Guardrails (Do NOT Use):**
  - No gratuitous purple/blue neon gradients or glowing orbs.
  - No uniform low-contrast grey cards without clear visual hierarchy.
  - No excessive glassmorphism, stacked heavy drop shadows, or decorative floating blobs.
  - No raw emojis as UI icons (use a single consistent free/OSS SVG icon set such as Lucide/Tabler/Heroicons).
  - No unapproved hex values, random border radii, or magic-number spacing outside the scales below.

## 2. Core Brand & Semantic Color Tokens (Platform-Agnostic)
> Minimum contrast: **WCAG AA** (`>= 4.5:1` normal text, `>= 3:1` large text and UI controls).

| Token | Light Mode | Dark Mode (if supported) | Usage Role |
| :--- | :--- | :--- | :--- |
| `--bg-canvas` | `#FFFFFF` | `#0B0F14` | Primary page/screen canvas |
| `--bg-surface` | `#F8FAFC` | `#121821` | Cards, panels, drawers |
| `--border-subtle` | `#E2E8F0` | `#243041` | Dividers, input borders |
| `--text-primary` | `#0F172A` | `#F8FAFC` | Headings, primary body |
| `--text-muted` | `#475569` | `#94A3B8` | Secondary labels, captions |
| `--accent-primary` | `<#HEX>` | `<#HEX>` | Primary CTA, active states |
| `--accent-primary-hover` | `<#HEX>` | `<#HEX>` | Primary CTA hover |
| `--status-success` | `#15803D` | `#4ADE80` | Success confirmations |
| `--status-warning` | `#B45309` | `#FBBF24` | Warnings and pending states |
| `--status-danger` | `#B91C1C` | `#F87171` | Destructive actions, errors |

## 3. Typography Rules
- **Display / Headings:** `<Free/OSS font family, e.g., Plus Jakarta Sans / Instrument Serif / system-ui>`
- **Body / UI:** `<Free/OSS font family, e.g., Inter / IBM Plex Sans / system-ui>`
- **Monospace (Code / IDs / Timestamps):** `<e.g., JetBrains Mono / ui-monospace>`

| Role | Size | Weight | Line Height | Tracking |
| :--- | :--- | :--- | :--- | :--- |
| Page Title (`h1`) | `28px–32px` | `600–700` | `1.2` | `-0.02em` |
| Section Heading (`h2`) | `20px–22px` | `600` | `1.3` | `-0.01em` |
| Card Title (`h3`) | `16px` | `600` | `1.4` | `0` |
| Body | `14px–16px` | `400` | `1.5` | `0` |
| Caption / Meta | `12px–13px` | `500` | `1.4` | `0.01em` |

## 4. Spacing Scale & Grid Rhythm
- **Base Unit:** `4px` (`4, 8, 12, 16, 24, 32, 48, 64px`)
- **Max Content Width:** `<e.g., 1200px>`
- **Section Gap / Card Padding:** `<e.g., 24px–32px section gap, 16px–20px card padding>`

## 5. Shape, Borders & Elevation
- **Border Radius:** Small controls `6px`, cards/panels `10px–12px`, pills/badges `9999px` (stay consistent across all surfaces).
- **Borders vs. Shadows:** Prefer crisp `1px solid var(--border-subtle)` borders with subtle elevation over heavy blurry shadows.

## 6. Component Patterns & Mandatory States
Every interactive component MUST implement all applicable states (reference `https://component.gallery/` and `https://www.checklist.design/`):
- **Buttons:** Primary, Secondary, Ghost, Destructive — with `default`, `hover`, `focus-visible` (clear keyboard ring), `disabled`, and `loading`.
- **Forms & Inputs:** Clear labels (never placeholder-only), helper text, inline humanized error state, accessible focus ring.
- **Data Views / Cards / Tables:** Explicit `loading` (skeleton/spinner), `empty` (clear next action), and `error` (retry action) states.
- **i18n Resilience:** Controls must tolerate `25%–35%` text expansion for longer locales without clipping, wrapping awkwardly, or overflowing.

## 7. Motion & Accessibility
- **Transitions:** `150ms–220ms ease-out` for micro-interactions; never animate layout-thrashing properties.
- **Reduced Motion:** Respect `prefers-reduced-motion: reduce`.
- **Keyboard & A11y:** Full keyboard navigation, semantic landmarks, `aria-label` on icon-only controls, visible focus rings.

## 8. Platform Surfaces & Overrides (Multi-Platform Consistency)
> Every surface below inherits 100% of Sections 1–7 and defines only platform-specific constraints.

| Surface | Active? | Viewport / Container | Platform-Specific Constraints |
| :--- | :---: | :--- | :--- |
| **Web App** | `[ ]` | `375px` (mobile), `768px` (tablet), `1280px+` (desktop) | Responsive nav, fluid grids, no horizontal overflow |
| **Mobile App (iOS / Android)** | `[ ]` | Native screens + safe areas | Touch targets `>= 44x44px`, native back/gesture idioms, bottom navigation |
| **Browser Extension** | `[ ]` | Popup `360px–420px` / Sidepanel `380px+` | Compact vertical rhythm, single-column forms, crisp contrast over host pages |
| **Desktop App** | `[ ]` | Resizable `>= 960px` | Keyboard shortcuts, compact density option, native window chrome |

## 9. Pre-HITL Visual Validation Checklist (Stage 4.3)
- [ ] 100% of colors, fonts, spacing, and radii come from this `DESIGN.md` (zero rogue hardcoded styles).
- [ ] Zero generic AI-slop patterns (cliché gradients, empty placeholder copy, emoji icons, low contrast).
- [ ] All interactive components cover `default`, `hover`, `focus-visible`, `disabled`, `loading`, `empty`, and `error` states.
- [ ] Contrast meets WCAG AA and keyboard navigation works cleanly.
- [ ] Every active platform surface and viewport (`375px`, `768px`, `1280px+`) renders with zero clipping or overflow (including longest supported i18n locale).

## 10. Approved Living Prototypes (On-Demand Reference — `DF-013`)
> Stores ONLY the PO-approved winning HTML prototypes archived in `docs/ai-context/prototypes/`.
> **Token Hygiene:** Do NOT auto-load raw `.html` files on every sprint. Agents read this index first and open a prototype `.html` file strictly on demand when designing, modifying, or auditing that specific UI surface.

| Surface / Flow | Approved Prototype File | Sprint / Date | Key Visual & UX Decisions |
| :--- | :--- | :--- | :--- |
| — | *(No archived prototypes yet — populated in Stage 06 after Checkpoint #1.5)* | — | — |
