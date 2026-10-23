---
agent: kenny
query: Markets Intelligence pre-close read 2026-10-23
date: 2026-10-23
subject: US equity / rates / oil / AI-infra basket
output_type: other
top_number: WTI $103.42 +4.0%; 10Y 4.984%; S&P 7,631 -0.41%
sensitivity_driver: WTI sustained >$100 → Nov CPI → 10Y 5.15-5.20%; secondary: Oct 28 FOMC ZQ/engine 76pp divergence
data_freshness: 2026-10-23
---

# Markets read — 2026-10-23 pre-close

_As of 15:03 ET._

**Fed-meeting odds (fallback snapshot, fomc-dashboard-sigma.vercel.app/fed, generated 2026-10-23 00:52 UTC; engine CLI timed out this run):**
- Oct 28 FOMC: hike 8.0% / hold 92.0% / cut 0.0% this meeting; cumulative vs 375–400: higher 8.0% (ZQ fed funds futures). Engine reaction-function: hike **84.4%** / hold 15.6% — **76pp ZQ/engine divergence** (widened from 68pp yesterday). No options_check row for Oct window.
- Dec 9 FOMC (SEP): hike 76.1% / hold 23.9% / cut 0.0%; cumulative higher 78.0% (SOFR-options Dec-16 window: 95.5% — **17.5pp gap, flagged** per spec). Engine: 95.4%.
- Jan 27 FOMC: hike 31.9% / hold 68.1% / cut 0.0%; cumulative higher 85.0% (SOFR-options Mar-17 window: 90.2% — 5.2pp gap).
- Mar 17 FOMC (SEP): hike 53.1% / hold 46.9% / cut 0.0%; cumulative higher 93.0% (SOFR-options Jun-16 window: 86.3% — 6.7pp gap).

---

## Tape

Oil is driving the pre-close window. WTI +4.0% to $103.42 — catalyst unconfirmed (Reuters blocked this run; Middle East escalation consistent with Brent $109–111 floor from yesterday's close) — together with AT&T -7.2% on earnings are pinning DJIA -1.10% against a Nasdaq that's nearly flat (-0.10%). Risk is offered but not breaking: VIX 20 (+5.1%), not dislocating. Market participants are positioning into a five-day gauntlet — FOMC Oct 28 (ZQ futures 92% hold), GOOGL earnings Oct 28, AMZN earnings Oct 29 — and anyone who wants to be clean heading in is getting there in this power hour. Gold -1.2% to $4,011 is the tell: not a risk-off flight, but real-rate pressure as the 10Y re-probes 5% (4.984%, +3.1bps). UMich final October sentiment 48 (prior 46.3) — improved but sub-50 still signals deeply weak consumer. The MOC imbalance direction is unclear this run, but the selling pressure is concentrated in Dow cyclicals and financials, not broad-based.

## Moves that matter

- **WTI $103.42 (+3.97%, Yahoo Finance, ~14:54 ET):** Unconfirmed catalyst (Reuters blocked); Middle East escalation most likely, consistent with prior session Brent $109–111. Re-crossing $103 from ~$99–100 at yesterday's close loads the Nov CPI energy component. BLS energy weight ~7% (gasoline ~3.6%); $3–4/bbl persistent elevation ≈ +0.03–0.04pp MoM CPI contribution.
- **AT&T (T) ~-7.2% (Yahoo Finance, ~15:00 ET):** Earnings-driven (exact catalyst unconfirmed — unverified). Primary Dow drag alongside BLK.
- **LLY $1,265.79 (-3.13%, Yahoo Finance, 15:04 ET):** Watchlist laggard; catalyst unconfirmed — GLP-1 competitor dynamics or portfolio rotation (unverified). -$41 on a $1,307 close is a meaningful draw for the highest-beta pharma name in the book.
- **BLK $1,117.06 (-1.78%, Yahoo Finance, 15:02 ET):** Rate-repricing pressure as 10Y probes 5% again. No fresh catalyst; consistent with asset-manager/financial selling into higher real rates.
- **10Y 4.984% / 30Y 5.31% (+3.1bps / +2.0bps, Yahoo Finance, ~15:00 ET):** Mild bear-steepener. 2s10s ≈ +33.4bps (computed: 4.984% − 4.650% = 0.334%; 10Y: Yahoo Finance intraday; 2Y: Treasury.gov par curve Oct 22 close). Day's direction partially reverses yesterday's -10–15bps bull-flattener; curve slowly re-steepening as oil re-loads inflation expectations.
- **Gold $4,010.80 (-1.22%, Yahoo Finance, ~14:53 ET):** When oil spikes AND gold falls simultaneously, the regime is cost-push inflation input — not geopolitical safe-haven. The market is reading WTI as a CPI fuse, not a flight.

## AI-infra basket

NVDA $211.70 (-0.24%) and GEV $819.23 (-0.99%) are essentially flat — stabilization after GEV's two-session -$107 collapse from TSLA's $20B capex cut (GEV was $925.92 on Oct 21 close, now $819). VST $139.40 (-1.02%). No basket recovery, but no extension of yesterday's carnage either. META announced a non-voting share structure to fund AI expansion today (stock -0.65%, market skeptical; Wells Fargo cut PT post-Q3, citing $250B capex in 2027). GOOGL (Oct 28) and AMZN (Oct 29) capex guides are the next sorting mechanism — the market needs to know whether hyperscaler spend is accelerating or being deferred à la TSLA.

## Deals & IPOs

META's non-voting share class is today's structural equity story — a read-through on how hyperscalers plan to finance the $130–250B/year AI capex cycle without diluting control. No major M&A closings confirmed this run. Crown Castle (CCI) +10.3% (catalyst unconfirmed — earnings beat or deal restructuring likely, unverified). Nothing else material in the deal tape this session.

## The sensitivity

WTI sustained above $100 into the FOMC window → Nov CPI +0.3–0.4% MoM → 10Y to 5.15–5.20% → AI basket -5–8% additional leg. The secondary flip is the Oct 28 FOMC: ZQ futures price 92% hold, but the fallback engine model sees 84.4% hike — 76pp divergence, wider than the 68pp gap from yesterday's midday-2 read. SOFR options for the Dec 9 window (95.5% cumulative higher vs ZQ 78.0%) are the instrument-level confirmation that the futures market is underpricing the tightening cycle at the front. If Warsh surprises on Oct 28, the front end reprices in a single session. If he holds, oil is the only remaining fuse — and it's already lit.

## Sources

Accessed 2026-10-23 ~15:03 ET.

1. **Yahoo Finance.** finance.yahoo.com — S&P 500, Nasdaq, Dow, Russell 2000, VIX, TNX, TYX, FVX, IRX, GC=F, CL=F, DX-Y.NYB, GEV, NVDA, LLY, META, BLK, VST, MRK, AMZN, GOOGL. Tier: secondary (real-time delayed).
2. **US Treasury Daily Yield Curve.** home.treasury.gov — 2Y/5Y/10Y/30Y Oct 22 close. Tier: primary.
3. **FOMC fallback dashboard.** fomc-dashboard-sigma.vercel.app/fed — snapshot generated 2026-10-23 00:52 UTC; engine CLI timed out. Figures labeled as snapshot. Tier: fallback per engine spec.
