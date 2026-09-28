---
description: Weekly Auctus pipeline rollup via Rolls — funnel deltas, conversion math, the binding constraint, and where to point outbound next.
---

# /pipeline-rollup

The weekly Auctus read, done by Rolls as chief of staff. Not a metrics dump — a one-screen answer to: are we tracking to the ramp target (qualified calls/wk), what's the binding constraint this week, and where should outbound point next. Built on Lambo's funnel plus the week's BMW/Dyno/Cruise activity, judged against the ramp milestones.

## Read

1. `compass.md` then `memory.md` then today's daily note.
2. `areas/auctus/state.md` — the north-star (qualified calls/wk) and the dated ramp milestones (1/day mid-July → 10 → 15 by mid-Oct). This is the yardstick.
3. `areas/auctus/lambo/board.md` — funnel counts, conversion rates, open deals, this-week-vs-last.
4. The week's agent activity — `areas/auctus/bmw/state.md`, `dyno/state.md`, `cruise/*-sequences.md` — for outbound volume and what's staged.

## Steps

1. Dispatch the `rolls` subagent with the booking target, the ramp milestones, and this week's funnel + activity as inputs.
2. Rolls computes the week's deltas: new sourced, contacted, replied, meetings, proposals; reply rate, meeting rate, close rate; pipeline value. Compare against last week and against where the ramp says Kenneth should be.
3. Rolls names the single binding constraint — reply volume, sourcing pace, downstream conversion, or follow-up discipline — backed by the numbers, not a guess.
   - Diagnose at the last stage that moved. Before naming the constraint, reconstruct the timeline of every deal that reached meeting or later and compute stage-to-stage dwell. A high-conversion stage with long dwell outranks a wide, low-conversion top of funnel.
4. Rolls gives one concrete recommendation: where to point next week's outbound (which cohort, which channel, what to fix), tied to the constraint.
5. Return a one-screen rollup: on/off track vs ramp, the funnel deltas, the binding constraint, the one recommendation. Note any deal crossing the stale threshold.

## Rules

- Lead with on-track / off-track vs the ramp milestone, not with vanity volume. The booking target is the only score that counts.
- Use the real numbers from the board. Single-data-point rates (e.g. 100% off one meeting) get flagged as not-yet-significant, not celebrated.
- One binding constraint and one recommendation — don't hedge across five. Chief of staff makes a call.
- Don't edit `compass.md` or any decision retroactively — if the rollup implies a strategy change, surface it for /decide, don't enact it.
- No fabricated numbers. If a stage count is missing or a value is unset, say so — leave it blank, don't estimate.
- This is Auctus-pipeline-only. Whole-life review is /weekly; don't duplicate it.
