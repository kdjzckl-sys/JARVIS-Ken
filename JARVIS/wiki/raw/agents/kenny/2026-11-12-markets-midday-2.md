---
agent: kenny
query: Markets Intelligence autonomous midday-2 read
date: 2026-11-12
subject: US markets — NVDA CEO departure, 10Y 5.11%, AI-basket rotation
output_type: other
top_number: 10Y 5.11% (+11bp, above 5% threshold)
sensitivity_driver: 10Y sustained above 5.15% (Waller 50bp language)
data_freshness: 2026-11-12
---

# Markets read — 2026-11-12 midday

_As of 14:01 ET._

**Fed-meeting odds (source: fomc-dashboard-sigma.vercel.app/fed fallback, snapshot 10/27/2026 — stale, pre-Nov-10 CPI; engine path unavailable this run):**
- Dec 9, 2026: hike 78.9% / hold 21.1% / cut 0% this meeting; cumulative vs 4.00%: higher 78.9% (futures-based; snapshot 10/27/2026). **Note: pre-Nov-10 CPI — likely understates current hike probability. First midday read today (11:55 ET) cited 86-95% consensus.**
- Jan 27, 2027: hike 37.1% / hold 62.9% / cut 0% this meeting; cumulative: higher 88.3% by Jan 27 (snapshot 10/27/2026).
- Mar 17, 2027: hike 66.4% / hold 33.6% / cut 0% this meeting; cumulative: higher 96.1% by Mar 17 (snapshot 10/27/2026).

---

## Tape

Risk-off with a rotation subplot. Jensen Huang's resignation has been the day's organizing event since the open — NVDA printed -13% at the bell, pared to -5.2% by 14:01 ET, and the AI basket has split cleanly: NVDA -5.2%, while AVBO +5.4%, AMD +4.7%, ANET +4.4% absorb the implied hyperscaler order-rotation thesis. Rates are the second variable: 10Y hit 5.11% (+11bp), breaking through the 5% threshold after hot Oct CPI (+0.4%/+0.3% core, Nov 10) and an NFP 165K print cemented a Dec 9 hike. Russell 2000 -1.06% underperforms sharply — small-cap is the first casualty of a 5.11% 10Y. Gold -2.82% confirms this is a real-yield repricing session, not a flight-to-safety trade.

## Moves that matter

- **NVDA 164.69 (-5.20%)**: Jensen Huang resigned; Colette Kress is interim CEO. NYT linked exit to alleged intelligence-asset exposure; DOJ has multiple probes (antitrust + SMCI). Bernstein cut to $200/Market-Perform. Pared from -13% open on relief that the company is operational, but the CEO vacuum is a live overhang. 606.9M shares traded vs 131.1M average. (Yahoo Finance, 14:02 ET)
- **10Y 5.11% (+11bp)**: crossed the 5% psychological threshold. Hot Oct CPI (+0.4% headline/+0.3% core) + NFP 165K combo locks Dec 9. Waller open to 50bp. 30Y at 5.44% (+8bp). 5Y 4.95% (+12bp). 5Y10s spread = 5.11-4.95 = +16bp. 2Y unavailable as yield this run. (Yahoo Finance bonds, ~14:01 ET)
- **Gold (GC=F) 3,887.50 (-2.82%)**: real-yield compression from 5.11% 10Y dominates. Rate environment is the master variable — not safe-haven demand. (Yahoo Finance commodities, 13:44 ET)
- **Russell 2000 2,816.21 (-1.06%)**: 10Y at 5.11% hits small-cap duration-and-credit harder than large-cap. Cleanest signal that rate repricing, not NVDA, is the structural driver today. (Yahoo Finance, 14:02 ET)
- **AVGO 363.84 (+5.39%)**: NVDA vacuum rotation — hyperscalers diversifying custom-silicon sourcing. AMD +4.69%, ANET +4.39% same read-through. Physical layer (VRT +2.09%, GEV +1.84%, CEG +1.82%) bid independently of NVDA. (Yahoo Finance, 14:02 ET)
- **WTI 88.22 (+1.95%) / Brent 95.24 (+2.67%)**: oil bid. No confirmed single headline; Brent at $95 approaching prior CPI-fuse levels. (Yahoo Finance commodities, 13:44 ET)

## AI-infra basket

Split thesis confirmed intraday: NVDA is the loser, the rest of the picks-and-shovels layer is green. AVGO and AMD are the direct NVDA-disruption beneficiaries — hyperscalers accelerating custom-silicon build-out reduces NVDA single-vendor dependence. ANET +4.4% and VRT +2.1% benefit because networking and power demand is capex-committed regardless of GPU vendor. GEV +1.84% is the cleanest contracted-revenue name — no NVDA correlation. Anthropic IPO (expected pricing Nov 18, reportedly multiple-times oversubscribed, Google ~$10B commitment per GuruFocus 14:01 ET) is the AI-capex confidence signal: the cycle is not disrupted by one CEO departure.

## Deals & IPOs

- **Anthropic IPO**: multiple times oversubscribed per Bloomberg (via Yahoo, 1 day ago); Google reportedly committed ~$10B (GuruFocus, ~14:01 ET); expected pricing Nov 18 (unverified — AI-generated Yahoo summary, not independently confirmed).
- **Blackstone + Pfizer**: Blackstone backing Pfizer obesity push with $1.5B fund (Pharmaceutical Technology, ~12:00 ET).
- **Fractile (UK chip startup)**: $720M at $7B valuation (Verdict, ~06:00 ET) — inference-silicon war continues at the private level.

## The sensitivity

**10Y sustained above 5.15%** is the flip. That level would trigger another leg of small-cap selling, slow NVDA's recovery, and pressure the AVGO/AMD multiple that absorbed today's rotation bid. Fed Governor Waller's open-to-50bp comment is the near-term catalyst. At 5.11% now, 4bp to the threshold. If Waller or another Fed speaker sharpens the 50bp language before the Dec 9 meeting, 10Y 5.15-5.20% + SPX retest toward 7,500-7,550 is the sequence.

## Sources

Accessed 2026-11-12 ~14:02 ET.

1. **Yahoo Finance markets overview.** https://finance.yahoo.com/markets/ — indices, FX, VIX. Tier: scraped.
2. **Yahoo Finance bonds.** https://finance.yahoo.com/markets/bonds/ — 5Y, 10Y, 30Y yields. Tier: scraped (noted delayed).
3. **Yahoo Finance commodities.** https://finance.yahoo.com/markets/commodities/ — gold, WTI, Brent, copper (stamped 13:44 ET). Tier: scraped.
4. **Yahoo Finance quote pages.** Individual tickers: GEV, BLK, MRK, LLY, NVDA, AVGO, AMD, ANET, VRT, CEG, VST, MSFT, META, GOOGL, AMZN. Tier: scraped.
5. **Yahoo Finance NVDA live blog.** https://finance.yahoo.com/technology/live/nvidia-live-updates-jensen-huang-ousted-cfo-colette-kress-to-serve-as-interim-ceo-165956717.html — Huang resignation details, DOJ probes, analyst cuts. Updated 13:47 ET. Tier: scraped.
6. **FOMC dashboard fallback.** https://fomc-dashboard-sigma.vercel.app/fed — stale snapshot 10/27/2026, pre-Nov-10 CPI. Tier: fallback.
7. **GuruFocus (via Yahoo).** Google/Anthropic IPO commitment. ~14:01 ET. Tier: trade press.
