---
description: Generate today's focus contract. Standalone or as the final step of /morning.
---

# /focus

The daily focus contract. Standalone, or the final step of `/morning`.

## Read

- Today's daily note.
- `areas/cadence.md`.
- Every `areas/*/state.md` (skim — what's due, what's mid-thought).

## Ask, in order, wait for each

1. "What are you genuinely working on today? At most 3 areas." If Kenneth names more than 3, push back: "Three. Which one drops?"
2. **For each ON area:** "One outcome by end of day for <area>. What is it?" Outcome must be specific — push back on "make progress" or "work on."
3. **For each OFF area** (every area folder in `areas/` not named in the ON list): generate a parking statement with a **specific return date**. Phrasing: "<Area> is off until <day, time>."
4. If Kenneth refuses to commit to a return date for an OFF area, refuse to proceed. Say: "Vague parking doesn't close the loop. When does <area> come back?"

## Write

Archive the existing `today.md` to `journal/daily/contracts/YYYY-MM-DD.md` (use the date FROM the existing today.md if available, otherwise today's date — but don't overwrite an existing archive). Then overwrite `today.md` with:

```markdown
# Focus Contract — YYYY-MM-DD

## ON today
- **[Area]** — outcome: [thing]
- **[Area]** — outcome: [thing]
- **[Area]** — outcome: [thing]

## OFF today (and when they come back)
- [Area] → [date/time]
- [Area] → [date/time]
- ...

## The rule
If my brain brings up an OFF item, I open this file, confirm it's parked, and let it go.
```

## Close

One line. Founder-tone send-off pointing at the first block. No motivational language.
