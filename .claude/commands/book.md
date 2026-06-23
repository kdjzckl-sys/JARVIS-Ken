---
description: Kenny analyzes a position or book — net Greeks, exposures, scenario P&L, concentration, the hedge — on a basket you describe.
---

# /book [position or portfolio description]

You described a position — a single options structure or a whole book. Kenny decomposes the risk: net Greeks, factor and sector exposures, P&L across the scenarios that matter, where the risk concentrates, and what hedges it cleanly. This is desk/buy-side risk muscle, not a stock pitch. If empty, ask once: "What's in the book — legs, sizes, and what are we worried about?"

## Read
1. `areas/personal/kenny/watchlist.md` — for live marks and the macro/curve/basket context the positions sit inside.
2. `JARVIS/wiki/raw/agents/kenny/` — any prior analysis on the same book or names, to carry the thesis forward.

## Steps
1. Dispatch the `kenny` agent in position-analysis mode with the legs/holdings, sizes, and Kenneth's stated concern (direction, vol, a specific event, drawdown).
2. For anything price-, rate-, or vol-sensitive, Kenny pulls live marks and the relevant inputs (spot, IV, the curve) this run, cited with source + date.
3. Kenny decomposes: **Position** (restate the book clean — legs, sizes, net structure) → **Greeks / exposures** (for options: net Δ, Γ, ν, Θ, ρ; for a stock/multi-asset book: net beta, factor and sector tilts, duration if rates are in it) → **Scenario P&L** (a grid across the variables that matter — spot moves, IV shifts, a rate move, the named event — with the P&L in each) → **Concentration** (where the risk actually lives — one name, one factor, one expiry) → **The hedge** (what neutralizes the biggest exposure, the rough ratio/cost, and the residual it leaves) → **What this doesn't capture** (gap risk, liquidity, correlation breakdown, model edges).
4. Name the single biggest risk in the book in one line, and the cheapest way to cut it.

## Rules
- Live-pull marks and IV/curve inputs for anything sensitive. Cite source + date. No stale spot or vol.
- Units everywhere — Δ in shares/$, ν per vol point, Θ per day, P&L in $.
- Scenario grid is non-optional for an options book — show P&L across at least spot and vol, plus any named event.
- This is risk decomposition, not a trade recommendation. Lay out the exposure and the hedge mechanics; whether to put it on is Kenneth's call.
- Don't invent the position. If sizes or legs are ambiguous, state the assumption you're analyzing under, or ask.
- Inline by default. Save only if Kenneth wants the book tracked over time — then it's a kenny wiki save he can /ingest.
