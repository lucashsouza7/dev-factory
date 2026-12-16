---
name: ollama-model-advisor
description: >-
  Detects host hardware specs (RAM, CPU/GPU, and safe OS + Docker memory
  headroom), checks locally installed Ollama models against newer releases, and
  recommends the best balanced model update for the machine.
---

# Ollama Local-Model Advisor

Use this skill during **Stage 02 (Readiness Audit)** whenever a project uses Ollama or local LLMs, or anytime the user asks which local model fits their machine best.

## Procedure
1. **Run the Advisor Script:**
   ```bash
   python3 ~/.gemini/config/plugins/dev-factory/scripts/ollama_model_advisor.py
   ```
   Useful flags:
   - `--use-case general|coding|reasoning|all` (default: `general`)
   - `--docker-reserve-gb <GB>` or `--no-docker` (adjusts container memory headroom)
   - `--os-reserve-gb <GB>` (adjusts OS memory headroom)
   - `--offline` (skip live `ollama.com/library` check)
   - `--json` (structured output for sprint artifacts)
2. **Verify Headroom Before Recommending:**
   - Never recommend a model whose estimated runtime memory (`weights * 1.25`) exceeds the safe budget after OS and Docker reserves.
   - If an installed model (such as `qwen3:14b`) already matches the best balanced candidate, confirm it is optimal instead of forcing an unnecessary download.
   - If a better balanced upgrade fits safely, show the exact `ollama pull <model>` command and let the user decide whether to pull it.
3. **Record in Stage 02 (if inside a sprint):**
   - Document the selected local model and memory headroom assumptions in `docs/sprints/sprint-XX/02_CONTRACT_AND_SECURITY.md`.
