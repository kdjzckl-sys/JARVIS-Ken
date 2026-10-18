# The Operator's Stack: starter folder

The practice folder for the free course from Auctus Systems & Ops. It works with Claude Code, OpenAI Codex CLI and Gemini CLI (or Antigravity CLI).

## Setup

1. Put this folder somewhere you'll find it, such as `Documents/operations`.
2. Open a terminal in it and start your tool: `claude`, `codex`, or `gemini` / `agy`.
3. Run `Follow the instructions in prompts/interview-handbook.md` to fill in `AGENTS.md`.

## Layout

- `AGENTS.md` is the handbook all three tools read. `CLAUDE.md` and `GEMINI.md` each import it with one line.
- `prompts/` holds the saved workflows from the lessons. Run any of them with "Follow the instructions in prompts/<file>".
- `data/sample-*` are fake practice files. Real exports go in `data/private/` (create it), which git ignores.
- `drafts/` is for things a person reviews and sends. Nothing here sends anything.
- `reports/` holds the numbers. `tools/` holds small internal pages.
- `.env.example` shows how to store keys. Copy it to `.env` and never paste keys into the chat.

Newsletter: The Bottleneck, at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com.
