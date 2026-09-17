# Decision: chairman is acting chief of staff for Career OS and Self OS

Date: 2026-09-17
**Status:** active
Scope: the CoS seats on `os/career` and `os/self` only. Says nothing about rolls (Auctus) or maybach (Alt. Ego), and creates no new authority — chairman's existing constraints bind unchanged.

---

## The call

**chairman covers Career and Self as acting chief of staff, inside the existing daily 05:00 run.** No new agent, no new scheduled task, no new spend line.

Acting is deliberately thinner than a real CoS. chairman reads and surfaces; he does not write a rolls-grade weekly rollup for either OS, does not edit their queues, and does not gain any authority he did not already have. The work is two new sections in the daily executive brief (`Career`, `Self`) plus a `Fleet health` section, specified in `bin/agents/prompts/chairman-daily.md` step 3b and `.claude/agents/chairman.md`.

## Why

The OS layer was declared 2026-09-16 and reported both seats vacant, which was correct and honest. What the first `os/health.py` pass added on 2026-09-17 is the part that made it urgent:

- **Career is the largest consumer in the fleet.** 693 runs and 59% of imputed 30-day spend — more than Auctus and Alt. Ego combined — with hunter, extro, pirate, kenny and belfort all reporting to nobody. Nothing in the repo read those lanes together. A domain can be over-resourced and unsteered at the same time, and this one was.
- **Self is the opposite failure and the worse one.** 40 runs, 1% of spend, **zero loops**. It runs entirely on Kenneth remembering. Its north star is the compass's own non-negotiables, and the compass names the failure mode by name: the founder who looks successful and is fried by October. It is the only number in the fleet that cannot be made up later.
- **chairman is already the layer above the chiefs and already runs daily.** Covering these two costs one extra Class C script call (`os/health.py`, no model, no key) and a longer brief. Standing up two new CoS agents would cost two more daily dispatches against the $30/day lane pool to steer a combined 733 runs — most of which are already steered by their own crons.

## What we are accepting

**Cover is not a hire, and cover can quietly become the permanent answer.** The specific risk is that putting a name in the `chief_of_staff` field retires a finding that is still open: the registry stops printing the vacancy, the seat looks filled, and nobody revisits it.

That is mitigated structurally rather than by intention. `chief_of_staff_acting: true` is a distinct field; `os/registry.py` prints acting seats with a `*` in their own **CoS ACTING (*) — covered, not filled** block, separate from the filled seats, and the block says in its own output that it stays a finding until the seat is filled or the metric is measured. A finding that closes itself the moment someone fills in a field is not a finding.

**The second thing accepted:** Self gets a reader, not a loop. A daily read of the last 7 daily notes tells you a non-negotiable is slipping; it does not do anything about it. If Kenneth stops writing daily notes, this cover reads as "no data" and is worth close to nothing. That is a real gap and it is knowingly left open.

## Kill condition

Both seats exist to make a metric readable. The kill condition is that the metric is still unreadable.

**Kill condition:** on the check date, either OS's north star is still not a number anyone can read out of the brief — Career's `live recruiting conversations per week`, or Self's `non-negotiables held per week`. If chairman has been writing the sections for two months and neither produces a number, acting cover was the wrong fix and that OS needs a real CoS (Career) or a loop (Self), not a reader.

Scoring it early is legitimate in one direction only: if either number is live and moving before the date, that half settles GREEN and does not need to wait.

**Kill check:** 2026-11-17

## What would change this sooner

Self standing up its first loop — at that point it has autonomous work to steer and the acting seat is underpowered by definition. Or Career's spend share falling below Auctus's while its conversation count stays flat, which would mean the lanes were quietly throttled rather than steered.

## What this does not do

- It does not create a sixth OS, and it does not move any path. Hybrid migration (`os/README.md`) still holds: nothing existing moved.
- It does not let chairman write kernel state. `compass.md`, `memory.md` and `decisions/` remain off-limits to him, per CLAUDE.md §3 rules 2 and 5 — this decision was appended by JARVIS, not by chairman.
- It does not change any route, class or model pin. Every Class A boundary stands.
