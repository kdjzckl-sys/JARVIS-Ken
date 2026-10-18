# 05 · AGENTS.md: one handbook for three tools

**Module 2. The handbook** · 10 min · Build: `AGENTS.md` filled in · Metric: none

## Cold open
"Every one of these tools reads a file at the start of every session. Write your rules in it once and you stop repeating yourself. Each of the three tools looks for a different filename, so we're going to make all three read the same one."

## Talk track
- **Codex** reads `AGENTS.md` natively.
- **Claude Code** reads `CLAUDE.md`. Ours has one line, `@AGENTS.md`, which imports the handbook. Recent versions read `AGENTS.md` on their own too, and keeping the import never loads it twice.
- **Gemini CLI** reads `GEMINI.md`. Ours has one line, `@./AGENTS.md`, which does the same.
- So you edit one file: `AGENTS.md`.
- What goes in it: who you are, the hard rules, how you write, where things live, your baselines and your price list.
- What stays out: anything secret, and anything long. It's sent with every request, so every extra line costs you on every call. Keep it under 200 lines.
- The hard rules are already written: nothing gets sent, no invented numbers, real data stays private, keys are never shown, and it asks before deleting anything. Don't delete them. Those five lines are what make the rest of the course safe to run.
- We're not going to type it ourselves. The agent interviews us.

## On screen
1. Open `AGENTS.md`, `CLAUDE.md` and `GEMINI.md` side by side and point at the import lines.
2. Start your tool and run the prompt below.
3. Answer the questions live. Use a made-up business on screen, never your real customers.
4. Approve each section when it shows the lines.

| | Claude Code | Codex | Gemini |
|---|---|---|---|
| Start | `claude` | `codex` | `gemini` or `agy` |
| Run | paste the line below | same | same |

## The prompt
```
Follow the instructions in prompts/interview-handbook.md
```

## What you should see
One question at a time, short. After each section it shows the exact lines and waits for "ok". At the end, a line count.

## When it goes wrong
- **It rewrites the hard rules.** Say "undo that, the hard rules don't change". The prompt forbids it, but check.
- **It asks ten questions at once.** Say "one at a time". If it keeps doing it, the prompt file didn't load: say "read prompts/interview-handbook.md first".
- **Over 200 lines.** Move the price list into its own file and link it from the handbook.

## Close
Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Next: proving each tool actually read it.
