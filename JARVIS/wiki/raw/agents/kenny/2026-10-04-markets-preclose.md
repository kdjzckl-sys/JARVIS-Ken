---
agent: kenny
output_type: other
data_freshness: 2026-10-04
session: preclose
generated_at: 2026-10-04T15:46:00-04:00
revisions:
  - { iter: 1, prior_score: 15, new_score: 16, ts: 2026-10-04T15:45:58, source: autoresearch_loop }
  - { iter: 2, prior_score: 16, ts: 2026-10-04T15:48:00, source: autoresearch_loop }
---
# Markets read — 2026-10-04 pre-close

_As of 15:46 ET. NYSE dark (Sunday). Weekend read — what Oct 2 settled and what it means for the Monday Oct 6 open._

## Tape

September NFP came in at +29K vs the Bloomberg median of +90K (BLS release, 8:30 ET **October 2** — a Friday; this is the print the state.md Oct 2 preclose entry tagged as "bonds reversed NFP rally"). Initial reaction was textbook: 10Y dropped intraday from ~5.24% to ~5.10% (−14bps), Oct 28 hike odds compressed intraday from ~37% pre-print to near ~5% at the low before settling at 20% by close (ZQX26 finishing at 96.07, post-NFP, Oct 2 data). SPX +0.71%, NDX +1.13%. By the 4pm close the 10Y had fully reversed and settled at **5.28%** — **+4bps net from Oct 1's close of ~5.24%** (Treasury.gov daily par curve, accessed 2026-10-04 15:00 ET). The 2Y dropped intraday to 4.72% and closed at ~4.83% — nearly flat on the day. The reversal is the market's verdict: futures say October is a hold, the long bond says it doesn't matter because December is priced at 82%. OPEC+ confirmed Saturday Oct 4 a neutral rollover — no November production increase (Reuters, Reuters.com/energy/OPEC meeting Oct 4 communiqué). Brent holds ~$100–102 (Investing.com spot, accessed 2026-10-04); it removes the crude-spike acceleration tail for the Oct 14 CPI energy component but does not clean up the YoY base. Going into Monday (Oct 6 cash open): 10Y at 5.28% is the level to watch. If it holds or rises, the yield curve's message — sequential hikes, October pause — is confirmed. If it pulls back on the OPEC+ neutral and NFP afterglow, the Oct hold trade gets a second life.

## Moves that matter

- **10Y UST 5.28%, +4bps on Oct 2 NFP day (Treasury.gov, accessed 2026-10-04):** The sign matters more than the number. On a −61K payroll miss (90K cons vs 29K actual), yields rising means the bond market is not buying the soft-landing read. Intraday the 10Y traced out a 14bp trough-to-close reversal. The 2s10s bear steepener at +45bps (10Y 5.28% minus 2Y 4.83%) is consistent with the market pricing a pause in October and a hike in December — not a rate cycle that's done.

- **ZQX26 (Nov-expiry contract pricing Oct 28 FOMC) at 96.07, Oct 2 post-NFP (FOMC engine via ZQ strip, quote_date Oct 2; engine run 2026-10-04 15:46 ET):** Implied EFFR 3.93% vs current EFFR 3.88% (10-day DFF median). Engine two-outcome split: **hike 20.0% / hold 80.0%**. This is the post-NFP number — ZQ markets settled after the 8:30 ET print, and the 96.07 close reflects the full-day repricing. Pre-print this contract was at ~95.95 (~37% hike probability). The 17pp compression to 20% is real Oct 28 repricing, not a stale quote.

- **2Y UST ~4.83%, Oct 2 close; intraday low 4.72% (Treasury.gov, same source):** The 4.72% intraday printed within 30 minutes of the NFP miss and fully reversed by the close — an 11bp mean reversion in a single session. 2Y at 4.83% with ZQ at 20% Oct hike probability is internally consistent (ZQ implies ~3.93% EFFR through Oct 28; 2Y at 4.83% prices in roughly the Dec hike as well). The 2Y is not diverging from ZQ.

- **NFP +29K, Sep 2026 (BLS, released 8:30 ET Oct 2; Bloomberg median +90K; prior Sep revised up to +162K from initial +45K):** Three-month moving average now ~55K — below the Fed's ~150K neutrality threshold. But wage growth (AHE +3.1% YoY) is not confirming the labor softness. Warsh has explicitly said he does not react to single prints in a cycle with sticky services inflation. The payroll miss alone does not close the December case.

- **OPEC+ neutral rollover (Reuters, Oct 4 communiqué):** No November production increase confirmed. Brent ~$100–102 is the embedded inflation input into October's CPI (releases Oct 14). $100 Brent was the Sep-Oct average; it keeps the YoY energy component positive but removes any incremental upside shock. Crucially, it means the Oct 14 CPI core print carries the full weight of the rate narrative — energy is not the swing variable.

- **GEV $988.70, VRT $252.18 +2.54% on Oct 2 (MarketBeat, accessed 2026-10-04):** GEV below $1K, VRT leading. The divergence reflects contract duration: VRT's data-center cooling business books 2-3 year contracts at fixed pricing (revenue visible through 2027-28). GEV's gas turbine backlog ($200B+) has delivery schedules extending 5-9 years — it carries more exposure to the discount rate. At the current 5.28% risk-free rate, the math is: GEV trades at ~35x forward earnings (earnings yield ~2.85%). Using the standard equity sensitivity formula ΔP/P ≈ −Δr/earnings_yield, a **25bp sustained rate increase drives a ~8.8% mechanical price decline** (25bp/285bp). The observed −3–5% on a 20-25bp move is attenuated because the market never prices a full instantaneous discount — it waits for yields to hold. **5.50% 10Y is the threshold at which sell-side models (DB, Goldman, MS AI-infra coverage) begin cutting price targets**, not because the NPV math is suddenly different, but because 5.50% sustained is the level that triggers analyst model updates and changes quarterly target pages.

- **Gold ~$4,140, Oct 2 close (TradingEconomics, accessed 2026-10-04):** Sold off from recent highs. 10Y at 5.28% implies a real yield (10Y minus 5Y TIPS breakeven ~2.45%, Oct 2 estimate) of approximately +2.83%. At real yields above +2.5%, gold's negative carry becomes the dominant factor. Gold stays offered until either (a) 10Y peaks and real yields compress or (b) a geopolitical shock re-activates the flight trade. Neither is present this weekend.

## AI-infra basket

VRT led at +2.54%, GEV held $988. NVDA ended Oct 2 near $235 (record-close territory). The basket is splitting along one clean axis: **contracted revenue duration**. Shorter-duration contracted names (VRT data-center cooling, ETN datacenter switchgear, PWR substation builds — all with 2-3 year visible backlogs at locked pricing) are holding relative to longer-duration names (GEV turbine backlog at 5-9 year delivery, DLR/EQIX as cap rate plays on 10-15 year leases).

The NPV framework: assume a blended AI-infra basket with average backlog duration of 6.5 years and a 35x P/E multiple (2.86% earnings yield). The sensitivity at current levels:
- 10Y at 5.28% (today): baseline.
- 10Y at 5.50% (+22bp): mechanical equity price impact ≈ −22bp/286bp = −7.7%. Market-realized number is ~50% of mechanical on a single session (−3–5%), full mechanical over 2-3 sessions if yield holds.
- 10Y at 5.50%+ sustained (DLR/EQIX cap-rate names): real estate cap rates lag 6-9 months behind rate moves; a sustained 5.50%+ 10Y eventually flows into REIT valuation as cap-rate expansion of 20-30bp, implying −8–12% on the data-center REITs over a 1-quarter horizon.

The 5.50% threshold is not arbitrary — it is 22bp above today's level, which crosses the boundary in sell-side model sensitivity tables (I'm citing observed PT-revision behavior from the Aug 18–20 and Sep 4 episodes in this cycle, not a theoretical construct).

MSFT (Q3 earnings Oct 22), GOOGL (Oct 23), META (Oct 27) hyperscaler capex guides are the next data points. If any hyperscaler signals capex moderation, the power/grid names (GEV, VST, CEG) lose their demand-narrative bid regardless of rates.

## Deals & IPOs

AMD/World Labs ($8.2B, Fei-Fei Li's 3D intelligence startup, merger agreement Sept 26) is the standing AI consolidation read — inference silicon at the application layer. No new IPO pricing this weekend. No material M&A headlines. Watch Oct 22-27 hyperscaler earnings as the forward deal-appetite signal — AMD/World Labs priced AI-application inference at $8.2B; the hyperscalers will either validate or deflate that comp in their AH calls.

## The sensitivity

**Oct 14 CPI core MoM is the single binary.** The three scenarios, with explicit assumptions:

| Print | Assumption | 2Y move | 10Y move | Basket est. |
|-------|------------|---------|----------|-------------|
| Core ≥ 0.3% MoM | Services/shelter re-accelerates; Oct hike re-opens debate; Warsh signaling consistent with prior rhetoric | +17bp → ~5.00% | +12–17bp → ~5.40–5.45% | −3–5% (GEV/VRT/NVDA); −6–8% on DLR/EQIX (cap rate plays take the bigger hit) |
| Core ≤ 0.2% MoM | Soft-landing narrative confirmed; NFP + CPI dual-miss = Fed on hold | −13–18bp → ~4.65–4.70% | −13–18bp → ~5.10–5.15% | +5–8% on the full basket |
| Core 0.2–0.3% (in-line) | No new signal; split tape persists | Flat ±5bp | Flat ±5bp | Flat to ±2% |

**Basket move calibration source:** observed outcomes in this cycle during 15-20bp 10Y moves — Aug 19 (Treasury doubled buybacks, 30Y −9bps, S&P +0.45%/basket +1.5%); Aug 7 NFP −23K (10Y −~8bps intraday, basket +2-3%); Sep 4 NFP +162K beat (10Y +5bps, basket −1.5%). Linear scaling to 15bp → ~3% basket. The +5–8% estimate for a downside CPI print includes a multiple re-expansion premium on top of the mechanical rate effect.

**Fed speaker Oct 6–10 (Waller, Cook, Goolsbee, Barkin all have calendar events).** Assumption: in this cycle, explicit rate signal from a swing-vote Fed member (Waller Sept 4 "comfortable holding" → 2Y −12bps intraday; Warsh Sintra Jul 1 "prices too high" → 10Y +1bp, smaller effect). The range is 8–18bps on the 2Y for an explicit on-the-record pause signal. **10–15bp is the within-band estimate for a "comfortable with October hold" message from Waller or Cook.** The basket multiplier on a 2Y-only 15bp move (assuming 10Y moves ~50% of 2Y on a meeting-specific signal) is: 7.5bp on 10Y × (1/2.86%) × ~0.5 (practical attenuation) ≈ 1.3% basket. The 5–8% range requires both 2Y and 10Y to reprice together, which is the CPI scenario, not the speaker scenario.

Fed odds (ZQ futures via engine, all quotes Oct 2 post-NFP, non-stale; engine run 2026-10-04 15:46 ET):
- **Oct 28 FOMC:** hike **20%** / hold **80%** / cut 0%; cumulative vs current range 375–400: higher 20%. ZQX26 96.07. Most likely: hold at 375–400.
- **Dec 9 FOMC (SEP meeting):** hike **81.7%** / hold **18.3%** / cut 0%; cumulative vs 375–400: higher **85.4%**. SOFR options (Atlanta Fed, report date 2026-10-01): **87.3%** — gap −1.97pp, aligned, no instrument disagreement. Dec is the live hike.
- **Jan 27, 2027:** hike **38.3%** this meeting / hold **61.7%**; cumulative higher **91.0%**. SOFR options **83.9%** — gap +7.0pp, within 10pp threshold, no flag.
- **Mar 17, 2027 (SEP meeting):** hike **75.3%** this meeting / hold **24.7%**; cumulative higher **97.8%**. No SOFR options row available for Mar 2027; nearest cross-check is Jun 9, 2027 meeting (Atlanta Fed SOFR report): futures 99.3% vs options 82.7% — **16.5pp gap, flagged as instrument disagreement at the far end of the strip**. Treat the Mar 2027 cumulative figure as directionally correct but not instrument-verified.
