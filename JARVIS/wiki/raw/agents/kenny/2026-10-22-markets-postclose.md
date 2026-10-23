---
output_type: other
data_freshness: 2026-10-22
---

# Markets read — 2026-10-22 post-close

_As of 17:36 ET._

---

**FOMC engine odds** (ZQ futures, run 2026-10-22 17:36 ET; source: cli.py watch --json):
- **Oct 28 FOMC:** hike 12% / hold 88% / cut 0%; cumulative vs 375-400: higher 12%
- **Dec 9 FOMC:** hike 82% / hold 18% / cut 0%; cumulative vs 375-400: higher 84% (ZQ futures), SOFR options 95.5% (report_date 2026-10-21) — **11.6pp gap exceeds 10pp flag: instruments disagree at Dec 9**
- **Jan 27 FOMC:** hike 42% / hold 58% / cut 0%; cumulative vs 375-400: higher 91%
- **Mar 17 FOMC:** hike 66% / hold 34% / cut 0%; cumulative vs 375-400: higher 97%

---

## Tape

Two capex signals from opposite ends of the AI buildout chain broke the basket today. META's Q3 free cash flow went negative for the first time since 2012 (−$2.12B; capex $34.9B in the quarter alone, full-year guide raised to $135–145B) — the market initially bid +3.79% AH on Tuesday's revenue beat, then sold the regular session ~7% when the FCF math landed. Simultaneously, TSLA's $20B capex cut detonated the AI power/grid names: the market repriced a financing ceiling, not a demand ceiling. Nasdaq −2.60% to ~26,009 — its worst single-session drawdown since the Sep 11 CPI shock (when the hot print drove Nasdaq ~−2.4%); S&P −1.21% to ~7,663; Dow −~0.40%. Rates rallied into the risk-off: 2Y −4bps to ~4.72%, 10Y −10bps to ~5.02%; arithmetic: 5.02 − 4.72 = +30bps 2s10s, tightening ~6bps from Tuesday's ~+36bps. That is a bull-flattener — duration bid as the growth read deteriorated, front end pinned because the Oct hold is 88% priced (ZQ futures lock the 2Y). No major after-hours earnings tonight. AMZN/GOOGL/MSFT report Oct 28–29 and are the single capex-confirmation test.

## Moves that matter

- **GEV** $818 (−11.64%): TSLA's $20B capex cut hits GE Vernova directly — named turbine supplier for the AI energy buildout. At GEV's ~$200M/GW ASP for grid-scale gas turbines, TSLA's implied 1.5–2.0 GW AI-energy demand pullback ($20B capex × ~10–13% grid-energy share) translates to ~$300–400M top-line risk; at 20× NTM EBITDA (the AI-cycle premium GEV has traded at since May), that's ~$6–8B fair-value compression — in line with today's ~$7.4B market-cap loss (~68.5M shares × −$108/share). Source: tradingkey market movers, CNBC, 2026-10-22.
- **VST** (−9.96%): Vistra follows GEV in the power-generation basket on the same capex-ceiling read-through; no VST-specific news. Source: tradingkey, 2026-10-22.
- **SPCX** $144.75 (−9.14%): SpaceX-Tesla merger committee formally established; independent director committees on both boards; target announcement H1 2027. Fear is a Musk-forced deal at terms unfavorable to SpaceX minority holders. Source: CNBC, Yahoo Finance, 2026-10-22.
- **META** ~$648–655 (−~7% regular session): Q3 rev $64.6B (+26%, beat); FCF −$2.12B (first negative since 2012); capex $34.9B in quarter; FY guide $135–145B. New non-voting Class C share announced. Source: CNBC/Investing.com earnings call, 2026-10-22.
- **NVDA** (−3.60%): Silicon follows the basket on capex-ceiling read-through — hyperscaler FCF compression implies less compute spend, tightening NVDA's near-term demand pipeline. Source: state.md midday read, 2026-10-22 12:30 ET.
- **UST curve** 2Y ~4.72% (−4bps) / 10Y ~5.02% (−10bps) / 2s10s +30bps (tightened ~6bps): Long end fell 2.5× faster than the front end on a risk-off day — duration bid, 2Y held by Oct-hold pricing. Bull-flattener. Prior session had 10Y at ~5.10–5.12%; 2s10s at ~+36bps; today's move tightened the spread, not widened it. Source: state.md preclose read, 2026-10-22 15:50 ET.

## AI-infra basket

The basket's worst single session since the Sep 11 CPI shock: GEV −11.64%, VST −9.96%, NVDA −3.60%. The capex-ceiling narrative — flagged Jul 28 when NVDA's $250B OpenAI backstop raised circular-financing questions — now has two concrete datapoints with unit economics attached: META FCF went negative ($−2.12B) on $34.9B quarterly capex, and TSLA cut $20B of AI energy capex that had been modeled into GEV and VST's forward demand curves. The rebuttal is MSFT/AMZN/GOOGL: Azure grew 43% in Q4 FY26 with a confirmed $100B infrastructure commitment (Jul 30 print). If AMZN/GOOGL/MSFT capex guides hold or rise on Oct 28–29, META and TSLA are idiosyncratic (one FCF squeeze, one EV company pivoting) and the basin of demand is intact. If even one cuts or guides cautious, the cycle-inflection trade triggers across the full basket — the market will price the financing ceiling as a system-level problem, not a company-level one.

## Deals & IPOs

- **SpaceX-Tesla merger committee** formally established; independent director committees on both boards; target announcement H1 2027; SPCX −9.14% on deal-terms risk for minority SpaceX holders. (Yahoo Finance, 2026-10-22)
- Nothing else material.

## The sensitivity

**AMZN capex guide (Oct 29 AH) + GOOGL/MSFT capex guides (Oct 28 AH):**

_Bull case — maintained or raised:_ basket recovery of 5–8%. Derivation: today's GEV/VST selloff priced in two things — (1) the TSLA demand removal itself (~4–5% of the move, sized above) and (2) an uncertainty premium on whether hyperscalers will follow (~6–7% of the move). Confirmed capex holds remove the uncertainty premium but not the TSLA impact → roughly half of today's −11.64%/−9.96% reverses → ~5–6% in power/grid. Add short-covering in silicon (NVDA −3.6% today on capex read-through, not fundamental news) and the basket gets to 5–8%.

_Bear case — cut or cautious:_ GEV toward $750, Nasdaq tests 25,500. Derivation: GEV closed $818. A second leg requires TSLA cut + at least one hyperscaler guide miss, repricing the AI energy demand curve from "confirmed" to "uncertain." That shifts GEV's multiple from 20× NTM EBITDA (AI-cycle premium) back toward 16–17× (cycle-uncertain premium) — roughly 15–20% compression from today's $818 = $655–695 on a full reprice. $750 is a partial compression (one-third of the multiple unwind), a realistic one-session move if AMZN AWS disappoints. Nasdaq: 26,009 × (1 − 0.02) = ~25,489; the 2.0% additional pressure comes from NVDA −2%, MSFT −2%, META extending its regular-session loss another 1–2%. $25,500 is the Jul 28 range where the original circular-financing debate was first digested and stabilized.

Oct 28 is also the FOMC decision (hold 88% priced per ZQ, Oct 28 line above) and GOOGL/MSFT earnings — three simultaneous catalysts in a single trading session. The FOMC risk is asymmetric to the upside: a hold is priced, so a surprise hike (12% odds) would be the tail, not the base.

**Dec 9 hike note:** ZQ futures at 84% vs SOFR options at 95.5% (11.6pp gap, above flag threshold). Each 10pp convergence in ZQ Dec odds toward the options level loads roughly 5–7bps of additional 10Y pressure. Watch for Dec odds catching up through October — that tightening is the silent rate input into the basket heading into earnings week.
