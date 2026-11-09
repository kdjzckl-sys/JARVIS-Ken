---
title: Markets read — 2026-11-08 open
date: 2026-11-08
agent: kenny
output_type: other
data_freshness: 2026-11-08
---

# Markets read — 2026-11-08 open

_As of 11:46 ET. NYSE closed (Sunday). All levels reflect Friday November 6, 2026 close._

**Fed-meeting odds (ZQ strip via FOMC engine, fomc-engine/engine/cli.py, run 2026-11-08 this session, quote_date 2026-11-06, not stale):**
- Dec 9, 2026: hike 76.09% / hold 23.91% / cut 0% at this meeting; cumulative vs 375-400: higher 76.09% (SOFR options Dec window: 82.35% — gap 6.3pp, within 10pp tolerance)
- Jan 27, 2027: hike 19.91% / hold 80.09% / cut 0% at this meeting; cumulative vs 375-400: higher 80.85% (SOFR options Mar-window on Jan-27 meeting: 79.22% — gap 1.6pp)
- Mar 17, 2027: hike 39.86% / hold 60.14% / cut 0% at this meeting; cumulative vs 375-400: higher 88.48% (no direct SOFR options row for this meeting date)
- Apr 28, 2027: hike 14.14% / hold 85.86% / cut 0% at this meeting; cumulative vs 375-400: higher 90.11% (no direct SOFR options row for this meeting date)

_Source: ZQ futures via FOMC engine (fomc-engine/engine/cli.py), quote_date 2026-11-06. No secondhand FedWatch figures quoted._

---

## Tape

Weekend hold — the week's story closed Friday. October NFP +165K vs ~65K consensus (prior +29K, sharply revised — second consecutive hot print) cemented Dec 9 at 76.09% and pushed 10Y +2bps to 4.863%, now 14bps from the 5% threshold crossed intraday on Sep 19 (state.md: "10Y pulling back from 5.004% to 4.939%"). The tape bifurcated: Nasdaq +1.09% / Russell +0.89% vs. Dow -0.46%, driven by the AI basket snapping back from Thursday November 5's Sanders/AOC Data Center Moratorium Act panic (AMD -12.25% Thu → +11.04% Fri, partial recovery; ANET +7.31%) — a regulatory reversal, not a macro thesis change. VIX closed 25.64, down -9.01% intraday from open but still above 25: elevated vol easing, not risk-on. GEV bled from $821 open to $774.11 close (+0.47% on day, -5.7% intraday) while silicon rallied — the tell that the power/grid leg is structurally capped by the Moratorium Act even on a basket bounce day. Brent $98.32 / WTI $90.83 — the energy component is already loaded into Tuesday's October CPI: Brent averaged ~$106 in October vs ~$95 in September, implying approximately +0.25-0.28pp contribution to headline MoM from gasoline-led energy (derivation in Moves section).

## Moves that matter

- **AMD $449.04 (+11.04%)**: Partial recovery from Thursday's (Nov 5) Moratorium Act panic. AMD fell from roughly $507 intraday pre-announcement to ~$404.40 at Thursday's close (derived: $449.04 ÷ 1.1104 = $404.38); Friday's +11.04% recovers about $44.66 of the $102.62 panic leg — 43.5% retraced, AMD still -11.4% from the pre-announcement level. Data-center revenue +97% YoY is the fundamental; the regulatory ceiling on US-sited capacity is structural, not seasonal. Source: Yahoo Finance, Nov 6 close.
- **ANET $170.80 (+7.31%)**: Physical interconnect names led the basket reversal. Consistent with Aug 4 read where ANET printed its first $3B quarter and then +13% AH — interconnect is the AI buildout's binding constraint. ANET/VRT are less exposed to the Moratorium Act's US-siting jurisdiction: networking fabric ships globally, and their order books aren't tied to the location of any single data-center cluster the way GEV's turbine orders are. Source: Yahoo Finance, Nov 6 close.
- **GEV $774.11 (+0.47%, intraday -5.7%)**: Opened $821, bled to $774.11 close. The November 4 (Wednesday, day after Election Day November 3) sell-off was the first signal: GEV -9% / VST -9.3% / ETN -4% on first committee passage news of the Texas Moratorium clause. November 5 (Thursday) added a second leg — GEV -10.6% that session alongside the AMD Moratorium Act panic — with no recovery. The drift from $821 open to $774.11 close Friday signals continued distribution, not absorption: the market is treating the basket bounce as silicon-only. Source: Yahoo Finance, Nov 6 close.
- **10Y 4.863% / 2Y 4.512% / 30Y 5.264% (2s10s = 4.863% − 4.512% = +35.1bps, computed from cited yields)**: Bear steepener intact; 14bps from the 5% threshold. With Dec hike at 76.09% already priced, additional term premium — not additional hike pricing — is the marginal driver that closes the gap to 5%. SOFR options at 82.35% for the Dec window vs. ZQ at 76.09% confirms the market is not bifurcated on whether a hike happens, only on when the terminal gets there. Source: mortgagenewsdaily.com, Nov 6 close.
- **Brent $98.32 / WTI $90.83 (+0.34%)**: Brent -11% wk on Iran deal talks, but October's energy CPI input is already locked. Brent averaged ~$106 in October vs ~$95 in September (+$11/bbl, +11.6% MoM). EIA pass-through: retail regular changes by roughly $0.025/gal per $1/bbl crude move → +$0.275/gal on a ~$3.75/gal September base ≈ +7.3% MoM retail. Gasoline is 3.17% of the CPI basket — direct contribution: 7.3% × 3.17% ≈ +0.23pp. Fuel oil/distillates (~0.3% weight, similar crude pass-through): +0.03pp additional. Natural gas and electricity don't reprice proportionally to crude at a one-month lag, so their contribution is minimal here. Total energy headline contribution: ~+0.25-0.28pp to October CPI MoM. That math loads the headline number regardless of what core does. Source: Yahoo Finance Nov 6 close; BLS CPI basket weights 2026 schedule; EIA crude-to-gasoline rule of thumb.
- **VIX 25.64 (-9.01% on day)**: Still above 25. The Aug 12 session (last CPI relief day, core +0.2% in-line) compressed VIX from ~16 to 14.48. Current VIX at 25.64 implies materially more two-tailed risk priced into Tuesday. Source: Yahoo Finance, Nov 6 close.

## AI-infra basket

Broadly bid on Friday snap-back (NVDA +2.78%, VRT +3.47%, ANET +7.31%, AMD +11.04%, AVGO +0.74%). The divergence to watch: GEV underperformed all session and bled intraday while silicon rallied. The key distinction is what the Moratorium Act actually restricts. The bill targets data-center SITING in the US — it limits where new large-scale AI compute facilities can be built on US soil. That directly impairs power/grid companies (GEV, VST, CEG, ETN, PWR) whose revenue is tied to US-sited generation and electrical infrastructure; a hyperscaler that can't build in Texas still can't unplug a GEV turbine order and ship it to Ireland. Silicon and networking names are less directly exposed: NVDA and AMD sell chips to whoever builds wherever, and AI demand can and would relocate to non-US sites if US permitting becomes prohibitive — their silicon revenue is portable in a way that GEV's contracted generation capacity is not. ANET and VRT (physical interconnect, not siting-dependent) led the basket because their capex exposure is to networking fabric, not data-center locations. The November 4 post-election precedent is now the base case if the bill advances: GEV -9% / VST -9.3% on first committee news. At $774, GEV is already -6% from the week's high — partial pricing, not full committee-vote pricing.

## Deals & IPOs

Nothing material for November 8, 2026 (Sunday). No confirmed new announcements. Source: agent research, Nov 8, 2026.

## The sensitivity

October CPI Tuesday 8:30 ET — three scenarios (Bloomberg survey median: 0.2% core MoM, 0.3% headline MoM; headline loaded by the Oct energy contribution at ~+0.25-0.28pp derived above):

**Hot (core ≥0.3%, 0.1pp above consensus):** 10Y to 4.98-5.01%, +12-14bps from current 4.863%. Basis: Aug 12 in-line print (core +0.2%) produced −8bps on 10Y, confirming symmetry: 4.863% − 0.080% = 4.783% in an in-line scenario. A 0.1pp above-consensus miss inverts the relief bid and adds ~4-6bps of incremental term premium repricing: net move from current = approximately +12-14bps → 4.863% + 0.130% = 4.993%, inside 4.98-5.01%. Sep 19 confirms the threshold: "10Y pulling back from 5.004% to 4.939%" — a hot CPI and the 5% re-rating are the same trade. AI basket impact: Nasdaq NTM P/E at ~28× with AI basket effective rate duration of ~20yr (terminal-value dominated); a 25bp parallel shift compresses the multiple by 28 × 0.0025 × 20 = 1.40× P/E turns; at 12-14bps the compression is 12/25 to 14/25 of that = 0.67-0.78× turns ≈ −2.4-2.8% from multiple compression alone; add vol risk premium in a VIX 25.64 regime ≈ −4-6% AI basket total. Nasdaq gives back Friday's snap-back. AMD $449 → $422-432, ANET $170 → $160-163.

**Base (core 0.2%, in-line with consensus):** 10Y holds near 4.863% → 4.783% on relief; Dec hike holds at 76.09%; tape follows the Aug 12 script — SPX +0.3-0.5%, Nasdaq +0.5-0.8%. AI basket extends Friday's recovery: NVDA/AMD/ANET carry, GEV tests the $821 intraday open level (the ceiling until Moratorium Act resolves). This is the scenario where AMD's +11.04% partial recovery proves durable.

**Cool (core ≤0.1%, 0.1pp below consensus):** 10Y −10-15bps from current 4.863% → ~4.713-4.763%. Dec hike unwinds 10-15pp from 76.09% to 61-66% — Aug 7 analog: NFP −23K miss took hike odds from 52% to 44% in one session over comparable magnitude surprise; CPI is an equivalent shock channel on comparable magnitude. AI basket +3-5%: Aug 12 in-line session showed CRDO +5.4% / CEG +2.9% / AMD +3.02% on 0.2% in-line; below-consensus adds the full extension leg.

Moratorium Act is the structural flip beneath CPI — a committee vote this week (regardless of CPI print) reprices the power/grid leg −8-12% independent of the inflation result. Basis: November 4 (Wednesday post-Election Day) GEV −9% / VST −9.3% / ETN −4% on first committee passage news; November 5 (Thursday) extended: GEV −10.6% that session alongside the AMD Moratorium Act panic — two separate legs confirming persistence, not a single-day spike. From $774 current, a formal committee vote reprices GEV toward $685-710, VST/CEG proportionally. Silicon (NVDA, AMD, ANET) absorbs a committee vote at −1-3% by comparison — not the primary target, since their revenue is not siting-dependent.
