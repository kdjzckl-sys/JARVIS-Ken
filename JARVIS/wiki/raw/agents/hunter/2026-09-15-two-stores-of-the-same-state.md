---
type: source
source_type: agent-brief
agent: hunter
date: 2026-09-15
title: "Two stores of the same state, and nothing reconciles them"
tags: [career, hunter, opportunity-board, data-integrity]
---

# Hunter — daily opportunity pass, 2026-09-15

**Headline: the board has been printing "0 applications submitted" for 18 days and it was wrong.**
Jane Street Bridge was actioned on **2026-08-28** — recorded in `areas/career/profile.yml` under
`in_flight:` — while `roles/jane-street-bridge.md` sat at `status: watch`, `applied: ""`. Two stores
hold the same state and nothing reconciles them. Found a second time in the same run: the Point72
coffee-chat programme already existed in `in_flight:` with eligibility verified and had **no role
file at all**.

Honest restatement: **0 applications submitted, 1 Tier-A interest registration the board has failed
to count since 08-28.** Every submitted-count this board has published for eighteen days was
computed from the store that didn't know.

## The sweep's transport recovered; its state did not

`sweep.py` ran healthy today — 25/25 boards, 5,807 postings, after yesterday's total false-zero. It
reported **100 net-new**. The real figure is **25**.

The 09-14 failure left a **146-byte** snapshot on disk (a good one is ~25 KB). Today's full pull
diffed against that empty baseline. Of the 25 true net-new — diffed against `2026-09-13-boards.json`,
the last valid snapshot — **19 are the Robinhood cohort killed on 09-14**, which re-surface because
the differ does not read `status: killed`. Remainder: 4 Figma, 2 Scale AI Doha.

> **This is the same defect class in a fifth costume.** The first four corrupted a *fetch* —
> false-MOVED (09-10, redirect trust), false-DEAD (09-12, ISP resolver), total false-ZERO and
> blanket `REFUSED_SSRF` (09-14). **This one corrupted *state*.** A failed sweep must not write a
> snapshot the next sweep will diff against, and the net-new diff must exclude killed roles.

## Two deadlines moved, and one moved the wrong way

**Prudential FIP pulled its deadline IN by three days.** Workday `endDate` now `2026-09-25` (was
09-28); the same record's widget says *"9 days left"* (= 09-24); the prose still says 09-28. The
standing rule — *where a source states its own deadline more than once and the statements disagree,
the earlier one governs* — applied for the third pass running. It moved from queue slot 5 to slot 4.

**Every prior deadline move this board caught moved OUT. This is the first pull-in, and a pull-in
costs a submission rather than a postmortem.**

**PwC Deals FDD — score 81, finished packet — is FILLED.** HTTP 200 carrying PwC's own sentence:
*"the job you are trying to apply for has been filled."* It closed **17 days inside** the
`estimated` date the board was carrying. **An `estimated` date is not a deadline; it is a guess with
a countdown drawn on it, and this one lost a packet.**

**Anthropic resolved itself without a guess.** `isFormClosed` flipped `false` → `true`, timestamp
unchanged — definitively closed, first-party, no browser render. The 09-14 pass stated the
contradiction instead of picking a side; waiting one day cost nothing and produced certainty.

## The cheapest unblock on the board is a PDF

The academic transcript has now blocked three Point72 items — 08-28, 09-06, and today — and **18 role
files reference a transcript requirement.** One PirateNet download, roughly three minutes, unblocks
all of them, including two six-minute items sitting behind Dorm Room Fund.

## Packet: one written, count held at 38

`point72-academy-coffee-chats-2029`, **score 85** — the only item this board has ever carried that
names his graduating class in its own title. Zero essays, 13 structured fields, ~6 minutes. ATS PASS,
cold-reviewed, one revision. Not in the live five (all five are dated and inside 14 days), so it is
called out at the top of the queue page rather than buried in the deferred table. Point72 in,
PwC out — **38**.

## Kills

- **`scale-ai-human-frontier-collective-fellows`** (6 tracks, score 14) — *"5+ years in FP&A,
  Investment Banking, Portfolio Management"*, CFA/CPA preferred, 1099 contractor. **It had
  re-surfaced in every sweep since 08-28 with no kill record.**
- **`figma-summer-2027-internships` → watch at 61**, deliberately not killed. Figma states no
  class-year gate anywhere (`stated: none`, `eligible: unclear`); it fails on career vector, not
  eligibility. Recording the *real* reason is what stops a future pass re-sourcing it and reaching a
  different answer.

## A resume line a cold reader misread in twenty seconds

`bin/resume/content.py` line 42 — *"sold on a build fee plus a monthly retainer"* — reads to fresh
eyes as a delivering book of business when **no Auctus client has ever signed**. It describes the
pricing model, which is true, so it did not block. But **it ships on roughly 30 packets.** The
wording is Kenneth's call, not hunter's: one edit to `content.py` + `fit.py`, never a hand edit.

## The trigger that was rewritten instead of fired

`cursor-ambassadors` (77, `packet: none`) is the one open ≥70 role without a packet. The 09-14
trigger's plain reading fires it today. Firing it produces *"add a 39th packet to a pile of 38
unsubmitted."*

**Corrected trigger: write it when one application has actually been submitted.**

**38 finished packets, 0 submitted, for the life of this board. The constraint has not been sourcing
for eight passes.**

## Queue — 5 live, membership unchanged

| # | Item | Closes | Days | Score | Time |
|---|---|---|---|---|---|
| 1 | Dorm Room Fund — Investment Partner | 2026-09-17 | **2** | 89 | ~25 min |
| 2 | JPMorganChase — Career.edYOU Academy | 2026-09-18 *(estimated)* | **3** | 84 | ~6 min |
| 3 | Churchill — Portfolio Analytics | 2026-09-23 | 8 | 84 | ~15 min |
| 4 | **Prudential FIP** *(pulled in)* | **2026-09-25** *(plan 09-24)* | 10 | 75 | 15–25 min |
| 5 | Federal Reserve Bank of NY — Sophomore Career Exploration | 2026-09-28 | 13 | 86 | ~20 min |

`queue_query.py --check` PASS · 0 overdue revisits · `cv_route` ok=42 / missing=0 / review=0.

**Two days, two submissions, under half an hour of keyboard time takes this board from 0 to 2 — and
the Dorm Room Fund window closes on the 17th whether or not that happens.**
