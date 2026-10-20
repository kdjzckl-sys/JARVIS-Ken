---
output_type: other
data_freshness: 2026-10-19
agent: kenny
session: close
---

# Markets read — 2026-10-19 close

_As of 16:17 ET._

---

**Fed-meeting odds** (ENGINE DOWN — fallback snapshot fomc-dashboard-sigma.vercel.app/fed, generated 10/20/2026 01:14 ET; represents 10-19 market close pricing within one overnight lag):

- **Oct 28 FOMC:** hike 18% / hold 82% / cut 0% this meeting; cumulative vs 3.75–4.00%: higher 18% (ZQ Oct-28 futures only — SOFR options nearest window is Dec-16, not at-meeting-specific). Ordered-logit model (same snapshot): **82.3% hike vs ZQ 18% — 64pp divergence**. The model fits macro variables (CPI 3.7% YoY Sep print, Aug NFP –23K, 10Y 5.09%) against historical FOMC outcomes and sees the input vector that preceded the 2022-23 hike cycle. Markets are pricing Warsh's public hold preference for October — a governor-specific forward-guidance factor invisible to historical macro regressions. Neither is "right" — 18% is the current market consensus, 82.3% is what the macro prints imply absent the Warsh-hold signal.
- **Dec 9 FOMC:** hike 90.2% / hold 9.8% / cut 0% this meeting; cumulative vs 3.75–4.00%: higher 91.9% (SOFR options Dec-16 window: 93.5% — 1.6pp gap, within 10pp threshold)
- **Jan 27, 2027 FOMC:** hike 45.8% / hold 54.2% / cut 0% this meeting; cumulative vs 3.75–4.00%: higher 95.6% (SOFR options Mar-17 window: 88.0% — 7.6pp gap)
- **Mar 17, 2027 FOMC:** hike 66.4% / hold 33.6% / cut 0% this meeting; cumulative vs 3.75–4.00%: higher 98.5% (SOFR options Jun-16 window: 84.1% — **15.3pp gap**, futures/options diverge above 10pp threshold at far tenors)

_Source: fomc-dashboard-sigma.vercel.app/fed, snapshot generated 10/20/2026 01:14 ET; Atlanta Fed SOFR options report date 2026-10-16._

---

## Tape

Risk-on relief on one macro catalyst: Trump invoked the Graham Act waiver on Russian oil buyers, sending WTI from $101.41 (Friday settlement, FXStreet, accessed 16:17 ET) to ~$97.70 at Monday's close — a 3.7% decline, the first sub-$100 settle since the tariff-driven re-inflation thesis re-accelerated in September. The mechanism for the equity tape is not energy-sector index weighting (~4% of SPX); it is the implied CPI path. Assumption: EIA rule of thumb of ~0.05pp CPI energy-component impact per $1/bbl sustained WTI move. A $3.70 WTI drop held through October 31 would shave ~0.185pp off the November 13 CPI energy component — not enough to move the December 9 hike probability off 90.2%, but enough to eliminate the tail scenario where WTI toward $105 forced headline CPI to 4.0%+ and pushed hike odds toward certainty. S&P 500 ~7,692 (+0.43%), Nasdaq ~26,430 (+1.11%): clean tech-leads/value-lags split confirms semiconductor positioning relief, not broad rotation. Structural rate regime didn't move — 10Y held ~5.09%. Wednesday's META Q3 earnings are the real test; today's bounce is borrowed.

## Moves that matter

- **S&P 500** ~7,692 (+0.43%) vs ~7,659 Friday close: narrow breadth. ~1.6% below 7,818 early-October ATH. (CNBC live blog, accessed 16:17 ET)
- **Nasdaq** ~26,430 (+1.11%): SOX 8-session losing streak likely snapped — worst since 2008. Still off ~4.5% WoW. AMD anchored from open. Requires Wednesday's META capex data for confirmation.
- **WTI** ~$97.70 (−3.7% from $101.41 Fri, FXStreet, accessed 16:17 ET): Graham Act waiver is a 30-day administrative mechanism, not structural supply. No renewal = WTI reverts toward $101+.
- **10Y Treasury** ~5.09% est. (WebSearch, accessed 16:17 ET): flat on the day. 2Y ~4.74% (Friday close). 2s10s: **5.09 − 4.74 = +35bps** (arithmetic from cited yields). Bear-steepener intact.
- **Gold** ~$4,175 (WebSearch intraday, accessed 16:17 ET): down from ~$4,216 Friday. Two forces: (1) risk-on unwind of panic-hedge bid, (2) WTI decline pulls breakeven inflation lower → with 10Y nominal flat at 5.09%, real yield = nominal − breakeven drifts mildly higher → direct headwind for gold. Real yields firmed (the inflation component fell, nominals held) — the opposite of compression.
- **DXY** ~101.8 (WebSearch, accessed 16:17 ET): 18-month-high zone holds. Rate differential (Fed 90.2% Dec hike vs ECB) is the driver; WTI relief alone can't flip it.

## AI-infra basket

Silicon relief on short-covering, not fundamental re-rating. AMD led (+3.5%+ estimated), NVDA partial bounce. Power/grid (VST, CEG, TLN): WTI −3.7% trims near-term energy-price premium inflating the AI-power trade; nuclear/AI-power thesis structurally intact. GEV above $1,000, no new catalyst. ANET/VRT slower to recover than silicon — specific to CoreWeave credit overhang. CRWV 5-year CDS spiked to ~1,195bp intraday on October 15 (Yahoo Finance, accessed today), trading ~1,038–1,100bp range through Oct 17-19. At 1,100bp: annual hazard h = 0.110 / 0.60 = 18.3%/yr (assuming 40% recovery), five-year EDF = 1 − e^(−0.183 × 5) = 59%; at 1,195bp peak: EDF ≈ 63%. CCC-minus equivalent market pricing. Caps the multiple on ANET/VRT/CRDO — any name dependent on CoreWeave-class customers continuing to order.

## Deals & IPOs

Nothing material today. TSLA, META, IBM report Wednesday October 21 after close.

## The sensitivity

**META Q3 earnings Wednesday October 21 after close.** META FY2026 capex guidance: **$130–145B** (narrowed from $125–145B after Q2, July 29; valueaddvc.com, accessed today). Q3 standalone capex analyst consensus: ~**$41.68B** (Visible Alpha via globaldatacenterhub.com, accessed today). Scenario tree:

- **Raise ceiling above $145B** (e.g., $135–150B+): AI buildout intact. Revenue mechanism: ANET ~15–20% Meta revenue exposure (Meta + MSFT ≈ 35% of ANET total, per Seeking Alpha 2025; Meta assumed half). $10B capex-range raise → ANET/VRT **+4–6%** (revenue read-through + multiple expansion), CoreWeave credit scare partially defused.

- **Cut floor below $130B** (e.g., guidance revised down to $120–140B): Hyperscaler most committed to physical AI infrastructure pulls back. Same concentration math, reversed: ANET/VRT **−5–8%** (−1.5–3pp revenue, −2–3pp multiple compression, −1–2pp AI-financing contagion). CRWV CDS widens through 1,200bp. Today's +1.1% Nasdaq was borrowed against this.

- **Hold $130–145B**: Flat to +1%. Next structural event is Dec 9 FOMC at 90.2% hike.

Stated assumptions: ANET Meta-revenue exposure ~15–20% (2025 estimate); capex-to-revenue lag 1–3 quarters; ANET beta to META capex guidance ~0.5x (derived from July 29 Q2 reaction: META FCF-collapse-driven guide-hold drove ANET −4% that session on in-line capex, implying the market prices forward capex intent, not just the current number).
