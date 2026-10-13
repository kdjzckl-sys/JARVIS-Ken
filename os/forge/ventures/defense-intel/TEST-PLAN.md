# defense-intel — TEST-PLAN (pre-registered 2026-10-13, before any lead-lag result was computed)

The question that decides whether MUSTER is a business or a convenience feed: **do DoD obligations tell you something about a public contractor's revenue, revisions or returns that the market has not already priced?** If not, the best case is a ForcedAlpha-priced feed.

Written before running anything. The proxy section runs tonight on free data. The full test needs paid data and is NOT run.

## 1. Universe and rules fixed in advance
- The 20 tickers in `prototype/ticker_map.py`. Rule: a ticker enters a test only if its median quarterly DoD obligations (A-D award types, action-date basis) over the window are at least $5M. By the 90-day pull, BWXT and AXON show $0 and drop out; the rule, not judgment, makes that call.
- Obligations are summed by action date from USAspending using the same mapping as the tape, "name + parent" basis. Deobligations net out.
- Look-ahead warning that applies to every leg: USAspending posts DoD data about 90 days late (measured 2026-10-13). Action-date sums are NOT point-in-time. A real test must use the date the record became public, which only an archive built going forward can give. That archive is part of what a customer would pay for.

## 2. Full test (kill test) — needs paid data, not run
**H1.** Within the universe, each month, tickers whose trailing-30-day obligations are high versus their own trailing-12-month run rate see larger upward revisions to next-twelve-month consensus revenue over the following 90 days.
**H2.** The same obligation surprise predicts next-21-trading-day return in excess of an A&D benchmark (ITA ETF).
- Metric: monthly cross-sectional Spearman rank correlation (IC) between the obligation surprise and the outcome; mean IC and its t-statistic over 36 months.
- Threshold (set now): mean IC >= 0.05 AND t >= 2.0 (alpha 0.025 per leg, Bonferroni for two legs). A mean IC at or below 0.02 on both legs, or one that flips sign across halves, is a kill.
- Power: 18 names x 36 months is thin. A true IC of 0.05 would be detected only about half the time (rough, ASSUMPTION). A null at this sample size is "no evidence", not "no signal". The kill rule below accounts for that.
- Data and cost (nothing here is free):
  | Input | Source | Cost |
  |---|---|---|
  | Obligations | USAspending API | $0 |
  | Prices / returns | Any end-of-day vendor; Yahoo is free but license-restricted for a product | $0 for research |
  | **Consensus revisions** | Bloomberg (BEst), FactSet, Visible Alpha, LSEG I/B/E/S | **Paid. Not free.** Price: not quoted (UNKNOWN). Kenneth may be able to export from a school Bloomberg terminal; whether that license allows use in a product is UNVERIFIED and probably no. |
  | Point-in-time posting dates | Own archive of USAspending snapshots, built daily from now on | $0 but takes months |

## 3. Free-data proxy (runs tonight)
**P1.** Does the growth of trailing-4-quarter obligations predict the NEXT quarter's year-over-year revenue growth?
- x(t) = log( sum of obligations in the 4 calendar quarters ending at t / the same sum one year earlier ).
- y(t+1) = log( reported revenue of the quarter ending nearest calendar quarter t+1 / revenue of the same quarter a year earlier ). Revenue = SEC XBRL, 10-Q duration 80-100 days (fiscal Q1-Q3 only; Q4 is not derived, a known gap). Calendar mapping by period-end month.
- Window: x from 2022Q1 to 2026Q1 (the obligations data needs 2020-2021 for the base).
- Metric: pooled Spearman rank correlation between x(t) and y(t+1) across ticker-quarters; p-value from 5,000 permutations that shuffle y within each ticker.
- Threshold (fixed now): pass if rho(+1) >= 0.20 with permutation p < 0.05 AND rho(+1) exceeds the placebo rho(-1) (x(t) vs y(t-1), i.e. obligations "predicting" the past) by at least 0.10. Report rho at lags -1, 0, +1, +2 regardless of outcome.
- What a pass means: only that obligations co-move with revenue growth. Revenue growth lags backlog by design, so a lagged correlation is expected and is NOT a tradable edge. This proxy cannot show that the market misses it. It can only show that the ingredient exists.
- What a null means: with at most ~18 tickers x ~12 usable quarters (~200 points), a null means the aggregate DoD obligation total is too noisy a predictor of a whole company's revenue (primes are diversified, services names are mostly recompetes). It does not kill the small-cap, concentrated names where one award matters (KTOS, AVAV, PLTR, MRCY), which is where a signal would live.

## 4. Kill conditions for the venture (not the proxy)
- Kill if the full test, once run on consensus data, fails H1 and H2 per section 2 AND at least 3 of 5 buy-side conversations say they already have this from HighGround, ForcedAlpha or a terminal function.
- Kill if the first 5 buy-side conversations yield 0 that would pay for a feed at any price on the ladder (prices are ASSUMPTION).
- Kill check date: **2026-12-15** (proposed; the same date as the WARRANT and Holdfast kill checks, so one review covers all three). Before then: 5 buyer conversations, an archive running since 10-13, and one quote for consensus data. If consensus data cannot be obtained by then, the first kill rule cannot run and only the second applies.
- Do not extend the date to wait for a signal. The date exists so a bet gets scored.

## 5. Proxy status (2026-10-13 ~00:45 ET)
NOT RUN TO COMPLETION. The harness stopped `prototype/proxy.py` because the box was critically low on memory, after obligations had been cached for 14 of 20 tickers (`prototype/data/proxy_obl.json`). No lead-lag number exists. Nothing in section 3 was changed. To finish: `py -I prototype/proxy.py` with SEC_USER_AGENT set; it resumes from the cache.
