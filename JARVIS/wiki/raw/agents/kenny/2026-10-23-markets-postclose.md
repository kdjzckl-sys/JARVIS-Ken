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

**FOMC odds (ZQ futures, engine Oct 23 run — source of record for this dated brief; Oct 25 fallback snapshot confirms direction within rounding):**
- Oct 28 FOMC: hike 8.0% / hold 92.0% / cut 0.0% this meeting; cumulative vs 375–400: higher 8.0% (ZQ futures, engine Oct 23).
- Dec 9 FOMC: hike 78.9% / hold 21.1% / cut 0.0% this meeting; cumulative vs 375–400: higher ~79% (ZQ futures, engine Oct 23) / ~87% (Atlanta Fed SOFR options, report date 2026-10-22). Gap of ~8pp between instruments — options market pricing a materially higher terminal rate than the futures strip.
- Jan 27, 2027 FOMC: hike 31.9% / hold 68.1% / cut 0.0%; cumulative higher: ~85% (ZQ futures, Oct 25 fallback snapshot — no Oct 23 engine figure available for this meeting). SOFR options close at ~82% for this date (Oct 22 report).
- Source: ZQ futures via FOMC engine Oct 23 run for Oct 28 and Dec 9 figures; fallback dashboard fomc-dashboard-sigma.vercel.app/fed (snapshot generated 2026-10-25 17:36 ET) for Jan 27 and confirmation. Oct 25 fallback Oct 28 figure: hike 10.0% (consistent with Oct 23 engine within rounding).

---

## Tape

Oil-shock risk-off, but not a uniform selloff. Trump flagged a possible new Iran military operation, and WTI closed at $103.27 (+~4.0%, range $98.84–$103.92 intraday — source: Macrotrends and Investing.com historical data, both accessed 2026-10-26) — its largest one-day move in three weeks — driving Energy +2.60% as the session's only green sector while everything else offered (Consumer Staples lagged at −1.92%). The 10Y closed at 5.00% (+2.9 bps from the prior close of ~4.971%, Treasury.gov par yield curve, ~20:00 ET), orbiting the level it has been compressing toward since the October 14 CPI print (+0.6% MoM / +3.7% YoY vs. 3.6% consensus — source: BLS via investinglive.com, Oct 14; gasoline +9.1% MoM was the single-largest driver of the MoM beat). UMich October preliminary 1-year inflation expectations came in at 4.7% (University of Michigan Survey of Consumers, October 2026 preliminary, ~500 households) — highest since May — and S&P Global Flash PMI output prices hit a 4-year high, both releasing pre-open. Against all that, silicon (AMD, MU, TSM) caught a bid into hyperscaler earnings week. Nasdaq closed −0.21% vs. Dow −1.23% (Yahoo Finance close: Dow 52,215.16 / S&P 7,623.68 / Nasdaq 25,955.34, accessed 2026-10-26). That divergence is the session's tell: participants rotating into silicon ahead of MSFT Azure (Oct 28 AH) and AMZN AWS (Oct 29 AH), pre-loading the May–Jul capex-confirmation pattern.

## Moves that matter

- **WTI $103.27 (+~4.0%)** (Macrotrends + Investing.com historical, two independent sources, accessed 2026-10-26; intraday range $98.84–$103.92): Trump re-ignites Hormuz risk premium. The CPI transmission channel is confirmed from September: gasoline rose +9.1% MoM in the September report (BLS, released Oct 14). For October, WTI averaged ~$91 through the survey period (late August through mid-September); at $103.27 on Oct 23, sustained prices around this level would represent roughly a $12/barrel increase. EIA's long-run pass-through rate is approximately $0.024/gallon per $1/barrel crude change — so $12 × $0.024 = ~$0.29/gallon at the pump. Against a national average of roughly $3.50/gallon in September, that's an ~8.4% increase in retail gasoline. Motor fuels carry ~2.9% of the CPI basket weight (BLS relative importance, Dec 2025 weights, via ETF Trends / BLS.gov, accessed 2026-10-26). The CPI contribution from motor fuels alone: 8.4% × 2.9% ≈ **+0.24pp** to headline CPI. Combined with household energy (~3.4% weight), the total energy contribution at current WTI levels approaches ~0.40pp if sustained — which keeps the Oct CPI (survey window through Oct 31, release ~Nov 12) on a path to print ≥0.5% MoM and holds Dec 9 ZQ futures hike odds near 78.9%.

- **10Y 5.00% (+2.9 bps on the day), 2Y ~4.69%, 2s10s: 5.00% − 4.69% = +31 bps** (Treasury.gov par yield curve, ~20:00 ET Oct 23; 2s10s computed from cited yields): On the day, the oil shock widened breakeven inflation expectations slightly at the long end while the 2Y remained anchored to near-term FOMC expectations (Dec 9 hike still priced at 78.9%), making Oct 23's daily move a modest **day-of bear steepener** (+2.9 bps in 10Y on oil breakeven repricing, 2Y relatively flat). However, the multi-week direction is the opposite: FRED H.15 DGS10 shows the 10Y declining from its Oct 9 peak of 5.24% → 5.21% Oct 13 → 5.19% Oct 14 → 5.10% Oct 15 (last available H.15 entry before Oct 23; Federal Reserve H.15, accessed 2026-10-26) → 5.00% Oct 23. That 24-bps decline in the 10Y since Oct 9, combined with a smaller move in the 2Y (evidenced by 2s10s compressing from above +40 bps in mid-October to +31 bps today), is a **bull flattener** over the two-week window — long end declining more than the short end. The day's +2.9 bps 10Y print is a temporary oil-shock interruption to that bull-flattener trend, not confirmation of a resumed bear steepener.

- **LLY $1,273.46 (−2.54%)** (Yahoo Finance, ~19:30 ET Oct 23): No LLY-specific catalyst confirmed this session. LLY trades at approximately 34x NTM consensus forward P/E (FactSet/Bloomberg consensus, ~Oct 2026; implied NTM EPS ~$37.50 at $1,273.46 close). Using the standard "equity duration ≈ P/E" approximation (inverse of earnings yield, holding growth constant), a 34x multiple implies duration of ~34 years. For the actual +2.9 bps daily 10Y move: ΔP/P ≈ −duration × Δy = −34 × 0.029% ≈ **−1.0%**. LLY's realized −2.54% exceeds that mechanical estimate by about 1.5 percentage points, reflecting additional risk-off de-risking of expensive defensive names into the oil/stagflation shock — not a model failure. The residual 1.5pp is the "expensive pharma into an energy-driven risk-off session" premium that pure duration math can't capture.

- **AMD +1.74%, TSM +1.49%, MU +2.46%** (Yahoo Finance, ~19:30 ET Oct 23): Pre-earnings positioning ahead of MSFT Q3 (Oct 28 AH) and AMZN Q3 (Oct 29 AH). The Jul 30 precedent: MSFT Azure $100B/+43% drove the AI-infra basket +3–6% the session after. Today's bid is participants pre-loading that outcome. If Azure misses — Q2 was 43%, a decel to ≤40% would be below the implied run-rate — these names reverse the way AMD reversed −8% AH on its own Q2 beat (Jul 30).

- **GEV $815.00 (−1.50%), VST −0.48%, CEG −0.69%** (Yahoo Finance, ~19:30 ET Oct 23): Power/grid basket stabilizing after Wednesday's wipeout (GEV −11%, VST −10.6% on the TSLA capex-cut + SpaceX merger committee headline). Today's −1.5% on GEV is follow-through compression, not a new signal. WTI +4% is constructive for power-price revenues over 12–18 months (higher natural gas → higher dispatch prices), but the multi-week bull-flattener in rates (10Y declining from 5.24%) was already compressing multiples; today's oil-shock 10Y bump (+2.9 bps) adds only modest incremental discount-rate pressure.

- **CRDO $147.29 (−9.51%)** (Yahoo Finance, ~20:00 ET Oct 23): No confirmed Oct 23 headline. Implied market cap ~$38–40B range (approximate; Macrotrends market-cap proxy, undated — not a filed float figure). At that capitalization, institutional-scale selling is sufficient to produce a −9.5% move without a fundamental catalyst. Verify against CRDO's actual Oct 23 volume vs. its 30-day average: a ≥2× volume print on no news confirms institutional distribution, not a guidance-miss.

## AI-infra basket

Silicon led (MU/AMD/TSM positive) while power/grid, networking, and data-center REITs were small-negative. Exceptions: DLR +0.84%, EQIX +0.25% — data-center REITs holding as rate headwinds partially offset by the multi-week bull-flattener. ANET +0.76%, COHR +0.71% held. CRDO −9.51% is the basket's outlier; treat it as a flag requiring volume confirmation, not a demand read-through on AI networking. Hyperscalers red except MSFT +0.66%. The basket's Oct 28 binary: Azure ≥44% growth + unchanged or raised capex → silicon +4–6% and the May–Jul pattern repeats (NVDA GB200 allocation timeline pulled forward, directly benefiting MU HBM and AMD MI300X); Azure decel to ≤40% or a capex guide cut → the TSLA-capex-cut thesis gets confirmation and the basket extends lower.

## Deals & IPOs

Nothing material. AXP Q3 beat (EPS $4.68 vs. $4.47 est., Newsquawk) was the session's cleanest corporate print — consumer spend holding despite rate pressure. ABBV roughly flat (−0.22%) AH, no earnings surprise. MarketChameleon AH movers (~18:28 ET Oct 23): MACI +49.1%, AIOK −22.6% — no confirmed AI-infra read-through on either.

## The sensitivity

**MSFT Azure Q3 guide, Oct 28 after close — this is the basket's week.**

If Azure growth prints ≥44% (Q2 was 43%) and capex holds or raises: the May–Jul cycle repeats — silicon +4–6% (AMD/MU/TSM lead, NVDA GB200 queue read-through), GEV/VST stabilize on renewed capex narrative, and the TSLA-capex-cut thesis is contradicted by the largest hyperscaler. Dec 9 hike stays near 78.9% (ZQ futures, engine Oct 23) with no catalyst to reprice.

If Azure misses (≤40%) or capex is revised down: the macro overlay dominates. WTI $103.27 + 10Y 5.00% + Oct CPI loading (~+0.24pp motor-fuels contribution from ~8.4% retail gasoline increase at current WTI levels, per $0.024/gallon-per-dollar-crude EIA pass-through applied to the ~$12/barrel WTI rise vs. September average; household energy adds a further ~0.16pp if sustained, for a combined ~+0.40pp energy contribution) push Dec 9 hike odds from ZQ futures (78.9%, engine Oct 23) toward the SOFR options price (~87%, Atlanta Fed Oct 22 report) — a gap that closes when the AI-spending narrative stops being a counterweight to the rates narrative. The 10Y path back toward 5.20+ (Oct 9 prior high per FRED) reopens, and the power/grid names lose the capex tailwind that was keeping multiples elevated. The ~8pp SOFR options / ZQ futures gap is the tell: options are already priced for the miss scenario, futures aren't.

**Correction (one-time, per state.md check — marker not yet present):** Oct-hike odds quoted in reads from 2026-09-23 through 2026-10-01 (37–73%, sourced secondhand as "CME FedWatch") could not be reproduced from ZQ futures or Atlanta Fed SOFR options during that period; both consistently placed the first hike at December, not October. The Oct 28 meeting ZQ-futures-implied hike odds are 8.0% (engine Oct 23 run). Older reads in wiki/raw are left unchanged as the record.

---

_Sources: Yahoo Finance indices/equity quotes (accessed ~19:00–20:15 ET Oct 23, 2026); Treasury.gov par yield curve (accessed ~20:00 ET Oct 23; prior close ~4.971%, giving +2.9 bps to 5.00%); Federal Reserve H.15 DGS10 series (accessed 2026-10-26; last pre-Oct 23 entry: Oct 15, 5.10%; Oct 9 peak: 5.24%); Macrotrends WTI historical (accessed 2026-10-26); Investing.com WTI historical data (accessed 2026-10-26, confirming $103.27 close, range $98.84–$103.92); investinglive.com — BLS September CPI report coverage (Oct 14, 2026: headline +0.6% MoM / +3.7% YoY, gasoline +9.1% MoM); BLS relative importance table (Dec 2025 weights, via ETF Trends / BLS.gov, accessed 2026-10-26: motor fuels ~2.9%, household energy ~3.4%); EIA motor fuels pass-through rule of thumb ($0.024/gallon per $1/barrel crude); FOMC engine Oct 23 run (Oct 28: hike 8.0%/hold 92.0%; Dec 9: hike 78.9%/hold 21.1%); FOMC fallback dashboard fomc-dashboard-sigma.vercel.app/fed (snapshot 2026-10-25 17:36 ET, confirming Oct 28 hike ~10.0% / Dec 9 direction consistent); Atlanta Fed SOFR options tracker via fallback (report date 2026-10-22, Dec 9 ~87%); Newsquawk US Market Wrap Oct 23; UMich Survey of Consumers October 2026 preliminary; S&P Global Flash PMI Oct 23._
