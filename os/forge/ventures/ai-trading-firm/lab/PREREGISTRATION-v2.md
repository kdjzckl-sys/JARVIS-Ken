# Pre-registration: strategy book v2

Written 2026-10-09 by ANVIL, after v1's results and before any v2 code or backtest
existed. v1 (`PREREGISTRATION.md`) is frozen. Its sha256 sits in the ledger's genesis line,
so this file adds to it and never edits it. The v1 conventions (clock, lags, costs, cash,
leverage, the 2.0x cap default, the verdict rubric and the real-money gate) all carry over
unchanged unless a line below says otherwise.

## Why a v2 exists

v1 found two flaws in its own rules and one gap:
1. **S1-LF runs about 1.6x average gross**, so trading it with real money needs margin.
   The real-money version has to be unlevered, and that is a different strategy.
2. **BOOK's inverse-vol weighting** piled into S3, which is mostly cash (S3 held over 90% in
   64 of 278 rebalances; average gross 0.19 since 2022-06).
3. **The FOMC-cycle evidence** (Cieslak, Morse, Vissing-Jorgensen 2019) was deliberately
   left out of v1. It's the remaining well-documented macro-rates calendar effect.

## New trials (3). Cumulative trial count: N = 10.

| id | name | source | rule |
|---|---|---|---|
| S1-U | Trend, long/flat, unlevered | Moskowitz, Ooi, Pedersen (2012) | Identical to S1-LF (same signal, same 0.40/sigma/N sizing, same month-end rebalance), except the gross cap is **1.0x** instead of 2.0x. The cap is applied proportionally (engine `cap_gross`) at every close. |
| BOOK-EW | Equal-weight blend | DeMiguel, Garlappi, Uppal (2009) RFS: no optimized weighting reliably beats 1/N out of sample | Sleeves S1-U, S3, S4, S5 at **0.25 each**, re-trued at month-end and whenever a sleeve trades. Gross cap 1.0x. Goes live once all four sleeves are live. |
| S6 | FOMC-cycle even weeks | Cieslak, Morse, Vissing-Jorgensen (2019) J. Finance 74(5): the equity premium since 1994 was earned in even weeks of FOMC cycle time | Count trading days d relative to the scheduled FOMC announcement day (d = 0), from the fomc-engine calendar (`scheduled: true`, 1994+). The paper defines week 0 as days -1..3, week 2 as 9..13, week 4 as 19..23 and week 6 as 29..33 (verified from the authors' 2015 draft text). Hold SPY for the return earned on day d (close d-1 to close d) when d falls in an even week, and hold cash otherwise. Day -1 counts relative to the NEXT meeting and takes precedence over a late day of the previous cycle; any d > 33 is cash. The weight is set at close d-1 from a calendar published in advance. Post-publication starts 2019-10-01. |

## Scoring (fixed now)

- **The deflated Sharpe ratio uses N = 10 for every strategy from now on, v1 included.** The
  cross-trial variance comes from all 10 trials' daily Sharpe ratios. The v1 verdicts
  computed at N = 7 stay in history as written. RESULTS-v2 re-scores all 10 at N = 10, and
  if a v1 GO-PAPER falls below the gate at N = 10, it **leaves the paper book**. That exit is
  recorded in the ledger as a record, and the strategy's past lines are never edited.
- Same verdict rubric as v1: GO-PAPER needs DSR > 0.95, post-publication Sharpe > 0.30, and
  a positive Sharpe at 10 bps (both full and post).
- **Reported for every strategy, but not a gate:** post-publication Sharpe of SPY and of 60/40
  on the same window, and post-publication excess return over 60/40. v1 showed that passing
  the gates is not the same as beating buy-and-hold, and the report has to make that visible.
- Robustness as in v1: costs at 0/5/10/25 bps, lag +1, and pre/post-publication subperiods.
  S6 subperiods: 1994-2013 (inside the paper's sample), 2014-2019-09, and 2019-10+.

## Ledger

v2 strategies join the existing chain. The first v2 line is a `prereg` record carrying this
file's sha256, appended before any v2 signal. Nothing earlier in the chain changes.
