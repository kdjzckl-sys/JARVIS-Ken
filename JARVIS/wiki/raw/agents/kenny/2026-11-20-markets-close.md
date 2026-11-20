---
agent: kenny
query: Markets Intelligence close read 2026-11-20
date: 2026-11-20
subject: US equities, rates, AI-infra basket, Anthropic IPO
output_type: other
top_number: S&P 6,910.39 (−3.70%), Nasdaq 22,617.73 (−5.28%), VIX 35.89 (+26%)
sensitivity_driver: ANT floor vs $85 — sets circular-financing narrative for the next session
data_freshness: 2026-11-20
---

# Markets read — 2026-11-20 close

_As of 16:33 ET._

**Fed-meeting odds** (fallback — fomc-dashboard-sigma.vercel.app/fed, engine snapshot 2026-11-20 03:44 ET):
- **Dec 9, 2026 (SEP):** hike 100% / hold 0% / cut 0% this meeting; cumulative vs 3.75–4.00%: higher 100% (SOFR options 98.1%, Atlanta Fed 2026-11-18). Model: hike 79.2% / hold 20.8% — 20.8pp gap vs futures flagged.
- **Jan 27, 2027:** hike 63.7% / hold 36.3% / cut 0% this meeting; cumulative higher 100% (SOFR options 81.8%)
- **Mar 17, 2027:** hike 62.0% / hold 38.0% / cut 0% this meeting
- **Apr 28, 2027:** hike 20.0% / hold 80.0% / cut 0% this meeting

---

## Tape

Two-day AI-stack liquidation went full cascade into the close. The Anthropic IPO (ANT, $87.95 −9.49%) has anchored a live public comps reference at ~$88B — investors can now stress-test circular-financing math against a verifiable number, and the read-through for NVDA's $3T market cap and hyperscaler capex justification is brutal. Nasdaq closed −5.28% (22,617), S&P −3.70% (6,910.39), VIX spiked to 35.89 (+26%). The selloff was global: Nikkei −5.1%, KOSPI −5.2%, DAX −2.6%. The tell today: 10Y yields FELL 14bps to 4.91% — money fled equities into Treasuries even with Dec hike at 100%. Gold cracked −4.43% to $3,522, silver −7.97% — that's forced liquidation/margin calls, not safe-haven rotation. Energy is the lone green sector: WTI +1.6% to $83.77, Brent reclaiming $90.03 (+0.7%).

## Moves that matter

- **NVDA 128.03 (−12.30%)**: The core of the loop. ANT's $88B public price makes Anthropic's annual compute bill (largely NVDA) a live input to the circular-financing model. If foundation model revenue doesn't scale to justify that spend, NVDA's revenue justification collapses iteratively. Jensen CEO overhang adds idiosyncratic drag.
- **MU 600.83 (−12.98%) / AVGO 307.50 (−11.29%) / DELL 281.01 (−10.09%) / SNDK 80.33 (−14.90%)**: Uniform silicon + storage selloff — not idiosyncratic, macro repricing of the full AI-infrastructure buildout. Technology sector −7.15%.
- **ANT 87.95 (−9.49%)**: Day-2 fade after +14.5% debut. IPO hangover on its face, but it's doing narrative work: the valuation anchor is now set, and the circular-financing concern the market had been pricing on rumor is now a live comps number.
- **10Y 4.912% (−14bps) / 30Y 5.30% (−10bps)** (Yahoo Finance, closed): Bull-steepening into risk-off. 5Y at 4.70% (−17bps), 13W at 4.12% (−3bps). 2Y yield not directly quoted this run — ZT futures up +0.24% suggests 2Y also rallied. 2s10s not computable from live data this run; prior read (Nov 19) had 10Y near 5.00%, today 4.91%.
- **Gold $3,522 (−4.43%) / Copper $5.46 (−3.04%)**: Both metals down on a fear day = portfolio deleveraging, not safe-haven. Copper's move aligns with risk-off global growth concern.
- **WTI $83.77 (+1.63%) / Brent $90.03 (+0.66%)**: Energy the lone sector green. Brent crossing $90 reloads the inflation fuse for the next CPI print — complicates any argument for a "one-and-done" December hike path.

## AI-infra basket

Silicon destroyed: NVDA −12.3%, MU −13%, AVGO −11.3%, IREN −16.7%, INTC −6.4%. Technology sector −7.15%, Industrials −4.21%. Power/grid (Utilities +1.07%, Energy +1.53%) decoupled. GEV, VST, CEG not directly quoted this run but sector data suggests power held vs. silicon. The Anthropic IPO has introduced a public comps anchor for every private AI infra company. With ANT at $88B and margin pressure visible in the S-1, the "AI valuations only go up" narrative has a verifiable hole in it.

## Deals & IPOs

**Anthropic (ANT) Day 2** — +14.5% debut yesterday → −9.49% today. Technically normal IPO hangover; narratively it's the two-day cascade trigger. No other M&A material sourced live this run. UMich final Nov sentiment: 51.5 (prior 51.0) — weak, roughly in line.

## The sensitivity

The ANT floor. If ANT holds above $85, this is an orderly correction and tomorrow's bid is buyable. If ANT breaks $80, circular-financing becomes acute: NVDA loses its revenue-justification backstop, the Dec 9 hike (100% priced) re-prices from "headwind" to "catalyst" for a rates+valuation double-tap, and S&P adds another −2–3%. Mechanical tell: 10Y re-testing 5.00% from today's 4.91%. Dec 9 (SEP, 19 days): 100% CME / 97.2% SOFR options / 79.2% model — 20.8pp model–futures gap means model still sees residual hold probability the market isn't pricing.

## Sources

Accessed 2026-11-20.

1. **Yahoo Finance markets.** finance.yahoo.com/markets/ — indices, sector moves, notable movers, commodities. Access time: ~16:33 ET.
2. **Yahoo Finance bonds.** finance.yahoo.com/bonds/ — Treasury yields. Access time: ~16:33 ET. 2Y not directly quoted.
3. **FOMC fallback dashboard.** fomc-dashboard-sigma.vercel.app/fed — engine snapshot 2026-11-20 03:44 ET. Primary FOMC engine (python cli.py watch --json) timed out this run.
4. **Atlanta Fed SOFR options.** Quoted via FOMC dashboard, report_date 2026-11-18.
