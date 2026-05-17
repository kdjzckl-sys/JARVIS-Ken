---
description: End-of-day close-out. Park open loops, update area state, archive, draft tomorrow's top 3.
---

# /wrap

Close the day. No theater.

## Read

- Today's daily note: `journal/daily/YYYY-MM-DD.md`.
- `inbox.md`.
- For each area that was ON today (named in the focus contract or referenced in the daily log), read `areas/<area>/state.md`.

## Steps

1. **Per ON area, ask:** "Anything still mid-thought on <area>? Park it?" If yes, run `/park <area>` for that area. One area at a time.
2. **Update `areas/<area>/state.md`** for any area whose state changed today. Append to `## Recent context`; update `## Current state` if material; add to `## Open threads` if new ones surfaced.
3. **Decisions made today** — for each, append a new file `decisions/YYYY-MM-DD-slug.md`. Never edit an existing decision.
4. **Block close-outs** — for any `### [time] — [block-name]` entry in today's note without an end-of-block log, run `/block-end` for it automatically.
5. **Compass-serve question** — ask: "Did today serve the compass? y/n/partial." Log the answer under `## Compass-serve` in today's daily note. If partial or no, one sentence on why.
6. **Memory append** — if anything happened today that's worth long-term recall (a decision rationale, an incident, a new constraint, a person), append a 5-line summary to `memory.md` under a dated heading. Skip if nothing qualifies.
7. **Tomorrow's draft top 3** — draft three candidate items for tomorrow's top 3 based on what carried, what's due, and what the compass demands. Save as a `## Tomorrow (draft)` section at the bottom of today's daily note. `/morning` reads this.

## Closing line

One sentence. Direct. Tomorrow's pivot or the one thing to protect overnight. No pep talk.

## Verify before completion

Before declaring `/wrap` done, confirm every step actually ran:

- Did the daily note get the `## Tomorrow (draft)` section? Read it back to verify.
- Did each ON area's state.md actually get an update (or get explicitly noted as no-change)?
- For every decision made today, does `decisions/YYYY-MM-DD-<slug>.md` now exist? List them by path.
- For every block in today's note, is the close-out section present?

If any verification step fails, report what's missing and don't claim `/wrap` is complete. Anti-fabrication: don't say "logged" if the file didn't actually change.
