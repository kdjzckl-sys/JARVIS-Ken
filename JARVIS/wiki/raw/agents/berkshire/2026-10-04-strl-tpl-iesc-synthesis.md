---
agent: berkshire (synthesis by JARVIS)
date: 2026-10-04
tickers: [STRL, TPL, IESC]
lanes_covered: "3,4"
status: watchlist — no positions
---

# STRL / TPL / IESC: three great businesses, none at a buy price

This page summarizes about 2.5 hours of parallel diligence: 4–5 berkshire rounds per name, an independent primary-source fact-check of each brief, and a model-correction pass. All three names have the same answer. Each is a top-tier business, each trades at roughly 1.8–2.7x a disciplined buy price, and none is actionable today. Kenneth decides every position; nothing here is a trade.

## What this could not resolve

- **The hurdle rate is Kenneth's call.** Every buy price below uses one framework: a 10% absolute hurdle plus about an 8% margin of safety, roughly equal to fair value at 11.3%. Changing the hurdle by ±1 point moves the buy prices by about 8–12%.
- **STRL's prior-period estimate revisions** are 6.8% of revenue, against 0–1% at peers. The auditor, cash conversion and SEC history are all clean. Even so, a large part of current operating income is peak-cycle release of bid contingencies, and how fast that fades is unknowable until Q3/Q4 prints.
- **IESC's data-center revenue share** isn't disclosed; the estimate is 30–70%. The capacity glut in IESC's enclosure business is an industry-channel question that filings can't answer.
- **TPL's inventory life.** The company stopped publishing it after Feb 2023. The working estimate of about 10 years rests on 2022 disclosures plus operator snippets.

## Side by side

| | STRL | IESC | TPL |
|---|---|---|---|
| Price (10/2/26) | $533.42 | $339.34 | $340.19 |
| Probability-weighted fair value at 10% | $315 | ~$199 (DCF $171 / multiple $226) | $136 |
| Buy price (common framework) | starter ≤$300, full ≤$250 | ≤$175 ($165–175) | ≤$125; Lane-4 hold-forever ≤$150 |
| Price ÷ buy price | 1.8x | 1.9x | 2.7x |
| ROIC / margin | ~38% ROIC | ~47% ROIC | 82–88% EBITDA margin, zero debt |
| Core risk | revisions fading back to normal; $803M of customer prepayments reversing | enclosure capacity competing away a 24% margin; Tontine shelf overhang | price assumes a repeat of its best decade; Horizon now a seller |
| Next catalyst | Q3-26, early Nov | Q4 FY26 + 10-K, late Nov | Q3 10-Q on 11/04; redomestication vote on 11/05 |
| Fact-check | 14/16 confirmed, 2 minor corrections | all load-bearing numbers held, 3 minor corrections plus a model fix | 17/17 confirmed |

## Portfolio view

- **STRL and IESC are one bet.** Their daily returns correlate at 0.62, and each moves about 2.5x the PAVE infrastructure ETF. A 50/50 mix only cuts volatility from about 90% to 75%. If both are ever owned, size them as one position.
- **If only one data-center contractor: STRL.** It is less overvalued on a like-for-like DCF and its margins fade more slowly, because crews are scarcer than factory space. It also has no controlling holder who can sell a large block on short notice. The pick flips to IESC at ≤$175 if STRL's Q3 shows revisions below 3% of revenue or a break in site margins.
- **TPL is the diversifier and the most expensive.** Its risk factors are oil price, Permian drilling and water, not hyperscaler capex. The ≤$125 buy price has been available only in 2020-type crises: 6 of 119 months since 2017. Waiting costs little, because buying at $340 implies about a 3% expected return, below the 5.24% 10-year Treasury.

## Alerts worth setting

- STRL: $340 (staging) and $300 / $250
- IESC: $175
- TPL: $200 (deep-work trigger), $150 (Lane-4), $125
- A Tontine underwritten secondary on IESC would likely print a 6–15% drawdown. That could be the entry point.

## Briefs and models

- [[2026-10-04-strl-initiation-a-great-contractor-at-a-full-price]]
- [[2026-10-04-iesc-initiation-a-great-operator-priced-for-the-boom]]
- [[2026-10-04-tpl-the-best-land-in-texas-priced-for-a-repeat-of-its-best-decade]]
- Models: `areas/personal/berkshire/models/strl_model.py`, `iesc_model.py`, `tpl_model.py` (deterministic; run with python)

## Process notes

- Early rounds wrote to a shared scratchpad, and parallel runs overwrote each other's files. Each run re-checked its data against the correct CIK, and no verdict was affected. Later rounds used per-ticker scratch folders.
- Early SEC EDGAR requests sent Kenneth's email as the User-Agent contact, as the SEC asks of automated clients. Later passes switched to a placeholder.
