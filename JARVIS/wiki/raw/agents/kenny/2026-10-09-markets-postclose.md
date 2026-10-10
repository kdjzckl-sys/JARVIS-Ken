---
agent: kenny
query: Markets Intelligence post-close read, 2026-10-09
date: 2026-10-09
subject: US equities / rates / AI-infra basket / SpaceX-telecom
output_type: other
top_number: SPX 7,811.54 +0.59% week-close; SpaceX/Grain spectrum $8B; Gold $4,216 +1.43%
sensitivity_driver: Core CPI Oct 14 MoM ≥0.4% → 10Y 5.40-5.50% → NVDA (45yr duration) -9-10%, DLR/EQIX (leveraged cap-rate) -9-10%
data_freshness: 2026-10-09
---

# Markets read — 2026-10-09 post-close

_As of 17:35 ET._

**Fed-meeting odds** (FOMC engine, ZQ futures arithmetic, quote_date 2026-10-09; current range 375–400):
- **Oct 28 FOMC**: hike 18.0% / hold 82.0% / cut 0% this meeting; cumulative vs 375–400: higher 18.0%. Most likely: 375–400.
- **Dec 9 FOMC (SEP)**: hike 81.7% / hold 18.3% / cut 0% this meeting; cumulative higher 85.0%. Most likely: 400–425. Atlanta Fed SOFR options (2026-10-08): higher 91.4% vs futures 85.0%; gap −6.3pp — instruments agree.
- **Jan 27 FOMC**: hike 40.3% / hold 59.7% / cut 0% this meeting; cumulative higher 91.1%. Most likely: 400–425. SOFR options (2026-10-08): higher 87.8% vs futures 91.1%; gap +3.3pp — instruments agree.
- **Mar 17 FOMC (SEP)**: hike 70.9% / hold 29.1% / cut 0% this meeting; cumulative higher 97.4%. Most likely: 425–450. No SOFR options match for this meeting window.
- Source: fomc-engine/engine/cli.py watch --json, ZQ strip, quote_date 2026-10-09.

---

## Tape

Risk-on week-close — SPX +0.59% (7,811.54), Nasdaq +0.64%, Dow +0.83%, RUT +0.46%, VIX 14.84 (−3.7%). Week: SPX +1.15%, Nasdaq +0.64% (4th straight gain), Dow +0.93% (best week since Aug 7). The single catalyst that freed the rally: SpaceX agreed to buy Grain Management's nationwide low-band spectrum portfolio for ~$8B cash, putting a direct Starlink mobile competitive path on paper and repricing legacy carriers (TMUS −13.3%, T −9.8%, VZ −8.75%) structurally. Capital rotated into Dow value names. The tell for the week ahead is in two numbers that don't belong together in a single tape: gold at $4,216 (+1.43%) alongside equities in risk-on territory and VIX at 14.84 — that co-movement is not a fear-to-safety bid, it is a simultaneous fiscal/inflation hedge while volatility is compressed. Rates held: 10Y ended ~5.23–5.27% (state-log 5.23%, Investrade 5.27%; 4bp gap acknowledged), a modest retreat from Oct 8 intraday 24-yr high of 5.36% but structurally unchanged. The bull-flattener from Thursday's 30Y auction was one session; it did not move the Dec 9 FOMC hike odds (81.7%) or the cumulative-higher trajectory (97.4% by Mar 17).

## Moves that matter

- **TMUS −13.3% / T −9.8% / VZ −8.75%** (Yahoo Finance, 17:35 ET, 2026-10-09): SpaceX/Grain Management ~$8B nationwide low-band spectrum acquisition. The repricing is structural for three reasons: (1) FCC low-band licenses are 10-year assets and typically renewed — they cannot be rebid; the portfolio is gone; (2) Starlink Direct-to-Cell already uses 3GPP protocols and can reach existing handsets in coverage gaps — licensed low-band spectrum removes the last barrier to full mobile competition; (3) even pending FCC review, the competitive intent is now public and capital markets are repricing the earnings overhang regardless of close timing. Tower names AMT, CCI, SBAC rose — device-attachment economics remain intact; the repricing is on carrier ARPU, not on tower leases.
- **CEG +4.74% / TLN +3.45% / VST +1.95%** (state.md close log, 2026-10-09): Nuclear-power trio extends AI-demand run. VST held above $140 — the DOE nuclear-loan floor ($4.2B loan, Oct 7). Power/grid is outperforming silicon for multiple sessions in a row; in a high-rate regime, contracted revenue with a sovereign creditworthy offtaker is a different duration animal than an AI-multiple silicon name (see sensitivity below).
- **Gold $4,216.30 +1.43% / Silver $61.05 +2.73%** (Investrade, accessed 2026-10-09): Rising alongside equities with VIX at 14.84. This is the fiscal/inflation hedge: with WTI $91.85 / Brent $104.72 and ISM prices paid 77.9% (Oct 1), inflation expectations are embedded. The 10Y real yield = nominal ~5.25% minus breakeven ~2.3% (implied from prior reads) = ~2.95% — historically, gold rallies at real yields above 2.5% only when fiscal risk is the driver, not when real yields are suppressing it. Oct 9's combo (gold +1.43%, VIX −3.7%) is the signature of that trade.
- **NVDA −0.52%** (Yahoo Finance, 17:35 ET, 2026-10-09): Recovered from −2.9% premarket on OpenAI Q3 revenue-miss overhang (Oct 8). Not fully cleared — AMD −1.84%, TSM −1.70% as sell-the-news on TSMC Sep revenue +54.6% YoY (NT$511.86B, 6-K filed 2026-10-08). That beat was in the multiple.
- **DAL lower** (Investrade, 2026-10-09): Delta cut full-year profit guidance + Q3 miss on fuel cost and yield compression. Airline-specific, but WTI $91.85 puts the fuel cost problem back in every airline deck.
- **AAPL lower**: Cut iPhone 18 Pro component orders to suppliers by ≥15%. Demand-signal risk for TSMC's Oct 15 Q3 earnings — the more important question is whether TSM's $511.86B Sep print sustains into Q4 guidance.
- **MRNA +14.21%** (Yahoo Finance, 2026-10-09): NYT cancer-vaccine article. Idiosyncratic sector bid, not macro.
- **10Y ~5.23–5.27%** (state.md close log 5.23%; Investrade 5.27%, 2026-10-09; discrepancy 4bps acknowledged): Near 24-yr highs. Brent $104.72 and WTI $91.85 ensure the Oct 14 CPI energy component is not cooperative.

## AI-infra basket

Power/grid is the regime trade: CEG/TLN/VST advancing for a third session while silicon is mixed to down. The reason is rate sensitivity — nuclear-power names with DOE loan backing and utility-grade offtake agreements have contracted cash flows that don't compress like a high-multiple growth stock. NVDA's FCF yield is ~2.2% (P/FCF ~45x NTM consensus), which implies an equity duration of ~45 years; CEG/VST trade on contracted cash flows with durations closer to 10–15 years. In a high-rate regime where the 10Y is anchored above 5%, the basket bifurcates on that axis. Optical/networking names (AAOI, LITE, COHR, CIEN, GLW) advanced — constructive read-through for ANET and CRDO. Hyperscalers quiet. TSM Q3 earnings Oct 15 (2:00 AM ET) is the next hard binary for the silicon half of the basket.

## Deals & IPOs

**SpaceX / Grain Management**: ~$8B acquisition of nationwide low-band spectrum licenses (EconCurrents, 2026-10-09). Starlink mobile competitive path partially spectrum-cleared — structural, not pending a management meeting. **Avolon**: Ordered 140 Boeing 737 MAX + 75 Airbus A320neo + 35 A330neo (Investrade, 2026-10-09) — aviation capex at WTI $91 is a tell on airline demand confidence or hedged fuel positions. **TSM Q3 earnings Oct 15**: quiet period ends Oct 14; Sep revenue +54.6% YoY already filed. Nothing material on IPO pricing today.

## The sensitivity

Core CPI Oct 14 (8:30 ET) ≥0.4% MoM is the single flip variable.

**Mechanism on silicon (−8–10%):** NVDA FCF yield ~2.2% (P/FCF ~45x NTM) → equity duration ≈ 45 years. A 10Y move from 5.27% to 5.40% (+13bps): −45 × 0.0013 = −5.9%. Move to 5.50% (+23bps): −45 × 0.0023 = −10.4%. AMD at P/FCF ~25x (duration ~25yr): −3.3% to −5.75%. NVDA-weight drives the basket to −8–10% at the high end of the range. Power names (CEG/VST/TLN) are partially insulated — duration ~10–15yr + sovereign credit backing limits the rate compression to −2–4%.

**Mechanism on data-center REITs DLR/EQIX (−9–10%):** DLR trailing cap rate ~4.5%, EQIX ~3.5%. A 20bp cap rate expansion (10Y +20bps, spread maintained) on a blended 4.0% cap rate = 5% NAV compression at the asset level. DLR financial leverage ~48% LTV → equity impact: −5% / (1 − 0.48) = −9.6%. EQIX at ~43% LTV: −5% / (1 − 0.43) = −8.8%. Range of −9–10% is entirely a function of leverage amplifying a rate-on-rate cap rate expansion, not a heroic spread assumption.

**Why SPX record intraday 7,844.52 (Oct 7) is the de-rating threshold:** That high was made with 10Y ~5.27%. A sustained break through 5.35% (4bps below the Oct 8 intraday 24-yr high of 5.36%) is the next re-rating test for SPX headline; it holds the silicon half down while Dow/value names are partially offset.

**SpaceX/telecom is structural, not a sensitivity.** The repricing does not reverse: licenses are filed, intent is public, Starlink Direct-to-Cell is operational. Uncertainty is FCC close timing, not outcome.

**Correction (one-time):** Core CPI ≥0.4% MoM loading conditions in place: WTI $91–92/Brent $104, EIA draw 3.2M bbl (Oct 8), ISM prices paid 77.9% (Oct 1). Oct 28 FOMC hike probability is 18.0% (engine); the Dec 9 hike at 81.7% is the market's stated base case.

## Sources

Accessed 2026-10-09.

1. **Yahoo Finance Markets page.** https://finance.yahoo.com/markets/ — Index closes, VIX, single-stock movers. Tier: primary (live market).
2. **Investrade — Market Review: October 09, 2026.** https://investrade.com/market-review-october-09-2026/ — Commodity prices (gold, WTI, Brent), FX, sector recap, M&A, week summary. Tier: trade.
3. **EconCurrents Substack — Oct 09, 2026 Market Close.** https://econcurrents.substack.com/p/09-october-2026-market-close-and — Telecom selloff context (SpaceX/Grain spectrum). Tier: trade.
4. **TheStreet — Stock Market Today Oct 09, 2026.** https://www.thestreet.com/stock-market-today/stock-market-today-dow-jones-sp-500-nasdaq-updates-oct-09-2026 — Week performance summary. Tier: trade.
5. **TSMC Form 6-K (September revenue).** https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000680/tsm-revenue20261008.htm — Sep 2026 revenue NT$511.86B, +54.6% YoY. Tier: primary.
6. **FOMC Engine** (fomc-engine/engine/cli.py watch --json). ZQ futures arithmetic, quote_date 2026-10-09. Tier: primary (Class C, derived).
7. **Atlanta Fed SOFR-options tracker** (options_check in engine output). report_date 2026-10-08. Tier: primary (Atlanta Fed CME-licensed data).
8. **State log** (areas/personal/kenny/state.md) prior close and midday reads for intraday context. Tier: internal.
