---
description: Park an area. Close the background tab.
---

# /park [area]

Takes an area name. If no argument, list the subfolders of `areas/` and ask which.

## Ask, one at a time, wait for each answer

1. "What were you about to do next?"
2. "What's worrying you about this right now?"
3. "Anything you almost forgot?"
4. "Any threads you're tracking that aren't tasks yet?"
5. "Anything else still rattling?"

Do not batch the questions. Do not move on until the answer to the current one is given (even if "nothing").

## Archive the existing parked.md

Before overwriting, append the current contents of `areas/<area>/parked.md` (with a timestamp) to `areas/<area>/parked_archive.md`. Create the archive file if it doesn't exist.

## Overwrite `areas/<area>/parked.md`

New content:

```markdown
# Parked: [Area display name]

The last time I stepped away from this, here's what was in my head. Messy is fine. Nobody reads this but me and JARVIS.

Last parked: YYYY-MM-DD HH:MM

## What I was about to do
<answer 1>

## What's worrying me
<answer 2>

## What I almost forgot
<answer 3>

## Threads I'm tracking
<answer 4>

## Notes
<answer 5>
```

## Close

One line. Direct off-switch, in Kenneth's voice. Examples (don't copy verbatim — fit the area and what he just said):

- "Parked. Alt. Ego is off the table until you come back. Go do school."
- "Parked. Auctus is dead to you until Thursday. Train hard."

The off-switch must name the area being parked and what's next. No fluff.
