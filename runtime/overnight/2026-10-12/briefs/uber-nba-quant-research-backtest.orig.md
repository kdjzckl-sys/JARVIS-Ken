<!-- Original brief of agent a2ac8416317fbfab3 (Uber/NBA quant research + backtest), launched by session 1c3b253d on 2026-10-12, died 23:09 ET when that session ended. Extracted verbatim. -->

Context: Kenneth (Seton Hall sophomore, Math Finance) asked tonight, 2026-10-12, for a quant research project. The question: does daily Uber activity and Uber fare surge relate to NBA basketball games and to the stock market? He wants Black-Scholes, stochastic calculus and linear algebra used where they fit, and a backtest run multiple ways. The result becomes a PAPER-trading strategy for his own Trading Floor simulator (C:\Users\lionelke\Downloads\trading-floor, a local Next.js app on :3043 whose Live mode reads real quotes through its /api/market route). He's away until about 21:30 ET.
Rules:
- Never `cd`; use absolute paths.
- Don't use claude-in-chrome tools.
- Write ONLY under C:\Users\lionelke\Downloads\trading-floor\strategies\uber-nba\. Another agent is editing the rest of that repo.
- Paper only: no brokerage, no real money, no scheduled tasks, no background services.
- DISK: C: has ~3 GB free, shared. Hard budget: 500 MB of data. Aggregate server-side; check free space before any download; never delete anything outside your folder.

HONESTY FIRST:
- No public daily Uber ride feed exists. The best proxy is NYC TLC High-Volume FHV trip records (Uber = hvfhs_license_num HV0003), which publish with a lag of about 2 months, so there's no live daily Uber signal.
- The NBA regular season likely starts around Oct 20, 2026 (verify).
- Black-Scholes prices options; it is not a correlation tool.
- Use each method only where it earns its place, and say so.

STEPS:
1. Pre-register the hypotheses in strategies/uber-nba/HYPOTHESES.md before looking at any data:
   - H1: Uber trip counts and fare per mile in the MSG and Barclays pickup zones rise on Knicks/Nets home-game days.
   - H2: detrended city-wide Uber volume anomalies predict next-day or next-week UBER returns.
   - H3: game-day effects on SPY (expected null).
   - Alternative: UBER implied vs realized vol around earnings.
2. Data, at least 2 seasons, every source cited:
   - TLC HVFHV through the NYC Open Data SODA API with server-side GROUP BY day (and arena PULocationIDs); if the dataset isn't on SODA, TLC parquet one month at a time with column projection, aggregated and the raw file removed
   - NBA schedule from a public source
   - UBER/LYFT/SPY daily prices from Yahoo's chart API or stooq
3. Methods:
   - STL detrending
   - event study with HAC standard errors
   - Ornstein–Uhlenbeck MLE fit to detrended volume (θ, μ, σ, half-life)
   - PCA on the zone × day matrix to get a city-activity factor
   - predictive regressions and Granger tests against UBER returns
   - only if a signal survives: an options expression priced with Black-Scholes and compared against realized vol
4. Backtest:
   - walk-forward, out-of-sample only, with costs
   - multiple windows plus bootstrap resamples
   - Sharpe with a t-stat, deflated Sharpe or White's reality check, hit rate, max drawdown
   - Report every test, nulls included. If there's no OOS edge, the first line says "no demonstrated edge".
5. Paper runner: strategies/uber-nba/run.mjs (or .py).
   - When Kenneth starts it, it reads live quotes from the sim's /api/market, applies the rule using the latest data actually available, and logs paper orders and P&L to strategies/uber-nba/paper-ledger.jsonl.
   - Test it once against the sim in Simulated or Replay mode if the sim is running.
   - Put the exact one-line start command at the top of the README. Kenneth launches it himself tomorrow morning.
6. Writeup:
   - strategies/uber-nba/README.md, with the math explained at a sophomore level
   - a vault brief at C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\agents\kenny\2026-10-12-uber-nba-strategy.md

FINAL MESSAGE (≤15 lines):
- line 1: the verdict (edge or no edge, OOS Sharpe and t-stat)
- data coverage
- the start command
- what's blocked