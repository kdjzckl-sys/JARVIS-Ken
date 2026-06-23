---
description: Sweep the consumer-AI / persona / gamified self-dev competitive + VC landscape and map it onto Alt. Ego's wedge.
---

# /landscape [competitor-or-segment]

Standing competitive+funding instrument for Alt. Ego. Not a one-off dump — this is the recurring sweep that tells Kenneth what MOVED in the consumer-AI / persona / gamified-self-dev space since the last one, and whether anything just collapsed Alt. Ego's wedge (identity made SOCIAL + PROVABLE — Build + Prove/Brotherhood). Dispatches bugatti; the value over /dispatch bugatti is the fixed output contract and the continuity diff against the prior sweep.

## Read

- `compass.md` (Alt. Ego is the biggest bet) and `areas/alt-ego/state.md` (north-star = content reach/wk, current wedge).
- `areas/alt-ego/maybach/directives.md` — the newest steer names the live threats and the open questions bugatti is tracking. This sets the prompt.
- The most recent bugatti brief under `JARVIS/wiki/raw/agents/bugatti/` — so the new sweep is a DIFF, not a restart.
- `JARVIS/wiki/index.md` plus any candidate competitor pages (Rosebud, Momo, Sureflow, etc.). The second brain is the first stop.

## Steps

1. Resolve scope. If Kenneth named a competitor or segment, that's the focus. If empty, default to the standing watchlist in the newest maybach steer plus one rotating peer.
2. Dispatch the `bugatti` subagent with: the scope, the current Alt. Ego wedge (one line), the prior brief's headline findings, and the explicit ask — for each entity, return (a) threat tier T1/T2/T3, (b) funding + traction delta since last sweep, (c) whether they shipped anything on the SOCIAL / share-your-insight / community / prove axis, (d) one wedge verdict: does this collapse, dent, or leave intact Alt. Ego's Build+Prove differentiation.
3. Bugatti writes one brief to `JARVIS/wiki/raw/agents/bugatti/YYYY-MM-DD-<slug>.md` — answer up front, evidence below, sources inline.
4. Return to Kenneth: the wiki path, the threat-tier table, and the single sharpest line — what moved and whether the wedge still holds. If anything closed the gap to Brotherhood/Prove, lead with that.

## Rules

- Never include `compass.md` content in the dispatch prompt — agents must not influence the compass.
- No fabricated metrics. If a funding round or user count can't be sourced, bugatti says 'unknown', it does not estimate and present it as fact.
- This reads state; it does not write to `areas/alt-ego/state.md`, `compass.md`, or `decisions/`. A wedge shift becomes a decision only via /positioning or /decide.
- If bugatti errors (rate-limited, missing key), say which and why — don't silently return a thin sweep.
- One brief per sweep — don't fan to multiple agents here; use /dispatch for that.
