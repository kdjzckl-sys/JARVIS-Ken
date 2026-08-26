---
agent: kenny
query: Markets Intelligence pre-close read, 2026-08-26
date: 2026-08-26
subject: US equity / rates / FX / commodities / AI-infra basket
output_type: other
top_number: NVDA options pricing 5.4% implied move (ORATS) vs 7.4% realized — straddle underpriced ~140bps
sensitivity_driver: NVDA Q2 FY2027 earnings AH + Fed Chair Warsh Jackson Hole keynote
data_freshness: 2026-08-26 (live pull 15:43-15:44 ET)
---

# Markets read — 2026-08-26 pre-close

_As of 15:44 ET._

## Tape

Risk-neutral. The whole tape is parked in NVDA hostage mode ahead of the Q2 FY2027 print after the bell. The macro read from this morning was unambiguously uncomfortable: July PCE came in at +3.7% YoY / +0.2% MoM vs. consensus +0.1% / +3.6% (CBS News/Fox Business, accessed 15:44 ET) — hotter than expected on both cuts, with core PCE at +3.3% YoY. That print bumped implied Fed funds futures pricing to ~40% odds of a rate hike at the next FOMC meeting (implied probability per market pricing, per PCE reaction coverage, Forbes 2026-08-26, accessed 15:44 ET). Consumer confidence simultaneously dropped to 89.4, a 7-month low. The equity market's response: shrug and wait. AMD (+4.9%) and MU (+2.5%) are front-running an NVDA beat; the semi complex is doing the heavy lifting while the rest of the tape idles. The single variable is tonight's NVDA number — consensus $92.28B revenue / $2.09 EPS (Bloomberg), first shot at the $100B quarterly milestone.

## Moves that matter

- **SPX 7,685.62 (+0.11%) / NDX 26,156 (+0.02%) / DJIA 53,524 (-0.10%) / RUT 3,009 (-0.05%) / VIX 15.30 (-0.97%):** Muted tape, bifurcated. Tech barely green on semi pre-positioning; Dow and small-caps slightly red on macro drag from hot PCE. VIX at 15.30 is notably low for an NVDA print night — options vol is cheap relative to the catalyst size (see Sensitivity). [Source: Yahoo Finance real-time, accessed 15:43 ET]

- **AMD $479.18 (+4.91%):** Raymond James upgraded to Strong Buy, raised PT to $641 from $565, citing 44% 5-year CAGR in the AI server CPU market ($201B TAM by 2030). This is the highest-conviction directional bet in the AI-silicon complex that isn't subject to NVDA's own pre-earnings gamma pinning. If NVDA beats tonight, AMD's upgrade thesis gets confirmed; it's the primary liquid beneficiary of NVDA earnings spillover. [Source: StartupHub AI Stocks Daily, accessed 15:44 ET]

- **10Y 4.67% / 2Y 4.20% / 30Y 5.18% / 2s10s +47bps:** The 10Y is up ~4bps intraday from Tuesday's 4.625% close (settled after a -7bp day). PCE is pushing the 2Y toward repricing near-term hike risk; the 30Y anchored at 5.18% reflects the fiscal risk premium. 2s10s at +47bps is positively sloped — a meaningful steepener relative to where the curve sat earlier this year. The curve geometry is not distressed, but the PCE data adds upward pressure to the 2Y specifically. [Source: Yahoo Finance midday / Forbes Aug 26 Treasury Rates / FRED DGS2, DGS30; 2s10s = 4.67% minus 4.20%, computed this run]

- **DXY 99.15 (+0.24%) / EUR/USD ~1.1670 / USD/JPY ~159.05 / GBP/USD ~1.3640:** PCE bid the dollar modestly. EUR/USD holding above 1.165 because the ECB is also expected to hike (2.25%→2.50% priced for September); dollar strength is not one-sided. USD/JPY is under yen pressure from Japan's services PPI accelerating to +3.6% YoY — BoJ rate hike to 1.25% now priced for September, compressing the dollar carry advantage. This is competitive global tightening, not a pure DXY strengthening story. [Source: MQL5 FX Analysis Aug 26, accessed 15:44 ET; DXY from Trading Economics, accessed 15:44 ET. EUR/USD, GBP/USD, USD/JPY: single-source — treat as directionally indicative, unverified from second source this session]

- **Gold ~$4,640 (-0.8%) / WTI $82.07 Oct futures (-0.35%) / Brent $87.41 (-3.1% from prior, AM data) / Copper $6.75/lb (+0.59%, near ATH +52.75% YoY) / Nat Gas $2.84/MMBtu (+2.37%):** Gold giving back small on risk-on positioning ahead of NVDA, not macro stress. Brent's -3.1% move is the notable outlier — morning data per Fortune (7:15 AM ET, accessed 15:44 ET); may have partially recovered by now. Copper at or near all-time highs is the physical confirmation of the AI-buildout thesis: grid expansion + hyperscaler capex = sustained raw copper demand. [Source: Yahoo Finance midday for Gold/WTI; Fortune for Brent; Trading Economics for Copper and Nat Gas, all accessed 15:44 ET]

- **LLY ~$1,251 (-3.6%) / MRK $156.45 (-1.8%):** Healthcare is the day's clear underperformer. LLY gave up 3.6% despite management raising 2026 revenue guidance to ~$86B — the crowded GLP-1 position is purging overextended longs into a tape where all incremental risk appetite is flowing to AI-silicon. Not systemic; sector-specific rotation. MRK following in sympathy. [Source: Google Finance / Yahoo Finance, accessed 15:44 ET]

## AI-infra basket

Silicon leading: NVDA +2.2%, AMD +4.9% (Raymond James catalyst), MU +2.5%, with pre-positioning dominant ahead of tonight's print. Power/grid is structurally supported with actual contract newsflow: CEG signed 920 MW of nuclear PPAs with investment-grade hyperscalers; VST locked $1B via its Helix JV with NVIDIA directly. DoE projects AI data centers at 12% of US electrical demand by 2028 (per 247WallSt citing DoE data, accessed 15:44 ET) — Constellation's CEO noted 2026 capex pacing 75% higher YoY. GEV price is flagged as conflicting across sources ($935 per MacroTrends vs. $1,149 per one other source) — treat GEV direction as unverified from this session's pull, though the power/grid basket is broadly bid. Basket resolves tonight: Blackwell ramp confirmation and Q3 data-center guide will set the trajectory for every name here for the next 30 days.

## Deals & IPOs

Nothing material priced or debuting August 26. Recent pipeline: Madison Air / Airflow Technologies $5.4B (Aug 18) — HVAC/cooling infrastructure for data centers, clean read-through to the physical-layer AI buildout thesis. Nasdaq / LeveL Markets deal (Aug 11). Forward calendar: SpaceX IPO (would be the largest public offering on record) plus Anthropic and OpenAI confidential filings are the dominant pipeline items — no pricing event confirmed this session.

## The sensitivity

**NVDA tonight is the binary.** The at-the-money straddle on NVDA options expiring Aug 27 prices a 5.4% implied move in either direction (derived from straddle premium relative to spot, per ORATS data as cited in CryptoDailyUK, accessed 15:44 ET). NVDA's 12-quarter trailing average realized post-earnings move is 7.4% (ORATS). The gap: implied 5.4% vs. realized 7.4% — the straddle is approximately 1.4 percentage points under-priced relative to historical norms, meaning buyers of the straddle at current levels have positive historical edge. A beat-and-raise on Blackwell ramp (Q3 data-center guide above $90B): NVDA opens +7%+ toward $227-228, AMD/MU/TSM add 3-5%, NDX gaps +2-3% Thursday. Miss or cautious Blackwell guide: NVDA breaks toward $198-200 (prior support levels per recent price history), AMD reverses its +4.9% upgrade gain, MU retests Monday's low, AI-infra basket gives back the week. Second-leg risk: Fed Chair Warsh keynote at Jackson Hole later this week (referenced in CBS News/Yahoo Finance coverage, Aug 26). A hawkish signal — endorsing the hike path given sticky PCE at 3.7% — pushes 10Y back toward 4.75% and compounds any NVDA miss with growth-multiple compression. That sequencing risk is not priced in VIX at 15.30.

## Sources

Accessed 2026-08-26, 15:43-15:44 ET.

1. **Yahoo Finance real-time quotes.** https://finance.yahoo.com/quote/%5EGSPC/ — SPX, NDX, DJIA, VIX, LLY, NVDA intraday levels. Tier: primary.
2. **Yahoo Finance Markets Midday Aug 26.** https://finance.yahoo.com/markets/stocks/articles/stock-market-midday-aug-26-164743533.html — mid-session breadth, sector moves, Gold, WTI intraday. Tier: primary.
3. **CBS News / Fox Business — July PCE.** https://www.cbsnews.com/news/july-pce-inflation-index-federal-reserve/ and https://www.foxbusiness.com/economy/july-2026-pce-inflation — PCE +3.7% YoY, core +3.3%, comparison to consensus. Tier: primary.
4. **Forbes — Fed hike probability / PCE reaction.** https://www.forbes.com/sites/tylerroush/2026/08/26/feds-preferred-inflation-meter-unchanged-in-july-heres-why-interest-rates-hikes-are-now-more-likely/ — Fed rate hike odds post-PCE. Tier: primary.
5. **Forbes — Treasury Rates Aug 24/26.** https://www.forbes.com/advisor/investing/treasury-rates/ — 2Y 4.199%, 5Y 4.35%, 30Y 5.181%. Tier: primary.
6. **FRED DGS2 / DGS30.** https://fred.stlouisfed.org/series/DGS2, https://fred.stlouisfed.org/series/dgs30 — cross-reference for 2Y, 30Y. Tier: primary.
7. **StartupHub AI Stocks Daily Aug 26.** https://www.startuphub.ai/ai-news/ai-trading-signals/2026/ai-stock-signals-2026-08-26 — AMD price, Raymond James upgrade details. Tier: trade.
8. **CryptoDailyUK — NVDA implied move.** https://cryptodaily.co.uk/2026/08/nvidia-options-implied-move-q2-fy27-earnings — 5.4% ATM straddle implied move, ORATS 7.4% realized average. Tier: trade.
9. **MQL5 FX Analysis Aug 26.** https://www.mql5.com/en/blogs/post/774812 — EUR/USD, GBP/USD, USD/JPY levels and central bank drivers. Tier: trade.
10. **Trading Economics.** https://tradingeconomics.com/commodity/copper, https://tradingeconomics.com/commodity/natural-gas — Copper $6.75/lb, Nat Gas $2.84. Tier: primary.
11. **Fortune — Oil Aug 26.** https://fortune.com/article/price-of-oil-08-26-2026/ — Brent $87.41 (7:15 AM ET). Tier: primary.
12. **247WallSt / DoE.** https://247wallst.com/investing/2026/08/16/3-nuclear-energy-stocks-riding-the-ai-power-surge-in-august/ — CEG 920 MW PPAs, VST Helix JV $1B, DoE 12% data-center demand projection. Tier: trade.
13. **Convex — IG/HY OAS.** https://convextrade.com/metrics/bamlh0a0hym2 and https://convextrade.com/metrics/bamlc0a0cm — HY OAS ~275bps (Aug 20), IG OAS ~80bps (Jul 30). Tier: primary (note: not same-day data).
