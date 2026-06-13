---
agent: kenny
query: Daily 06:00 ET pre-market market snapshot ahead of the open
date: 2026-06-13
subject: US equities / rates / FX / commodities / crypto — pre-market tape
output_type: other
top_number: S&P 7,431 (+0.50%); 10Y 4.49%; 2s10s +40bps; WTI $84.88 (-3.2%); BTC ~$64.0k
sensitivity_driver: US-Iran peace headline (Strait of Hormuz reopening) — drives oil, energy, breakevens, and risk appetite into the FOMC
data_freshness: 2026-06-12 close (markets closed Sat 6/13; this is the live weekend tape)
---

# Pre-Market Snapshot — Saturday 2026-06-13

## Setup
Autonomous 06:00 ET pre-market run. **Note: June 13 is a Saturday — US cash equities, index futures, the Treasury cash market, and the DXY/commodity pits are all closed for the weekend.** The freshest live tape is Friday June 12's close. There is no overnight futures session to report until Sunday 6pm ET (ES/NQ/YM Globex reopen). This snapshot is therefore the Friday close + the two narratives carrying into next week's FOMC. Time-sensitive — pulled live, not from training.

## Current state (live data, Friday 2026-06-12 close)

**US equities (cash close):**
- S&P 500: 7,431.46, +37.16 (+0.50%) (Trading Economics, accessed 2026-06-13)
- Nasdaq-100 proxy (US100): 29,635.95, +0.64%
- Dow (US30): 51,202.26, +353.51 (+0.70%)

**Rates:**
- 10Y Treasury: 4.49%, +1.7bps (Trading Economics, accessed 2026-06-13)
- 2Y Treasury: 4.09%, +2.1bps
- 2s10s spread: +40bps (positive/normal; flattened ~0.4bp on the day as the front end sold off slightly harder)
- DXY: 99.75, -0.11% — soft on fading safe-haven bid

**Commodities:**
- WTI: $84.88, -$2.83 (-3.23%) — ~2-month low (Trading Economics, accessed 2026-06-13)
- Brent: $86.71, -$3.05 (-3.37%)
- Gold: $4,222/oz, +$9.25 (+0.22%)

**Crypto:**
- BTC: ~$64,040, +1.39% / 24h (CoinDesk, accessed 2026-06-13)

**Overseas (Friday close):**
- Nikkei 225: 66,020, +2.81%; Topix +1.35%
- Hang Seng: ~24,718 (reports conflict; up ~1.9% intraday read)
- STOXX Europe 600: 633.21, +1.88%

## What moved the tape (overnight/Friday narrative)
Two converging risk-on catalysts:
1. **SpaceX IPO (SPCX)** — debuted on Nasdaq at $150 vs $135 offer price, +~20%, raising ~$75B (largest IPO in history at a ~$1.5T valuation). Lifted broad sentiment, megacap/tech tone.
2. **US-Iran de-escalation** — Trump signaled a peace deal could be signed this weekend in Europe; expectation of the Strait of Hormuz reopening collapsed the oil risk premium (WTI/Brent both down >3%). Energy lower, dollar safe-haven bid fading, gold roughly flat (geopolitical bid offset by risk-on).

## The week ahead — catalysts into the open
- **FOMC June 16-17** (decision Wed 6/17, 2:00pm ET; presser 2:30pm). Market prices **~99% no change**, funds target held at **3.50-3.75%**. The trade is not the rate — it's the **bias/dots**: risk of a shift from easing-lean to neutral/hawkish, given May CPI ran hot (**+0.5% m/m, +4.2% y/y — hottest since Apr 2023**, energy-driven).
- **Fed in blackout** (≈June 6-18) — no Fed speakers until after the meeting.
- June CPI not until ~July 14 (post-FOMC), so no inflation print resets the dots before they're set.
- Watch for any retail sales / data on the standard mid-month calendar next week (confirm exact ET times Monday).

## Answer

**Risk-on close into the weekend.** S&P +0.50% to 7,431 on the SpaceX debut + Iran de-escalation; oil dumped >3% on Hormuz-reopening hopes; rates ticked up modestly (10Y 4.49%), curve normal at +40bps; dollar soft; BTC firm ~$64k. The whole tape pivots on whether the Iran deal actually signs this weekend and what the Fed's dots say Wednesday.

| Scenario into next week | Condition | Read |
|---|---|---|
| Base | Iran deal signs, FOMC holds + neutral bias | Oil stays soft, risk grinds higher, curve steady |
| Bull | Deal signs + dovish dot hold | Energy down further, equities extend, front-end rallies |
| Bear | Deal slips + hawkish dot shift on hot CPI | Oil snaps back, 2Y sells off, curve flattens, risk-off |

## Sensitivity
**The Iran headline is the dominant driver.** A signed deal vs a collapse is worth multiple percent on crude and feeds straight into energy equities, headline-inflation breakevens, and the Fed's reaction function. Second driver is **Wednesday's dot plot** — a median shift even without a hike would jolt the front end (2Y) and the 2s10s. Hot May CPI (+4.2% y/y) is the hawkish tail risk that makes the dots live.

## What this doesn't capture
- No live weekend futures (Globex reopens Sun 6pm ET) — Friday's close can gap on weekend Iran/geopolitical news before Monday's open.
- Hang Seng prints conflicted across sources; treat the +1.9% as indicative, reconcile Monday.
- SpaceX float is thin on day-2/3 — first-week IPO volatility is not signal for the broad tape.
- Single-source levels (Trading Economics) not cross-checked against a second vendor this run; CNBC/Yahoo quote pages 403'd to the fetcher.

## Next pass
- Sunday-night Globex reopen: re-pull ES/NQ/YM for the first real overnight gap on weekend Iran news.
- Monday AM: confirm exact ET times for next week's data (retail sales, housing) and lock the FOMC-week calendar.
- Wednesday 2pm: dot-plot + statement diff vs April — the actual market event of the week.

## Sources
Accessed 2026-06-13.
1. **Trading Economics — US stock market.** https://tradingeconomics.com/united-states/stock-market — S&P/Nasdaq/Dow close. Tier: scraped.
2. **Trading Economics — US 10Y/2Y yields.** https://tradingeconomics.com/united-states/government-bond-yield — Treasury levels. Tier: scraped.
3. **Trading Economics — DXY / WTI / Brent / Gold.** currency, crude-oil, brent-crude-oil, gold pages. Tier: scraped.
4. **CoinDesk — Bitcoin price.** https://www.coindesk.com/price/bitcoin — BTC level. Tier: scraped.
5. **CNBC / Investing / Qz — SpaceX IPO + Iran deal.** Friday narrative. Tier: trade.
6. **IndexBox / Polymarket — FOMC June 16-17 preview.** ~99% hold, dots/bias risk. Tier: trade.
