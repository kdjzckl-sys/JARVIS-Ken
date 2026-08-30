---
description: The intent layer front door — collect buying signals, rescore the pipeline, explain why a lead ranks where it does, and stage a weight change from measured outcomes. Class C, no model, no keys.
---

# /intent [collect | score | explain <lead-id> | learn | status]

Auctus's own intent data — the Apollo/Clay/Bombora capability, built in-repo from free
sources. Full doctrine and the vendor teardown: `docs/intent-layer.md`. Read it before
changing weights.

Everything here is **deterministic, zero-token, no-LLM, no-key**. Do not route any of it
through a model — regex over a fixed taxonomy is the design, not a shortcut.
The store is **Class A** (named companies, named decision-makers, Auctus's pipeline
position): it never leaves Anthropic and never routes to the revolver.

## Read first

1. `docs/intent-layer.md` — especially §2 (signal tiers) and §5 (what is not wired).
2. `bin/intent/signals.json` — the live weight table and `ratified_by_kenneth`.
3. `areas/auctus/lambo/state.md` — what Kenneth is actually working this week.

## Mode: `collect` (default when no argument)

Run the four collectors in order, then rescore:

```bash
python bin/intent/collect_replies.py --apply
python bin/intent/collect_notes.py   --apply
python bin/intent/collect_news.py    --all --apply
python bin/intent/collect_jobs.py    --all --apply
python bin/intent/score.py
```

`collect_replies.py` runs FIRST and costs nothing — it is offline, deterministic,
idempotent, and reads only `areas/auctus/lambo/log.csv`. It is the only tier-1
collector: everything below it is inference.

The news sweep is ~15 min at 1 req/s with a 7-day cache; scope it with
`--stage contacted` when Kenneth wants a fast pass over what he's actually dialing.
Report the coverage numbers each collector prints — including the misses. A collector
that found nothing is a finding, not a failure to hide.

## Mode: `score`

`python bin/intent/score.py --top 40`. Report the bucket distribution and the top of the
list. **Never tune weights to make the distribution look healthier** — a compressed
distribution means there is little live intent, which is information.

## Mode: `explain <lead-id>`

`python bin/intent/score.py --explain <lead-id>` — the full evidence trail: every
component, its points, age, idf, and the headline or note behind it.

Use this before any call, and use it on the top 10 after every sweep. Free feeds match
loosely; this is where a name collision surfaces. If a component is not a fact about
*that* company, say so and add the guard — see `docs/intent-layer.md` §4 for the EXR miss.

## Mode: `learn`

`python bin/intent/reweight.py` — resolve scored leads against whether they advanced, then
print the lift table.

- The loop **stages, Kenneth ratifies**. Never run `--apply` on your own initiative, and
  never edit `signals.json` weights by hand to "help" it.
- `INSUFFICIENT` on every type is the expected output until outcomes accumulate. Report it
  as correct behaviour, not as a broken loop.
- Only offer `--resolve --propose` when at least one type clears the sample gate.

## Mode: `status`

One screen, no spin:

- signals in the store by source and by `dated` true/false
- how many of the 860 leads score > 0, and the current top-5
- which **tier-1** signals are still receiving nothing (`docs/intent-layer.md` §5)
- `reweight.py` gate status
- whether `ratified_by_kenneth` is still false

Lead with the tier-1 gap. The layer is inference until a first-party source is live, and
`inbound_reply` is one write in a path lambo already owns.

## Hard rules

- **Never write `qual.intent` into `deals.json`.** The ingest path reads a non-zero stored
  intent as "Kenneth qualified this himself" and stops refreshing fit/BANT/notes on that
  deal. The sidecar overlays at read time; a human-set intent always wins.
- **Never widen a collector's matching to raise coverage.** Precision over recall — a
  wrong signal puts the wrong company at the top of the call list.
- **Label the proxy.** `outcome_source: stage-advance` is better than a rubric and weaker
  than a booked call. Say so whenever a number from this layer is quoted.
- Scheduling any collector on a cron is a new outbound-HTTP egress surface from a Class A
  context — **Ultron audits before it lands** (`CLAUDE.md` §6).
