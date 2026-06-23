---
description: Revisit a past decision against what actually happened. Score the call, append a retro — never edit the original.
---

# /decision-retro [slug or topic]

Close the loop on a call. /decide records the decision and the evidence that would flip it; nothing ever checks whether the bet paid. This does. It pulls a past decision, holds the predicted costs and the change-our-mind triggers against reality, scores whether the call was right, and appends a retro. Over time this is how Kenneth learns whether his gut or JARVIS's gut calls better — calibration, not second-guessing.

## Read

- The target `decisions/YYYY-MM-DD-<slug>.md`. If no arg, list the files in `decisions/` (most recent first) with their one-line `## The call` and ask which to retro. Default suggestion: any decision >30 days old that's never been retro'd.
- `compass.md` — the call was judged against the bet; check whether the bet still frames it the same way.
- The relevant `areas/<area>/state.md` and recent daily notes — for what actually happened since.
- Any later `decisions/` files that reference or supersede this one.

## Steps

1. **Restate the original call** in one line, and surface the two predictions it made: the costs/buys it expected, and the `## What would change our mind` triggers. These are the scorecard.
2. **What actually happened.** From area state, daily notes, and Kenneth, reconstruct the outcome since the decision date. Be concrete — what shipped, what stalled, what cost more than expected. If the record is thin, ask Kenneth directly rather than guess.
3. **Did a change-our-mind trigger fire?** Check each trigger against reality. If one fired and the call was never revisited, that's the headline — flag it loud.
4. **Score the call.** `right` / `wrong` / `too early to tell` / `right call, wrong reasons`. One paragraph of plain why. Note whether Kenneth's gut or JARVIS's gut (recorded in the original) called it better — this is the calibration signal worth tracking.
5. **Decide the disposition.** Three options: (a) the call still holds — append the retro and close; (b) the call should flip — write a NEW superseding decision via the /decide shape, linking back, and note the original is now superseded; (c) too early — set a date to retro again.
6. **Append, never edit.** Add a `## Retro YYYY-MM-DD` section to the *bottom* of the original decision file: outcome, did-a-trigger-fire, score, gut-calibration, disposition. If disposition is (b), the superseding call is a brand-new file in `decisions/` — do not alter the original's body.

## Rules

- Never edit the original decision's content. Retros are append-only sections; reversals are new superseding files (CLAUDE.md rule 2). This is the hard line — violating it corrupts the decision log.
- No fabrication. If you can't reconstruct what happened from the files, ask Kenneth. Don't invent an outcome to make the retro feel complete.
- Judge against the compass *as it is now* — but if the compass itself shifted since the decision, say so; a call can be 'wrong now, right then.'
- Don't relitigate values calls. If the original was explicitly a values decision ('nothing would change my mind'), the retro scores execution, not the value.
- This isn't /weekly. Score the decision and its outcome, not the area's overall health.
