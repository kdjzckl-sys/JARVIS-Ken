# LinkedIn post — the FOMC reaction-function engine

> **SUPERSEDED 2026-11-13 by os/career/posts/2026-11-13-fomc-december.md.** This version calls the Oct 28 meeting as
> upcoming (the Fed held; the model said hike at 79.7%) and quotes the 09-16 scorecard. Do not post it.

Written 2026-09-18. Artifact: `Downloads/fomc-engine` → github.com/kdjzckl-sys/fomc-engine.
Decision that made it showable: `decisions/2026-09-18-fomc-extracted-standalone.md`.
Every number below was read out of `engine/models/backtest.json` (trained 2026-09-18, walk-forward
through 2026-09-16) and `python cli.py predict`. Nothing here is from memory.

**Audience:** S&T desks, Stillman alumni, the recruiters in the career lane. Not a general feed
post. The north star it serves is live recruiting conversations, and the only reason to publish a
technical result is that someone replies to argue with it.

---

## BLOCKER — the repo is PRIVATE

`gh repo view` on 2026-09-18: `"visibility": "PRIVATE"`. Anyone who clicks a link to it sees a 404.

The entire argument for pulling the engine out of JARVIS was that a portfolio artifact has to be
handable. It still isn't. Two ways to ship:

1. **Flip it public** — `gh repo edit kdjzckl-sys/fomc-engine --visibility public`. This is your
   call, not mine, and it is one-way in practice: the code, the README and the scorecard are
   public forever after. Check `.env` is gitignored before you do it (it is, but look). Then the
   post carries the link.
2. **Post without a link**, ending on "happy to walk anyone through the repo." Weaker — it asks
   for a DM instead of handing over evidence — but it ships today and it still starts the
   conversation. The variants below are written so either works.

## The other thing to decide before posting

**This publishes a live call on a dated meeting.** October 28 is forty days out and the post is a
public scoreboard from the moment it goes up. That is the point — a call you can be wrong about in
public is the only kind worth making on a desk — but make it deliberately, and plan to post the
result on the 28th either way. A prediction posted and never scored reads worse than no prediction.

---

## Primary — the long version

> I built an ordered-logit model of the Fed's reaction function: 36 years of FOMC decisions, 57
> point-in-time macro and market features, scored walk-forward against the baselines it has to beat.
>
> The headline result is that it loses.
>
> Across 233 scheduled meetings since 1997 it gets direction right 84.6% of the time. That sounds
> like something until the baselines sit next to it — the Committee held at 68.7% of those meetings,
> and "repeat whatever they did last time" gets 79.0%.
>
> The number that matters is the 73 meetings where they actually moved. There the model calls 65.8%
> of moves, and cries "move" on 6.9% of holds. Then reconstruct what the market had already priced:
> CME's historical strip is paywalled, but it rebuilds out of the Nakamura–Steinsson replication
> archive, Yahoo's ZQ front contract and the Atlanta Fed's probability tracker. Fed funds futures
> call 83.1% of moves at a *lower* false-alarm rate, 5.3%. It beats the model on both axes at once,
> by 18.5 points of recall, at equal cost.
>
> Nothing was tuned to get there. A move counts as "priced" past ±12.5bp — half the smallest
> increment the Committee uses, picked before the number was computed. Tighten the band to ±10bp
> and the futures column gets better, not worse.
>
> Three choices lower that headline and are the reason I trust what's left of it. Point-in-time
> data through ALFRED, so a 1998 meeting never sees a CPI print that was revised in 2000.
> Walk-forward refit at every step — scaler, cutpoints, coefficients — not one fit scored on a
> held-out tail. And the baselines stated before the result rather than after.
>
> So what is it for. It's a distribution with an attribution behind it. The futures strip tells you
> what is priced and nothing about why. For October 28 the model reads 85.1% hike-25, 10.5%
> hike-50+, 4.4% hold — expected move +27.8bp, implied target 4.28%. And the single feature doing
> the most work on that call is the futures expectation itself, which is the model telling you
> exactly where it's borrowing its view from.
>
> Argue with the reaction function, not the headline. [Repo / happy to walk through it.]

## Short variant — if the long one feels like a lecture

> I built an ordered-logit model of the Fed's reaction function — 36 years of meetings, 57
> point-in-time features, scored walk-forward. Then I reconstructed the fed funds futures strip
> from free sources and scored that too.
>
> On the 73 meetings since 1997 where the Committee actually moved: my model calls 65.8% of them.
> The market calls 83.1%, at a lower false-alarm rate on holds. It beats me on both axes at once,
> and nothing about the test was tuned to produce that.
>
> Publishing the loss, because the alternative is one of the three leaks that make most published
> Fed accuracy meaningless — revised data backfilled into old meetings, one fit scored on a held-out
> tail, and baselines quoted after the result instead of before.
>
> What the model still gives you that the strip doesn't: a distribution with an attribution. For
> October 28 it reads 85% hike-25, expected +27.8bp. The largest single driver of that call is the
> futures expectation itself — which is the honest answer to where the view comes from.
>
> [Repo / happy to walk through it.]

---

## Numbers in the post, and where each one comes from

| claim | source | value |
|---|---|---|
| 233 meetings, 1997-08-19 → 2026-09-16 | `backtest.json` `n`, `from`, `to` | ✅ |
| direction 84.6% | `accuracy_direction` 0.84549 | ✅ |
| always-hold 68.7% | `baseline_always_hold` 0.68670 | ✅ |
| repeat-last 79.0% | `baseline_persistence` 0.78970 | ✅ |
| 73 moves | `n_moves` | ✅ |
| model on moves 65.8% | `move_accuracy_direction` 0.65753 | ✅ |
| model false alarm 6.9% | `false_alarm_rate` 0.06875 | ✅ |
| futures on moves 83.1% | `move_subset.rows[market_futures].move_direction` | ✅ |
| futures false alarm 5.3% | same row, `hold_false_alarm` 0.05344 | ✅ |
| 18.5 points of recall | 83.1 − 64.6, on the **like-for-like 196 rows** | ✅ |
| ±12.5bp band | `baseline_futures_band_bp` | ✅ |
| Oct 28: 85.1 / 10.5 / 4.4, +27.8bp → 4.28% | `cli.py predict`, 2026-09-18 | ✅ |
| top driver = `ff_exp_move_bp` | same run, +2.36 toward tightening | ✅ |

**The 18.5-point gap is the like-for-like figure and must stay that way.** Futures reach only 196
of the 233 meetings; the comparison is every caller rescored on those same rows (model 64.6% on
moves there, not 65.8%). Quoting 83.1 against 65.8 mixes two samples and someone on a desk will
catch it.

**57 features, not 54.** `os/career/os.json` says 54 in the `external` block — that was written
before the futures columns landed. `current.json`'s column list is 57. Fix the manifest or drop
the count from the post; do not publish a third number.

## What to do if someone replies

That is the whole point of posting it, so have the next move ready. The strongest follow-up is not
a defence of the model — it's the limits section of the README, which says the same thing the post
does and says it first. If the reply is a recruiter or an alum, this is the opening for a call, and
it routes straight into `extro`. Log it.
