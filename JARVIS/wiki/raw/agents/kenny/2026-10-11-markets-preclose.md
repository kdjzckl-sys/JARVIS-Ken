---
agent: kenny
output_type: other
data_freshness: 2026-10-11
session: preclose
---

# Markets read — 2026-10-11 pre-close

_As of 15:17 ET. NYSE closed (Sunday). Weekend read — scoped to what matters for Monday's open (Columbus Day, Oct 12 — equities open, bond market closed)._

**Fed-meeting odds** — fallback page fomc-dashboard-sigma.vercel.app/fed, `generated_at` 2026-10-11 18:47 ET (CLI engine timed out this run; frozen snapshot, page rendered 2026-10-12 14:41 ET). Current target range: **3.75–4.00%** (last action: hike +25bp Sep 16, 2026; FRED target series):
- **Oct 28 FOMC:** hike 18.0% / hold 82.0% / cut 0.0% this meeting (ZQ futures). No SOFR-options Oct window available. Note: ordered-logit reaction function disagrees at hike 77.5% vs futures 18.0% — **59.5pp gap**; model is embedding macro data more hawkishly than the strip, and the divergence has been flagged in consecutive reads since Oct 4.
- **Dec 9 FOMC:** hike 81.7% / hold 18.3% / cut 0.0% (ZQ futures); cumulative vs 3.75–4.00%: higher **85.0%** futures / **91.4%** SOFR options (Atlanta Fed, report 2026-10-08). Gap 6.4pp — within 10pp threshold, no instrument disagreement.
- **Jan 27 FOMC:** hike 40.3% / hold 59.7% / cut 0.0% (ZQ futures); cumulative: higher **91.1%** futures / **87.8%** options (Atlanta Fed, report 2026-10-08). Gap 3.3pp — within threshold.
- **Mar 17 FOMC:** hike 70.9% / hold 29.1% / cut 0.0% (ZQ futures); cumulative: no direct SOFR option window mapped.

## Tape

Risk-on week closed intact. The S&P 500 ended Friday Oct 9 at **7,811.54** (+0.59% day, +1.15% WoW; S&P Dow Jones Indices / FRED and Yahoo Finance, at close Oct 9 4:00 PM ET), the Dow at **51,654.95** (+0.83% WoW; Yahoo Finance, Oct 9 4:00 PM ET), and the Nasdaq at **27,366.17** (+0.64% day, +0.24% WoW; Yahoo Finance, Oct 9). VIX closed **14.82** (state.md Oct 11 postclose print). The week's internal story was nuclear-power versus rate-pinned silicon: CEG +4.74%, TLN +3.45%, VST +1.95% Friday close (state.md Oct 9 live prints), while TSM fell −1.02% to **$453.31** (Yahoo Finance, Oct 9 4:00 PM ET) and NVDA recovered from −2.9% pre-market to −0.52% on OpenAI revenue-miss digestion.

The yield structure at Friday's close (etfdb.com Treasury Yields Snapshot Oct 9 / Forbes Treasury Rates Oct 9): 2Y **4.80%**, 10Y **5.24%**. Derived: **2s10s = 5.24% − 4.80% = +44 bps** (arithmetic: 524 bps − 480 bps = 44 bps; bear-steepener intact, confirmed state.md Oct 11 postclose). The 10Y hit **5.36% intraday Wednesday Oct 8** (24-year high; Investing.com Oct 9 daily range 5.219–5.280%, state.md Oct 8 postclose cites "5.295% from 5.36% intraday high") before a **$22B 30Y auction Oct 8** pulled yields back; 30Y ~**5.60%** at Friday's settlement (FRED DGS30 series / Trading Economics, Oct 8–9). Second consecutive week with the 10Y above 5%.

Commodities: Gold **$4,216.30** (+1.43%; Investing.com gold futures historical, Oct 9 close: O/H/L/C 4,156.10/4,233.70/4,156.10/4,216.30). WTI **$90.35** (state.md Oct 9 live close; Trump-Iran pledge Friday pulled oil ~$2 off the midday print of ~$92.50). Brent **$104.72** (Yahoo Finance BZ=F, at close Oct 9 4:59 PM EDT). DXY **102.231** (+0.09%, Prev Close 102.138; CNBC .DXY quote page, Oct 9 2026). No weekend catalysts — tape parked at Friday's close to wait for Wednesday's binary.

## Moves that matter

- **SpaceX / Grain Management $8B 800 MHz spectrum deal (AH Oct 9)** — TMUS −13.0%, T −9%–10%, VZ −9%, combined market cap loss ~**$36B** (Axios Oct 9 2026; Yahoo Finance; Forbes Oct 9 2026: "three carriers shed some $36 billion in combined market cap"). SpaceX acquired a nationwide 800 MHz low-band portfolio (up to 14 MHz paired) from Grain Management, which originally purchased from T-Mobile; deal needs FCC approval (spectrum concentration, satellite-terrestrial coordination review). AT&T CEO Stankey publicly doubted carrier displacement. Not macro, but TMUS is a Nasdaq/S&P component — watch Monday comm-services drag.
- **10Y 5.24% off 5.36% intraday high** (etfdb.com Oct 9; high confirmed Investing.com Oct 9 5.280% intraday range) — a 12 bp intraday-to-close reversal driven by the $22B 30Y auction result (Oct 8, state.md). This is not a structural turn; bear-steepener is intact.
- **Nuclear-power basket** — CEG +4.74%, TLN +3.45%, VST +1.95% (state.md Oct 9 live close). VST catalyst: DOE conditional $4.2B nuclear loan offer (announced Oct 5, 2026; DOE Loan Programs Office via Motley Fool Oct 6 and Kalkine: "Beaver Valley, Davis-Besse, and Perry projects, 433 MW added + ~4 GW preserved"). CEG: separately finalized $1B DOE loan for the Crane Clean Energy Center / Three Mile Island Unit 1 restart (DOE LPO financial close, Nov 2025; Microsoft PPA in place). TLN: no DOE loan; FERC placed a 5-month hold on PJM reliability backstop procurement (Sept 29, 2026; state.md) is a hanging regulatory drag.
- **GEV $1,004.73** (+0.54%; Yahoo Finance, Oct 9 4:00 PM ET; day range $978.64–$1,010.00). JP Morgan maintained Overweight, cut PT from $1,330 to $1,150 (Yahoo Finance Oct 9). Next earnings: ~Oct 21–28 (Yahoo Finance lists Oct 28; one other source Oct 21 — conflicting).
- **NVDA ~$229** (Investing.com ~Oct 9; approximate — OpenAI revenue miss Oct 8 is the residual overhang). TSM at **$453.31** (−1.02%; Yahoo Finance Oct 9); TSM earnings: **Oct 15** (Yahoo Finance calendar, MarketBeat estimate; EPS consensus $4.46 vs last quarter's $4.31 beat).
- **Gold $4,216.30** (+1.43% day, +6.8% over two weeks; Investing.com Oct 9) — fiscal/inflation hedge, not fear. DXY 102.231 holds, so the dollar is not the driver.

## AI-infra basket

Nuclear-power/grid (CEG, TLN, VST) is the week's basket leader and is separating from rate-sensitive silicon/networking. The divergence is driven by physical-layer AI power demand: VST's conditional $4.2B federal nuclear loan (Oct 5; DOE) established a valuation floor independent of the rate environment; CEG's finalized DOE loan and Microsoft PPA anchor it similarly. FERC's PJM backstop hold (Sept 29) weighs on TLN but hasn't broken the thesis. Silicon (NVDA, TSM, AMD) is rate-duration-constrained: with 2s10s at +44 bps and 10Y at 5.24%, every 20 bp further yield rise compresses AI silicon multiples mechanically. TSM earnings Oct 15 are the first silicon binary of the week. Basket read: power > silicon until Wednesday's CPI clears the rate-regime uncertainty.

## Deals & IPOs

- **SpaceX / Grain $8B 800 MHz deal** (AH Oct 9): the week's biggest single-name catalyst. ~$36B combined telecom market cap wiped (Axios, Yahoo Finance, Forbes — all Oct 9 2026). FCC review pending.
- **Nscale (NSCL) S-1 filing** — open IPO signal from September; no pricing update over the weekend. The $44.6B Anthropic-anchored AI-infrastructure IPO remains the open data-center capital-markets read-through.
- No M&A headlines surfaced over the weekend.

## The sensitivity

**Sep CPI Wednesday Oct 14, 8:30 ET** is the single binary (BLS release schedule confirmed by cpichart.com, nowflation.com, gobull.ai, cpireleasedate sites — multiple agree on **Wednesday**). Consensus: headline +3.7% YoY (street consensus per admiralmarkets.com Sep 2026 CPI preview) / Cleveland Fed nowcast +3.60% YoY / +0.53% MoM (nowflation.com/cpi-preview/september-2026, accessed Oct 12). Core: ~+2.4% YoY / **~+0.20% MoM** consensus (Admiral Markets Oct 2026 preview, Credit Agricole est. +3.64% headline). WTI at $90.35 pre-loads the energy component, but core MoM is the actionable number.

**Core ≥0.4% MoM → 10Y to 5.40–5.50%** — derivation: 5.24% current (etfdb.com Oct 9) + 16–26 bps typical hot-print repricing (empirical from Sep–Oct 2026 state.md: July CPI miss drove 2Y −14 bps; Oct 2 NFP miss +4 bps net yield move = tape rejects easy rate relief) → 5.40–5.50% → AI-infra basket −8–10%, data-center REITs (DLR, EQIX) −9–10% (per DCF math: ~5% implied cap rate + 50bp yield rise in state.md Oct 9 analysis). **Core ≤0.2% MoM → bull-steepener, 10Y back toward 5.10%, silicon rips.**

Bond market closes Monday Oct 12 (Columbus Day) — equities trade but bond futures are the only rate hedge available. This compresses repositioning to ONE equity-only session (Monday) and ONE bond-trading day (Tuesday Oct 13) before the 8:30 ET Wednesday print. The two-session window between now and the print is structurally tight.
