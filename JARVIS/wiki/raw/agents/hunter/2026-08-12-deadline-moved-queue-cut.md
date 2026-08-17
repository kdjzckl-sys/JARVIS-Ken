---
agent: hunter
date: 2026-08-12
type: brief
slug: deadline-moved-queue-cut
area: career
pass: 7
roles_sourced: 0
packets_new: 0
packets_rewritten: 1
queue_before: 5
queue_after: 3
submitted: 0
tags: [career, hunter, opportunity-board, class-of-2029]
---

# Hunter — 2026-08-12 · The pass fired, a deadline moved, and the queue was cut

## The one-line read

**The 08-10 pass didn't run and it cost two roles. This one ran, and the first thing it found
was that Dorm Room Fund's deadline had moved — which is precisely why re-verification runs
before sourcing.** Then it did the uncomfortable thing: **cut the queue from five items to
three** instead of refilling it.

## The three things that matter

### 1. ⭐ Dorm Room Fund's deadline moved: 09/11 → 09/17

`join.dormroomfund.com`, verbatim today:

> *"Applications close **09/17** for Philly & Southeast, NY & Midwest, and Boston & Northeast,
> and **10/1** for SF & West Coast."*

His date is **11:59PM ET on 9/17 — 36 days.** The board carried 09/11 through four passes.

**Why this is recorded as fact rather than flagged as a suspect read:** both regional dates
moved by exactly six days (9/11→9/17 *and* 9/25→10/1). A single date moving in isolation would
have been treated as a possible fetch artifact; two moving in lockstep is a cycle-wide
extension. **That consistency check is the new method note.**

**And the second-order read, so the extension isn't misread as relief:** DRF reviews on a
rolling basis. An application read in August competes against a thinner pool than one read on
9/17. **The extension buys slack, not advantage.**

Today the drift ran in the safe direction. **The same process failing the other way is what
killed Pear.**

### 2. The Emergent Ventures form was retrieved — a three-pass quality defect is closed

For three passes that packet carried an explicit warning that its blocks were written to the
programme's stated criteria rather than to real questions, because the form couldn't be read.
Today the pass followed "Apply Now" through to `mercatus.tfaforms.net/5099527`, which rendered.

**The real fields:** *"How do you describe your idea in a tweet?"* · *"Tell us about your
proposal"* (**max 1500 words**) · **two separate budget fields** · an optional Multimedia URL ·
two dropdowns. The packet was rewritten against them in order, a tweet-length block was written
that didn't previously exist, and the 1500 words was flagged as **a ceiling, not a target.**
The budget stays explicitly Kenneth's — no packet invents a number he'd defend to Tyler Cowen.

**The load-bearing confirmation: there is no CV upload, no transcript field and no resume field
anywhere on that form.** Previously an inference; now a read fact. It's the specific reason this
item survived the queue cut while two higher-scoring packets didn't.

### 3. The queue was cut 5 → 3. First deliberate shrink in the board's history.

**Seven passes. Nine complete packets. Queue at cap for five straight passes. Zero submissions.**

08-11's fix was to price the queue in minutes — 76 total, two items at four minutes combined.
**That failed too.** So the diagnosis was refined rather than repeated:

> **It's not the time estimate. It's the number of decisions.** Five items is five decisions
> about what to do first, and the cheapest response to five decisions is to close the tab.

**Removed: Quadrillion Labs (91) and HOF Capital (80).** Neither demoted, killed or re-scored;
both re-verified live today, both packets complete and untouched in their role files.

**They were chosen on a shared property, not on score: both packets name the *same* missing
artifact — a public portfolio or repo link, open 30 days — as their highest-leverage gap.** On
HOF that isn't incidental: the requirement literally being tested is *"experience building
software applications/infrastructure and/or AI/ML models."*

**The risk, named not buried:** Quadrillion is a rolling seat at a 12-person company and it can
fill. Accepted on one argument — **a queue converting at zero has an expected yield of zero
regardless of what sits on it.**

**The pull rule that replaces the slots:** submit anything on the queue and Quadrillion re-enters
at the top immediately, no rewriting. The queue becomes a pipeline pulled from, not a warehouse.

## The queue — 3 items, 50 minutes

| # | What | Time | Clock |
|---|---|---|---|
| 1 | Dorm Room Fund — Investment Partner | ~20 min | **36 days** |
| 2 | **Three express-interest signups** — Jane Street · HRT · Future Founders | **~5 min** | none |
| 3 | Emergent Ventures — grant *(form now known)* | ~25 min | rolling |

**If you do exactly one thing: #2.** Five minutes, nothing to write, no CV, no portfolio, no
decisions. It's listed ahead of the higher-value item deliberately — after seven passes at zero,
the goal isn't to pick the best application, it's to break the zero.

## Three corrections, all downward, all from re-verification

| Role | Was | Now | Why |
|---|---|---|---|
| **Future Founders Fellowship** | 79 | **63** | Two multi-day **Chicago** retreats (one mid-fall-semester), weekly fixed Tuesday 4pm CT session, traction bar — none of it on the live page |
| **Scale AI — AI Builder Intern** | 74, `open` | **58, `watch`** | The seat is **San Francisco**. Held as an open question for four passes; it's a disqualifier. Plus a newly-read 90-day reapply cool-off |
| **Junior — SWE Intern** | `class_years: stated: none` | **degree gate** | *"Currently pursuing a degree in Computer Science, Software Engineering, or a related field"* |

**Future Founders also resolved an open thread.** The 08-11 pass recorded an unresolved conflict
between `/fellowship/` (closed) and `/fellowship-3/` (reportedly open) and correctly refused to
guess. **`/fellowship-3/` is last cycle's page left live — proven by its own stated deadline of
February 4, 2026 being in the past.** But that stale page carried the operational terms the live
page omits, and they're what broke the score.

**Not killed** — Susa died on *biweekly* cross-country travel for four months; two retreats a
year is expensive but survivable, and Auctus clears the traction and U.S.-HQ bars.

## Zero net-new roles sourced — and that is the correct output

- **`corp-dev` and `sales` correctly not swept** (September re-run, ~09-07 monthly). Re-sweeping
  a deliberately deferred lane would have burned the pass.
- **`ai` lane's Summer 2027 wave still hasn't opened.** Today's only Summer 2027 AI hit was
  New York Life's programme, gated to *"December 2027 or May 2028"* — class of 2028. Recorded.
- **`pe-vc` sweep returned only names already on the do-not-re-source list** (USM, Georgetown,
  Vanderbilt, .406, Vencapital, PledgeLA, Alumni Ventures). The lane is genuinely worked out
  until the spring sweep.

**Against a standing finding of nine packets and zero submissions, adding roles would have been
the wrong output.**

## The one live action found that isn't a role

**The Future Founders waitlist is open now**, takes name + email, costs 60 seconds. It's queued
despite the score correction — and not really because of the fellowship. **Pear and OpenAI both
died because a window closed before anyone looked, and a notification signup is the cheapest
insurance against exactly that.**

**Standing method added: hunt for a notification signup on every calendar item.**

**Two Sigma was checked for the same and has none** — no waitlist, no form, only a generic campus
mailbox. Recorded and **deliberately not acted on**: an outbound message to a human is extro's
lane, and a departmental address isn't a CRM entry. **The consequence is sharp — with no
notification mechanism, its 10-01 manual check is the only safety net, in the last year he's
ever eligible.**

## Discipline held

- **Both browser checks attempted once, failed again, restated ONCE with numbers, not
  escalated.** Palantir Path **34 days** · Citadel Launch **50 days**. **No headless browser
  driven at either** — barred by `CLAUDE.md` §6, and Citadel being the highest-value unverified
  item is exactly when the rule earns its keep.
- **A cheaper route found instead of another escalation:** Palantir's Lever board renders while
  `palantir.com/careers/students/` never has. Sweep the ATS before 09-15.
- **Three fetch failures held as non-evidence** — Goldman (403), NEA (404), **Palantir Year
  (403, where it rendered on 08-11)**. On Palantir Year **nothing was re-quoted and that is
  stated explicitly** rather than silently carried forward as current.
- **Amex deliberately not re-attempted** despite its 08-15 revisit — four routes exhausted; a
  known-closed door isn't worth a fetch every pass.
- **Zero referral asks.** Extro is 23 drafts deep unsent. All **90** CRM files grepped; one hit
  (`abe-ejilemele.md`, Two Sigma) already recorded as **not** a referral path — a cold target
  extro owns on a schedule extro set, and hunter must not reach around extro to use him.

## Still blocking everything

1. **The CV** — un-hydrated iCloud stub, **30 days open.** All nine packets built from
   `compass.md` + `memory.md`.
2. **No public portfolio or repo link** — **now the direct, stated cause of two queue removals.**
   Melius's posting today literally lists it as a requirement: *"built something real: a side
   project people actually used, open source contributions."*
3. **The investment pick** — one named company unblocks DRF permanently. It was Pear's blocker
   too, and Pear is gone.

## P0, unchanged

**Confirm hunter's scheduled task actually fires daily.** Today's pass firing is one data point,
not a fix. Everything the 08-11 brief said about this is still true.

## Files

- `areas/career/state.md`
- `areas/career/apply-queue.md`
- `areas/career/roles/` — 10 files updated
- `areas/career/hunter/state.md`
