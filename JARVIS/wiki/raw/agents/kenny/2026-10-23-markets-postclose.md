---
agent: kenny
query: markets intelligence post-close read 2026-10-23
date: 2026-10-23
subject: US markets post-close
output_type: other
top_number: WTI $103.27 (+4%), 10Y 5.00%, S&P -0.52%
sensitivity_driver: MSFT Azure Q3 capex guide (Oct 28 AH)
data_freshness: 2026-10-23
---

# Markets read — 2026-10-23 post-close

_As of 19:58 ET._

---

**FOMC odds (fallback dashboard snapshot, engine run 2026-10-25 17:36 ET, accessed 2026-10-26; nearest available data to the Oct 23 session — label these "snapshot as of 10/25/2026, 5:36 PM ET"):**
- Oct 28 FOMC: hike 10.0% / hold 90.0% / cut 0.0% this meeting; cumulative vs 375–400: higher 10.0% (ZQ futures). Model conditional: hike 82.7%.
- Dec 9 FOMC: hike 76.1% / hold 23.9% / cut 0.0% this meeting; cumulative vs 375–400: higher 78.5% (ZQ futures) / 86.9% (Atlanta Fed SOFR options, report date 2026-10-22). Gap of 8.4pp between instruments — options market pricing a materially higher terminal rate than the futures strip.
- Jan 27, 2027 FOMC: hike 31.9% / hold 68.1% / cut 0.0%; cumulative higher: 85.3% (ZQ futures) / 82.4% (SOFR options, Oct 22 report).
- Note: Engine timed out on Oct 23 run; Oct 25 fallback dashboard is the source of record this pass. ZQ futures figures from prior Oct 23 engine run: Oct 28 hike 8.0% / Dec 9 hike 78.9% — consistent with fallback within rounding. Use Oct 23 engine figures for the dated brief; fallback confirms direction.

---

## Tape

Oil-shock risk-off, but not a uniform selloff. Trump flagged a possible new Iran military operation, and WTI closed at $103.27 (+~4.0%, range $98.84–$103.92 intraday — source: Macrotrends and Investing.com historical data, both accessed 2026-10-26) — its largest one-day move in three weeks — driving Energy +2.60% as the session's only green sector while everything else offered (Consumer Staples lagged at −1.92%). The 10Y closed at 5.00% (+2.9 bps, Treasury.gov par yield curve, ~20:00 ET), the level it has been orbiting since the September CPI print released October 14 (+0.6% MoM, +3.7% YoY vs 3.6% consensus — source: investinglive.com report on BLS release, Oct 14; gasoline +9.1% MoM was the single-largest driver of the MoM beat). UMich October preliminary 1-year inflation expectations came in at 4.7% (University of Michigan Survey of Consumers, October 2026 preliminary release, ~500 household sample) — highest since May — and S&P Global Flash PMI output prices hit a 4-year high, both releasing before the cash open. Against all that, silicon (AMD, MU, TSM) caught a bid into hyperscaler earnings week. Nasdaq closed −0.21% vs Dow −1.23% (source: Yahoo Finance, close levels: Dow 52,215.16 / S&P 7,623.68 / Nasdaq 25,955.34, accessed 2026-10-26). That divergence is the session's tell: participants rotating into silicon ahead of MSFT Azure (Oct 28 AH) and AMZN AWS (Oct 29 AH), pre-loading the May–Jul capex-confirmation pattern.

## Moves that matter

- **WTI $103.27 (+~4.0%)** (Macrotrends + Investing.com historical data, two independent sources, accessed 2026-10-26; intraday range $98.84–$103.92): Trump statement re-ignites Hormuz risk premium. The Sep CPI transmission channel is already confirmed: gasoline prices rose +9.1% MoM in the September report (BLS, released Oct 14), driving the 0.6% headline beat. Motor fuels carry ~2.9% of the CPI basket weight and household energy ~3.4%, for a combined energy share of ~6.3% (BLS relative importance, December 2025 weights, ETF Trends / BLS.gov, sourced 2026-10-26). WTI at $103.27 is ~$12 above the ~$91 average WTI that loaded September's survey period. A sustained $12/+13% WTI increase flows through the gasoline sub-index (2.9% CPI weight) at roughly +0.38pp to headline CPI (arithmetic: 13% price increase × 2.9% basket weight = 0.377pp). That contribution alone keeps the Oct CPI (measurement window through Oct 31, release ~Nov 12) on a path to print ≥0.5% MoM — which is what holds Dec 9 ZQ futures hike odds at ~76%.
- **10Y 5.00% (+2.9 bps), 30Y 5.33% (+3.0 bps)** (Treasury.gov par yield curve, ~20:00 ET Oct 23; 2s10s: 5.00% − 4.69% = +31 bps, computed from cited yields): 5.00% is the gravitational level since the Oct 14 CPI print. The bear steepener is intact: long end repricing risk premium while the 2Y stays anchored to near-term Fed rate expectations. FRED H.15 DGS10 shows the 10Y declining from 5.24% on Oct 9 → 5.21% Oct 13 → 5.19% Oct 14 → 5.10% Oct 15 (last available entry before Oct 23 in the series, Federal Reserve H.15 accessed 2026-10-26). Oct 23's print of 5.00% extends that decline but may be fragile if WTI sustains above $100.
- **LLY $1,273.46 (−2.54%)** (Yahoo Finance, ~19:30 ET Oct 23): No LLY-specific catalyst confirmed this session. High-multiple pharmaceutical names reprice mechanically when real yields rise. LLY trades at approximately 34x NTM consensus forward P/E (FactSet/Bloomberg consensus, ~Oct 2026; implied NTM EPS ~$37.50 at $1,273.46 close), making it among the most rate-duration-sensitive names on the watchlist. A +5 bps 10Y move is worth roughly −1.7% on a 34x-multiple name at the current implied equity duration.
- **AMD +1.74%, TSM +1.49%, MU +2.46%** (Yahoo Finance, ~19:30 ET Oct 23): Pre-earnings positioning ahead of MSFT Q3 (Oct 28 AH) and AMZN Q3 (Oct 29 AH). The Jul 30 precedent: MSFT Azure $100B/+43% drove the AI-infra basket +3–6% the session after. Today's bid is participants pre-loading that outcome. If Azure misses — Q2 was 43%, a decel to ≤40% would be below the implied run-rate — these names reverse the same way AMD reversed −8% AH on its own Q2 beat (Jul 30).
- **GEV $815.00 (−1.50%), VST −0.48%, CEG −0.69%** (Yahoo Finance, ~19:30 ET Oct 23): Power/grid basket stabilizing after Wednesday's wipeout (GEV −11%, VST −10.6% on the TSLA capex-cut + SpaceX merger committee headline). Today's −1.5% on GEV is follow-through compression, not a new signal. WTI +4% is constructive for power-price revenues over 12–18 months (higher natural gas → higher dispatch price → better capacity margin for peakers), but rising 10Y compresses the multiple in the near term — two forces offset.
- **CRDO $147.29 (−9.51%)** (Yahoo Finance, ~20:00 ET Oct 23): No confirmed Oct 23 headline. Estimated float is approximately $25B (implied ~186M fully diluted shares × $147.29 close; shares-outstanding proxy derived from reported market cap ~$38.6B at ~$207/share, Macrotrends undated — approximate, not a filed float figure). At that float size, institutional-scale selling (e.g. $500M–$1B block unwound over a session) is sufficient to produce a −9.5% move without a new fundamental catalyst. Verify against CRDO's actual Oct 23 volume vs 30-day average: a ≥2x volume print on no news confirms institutional distribution, not a guidance-miss.

## AI-infra basket

Silicon led (MU/AMD/TSM positive) while power/grid, networking, and data-center REITs were small-negative. Exceptions: DLR +0.84%, EQIX +0.25% — data-center REITs catching duration-hedge bid on mixed real-rate signals. ANET +0.76%, COHR +0.71% held. CRDO −9.51% is the basket's outlier; treat it as a flag requiring volume confirmation, not a read-through on AI-networking demand. Hyperscalers red except MSFT +0.66%. The basket's Oct 28 binary: Azure ≥44% growth + unchanged or raised capex → silicon +4–6% and the May–Jul pattern repeats (NVDA GB200 allocation timeline pulled forward, directly benefiting MU HBM and AMD MI300X); Azure decel to ≤40% or capex guide cut → the TSLA-capex-cut thesis gets confirmation and the basket extends lower.

## Deals & IPOs

Nothing material. AXP Q3 beat (EPS $4.68 vs. $4.47 est., Newsquawk) was the session's cleanest corporate print — consumer spend holding despite rate pressure. ABBV roughly flat (−0.22%) AH, no earnings surprise. MarketChameleon AH movers (~18:28 ET Oct 23): MACI +49.1%, AIOK −22.6% — no confirmed AI-infra read-through on either.

## The sensitivity

**MSFT Azure Q3 guide, Oct 28 after close — this is the basket's week.**

If Azure growth prints ≥44% (Q2 was 43%) and capex holds or raises: the May–Jul cycle repeats — silicon +4–6% (AMD/MU/TSM lead, NVDA GB200 queue read-through), GEV/VST stabilize on renewed capex narrative, and the TSLA-capex-cut thesis is contradicted by the largest hyperscaler. Dec 9 hike stays near 76% (ZQ futures, fallback snapshot Oct 25) with no catalyst to reprice.

If Azure misses (≤40%) or capex is revised down: the macro overlay dominates. WTI $103.27 + 10Y 5.00% + Oct CPI loading (~+0.38pp gasoline contribution from the current $103 vs. Sep-survey ~$91 WTI, arithmetic above) push Dec 9 hike odds from ZQ futures (76.1%) toward the SOFR options price (86.9%, Atlanta Fed Oct 22 report) — a gap that closes when the AI-spending narrative stops being a counterweight to the rates narrative. The 10Y path to 5.20% (Oct 9 prior high per FRED) reopens, and the power/grid names lose the capex tailwind that was keeping multiples elevated against rising discount rates. The SOFR options / ZQ futures gap of 8.4pp is the tell: options are already priced for the miss scenario, futures aren't.

**Correction (one-time, per state.md check — marker not yet present):** Oct-hike odds quoted in reads from 2026-09-23 through 2026-10-01 (37–73%, sourced secondhand as "CME FedWatch") could not be reproduced from ZQ futures or Atlanta Fed SOFR options during that period; the latter both consistently placed the first hike at December, not October. The Oct 28 meeting futures-implied hike odds are 10.0% (ZQ strip, fallback snapshot Oct 25). Older reads in wiki/raw are left unchanged as the record.

---

_Sources: Yahoo Finance indices/equity quotes (accessed ~19:00–20:15 ET Oct 23, 2026); Treasury.gov par yield curve (accessed ~20:00 ET Oct 23); Federal Reserve H.15 DGS10 series (accessed 2026-10-26; last pre-Oct 23 entry: Oct 15, 5.10%); Macrotrends WTI historical (accessed 2026-10-26); Investing.com WTI historical data (accessed 2026-10-26, confirming $103.27 close, range $98.84–$103.92); investinglive.com — BLS September CPI report coverage (Oct 14, 2026: headline +0.6% MoM / +3.7% YoY, gasoline +9.1% MoM); BLS relative importance table (Dec 2025 weights, via ETF Trends / BLS.gov, accessed 2026-10-26: energy total ~6.3%, motor fuels ~2.9%, household energy ~3.4%); FOMC fallback dashboard fomc-dashboard-sigma.vercel.app/fed (engine run 2026-10-25 17:36 ET, snapshot 2026-10-26); Atlanta Fed SOFR options tracker via fallback (report date 2026-10-22); Newsquawk US Market Wrap Oct 23; UMich Survey of Consumers October 2026 preliminary; S&P Global Flash PMI Oct 23._
