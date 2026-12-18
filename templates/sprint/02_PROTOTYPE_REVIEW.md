# Sprint XX — Interactive Prototype Review & Approval (Stage 2.2b)

- **Prototyping Mode:** `Initial / Redesign (PO-chosen variant count)` | `New Screen in Existing DESIGN.md` | `On-Demand`
- **Variants Requested by PO:** `<N>`
- **Active Platform Surfaces Prototyped:** `[ ] Web (1280px / 768px / 375px)  [ ] Mobile App  [ ] Browser Extension (380px)  [ ] Desktop App`
- **Draft Prototype File:** `docs/sprints/sprint-XX/prototypes/index.html`
- **1-Click Preview:** `<open docs/sprints/sprint-XX/prototypes/index.html (macOS) | xdg-open ... (Linux) | Start-Process ... (Windows)>`

## Variants & UX Trade-Offs Compared
| Option | Layout / Flow Direction | Primary UX Strength | Key Trade-Off |
| :--- | :--- | :--- | :--- |
| Option A | `<structure / navigation>` | `<strength>` | `<trade-off>` |
| Option B *(if requested)* | `<structure / navigation>` | `<strength>` | `<trade-off>` |

## Interactive States & Ergonomics Verified in Prototype
- [ ] `Default` state uses realistic domain data (zero Lorem Ipsum; humanized copy)
- [ ] `Loading` skeletons preserve exact layout dimensions (`CLS = 0`)
- [ ] `Empty` and `Error` states provide clear next actions
- [ ] `Stress / Long Text` state tested (`25%–35%` expansion + dense data lists)
- [ ] Multi-language live switcher included *(if project supports >= 2 locales per `DF-012`)*
- [ ] Keyboard navigation (`Tab`, `Enter`, `Esc`), `:focus-visible`, touch targets (`>= 44x44px` mobile), and WCAG AA contrast (`>= 4.5:1`) verified

## Performance-by-Design Budget (Binding for Stage 03 `frontend-engineer`)
- **Perceived Feedback:** `<100ms` visual response; optimistic updates where safe; skeletons instead of blocking full-page spinners.
- **Data Density & Search:** Debounce (`200ms–300ms`) on live search/filters; pagination or virtualization for lists `> 50` items.
- **Motion:** GPU-only (`transform`, `opacity`), `150ms–220ms ease-out`, honoring `prefers-reduced-motion`.

## PO Prototype Decision (Checkpoint #1.5 — HARD STOP Before Stage 03)
- **Status:** `PENDING` | `APPROVED (YYYY-MM-DD)`
- **Selected Winner:** `<Option X / Hybrid notes>`
- **Requested Adjustments Locked for Production:** `<None / Exact adjustments>`
- **Living Archive Target (Stage 06):** `docs/ai-context/prototypes/<surface-or-flow>.html` (indexed in `docs/ai-context/DESIGN.md`)
