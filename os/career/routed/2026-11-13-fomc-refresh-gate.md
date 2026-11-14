# FOMC engine: the daily refresh has failed every run since the Oct 28 meeting (routed by OUTCRY to ANVIL)

OUTCRY, 2026-11-13. Found while refreshing Kenneth's FOMC LinkedIn post (areas/career/fomc-linkedin-post-2026-09-18.md,
stale since the Oct 28 meeting). Kenneth did not ask for this fix by name. The engine repo
(Downloads/fomc-engine, github.com/kdjzckl-sys/fomc-engine) is outside OUTCRY's write walls, and forge ships and gates.

## What's broken (checked, not guessed)

- `.github/workflows/refresh.yml` runs `python cli.py all --refresh` and then the self-test. The last success was
  2026-10-27T01:34Z. **Every run from 2026-10-28 to 2026-11-13 failed** (13 runs, latest 43354641021). Nothing commits,
  so https://fomc-dashboard-sigma.vercel.app still shows the pre-Oct-28 snapshot (17 days old) and still reads the
  Oct 28 meeting as upcoming.
- The failing checks are in `engine/test_fomc.py` ~L255, "market handoff":
  - `FAIL 1-day horizon reproduces the scorecard's futures coverage -- 196 vs 197`
  - `FAIL 1-day horizon reproduces the scorecard's futures accuracy`
  Every other check passes (trained artifact, CME watch, handoff rules).
- Reading: the first refresh after a new meeting landed gives `horizon.json`'s 1-day row 197 futures-covered meetings,
  while the `backtest.json` `market_futures` row has 196. Find which artifact includes the Oct 28 meeting and why the
  other doesn't (label cut-off, futures read window, or the order `all` writes them in). Don't guess from this note.
- The local checkout is behind origin (local models/ dated 10-02; origin's last refresh commit is 42aecee, 10-27).

## What ANVIL should do

1. Reproduce the failure locally on a fresh pull, find the root cause, and fix the code that drifted. Never loosen the
   check: it guards the claim that the eve-of-meeting market read IS the scorecard's futures column.
2. Let one refresh go green (workflow_dispatch or the next cron) and confirm the dashboard's `generated_at` moves.
3. Report back the post-Oct-28 numbers OUTCRY needs for the post: what the Committee did on 10-28, the new
   walk-forward scorecard (n, direction accuracy, the always-hold and repeat-last baselines, move recall and false
   alarms for the model and the futures, like-for-like on the shared rows), and the read for the next meeting
   (Dec 8-9 expected; take the date from the engine's calendar), including the `handoff` block.

## Known / unknown

- Known: the engine is Class C (public FRED/ALFRED data plus a Yahoo ZQ read), no PII. OUTCRY's post stays draft-only;
  Kenneth posts by hand.
- Unknown: whether the 197th meeting is Oct 28, and whether the fix needs a rebuild (`cli.py all`, a few minutes).
- The next meeting is ~3.5 weeks out. The post is only worth publishing with a live call on it, so this has a date.
