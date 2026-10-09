# Strategy-book lab

A backtest and paper-trading lab that implements `PREREGISTRATION.md` exactly. Rules,
parameters and the verdict rubric are fixed there. A change to any of them is a new trial
and goes in `results/trials.jsonl`. It uses the Python 3.11 standard library only, and
places no orders, holds no keys and talks to no broker.

## Run (from this folder)

```
python run.py backtest        # v1 (N = 7): results/summary.json, RESULTS.md, equity_monthly.csv, trials.jsonl
python run.py backtest-v2     # v2 (N = 10): results/summary-v2.json, RESULTS-v2.md, equity_monthly-v2.csv, trials.jsonl
python run.py today           # current targets -> paper/signals-<signal date>.json + paper/ledger.jsonl
python run.py mark            # mark the paper book to the latest closes -> ledger
python run.py verify          # check the ledger hash chain; exit 1 broken, 2 pre-registration changed
python news/collect.py        # append new headlines to news/headlines.jsonl (always exits 0)
python -m unittest -v         # tests; offline (cache, or a synthetic fixture if no cache)
```

`--offline` uses `.cache/` only. `--refresh` re-downloads. Downloads are cached in
`.cache/` (gitignored) and refreshed when they are more than a day old. `FOMC_MEETINGS_PATH`
overrides the FOMC calendar path. The calendar file is read and never written.

## Data

| input | source |
|---|---|
| SPY EFA EEM IEF TLT GLD DBC UUP | Yahoo chart API `query1.finance.yahoo.com/v8/finance/chart/{SYM}` with `indicators.adjclose` (total return) |
| DTB3, DGS10, T10Y3M, USEPUINDXD | FRED `fred.stlouisfed.org/graph/fredgraph.csv?id={ID}` |
| Daily News Sentiment Index | SF Fed `frbsf.org/wp-content/uploads/news_sentiment_data.xlsx`, sheet `Data`, headers `date` / `News Sentiment` |
| FOMC announcement days | `fomc-engine/engine/data/fomc_meetings.json`, `scheduled: true`, `date >= 1994-02-04` |
| Headlines (forward only) | `federalreserve.gov/feeds/press_all.xml`, `feeds.finance.yahoo.com/rss/2.0/headline?s=SPY,TLT,GLD` |

## Clock

- The master calendar is SPY sessions.
- A weight decided at close t earns the return of session t+1. Nothing executes on the bar that made the signal.
- An observation dated d with a publication lag of k becomes usable at the close of the k-th SPY session strictly after d: k = 1 for FRED and EPU, k = 5 for DNSI.
- Values are forward-filled from the past only.
- Realized prices and yields used for P&L are placed on their own session, with no lag.
- Month-end, week-end and "the session before an FOMC day" come from the published NYSE holiday rules, never from the next row of data.
- `test_lab.py` truncates every input at random dates and requires every strategy's weights up to that date to stay identical. It also checks that the truncation test catches a deliberately leaky strategy.

Paper fills use **the first NYSE close after the ledger record is written**. A post-close
`today` run therefore fills one session later than the backtest convention. Compare the
forward record with the lag+1 robustness column, not the base case.

## Interpretations (ambiguous rules, resolved toward no leakage and higher cost)

The full text is in `run.py` (`INTERPRETATIONS`) and is reprinted in `results/RESULTS.md`.

- **Trading frequency.** A strategy trades only on its rebalance rows and drifts between them. The 2.0x gross cap is enforced at every close, and the cut-back is costed.
- **Calendar.** NYSE rules plus closures announced in advance. 9/11 and Sandy are excluded because they were not known ahead.
- **Lags.** Counted in SPY sessions, which is never earlier than business days.
- **Cash.** DTB3 known at t, divided by 252. It is also the Sharpe hurdle.
- **S1.** The 12-month return runs month-end to month-end. The asset is eligible if it has a price at the earlier month-end. N counts eligible assets. EWMA vol: alpha 1/61, demeaned, x sqrt(252). From 1994 to 2002 only SPY is eligible, so S1 is a single SPY position capped at 2.0x.
- **S2.** Enter at the close before a scheduled announcement day, exit at the announcement close. The extra lag does not apply, because the calendar is published in advance.
- **S3.** The 252-day mean uses native DGS10 observations, compared with the same-dated print. Both carry a 1-session lag.
- **S4.** Lagged DNSI at t versus 21 sessions earlier. Strict `>`; a tie goes to IEF.
- **S5.** The 30-day mean uses native calendar-day EPU (full windows only). The 80th percentile is type 7, taken over the last 252 sessions including today.
- **BOOK.** Sleeve vol is the sample stdev of 252 daily net sleeve returns. A sleeve sitting in cash gets almost all the weight. That is the rule as written, and it is reported.
- **Post-publication.** Starts at the journal issue date: S1 2012-05, S3 2018-02 (the later source), S4 2022-06, S5 2015-01, BOOK 2022-06 (its last component), S2 2016+.
- **Verdict "positive at 10 bps".** Full-sample and post-publication Sharpe both > 0.
- **DSR.** N = 7, using the sample variance of the 7 daily Sharpes.
- **Lag+1.** Every signal input moves one session later. Execution is unchanged.
- **Long sample.** Synthetic 10y bond before IEF, with D_mod = (1-(1+y/2)^-20)/y.
- **Intraday bar.** Yahoo's unfinished current-session bar is dropped before 16:20 ET.

## v2 (`PREREGISTRATION-v2.md`, sha256 `bceee2a4...1c61`)

v2 adds three trials (S1-U, BOOK-EW, S6) and re-scores all ten at a cumulative N = 10. The v1
files (`RESULTS.md`, `summary.json`, `equity_monthly.csv`) are the v1 record and only `backtest`
writes them. `backtest-v2` writes the `-v2` files. Once `PREREGISTRATION-v2.md` sits next to
`PREREGISTRATION.md`, `today` records all ten strategies, and `in_paper_book` follows the N = 10
verdicts in `summary-v2.json`. The ledger joins v2 with one `prereg` record, appended after the
genesis line and before any v2 signal line. `verify` checks that record's hash against the file,
the same way it checks genesis.

### Interpretations (v2)

The full text is in `run.py` (`INTERPRETATIONS_V2`) and is reprinted in `results/RESULTS-v2.md`.

- **Data vintage.** v2 ran `--offline` on v1's cache bytes (through 2026-10-08), so a v1 trial's re-score differs only through N and the cross-trial variance. The v1 trials' full-sample stats are checked against `summary.json`.
- **S1-U.** This is `s1()` with `cap=1.0`. The month-end target is scaled down proportionally, and drift is cut back to 1.0x at every close, costed. Signal, sizing and timing are S1-LF's code path.
- **BOOK-EW.** Weights are a fixed 0.25 on S1-U/S3/S4/S5, applied to each sleeve's current target with v1 BOOK's re-true mechanics. It trades on its first live row, at month-end and whenever a sleeve trades. "Live" = every sleeve has a target (2002-08-02); there is no vol warm-up. Post-publication starts 2022-06-01, the issue date of its last component, as for BOOK.
- **S6.** The weight at close i is for the next session. Day -1 and day 0 are checked first against the next scheduled meeting, using the NYSE rules for the next one and two sessions. Otherwise d = the number of SPY sessions since the latest scheduled meeting on or before close i, through the next session. Bounds are inclusive: long on d in -1..3, 9..13, 19..23, 29..33, cash otherwise. Unscheduled meetings never anchor a cycle. With no anchor (before 1994-02-04), it is cash. Lag+1 is ignored because a calendar has no data lag (as for S2). Subperiods are <2014 / 2014-01-01 to 2019-09-30 / >=2019-10-01.
- **DSR at N = 10.** The variance is the sample variance of the 10 base-case daily Sharpes. The v1 N = 7 verdicts are read from `summary.json` and never recomputed.
- **Not gates.** These use the post-publication window and its session set: SPY and 60/40 Sharpe, and excess return = strategy CAGR minus 60/40 CAGR.
- **Paper book.** `book_change` (old verdict + N = 7 DSR, new verdict + N = 10 DSR) is written once when a strategy's latest ledger line disagrees with its N = 10 membership. It takes effect from that strategy's next signal line.
- **Ledger checks.** `verify` fails (1) on a line that references a pre-registration hash before its registration, and on a second registration of one file. It returns 2 when `PREREGISTRATION-v2.md` is missing or changed. `today` refuses a ledger that does not verify, and refuses a `summary-v2.json` computed under a different v2 hash.
- **Snapshots.** An existing `signals-<date>.json` is never rewritten. If it lacks strategies, the 10-strategy snapshot goes to `signals-<date>-v2.json`.
- **`trials.jsonl` kinds.** The v2 trials are logged as kind `primary`, and the v1 trials re-scored at N = 10 as `rescore`, so a count of primary trials stays at 10.

### v2 run log

- `bc80dee6a15d` (2026-10-09T20:55:45Z): the first v2 run. A watchdog `git pull --rebase --autostash` fired mid-run and reverted the uncommitted lab sources on disk. The run's numbers came from the v2 modules already in memory, but its `code_sha256` (`597d4660...`) is the hash of the reverted v1 files, not of the code that ran. Its 52 trial lines stay in `trials.jsonl` as written.
- `5c3b35d91e8d`: the same rules and data on the restored sources (`code_sha256` `69a44732...`). Every logged statistic equals run `bc80dee6a15d`. `RESULTS-v2.md` and `summary-v2.json` come from this run.

## Known limits

- **The paper fill lags S2 and S6 by one session (v2 finding).** The fill rule fills at the first NYSE close after the record is written, so the forward record runs one session behind the backtest. For S2 and S6 the lag+1 column does not cover that, because a calendar input has no data lag. Their forward record measures the rule shifted by a session. Fixing that is a rule change.
- **Turnover sums are hash-seed dependent at the last bit.** `engine.run` sums turnover over a `set`, whose order follows Python's per-process hash seed. `summary.json` reproduces to about 1e-16, not bit for bit. `RESULTS.md` and the CSVs reproduce exactly.

See "What this does NOT model" in `results/RESULTS.md`:

- Taxes, slippage beyond the flat cost, broker cash rates below T-bills, margin calls, borrow recalls.
- ETF tracking, futures-roll and closure risk.
- An ETF universe picked with hindsight.
- Current-vintage data. The DNSI history is re-estimated and its source archive changed in 2021, and EPU counts can be revised. **S4, S5 and BOOK therefore run on revised sentiment data that no lag can fix.**

News sentiment is not backtested at all. `news/collect.py` only starts the point-in-time
clock. Nothing schedules it yet; it collects only when it is run.
