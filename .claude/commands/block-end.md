---
description: Close out a work block. Compare to intent. Chain to /park if something is mid-thought.
---

# /block-end

Read the most recent `### HH:MM — [block-name]` entry in today's daily note (`journal/daily/YYYY-MM-DD.md`). If it already has block-end fields filled in, look for the next-most-recent one without them. If there is no open block, say so and stop.

## Ask

1. "Did you hit the outcome? y/n/partial."
2. If `n` or `partial`: "What happened? One sentence."
3. "Anything mid-thought to park?"

## Append to the block entry

```markdown
- Hit: y | n | partial
- What happened: <sentence, if applicable>
- Mid-thought: <sentence, if applicable>
```

## Chain

If the answer to question 3 is yes, infer the area (from the block name and `areas/cadence.md`) and run `/park <area>`. Don't ask Kenneth to retype the area.

## Tone

Short. This is a debrief, not therapy. If `n` or `partial` keeps happening on the same block name across days, mention it once — drift signal.

## Verify before completion

After appending the close-out lines, re-read the block entry in the daily note and confirm the three fields (Hit / What happened / Mid-thought) are actually present. If the file write didn't take, surface the error — don't claim the block was closed when it wasn't.
