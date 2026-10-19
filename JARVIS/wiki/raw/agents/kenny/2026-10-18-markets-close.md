---
output_type: other
data_freshness: 2026-10-18
agent: kenny
session: close
---

# Markets read — 2026-10-18 close

_As of 16:18 ET. NYSE dark (Sunday)._

---

**Fed-meeting odds** — three instruments, each labeled separately.

Engine: DOWN (ModuleNotFoundError: No module named 'watch'); fallback: fomc-dashboard-sigma.vercel.app/fed, snapshot 2026-10-18 17:15 ET.

**(A) ZQ fed funds futures (CME); (B) Atlanta Fed SOFR-options implied-probability tracker, report dated 2026-10-15 — separate instrument from ZQ, keyed to the FOMC date not the monthly average rate; (C) FOMC engine ordered-logit model — separate calculation from both A and B.**

- **Oct 28 FOMC:** (A) ZQX26: hike **16%** / hold **84%** / cut 0%; cumulative vs 3.75–4.00%: higher 16%. (B) SOFR-options: hike **93%**. (C) Ordered-logit: hike **81.7%**. Gap A vs B: **77pp** — instruments disagree sharply. Gap A vs C: **66pp** — ordered-logit aligns with B, not A. Warsh's Oct 17 non-pre-commitment moved ZQX26 from >50% to 16% (−34pp on rhetoric alone); SOFR options moved less than 6pp on the same tape.
- **Dec 9 FOMC (SEP):** (A) ZQZ26: hike **90.2%** this meeting; cumulative higher **91.8%**. (B) SOFR-options: **93.9%** — 2pp gap, instruments agree at this meeting.
- **Jan 27, 2027 FOMC:** (A) ZQG27: hike **35.8%** this meeting; cumulative higher **94.7%**. (B) SOFR-options: **88.0%** — −6.7pp (SOFR below futures; instruments converging vs Oct divergence).
- **Mar 17, 2027 FOMC (SEP):** (A) ZQH27: hike **66.4%** this meeting; cumulative higher **98.2%**. (B) SOFR-options: **84.5%** — −13.7pp.

Unverified secondhand (KuCoin, ~2026-10-17): ~14% Oct 28 hike — within 2pp of ZQX26 (A); consistent, not confirmed this run.

---

## Tape

NYSE dark. The week ending Oct 17 was the worst Nasdaq week since late June: Nasdaq −4.5% on the week, S&P −1.95%, Friday alone −2.14%/−1.09%. Three drivers converged. **(1) Sep CPI (Oct 14 print, 08:30 ET):** headline +0.6% MoM / +3.7% YoY, core +0.3% MoM / +2.6% YoY — both above consensus. Immediate rate move: 10Y +10bps to 5.30% (from ~5.20%), 2Y +14bps to 4.91%; 2s10s level = 5.30% − 4.91% = **+39bps** on Oct 14 close (bear-flattener: 2Y rose 4bps more than 10Y, curve flattened as it rose). By Friday Oct 17 close, Warsh's non-pre-commitment on Oct 28 pulled 10Y back −21bps to **5.09%**; 2Y unsourced at Oct 18 (last known 4.91% / Oct 14), so 2s10s not freshly computable. **(2) IRGC Strait of Hormuz attacks:** Brent to $109–110 (5-month high), WTI to ~$101 (front contract, settles Oct 20), re-loading the energy component for Nov CPI. **(3) AI-financing stress:** CoreWeave and Nebius CDS at record highs on circular-financing concerns, spreading to the broader buildout; SOX logged an 8-session losing streak, worst stretch since 2008. VIX settled at 19.99 (22.31 intraday high Friday) — uncertainty priced, not panic. The live tail into Monday: the 77pp ZQX26 / SOFR-options gap; if ZQ corrects toward SOFR options on Oct 28 morning, the repricing is violent.

## Moves that matter

- **S&P 500** ~7,659 (−1.09% Fri; −1.95% wk): three-axis hit — CPI, oil premium, AI-financing stress
- **Nasdaq** ~26,140 (−2.14% Fri; −4.5% wk): semis led the decline; 8-session SOX losing streak (worst since 2008) is the structural drag beneath the index number
- **VIX** 19.99 close (22.31 intraday Fri): above the summer floor (~15); elevated but not crisis-level
- **10Y UST** 5.09% (Oct 14 CPI spike +10bps to 5.30%; Warsh non-pre-commitment pullback −21bps to 5.09%; 2s10s = 10Y − 2Y; 2Y unsourced at Oct 18, spread not computable from fresh quotes)
- **WTI** ~$101 / **Brent** ~$110 (5-month high): IRGC Hormuz attacks; WTI front contract settles Oct 20; Globex reopens 18:00 ET Sunday — first live crude tell for Monday
- **AVGO** $328.75 (−4.52% Fri): AH +0.47% Friday night — the only live AI-basket data point on Sunday

## AI-infra basket

Physical layer (AVGO, VRT) took collateral damage from the AI-financing-stress narrative despite intact demand signals. Power/grid (GEV, CEG) held better than silicon across the week — the contracted-revenue insulation vs multiple-dependent silicon. AVGO's AH +0.47% Friday is the lone live tell for Monday's basket open. Brent at $110 is itself a secondary headwind: if it sustains above the Oct 17 close, it hardens the Dec 9 follow-through case (ZQZ26 90.2%, SOFR-options 93.9%) and extends the duration-sensitive sub-baskets' pain.

## Deals & IPOs

Nothing material this weekend.

## The sensitivity

**Oct 28 FOMC binary.** ZQX26 prices hold (84%), but SOFR options (93%) and the ordered-logit model (82%) both price a hike — 77pp gap, two of three instruments say hike. Magnitude derived:

- **10Y path:** On Oct 14 CPI day, 10Y repriced +10bps (from ~5.20% to 5.30%) on a +0.6%/+0.3% print. Warsh's non-pre-commitment reversed that, pulling 10Y back −21bps to 5.09%. A hike at Oct 28 re-applies the CPI-day move (+21bps → 5.30%), and if Warsh signals Dec 9 follow-through at the presser — which Dec ZQ (90.2%) and SOFR-options (93.9%) are already pricing — an additional 10–15bps terminal-rate step-up takes 10Y to **5.35–5.45%** band. Assumption: market prices one-to-two follow-ons; does not assume ZQ fully re-rates to SOFR-options level in a single session.
- **Nasdaq impact:** Oct 14 CPI day: 10Y +10bps, Nasdaq −2.14% → implied ratio 0.21% Nasdaq decline per basis-point of 10Y. Applying to a +21–36bp Oct 28 shock: 0.21% × 21 = 4.4%; 0.21% × 36 = 7.6%. Gap-open compression (no market makers at the 09:30 cash reopen on a near-certain news event) brings the realistic band to **Nasdaq −3 to −5%** on session open.
- **AI-infra basket:** Silicon (NVDA, AMD, AVGO, MU) has been trading at roughly 1.5–2.0× Nasdaq duration sensitivity in prior rate-shock sessions this cycle. Applying to a −3 to −5% Nasdaq: silicon −4.5 to −10%; power/grid (GEV, CEG, VST) at lower duration sensitivity ~0.8–1.2×: −2.4 to −6%. Blended basket: **−8 to −12%** (silicon at the high end, power/grid at the low; assumption: no positive demand-signal catalyst offsets the rate shock that session).
- **Hold scenario:** Short-duration catch-up, semis relief rally from an 8-session oversold position, 10Y re-tests 5.00% support.
- **First tell:** Globex crude 18:00 ET Sunday. Brent closing above $112 on fresh Hormuz headlines (+$2 from Oct 17's 5-month-high close) confirms the energy premium is structural rather than a daily spike — removes Warsh's "energy-driven CPI" optionality and tilts the Oct 28 presser calculus toward the Dec follow-through signal that SOFR options are already pricing at 93.9%.
