---
agent: extro
mode: campaign
date: 2026-10-05
supersedes: 2026-10-04-extro-daily-refire.md
network: s-and-t
people_count: 4
top_priority: Michael Carswell (send Wed 10-14, existing thread, owns the 08-15 pitch)
revisions:
  - { iter: 1, prior_score: 14, new_score: 15, ts: 2026-10-05T12:43:52, source: autoresearch_loop }
---
# extro re-fire: four send-ready S&T notes, full text

This brief covers the same four people as the 10-04 re-fire, and this time the message text is in it. You can send each one from this page without opening another file. All four are filed under `areas/network/connect/drafts/2026-10-04.md` and in each contact file. I rescored every message today with `py -3 os/career/outreach/cli.py score --stdin --level analyst`, and all four come back **SEND**. The gate is MASS â‰¤ 40 and SIGNAL â‰¥ 60. Nothing has been sent.

**Changed today:** I rewrote Waldron's closing line. It used to read "reading rivals from data is the version I've never seen", which doesn't parse. The new line still scores SEND 5/69. I also changed his self-intro line so it no longer repeats a sentence from Malik's draft word for word. Nobody new was sourced on this pass. Why is in the last section.

## Send order

| # | Send | Who | Seat | Channel | Length | Gate |
|---|---|---|---|---|---|---|
| 1 | **Wed 10-14** | Michael Carswell, SHU Stillman '26 | Corporate Treasury Analyst, Morgan Stanley | LinkedIn message, existing thread | 57 w / 331 ch | SEND 5/69 |
| 2 | **Tue 10-20** | Izaac Brook | US Rates Strategy Analyst (Desk Strategy), RBC Capital Markets | LinkedIn connection note | 41 w / **238 ch** (â‰¤300) | SEND 5/69 |
| 3 | **Tue 12-01** | Michael Waldron, SHU Stillman '26 | CADP Analyst, Competitive Intelligence Insights, JPMorganChase | LinkedIn message (1st-degree since 2025-09-10, 0 messages) | 64 w / 387 ch | SEND 5/69 |
| 4 | **Tue 12-08** | Malik Olayiwola | Middle Market Banking & Specialized Industries Analyst, JPMorganChase | LinkedIn message (1st-degree since 2026-01-10, 0 messages) | 54 w / 337 ch | SEND 3/69 |

The two JPMorgan notes wait until December because JPM already has outreach booked from 10-08 to 11-17, and the rule is at most one JPM send per week. Waldron goes out first and Malik a week later, so the two never land in the same week.

---
agent: extro
mode: campaign
date: 2026-10-05
supersedes: 2026-10-04-extro-daily-refire.md
network: s-and-t
people_count: 4
top_priority: Michael Carswell (send Wed 10-14, existing thread, owns the 08-15 pitch)
revisions:
  - { iter: 1, prior_score: 14, new_score: 15, ts: 2026-10-05T12:43:52, source: autoresearch_loop }
---
## Before you send any of these

- The FOMC model shows up in three of the four notes. That's fine across three firms, but if any of them replies, the link has to open. Check that `/fed` loads before 10-14.
- I tested one fix and dropped it. I tried changing Malik's line to the exact resume wording, "screened 300-plus lower middle-market M&A targets", and the scorer dropped it to SIGNAL 59, a REWRITE. The current wording says the same fact and scores 69, so it stays.
- Two-minute habit: when you send one, add a dated line to that contact's Touchpoints. If you don't, the 10-28 and 11-20 follow-up triggers can't fire.

## Why no one new was sourced

Today's three goal-run passes already used up the public surfaces. They tried firm-spotlight searches at Jefferies, Guggenheim, Mizuho, Natixis and Daiwa, and found no citable individual. They tried the recruiter tier: names sit behind Handshake or Symplicity logins, and the only hit, Courtney Storz at Citi, comes from 2015 sources, so she was rejected (les-00039). And they tried looking up LinkedIn URLs for Brennan, Notaro and Becker, which search engines don't index. Running those searches again with nothing new to go on would cost money without telling us anything. What's actually blocking more volume is on the send side: 446 people are on file, and none of the drafts has been sent.

Sources: shu.edu Class of 2026 features (two pages), rbccm.com Macro Minutes archive, FINRA BrokerCheck, Kenneth's LinkedIn export (09-06), `linkedin_graph.py thread` (Carswell), `areas/career/apply-queue.md` (the Acquisition Network claim).

