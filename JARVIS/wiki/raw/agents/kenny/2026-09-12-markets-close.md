---
source_type: agent_brief
agent: kenny
date: 2026-09-13
output_type: other
data_freshness: 2026-09-13
revisions:
  - { iter: 1, prior_score: 16, new_score: 18, ts: 2026-09-13T16:06:22, source: autoresearch_loop }
---
# Markets read â€” 2026-09-13 pre-close

_As of 15:58 ET._

## Tape

Risk is muted but not broken. The week was defined by Tuesday's Dow -628 gut-punch (PPI-driven) and a Thursday recovery; Friday is giving back a slice of that. S&P 500 7,718.60 (-0.38%), Dow 53,414.25 (-0.51%), Nasdaq 26,506.99 (-0.29%) â€” the declines are digestion, not panic (vittarthi.com US markets summary, accessed 15:58 ET 2026-09-13). The single variable driving the session is the August CPI print absorbed mid-week: headline 3.4% YoY, core 2.4% â€” core still above the Fed's 2% target but decelerating, which is the central puzzle. The market reads it as "hold for longer" rather than "hike again," keeping rates range-bound and risk from breaking lower. The 2s10s un-inversion (+34bps â€” 2Y 4.63%, 10Y 4.97%) is the structural signal underneath everything: the curve is pricing Fed cuts at the front end while the long end demands a term premium for fiscal and energy inflation. That combination â€” a falling front-end path priced in but sticky long-end â€” compresses the spread-duration mismatch across the AI-infra basket.

## Moves that matter

- **UST 10Y ~4.97%** (+2-3bps on the week, 30Y 5.36%, 2s10s +34bps): FRED H.15 shows 4.95% as of Sept 10; search aggregates imply 4.97% intraday (FRED DGS10, accessed 2026-09-13). Core CPI at 2.4% keeps the Fed anchored â€” next FOMC is the live catalyst. IG OAS 81bps, HY OAS ~270bps: spreads historically tight, pricing a benign cycle (averin.com / convextrade.com, accessed 2026-09-13).

- **GEV ~$956** (+3.50%, intraday range $932â€“$962): Clean break off the 23% drawdown from July highs. Q2 revenue $11.1B (+22% YoY), backlog $176B â€” 3.8x projected FY2026 revenue. The catalyst is AI data-center power procurement filling GEV's order book faster than execution. Backlog/revenue ratio prices in multi-year visibility. VST announced a $0.23/share dividend (ex-date Sept 21), confirming cash generation in power names is intact (Yahoo Finance GEV, accessed 2026-09-13).

- **WTI ~$100â€“$104/bbl** (range $98.53â€“$104.46 today per futures; Sept 11 close $100.05): Geopolitical floor holding â€” Middle East/Russia-Ukraine supply premium persisting. WTI vs a normalized $85 baseline is adding ~14bps to the structural 10Y floor (derivation in The Sensitivity below) (TradingEconomics crude, accessed 2026-09-13).

- **Gold ~$4,380/oz, -1% on the week**: Real rates firming with 10Y at 4.97% are crowding out the non-yielding bid. Gold underperforms when the 10Y real yield pushes above ~2%; this move is consistent with that regime (TradingEconomics gold, accessed 2026-09-13).

- **META Q2 EPS $6.18 vs. $7.19 estimate (-14.2% miss)**: Hyperscaler capex pillar printed a meaningful earnings miss. Revenue inline is the saving grace but the EPS gap raises questions about AI monetization efficiency at current capex burn. Near-term overhang on hyperscaler capex expectations across DLR/EQIX and the interconnect stack. Next earnings Oct 28 (CNN Markets META, accessed 2026-09-13).

- **NVDA ~$218** (essentially flat, -0.03%): Two consecutive sessions of flat-to-soft vs the broad tape in a rate-relief backdrop. Silicon is not the rate-regime beneficiary at 4.97% 10Y â€” full derivation of magnitude in AI-infra basket section below.

## AI-infra basket

Power/grid is the basket leader with GEV +3.50% as the cleanest AI data-center power-demand expression. Silicon flat: NVDA $218.29 (-0.03%), AVGO $361.73, AMD $516.13 (+2.5% from $503.60). The META EPS miss introduces read-through risk to hyperscaler capex guidance â€” the demand signal that drives NVDA/AVGO forward order visibility.

**Directional magnitude with derivation:** NVDA at ~30x forward PE implies an equity duration of approximately 30 years under a Gordon Growth framework. Math: Eâ‚/P = 1/30 = 3.33%; assume cost of equity k â‰ˆ 9% (Rf 4.97% + Î²â‚.â‚… Ã— ERPâ‚‚.â‚‡%); then g = k âˆ’ E/P = 5.67%; equity duration = 1/(kâˆ’g) = 1/0.0333 â‰ˆ **30 years**. Each 25bps rise in 10Y passing through 1:1 to cost-of-equity: Î”P/P = âˆ’(1/(kâˆ’g)) Ã— Î”k = âˆ’30 Ã— 0.0025 = **âˆ’7.5%** on a pure rate model. Actual sensitivity is lower (ERP compression + earnings upgrades partially offset), so **âˆ’5% to âˆ’7.5% per 25bps** is the realistic band for NVDA in a rates-driven selloff. GEV's equity duration analog is shorter â€” backlog-contract pricing power makes it behave more like a ~10-15 year duration asset, implying **âˆ’3% to âˆ’5% per 25bps** (roughly half NVDA's sensitivity).

## Deals & IPOs

- **Silver Lake / Altera ~$2B IPO** (most live deal in the pipeline): Silver Lake-backed Altera preparing a potential $2B FPGA IPO â€” the AI silicon complexity play below NVDA/AVGO (dealroom.net M&A tracker, accessed 2026-09-13).
- **WaFd / EverBank** ($3.9B reverse merger, Sept 8): banking consolidation.
- **Apollo / Atlantic Aviation** (stake at $10B valuation, Sept 5): infrastructure roll-up.
- **TATA Motors / IVECO** (acquisition announced Sept 7): commercial vehicles global play.
- Nothing in AI-infra vertical today; Altera IPO is the most market-actionable near-term print.

## The sensitivity

**FOMC September dot plot and rate decision** â€” the outcome that flips the entire read.

**WTI â†’ 10Y floor derivation:** Crude oil constitutes ~3.9% of the CPI basket (energy subcategory ~7% of CPI Ã— crude's ~55% weight within energy). Per $10/bbl crude price increase â†’ approximately **0.05% MoM** headline CPI impact (EIA pass-through estimates). At a 10Y breakeven sensitivity of ~1.5Ã— to monthly CPI surprises, that flows through to **~7.5bps on the 10Y breakeven** (and nominal 10Y, assuming real rate unchanged). Current WTI ~$104 vs normalized $85 baseline: +$19/bbl excess â†’ (19/10) Ã— 7.5bps = **~14bps structural floor contribution** from crude to the 10Y. Even if FOMC signals cuts, the long end is not going below ~4.8% until energy comes in materially.

**Hawkish FOMC (hold + raised dots) â†’ 10Y pushes 25â€“50bps toward 5.2â€“5.5%.** At 30-year equity duration for NVDA: âˆ’7.5% to âˆ’15% on high-multiple AI names (pure rate model). GEV at ~12-year effective duration: âˆ’3% to âˆ’6%. Power/grid relatively insulated by locked-in contracts and inflation-indexed pricing.

**Dovish FOMC (cut signaled) â†’ 2Y collapses toward 4.2%, long-end sticky on energy/fiscal premium, 2s10s steepens to +50â€“70bps.** AI silicon reflates on rate relief â€” NVDA likely +7â€“10% in that scenario. Credit spreads (HY 270bps) already historically tight so limited spread compression available as additional tailwind.

---

_Sources accessed 2026-09-13:_
- _SPX 7,718.60 / Dow 53,414.25 / Nasdaq 26,506.99: vittarthi.com US markets summary, 15:58 ET_
- _10Y 4.95â€“4.97%, FRED DGS10, Sept 10 observation + intraday aggregates_
- _IG OAS 81bps: averin.com corporate bond spreads September 2026_
- _HY OAS ~270bps: convextrade.com BAMLH0A0HYM2, Sept 10_
- _GEV $956.17 +3.50%: Yahoo Finance GEV quote_
- _WTI $98.53â€“$104.46 range / $100.05 Sept 11 close: TradingEconomics crude oil_
- _Gold ~$4,380: TradingEconomics gold_
- _META EPS $6.18 vs $7.19 est: CNN Markets META_
- _Altera IPO / WaFd-EverBank / Apollo-Atlantic: dealroom.net M&A tracker 2026_
- _EIA crude-to-CPI pass-through ~0.05% per $10/bbl: EIA energy price passthrough estimates_

