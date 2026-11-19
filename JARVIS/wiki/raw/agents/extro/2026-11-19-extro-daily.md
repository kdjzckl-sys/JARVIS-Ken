---
agent: extro
mode: campaign
date: 2026-11-19
network: s-and-t
people_count: 3
top_priority: albert-savastano (report-back, send date is today)
---

# Extro daily pass: 2026-11-19

[draft mode]

## What couldn't be resolved
- **The connect queue didn't refresh today.** `queue.json` is still the 11-18 23:00 build. The 09:30 daily.py run left no new file, and the JARVIS-Connect-Queue task shows next run 11-20 08:39. This pass is working from last night's moves, which the 23:12 re-fire already drafted. Whether the 09:30 build failed or was skipped is not diagnosed here.
- **No analyst or associate was sourced.** The WIF 2026 finalists and winners lists are mined out at the junior end: every junior markets seat on them is already in the CRM or doesn't map cleanly to a tier. Rose Dowley ("Equity Trader", NBIM, Rising Star winner) and Elena Fyodorova ("Senior Trader", Insight Investment) were rejected because their titles print no rank, and the README says that kind of title isn't verified enough to enter. Real split: 0 analyst / 0 associate / 3 vp / 0 md. The quota is met (at least half junior-or-VP, at most one MD), but the analyst/associate base didn't grow today.
- **Roth's door is stuck.** matthew-casamassima (MD, Head of Equity Trading) was never touched and is 22 days overdue. Under one-door-per-house he blocks amanda-mcadams (VP). Kenneth could swap the door to the VP, who is more likely to reply.

## Queue (part 0)
8 extro moves + 23 followups, all already drafted in `areas/network/connect/drafts/2026-11-18.md`. All were re-checked against 11-19 and no date is in the past. Pointers are in `drafts/2026-11-19.md`. **Do first:** albert-savastano's report-back (send date today, afternoon). Its reason, in his file: he replied in 4 minutes and hosted Kenneth at 30 Rock, and his reply unblocks scott-posner and nelson-pena. This displaces nothing new, since today's two first touches are dated 12-02 and 12-04.

## Sourced (part A): 3
| Contact | Tier | Firm | Source | Status |
|---|---|---|---|---|
| jing-ma | vp | WorldQuant, Director QES | WIF winners 11-16 (Data & Analytics) + finalists | drafted, send 12-04 |
| louise-cohn | vp | Marex, Director Institutional Relationships | WIF finalists + BrokerCheck CRD 7083970 | drafted, send 12-02 |
| amanda-mcadams | vp | Roth Capital, VP Corporate Access | WIF finalists + BrokerCheck CRD 5818330 | blocked_by matthew-casamassima |

Also rejected: Isha Rao (Tradeweb, AVP Investor Relations; IR isn't a markets seat, and Tradeweb is open via casey-kenny and elisabeth-kirby), and the Barclays finalists Allison Uhl, Erin Haggerty and Pooja Sriram (Barclays already has lindsey-bertone 11-23 and caroline-rose 12-01).

## Drafted (part B): 2
Both are LinkedIn connection notes under 300 characters (298 and 297, by `len()` on the final strings). Gate `--level vp`: only ANCHOR flagged on each, the stdin artifact. Text and follow-ups are in each contact file and in `drafts/2026-11-19.md`.

## Checks run
- **Per-date `next_touch:` sweep:** 11-24 = 6, 11-25 = 2, 11-30 = 3, 12-01 = 7, 12-02 = 1 (dickson-pau), 12-03 = 3, 12-04 = 1 (aisling-ryan), 12-07 = 3, 12-08 = 4. The new dates (12-02, 12-04) avoid the crowded 11-24 and 12-01, and neither shares a firm with the other contact due that day.
- **Look-alike (les-00076):** Jing Ma's seat looks like Jacqueline Desautels's (execution analytics, send 11-24), so Jing's send was moved to 12-04 (+10 days). Her opener uses her seat instead of the award, which will be stale by then (les-00094). Louise Cohn (client coverage) has no look-alike.
- **Firm overlap:** a grep for WorldQuant and Marex across contacts returned 0 files, so each is a fresh house.

Nothing sent, scheduled or automated on any channel.
