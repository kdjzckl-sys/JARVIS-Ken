---
agent: kenny
query: markets intelligence — post-close, 2026-10-19
date: 2026-10-19
subject: US equity markets
output_type: other
top_number: NDX +1.11% / WTI -3.7% to $97.70 on Graham Act Russian-oil waiver
sensitivity_driver: META capex guide Wednesday AH
data_freshness: 2026-10-19
---

# Markets read — 2026-10-19 post-close

_As of 17:31 ET._

**Fed-meeting odds (FOMC engine DOWN — fallback page snapshot 2026-10-18 17:15 ET, fomc-dashboard-sigma.vercel.app/fed):**
- Oct 28, 2026: hike 16% / hold 84% / cut 0% this meeting; cumulative vs 3.50–4.00% range: higher 16%
- Dec 9, 2026: hike 90.2% / hold 9.8% / cut 0% this meeting; cumulative vs 3.50–4.00% range: higher 90.2%
- Jan 27, 2027: hike 35.8% / hold 64.2% / cut 0% this meeting; cumulative higher 35.8%
- Mar 17, 2027: hike 66.4% / hold 33.6% / cut 0% this meeting; cumulative higher 66.4%

_Note: fomc-dashboard model reaction function contradicts ZQ futures on Oct 28 — model 81.7% hike vs futures 16% (65pp gap). Page states model walk-forward record trails the market-implied baseline; ZQ futures path is source of record. No SOFR options cross-check available (engine down)._

---

## Tape

Monday delivered the calendar-demanded bounce off the worst week since late June (NDX −4.5% last week, largest hedge-fund tech unwind on record per Goldman). The proximate catalyst was Trump signing the Graham Act, which included a Russian oil waiver — WTI −3.7% to ~$97.70, pulling the energy-inflation tail back from the $100+ danger zone for at least one session. Nasdaq +1.11% led; Dow −0.07% and VIX −7.75% to 18.44 read as selective, not euphoric, risk-on. The AI-financing crack (CRWV CDS 1000–1200 bps, VRT/ANET −6–7% last week) is not structurally resolved — this is earnings-season positioning ahead of META/TSLA Wednesday. No major AH prints tonight; the tape hands off to SpaceX and NFLX Tuesday, then the week's real binary: META capex guide Wednesday AH.

## Moves that matter

- **AMZN** $262.45 (+4.98%): Morgan Stanley top-pick upgrade drove the largest single-stock NDX contribution of the session; reloads the hyperscaler capex narrative ahead of Oct 30 AH earnings. (Yahoo Finance, 17:31 ET Oct 19)
- **NVDA** $217.09 (+1.38%) / **INTC** +2.43%: chips bounced, SOX 8-session losing streak (worst since 2008) likely halted; CRWV flat at ~$61 (−0.44%) after −25% last week — AI-financing stress paused, not cleared. (Yahoo Finance, 17:31 ET Oct 19)
- **WTI** $98.24 (Yahoo Finance Dec-26 contract, 17:31 ET) / **Brent** ~$108–109 (Reuters reports): Graham Act Russian-oil waiver took WTI −3.7% from the $101–102 intraday range. Iran structural floor + Saudi breakeven ~$80–84 (IMF Apr-26) make this a one-session relief, not a trend reversal.
- **10Y UST** 5.15% / **2Y** 4.77% / **2s10s** = 5.15 − 4.77 = **+38 bps** bear steepener (Treasury.gov H.15 par yield, Oct 19 close; intraday close-time ticker showed 5.09% per 16:17 state read). Long end flat-to-up with oil falling — market treating the Graham Act waiver as temporary.
- **VIX** 18.44 (−7.75%): fear unwind into earnings week, still elevated vs summer 14s. Risk is pinned on META capex, not macro.
- **Storage** WDC +6.09%, SNDK +5.53% (S&P top 2 gainers, MarketScreener Oct 19): HBM/storage demand signal confirmed; not a macro statement.

## AI-infra basket

Chips bounced (NVDA +1.38%, INTC +2.43%) and storage led (WDC +6.09%), but CRWV flat at $61 is the tell — AI-financing stress is in holding pattern, not resolved. AMZN's +4.98% on the Morgan Stanley upgrade reloads the hyperscaler narrative. Power/grid names (GEV, VST, CEG) had no confirmed data today; the oil drop likely compressed the nuclear-power relative premium that built over the last month. The basket's fulcrum is Wednesday AH: META confirms AI capex commitment → break the financing-stress narrative, CRWV/VRT/ANET rip 5–8%; META signals plateau or FCF-first → retest last week's lows.

## Deals & IPOs

Nscale preparing ~$30B IPO; investors pushing for ~$15B valuation (MarketScreener Oct 19 — unverified). Truist sold $7.7B in unsecured consumer loans to Carlyle Group. No major M&A confirmed today. Tonight's prints (ZION, STLD, WRB) are not market-movers. Calendar: GM earnings pre-open Tue; SpaceX SPCX + NFLX AH Tue; META + TSLA AH Wed.

## The sensitivity

META capex guide (Wednesday AH): guide up or hold → CRWV/VRT/ANET +5–8%, AI-financing stress narrative broken; signal plateau or FCF-first → CRWV is the detonation point, retest of last week's lows. Magnitude: hyperscaler capex guidance revisions historically move the AI-infra basket ±4–6% per 10% capex change.

## Sources

Accessed 2026-10-19 17:31 ET.

1. **Yahoo Finance.** finance.yahoo.com — AMZN, NVDA, INTC, CRWV, WTI (Dec-26), Gold closes. Tier: scraped.
2. **Treasury.gov H.15.** home.treasury.gov — 2Y 4.77%, 10Y 5.15% par yield curve, Oct 19 close. Tier: primary.
3. **MarketScreener.** marketscreener.com — S&P 500 top gainers (WDC +6.09%, SNDK +5.53%), index levels. Tier: scraped.
4. **FOMC dashboard fallback.** fomc-dashboard-sigma.vercel.app/fed — Fed meeting odds snapshot, generated 2026-10-18 17:15 ET. Tier: scraped/fallback.
5. **Reuters / CNBC reports (via subagent).** Brent ~$108–109, Graham Act oil waiver context, Nscale IPO headline. Tier: scraped.
