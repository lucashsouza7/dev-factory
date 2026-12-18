---
name: humanizer
description: >-
  Mandatory writing-quality skill (inspired by blader/humanizer) with an
  automated zero-dependency linter (scripts/humanizer_lint.py) that eliminates
  recognizable AI writing clichés, em-dash overuse, mechanical bold lists, and
  inflated phrasing from all user-facing text (EN and PT-BR): READMEs,
  BACKLOG.md, frontend UI copy, CLI output, API messages, and PR descriptions.
---

# Humanizer — Natural, Direct User-Facing Writing

Apply this skill AND run the deterministic linter (`scripts/humanizer_lint.py`) on **every human-facing text** before Stage 04 exit, Stage 05 HITL, Stage 06 doc sync, or Stage 07 PR creation. Never alter code blocks, identifiers, numbers, JSON keys, or link targets.

## Full AI Pattern Taxonomy to Eliminate (EN & PT-BR)
1. **Significance & Legacy Inflation:** "stands as", "serves as a testament", "plays a pivotal/vital/crucial role", "underscores its importance", "setting the stage for", "firmly in the hands of", "serve como testemunho", "divisor de águas".
2. **Stock AI Vocabulary & Sales Puffery:** "delve into", "in today's fast-paced world", "at its core", "unlock the power of", "revolutionize", "seamless(ly)", "effortless(ly)", "robust and scalable", "cutting-edge", "game-changer", "leverage", "elevate", "empower", "transformative", "tapestry", "ever-evolving", "no mundo acelerado de hoje", "em sua essência", "potencialize", "eleve o nível", "robusto e escalável".
3. **Artificial Contrasts:** "Not just X, but Y", "It's not about X; it's about Y", "More than just a tool", "Não é apenas X, mas também Y".
4. **Forced Triads (Rule of Three) & Superficial Gerunds:** Strung-together triplets of vague adjectives ("fast, scalable, and intuitive") or tacked-on `-ing` clauses ("ensuring...", "fostering...", "garantindo assim...").
5. **Over-Hedging & Filler:** "It is worth noting that", "Additionally, it is important to remember", "Vale ressaltar que", "É importante lembrar que".
6. **Staged Openers & Mic-Drop Closers:** Formulaic hooks and dramatic one-line slogans wrapping up sections.
7. **Mechanical Formatting Tells:**
   - **Em-dash (`—`) overuse:** Never use `—` as a crutch across sentences (max 1 per line, <= 3 across a whole document). Prefer periods, colons, or parentheses.
   - **Mechanical bold-lead-in list spam:** Never stack 4+ consecutive `- **Label:** description` bullets. Use concise Markdown tables, plain bullets, or short prose paragraphs instead.
   - **Emoji spam:** Avoid decorative emoji clutter on headings or lists.

## Mandatory 2-Pass Anti-Slop Protocol (Never Skip!)
1. **Pass 1 — Draft Concrete Copy:** Write in active voice with specific verbs and real facts ("Saves API keys locally with AES-256", not "Empowers users with seamless encryption").
2. **Pass 2 — Adversarial Self-Audit + Automated Linter:**
   - Ask explicitly: *"What in this text still sounds AI-generated (triads, em-dashes, bold-lead lists, puffed-up verbs)?"* and rewrite those lines cleanly.
   - **Run the deterministic CLI gate (MANDATORY on READMEs, `BACKLOG.md`, and PR bodies):**
     ```bash
     python3 ~/.gemini/config/plugins/dev-factory/scripts/humanizer_lint.py README.md README.pt-BR.md docs/ai-context/BACKLOG.md
     ```
   - Zero findings (exit code `0`) is required before Stage 04.2, Stage 06, or Stage 07 can pass!

## Medium-Specific Style Rules
- **UI / Buttons / Empty states:** Short, scannable, action-oriented.
- **CLI / Terminal / API errors:** Clear cause + concrete next step ("Database connection failed. Run `docker compose up db` and retry.").
- **README (EN & PT-BR) / PR descriptions:** Plain engineering prose written like an experienced developer explaining a real tool to peers.
- **BACKLOG.md:** Clear problem and user-value statements a PO can scan quickly.
