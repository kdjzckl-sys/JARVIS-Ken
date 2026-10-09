# Results: strategy book v2 (cumulative N = 10)

## Verdicts at N = 10

- **S1-LS: WATCH** (v1 at N = 7: WATCH, DSR 0.742; unchanged). post-publication Sharpe 0.11 (gate > 0.30: FAIL); full-sample DSR 0.703 at N = 10 (gate > 0.95: FAIL); Sharpe at 10 bps full 0.35 / post 0.08 (gate > 0: pass). Post window starts 2012-05-01. Not gates, same window: SPY Sharpe 0.80, 60/40 Sharpe 0.78, excess CAGR over 60/40 -6.9 pp/yr.
- **S1-LF: GO-PAPER** (v1 at N = 7: GO-PAPER, DSR 0.962; unchanged). post-publication Sharpe 0.52 (gate > 0.30: pass); full-sample DSR 0.951 at N = 10 (gate > 0.95: pass); Sharpe at 10 bps full 0.56 / post 0.50 (gate > 0: pass). Post window starts 2012-05-01. Not gates, same window: SPY Sharpe 0.80, 60/40 Sharpe 0.78, excess CAGR over 60/40 -1.6 pp/yr.
- **S2: DEAD** (v1 at N = 7: DEAD, DSR 0.555; unchanged). post-publication Sharpe -0.20 (gate > 0.30: FAIL); full-sample DSR 0.506 at N = 10 (gate > 0.95: FAIL); Sharpe at 10 bps full 0.04 / post -0.46 (gate > 0: FAIL). Post window starts 2016-01-01. Not gates, same window: SPY Sharpe 0.75, 60/40 Sharpe 0.70, excess CAGR over 60/40 -7.8 pp/yr.
- **S3: WATCH** (v1 at N = 7: WATCH, DSR 0.345; unchanged). post-publication Sharpe 0.25 (gate > 0.30: FAIL); full-sample DSR 0.308 at N = 10 (gate > 0.95: FAIL); Sharpe at 10 bps full 0.16 / post 0.22 (gate > 0: pass). Post window starts 2018-02-01. Not gates, same window: SPY Sharpe 0.65, 60/40 Sharpe 0.58, excess CAGR over 60/40 -5.7 pp/yr.
- **S4: WATCH** (v1 at N = 7: WATCH, DSR 0.767; unchanged). post-publication Sharpe 0.04 (gate > 0.30: FAIL); full-sample DSR 0.735 at N = 10 (gate > 0.95: FAIL); Sharpe at 10 bps full 0.33 / post -0.05 (gate > 0: FAIL). Post window starts 2022-06-01. Not gates, same window: SPY Sharpe 0.79, 60/40 Sharpe 0.56, excess CAGR over 60/40 -6.0 pp/yr. Caveat: backtested on today's revised DNSI vintage (re-estimated history, source archive changed LexisNexis -> Factiva in 2021); the 5-session lag cannot fix that.
- **S5: WATCH** (v1 at N = 7: WATCH, DSR 0.909; unchanged). post-publication Sharpe 0.68 (gate > 0.30: pass); full-sample DSR 0.891 at N = 10 (gate > 0.95: FAIL); Sharpe at 10 bps full 0.52 / post 0.67 (gate > 0: pass). Post window starts 2015-01-01. Not gates, same window: SPY Sharpe 0.71, 60/40 Sharpe 0.66, excess CAGR over 60/40 +1.8 pp/yr. Caveat: backtested on today's USEPUINDXD vintage; EPU daily counts can be revised and the lag cannot fix that.
- **BOOK: WATCH** (v1 at N = 7: WATCH, DSR 0.987; unchanged). post-publication Sharpe 0.23 (gate > 0.30: FAIL); full-sample DSR 0.983 at N = 10 (gate > 0.95: pass); Sharpe at 10 bps full 0.67 / post 0.20 (gate > 0: pass). Post window starts 2022-06-01. Not gates, same window: SPY Sharpe 0.79, 60/40 Sharpe 0.56, excess CAGR over 60/40 -5.3 pp/yr. Caveat: contains S4 and S5, so it inherits their revised-vintage sentiment data.
- **S1-U: GO-PAPER** (new in v2). post-publication Sharpe 0.59 (gate > 0.30: pass); full-sample DSR 0.971 at N = 10 (gate > 0.95: pass); Sharpe at 10 bps full 0.60 / post 0.56 (gate > 0: pass). Post window starts 2012-05-01. Not gates, same window: SPY Sharpe 0.80, 60/40 Sharpe 0.78, excess CAGR over 60/40 -3.3 pp/yr.
- **BOOK-EW: GO-PAPER** (new in v2). post-publication Sharpe 0.48 (gate > 0.30: pass); full-sample DSR 0.977 at N = 10 (gate > 0.95: pass); Sharpe at 10 bps full 0.63 / post 0.42 (gate > 0: pass). Post window starts 2022-06-01. Not gates, same window: SPY Sharpe 0.79, 60/40 Sharpe 0.56, excess CAGR over 60/40 -2.7 pp/yr. Caveat: contains S4 and S5, so it inherits their revised-vintage sentiment data.
- **S6: WATCH** (new in v2). post-publication Sharpe 0.08 (gate > 0.30: FAIL); full-sample DSR 0.902 at N = 10 (gate > 0.95: FAIL); Sharpe at 10 bps full 0.33 / post -0.09 (gate > 0: FAIL). Post window starts 2019-10-01. Not gates, same window: SPY Sharpe 0.72, 60/40 Sharpe 0.59, excess CAGR over 60/40 -6.5 pp/yr.

## Changed from v1 (N = 7 -> N = 10)

- None. Every v1 verdict holds at N = 10.

Paper book at N = 10 (GO-PAPER): S1-LF, S1-U, BOOK-EW. v1 paper book at N = 7: S1-LF.

Generated 2026-10-09T20:55:45Z from data through **2026-10-08**. Pre-registration sha256: v1 `853cb70c026e0c5b`, v2 `bceee2a4fc2a3d76`. Code sha256 `597d466074523b50`.
Base case: 5 bps one-way, pre-registered lags. Verdicts are computed by `run.py backtest-v2` with the v1 rubric at N = 10; none is set by hand. results/RESULTS.md, summary.json and equity_monthly.csv are the v1 record (N = 7) and are not rewritten.
Regression check against the v1 record: the seven v1 trials' full-sample Sharpe, CAGR, max drawdown, day count and daily Sharpe equal results/summary.json exactly; only DSR moved.

## Main table (full sample, 5 bps)

| id | start | CAGR | vol | Sharpe | SE | PSR(0) | DSR | Sortino | MaxDD | DD days | Calmar | TO/yr | invested | avg gross | best mo | worst mo | corr SPY | beta SPY |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1-LS | 1994-01-31 | 8.4% | 21.2% | 0.37 | 0.18 | 0.983 | 0.703 | 0.53 | -44.5% | 2506 | 0.19 | 6.9 | 100% | 1.93 | 2000-03 17.1% | 1998-08 -27.3% | 0.06 | 0.07 |
| S1-LF | 1994-01-31 | 12.0% | 18.6% | 0.57 | 0.18 | 0.999 | 0.951 | 0.80 | -35.4% | 1286 | 0.34 | 5.3 | 90% | 1.58 | 2000-03 17.1% | 1998-08 -27.3% | 0.51 | 0.50 |
| S2 | 1994-01-03 | 3.4% | 3.3% | 0.28 | 0.17 | 0.951 | 0.506 | 0.47 | -4.5% | 1316 | 0.76 | 16.0 | 3% | 0.03 | 2008-12 4.6% | 2011-09 -3.0% | 0.18 | 0.03 |
| S3 | 2002-07-31 | 2.4% | 4.4% | 0.18 | 0.20 | 0.806 | 0.308 | 0.25 | -12.9% | 1620 | 0.19 | 1.7 | 40% | 0.40 | 2008-12 5.1% | 2003-07 -5.0% | -0.31 | -0.07 |
| S4 | 2002-08-02 | 6.3% | 12.8% | 0.41 | 0.20 | 0.976 | 0.735 | 0.57 | -46.9% | 1918 | 0.13 | 20.5 | 100% | 1.00 | 2020-11 10.9% | 2009-01 -12.3% | 0.49 | 0.34 |
| S5 | 2002-07-31 | 8.6% | 14.3% | 0.53 | 0.20 | 0.995 | 0.891 | 0.75 | -50.7% | 1912 | 0.17 | 2.3 | 100% | 1.00 | 2020-04 12.6% | 2008-10 -16.6% | 0.94 | 0.72 |
| BOOK | 2003-08-29 | 5.2% | 4.8% | 0.72 | 0.21 | 1.000 | 0.983 | 1.03 | -11.7% | 608 | 0.45 | 4.6 | 100% | 0.63 | 2009-03 4.4% | 2009-01 -5.2% | 0.50 | 0.13 |
| S1-U | 1994-01-31 | 8.7% | 10.4% | 0.61 | 0.18 | 1.000 | 0.971 | 0.87 | -19.0% | 1228 | 0.46 | 3.0 | 90% | 0.89 | 2000-03 9.7% | 1998-08 -14.1% | 0.49 | 0.27 |
| BOOK-EW | 2002-08-02 | 6.4% | 6.8% | 0.69 | 0.20 | 1.000 | 0.977 | 0.97 | -17.8% | 1043 | 0.36 | 7.2 | 100% | 0.84 | 2009-03 5.7% | 2009-01 -6.3% | 0.77 | 0.28 |
| S6 | 1994-01-03 | 8.9% | 13.9% | 0.50 | 0.18 | 0.998 | 0.902 | 0.73 | -27.4% | 2428 | 0.32 | 48.8 | 53% | 0.53 | 2011-10 13.3% | 2009-02 -13.6% | 0.74 | 0.55 |
| bench SPY | 1993-01-29 | 10.9% | 18.5% | 0.52 | 0.17 | 0.999 | - | 0.73 | -55.2% | 2407 | 0.20 | 0.0 | 100% | 1.00 | 2020-04 12.7% | 2008-10 -16.5% | 1.00 | 1.00 |
| bench 60/40 | 2002-07-30 | 8.4% | 10.6% | 0.65 | 0.20 | 0.999 | - | 0.93 | -32.6% | 1031 | 0.26 | 0.3 | 100% | 1.00 | 2020-04 7.7% | 2008-10 -10.3% | 0.97 | 0.55 |
| bench IEF | 2002-07-30 | 3.4% | 6.8% | 0.27 | 0.20 | 0.908 | - | 0.39 | -23.9% | 2256 | 0.14 | 0.0 | 100% | 1.00 | 2008-11 7.8% | 2003-07 -5.0% | -0.29 | -0.11 |

Deflation: N = 10 trials, cross-trial variance of daily Sharpe = 1.233e-04, SR0 = 0.0175 daily (0.28 annualized). Sharpe SE is the Mertens/Lo non-normal standard error; PSR(0) and DSR use each trial's own skew and kurtosis. DD days = longest peak-to-recovery spell in calendar days (open spells run to the last date). 'invested' = share of days with any exposure; 'avg gross' = mean gross exposure carried overnight.

Gross cap: closes where a drifted book sat above its cap and was cut back (costed, counted in turnover): S1-LS 1241, S1-LF 630. S1 sizes to the 2.0x cap at most rebalances, so ordinary drift breaches it.

## Deflation inputs (N = 10)

Annualized full-sample Sharpe of each trial entering the cross-trial variance: S1-LS 0.37, S1-LF 0.57, S2 0.28, S3 0.18, S4 0.41, S5 0.53, BOOK 0.72, S1-U 0.61, BOOK-EW 0.69, S6 0.50. Cross-trial variance of daily Sharpe 1.233e-04; SR0 = 0.0175 daily (0.28 annualized). At N = 7 v1 used variance 1.361e-04 and SR0 0.26 annualized.

## Post-publication against buy-and-hold (reported, not gates)

Same window and session set as each strategy's post-publication window. Excess = strategy CAGR minus 60/40 CAGR.

| id | from | to | days | Sharpe | SPY Sharpe | 60/40 Sharpe | CAGR | SPY CAGR | 60/40 CAGR | excess CAGR vs 60/40 |
|---|---|---|---|---|---|---|---|---|---|---|
| S1-LS | 2012-05-01 | 2026-10-08 | 3631 | 0.11 | 0.80 | 0.78 | 2.4% | 14.6% | 9.3% | -6.9 pp/yr |
| S1-LF | 2012-05-01 | 2026-10-08 | 3631 | 0.52 | 0.80 | 0.78 | 7.7% | 14.6% | 9.3% | -1.6 pp/yr |
| S2 | 2016-01-04 | 2026-10-08 | 2707 | -0.20 | 0.75 | 0.70 | 1.6% | 15.1% | 9.4% | -7.8 pp/yr |
| S3 | 2018-02-01 | 2026-10-08 | 2183 | 0.25 | 0.65 | 0.58 | 3.2% | 14.1% | 8.9% | -5.7 pp/yr |
| S4 | 2022-06-01 | 2026-10-08 | 1093 | 0.04 | 0.79 | 0.56 | 4.2% | 17.2% | 10.2% | -6.0 pp/yr |
| S5 | 2015-01-02 | 2026-10-08 | 2959 | 0.68 | 0.71 | 0.66 | 10.5% | 13.8% | 8.8% | +1.8 pp/yr |
| BOOK | 2022-06-01 | 2026-10-08 | 1093 | 0.23 | 0.79 | 0.56 | 4.9% | 17.2% | 10.2% | -5.3 pp/yr |
| S1-U | 2012-05-01 | 2026-10-08 | 3631 | 0.59 | 0.80 | 0.78 | 6.0% | 14.6% | 9.3% | -3.3 pp/yr |
| BOOK-EW | 2022-06-01 | 2026-10-08 | 1093 | 0.48 | 0.79 | 0.56 | 7.5% | 17.2% | 10.2% | -2.7 pp/yr |
| S6 | 2019-10-01 | 2026-10-08 | 1765 | 0.08 | 0.72 | 0.59 | 3.0% | 16.3% | 9.5% | -6.5 pp/yr |

## Gross exposure (the two v1 flaws v2 answers)

| id | cap | avg gross full | max gross full | avg gross post-pub | post window from | cut-backs at cap |
|---|---|---|---|---|---|---|
| S1-LF | 2.0 | 1.58 | 2.00 | 1.70 | 2012-05-01 | 630 |
| S1-U | 1.0 | 0.89 | 1.00 | 0.98 | 2012-05-01 | 0 |
| BOOK | 1.0 | 0.63 | 1.00 | 0.19 | 2022-06-01 | 0 |
| BOOK-EW | 1.0 | 0.84 | 1.00 | 0.76 | 2022-06-01 | 0 |

## Subperiods (pre vs post publication; S2 and S6 on their own splits, 5 bps)

| id | window | from | to | CAGR | vol | Sharpe | SE | MaxDD | SPY Sharpe | 60/40 Sharpe |
|---|---|---|---|---|---|---|---|---|---|---|
| S1-LS | pre-publication | 1994-02-01 | 2012-04-30 | 13.5% | 26.7% | 0.49 | 0.24 | -44.5% | 0.34 | 0.50 |
| S1-LS | post-publication | 2012-05-01 | 2026-10-08 | 2.4% | 10.9% | 0.11 | 0.26 | -32.7% | 0.80 | 0.78 |
| S1-LF | pre-publication | 1994-02-01 | 2012-04-30 | 15.5% | 22.3% | 0.62 | 0.24 | -35.4% | 0.34 | 0.50 |
| S1-LF | post-publication | 2012-05-01 | 2026-10-08 | 7.7% | 12.4% | 0.52 | 0.27 | -23.6% | 0.80 | 0.78 |
| S2 | 1994-2011 | 1994-01-04 | 2011-12-30 | 4.9% | 3.6% | 0.48 | 0.22 | -4.5% | 0.31 | 0.45 |
| S2 | 2012-2015 | 2012-01-03 | 2015-12-31 | 1.5% | 2.7% | 0.55 | 0.46 | -2.8% | 1.17 | 1.37 |
| S2 | 2016+ | 2016-01-04 | 2026-10-08 | 1.6% | 3.1% | -0.20 | 0.31 | -4.3% | 0.75 | 0.70 |
| S3 | pre-publication | 2002-08-01 | 2018-01-31 | 2.0% | 5.3% | 0.17 | 0.25 | -12.9% | 0.47 | 0.70 |
| S3 | post-publication | 2018-02-01 | 2026-10-08 | 3.2% | 2.1% | 0.25 | 0.34 | -3.2% | 0.65 | 0.58 |
| S4 | pre-publication | 2002-08-05 | 2022-05-31 | 6.7% | 13.1% | 0.47 | 0.23 | -29.5% | 0.48 | 0.67 |
| S4 | post-publication | 2022-06-01 | 2026-10-08 | 4.2% | 11.3% | 0.04 | 0.48 | -28.5% | 0.79 | 0.56 |
| S5 | pre-publication | 2002-08-01 | 2014-12-31 | 6.7% | 15.5% | 0.41 | 0.28 | -50.7% | 0.42 | 0.65 |
| S5 | post-publication | 2015-01-02 | 2026-10-08 | 10.5% | 12.8% | 0.68 | 0.29 | -23.0% | 0.71 | 0.66 |
| BOOK | pre-publication | 2003-09-02 | 2022-05-31 | 5.3% | 5.2% | 0.80 | 0.23 | -11.7% | 0.48 | 0.67 |
| BOOK | post-publication | 2022-06-01 | 2026-10-08 | 4.9% | 2.2% | 0.23 | 0.48 | -3.8% | 0.79 | 0.56 |
| S1-U | pre-publication | 1994-02-01 | 2012-04-30 | 10.8% | 12.3% | 0.65 | 0.24 | -19.0% | 0.34 | 0.50 |
| S1-U | post-publication | 2012-05-01 | 2026-10-08 | 6.0% | 7.4% | 0.59 | 0.27 | -15.4% | 0.80 | 0.78 |
| BOOK-EW | pre-publication | 2002-08-05 | 2022-05-31 | 6.1% | 6.8% | 0.73 | 0.23 | -16.4% | 0.48 | 0.67 |
| BOOK-EW | post-publication | 2022-06-01 | 2026-10-08 | 7.5% | 6.7% | 0.48 | 0.48 | -9.5% | 0.79 | 0.56 |
| S6 | 1994-2013 | 1994-01-04 | 2013-12-31 | 11.7% | 14.8% | 0.63 | 0.22 | -26.7% | 0.40 | 0.59 |
| S6 | 2014 to 2019-09 | 2014-01-02 | 2019-09-30 | 6.7% | 9.7% | 0.63 | 0.42 | -20.9% | 0.78 | 1.02 |
| S6 | 2019-10+ | 2019-10-01 | 2026-10-08 | 3.0% | 14.2% | 0.08 | 0.38 | -23.2% | 0.72 | 0.59 |

Post-publication start dates and sources:

- S1-LS: 2012-05-01. Moskowitz, Ooi & Pedersen, J. Financial Economics 104(2), May 2012
- S1-LF: 2012-05-01. Moskowitz, Ooi & Pedersen, J. Financial Economics 104(2), May 2012
- S2: 2016-01-01. Lucca & Moench, J. Finance 70(1), Feb 2015; split 1994-2011 / 2012-2015 / 2016+ per the pre-registration, post-publication = 2016+
- S3: 2018-02-01. Koijen, Moskowitz, Pedersen & Vrugt, J. Financial Economics 127(2), Feb 2018 (the later of the two sources; Asness, Moskowitz & Pedersen, J. Finance, Jun 2013)
- S4: 2022-06-01. Shapiro, Sudhof & Wilson, 'Measuring News Sentiment', J. Econometrics 228(2), Jun 2022
- S5: 2015-01-01. Brogaard & Detzel, Management Science 61(1), Jan 2015
- BOOK: 2022-06-01. no source paper; the blend exists only once its last component (S4) is published
- S1-U: 2012-05-01. Moskowitz, Ooi & Pedersen, J. Financial Economics 104(2), May 2012 (S1-LF's signal and sizing; only the gross cap differs)
- BOOK-EW: 2022-06-01. 1/N: DeMiguel, Garlappi & Uppal, Rev. Financial Studies 22(5), 2009. As for BOOK, the blend is post-publication only once its last component (S4, Jun 2022) is
- S6: 2019-10-01. Cieslak, Morse & Vissing-Jorgensen, 'Stock Returns over the FOMC Cycle', J. Finance 74(5), Oct 2019; post-publication start fixed at 2019-10-01 by PREREGISTRATION-v2.md

## Robustness (stress tests, not selection trials)

### Cost sensitivity (Sharpe, full / post-publication)

| id | 0 bps | 5 bps | 10 bps | 25 bps | CAGR 0 bps | CAGR 25 bps |
|---|---|---|---|---|---|---|
| S1-LS | 0.39 / 0.15 | 0.37 / 0.11 | 0.35 / 0.08 | 0.31 / -0.03 | 8.8% | 6.9% |
| S1-LF | 0.58 / 0.55 | 0.57 / 0.52 | 0.56 / 0.50 | 0.51 / 0.41 | 12.3% | 10.8% |
| S2 | 0.52 / 0.05 | 0.28 / -0.20 | 0.04 / -0.46 | -0.67 / -1.19 | 4.2% | 0.2% |
| S3 | 0.20 / 0.28 | 0.18 / 0.25 | 0.16 / 0.22 | 0.10 / 0.14 | 2.5% | 2.1% |
| S4 | 0.49 / 0.13 | 0.41 / 0.04 | 0.33 / -0.05 | 0.08 / -0.30 | 7.4% | 2.0% |
| S5 | 0.53 / 0.69 | 0.53 / 0.68 | 0.52 / 0.67 | 0.49 / 0.64 | 8.7% | 8.1% |
| BOOK | 0.77 / 0.26 | 0.72 / 0.23 | 0.67 / 0.20 | 0.52 / 0.11 | 5.5% | 4.2% |
| S1-U | 0.63 / 0.62 | 0.61 / 0.59 | 0.60 / 0.56 | 0.55 / 0.48 | 8.8% | 8.0% |
| BOOK-EW | 0.74 / 0.53 | 0.69 / 0.48 | 0.63 / 0.42 | 0.48 / 0.26 | 6.7% | 4.8% |
| S6 | 0.68 / 0.26 | 0.50 / 0.08 | 0.33 / -0.09 | -0.20 / -0.61 | 11.6% | -1.2% |

### Lag sensitivity (+1 session on every signal input, 5 bps)

| id | Sharpe full base | Sharpe full lag+1 | Sharpe post base | Sharpe post lag+1 | CAGR base | CAGR lag+1 |
|---|---|---|---|---|---|---|
| S1-LS | 0.37 | 0.37 | 0.11 | 0.17 | 8.4% | 8.5% |
| S1-LF | 0.57 | 0.58 | 0.52 | 0.55 | 12.0% | 12.3% |
| S2 | 0.28 | 0.28 | -0.20 | -0.20 | 3.4% | 3.4% | lag ignored: the calendar is published in advance
| S3 | 0.18 | 0.23 | 0.25 | 0.39 | 2.4% | 2.7% |
| S4 | 0.41 | 0.29 | 0.04 | 0.08 | 6.3% | 4.8% |
| S5 | 0.53 | 0.53 | 0.68 | 0.66 | 8.6% | 8.6% |
| BOOK | 0.72 | 0.72 | 0.23 | 0.17 | 5.2% | 5.2% |
| S1-U | 0.61 | 0.60 | 0.59 | 0.59 | 8.7% | 8.6% |
| BOOK-EW | 0.69 | 0.64 | 0.48 | 0.42 | 6.4% | 6.0% |
| S6 | 0.50 | 0.50 | 0.08 | 0.08 | 8.9% | 8.9% | lag ignored: the calendar is published in advance

### Long sample: synthetic constant-maturity 10y bond before IEF (5 bps)

| id | from | full Sharpe | full CAGR | full MaxDD | pre-IEF Sharpe | pre-pub Sharpe | post-pub Sharpe |
|---|---|---|---|---|---|---|---|
| S3-long | 1993-01-29 | 0.24 | 3.6% | -12.9% | 0.36 | 0.25 | 0.25 |
| S4-long | 1993-03-12 | 0.42 | 7.2% | -46.9% | 0.43 | 0.47 | 0.04 |

### BOOK sleeve concentration

Of 278 monthly BOOK rebalances, months where one sleeve took > 90% of the weight: {"S3": 64}. Latest sleeve weights (2026-09-30): S1-LF 10.9%, S3 52.5%, S4 17.0%, S5 19.6%. A sleeve that sat in cash all year has ~zero trailing vol, so inverse-vol hands it the book. This is the pre-registered rule, reported as is.

## What this does NOT model

- Taxes (every rebalance here would realize gains; S2 is entirely short-term).
- Intraday gaps, auction slippage, market impact or partial fills beyond the flat bps-per-turnover cost.
- Broker cash sweep rates below T-bills, and margin rates above DTB3 + 1.50%.
- Margin calls and maintenance margin. The 2.0x cap is applied at closes only.
- Hard-to-borrow fees above 0.50%/yr, short recalls, and the rebate a large account would earn on proceeds.
- ETF tracking error beyond what the adjusted close already contains, fund closures, and DBC/UUP structure (futures roll, K-1 tax treatment).
- Survivorship: the ETF universe was chosen in 2026 with hindsight; every one of these funds survived.
- Real-time vintages. The DNSI and USEPUINDXD histories are TODAY'S vintage, not what was published in real time. The SF Fed index is day fixed effects re-estimated over the whole sample, and its source archive changed: the 2020 Economic Letter series was built on LexisNexis, and since April 2021 it uses 24 Factiva newspapers (the workbook's own methodology sheet). EPU daily counts can also be revised. So S4, S5 and BOOK are backtested on revised sentiment data, and no publication lag can fix that. Their backtests are optimistic by an unknown amount. The FRED Treasury series are also current vintage, though they are rarely revised.
- Yahoo's adjusted close is rebuilt retroactively for distributions; only ratios are used, but any Yahoo data error flows straight through (none was patched).
- FOMC schedule as realized: a scheduled meeting moved or cancelled after the calendar was published is labelled as it finally happened.
- Paper execution delay for the calendar strategies. The v1 fill rule (first NYSE close after the record is written) puts every forward record one session behind the backtest. For S1-S5 the lag+1 column approximates that. For S2 and S6 it does not, because a calendar has no data lag: their forward record measures the rule shifted by one session (S6 would hold days 0..4, 10..14, 20..24, 30..34; S2 would hold the day after the announcement). Fixing that is a rule change, not done here.
- S6 counts past trading days on the actual SPY calendar. An unannounced closure (9/11, Sandy) removes sessions from the count, which is what someone counting trading days at the time would have seen.

## Interpretations of ambiguous rules (v1, carried over)

- Trading frequency: a strategy trades ONLY on its rebalance rows (S1/S3/S5/BOOK month-end, S4 week-end, S2 daily); between them holdings drift with prices. 'Monthly' is read as the papers and the '60/40 monthly rebalanced' benchmark read it. The 2.0x gross cap is enforced at every close: a drifted book above the cap is cut back and the cut is costed.
- Calendar: month-end, week-end and 'day before an FOMC announcement' are decided from the published NYSE holiday rules (plus closures announced in advance), never from the next row of price data. 9/11 and Sandy are not in the rules; they were not known in advance.
- Publication lag counted in SPY sessions: an observation dated d is usable at the close of the k-th SPY session strictly after d (k = 1 FRED/EPU, 5 DNSI). Sessions run later than weekdays around holidays, so this is never earlier than k business days.
- Cash and hurdle: cash earned from close t to close t+1 = DTB3 known at t (lagged 1 session) / 252, on the discount-basis quote. The same series is the Sharpe hurdle, so an all-cash book has excess return 0.
- S1 12-month excess return = price ratio between this month-end session and the month-end session 12 calendar months earlier, minus compounded cash over the same sessions. 'Enters after 12m of history' = the asset has a price at that earlier month-end. N = number of eligible assets, so a long/flat asset with a negative signal still counts in N. EWMA vol: recursive exponentially weighted mean/variance of daily total returns, alpha = 1/61, annualized x sqrt(252), demeaned (as in Moskowitz et al.).
- S1 with few eligible assets: 1994-01 to 2002-08 only SPY is eligible (N=1), so S1 is a single SPY position sized 0.40/sigma and clipped at 2.0x. That is the rule as written; nothing was changed.
- S2 enters at the close before a scheduled announcement day and exits at the announcement-day close (two units of turnover per event). Live from the first 1994 session. Extra lag does not change it: its only input is a calendar published months ahead.
- S3 'DGS10 below its own 252-day mean': the mean of the last 252 native DGS10 observations (FRED business days), compared with the same-dated DGS10 print, both after the 1-day lag.
- S4 'DNSI 21 business days earlier (lagged)': the lagged, session-aligned DNSI value 21 SPY sessions before the decision session. Strict '>' holds SPY; a tie holds IEF.
- S5 '30-day mean': mean of the 30 native calendar-day EPU observations ending on the observation date (full windows only), then lagged 1 session. '252-day 80th percentile': linear-interpolation (type 7) percentile of that lagged series over the last 252 SPY sessions including today.
- BOOK sleeve vol: sample stdev of each sleeve's own daily NET returns (at the run's cost level) over the 252 sessions ending at the rebalance close. A sleeve that sat in cash for the whole window has near-zero vol and therefore takes almost all of BOOK's risk budget; that is the pre-registered rule and is reported, not fixed. BOOK goes live once all four sleeves have 252 returns.
- Post-publication start = journal issue date of the source paper (S3: the later of its two papers; BOOK: its last component's). S2 post-publication = 2016+ (first full year after the 2015 JF article; the KWG 2021 test window).
- Verdict 'still positive at 10 bps' = full-sample AND post-publication Sharpe both > 0 at 10 bps.
- DSR: N = 7 primary trials; cross-trial variance = sample variance (n-1) of the 7 daily Sharpe ratios at the 5 bps base case; skew/kurtosis are each trial's own daily excess-return moments.
- Lag sensitivity: +1 session on every signal input - FRED/EPU/DNSI availability, S1 prices and EWMA vol, BOOK sleeve vol. Execution timing is unchanged.
- Long sample: synthetic 10y returns before IEF's first traded return (2002-07-31), IEF after. Sample is still bounded by the master calendar (SPY from 1993-01-29). Modified duration = (1-(1+y/2)^-20)/y.
- Yahoo's bar for the current session is dropped when the download happened before 16:20 ET that day: it is an intraday price, not a close.

## Interpretations (v2)

- Data vintage: the v2 backtest runs --offline on the same cache bytes as v1 (data through 2026-10-08), so a v1 trial's re-score differs from its v1 record ONLY through N and the cross-trial variance. Refreshing would also have destroyed the bytes v1 reproduces from. The v1 trials' full-sample statistics are checked equal to results/summary.json.
- S1-U = s1() with cap = 1.0 in both places S1-LF uses 2.0: the month-end target is scaled down proportionally (engine.cap_gross) and the engine cuts a drifted book back to 1.0x at every close, costed. Signal, 0.40/sigma/N sizing, N counting and month-end timing are S1-LF's code path, not a copy.
- BOOK-EW sleeves S1-U, S3, S4, S5 at a fixed 0.25. Instrument target = sum of 0.25 x each sleeve's CURRENT target (not its drifted holding), the same re-true mechanics as v1 BOOK. It trades on its first live row, at every month-end and on any row where a sleeve trades; it drifts otherwise. 'Live once all four sleeves are live' = the first row where every sleeve has a target (2002-08-02, S4's first week-end); there is no 252-day vol warm-up because nothing is estimated. Cap 1.0 at every close (it cannot bind: every sleeve is long-only and <= 1.0 gross).
- BOOK-EW post-publication start = 2022-06-01, the issue date of its last component (S4), mirroring v1 BOOK. The 1/N paper (2009) is older than the sleeves it blends.
- S6 cycle day: the weight at close i is for the NEXT session. Day -1 and day 0 are tested first, against the next scheduled meeting via the NYSE rules for the next one and two sessions. Otherwise d = the number of SPY sessions after the latest scheduled meeting on or before close i, through the next session (the meeting's own session is day 0). Past sessions come from the SPY calendar, future ones from the NYSE rules, never from the next row of data. Week bounds are inclusive: long on d in -1..3, 9..13, 19..23, 29..33; every other d, including all d > 33 and days -6..-2 that fall outside 29..33 of the previous cycle, is cash.
- S6 calendar: fomc_meetings.json with scheduled: true and date >= 1994-02-04, the same filter as S2. Unscheduled meetings (e.g. 2019-10-04) never anchor a cycle. Before the first 1994 meeting there is no anchor, so S6 is in cash except days -1 and 0 of 1994-02-04. Live from the first 1994 session, as S2.
- S6 lag+1: unchanged, as for S2. Its only input is a calendar published in advance, so a data lag does not apply. The execution delay of the paper fill rule is a different thing and is listed under 'What this does NOT model'.
- S6 subperiods: return dates before 2014-01-01 / 2014-01-01 to 2019-09-30 / from 2019-10-01. The last one is S6's post-publication window.
- DSR at N = 10: cross-trial variance = sample variance (n-1) of the 10 trials' full-sample daily Sharpe ratios at the 5 bps base case, the v1 method with N and the trial set widened. Each trial keeps its own sample start. The v1 verdicts at N = 7 are read from results/summary.json as written, never recomputed.
- Not-gate comparisons use the strategy's post-publication window and the same session set: SPY and 60/40 Sharpe over DTB3, and 'excess return over 60/40' = strategy post-publication CAGR minus 60/40 post-publication CAGR (geometric, annualized, percentage points per year).
- Paper book: in_paper_book = (N = 10 verdict == GO-PAPER). A strategy whose latest ledger signal line disagrees with that gets ONE book_change record (old verdict + N = 7 DSR, new verdict + N = 10 DSR). It takes effect from that strategy's next signal line; past lines are never edited. Exits are what the pre-registration names; an entry would be recorded the same way.
- Ledger: one 'prereg' record carrying PREREGISTRATION-v2.md's sha256 is appended after the genesis line and before any line that references the v2 hash. v2-era signal lines carry prereg_sha256 (v1, unchanged meaning) and prereg_v2_sha256. verify fails (1) on a line that references a pre-registration hash before its genesis/prereg record and on a second prereg record for one file, and returns 2 when PREREGISTRATION-v2.md is missing or no longer matches its record.
- today: v2 mode switches on when PREREGISTRATION-v2.md sits next to PREREGISTRATION.md. It needs results/summary-v2.json computed under the same v2 hash, and it refuses to append to a ledger that verify does not pass. An existing signals-<date>.json is never rewritten; if it lacks strategies, the full 10-strategy snapshot for that date goes to signals-<date>-v2.json.
- trials.jsonl: the three v2 trials are logged as kind 'primary'. The seven v1 trials re-scored at N = 10 are logged as kind 'rescore' so a later count of primary trials stays at 10, not 17.
- equity_monthly-v2.csv = v1's columns (same rows, same values: same data) with S1-U, BOOK-EW, S6 appended. The v1 files are not touched.

## Data actually used

| series | first | last | obs | note |
|---|---|---|---|---|
| SPY | 1993-01-29 | 2026-10-08 | 8481 | dropped unfinished session 2026-10-09 |
| EFA | 2001-08-27 | 2026-10-08 | 6316 | dropped unfinished session 2026-10-09 |
| EEM | 2003-04-14 | 2026-10-08 | 5910 | dropped unfinished session 2026-10-09 |
| IEF | 2002-07-30 | 2026-10-08 | 6088 | dropped unfinished session 2026-10-09 |
| TLT | 2002-07-30 | 2026-10-08 | 6088 | dropped unfinished session 2026-10-09 |
| GLD | 2004-11-18 | 2026-10-08 | 5506 | dropped unfinished session 2026-10-09 |
| DBC | 2006-02-06 | 2026-10-08 | 5201 | dropped unfinished session 2026-10-09 |
| UUP | 2007-03-01 | 2026-10-08 | 4934 | dropped unfinished session 2026-10-09 |
| DTB3 | 1954-01-04 | 2026-10-07 | 18183 | 800 missing ('.') skipped |
| DGS10 | 1962-01-02 | 2026-10-07 | 16177 | 720 missing ('.') skipped |
| T10Y3M | 1982-01-04 | 2026-10-08 | 11195 | 484 missing ('.') skipped |
| USEPUINDXD | 1985-01-01 | 2026-10-08 | 15256 |  |
| DNSI | 1980-01-01 | 2026-10-04 | 17060 | sheet 'Data', headers {"A": "date", "B": "News Sentiment"} |
| FOMC | 1994-02-04 | 2027-12-08 | 272 | 272 scheduled announcements >= 1994-02-04 (262 inside the price sample) |

Calendar check: 8481 SPY sessions 1993-01-29 to 2026-10-08. Sessions the NYSE rules expect but SPY lacks: 2001-09-11, 2001-09-12, 2001-09-13, 2001-09-14, 2012-10-29, 2012-10-30. SPY sessions the rules call closed: none. Months without exactly one month-end: none.
Daily moves > 15% (kept, not patched): {"EFA": [["2008-10-13", 0.1589]], "EEM": [["2008-10-13", 0.2277], ["2008-10-15", -0.1617], ["2008-10-28", 0.2093]]}.
