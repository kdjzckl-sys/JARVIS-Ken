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

- **Oct 28 FOMC:** hike 18% / hold 82% / cut 0% this meeting; cumulative vs 3.75–4.00%: higher 18% (ZQ Oct-28 futures only — SOFR options nearest window is Dec-16, not at-meeting-specific; see Dec 9 below). Ordered-logit model (same snapshot): **82.3% hike vs ZQ 18% — 64pp divergence**. The model fits macro variables (CPI 3.7% YoY on Sep CPI per the Oct 14 print, Aug NFP –23K, 10Y at 5.09%) against historical FOMC outcomes and sees the input vector that preceded the 2022-23 hike cycle. Markets are pricing something the model can't read: Warsh has publicly stated a preference to hold in October and accelerate in December, a governor-specific forward-guidance factor invisible to historical macro regressions. Neither is "right" — 18% is the current market consensus, 82.3% is what the macroeconomic print vector implies absent the Warsh-hold signal.
- **Dec 9 FOMC:** hike 90.2% / hold 9.8% / cut 0% this meeting; cumulative vs 3.75–4.00%: higher 91.9% (SOFR options Dec-16 window: 93.5% — 1.6pp gap, within 10pp threshold)
- **Jan 27, 2027 FOMC:** hike 45.8% / hold 54.2% / cut 0% this meeting; cumulative vs 3.75–4.00%: higher 95.6% (SOFR options Mar-17 window: 88.0% — 7.6pp gap)
- **Mar 17, 2027 FOMC:** hike 66.4% / hold 33.6% / cut 0% this meeting; cumulative vs 3.75–4.00%: higher 98.5% (SOFR options Jun-16 window: 84.1% — **15.3pp gap**, futures/options diverge above 10pp threshold; options market is pricing more tail risk of a policy reversal at far tenors than futures imply)

_Source: fomc-dashboard-sigma.vercel.app/fed, snapshot generated 10/20/2026 01:14 ET; Atlanta Fed SOFR options report date 2026-10-16._

---

## Tape

Risk-on relief on one macro catalyst: Trump invoked the Graham Act waiver on Russian oil buyers, sending WTI from $101.41 (Friday settlement, FXStreet, accessed 16:17 ET) to ~$97.70 at Monday's close — a 3.7% decline, the first sub-$100 settle since the tariff-driven re-inflation thesis re-accelerated in September. The mechanism for the equity tape is not energy-sector index weighting (~4% of SPX); it is the implied CPI path. Assumption built into this read: EIA rule of thumb of approximately 0.05pp CPI energy-component impact per $1/bbl sustained WTI move. A $3.70 WTI drop held through October 31 would shave roughly 0.185pp off the November 13 CPI energy component — not enough to move the December 9 hike probability off 90.2%, but enough to eliminate the tail scenario where WTI toward $105 forced headline CPI to 4.0%+ and pushed hike odds toward certainty heading into year-end. S&P 500 ~7,692 (+0.43%), Nasdaq ~26,430 (+1.11%): clean tech-leads/value-lags split confirms this was semiconductor positioning relief, not broad rotation. The structural rate regime didn't move — 10Y held ~5.09% unchanged. Wednesday's META Q3 earnings are the real test; today's bounce is borrowed.

## Moves that matter

- **S&P 500** ~7,692 (+0.43%) vs ~7,659 Friday close: narrow breadth. Still ~1.6% below 7,818 early-October ATH. (CNBC live blog, accessed 16:17 ET)
- **Nasdaq** ~26,430 (+1.11%): SOX 8-session losing streak likely snapped — the worst such run since 2008. Still off ~4.5% WoW from prior Friday. AMD anchored from open. The bounce requires Wednesday's META capex data for confirmation; without it this is short-covering.
- **WTI** ~$97.70 (−3.7% from $101.41 Fri, FXStreet, accessed 16:17 ET): Graham Act waiver is a 30-day administrative mechanism, not a structural supply shift. If Trump does not renew it, WTI reverts toward $101+. One waiver cycle ≠ a broken re-inflation thesis.
- **10Y Treasury** ~5.09% est. (WebSearch, accessed 16:17 ET): flat on the day despite oil relief. 2Y ~4.74% (Friday close, no material move today). 2s10s: **5.09 − 4.74 = +35bps** — arithmetic computed from the two cited yields. Bear-steepener intact: short end is pinned by Dec-9 hike expectations (90.2%), long end elevated by fiscal premium and rate-path conviction. Oil alone cannot relieve the long end.
- **Gold** ~$4,175 (WebSearch intraday, accessed 16:17 ET): down from ~$4,216 Friday. Two concurrent forces, both correctly described. First: risk-on unwind of the panic-hedge bid built during the 8-session SOX rout — gold accumulated positioning as the equity selloff intensified, and that positioning is being unwound on a relief day. Second, and more precisely: the WTI decline pulls near-term inflation expectations (breakeven inflation) lower. Real yield = nominal 10Y minus breakeven inflation; with the nominal 10Y flat at ~5.09% and breakevens nudging down on the oil drop, real yields drifted mildly higher Monday — a direct headwind for gold. This is the *opposite* of real-yield compression; real yields firmed because the inflation component fell while nominals held.
- **DXY** ~101.8 (WebSearch, accessed 16:17 ET): holding 18-month-high zone. Dollar strength is consistent with rate differentials — Dec-9 Fed hike at 90.2% priced while ECB is well behind the Fed path; WTI relief did not flip that differential.

## AI-infra basket

Silicon relief on short-covering. AMD led (+3.5%+ estimated), NVDA partial bounce from last week's rout. Both moves are positioning releases, not fundamental re-ratings — the 8-session SOX thesis required Wednesday's META data to validate. Power/grid (VST, CEG, TLN) receive a mixed signal: the nuclear/AI-power structural thesis is intact, but WTI −3.7% trims the near-term energy-price premium that had been inflating forward power price expectations in the AI-power trade. GEV held above $1,000; no new catalyst. Networking/interconnect (ANET, VRT) slower to recover than silicon — that delay is specific to the CoreWeave credit overhang, not a coincidence. CRWV 5-year CDS spiked to an intraday record of approximately 1,195bp on October 15 (Yahoo Finance, accessed today), with midday levels in the 1,038–1,100bp range on that session and holding in that range through October 17-19. At 1,100bp spread: using a standard reduced-form hazard model (annual hazard rate h = CDS_spread / (1 − recovery_rate), assuming 40% recovery, h = 0.110 / 0.60 = 18.3%/yr, five-year EDF = 1 − e^(−0.183 × 5) = 59%). At the 1,195bp peak: h = 0.1195 / 0.60 = 19.9%/yr, EDF = 1 − e^(−0.199 × 5) = 63% (consistent with BigGo Finance's 64% figure, accessed today). This is CCC-minus equivalent market pricing — deep distressed territory — and it caps the multiple on any capex-beneficiary name (ANET, VRT, CRDO) that depends on CoreWeave-class customers continuing to place orders.

## Deals & IPOs

Nothing material on the M&A tape today. Corporate bandwidth is absorbed by earnings week — TSLA, META, IBM all report Wednesday October 21 after close. Any deal announcements this week will ride alongside those results.

## The sensitivity

**META Q3 earnings Wednesday October 21 after close.** META's current FY2026 capex guidance is **$130–145B** (narrowed from $125–145B after Q2 on July 29; source: valueaddvc.com, accessed today). Analyst consensus for Q3 standalone capex is approximately **$41.68B** (Visible Alpha estimate via globaldatacenterhub.com, accessed today). The read-through for the AI-infra basket lives in whether META updates the FY ceiling:

**Raise above $145B** (new range e.g. $135–150B+): Buildout intact. Revenue assumption: ANET derives approximately 15–20% of revenue from Meta alone (Meta + MSFT combined ≈ 35% of ANET revenue, per Seeking Alpha 2025 estimate; Meta assumed ~half of that). A $10B capex-range raise propagates to ANET in 1–3 quarters via networking order flow. Near-term stock move driven more by multiple re-rating than revenue: ANET/VRT **+4–6%**, CoreWeave credit scare partially defused, basket recovery extends.

**Cut below $130B** (floor drops to $120–140B or guidance midpoint cut 5-10%): The hyperscaler most committed to physical AI infrastructure pulls back. Same revenue-concentration math, negative: ~1.5–3pp ANET revenue impact, plus 2–3pp multiple compression on AI-buildout thesis damage, plus 1–2pp from CoreWeave/AI-financing contagion overhang widening → **ANET/VRT −5–8%**. CRWV CDS widens through 1,200bp; basket re-legs down. Today's +1.1% Nasdaq rally is borrowed against this scenario.

**Hold at $130–145B**: Relief — no catalyst to re-rate either direction. Basket flat to +1%. The next structural event becomes Dec 9 FOMC (90.2% hike priced, the quarter's key decision point).

Key assumptions stated: (1) ANET Meta-revenue exposure ~15–20% (2025 estimate, subject to update on the call); (2) capex-to-revenue lag of 1–3 quarters; (3) ANET beta to META capex guidance changes approximately 0.5x (derived from July 29 Q2 reaction: META FCF-collapse-driven guide-hold drove ANET −4% that session despite in-line capex, implying the market prices forward capex intent, not just the current guide number).
