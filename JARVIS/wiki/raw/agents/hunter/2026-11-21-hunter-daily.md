---
agent: hunter
date: 2026-11-21
slug: hunter-daily
mode: scan
sourced: 0
packets: 1
submitted: 0
queue_live: 5
nearest_deadline: 2026-11-30
---

# Hunter daily, 2026-11-21

[scan mode]

## Inside 14 days, as numbers (from Sat 11-21)
- **Bessemer Summer Analyst 2028 (86): Mon 11-30, 9 days.** The Greenhouse page reads *"APPLICATION DEADLINE Monday, November 30th, 2026"* with rolling review. The packet is complete and reviewed. Four things only you can supply: the transcript, Q3 peers, the 1-minute video, and the info-session/how-heard answers. Queue #1.
- **Broadridge Business Internship (52, outside the cap): Fri 11-27, 6 days.** Workday CXS shows `canApply: true` and *"End Date: November 27, 2026"*. Thanksgiving is 11-26, so Wed 11-25 is the real last evening.
- **DTCC Model Risk (46) and Financial Risk & Governance (44): 12-04, 13 days.** Oracle REST ExternalPostedEndDate is 2026-12-04T21:08Z for MRM and T21:07Z for FRG, so 4:08 and 4:07 PM ET. Both are packeted, class-year rule (they ask for a Spring 2028 grad).

## (0) Sweep
The 15:20 run covered 55 boards and 6,243 postings: 0 net-new. Of the 19 drift lines, the 429s are Workday rate limits and Citadel's 403 is the known bot wall. The 401s are login walls (Berkeley, MIT, Valiant, Stevens). The MOVED lines are redirects. Broadridge went through on retry. RBC x2 stayed at 429. The Old Mission board was unreachable again.

## (A) Deadlines, re-read first-party
Nothing moved and nothing closed.

| Role | Close | Days | Status |
|---|---|---|---|
| Bessemer | 11-30 | 9 | confirmed |
| Berkeley | 12-06 | 15 | confirmed |
| Thrive | 12-11 | 20 | confirmed |
| Fox | 01-10 | 50 | confirmed |
| RBC 2028 S&T SA | 12-31 | 40 | not re-read (Workday 429); the 11-18 read stands |
| RBC 2028 SA-ER | 12-31 | 40 | not re-read (same 429) |

Six overdue revisits were re-read and re-dated, which clears queue_query's revisit FAIL:
- Coinbase BD Ops, GitLab BDR, Jump Campus QT and IMC RA are all live on Greenhouse. Revisit 12-01.
- TD First Look (applied) hit 429. Revisit 12-01.
- **NBCU's program article now returns 404.** It stays unverified at score 0. Revisit 11-28.

## (B) Sourcing: 0
Not done on purpose. The review folder holds **48 drafts pending, 0 approved, 0 submitted**. More inventory moves nothing.

## (C) Packets: 1
**Cboe Global Markets, Enterprise Strategy & Corporate Development Intern (86).** NYC, paid $22-42/hr, eligible (graduates no earlier than December of the internship year), no close date.
- Attaches S&T. The ATS gate passes against the live CXS posting text.
- Every number prints on the S&T page. Derivatives and PowerPoint aren't on the page, so the packet says so instead of claiming them.
- CRM: `bill-cody.md` (Cboe sales director, cold) is an optional extro ask, not a referral.
- **The fresh-context reviewer did NOT run.** The box is at 1,453 MB free and the handoff pulse barred new subagents. The review is owed before Cboe can enter a queue slot. It's undated, so it sits behind the cap regardless.

## Queue (5)
1. Bessemer 11-30
2. Berkeley 12-06
3. Thrive 12-11
4. RBC 2028 S&T SA 12-31
5. **RBC 2028 SA-ER 12-31** (82, new; packet reviewed 11-21)

Deferred above the cap, both packeted: New York Life (70, 12-31) and Fox (73, 01-10). They are the lowest-scoring dated items, and neither is inside 14 days. One decaying "40 days out" was cut from the RBC ER packet body. `queue_query --check`: PASS.

Split (paid, counted): 0 remote / 0 hybrid / 3 in-person (Bessemer, RBC x2). Berkeley is a competition, and Thrive carries no pay field. Remote stays empty.

## Under-delivered, named
**Eight open roles scoring 70+ still have no packet**, all rolling, all sourced by the concurrent 00:24 session:

| Role | Score |
|---|---|
| Coinbase FDE HR Tech | 76 |
| Decagon SDR | 76 |
| LangChain SDR | 73 |
| Coinbase Institutional Ops | 72 |
| Magic Founding BizOps | 71 |
| Dust BDR | 70 |
| Fireworks SDR | 70 |
| Rilla SDR | 70 |

The blocker is the 20-turn budget plus the RAM floor (no reviewer subagents).

There is also a scoring question for Kenneth. **Six of the eight (Decagon, LangChain, Dust, Fireworks, Rilla SDR, Magic) are full-time on-site jobs, not internships.** ROLE-SPEC's logistics line requires fit with a sophomore courseload. Their own score notes say they collide with classes, yet they still clear 70. Hunter didn't rescore them unilaterally. If full-time seats are out, they drop to watch and the real owed list is two: Coinbase FDE and Coinbase Institutional Ops, both NYC hybrid internships.

## Gates
- `cv_route check`: 0 MISSING (review 10, all deliberate).
- `claims`: 0.
- `prose`: 2. These are the same BBVA pair, left for a human.
- `drafts.py`: 48 live with a packet, 1 written (Cboe), 48 pending / 0 approved / 0 submitted.

## Lanes this month
- **S&T:** the only lane with dated flagship work: RBC 2028 x2, plus Berkeley.
- **pe-vc:** Bessemer and Thrive, both dated inside 20 days. This is the strongest-edge lane.
- **ai / founder-edge:** rolling only.
- **corp-dev:** Cboe, now packeted.
- **Sales:** Fox, deferred, plus the full-time SDR question above.
