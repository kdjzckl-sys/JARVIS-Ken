---
agent: kenny
query: markets intelligence — midday read 2026-10-22
date: 2026-10-22
subject: US equities / AI-infra basket / Fed policy
output_type: other
top_number: GEV −10.9% / TSLA capex cut $20B / AMZN-GOOGL-MSFT guides next week are the flip
sensitivity_driver: Hyperscaler capex guides next week (AMZN/GOOGL/MSFT) — up = basket +8-10%, disappoint = 10Y 5.30%+ / basket −8-10%
data_freshness: 2026-10-22
---

# Markets read — 2026-10-22 midday

_As of 12:38 ET._

## Tape

Tech distribution session. META beat big ($3.83 EPS / +26% revenue / annual capex raised to $135–145B) but couldn't carry the tape — TSLA's 2026 capex cut to ~$20B and new SpaceX merger committee are being read as AI-infrastructure demand signals, hitting the power/grid basket harder than silicon. Nasdaq ~−1.5%, S&P ~−0.8%, Dow near flat (value-tech rotation extending). 10Y holding above 5% (~5.08–5.12%), DXY at a 3-week low (~101.5), WTI ~$98–100 / Brent ~$110 on Aramco/Iran structural floor. Oct 28 FOMC: ZQ futures price 84% hold / 16% hike — Warsh expected to hold — but Dec 9 hike 87.4% is the live rate path. Model (ordered logit, fallback page) says Oct 28 hike 84.3% — 68pp divergence from futures is the standing tension. (ENGINE DOWN this run; all odds from fallback snapshot fomc-dashboard-sigma.vercel.app/fed, generated_at 10/21/2026 12:49 AM, ZQ futures + Atlanta Fed SOFR options report 2026-10-19.)

**Fed-meeting odds (fallback snapshot 10/21/2026 12:49 AM; label: unverified for today):**
- Oct 28: hike 16.0% / hold 84.0% / cut 0.0%; cumulative vs 3.75–4.00%: higher 16.0%
- Dec 9: hike 87.4% / hold 12.6% / cut 0.0%; cumulative higher 89.4% (SOFR options 94.8%, gap 5.4pp)
- Jan 27 2027: hike 44.6% / hold 55.4% / cut 0.0%; cumulative higher 94.1% (SOFR options 88.6%, gap 5.5pp)
- Mar 17 2027: hike 66.4% / hold 33.6% / cut 0.0%; cumulative higher 98.0%

## Moves that matter

- **GEV ~$825 (−10.9%)**: Power/grid basket epicenter of the TSLA capex-cut read-through; prior close $925.92; Q3 earnings still Oct 28 — this is pre-print AI-demand repricing, not an earnings miss. (stockanalysis.com, 12:34 ET)
- **TSLA ~$367 (−5%)**: Beat EPS $0.48 vs ~$0.43–0.45 est, revenue $28.05B; but 2026 capex cut to ~$20B and board special committee formed to explore SpaceX merger. Capex cut = reduced AI power demand signal across the whole basket. (Yahoo Finance/multiple, 10/22)
- **META (−slight, AH +, now fading)**: Beat $3.83 EPS vs $3.57 est, revenue +26% to $64.6B, Q4 guide $73–76B, annual capex raised to $135–145B — bullish AI demand signal — but a $9.89B legal charge (52-state AG settlement) clouds the EPS beat. Market treating the capex raise as supply-side risk, not demand confirmation. (tipranks.com / Yahoo Finance, 10/22)
- **NVDA ~$214 (−3.6%) / AMD (−6.7%)**: TSLA capex cut + broad AI-spending uncertainty compresses silicon. AMD underperforms on no stock-specific catalyst — pure beta. AVGO −3.6%. (Google Finance / Yahoo Finance, 10/22)
- **10Y ~5.08–5.12%**: Rates catching a mild bid in tech selloff (bull-steepener session); 2Y ~4.73%; 2s10s ~+35–39bps. That the 10Y isn't spiking on a −1.5% Nasdaq day confirms the structural bear-steepener regime — the long end is rate-constrained, not fear-driven. Dec 9 hike 87.4% (ZQ futures, snapshot 10/21). (roic.ai / fxstreet.com, 10/22)
- **WTI ~$98–100 / Brent ~$110 (+)**: Aramco/IRGC/Iran structural floor; Middle East premium persistent. Keeps Nov CPI fuse loaded regardless of AI-spending narrative. (fxstreet.com / multiple, 10/22)

## AI-infra basket

Power/grid hardest day since AI-financing stress week: GEV −10.9%, VST −9.3% on TSLA capex cut read-through (AI energy demand repriced). Silicon follows (NVDA −3.6%, AMD −6.7%, AVGO −3.6%). META's $135–145B capex raise is the counterweight — hyperscaler buildout intact — but the market is selling the near-term uncertainty ahead of AMZN/GOOGL/MSFT guides next week. The split between power (structural, contracted) and silicon (multiple-sensitive) that characterized September is now converging: both down.

## Deals & IPOs

**TSLA / SpaceX merger exploration** — Tesla board formed a special committee to evaluate a possible merger with SpaceX; no deal agreed. Capital structure overhang: SpaceX is private, this is a Musk consolidation play with no clear EPS math. Deal of the session. Nothing else material on M&A or IPO today.

## The sensitivity

**AMZN / GOOGL / MSFT capex guides (next week's earnings):** Inline or up with META's $135–145B annual run-rate → TSLA capex-cut narrative collapses, power/grid basket recovers +8–10%, GEV reclaims $900+. Disappoint → AI-financing stress resumes, CRWV CDS widens past 1,000bps again, 10Y breaks 5.30%+ → whole basket −8–10%.

---

## Sources

Accessed 2026-10-22.

1. **stockanalysis.com** — GEV intraday quote 12:34 ET. Tier: scraped.
2. **Yahoo Finance / tipranks.com / coinpaper.com** — META/TSLA Q3 earnings, Oct 22 2026. Tier: scraped/secondary.
3. **Google Finance** — NVDA quote 11:21 ET Oct 22 2026. Tier: scraped.
4. **investing.com** — VST quote Oct 22 2026. Tier: scraped.
5. **roic.ai** — 2Y/10Y yield read-through Oct 13 2026 carry. Tier: secondary.
6. **fxstreet.com** — Treasury yields / DXY / oil Oct 22 2026 intraday. Tier: secondary.
7. **fomc-dashboard-sigma.vercel.app/fed** — FOMC odds fallback snapshot generated_at 10/21/2026 12:49 AM. ZQ futures + Atlanta Fed SOFR options report 2026-10-19. Tier: fallback (ENGINE DOWN this run).
