# 19 · A one-page internal tool

**Module 7. Ship one small internal tool** · 12 min · Build: `tools/board.html` · Metric: T

## Cold open
"A single file you open in your browser. There's nothing to host and nothing to pay for monthly. Double-click it, pick your CSV, and you've got a board your team will actually look at."

## Talk track
- The smallest useful internal tool is a page that reads a file you already have and shows it in a way people will open. A pipeline by status, jobs by stage, quotes by week.
- Ours runs entirely in the browser. You pick a CSV, it draws cards in columns, you can filter and export. Nothing gets uploaded anywhere. The last step of the prompt makes the agent prove that by listing every URL in the file. The right answer is none.
- Two things that keep this safe:
  1. It's internal. It never goes on a public website with customer data in it.
  2. It reads a copy. Your CRM stays the source of truth.
- If the team uses it for a month, it earned its place. If not, delete it. You lost an afternoon, not a subscription.

## On screen
1. Run the prompt.
2. Double-click `tools/board.html` and pick `data/sample-quotes.csv`.
3. Show columns by status with dollar totals, type a filter, click Export.
4. Show the agent's "no URLs" check.

| | Claude Code | Codex | Gemini |
|---|---|---|---|
| Build | session, run the prompt | session, run the prompt | session, run the prompt |
| Iterate | "make the cards smaller", "sort by amount" | same | same |

## The prompt
```
Follow the instructions in prompts/internal-board.md
```

## What you should see
A working page on the first or second try. On the quotes sample you get one column per status, each with a dollar total.

## When it goes wrong
- **It adds a library from the internet.** The URL check catches it. Say "no external scripts, inline everything" and run it again.
- **It builds a server or asks you to install something.** The prompt says no. Point at "opens by double-clicking".
- **It looks rough.** Fine. One round of "make it cleaner, bigger text, more spacing" is enough. Don't spend a day on styling an internal page.

## Close
Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Last module: guardrails.
