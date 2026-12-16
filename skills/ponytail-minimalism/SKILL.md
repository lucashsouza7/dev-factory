---
name: ponytail-minimalism
description: >-
  Minimalist engineering decision ladder (inspired by DietrichGebert/ponytail)
  to prevent code bloat, over-engineering, unnecessary dependencies, and
  wasted tokens while strictly preserving security, validation, and error
  handling.
---

# Minimalist Engineering Discipline (Ponytail Ladder)

Before writing new code, abstractions, or adding any package, walk this ladder in order and stop at the first "Yes":

1. **Does this need to exist at all?** (YAGNI — if not required by `01_SCOPE.md` / `02_CONTRACT_AND_SECURITY.md`, log it in `AI_PROPOSALS.md` and skip it.)
2. **Does it already exist in this codebase?** (Reuse existing utilities, components, or schemas.)
3. **Does the language standard library do it?** (Avoid adding packages for trivial helpers.)
4. **Does the platform / framework already provide it natively?** (Use native browser/OS APIs, built-in framework/runtime features, or native database capabilities.)
5. **Does an already-installed dependency cover it?** (Zero new dependencies when current ones suffice.)
6. **Can it be solved cleanly in a few straightforward lines?** (Skip premature factories, wrappers, or deep inheritance.)
7. **Only then:** Write the smallest, clearest custom implementation that satisfies the contract.

## Non-Negotiable Safety Floor (Never Cut These)
Minimalism NEVER means cutting corners on:
- Input validation and schema checks.
- Authentication, authorization, and secret protection.
- Explicit error handling and data-loss prevention.
- Automated tests required by the sprint contract.
- Accessibility basics on UI controls.
