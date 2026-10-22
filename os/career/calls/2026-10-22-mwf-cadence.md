# Mon/Wed/Fri call cadence: send plan to land 3 calls a week

**Set:** 2026-10-22 by OUTCRY on Kenneth's goal: "get 3 calls every Monday Wednesday Friday but I'm flexible for the days."
**Reading used:** 3 calls a week, held on Mon/Wed/Fri where possible. If he meant 3 calls *each* of those days (9 a week), the send volume below triples and runs into the 20/day SHU cap and the verified-address supply. That reading is not reachable on cold email alone.

## The funnel math (measured, small sample)

| Stage | Count on record | Rate |
|---|---|---|
| S&T sends on the outcome ledger | 19 rows (10-22) | |
| Replies | 3 (Formisano, Hart, Quraish) | ~16% of ledger rows, but all 3 came from warm or Gmail sends before 10-07 |
| Calls held | 2 (Hart 10-07, Quraish 10-09) | 2 of 3 replies became calls |
| SHU cold sends 10-12/10-14 (9) | 0 replies after 8-10 days | 0% so far; follow-up 1 is due now |

Planning rate for cold SHU email: 8-10% reply, ~60% of replies become a call. **3 calls a week needs about 50-60 cold first touches a week plus follow-ups**, which is 20 sends on each of Mon/Wed/Fri, right at the per-mailbox cap. The binding constraint is verified addresses and Kenneth's send time, not drafting.

## What's ready to send (all SHU, all verified addresses)

| Batch | Where | Count | Status |
|---|---|---|---|
| Follow-ups #1 to 10-12/10-14 sends | `areas/network/outbox/2026-10-22-followups/SEND.html` | 9 (2 MD-gate) | READY |
| Small-firm FI/equity traders (10-20 batch) | `areas/network/outbox/2026-10-20-shu/SEND.html` | 15 (Smith = REWRITE) | READY, dated 10-30..11-16, **pull forward** |
| Small FI/rates/credit decision-makers (extro, 10-22) | `areas/network/outbox/2026-10-22-shu-fi/` | in progress | drafting |
| Small-firm 2027 LinkedIn notes | `os/career/small-firm-2027/README.md` | 37 dated 10-13..11-17, 0 logged as sent | unknown: none carries first_touch |

## Send calendar (proposed; Kenneth can move days)

| Day | Send | Why |
|---|---|---|
| Fri 10-23 | 7 follow-ups (not the 2 MDs unless he clears the gate) + first 8 of the 10-20 batch | follow-ups are already overdue; Friday morning lands before the weekend |
| Mon 10-26 | last 6 of the 10-20 batch + first 10 of the extro FI batch | |
| Wed 10-28 | rest of the extro FI batch + LinkedIn notes to the same firms | |
| Fri 10-30 | follow-up #1 to the 10-22 sends (Raskin, Gormally, Perilli, McMullen; **not Barnes**, he left TCB) + new hunter-sourced firms | |
| Every reply | answer same day with two concrete M/W/F slots; book; `mark_reply.py` the same day | a reply that waits a day loses the call |

Call slots to offer (Kenneth fills real times): Mon / Wed / Fri, between classes. Each ask names M/W/F and says he'll work around their schedule (standing rule 10-20).

## After each send day

`py -3 bin/network/mark_sent.py <ids> --mailbox outlook` (first touches), `--reengage` for follow-ups, then `py -3 os/career/outreach/followups.py --sent <ids>` for follow-ups.
