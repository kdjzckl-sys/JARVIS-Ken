---
description: The model capability layer — which model runs which fleet seat, whether those pins are still alive, and the measured evidence behind any change. Stages assignments; never commits one.
---

# /models

Front door to `bin/modellab/`. Read `bin/modellab/README.md` first — it is the constitution and it binds this run.

Argument (optional): `probe` (default) · `bench` · `rank` · `apply` · `feedback` · `why <agent>`

$ARGUMENTS

---

## Before anything

Run the probe and read it before forming an opinion:

```
node bin/modellab/probe.mjs --sync-pins --pins-only
```

A capability argument made without current liveness in front of it is a guess about a model that may not exist. On 2026-08-30 half the fleet was pinned to an id that had been 410 Gone for four days.

## The one thing to say out loud every time

**modellab does not touch the Anthropic lane.** All 13 production loops, the council seats and `goal-runner` are Class A, governed by `routing/policy.json` and the Routing Council. This layer measures the **third-party fleet lane** — the 16 Hermes profiles — and reports findings *into* the council. A bench score from a free lane is never an argument for moving Class A work onto it. Say that before discussing quality-per-dollar, not after.

Second thing, and it is the one that stops wasted work: **a silent seat is not always a broken model.** Check `feedback` before repinning. Four seats show zero ledgered dispatches; a seat nobody calls cannot be fixed by giving it a better model.

Same rule one level up. When the ask is how to point more models or tools at an outcome (content, brand, pipeline), measure that outcome's yield first: count produced, approved, published and measured per stage, and name the first stage where the count collapses. Capability goes only to a stage that is binding. More generation upstream of a collapsed stage just grows the queue (2026-10-08: 338 reels queued, 0 approved, 0 posted).

---

## Modes

### `probe` (default) — is the wiring alive

```
node bin/modellab/probe.mjs --sync-pins --pins-only     # weekly, ~40s, free
node bin/modellab/probe.mjs                             # full sweep incl. candidates, ~6min
```

`--sync-pins` re-reads the real `model:` block out of every Hermes profile first, because `jarvis-voice/config.yaml`'s `agents:` block is an allowlist whose provider/model fields are documentary and have been wrong.

Report: which pins are `ALIVE` / `GONE` / `HANG` / `RATE_LIMITED`, and which seats each dead pin takes down. Name the seats, not just the id — "meta/llama-3.3-70b-instruct is gone" lands differently from "ultron and bmw have no model".

Exit code 3 means at least one pin is dead. Treat that as a P0 on the seats it names.

### `bench` — is the candidate any good

```
node bin/modellab/bench.mjs --pace 5000
./bin/modellab/judge.ps1 -BenchDir runtime/modellab/bench/<stamp>
```

Nine of thirteen tasks are graded deterministically — free, no opinion. Four go to one anonymized Opus call. Do not skip the judge and then rank: the `write`, `reel` and `ui` families come back UNSCORED, and rank.mjs excludes them rather than assuming they passed, which quietly decides the writing seats on secondary evidence.

Free tiers throttle. `--pace 5000` and the built-in 429 backoff exist because the first run of this battery scored a good model at 1/13 by measuring a rate limiter.

### `rank` — who gets which seat

```
node bin/modellab/rank.mjs --stage
```

Weights: correctness 0.70 · reliability 0.20 · latency 0.10 — latency is a tiebreak, except in `classify` where it is a requirement. Two hard gates run first and are not tradeable: a model that **fabricated** on `research.nofab` is barred from `research` and `extract`; a model that **hung** is barred from everything.

Read the leaderboard out loud per family before the proposal. The proposal is the conclusion; the families are the argument.

`--max-share 0.5` caps how many seats one provider may hold. Use it. Uncapped ranking put all 16 seats on Mistral on 2026-08-30 — the same single-point-of-failure that had just broken the intent classifier — and the cap cost 0.022 of total quality across 8 seats to split it 8/8. The script prints what each move costs; quote that number rather than asserting diversity is free.

### `apply` — make it real

```
./bin/modellab/apply.ps1 -Proposal runtime/modellab/bench/<stamp>/proposal.json           # dry run
./bin/modellab/apply.ps1 -Proposal ... -Commit                                            # writes
```

`-Commit` refuses unless the proposal carries `ratified_by_kenneth: true`. **Do not set that flag on Kenneth's behalf.** Present the diff, let him ratify, then run it.

It also refuses any seat that cannot reach a key for the proposed provider, and names the `.env` that needs the line. Hermes falls back to the hermes root `.env`, so a key placed there covers every profile — which is why Mistral is reachable everywhere and Google is not. Backs up every profile and appends to `runtime/modellab/assignments.jsonl` — that append is the join the feedback loop needs.

### `feedback` — did it actually help

```
node bin/modellab/feedback.mjs
```

Joins the assignment ledger to `runtime/agent-usage.log`. Under `--min-n` dispatches it reports `insufficient_data` and means it. Do not talk a thin sample into a verdict — that is the failure `docs/learning-layers-audit.md` was written about.

### `why <agent>` — explain one seat

Read `bin/modellab/fleet.json` for the seat's family and the reason it needs it, then the newest `proposal.json` and `liveness.json`. Answer in this order: what it is pinned to, whether that is alive, what family it is scored on, what the evidence says, and what would change the answer.

---

## Cadence

Liveness rots faster than capability — different clocks.

| | when |
|---|---|
| `probe --pins-only` | weekly, and immediately after any agent goes quiet |
| `probe` (full) | monthly, or on any provider EOL notice |
| `bench` + `judge` | quarterly, or whenever the probe kills a pin |
| `rank` → `apply` | only after a bench, only with Kenneth's ratification |
| `feedback` | a full dispatch cycle after any repin |

## Never

- Never set `ratified_by_kenneth`. The layer stages; Kenneth ratifies.
- Never propose an Anthropic route from a modellab score. That is `/council`.
- Never exclude a candidate on one provider because of a failure recorded on another. A prior incident is provider-specific until re-measured: reproduce it there first, and scope incident notes by provider.
- Never widen `bin/revolver/lib/keys.mjs`'s `ALLOWED_ENV` for modellab's convenience — it is an Ultron P1-3 control. modellab keeps its own narrow list.
- Never re-add a Groq chamber before `GROQ_API_KEY` is rotated. It is known-compromised.
