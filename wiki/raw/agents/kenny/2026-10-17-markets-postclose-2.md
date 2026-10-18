---
agent: kenny
query: Markets Intelligence post-close read, 2026-10-17
date: 2026-10-17
subject: US equity markets, rates, AI infrastructure basket
output_type: other
top_number: S&P 7,659.44 −1.09% / Nasdaq −2.14% / VIX 19.99 / 10Y 5.09% / WTI $99.02
sensitivity_driver: 10Y through 5.20% + WTI $102+ simultaneously → basket −5-7%; CoreWeave contagion spread is the structural tail
data_freshness: 2026-10-17
---

# Markets read — 2026-10-17 post-close

_As of 22:34 ET._

## Fed-meeting odds
ZQ futures engine (quote_date 2026-10-16); options cross-check Atlanta Fed SOFR tracker (report_date 2026-10-15).

- **Oct 28 FOMC:** hike 16.0% / hold 84.0% / cut 0% this meeting; cumulative vs 375-400: higher 16.0%; most_likely: 375-400
- **Dec 9 FOMC:** hike 90.2% / hold 9.8% / cut 0% this meeting; cumulative vs 375-400: higher 91.8%; SOFR options 93.9% (gap: −2.2pp ✓); most_likely: 400-425
- **Jan 27 FOMC:** hike 35.8% / hold 64.2% / cut 0% this meeting; cumulative vs 375-400: higher 94.7%; SOFR options 88.0% (gap: +6.7pp ✓); most_likely: 400-425
- **Mar 17 FOMC:** hike 66.4% / hold 33.6% / cut 0% this meeting; cumulative vs 375-400: higher 98.2%; no options_check row; most_likely: 425-450

_Far-out disagreement flags: Jun 9 FOMC — SOFR options 84.5% vs ZQ futures 99.2% (gap +14.8pp, >10pp); Jul 28 FOMC — SOFR options 79.5% vs ZQ futures 99.3% (gap +19.8pp, >10pp). Futures pricing a more aggressive hike path than SOFR options beyond mid-2027._

---

## Tape
Risk-off week closes with Nasdaq at −2.14% Friday and VIX cracking 20 (19.99, +21%) — the four-month high. The week was a double-punch: September CPI printed +0.6% MoM / +3.7% YoY (core +0.3%, above consensus), and that stacked onto a full AI-credit implosion narrative anchored by CoreWeave, now down ~50% from highs with $52B in junk-rated data-center debt under pressure. The 10Y closed at 5.09% in a bear steepener (2s10s +37bps), competing directly with equity duration. Semiconductors posted their 8th straight losing session — longest streak since 2008. The Dow (−0.34% Friday) outperformed the Nasdaq (−2.14%) in the classic tech-to-value rotation: defensives (MRK +0.52%, LLY +0.43%, BLK +1.21%) all green on a red tape. WTI near $99/Brent above $109 adds a reflationary kicker feeding back into the Fed's locked posture — Warsh gave no rate guidance all week.

## Moves that matter
- **10Y UST** 5.09% (+1.1bps Friday): 2Y 4.72% / 30Y 5.43%; 2s10s = +37bps (5.09 − 4.72; TradingEconomics, accessed 2026-10-17). Bear steepener sustained — pricing persistent inflation, not hike exhaustion. Long end selling while short end holds.
- **VIX** 19.99 (+21.45%): Four-month high, sustained re-rating of macro uncertainty. Green tape + VIX-20 is the two-sided risk signal.
- **WTI** $99.02 (+2.61%) / **Brent** $109.86 (+3.72%) (Yahoo Finance, accessed 2026-10-17): Oil this close to $100 reloads the CPI fuse into November data. Sep CPI already printed hot on energy — Q4 energy component is baked in.
- **AMD** $528.75 (−5.95%) + **ANET** $176.98 (−4.63%) + **AVGO** $328.75 (−4.52%): Silicon and networking led the basket lower. CoreWeave reads through to AVGO/ANET revenue-visibility questions. AMD −18% from ATH this week alone.
- **GEV** $921.20 (−0.57%) vs basket: Relative outperformer — contracted power revenues structurally insulated from chip-demand exposure. Cleanest watchlist name on the tape.
- **BLK** $1,134.38 (+1.21%): Finance-sector rotation bid. Q3 earnings broadening beyond tech is the thesis.

## AI-infra basket
Every name closed red Friday. AMD −5.95% / AVGO −4.52% / ANET −4.63% / VRT −3.88% took the most selling; NVDA contained at −1.43%. Power/grid sub-basket (GEV −0.57%, VST −1.39%, CEG −1.32%) outperformed silicon/networking by ~200–300bps. One post-close tell: AVGO AH +0.47% — only positive read in the basket. Either a Friday relief bid or front-running a catalyst for Monday open.

## Deals & IPOs
Anthropic IPO valuation marked $2T → $1.5T this week — pricing late-stage private AI sentiment ~25% lower than peak. No major M&A confirmed Oct 16–17. SpaceX (June 2026) remains the YTD anchor deal.

## The sensitivity
10Y through 5.20% Monday open + WTI $102+ simultaneously → AI basket −5-7% single session, VIX 22+. Converse: disinflation signal (Warsh remarks, WTI back below $95) takes 10Y pressure off and the AVGO AH bid turns into a relief rip. The unresolved: whether CoreWeave's debt impairment spreads into broader AI-infra credit. If it does, the selloff is structural, not just rate-driven.

## Sources
Accessed 2026-10-17.
1. **Yahoo Finance.** https://finance.yahoo.com/markets/ — equities, FX, commodities, watchlist quotes.
2. **TradingEconomics.** https://tradingeconomics.com/united-states/government-bond-yield — Treasury curve yields.
3. **FOMC Engine (ZQ strip).** C:\Users\lionelke\Downloads\fomc-engine\engine\cli.py — Fed meeting odds; quote_date 2026-10-16.
4. **Atlanta Fed SOFR-options tracker.** https://www.atlantafed.org/research-and-data/data/market-probability-tracker — SOFR options cross-check; report_date 2026-10-15.
