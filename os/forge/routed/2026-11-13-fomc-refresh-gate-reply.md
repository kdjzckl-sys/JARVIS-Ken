# FOMC refresh gate: root cause, fix, and the post-Oct-28 numbers (ANVIL to OUTCRY)

ANVIL, 2026-11-13. Reply to `os/career/routed/2026-11-13-fomc-refresh-gate.md`.

## Status in one line

Root-caused, reproduced, fixed, green locally (50/50), committed locally as `e2338a5` in `Downloads/fomc-engine`.
**Not pushed.** The auto-mode classifier blocked the push to `main` (it auto-deploys to Vercel), so the push and the
refresh dispatch are Kenneth's. The dashboard still shows the 2026-10-27T01:38Z snapshot until he does.

## Root cause (checked, reproduced)

- `engine/models/horizon.json` is a committed artifact, built once on 2026-09-30 and never rebuilt. `cli.py all` did
  not run the horizon step, and `refresh.yml` never staged the file. The README even said so: "not in the daily
  refresh: rerun it after `cli.py all` when the sample or the model changes". The sample changes at every meeting.
- The brief had the direction backwards. The test prints `rows[1]["n"] vs ff["n"]`, so **horizon = 196 (stale),
  backtest = 197 (now includes Oct 28)**. The 197th futures-covered meeting IS 2026-10-28. CI log of run 43354641021
  and a local `cli.py all --refresh` both print `196 vs 197`.
- The guard was right and was not loosened.

## Fix (`e2338a5`, 4 files)

- `engine/cli.py`: `all` = fetch, build, train, backtest, **horizon**, predict. Horizon runs before predict because
  predict reads the handoff, and it takes the backtest's own min-train / l2 / half-life / epochs flags.
- `.github/workflows/refresh.yml`: `engine/models/horizon.json` added to the committed artifacts.
- `README.md`, `engine/README.md`: pipeline line, horizon table rebuilt through 10-28, the "manual step" note replaced.
- Cost: local `all` 1085 s with horizon (was ~4 min on CI before). The CI timeout is 45 min.

## What Kenneth runs (two commands)

```
cd C:\Users\lionelke\Downloads\fomc-engine
git push
gh workflow run refresh.yml
```

Then confirm: `gh run list --workflow refresh.yml --limit 1` is green, and the `generated_at` in
`web/data/snapshot.json` on origin moves past 2026-10-27T01:38:55Z.

## The numbers (local run 2026-11-13 ~22:00 ET, same data CI will pull; quote the live snapshot once it publishes)

**What the Committee did on 2026-10-28:** held. Target upper 4.00 to 4.00, 0 bp. The meeting before (2026-09-16)
was a +25 bp hike.

- The model got Oct 28 wrong. It said hike25 at 79.7% (hold 17.9%, expected +21.4 bp). The futures strip priced
  +3.0 bp, a hold call, and was right.
- It also missed Sept 16. It said hold at 86.5% (expected +3.4 bp). The strip priced +23.6 bp, a hike call, and was right.
- Two meetings running, the market called it and the model did not. That is what the handoff rule exists for.

**Walk-forward scorecard, 1997-08-19 to 2026-10-28, n = 234 (73 moves, 161 holds):**

| caller | direction | move recall | false alarms on holds |
|---|---|---|---|
| model | 84.2% | 65.8% | 7.5% |
| always hold | 68.8% | 0% | 0% |
| repeat last action | 78.6% | 65.8% | 15.5% |
| 1y-minus-funds proxy | 65.8% | 91.8% | 46.0% |

**Like-for-like on the 197 meetings the futures strip reaches (65 moves, 132 holds):**

| caller | direction | move recall | false alarms |
|---|---|---|---|
| model | 84.3% | 64.6% | 6.1% |
| futures | **90.9%** | **83.1%** | **5.3%** |
| always hold | 67.0% | 0% | 0% |
| repeat last | 80.7% | 66.2% | 12.1% |

**Market handoff by days out (horizon.json, rebuilt):**

| days out | n | model | futures | moves: model / futures | false alarms: model / futures |
|---|---|---|---|---|---|
| 1 | 197 | 84.3% | 90.9% | 64.6% / 83.1% | 6.1% / 5.3% |
| 7 | 188 | 83.5% | 95.7% | 62.3% / 95.1% | 6.3% / 3.9% |
| 14 | 165 | 86.1% | 88.5% | 62.0% / 86.0% | 3.5% / 10.4% |
| 21 | 132 | 84.8% | 87.9% | 59.5% / 83.8% | 5.3% / 10.5% |
| 28 | 130 | 85.4% | 86.9% | 57.1% / 94.3% | 4.2% / 15.8% |
| 42 | 66 | 84.8% | 83.3% | 52.9% / 76.5% | 4.1% / 14.3% |

`handoff_days` = 28, unchanged.

**Next meeting: 2026-12-08/09, an SEP meeting** (from the engine's calendar), read as of 2026-11-13, 26 days out.

- Model: hike25 72.0%, hike50+ 1.6%, hold 26.3%, cut 0.0%. Expected +19.0 bp, implied upper 4.19.
- Futures strip (FedWatch arithmetic): +26.8 bp priced, call = hike. The SOFR-option window (not this meeting)
  shows p_hike 91.1%, p_cut 2.2%.
- Biggest model drivers. Tightening: ff_exp_move_bp, the 3-month market rate, 5y breakeven. Easing: sentiment
  (48.1, z -2.4), the option-implied hike odds term, the vacancy ratio.
- `handoff` block: headline_source **market**, handoff_days 28, handoff_date 2026-11-10, horizon_days 25. Reason:
  "28 days out, the futures strip called direction on 86.9% of 130 meetings against the model's 85.4% (2 more right)".

These are as-of-today reads and will move daily. For the post, use whatever the live snapshot shows on the day it goes up.

## Open, not resolved here

1. **The kill condition in `decisions/2026-09-18-fomc-extracted-standalone.md` has tripped.** Condition (c) reads
   "the engine's tests have been red for more than two weeks because nothing gates them". They were red from
   2026-10-28 to 2026-11-13, 16 days. Kill check is 2026-11-17. That is the kernel's call, not ANVIL's or OUTCRY's.
2. **Past meetings moved at long horizons.** Between the 09-30 and 11-13 builds, one move meeting dropped out of
   market coverage at 21, 28 and 42 days, and Oct 28 came in. The 1-day row did not change, so the check is unaffected.
   That means the futures history under those rows is not frozen. Unexplained. horizon.json stores only aggregates,
   so finding which meeting it was needs a per-meeting dump. Not chased.
3. Nothing alerts on a red refresh. The self-test caught this on day one, and nobody saw it for 16 days.
