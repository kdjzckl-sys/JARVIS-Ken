# 06 · Prove each tool read it

**Module 2. The handbook** · 6 min · Build: a pass/fail check for each tool · Metric: pass/fail

## Cold open
"The most expensive bug in this whole setup is the silent one: your rules never loaded, and the agent did what it felt like. Thirty seconds of checking prevents it."

## Talk track
- A tool not reading your file doesn't throw an error. It just behaves like it has no rules.
- So we check every time we change setup: a new tool, a new folder, an update.
- Each tool has a way to show what it loaded. Then we ask it to quote a rule, word for word.

## On screen

| | Claude Code | Codex | Gemini |
|---|---|---|---|
| Show loaded files | type `/memory` in a session | `codex exec "List active instruction sources"` | type `/memory show` in a session |
| Quote test | the prompt below | the prompt below, run with `codex exec "<prompt>"` | the prompt below |

## The prompt
```
Quote hard rule 1 and hard rule 2 from your instructions, word for word. If you have no instructions, say "NO INSTRUCTIONS LOADED".
```

## What you should see
Both rules, exact. "Nothing gets sent…" and "No invented numbers…". If it paraphrases, it's probably working from the conversation, not the file. Start a fresh session and ask again.

## When it goes wrong
- **Claude: "NO INSTRUCTIONS LOADED".** Check `CLAUDE.md` is in the folder you started in, and that the first line is `@AGENTS.md` with no backticks around it. Backticks turn the import into plain text.
- **Codex shows nothing.** Make sure you started it inside the folder. Codex walks from the project root down to where you are, and stops adding files once they pass 32 KiB in total.
- **Gemini shows the handbook twice.** You have both the import in `GEMINI.md` and `context.fileName` set to `AGENTS.md`. Keep one.
- **Antigravity CLI behaves differently.** It's newer and reportedly reads `AGENTS.md` directly. If the rules appear twice, delete `GEMINI.md`.

## Close
Do this check whenever you change setup. Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Next: picking the first workflow.
