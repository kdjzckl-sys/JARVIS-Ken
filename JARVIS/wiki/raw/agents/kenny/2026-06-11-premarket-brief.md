---
agent: kenny
query: Autonomous 06:00 ET pre-market pull — futures, rates, FX/commodities, Asia/Europe, US calendar, catalysts, earnings
date: 2026-06-11
subject: US pre-market read
output_type: other
top_number: ES/NQ/YM ~+1% premarket; WTI +1.9% to ~$91.7; 10Y 4.55%; FedWatch 96.5% hold (Jun 17)
sensitivity_driver: US–Iran escalation path (Strait of Hormuz closure) — drives oil, breakevens, and the risk bid simultaneously
data_freshness: 2026-06-11
---

# US Pre-Market Brief — 2026-06-11 (06:00 ET)

## Setup
Daily autonomous pre-market pull. Fully time-sensitive — every line is live-pulled, not training data. The tape is being driven by a single dominant catalyst: overnight US strikes on Iran + Tehran's declared closure of the Strait of Hormuz, cross-cut by a Trump "strikes are done if Iran holds fire" de-escalation comment. Equities are bid on the headline; oil is bid on the supply shock. That divergence is the whole story into the open.

## Current state (live pull, accessed 2026-06-11)
- **Equity futures:** ES / NQ / YM / RTY all ~**+1%** premarket, recovering yesterday's selloff (Jun 10: Dow -1.87%, S&P -1.62%, Nasdaq -1.98%). (CNBC / TheStreet)
- **Rates:** UST **10Y 4.55%**, **2Y 4.125%** (curve +42.5bps) — last confirmed Jun 10 close (Fed H.15). Jun 11 cash not yet printed at pull time. (FRED DGS10/DGS2, Fed H.15)
- **FedWatch:** **96.5% hold** at the **Jun 16–17 FOMC** (base case 3.50–3.75%). Hot May CPI killed near-term cut odds. (CME FedWatch, Jun 10)
- **WTI** ~**$91.74 (+1.9%)**, **Brent** ~**$94.58 (+1.6%)**; spiked >$3 intrasession on Hormuz closure. (Reuters/Investing, 0243 GMT)
- **Gold** ~**$4,100/oz** — lowest since Nov '25 (rate-hike fear from energy inflation is capping it despite war). (TradingEconomics)
- **DXY** ~**99.9**, 10-week high (+1.9% off late-May low). (Yahoo/forex.com)
- **BTC** ~**$62,000** (risk-off drift). (StreetStats)

## Catalysts (overnight tape — ranked)
1. **US struck Iran again ~5:15pm ET; Tehran declared Strait of Hormuz closed** to all tankers/commercial vessels, threatening to fire on any passage. Hard supply shock. (Reuters, Wikipedia 2026 Hormuz crisis)
2. **Trump: "retaliatory strikes done if Iran holds fire," says a deal to resume Gulf energy exports is "close."** This de-escalation read is what's powering the ~+1% equity bid. ING pushes back: escalation "suggests a deal is still some way off." Consensus-breaker — equities are leaning on the optimistic interpretation.
3. **May CPI (released Jun 10) ran hot: +0.5% m/m, +4.2% y/y** — highest since Apr '23, energy +23.5% the main driver. This is what re-anchored Fed to hold and is the reason gold can't catch a war bid.
4. **Semis leading the futures bounce:** Intel +4.8%, Applied Materials +4.6%, Lam Research +4.6% premarket. **Oracle -9.6%** the notable downside.

## Asia / Europe overnight
- **Nikkei 64,217 (+0.06%)**, **Hang Seng 24,249 (-0.65%)** — mixed, China softer.
- **Euro Stoxx 50 6,052 (+0.70%)** — Europe firmer, tracking the de-escalation read.

## US economic calendar — 2026-06-11
- **08:30 ET — Initial Jobless Claims** (weekly; labor still firm, unemployment 4.3%).
- **08:30 ET — PPI (May)** — the inflation read that matters today; watch the energy passthrough after a hot CPI. A hot PPI compounds the no-cut narrative.
- (CPI was **yesterday**, Jun 10 — not today. No FOMC today; decision is Jun 17.)

## Earnings of note
- **Adobe (ADBE) — after the close.** Consensus ~**$5.81 non-GAAP EPS on $6.45B rev** (guide $6.43–6.48B / $5.80–5.85). Stock down ~30% YTD on "AI eats Photoshop" fear — this is the cleanest live test of the AI-eats-software thesis. $25B buyback in place.
- Aurora Cannabis (ACB) also on the slate.

## Answer (one-line)
Risk-on premarket (~+1% futures) on a Trump de-escalation headline, fighting a live oil supply shock (WTI +1.9%, Hormuz closed) and a hot-CPI Fed-on-hold backdrop (FedWatch 96.5% hold Jun 17). Watch 08:30 PPI and Adobe after the bell.

## Sensitivity
- **Iran/Hormuz is the dominant driver.** If the closure holds / strikes resume, the equity bid unwinds fast and oil gaps higher — the +1% is built on the fragile assumption Trump's "done" comment sticks. If a Gulf-energy deal headline lands, oil dumps and the risk rally extends.
- **PPI at 08:30:** a hot print stacks on hot CPI → 10Y through 4.60%, kills any residual cut hope, pressures multiples. A soft print is the only near-term relief valve.

## What this doesn't capture
- Jun 11 cash Treasury/FX/BTC levels weren't printed at 06:00 pull — yields are Jun 10 close, treat as ~±5bps stale.
- The "36% cut" figure one source returned is stale/inconsistent with the 96.5% hold post-CPI — disregard it; flagged for next-pass verification.
- Intraday Hormuz headlines can invalidate this entire brief by the open.

## Sources
Accessed 2026-06-11.
1. **CNBC / TheStreet** — premarket futures, semis movers, Iran headline. Tier: trade.
2. **Reuters / Investing.com** — WTI/Brent, Hormuz closure, strike timing. Tier: trade.
3. **CME FedWatch** — Jun 17 FOMC hold probability. Tier: primary.
4. **Fed H.15 / FRED (DGS10, DGS2)** — Treasury yields. Tier: primary.
5. **BLS CPI** — May CPI +0.5% m/m / +4.2% y/y. Tier: primary.
6. **Benzinga / Businesswire / Nasdaq** — Adobe earnings timing + consensus. Tier: trade.
7. **Yahoo Finance / TradingEconomics / StreetStats** — DXY, gold, BTC. Tier: scraped.
