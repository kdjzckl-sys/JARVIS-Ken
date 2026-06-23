---
description: Kenny preps a named earnings print or macro event — consensus, implied move, what it hinges on, scenario-to-tape map.
---

# /earnings [ticker | event + date]

You named a print or a macro event (CPI, FOMC, payrolls, a single name's earnings). Kenny builds the pre-event read: what the Street expects, what the options market has priced, what the number actually hinges on, and how each outcome maps to the tape. This is desk prep — the muscle for trading the event, not a recap after it. If empty, ask once: "Which print, and when?"

## Read
1. `areas/personal/kenny/watchlist.md` — if the name is on the watchlist (GEV, BLK, MRK, LLY, the AI-infra basket), tie the read to the broader basket and curve context already tracked.
2. `JARVIS/wiki/raw/agents/kenny/` — any prior kenny brief on the same name, so the prep carries forward the last thesis instead of starting cold.

## Steps
1. Dispatch the `kenny` agent in event-prep mode with the ticker/event and the date.
2. Kenny pulls live, this run: consensus estimates (EPS/revenue or the macro consensus print), recent revisions, the implied move from at-the-money options (straddle) or rates futures for a macro event, and any fresh headline that reframes the setup. Every figure cited with source + access date.
3. Kenny writes the prep: **Setup** (what prints, when, why it matters now) → **Consensus** (Street number + whisper/revision trend) → **What's priced** (implied move from options or futures; is the market braced or complacent) → **The hinge** (the one or two line items / data points the whole reaction turns on) → **Scenario-to-tape** (beat / in-line / miss → what each does to the name and its basket, with the rough magnitude) → **The sensitivity** (the single variable that would most change the read).
4. End with the one thing to watch in the print/release itself — the line that confirms or breaks the thesis.

## Rules
- Live-pull consensus, revisions, and implied move every run — these go stale by the session. Cite source + date. Never present a stale estimate as current.
- This is a pre-event read, not a buy/sell signal. Frame setups and scenario magnitudes; the position decision is Kenneth's.
- Inline by default. Save to `JARVIS/wiki/raw/agents/kenny/` only if Kenneth wants the thesis tracked across the print (then it's a kenny wiki save he can /ingest).
- If consensus or implied-move data can't be pulled, say so plainly and mark the gap — don't fabricate a number to fill the structure.
- No after-the-fact dressing as foresight. If the print already happened, say so and switch to a post-mortem read instead of pretending it's prep.
