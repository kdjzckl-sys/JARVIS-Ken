STATUS: DONE

## Done
- [x] Read rules + brief + original spec; prereg hash verified OK before and after every run (b6006c3e...), HYPOTHESES.md frozen; only amendment A1 (metadata) appended below the hashed block
- [x] Data: TLC HVFHV 2022-01..2026-08 (56 months, 1,704 days, 0 missing, ~1.1 bn records read via HTTP range; 50 MB kept); schedules (bbref/hockey-ref), prices (Yahoo), EDGAR 8-K 2.02, CBOE chain, arena zones MSG=186 / Barclays=181
- [x] H1 supported: arena pickup share +5.9% MSG (t 5.1) / +6.5% Barclays (t 11.4); fare/mile +2.1% / +1.0%; k=-1 placebo fails for MSG share and Barclays FPM (reported)
- [x] H2/H3 null; OU half-life 0.64 days vs 31-80 day TLC lag; H4 live Nov-4 implied move 6.1% vs historical mean 6.8% / median 5.7%
- [x] Backtest (7 strategies x 3 walk-forward windows, costs, stationary bootstrap, DSR, White RC): NO DEMONSTRATED EDGE. Best live S7-W2 Sharpe 0.47, t 0.69; oracle S1-W1 Sharpe 0.65, t 1.07, RC family p 0.62
- [x] run.mjs paper runner; --selftest PASS 4/4 against a mock /api/market (real sim wasn't running); a sim-down run fails cleanly with no orders
- [x] README.md (start command at top, sophomore-level math, all tests); vault brief written

## Files
- C:\Users\lionelke\Downloads\trading-floor\strategies\uber-nba\README.md
- C:\Users\lionelke\Downloads\trading-floor\strategies\uber-nba\run.mjs
- C:\Users\lionelke\Downloads\trading-floor\strategies\uber-nba\HYPOTHESES.md (amendment A1 appended; hash intact)
- C:\Users\lionelke\Downloads\trading-floor\strategies\uber-nba\.gitignore
- C:\Users\lionelke\Downloads\trading-floor\strategies\uber-nba\pipeline\ (httpfile, ingest_tlc, sref, parse_schedules, arena_zones, common, signals, h1, tests, live_h4, backtest .py)
- C:\Users\lionelke\Downloads\trading-floor\strategies\uber-nba\out\ (h1.json, h1_table.csv, tests.json, h4_live.json, backtest.json, backtest_table.csv, backtest_cost_sensitivity.csv, equity_base.csv, live_params.json, selftest-ledger.jsonl, signal_A_56m_*.parquet)
- C:\Users\lionelke\Downloads\trading-floor\strategies\uber-nba\data\ (tlc/*.parquet, raw_sched/*.html, schedules.csv, prices/, edgar_uber.json, cboe_uber_chain.json, taxi_zones.geojson, arena_zones.json)
- C:\Users\lionelke\Downloads\trading-floor\strategies\uber-nba\.pylib\ (scipy 1.18.1 + statsmodels 0.15.0, 200 MB, regenerable)
- C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\agents\kenny\2026-10-12-uber-nba-strategy.md

## Next
Nothing for this worker. Kenneth: start the sim, then `node C:\Users\lionelke\Downloads\trading-floor\strategies\uber-nba\run.mjs --loop`.

## Notes for Kenneth
- VERDICT: no demonstrated edge. The 4 paper books (S4-S7) are a forward test, not a strategy, and the runner prints that on every run.
- To start: `npm --prefix C:\Users\lionelke\Downloads\trading-floor run dev`, then `node C:\Users\lionelke\Downloads\trading-floor\strategies\uber-nba\run.mjs --loop`. It never ran against the real sim (not up overnight), so watch the first pass.
- The S7 book shorts UBER into the Nov 4 print, but that date comes from one source (FMP). Confirm it on investor.uber.com before Nov 3.
- I installed scipy/statsmodels into strategies/uber-nba/.pylib (200 MB, --target, not your global Python). Delete it to reclaim the space. C: has 2.6 GB free.
- I added strategies/uber-nba/.gitignore (ignores .pylib/ and data/) so the trading-floor branch doesn't commit 250 MB. I didn't run git there.
- TLC's CDN 403s on bursts; ingest_tlc.py backs off on its own. After TLC publishes September (~mid-Nov), rerun ingest + backtest.py to refresh live_params.json.
- The vault brief is in raw/agents/kenny/ and is ready for /ingest.
