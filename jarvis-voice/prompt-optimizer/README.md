# Prompt Optimizer OS

A compression-first prompt engineering agent. Transforms rough wording into short, execution-ready prompts that other AI agents can run accurately with minimal token use.

## How to use

1. Open `prompt-optimizer.md`.
2. Replace `{{USER_ROUGH_PROMPT}}` with your rough idea.
3. Run the file through Claude.
4. Copy the **Optimized Prompt** or **Ultra-Compressed Prompt** from the output.
5. Use that instead of your original prompt.

## When to use which output

- **Optimized Prompt** — full task work, code, PRDs, research, multi-step jobs.
- **Ultra-Compressed Prompt** — quick edits, single-shot answers, repeated calls where token cost matters.

## Files

- `prompt-optimizer.md` — the reusable agent prompt. Paste your rough request inside.
- `examples.md` — before/after examples across 5 task types.
- `templates/` — task-specific scaffolds for coding, business, writing, research, and agent-build tasks.

## Goal

Cut prompt length aggressively (target ~1/10 when possible) without losing intent or required context.
