---
agent: ferrari
query: "72h read of @altdotego ep1-ep3 for the 10-day reel test (C-Suite G1, Thu 10-22): keep/kill per format into REPORT.md section 6, per 1k views. If 0 reels registered in performance.jsonl, report that and stop."
date: 2026-10-22
mode: create
platforms: [instagram]
subject: "@altdotego 10-day reel stress test, 72h read of ep1-ep3"
top_finding: "Gate tripped. 0 reels registered, 0 snapshots, no views.json, and all 10 test-calendar slots read 'UNMEASURED (not posted)'. There is nothing to read, so no keep/kill call was made and section 6 was not touched."
ingest_diagnostic:
  successful_live: []
  blocked_with_workaround: []
  fully_blocked: [instagram]
  notes: "Instagram connector returned 'INSTAGRAM_ACCESS_TOKEN is not configured', so 'posted but not registered' could not be told apart from 'not posted'. No native fetch attempted: the read is of Kenneth's own account, and the stop gate already fired on local data."
---

# @altdotego 72h read (ep1-ep3): gate stop

## TL;DR
The stop condition in the brief fired: `areas/content/altego/performance.jsonl` is 0 bytes (last modified 2026-07-28), so there are no registered reels to read. There's no keep/kill call, and `REPORT.md` section 6 is unchanged because writing a verdict on null data would fabricate one.

## What was checked (2026-10-22 09:49 ET)

| Source | State |
|---|---|
| `areas/content/altego/performance.jsonl` (the `/posted altego` store and `daily.py` DEF_STORE) | 0 bytes, 0 rows |
| `os/altego/cadence/snapshots.jsonl` (every 24h/72h/7d snapshot) | file does not exist |
| `os/altego/cadence/config.json` | `"start": null`, so the cadence clock never started |
| `os/altego/attribution/views.json` (input for starts per 1k views) | file does not exist |
| `os/altego/attribution/via-snapshot.json` (written by `via-readout.mjs --json`) | file does not exist |
| `scores.json` `test_calendar[]`, days 1-10 (ep1 was due 2026-10-17 12:00 ET) | every slot `status: "UNMEASURED (not posted)"`, every `observed_72h` field null |
| Instagram connector | `INSTAGRAM_ACCESS_TOKEN is not configured`, can't list media |

`via-readout.mjs` was not run. It needs `ALTEGO_ADMIN_TOKEN`, and with no views and no posts, a landings count for `altdotego-ep*` tags couldn't be divided by anything.

## Reference list (refreshed this run)
Not refreshed. This run hit a gate stop with no competitor ingest, and a refresh here would spend tokens on something nobody asked for. The list carries forward from the last analyze-mode brief.

## Concepts (create mode)
None. The ask was a measurement, not concepts.

## Connect to Alt. Ego
- Funnel stage served: top to mid (cold reach, then bio tap)
- Loop fed: acquisition (reel, then profile, then bio link, then landing, then intake)
- Metric it should move: external link taps per 1k reach, pooled per format (REPORT.md section 7). Today it's unmeasurable because it has no denominator.

The schedule matters more than the reel. On the 10-16 plan, day 13 (the formal read) falls on 10-29. Every day without a post pushes that date back one-for-one, and section 7's valid-read floor (3+ posts per format plus 10+ link taps) can't come before about day 9 of actual posting.

## Where I'm uncertain
- **Posted but unregistered, or never posted?** I can't tell which. If ep1-ep3 are live on @altdotego, the fix is three `/posted` lines (already written in `scores.json` `test_calendar[].posted_line`) plus the IG insights numbers. After that this read can run as is. If they aren't live, the 10-day test hasn't started, and C-Suite G1 should be re-dated, not marked missed.
- The Instagram connector being unconfigured is a second blocker. Even after registration, the 72h insights (reach, skip rate, profile visits, link taps) have to be typed in by hand from the IG app until the token is set.

To unblock: Kenneth either (a) runs the three `posted_line`s and types the 72h IG insights for ep1-ep3 into `daily.py metrics --id <id> --age 72h`, then re-queues this entry, or (b) confirms nothing is posted, and PRISM re-dates the test calendar.
