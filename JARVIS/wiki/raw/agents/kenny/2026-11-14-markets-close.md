---
agent: kenny
query: Markets Intelligence close read — 2026-11-14
date: 2026-11-14
subject: US equities / rates / AI-infra basket
output_type: other
top_number: 10Y 5.15% (+5bps); S&P 7,561.67 (−0.40%); Dec 9 hike 100% priced
sensitivity_driver: 10Y 5.30%+ → AI-multiple repricing −5–8%
data_freshness: 2026-11-14
---

# Markets read — 2026-11-14 close

_As of 16:32 ET. NYSE closed (Saturday). Friday Nov 13, 2026 session data — weekend pass._

---

**Fed-meeting odds** (ZQ futures, engine quote_date 2026-11-13; current range 375–400):

- **Dec 9, 2026:** hike 100% (25bp=93.1%, 50bp=7.1%) / hold 0% / cut 0%; cumulative vs 375–400: higher 100% (SOFR options 98.4%, gap 1.6pp — instruments agree); most likely 400–425
- **Jan 27, 2027:** hike 68.9% / hold 31.1% / cut 0%; cumulative vs 375–400: higher 100% (SOFR options 92.7%, gap 7.3pp — within tolerance); most likely 425–450
- **Mar 17, 2027:** hike 66.4% / hold 33.6% / cut 0%; cumulative vs 375–400: higher 100% (no matching options row); most likely 450–475
- **Apr 28, 2027:** hike 33.6% / hold 66.4% / cut 0%; cumulative vs 375–400: higher 100% (no matching options row); most likely 450–475

_Source: FOMC engine (ZQZ26/ZQG27/ZQH27/ZQK27 + Atlanta Fed SOFR options, report_date 2026-11-12), quote_date 2026-11-13. Note: Jun 2027 options window shows 88.4% vs 100% ZQ futures — gap 11.6pp >10pp; futures and SOFR options diverging at the outer meetings._

---

## Tape

Nasdaq-led tech drawdown closed the week. Nasdaq −0.91%, S&P −0.40%, Dow +0.10%, Russell −0.31%. VIX climbed +3.21% to 19.30 — hedging, not capitulation. NVDA −2.01%, Marvell −7%, Intel −4%, GEV −1.88% led the selloff while LLY +1.26% and BLK +0.52% held on defensive rotation. The rate regime is the culprit: 10Y +5bps to 5.15%, 30Y +5bps to 5.48% (both near YTD highs), bear steepener intact. DXY 103.41. BTC −5.7% and XRP −10% were a parallel crypto liquidation with no visible macro contagion. Carry into Monday: Dec 9 hike priced at 100% and the Jan 27 / Mar 17 chain at 68.9% / 66.4%, so the ceiling for AI-multiple compression is not yet resolved.

## Moves that matter

- **S&P 500** 7,561.67 (−0.40%): Dow +0.10% held the read — tech drags Nasdaq/SPX while value/defensive names absorb. VIX 19.30 is elevated but not a panic read; breadth is negative.
- **10Y / 30Y** 5.15% / 5.48% (+5bps each, Yahoo Finance bonds page, accessed 2026-11-14 ~16:32 ET): bear steepener extended. 2Y unsourced this run (bonds page showed only 2Y futures at 101.77, not a yield); 2s10s not computed. 10Y at 5.15% is the valuation ceiling compressing long-duration tech.
- **NVDA** 162.85 (−2.01%) [Yahoo Finance, 4:00 PM EST Nov 13]: Marvell −7%, Intel −4% (Yahoo News, unverified exact levels). No single-company catalyst — rate-regime repricing of AI multiples plus Anthropic IPO headline saturation draining marginal AI bid. NVDA AH −1.13% to 161.01.
- **GEV** 803.13 (−1.88%) [Yahoo Finance, 4:00 PM EST Nov 13]: power/grid moved with tech, not on Vernova-specific news. AH −1.63% to 790.01.
- **LLY** 1,443.50 (+1.26%) [Yahoo Finance, 4:01 PM EST Nov 13]: defensive pharma rotation, consistent pattern on days when semis/tech sell. BLK 1,222.91 (+0.52%) same read.
- **BTC** ~$64,432 (−5.7%) [Yahoo Finance, accessed Nov 14]: XRP −10%, TRUMP memecoin −15%. Crypto-specific, no macro contagion visible in equities or gold ($3,886 flat).

## AI-infra basket

Broad offered: NVDA −2%, Marvell −7% (unverified level), GEV −1.88%, Intel −4% (unverified level). Physical layer (power/grid) held marginally better than pure silicon but still red. CEG, VST, ANET, VRT not directly pulled this run. No basket-specific catalyst — 10Y at 5.15% is the operative ceiling. NVDA's after-hours continuation (161.01, −2.4% from prior close) means the bleed carries into Sunday Globex and Monday open.

## Deals & IPOs

Anthropic IPO: active on Yahoo headlines; no S-1 filing or confirmed valuation in Friday's data — headline noise not an event (unverified). No M&A of note in readable content. Existing home sales (Nov 12 release): 3.75M vs prior 3.99M (Yahoo Finance, unverified survey source) — adds to deceleration data stack but was not Friday's market mover.

## The sensitivity

**10Y 5.30%+ on Monday open → AI-multiple repricing another −5–8% leg on NVDA/basket.** The rate level is now purely a function of whether any Fed speaker this week provides pushback on the Jan 27 (68.9% hike) or Mar 17 (66.4% hike) chain. SOFR options trail ZQ futures by 7.3pp at the Jan meeting; a gap widening past 10pp would signal the futures strip is running ahead of the derivatives market and could snap back. No FOMC meeting in November 2026 — Dec 9 is the next event and is fully live.

---

## Sources

Accessed 2026-11-14.

1. **Yahoo Finance — Markets.** https://finance.yahoo.com/markets/ — indices, DXY, commodities snapshot. Tier: scraped.
2. **Yahoo Finance — Bonds.** https://finance.yahoo.com/markets/bonds/ — Treasury yields (5Y, 10Y, 30Y). Tier: scraped.
3. **Yahoo Finance — Currencies.** https://finance.yahoo.com/markets/currencies/ — FX pairs. Tier: scraped.
4. **Yahoo Finance — Quotes.** GEV, NVDA, BLK, LLY individual pages. Tier: scraped.
5. **Yahoo Finance — News.** https://finance.yahoo.com/news/ — headlines; Marvell, Intel move sizes unverified. Tier: scraped summary.
6. **FOMC engine.** fomc-engine/engine/cli.py watch --json — ZQ futures strip, ZQZ26/ZQG27/ZQH27/ZQK27; Atlanta Fed SOFR options tracker. quote_date 2026-11-13, report_date 2026-11-12. Tier: primary.
