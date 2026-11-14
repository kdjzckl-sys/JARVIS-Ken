# LinkedIn post: the Fed model lost to the market again (December call)

Status: DRAFT, **READY** (2026-11-14). Kenneth posts by hand.
Supersedes areas/career/fomc-linkedin-post-2026-09-18.md (that one calls Oct 28 as upcoming and quotes the 09-16 scorecard).

**Unblocked 2026-11-14.** Refresh run 43612956378 was green, and the published snapshot shows generated_at
2026-11-14T16:04:42Z. OUTCRY checked every number below against the PUBLISHED artifacts on origin
(`web/data/snapshot.json`, `engine/models/backtest.json`), not against ANVIL's note.
**On the day you post, re-read the two ⟳ December numbers on the dashboard**, because they move daily. The other
numbers only change at a meeting.

The repo is PUBLIC now (checked 2026-11-13), so the old blocker is gone. Link the dashboard, not the repo: a recruiter
can read a dashboard in ten seconds.

Numbers: ANVIL's local run of 2026-11-13 (`engine/models/backtest.json`, `horizon.json`, `cli.py predict`), the
same data the CI refresh pulls. Table at the bottom.

---

## Main version (~160 words)

My Fed model called a hike for the October 28 meeting at 79.7%. Fed funds futures priced a hold. The Fed held.

That was the second meeting in a row the market got right and my model didn't. In September the model said hold
at 86.5%, and the futures priced a hike.

The model is an ordered logit on 36 years of FOMC decisions. It only sees data as it was known before each meeting,
and it gets refit at every one. Across the 197 meetings since 1997 where I could rebuild the futures read, the
futures got the direction right 90.9% of the time. My model got 84.3%.

So inside 28 days of a meeting, the dashboard now leads with the market, because that's where the record says it wins.

For December 9 the futures price +27.5bp ⟳. My model puts a hike at 74% ⟳. I'll post the result either way.

If you trade rates, tell me where the model is wrong.

https://fomc-dashboard-sigma.vercel.app

---

## Short version (~75 words)

My Fed model said 79.7% hike for October 28. The futures priced a hold. The Fed held, and it's the second meeting
running the market beat me.

Over 197 meetings since 1997, the futures get the direction right 90.9% of the time. My model gets 84.3%. So the
dashboard now leads with the market inside 28 days of a meeting.

December 9: futures price +27.5bp ⟳, the model says 74% hike ⟳. I'll post the result.

https://fomc-dashboard-sigma.vercel.app

---

## Notes for Kenneth
- First comment: "Built at Seton Hall alongside Math Finance. Happy to walk anyone through the reaction function."
- Post the December result on the 9th or 10th whether the model is right or wrong. A call nobody scores reads worse
  than no call.
- Any rates person who replies is a live recruiting conversation. Log it (`mark_reply`) and hand it to extro.
- Left out on purpose: the 57-feature count (the manifest still says 54; don't publish a third number) and the
  1y-funds proxy row.

## Where every number comes from

| claim | source | value |
|---|---|---|
| Oct 28 model call 79.7% hike25 | published backtest.json `preds` row 2026-10-28: probs[3] 0.7969, pred +1 | ✅ |
| Oct 28 futures priced +3.0bp (hold); Fed held | same row: ff_priced_bp 3.00, actual_bp 0.0 | ✅ |
| Sept 16 model 86.5% hold; futures +23.6bp; Fed hiked 25 | row 2026-09-16: probs[2] 0.8646, ff_priced_bp 23.57, actual_bp 25.0 | ✅ |
| 197 meetings, futures 90.9% vs model 84.3% direction | snapshot handoff.measured 1-day row: n 197, 0.9086 vs 0.8426 | ✅ like-for-like, same rows |
| "since 1997" | scorecard starts 1997-08-19 | ✅ |
| handoff inside 28 days | `handoff_days` 28, headline_source market | ✅ |
| December futures +27.5bp | snapshot forecast.market.exp_move_bp 27.48, as of 11-14 | ⟳ re-read on post day |
| December model 74% hike | forecast.probs p_hike 0.7433 (hike25 72.6% + hike50+ 1.7%), as of 11-14 | ⟳ re-read on post day |
| Dec 8-9 meeting, decision on the 9th | the engine's calendar (SEP meeting) | ✅ |

Rule: quote 90.9 against 84.3 (the same 197 rows), never against the all-234 model figure (84.2%). Mixing samples is
the first thing a desk catches.
