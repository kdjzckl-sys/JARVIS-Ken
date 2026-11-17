---
agent: kenny
query: markets intelligence read — midday 2026-11-17
date: 2026-11-17
subject: US equities / rates / AI-infra basket / NVDA earnings binary
output_type: other
top_number: NVDA $153.88 (-1.45%), VIX 26.26 (+14.65%), 10Y 5.11%, NVDA earnings 5 PM ET tonight
sensitivity_driver: NVDA Q3 FY27 guide vs consensus ($38-40B revenue); beat+guide → basket +3-5%; miss/guide-light → basket -5-8%
data_freshness: 2026-11-17
---

# Markets read — 2026-11-17 midday

_As of 11:47 ET._

**Fed-meeting odds (fallback: fomc-dashboard-sigma.vercel.app/fed, engine run 04:49 ET 2026-11-17; primary CLI non-zero exit):**
- Dec 9, 2026: hike 73.2% / hold 26.7% / cut 0.0% (model); CME ZQ futures: hike 100%; Atlanta Fed SOFR options: p_hike 91.1%; vs current 4.00-4.25%: cumulative higher 73.2% (SOFR options 91.1%). Note: model and futures diverge by 26.8pp — futures say lock-in, model prices residual hold tail.
- Jan 27, 2027: hike 72.5% / hold 27.5% / cut 0.0% (model); cumulative higher 72.5%.
- Mar 17, 2027: hike 70.9% / hold 29.1% / cut 0.0% (model); cumulative higher 70.9%.
- Apr 28, 2027: hike 29.1% / hold 70.9% / cut 0.0% (model) — first meeting where hold is the modal outcome; cumulative higher 29.1%.

---

## Tape

Risk-off across the board as the market de-risks ahead of NVDA's Q3 FY27 earnings tonight (5 PM ET) while tighter US chip export rules hit the silicon complex and 10Y at 5.11% keeps the rate ceiling active. All four indices are down 1.3–1.7%; VIX +14.7% to 26.26 is the tell — this is vol loading into an event-driven binary, not quiet rotation. DXY is oddly soft (-0.11%, 103.43) despite a fully-priced December hike, suggesting some EM-flow unwind or positioning flush rather than a macro dollar bid. WTI creeping +0.98% to $86.56 adds an inflation tail into the next CPI print. The rate ceiling and the NVDA print are the two levers — everything else is noise.

## Moves that matter

- **NVDA $153.88 (-1.45%)**: Earnings tonight 5 PM ET with Jensen Huang CEO succession noise (Musk reportedly backing a return) layered on top. Street is roughly $38–40B revenue consensus. After the AI-cycle run, the stock is priced for a clean beat-and-raise; a beat-but-cautious-guide likely prints -5–8% AH. CEO succession confirmation on the call, if real, is a governance-discount trigger irrespective of the numbers. (Yahoo Finance quote, 11:47 AM EST)
- **10Y 5.11% (−0.02%) / 30Y 5.46% (−0.01%)**: 5% psychological ceiling back in breach. Dec 9 FOMC hike priced at 73% (model) / 100% (CME futures). The Sept playbook: 10Y re-testing 5.20% → semis -5%+ legs. 5Y at 4.91%; 2Y unsourced this run (2s10s: derived spread unsourced; 13-week bill proxy 4.14%). (Yahoo Finance bonds, delayed)
- **AMD $491.10 (−2.61%)**: Tighter US chip export rules cited across sidebars — new China restrictions. Read-through: ANET −1.52%, VRT −1.75%. AVGO $335.71 (+0.69%) is the outlier holdout, outperforming because its networking/broadband revenue mix has less China-export exposure. (Yahoo Finance quotes, 11:47 AM EST)
- **VIX 26.26 (+14.65%)**: Vol at levels last seen during the late-July FOMC-plus-Iran sequence. Options market is loading specifically for NVDA tail — not a macro panic, but elevated enough that any NVDA guide miss amplifies to 30+. (Yahoo Finance, 11:47 AM EST)
- **WTI $86.56 (+0.98%)**: Slow-bleed higher — no single headline, likely Hormuz/OPEC slow drip. Each dollar adds to November CPI energy loading. (Yahoo Finance commodity futures, 11:37 AM EST)
- **GEV $766.63 (+0.40%)**: Lone green watchlist name. Power/grid decoupling from silicon holds. Watching for it to follow silicon lower if NVDA prints a weak guide tonight. (Yahoo Finance, 11:47 AM EST)

## AI-infra basket

Silicon under dual headwind: chip export rules (AMD −2.6%, ANET −1.5%, VRT −1.8%) and vol loading ahead of NVDA's binary. AVGO (+0.69%) is the structural outlier — networking/broadband less China-export-exposed. Power names (GEV +0.40%) hold on structural AI energy demand, though a weak NVDA guide would likely drag them on sentiment. NVDA tonight at 5 PM ET is the whole read for the basket this session.

## Deals & IPOs

- **J&J / Ollin Biosciences**: Acquisition announced, size not disclosed. (Yahoo Finance/Zacks, ~2h ago)
- **Seawolf Therapeutics / Sanofi**: $1.2B drug deal agreed. (Pharmaceutical Technology, ~4h ago)
- **Anthropic IPO**: Expected to price this week per recent coverage; skepticism coverage active. Timing unverified this run.
- **Disney Q4**: Beat estimates, $3B cost-savings target. Not M&A but signals corporate cost discipline. (Yahoo Finance, ~1h ago)
- Nothing material in large-cap M&A beyond pharma lane today.

## The sensitivity

NVDA Q3 FY27 earnings tonight 5 PM ET are the single flip. Beat + strong guide ($40B+ for Q4 FY27): basket relief +3–5% but 10Y at 5.11% and VIX 26 cap the upside. Miss or guide light vs consensus: basket −5–8%, VIX 30+, 10Y re-tests 5.20%+, and the chip export rules narrative compounds the downside. Jensen Huang CEO succession confirmed on the call: governance discount regardless of numbers, adds another −2–4%.

## Sources

Accessed 2026-11-17 ~11:37–11:47 AM EST.

1. **Yahoo Finance markets page.** https://finance.yahoo.com/markets/ — indices, VIX.
2. **Yahoo Finance bonds page.** https://finance.yahoo.com/bonds/ — 5Y/10Y/30Y yields (delayed).
3. **Yahoo Finance individual quotes.** NVDA, GEV, AMD, AVGO, ANET, VRT, BLK, LLY, MRK, GC=F, CL=F, DX-Y.NYB, EURUSD=X, JPY=X.
4. **Yahoo Finance news.** https://finance.yahoo.com/topic/stock-market-news/ — chip rules, NVDA succession, Anthropic IPO, Disney, deal headlines.
5. **FOMC fallback dashboard.** https://fomc-dashboard-sigma.vercel.app/fed — engine run 04:49 AM ET 2026-11-17; primary CLI non-zero exit.
