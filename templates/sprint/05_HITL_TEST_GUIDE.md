# Sprint XX — Guided HITL Validation Script (Stage 05)

## 1. Start the Application (1 Command)
```bash
<exact single command to start>
```
- **URL / Entrypoint:** `<e.g., http://localhost:3000>`
- **Pre-loaded Test Data:** `<if any>`

## 2. Step-by-Step Validation (New Sprint Scope)
1. **Scenario 1 (<Acceptance Criterion>):**
   - **Do:** <Exact click / input>
   - **Expect:** <Exact visible result>
2. **Error Handling Check:**
   - **Do:** <Invalid input>
   - **Expect:** <Clear, humanized message>

## 3. Existing-Flow Smoke Check (`DF-009` — Include when Shared Core Paths Changed)
> Skip only if Stage 02 confirmed zero shared core paths were modified.
1. **Core Flow Smoke (<Shipped Feature from `REGRESSION_MATRIX.md`>):**
   - **Do:** <1–2 quick clicks on an existing critical flow>
   - **Expect:** <Still works identically with zero regressions>

## 4. Multi-Language Switching Check (`DF-012` — Include for Multi-Language UI)
> Skip if the project is single-language or has no UI.
1. **Live Locale Switch:**
   - **Do:** Switch UI language between every supported locale (e.g., `EN` -> `PT-BR`) on the changed screen(s) and check buttons, menus, forms, and dates.
   - **Expect:** Every label and date updates immediately, zero mixed languages or raw keys, and no clipped/overflowing controls.

## 5. View Logs (If Something Fails)
```bash
<exact single command to inspect live logs>
```

## 6. Stop Cleanly
```bash
<exact stop command>
```

- **PO Checkpoint #2 Result:** `PENDING` | `APPROVED (YYYY-MM-DD)`
- **Issues Found & Lessons Logged (with Bug-First Red-Green Regression Tests):** <None / Summary>
