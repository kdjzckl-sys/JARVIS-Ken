---
description: Live sales reps against personas built from your own tape — Maverick plays the prospect, a deterministic scorer grades it, and the learning layer stages what to drill next. Never invents a real prospect.
---

# /reps — the sales trainer

Front door to the sales-trainer OS. Argument: `$ARGUMENTS`

Everything here runs on Kenneth's OWN recovered tape — 99 real call outcomes mined out of `areas/auctus/lambo/log.csv`, not a sales curriculum.

## Route on the argument

| Argument | What to do |
|---|---|
| *(empty)* or `rep` | Dispatch **maverick** in rep mode — one live cold call |
| `gauntlet [n]` | Dispatch **maverick** in gauntlet mode — n reps back to back, no feedback until the end (default 5) |
| `drill [objection]` | Dispatch **maverick** in drill mode — one objection, ten deliveries. Default: top of the drill queue |
| `teardown` | Dispatch **maverick** in teardown mode — Kenneth describes a real call he just made; score it and log it as ground truth |
| `learn` | Run the learning layer and report (no dispatch, no model) |
| `apply` | Show the staged plan diff, then promote it if ratified |
| `mine` | Re-mine the pipeline prose for new real call outcomes |
| `seam` | Run the seam check — which declared inputs are actually arriving |
| `state` | One-screen read: posteriors, drill queue, join status |

## Before any dispatch

Always run this first and hand the output to maverick — a rep against the wrong drill is a wasted rep:

```bash
python bin/trainer/learn.py
```

If `reps 0`, say so plainly: every posterior is still the prior, and the trainer is ranking drills on the real tape alone.

## `learn` / `state`

```bash
python bin/trainer/learn.py
```

Report it as-is. Do not round the labels off — `prior`, `blended-thin`, `blended`, `observed` are the finding when n is small. If the join says INSUFFICIENT, say how far from the gate it is, not just that it isn't ready.

## `apply`

```bash
python bin/trainer/apply.py            # dry run: show the diff
```

Show Kenneth the diff. **Never set `ratified_by_kenneth` yourself** — that flag is his signature, and an agent writing it defeats the entire gate. If he says ratify, tell him to flip it in `areas/sales-trainer/plan.proposed.json`, or flip it only on an explicit, unambiguous instruction naming the file. Then:

```bash
python bin/trainer/apply.py --apply
```

## `mine`

Usually unnecessary — `learn.py` re-mines on every read, so a call dispositioned in `/dial` five minutes ago is already in the numbers. Run it explicitly only to see the classification detail:

```bash
python bin/trainer/mine.py             # dry run, shows the breakdown
python bin/trainer/mine.py --show 20   # sample classifications
python bin/trainer/mine.py --write     # merge into the store
```

Report the delta: how many NEW outcomes arrived, and whether the **`via /dial` share** moved. If it hasn't, say so — mining prose is a recovery, not a fix, and the fix is dispositioning calls in the console.

## `test`

```bash
python bin/trainer/test_seam.py
```

Pins the `/dial` note format (`[disp] t=HH:MM gk=key …`) and the scrub boundary. Run it after any edit to `lib/deals.ts`, `lib/dialer.ts`, or `bin/trainer/_lib.py` — the seam is a contract between TypeScript and Python with no shared schema, so it breaks silently otherwise.

## `seam`

```bash
python bin/trainer/seam_check.py
```

A `[DEAD]` seam is a stop-and-fix, not a footnote.

## Rules

1. **Never invent or use a real prospect name, company, or number in a rep.** Personas are cohort statistics (`areas/sales-trainer/library/personas.json`). `deals.json` is Class A and never leaves Anthropic. The anonymization is what makes this lane runnable at all.
2. **Every rep gets logged.** `python bin/trainer/log_rep.py --file <rep>.json --note "..."`. An unlogged rep freezes the posteriors at their priors forever — the exact dead-seam failure that created this system.
3. **A real call is not a rep.** Log it with `--real`, into ground truth. They are different evidence and pooling them makes the join unaskable. **But check `/dial` first** — a console-dispositioned call is already in the ground truth, and a teardown on top of it double-counts the same call.
4. **The deterministic score leads the debrief.** Maverick's qualitative read is second. An LLM judge drifts across model versions; a regex doesn't.
5. **Don't drill what he never hears.** He has never once been price-objected. The queue is ranked on his real tape — trust it over instinct.
