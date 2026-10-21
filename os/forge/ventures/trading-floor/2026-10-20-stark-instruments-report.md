# Trading Floor: instruments + products, stark build report

- **Brief:** os/forge/ventures/trading-floor/2026-10-20-instruments-products-brief.md
- **Repo:** C:/Users/lionelke/Downloads/trading-floor, branch `deploy/vercel-public`, base f39bef2
- **Started:** 2026-10-20 16:24 ET. Free RAM at start: 1,273 MB.
- Written incrementally, one section per part. Nothing pushed, deployed, or sent to Vercel.

## Part 0: what was read, and the plan

Read: data/instruments.json, scripts/fetch-bars.mjs, lib/engine/market-request.ts, app/api/market/route.ts,
lib/engine/engine.ts (constructor, step loop, auction, risk, snapshot), lib/engine/metrics.ts (P&L, fees),
lib/engine/auction.ts, lib/engine/feed.ts, lib/engine/quote.ts (freshness), lib/engine/player.ts (unlock gates),
app/page.tsx (setup screen and picker), components/PMDesk.tsx and MMDesk.tsx (sizing).

What the engine assumes today, and what each new class needs:

- Every P&L figure is `ticks * tick`, i.e. dollars per share. Futures need `ticks * tick * multiplier`.
- Fees are a per-share maker-taker schedule (+$0.0030 rebate / -$0.0030 take). That is an equity-venue fact.
- Every session runs a DMM backstop and a Nasdaq-style closing cross. Both are equity-venue facts.
- Prices display at 2 dp everywhere (`px`), and the calibration script rounds closes to 2 dp. That breaks
  ZN (1/64 tick) and every FX pair.
- Lot size and arrival rates derive from median daily volume.
- Free-play limits and desk sizes are in shares (5,000 sh position default; 100 to 20,000 sh orders).

**Decision on FX (dropped this pass, with evidence).** Probed Yahoo on 2026-10-20 16:25 ET, 1y daily bars:

| Symbol | HTTP | Bars | Median daily volume | Days with non-zero volume |
|---|---|---|---|---|
| EURUSD=X | 200 | 261 | 0 | 0 |
| USDJPY=X | 200 | 261 | 0 | 0 |
| GBPUSD=X | 200 | 261 | 0 | 0 |

Spot FX is OTC, so there's no consolidated volume, and this source reports zero on every day. The engine
gets its lot size and flow arrival rates from median daily volume, so any FX number would be invented,
which is the "fake volume" the brief rules out. FX is also a dealer market with no exchange auction.
The pip-precision fix could be built, but the volume can't be made honest on this engine. So FX is left
out. The honest route, if Kenneth wants FX, is CME FX futures (6E=F, 6J=F, 6B=F): real volume, real
ticks, and they'd fit the futures machinery built here. That's an open item, not built.

For comparison, futures do carry real volume on the same source: ES=F median 1,467,275 contracts a day
(251 of 252 days non-zero), ZN=F 1,713,159.

**Futures intraday finding.** ES=F at `range=1d&interval=1m` returned 969 bars from 00:09 ET to 16:16 ET,
with `currentTradingPeriod.regular` spanning the whole day. So the venue reports "open" nearly around the
clock, and a replay would compress a 16-hour Globex day into the sim's session. Plan: futures run on the
same 09:30 to 16:00 ET window the equity sim models (that's the U-shape and the session clock), replay
uses only the 09:30 to 16:00 ET slice of the bars, and Live is off for futures this pass (labelled in the
UI), because a live futures tape doesn't line up with an equity-window session.

Parts: 1 calibration · 2 engine venue rules and contract math · 3 request gate and cache cap (security
surface) · 4 UI (grouped picker, Desks pointer, data-source line, units) · 5 full verification.

### Part 0 addendum: futures are dropped too (decided before writing code)

Read the flow model (lib/engine/agents.ts, rng.ts) before touching futures. Futures fail the brief's own
"no sensible volume" test on this engine, for two reasons:

1. **Trade arrival rate.** `arrivalsPerSecond = ADV / (6.5 h) / 180`. The 180 is the engine's implied
   average trade size in *shares*, which is an equity constant. Futures trade a few contracts at a time,
   and Yahoo has no trade counts. Run through the formula as it stands, every contract lands on the
   0.5/s floor: ES=F works out to 1,467,275 / 23,400 / 180 = 0.35/s, then floored to 0.5. All five
   contracts would get the same floor, so the output would come from the knob, not from their volume.
   Two web searches turned up no published per-contract average trade size to replace the 180. CME
   trade-level data (CME DataMine or a vendor such as Databento) is where it would come from. Leads only:
   https://quantitativebrokers.com/whitepapers/2022-02b (gated), https://econpapers.repec.org/paper/cfrcefirw/w0229.htm
2. **Equity market structure is baked into the agents.** `VENUE_SHARE = 0.22` (the sim's venue as one
   lit exchange in a fragmented US equity market), retail internalization (marketable retail flow that
   never reaches the book), per-share maker-taker fees, a DMM backstop and a Nasdaq closing cross. CME
   futures run on a single venue, with no internalization, per-contract fees, no DMM and a VWAP
   settlement instead of a cross. The DMM and the cross are easy to switch off. Venue share and
   internalization feed the arrival intensities directly, so they'd need re-deriving, not just a flag.

Building tick sizes, multipliers and 32nds formatting on top of a tape whose activity is a floor value
would look like ES and not trade like ES. So futures are left out this pass, and so is the multiplier
plumbing, because with no futures there's nothing for it to multiply (not shipping unused code).

**Path to honest futures** (open item): (a) a sourced average trade size per contract from CME
trade-level data; (b) `venueShare` and `internalization` per asset class in AgentContext (futures: 1.0
and 0); (c) futures venue rules (no DMM, no cross, per-contract fees, multiplier in every P&L call
site, 32nds display for ZN); (d) a real futures tape benchmark for scripts/validate-realism.ts, since
data/benchmark.json is an equity tape. Futures would be roughly a one-day build after (a).

**What ships this pass:** stocks 6 → 19 and an ETF class of 7 (SPY moves from "stock" to ETF, which is
what it is). The ETFs bring the asset-class exposures Kenneth asked for: rates (TLT), credit (HYG),
gold (GLD), small caps (IWM), Nasdaq (QQQ) and a sector fund (XLF). All of them are exchange-listed and
trade on the equity-venue rules the engine models, so they're honest on this engine as it stands.
