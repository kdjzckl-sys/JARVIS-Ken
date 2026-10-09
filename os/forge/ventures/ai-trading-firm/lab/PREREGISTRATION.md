# Pre-registration: strategy book v1

Written 2026-10-09 by ANVIL, before any backtest in this lab had run.
Every rule, parameter and verdict threshold below is fixed. Changing one after
seeing a result counts as a new trial and gets logged in `results/trials.jsonl`.
If a variant isn't logged, it doesn't exist.

Parameters come from the source paper wherever the paper states one. Where a
paper gives no tradeable rule, the rule is marked HYPOTHESIS, meaning it's our
own, not a replication.

## Conventions (all strategies)

- **Clock.** The signal is computed at the close of day t from data dated on or
  before t minus its publication lag. Weight w_t earns the return of day t+1.
  Same-bar execution isn't allowed.
- **Master calendar.** SPY trading days. FRED and sentiment series are
  forward-filled from the past only, after their lag.
- **Publication lags.** FRED daily Treasury and T-bill series: 1 business day.
  EPU daily: 1 business day. SF Fed Daily News Sentiment Index: 5 business days,
  because it's published weekly.
- **Returns.** Yahoo adjusted close, which is total return with dividends
  reinvested.
- **Cash.** Earns the FRED DTB3 3-month T-bill rate, daily.
- **Costs.** 5 bps one-way per unit of turnover. Sensitivity runs at
  0 / 5 / 10 / 25 bps.
- **Leverage and shorts.** Borrowed dollars pay DTB3 + 1.50%/yr. Short
  positions pay 0.50%/yr borrow, and short proceeds earn nothing. Gross
  exposure is capped at 2.0x (Reg T overnight).
- **Excess returns.** Sharpe is measured over DTB3.

## Strategies (7 primary trials)

| id | name | source | rule |
|---|---|---|---|
| S1-LS | Time-series momentum, long/short | Moskowitz, Ooi, Pedersen (2012) JFE | Universe SPY EFA EEM IEF TLT GLD DBC UUP; an asset enters after 12m of history. Monthly at month-end: sign of trailing 12m excess return. Per-asset weight = sign x (0.40 / sigma_i) / N, where sigma_i is the annualized EWMA vol of daily returns (center of mass 60d). Gross is capped at 2.0x. |
| S1-LF | Time-series momentum, long/flat | same | Same as S1-LS, but negative signals go to cash instead of short (retail-implementable). |
| S2 | Pre-FOMC announcement drift | Lucca & Moench (2015) JF | Long SPY from close(t-1) to close(t) when t is a SCHEDULED FOMC announcement day (fomc-engine `fomc_meetings.json`, `scheduled: true`, 1994+). Otherwise cash. Close-to-close includes the post-2pm reaction, which the paper excludes, so this is a conservative proxy. |
| S3 | Duration timing: carry + trend | Koijen, Moskowitz, Pedersen, Vrugt (2018) JFE "Carry"; Asness, Moskowitz, Pedersen (2013) JF | Monthly. Hold IEF when T10Y3M > 0 (positive carry) AND DGS10 is below its own 252-day mean (falling-yield trend). Otherwise cash. |
| S4 | News-sentiment regime | HYPOTHESIS on the Shapiro, Sudhof, Wilson SF Fed Daily News Sentiment Index | Weekly (last trading day of the week). If DNSI(lagged) > DNSI 21 business days earlier (lagged), hold 100% SPY. Otherwise hold 100% IEF. |
| S5 | Policy-uncertainty contrarian | Brogaard & Detzel (2015) Management Science: higher EPU forecasts HIGHER excess returns | Monthly. Base is 60/40 SPY/IEF. If the 30-day mean of USEPUINDXD (lagged) is above its trailing 252-day 80th percentile, hold 100% SPY for the month. |
| BOOK | Equal-risk blend | n/a | Monthly inverse-trailing-252d-vol weights across S1-LF, S3, S4, S5. Gross is capped at 1.0x. |

## Robustness (stress tests, NOT selection trials)

- Cost sensitivity at 0 / 5 / 10 / 25 bps.
- Lag sensitivity: one extra business day of lag on every signal input.
- S3 and S4 long sample: before IEF exists (2002-07), use a synthetic
  constant-maturity 10y bond built from DGS10:
  r = y_{t-1}/252 - D_mod x (y_t - y_{t-1}), where D_mod is the modified
  duration of a 10y par bond at y_{t-1}.
- Subperiods, split on each paper's publication date: pre-publication vs
  post-publication (the McLean & Pontiff decay check). S2 is split
  1994-2011 / 2012-2015 / 2016+ (the Kurov, Wolfe, Gilbert 2021 claim).

## Verdict rubric (fixed now)

- **GO-PAPER.** Full-sample Deflated Sharpe Ratio > 0.95 with N = 7 trials,
  AND post-publication Sharpe > 0.30, AND still positive at 10 bps.
  This means the strategy earns a slot in the forward paper book. It does NOT
  mean real money.
- **WATCH.** Post-publication Sharpe > 0 but fails one of the other gates.
- **DEAD.** Post-publication Sharpe <= 0.

## Promotion to real money (also fixed now)

Nothing trades real capital on a backtest. A GO-PAPER strategy becomes eligible
for real money only after **6 months** of forward paper record in
`paper/ledger.jsonl` (hash-chained, append-only), with realized Sharpe > 0 and a
max drawdown no worse than 1.5x its backtest max drawdown. Eligibility is not a
recommendation. Kenneth decides every position and places every order himself.
