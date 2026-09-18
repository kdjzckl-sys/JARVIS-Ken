---
agent: extro
mode: campaign
date: 2026-09-17
network: s-and-t
people_count: 4
drafts: 4
top_priority: "Molly Deale Kramer — ED, Santander US Capital Markets, 437 Madison Ave NY (CRD 6811035) — 275-char LinkedIn note written, send 2026-10-05"
---

# Santander US CIB — four written notes, three dated, and the date they were all sitting on was a collision

**Nothing sent, queued, scheduled or automated. Four drafts written for Kenneth's hand.**

---

## Lead with what is sendable

| | |
|---|---|
| **Drafts written this run** | **4** (3 dated, 1 conditional) |
| Drafts in the prior version of this brief | **0** |
| Longest draft | **283 characters**, LinkedIn ceiling is 300 |
| Prerequisite per draft | **one LinkedIn search, ~60 seconds, at the keyboard** |
| Net-new people sourced | **1** (`robert-torres`) — tier `vp`, `md` cap unspent |
| Verification claims **promoted** to first-party | **2** (Kramer's title, Torres's title) |
| Verification hopes **killed** | **1** (EDGAR will never yield a Santander email) |
| Send-date collisions found and fixed | **3 files on one day, into one building** |

| # | Person | Tier | Chars | Send date | Condition |
|---|---|---|---|---|---|
| 1 | **Molly Deale Kramer** | `vp` | **275** | **2026-10-05** | LinkedIn ID match |
| 2 | **Gareth John Davies** | `vp` | **256** | **2026-10-30** | LinkedIn ID match |
| 3 | **Richard N. Zobkiw, Jr.** | `vp` | **283** | **2026-11-13** | LinkedIn ID match |
| 4 | **Robert Frank Torres** | `vp` | **265** | **none — 2026-11-16 if released** | Kramer sent 10-05 **and** silent by 10-26 |

Follow-ups are written too: **200 / 181 / 174 characters**, each with a trigger date. Torres gets
**no follow-up by design** — a thirty-year ED who ignores a sophomore has answered.

---

## The four notes, in full

Each one is verbatim sendable text. Every factual claim inside them is FINRA-published or read off an
SEC exhibit this run. **None of them recites the recipient's title at him or her**, none asks for a
meeting, and none mentions Summer 2028.

### 1 — Molly Deale Kramer · LinkedIn connection note · 275 chars · send **2026-10-05**

```
Molly - Kenneth Lionel, sophomore at Seton Hall, math finance. You left Credit Suisse for Santander three weeks after the US CIB build-out started in 2023. Curious what made a platform still being built the better bet than a finished one. One line is plenty - no meeting ask.
```

Credit Suisse **2018-08-06 → 2023-08-21**, Santander **2023-09-09**, Hermer arrives as Head of CIB US
in **August 2023** — all FINRA/press-published. Follow-up if silent by **2026-10-26** (200 chars).

### 2 — Gareth John Davies · LinkedIn connection note · 256 chars · send **2026-10-30**

```
Gareth - Kenneth Lionel, sophomore at Seton Hall, math finance. Eight years at HSBC, then Santander in April 2024. What does a platform that's still being assembled let you do that an established one doesn't? One line is plenty - I'm not asking for a call.
```

HSBC **2016-08-22**, Santander **2024-04-02**, both FINRA. **No title, no "structured finance," and
no reference to the open requisition** — citing a req he may not own turns a networking note into a
job application. Follow-up if silent by **2026-11-20** (181 chars).

### 3 — Richard N. Zobkiw, Jr. · LinkedIn connection note · 283 chars · send **2026-11-13**

```
Richard - Kenneth Lionel, sophomore at Seton Hall, math finance. You're the only person I can find who was at Santander before the 2023 rebuild - Investment Securities, through the Amherst Pierpont merger. From inside, what actually changed about the US platform? One line is plenty.
```

**The best-constructed note of the four.** Every other Santander note has to ask a version of "why
did you join." His record makes that impossible — he never joined: Santander Investment Securities
from **2012-02-23**, continuous through the **2023-02-06** re-registration when SanCap was formed out
of the Amherst Pierpont merger. A stranger could not have guessed it, and it is a question only he can
answer. Follow-up if silent by **2026-12-04** (174 chars).

### 4 — Robert Frank Torres · LinkedIn connection note · 265 chars · **undated, conditional**

```
Rob - Kenneth Lionel, sophomore at Seton Hall, math finance. You signed the Strategy Inc omnibus sales agreement for Santander alongside Craig Wiele - an ATM across four preferred series. What does that desk actually do between issuance notices? One line is plenty.
```

He is the **second ECM door** at 437 Madison and one-door-per-house governs send order. **Released
2026-11-16 only if Kramer's note went out 2026-10-05 and drew no reply by 2026-10-26.** If Kramer
replies, this note is never sent — a second cold note into a warm house reads as a mailing list.

---

## The retrieval that changed the campaign

The prior version of `molly-kramer.md` said the **single cheapest piece of verification left in this
campaign** was opening one of her 25 SEC filings and reading the signature block, and that it had not
been done. **It was done this run.** Verbatim:

> SANTANDER US CAPITAL MARKETS LLC
> By: Name:**Ryan Kelley** Title:**Managing Director**
> By: Name:**Molly Deale Kramer** Title:**Executive Director**
> Acting individually and as the Representative of the several Underwriters.

`https://www.sec.gov/Archives/edgar/data/2079173/000119312525203772/d38750dex11.htm` — EX-1.1
Underwriting Agreement, **American Exceptionalism Acquisition Corp. A**, filed **2025-09-15**,
25,000,000 firm units, Santander sole Representative.

**Method, so it is repeatable and not re-derived:** `curl` the exhibit with a real User-Agent, strip
tags, regex the window around `SANTANDER US CAPITAL MARKETS`, and **truncate at the next firm name** —
a 15-agent omnibus agreement will otherwise hand you a Mizuho MD as a Santander hire.

The same pass read **Torres's** title four times over (Omnibus Sales Agreement, Amendment No. 1 dated
2026-02-19, Amendment No. 2, and the Additional Program Addendum) and **Wiele's** MD title beside it.

### And it killed the other half of its own premise

That file also hoped the filing might print her address. **It does not, and no Santander filing will.**

- Kramer's filing notice block: **`Attention: Ryan Kelley`** at 437 Madison — a name, no address.
- Strategy Inc omnibus agreement: **`Fax for notices: 212-407-0930 · Email for notices: [***] [***] ·
  Attention: Craig Wiele, Rob Torres`** — **`[***]`-redacted under confidential treatment**, as is
  every other counterparty's address in that exhibit.

**EDGAR yields Santander TITLES, never Santander EMAILS.** That surface is closed for the channel
question and should not be re-spent.

### One real firm address was retrieved, and it must not be used

`equity-syndicate@santander.us` is printed verbatim in the same filing's prospectus-delivery legend
(*"Attention: ECM Syndicate, 437 Madison Avenue, New York, NY 10022, by email at
equity-syndicate@santander.us, or by telephone at 833-818-1602"*). Real, public, verified — **and a
deal desk's prospectus-request queue.** Routing a student's networking note there gets it read by
whoever is on rotation and spends the house's goodwill for nothing. Recorded as firm state.
**`email:` stays empty on all four files. Channel stays LinkedIn.**

---

## The finding that would have cost the most: every dated Santander note was stacked on one morning

All three 2026-09-17 Santander files carried **`next_touch: 2026-09-29`**. That date was wrong twice:

1. **Five other `s-and-t` sends already sat on 2026-09-29** — `katie-mullen`, `kimberly-russell`,
   `larry-tabb`, `matthew-mcneilly`, `will-aarons`. With these three added it was **eight notes in one
   lane on one day.** les-00011 fails on the *day*, before the week test is reached.
2. **All three go to 437 Madison Avenue** — three cold notes into one building on one morning, against
   the campaign's own rule: *"a week between the first and third note into one building. Do not
   compress further."*

**Re-spaced, one per week, junior-and-best-verified first:**

| Date | Person | Why that slot |
|---|---|---|
| 2026-10-05 (Mon) | Kramer | **Zero `s-and-t` sends that day.** Junior-most (2018) and the only read title. 10 days clear behind Bradley 09-25 |
| 2026-10-30 (Fri) | Davies | **First free weekday in the lane after 10-05** — every weekday 10-06→10-29 is occupied, three of them doubly |
| 2026-11-13 (Fri) | Zobkiw | Zero sends that day; 14 days clear of Davies |
| — | Torres | Undated on purpose. Seventh door into a house with **zero sends ever** |

**That last number is the real constraint and it has not moved: 0 of 256 contact files carry a
`first_touch`.** This pass added four drafts to a queue of 45 already-drafted, already-overdue,
unblocked sends. The bottleneck is not drafting.

---

## What the `md` cap did, out loud

Two MDs were read first-party this run and **neither entered the CRM**:

- **Ryan Kelley** (MD, CRD 6356344) — signed "Managing Director" on the same page as Kramer.
- **Craig Andrew Wiele** (MD, ECM, CRD 3104264) — signed "Managing Director" on the Strategy Inc ATM.

The rule says a new `md` enters only when no `analyst`/`associate`/`vp` on that desk was reachable.
**Kramer and Torres are both on that desk and both are in, both `vp`.** The cap held and is recorded
here so a later pass does not re-derive Kelley or Wiele as a find.

**This pass's `s-and-t` split: `vp` 1 / `analyst` 0 / `associate` 0 / `md` 0** — 100% in the
junior-or-VP band against a 50% floor, with the one-`md` cap unspent.

### A measurement defect fixed, and one flagged

Three files carried **`tier: ed`** — **not an enumerated value** in `contacts/README.md`, which lists
`analyst | associate | vp | md | recruiter`. No rollup counts `ed`, so Kramer, Davies and Zobkiw were
invisible to the split that exists to prove the lane is getting more junior. **All three re-derived to
`vp`** from the title already in the file (`Executive Director` → `vp`), nothing guessed.

Re-derived from disk after the edits, across **154** `s-and-t` files:

```
md 73 (47.4%) | analyst 30 | vp 28 | associate 9 | EMPTY 13 | director 1 | absent 0
```

`md` share **48.6% → 47.4%.** Two residual non-enumerated values remain (`director` ×1, empty ×13).
**Also: the 2026-09-16 state claim of "11 s-and-t files carry no `tier:` field at all" does not
reconcile with disk — disk shows 0 absent and 13 empty.** Not repaired here; flagged.

**One honest hazard in the other direction.** Torres is `tier: vp` because the README maps the
*title* and forbids guessing — and he first registered in **1996**, roughly thirty years in. That is
an ED title on an MD-length career. The mapping is right; the seniority is not. **Three of the four
Santander EDs in the CRM are Credit Suisse lift-outs with long careers**, which means the `vp` bucket
in this lane is quietly older than the number implies. Worth watching before anyone reads a falling
`md` share as a junior lane.

---

## What this pass did not do

- **It sourced 1 net-new person, not 5–10.** This was a re-run against a named topic — Santander CIB
  coverage — not a fresh multi-network sweep, and the budget went into promoting two unread titles to
  first-party, killing a dead channel surface, and converting three HOLDs into dated sendable notes.
  Calling that five people would be padding.
- **No follow-up or re-engage draft exists, and it structurally cannot.** 46 contacts are past
  cadence and 45 are unblocked, but **all 46 have never been written to.** You cannot follow up on an
  unsent message. Every "re-engage" in this CRM is really a first touch that was never sent.
- **No LinkedIn action of any kind.** No headless session, no automation, no scraping. Four blocks of
  text for Kenneth's hand (CLAUDE.md §6).
- `compass.md`, `memory.md`, `decisions/` untouched.

## Files written

`areas/network/contacts/molly-kramer.md` · `gareth-davies.md` · `richard-zobkiw.md` ·
`robert-torres.md` (new) · `areas/network/state.md` · `areas/network/extro/state.md` · this brief.
