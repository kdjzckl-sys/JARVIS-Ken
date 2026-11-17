---
agent: kenny
query: markets intelligence pre-close read 2026-11-17
date: 2026-11-17
subject: markets / NVDA earnings binary / AI-infra basket / rates
output_type: other
top_number: VIX 26.18 (+14.3%) — event-vol compression into NVDA Q3 AC
sensitivity_driver: NVDA Q3 data-center revenue guide + Kress first call narrative
data_freshness: 2026-11-17
---

# Markets read — 2026-11-17 pre-close

_As of 14:16 ET._

## Tape

Pure event-vol compression into NVDA's Q3 earnings tonight — the first call with Colette Kress as interim CEO following Jensen Huang's resignation. VIX is +14.3% to 26.18, Dow -1.47%, S&P -1.00%, Russell -1.21%, Nasdaq -0.82%: broad tape-down, not a rotation. The NVDA stock itself is only -1.03% ($154.53) heading in — the index-level damage reflects the basket names correlated to the NVDA guide rather than the stock itself pre-positioning. Separately, new US chip-export restrictions on optical networking equipment rattled AMD, ANET, and VRT; that China-rule headline is compounding the NVDA event-vol overhang. 10Y at 5.11%, 30Y at 5.46%, DXY 103.45 — rates near the ceiling, dollar soft despite risk-off (atypical, worth watching). Dec 9 hike is locked at 100% via ZQ futures. The session is a hold-your-breath setup into the close.

## Moves that matter

- **VIX** 26.18 (+14.3%): Not drift — this is real hedging premium ahead of NVDA's AC call. Last time VIX was at this level was the moratorium-shock week (Nov 5-6). Tells you the street is not confident about tonight's read-through. (Yahoo Finance ^VIX ~14:17 ET)
- **10Y UST** 5.110% / **30Y** 5.460% / **2s10s** +28.0bps (= 5.110% − 4.830%): Curve holding the bear-steepener. 30Y at 5.46% near year's high — cost-of-capital pressure on AI-capex plans is live at every hyperscaler call. (Yahoo Finance ^TNX/^TYX ~14:17 ET; 2Y: TreasuryDirect H.15 Nov 16 close)
- **AMD** $492.02 (−2.43%): China optical-network export restrictions hit it on two fronts — direct exposure to restricted customers + sympathy with networking basket. Also the proxy-trade for "if NVDA misses." (Yahoo Finance ~14:17 ET)
- **MSFT** $506.88 (−2.14%): Largest hyperscaler drag, rate-sensitivity (long-duration capex at 30Y 5.46%) + pre-NVDA supply-chain uncertainty. (Yahoo Finance ~14:17 ET)
- **GEV** $768.20 (+0.61%): Only watchlist name in the green. Power-grid infra decoupling from silicon selloff — contracted-revenue story holds in event-vol environments. (Yahoo Finance ~14:17 ET)
- **LLY** $1,406.37 (−1.77%): Largest watchlist laggard. No stock-specific catalyst — broad pharma down in risk-off, likely month-end position reduction. (Yahoo Finance ~14:17 ET)

## AI-infra basket

Split: AVGO +1.45% and GEV +0.61% are the only clean green names; AMD -2.43%, CEG -2.41%, VST -1.79%, MSFT -2.14% leading damage. China optical restriction news is the acute catalyst — Lumentum and Corning bid on import-ban news, inverse for US-exposed networking names. Nuclear/power (CEG, VST) getting hit by 30Y 5.46%, not fundamentals. NVDA -1.03% heading into its own print is notably contained — market not pre-selling hard, suggesting the bar is low enough or the buy-the-print bid is real. AVGO's strength is the tell: rotating to adjacents rather than exiting AI capex exposure.

## Deals & IPOs

**Anthropic IPO** — most prominent deal noise today. Pre-IPO ticker ANTH.PVT circulating in retail media; Kevin O'Leary quoted bullish. No confirmed S-1 filing date or pricing from public sources as of this read. (Yahoo Finance news ~14:17 ET) No confirmed M&A deals surfaced today.

## The sensitivity

**NVDA Q3 earnings guide (AH tonight, Kress first call):** single detonator. Stock is -18% over the past month on Huang resignation + leadership-vacuum overhang. Clean $100B+ data-center revenue guide + continuity signal from Kress → NVDA +8–12% AH, Nasdaq +1.5–2% tomorrow, basket damage unwinds. In-line or stumbled narrative → NVDA -10%+ AH, Nasdaq -2–3% tomorrow, AMD/ANET/VRT down another 3–5%. **Magnitude on a miss is larger than a beat** — VIX 26 shows asymmetric positioning. Watch: data-center segment revenue line, gross margin guide, and how Kress frames the succession timeline.

---

_Fed-meeting odds — ZQ strip via engine (fomc-engine/engine/cli.py watch --json), quote_date 2026-11-17, all meetings non-stale. Options cross-check: Atlanta Fed SOFR-options tracker, report_date 2026-11-16._

- **Dec 9 2026:** hike 100% / hold 0% / cut 0%; cumulative vs 375–400: higher 100% (SOFR options 97.9%, gap 2.1pp — agreement); modal 400–425
- **Jan 27 2027:** hike 70.5% / hold 29.5% / cut 0%; cumulative: higher 100% (SOFR options 92.3%, gap 7.7pp — agreement); modal 425–450
- **Mar 17 2027:** hike 66.4% / hold 33.6% / cut 0%; cumulative: higher 100% (**SOFR options 86.8%, gap 13.2pp — disagreement >10pp**); modal 450–475
- **Apr 28 2027:** hike 23.6% / hold 76.4% / cut 0%; cumulative: higher 99.6% (**SOFR options 82.7% at Sep-window, gap 17.3pp — disagreement >10pp**); modal 450–475
