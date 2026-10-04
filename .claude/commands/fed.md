---
description: The FOMC reaction-function engine — what the Fed does at the next meeting, the drivers behind it, and the walk-forward record that says how much to trust it. Class C, deterministic, no spend.
---

# /fed [predict | watch | path | score | drivers | history | rebuild]

The learning layer on 36 years of FOMC decisions, and the ordered-logit predictor
that reads the next meeting off it. Everything is derived at run time from FRED /
ALFRED and the Board's own meeting calendar — no hand-typed dataset, no model
call, no spend. Constitution: `../fomc-engine/README.md` (long form: `engine/README.md`).
Dashboard: the repo's own `web/` app on :3050 -- **not** the cockpit, which no
longer carries /fed. Deployed at https://fomc-dashboard-sigma.vercel.app, refreshed
by `.github/workflows/refresh.yml` (weekdays 22:30 UTC + Sundays); the page shows
`generated_at` -- if it is more than ~3 days old, the job has stalled.

**The engine left this repo on 2026-09-18** and lives at
`Downloads/fomc-engine` (private: github.com/kdjzckl-sys/fomc-engine). JARVIS
reads it; it is no longer a declared career system. See
`decisions/2026-09-18-fomc-extracted-standalone.md`.

Still a **career** concern: this is desk-grade macro work, and being able to argue a
Fed call from a reaction function rather than a headline is the S&T interview.

## Read first
1. `../fomc-engine/README.md` — what the engine can and cannot do. The limits
   section is not boilerplate; quote it when Kenneth asks how much to trust a number.
2. `../fomc-engine/engine/models/backtest.json` — the walk-forward record. If it is
   missing or older than the last meeting, say so before quoting any probability.

## Steps
1. **predict** (default) — `python cli.py predict` in `../fomc-engine/engine`. Report the
   distribution, the expected move in basis points, the implied target, and the
   three or four features doing the most work on each side. Lead with the
   probability, never the argmax.
2. **watch** — `python cli.py watch` (`--n=8` default). The CME watch: what the
   fed funds futures strip prices at each upcoming meeting, FedWatch-style — the
   move priced at each meeting, the contract it came off, and the target-range
   distribution after each. This IS a rate path (the priced one), unlike `path`.
   Lead with the meeting-by-meeting odds, then the cumulative "above today's
   range", and always quote the SOFR-options cross-check beside the far rows:
   the two-outcome split cannot show a cut tail and the options can. Flag any
   row marked STALE. If a press "CME FedWatch" number disagrees with this, say
   both and note the press figure was not reproducible here (CME blocks
   automated access; this reads Yahoo's ZQ settlements).
3. **path** — `python cli.py path --n=4`. Report it with the caveat attached, in
   the same breath, every time: every meeting past the first is scored on
   *today's* data, so it is "what would they do if nothing changed", not a rate
   path. Do not let it be quoted as a terminal-rate forecast.
4. **score** — `python cli.py backtest`. Report direction accuracy **next to**
   always-hold, market-implied and repeat-last. A number without its baselines is
   not a result.
5. **drivers** — `python cli.py coefficients`. The fitted reaction function,
   signed. Useful when Kenneth wants to argue with the model rather than read it.
6. **history** — `python cli.py history --n=20`. What the Fed actually did.
7. **rebuild** — `python cli.py all`. Refetches the calendar and every series,
   relabels, retrains, rescores. Takes a few minutes; run it after a meeting or
   when a major print lands.

## Rules
- **Lead with the probability, not the label.** "68% hold, 27% cut25" is the
  answer. "Hold" is a lossy summary of it.
- **Always state the baseline.** The Fed holds ~71% of scheduled meetings. Any
  accuracy figure quoted without that is misleading, including by omission.
- **Name what beats it when it matters.** The model carries a reconstructed fed
  funds futures strip, but on the walk-forward record the raw futures column
  beats the model on direction (90.8% vs 84.7% on the same 196 meetings, read
  the eve of the meeting). `predict --json` now carries a `handoff` block from
  `engine/models/horizon.json` (`cli.py horizon`, measured by days-to-meeting):
  when `headline_source` is `market`, lead with the futures read and say why,
  quoting its `reason`. The market's edge is large only inside ~7 days
  (95.7% vs 84.0%); from 14 to 28 days out it is 1-3 meetings and it pays for
  it with 3-5x the model's false alarms on holds — say that, don't sell either.
- **Never fabricate a number the engine did not produce.** If a command fails or
  an artifact is missing, say which one and which command rebuilds it.
- **It is a prior, not a call.** The published model reads no statement language,
  dots, news or shock gauges. Those blocks exist (`--with-news`, `--with-text`,
  `--with-shock`) and were measured on 2026-09-30: news + shock call up to 6 more
  of 233 meetings right but worsen log loss at every L2 tested, so they are off.
  Quote that record, not "it has no text", when asked. The live meeting's own
  words are never readable by construction.
- Class C. If anything in this lane ever wants an LLM, that is a routing change
  and goes through `/council`, not through this command.
