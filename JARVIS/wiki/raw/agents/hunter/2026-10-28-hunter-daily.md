---
agent: hunter
date: 2026-10-28
run: hunter-daily (18:08 ET)
sourced: 6
killed: 6
packets_new: 0
queue_live: 5
nearest_deadline: 2026-11-01
---

# Hunter daily, 2026-10-28: queue rebuilt around State Street, six leads killed, no new packets

## What changed

The queue manifest is now **NCRAM / State Street / Evercore ISI / Standard Chartered / Thrive**. Two moves forced it.
JARVIS found earlier today that Deutsche Bank Develop has no public application (the IB form is a post-selection RSVP),
so DB is `watch` with a revisit on 11-17. Kenneth said yes to Boston, so State Street Markets Rising Junior 2027 is `open`
and takes slot 2. `queue_query.py --check` had flagged both: State Street was qualifying but missing, and DB was in the
queue while on watch. Both are cleared. Thrive's packet is now inline in the queue rather than pointing at its role file.

## Deadlines, re-read first-party today

| # | Role | Close | Days from 10-28 | Read |
|---|---|---|---|---|
| 1 | Nomura NCRAM 2027 SA | 1 Nov 2026 | **4** | Nomura job board: "Application Deadline: 1 Nov 2026" |
| 2 | State Street Markets Rising Junior 2027 | 2026-11-06 | **9** | Workday CXS: endDate 2026-11-06, canApply true |
| 3 | Evercore ISI 2028 S&T | 2026-11-15 | 18 | **Not re-read.** The Oleeo bot wall is up again; the date rests on the 10-22 read |
| 4 | Standard Chartered Spring Insight 2027 | 15/11/2026 | 18 | "Posting End Date: 15/11/2026", Apply live |
| 5 | Thrive Capital Summer Fellowship | 2026-12-11 | 44 | "Application Deadline December 11, 2026" |

Off the queue but closing inside 14 days: DB Develop on 11-04, which is on watch because it has no public application.

## Sweep (06:30, 6 net-new): all six read first-party, all killed, role files written so no pass re-sources them

- Databricks, Software Engineer - New Grad (2027 Start), score 12: "You will graduate in fall 2026 or spring 2027". A full-time new-grad seat.
- Databricks, SWE New Grad, Distributed Data Systems (2027 Start), score 10: same class window, plus a distributed-systems specialty.
- Engineers Gate, Quantitative Research Intern, score 8: "Master's or PhD degree", Singapore office.
- Keyrock, DeFi Quant Research Intern, score 18: six months in Brussels (London possible) starting 1 March 2027, which is mid-semester.
- Keyrock, Quantitative Analyst Intern (HFT), score 20: same seat terms. Its nice-to-haves ("tick/order-book data, event-driven simulation or execution modelling") describe his order-book simulator, but the city and the semester both rule it out.
- Point72, Quantitative Software Developer Intern, score 36: a systems-programming seat (Linux kernel, compilers, embedded) for "computer science or engineering" candidates.

## Drift

Melius SWE Intern is **closed** (404, and it's gone from the Ashby board API). Fresh Prints Campus Manager's apply link 404s,
but the Greenhouse posting is live, so apply_url now points there and it stays watch 66. Citadel Securities Discover (403)
and Valiant x BIG (401, Google sign-in) are walls, not closures. The 15 MOVED rows are 200-redirects.

## Sourcing: deliberately none beyond the sweep

The 10-27 evening pass ran three own-portal S&T sweeps (8 unverifiable firms, about 45 dealers, about 25 access orgs).
Re-running them inside 24 hours buys nothing. The binding constraint is in `drafts/`: **37 packets pending, 0 approved,
0 submitted.** That's extro's 23-drafts-0-sent failure at a larger size, and adding inventory makes it worse.

## Packets

No open role at 70 or above is missing a packet. The 12 un-packeted live roles all score under 70 by design. No new
packets this pass. The queue reproduces all five packets verbatim.

## Split vs 50/25/25

0 remote / 0 hybrid / 4 paid in-person, plus Standard Chartered (unpaid insight, exempt). Every dated seat above 70 this
month is in-person. Gemini PM Winter 2027 (75) is the only confirmed paid hybrid seat, and Kalshi GTM AI (78) is remote
with no stated pay; both are undated. Five undated packets (Simular, Contrary, Rilla, Revise Robotics, Auctor) have no
`work_mode` recorded, a gap the next pass owes.

## Standing defects

- `cv_route.py claims` still prints "could not load bin/resume -- nothing checked". It has done so since at least 10-18,
  so resume claims in packets go unchecked by tool. `prose`: 0 disagreements. `check`: 0 MISSING.
- `queue_query --check`: the one remaining FAIL is `sig-predictions-cup-2026`. Kenneth revived it on 10-26, which conflicts
  with the unpaid rule. That call is his; hunter doesn't override it.
- `queue_query --check` caught a decaying "45 days out" line in the Thrive packet. It's removed from the role file and
  the queue (les-00007).
