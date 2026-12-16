---
name: humanizer
description: >-
  Mandatory writing-quality skill (inspired by blader/humanizer) that removes
  recognizable AI writing clichés and robotic phrasing from all user-facing
  text: READMEs (EN/PT-BR), BACKLOG.md, frontend UI copy, CLI/terminal output,
  API messages, and PR descriptions.
---

# Humanizer — Natural, Professional User-Facing Writing

Apply this skill to **all human-facing text** before Stage 05, Stage 06, or Stage 07 delivery. Never alter code blocks, identifiers, numbers, JSON keys, or link targets.

## AI Patterns to Detect and Eliminate
1. **Contrastive clichés:** "Not just X, but Y", "It's not about X; it's about Y", "More than just a tool".
2. **Faux-deep openers & transitions:** "In today's fast-paced world", "At its core", "Ultimately", "Delve into", "Let's dive in", "Unlock the power of", "Revolutionize", "Seamless", "Robust", "Cutting-edge", "Game-changer", "Leverage", "Elevate", "Empower".
3. **Inflated / dramatic closers:** Grandiose one-line mic-drop summaries at the end of sections.
4. **Robotic rule-of-three padding:** Forced triplets of vague adjectives ("fast, scalable, and intuitive").
5. **Over-hedging & filler:** "It is worth noting that", "Additionally, it is important to remember", "Serves as a testament to".
6. **Excessive emoji or bolding spam:** Keep formatting clean and purposeful.

## Rewrite Rules
1. **Be direct and concrete:** State what the feature, error, or button actually does in plain words.
2. **Use active voice and specific verbs:** Say "Saves keys locally with AES-256" instead of "Empowers users with robust, seamless encryption capabilities".
3. **Match the medium:**
   - **UI / Buttons / Empty states:** Short, scannable, action-oriented.
   - **CLI / Terminal / API errors:** Clear cause + concrete next step ("Database connection failed. Run `docker compose up db` and retry.").
   - **README (EN & PT-BR) / PR descriptions:** Crisp engineering prose written as a capable human developer/PO.
   - **BACKLOG.md:** Clear problem/value statements a PO can scan and prioritize quickly.
4. **Preserve accuracy:** Keep all technical facts, file paths, commands, and markdown links untouched.
