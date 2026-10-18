# Posting calendar, 10-22 to 12-01 (the rest of the 8-week inbound test)

**Status:** plan by TORQUE, 2026-10-07. Nothing is drafted yet, on purpose: batch 2 gets drafted **after** posts 01-03 have run, so it can follow what they show. Kenneth posts every one by hand.

**The test:** personal LinkedIn 3x/week with UTM + booking attribution. **Kill:** fewer than 3 inbound conversations by **2026-12-01** (`os/auctus/inbound/README.md`).

## The finding that matters first: the newsletter runs out on 11-03

`bin/newsletter/build.py` has issues 01-10. Issue 10 ("The 5%") ships 11-03, and **nothing is written for 11-10, 11-17 or 11-24**. ship-tuesday will just publish nothing. Those 3 issues are the source for about a third of the posts below. Each one needs a body in `bin/newsletter/bodies/` and a row in `ISSUES`. **Write by 10-27** so each has a week of buffer. The likely topics are the strongest-reading issue angles from posts 01-06, picked after the 10-20 read.

**Measurement (10-08):** every drafted post is pre-queued in `queue.jsonl`. After posting, the only step is `python os/auctus/inbound/inbound.py posted <id>`. `inbound.py queued` lists what's pending and checks each draft still carries its own UTM.

## Slots (Tue / Thu / Sat; Thanksgiving Thu 11-26 skipped)

| # | Date | Source | CTA | Condition |
|---|---|---|---|---|
| 07 | Thu 10-22 | "I'll be at NYAMB on 10-27", one mortgage-desk number plus the invite | in person / DM | only if Kenneth registers (os/auctus/inbound/rooms/); otherwise issue 07 |
| 08 | Sat 10-24 | The closing-leak calculator | calculator | site patch applied |
| 09 | Tue 10-27 | Issue 08, The 12% (late settlements) | read issue | issue live 10-20 |
| 10 | Thu 10-29 | WEEKS results: the range from post 04's DMs | DM / call | **only if ≥3 answers**; else issue 07 alt angle |
| 11 | Sat 10-31 | Free-call field note: what owners actually said, no names | free call | **only if ≥1 held call**; else `li-op-write-your-day` (queued 10-16, os/auctus/inbound/posts/) |
| 12 | Tue 11-03 | Issue 09, The 71% (agents' own AI tools) | read issue | issue live 10-27 |
| 13 | Thu 11-05 | Issue 07, The $275 Million (wire fraud, BEC), moved from slot 07 | free call | issue live 10-13 |
| 14 | Sat 11-07 | FinCEN/Fifth Circuit status (post 06 follow-up) | free call | only if there's news; else `li-op-hiring-an-ai-vendor` (queued 10-16) |
| 15 | Tue 11-10 | Issue 10, The 5% | read issue | issue live 11-03 |
| 16 | Thu 11-12 | Issue 11, The $10,936 (mortgage cost to originate). READY: os/auctus/inbound/posts/2026-11-12-li-bottleneck-11-the-10936.md. Send it to NYAMB contacts too | free call | issue ships 11-10 (in ISSUES, approved 10-07) |
| 17 | Sat 11-14 | Calculator results: anonymized ranges, if people share them | calculator | only if there's data; else `li-op-five-star-filter` (queued 10-16; sources verified in the draft) |
| 18 | Tue 11-17 | Issue 12, The 43,149 (NJ mortgage files withdrawn or closed incomplete, HMDA 2025). STAGED 10-08: bin/newsletter/staging/12-the-43149*; post queued as li-bottleneck-12-the-43149 | free call | Kenneth approves into ISSUES by 10-27 |
| 19 | Thu 11-19 | Field note 2 / room recap | free call | conditional |
| 20 | Sat 11-21 | Issue 11 alt angle | read issue | |
| 21 | Tue 11-24 | Issue 13, The 59% (title: seller impersonation, ALTA 2026 + NJ SCI). STAGED 10-08: bin/newsletter/staging/13-the-59-percent*; post queued as li-bottleneck-13-the-59-percent | read issue | Kenneth approves into ISSUES by 10-27 |
| 22 | Sat 11-28 | Light: one number, one question | DM | holiday week, low reach expected |
| 23 | Tue 12-01 | Kill-check day. Post as normal, then run `inbound.py learn` | | |

The CTA mix runs about 1 in 3 free call, 1 in 3 read the issue, 1 in 3 calculator or DM. This is a starting point, not a measured rule. After 10-20, shift the mix toward whatever the six posts' bookings and DMs point at, even if that's only 1-2 data points. Say out loud that the sample is tiny.

**Conditional slots fall back** to an alternate angle on the latest issue. A post never gets padded with a fact the newsletter didn't source.

## Dated triggers (for TORQUE to pick up, not scheduled)

- **10-15:** posts 01-03 have run. Read `python os/auctus/inbound/inbound.py learn`, then dispatch aston to draft posts 07-12 into `areas/content/auctus/drafts/`, with UTM ids `li-bottleneck-NN-slug` and the same gates as batch 1 (slop + human_voice).
- **10-20:** read the 6-post report. Pick the topics for issues 11-13 and get them written by 10-27.
- **11-03:** draft posts 13-18.
- **11-17:** draft posts 19-23.
- **12-01:** run the kill check. Count inbound conversations against the 3 needed.
