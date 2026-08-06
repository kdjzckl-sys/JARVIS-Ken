---
agent: extro
mode: campaign
date: 2026-08-06
network: mixed
people_count: 3
top_priority: The decay layer — 4 drafts were expiring before their own send date, and nothing in this CRM was measuring that
---

# Daily networking pass — 2026-08-06

**Fourteenth pass.** 3 sourced · 2 drafted · **31/31 drafts now carry a hook-expiry
field** · 8 seats re-verified · 4 decayed drafts fixed.

**Reconciled from disk, not self-report:**

| Metric | Command | 08-05 | 08-06 |
|---|---|---|---|
| Files | `ls *.md \| wc -l` | 61 | **64** (63 contacts + README) |
| Draft blocks | `grep -h '^## Draft' *.md \| wc -l` | 30 | **32** |
| Declaring prerequisites | `grep -l 'Prerequisites to send' *.md \| wc -l` | 29 | **31** |
| **Declaring hook expiry** | `grep -l 'Hook expiry:' *.md \| wc -l` | **0** | **31** |

---

## The headline: decay was real and measurable today, and the last brief said it wasn't

The 2026-08-05 brief argued there were no re-engages because nothing has been
confirmed sent, so "gone quiet requires someone to have spoken." **That reasoning is
self-serving and it is wrong on its own terms.** It measured decay only as *elapsed
silence after a send* — the one form this CRM cannot yet observe — and concluded there
was none. Three other forms were sitting on disk the whole time.

**The central distinction this pass adds:**

> A **send date** answers *when should this go out.*
> A **hook expiry** answers *when does this message stop being TRUE.*
>
> They are different numbers, only the first was ever recorded, and **the second is
> the one that ends relationships** — a late message is forgivable, a wrong one is not.

---

## C1 — The hook-expiry ledger

Every one of the 32 draft blocks was read from disk and checked for time-bound
claims. **All 31 drafted files now carry an explicit `Hook expiry:` field.**

### ⛔ Expired before its own send date — 4 found, 4 fixed

| Draft | Send date | Expired | The decaying claim | Fix |
|---|---|---|---|---|
| `dean-curnutt.md` | 2026-10-07 | **2026-07-31** | *"264 Alpha Exchange episodes"* — verified from the Apple directory 07-31, on a show publishing **~5.5–6/month**. **Confirmed 265 on 08-06.** Wrong the week it was written; **~10 wrong** by its send date | `264` → **`260+`** |
| `melissa-rosario.md` | 2026-09-22 | **every date before 2027-01-14** | *"six months on"* about a cohort that ended **2026-07-14** — ten weeks before the send, not six months | Time claim **removed entirely** |
| `emily-wood.md` **Draft 2** | *2–3 days after she accepts* | **2026-08-14** | *"20 minutes the week of Aug 10"* — a **fixed window on a reply-triggered message**. Draft 1 unsent since 07-29; the trigger cannot be guaranteed to fire before the window closes | → *"next week"* |
| `vina-reddy.md` **follow-up** | *after she accepts* | **2026-08-21** | *"the week of Aug 17 or Aug 24"* — same defect, found by sweeping the rule the Wood fix produced | → *"in the next two weeks"* |

### ⏳ Expires after its send date — live, dated, sorted by expiry

| Expiry | Contact | Send | Margin | The clock |
|---|---|---|---|---|
| **2026-08-21** ⚠ | **Vina Reddy** | *on sight* (was 07-30) | **15 days** | *"15 min the week of Aug 17."* **Practical send-by 08-14** — sent 08-19 it offers two days' notice, which reads worse than not writing. **Shortest fuse in the CRM.** Deliberately NOT rewritten: the dated window *is* the ask |
| **2026-08-21** ⚠ | **Aubrey Amatelli** | *on sight* (was 08-03) | **15 days** | *"20 min the week of Aug 17."* Identical window, identical dates |
| **2026-08-28** | Tendai Ndoro | 08-13 | 15 days | *"week of Aug 24."* Send-by 08-21 |
| **2026-09-01** | Will Gildea | 08-12 | 20 days | *"Sept 2023… two years back"* — becomes three in September |
| **2026-09-08** 🔴 | **Chris Droussiotis** | **OVERDUE 07-29** | **−8 days** | **SHU add/drop closes.** *"Which course should I register for."* **38 of 41 usable days spent. Send before 08-31** |
| **2026-09-08** 🔴 | **Hongfei Frank Tang** | 08-31 | **8 days** | Same deadline. **Tightest scheduled margin in the CRM** |
| **~2026-09-30** | Jim Kirkos | 08-27 | ~34 days | ThoughtLeaders Conference 2026. **Date estimated, not asserted** — the chamber publishes none |
| **2026-10-02** | Abe Kasbo | 09-16 | 16 days | *"week of Sept 28"* |
| **~2026-10-15** | Katie Kolchin | 08-19 | ~57 days | SIFMA **2Q26** quarterly superseded by 3Q26 |
| **2026-12-01** | Kimberly Unger | 08-24 | 99 days | *"this fall"* |
| **2026-12-01** | Katherine Lombardi | 09-14 | 78 days | *"20 minutes this fall"* |
| **2026-12-31** | Gideon Pell | 10-14 | 78 days | Page-state claim. **"Interim" seat is the sharper risk** |

### ♾️ Uncomputable — worse than a near expiry

| Contact | Why |
|---|---|
| **Dorothy Lee** | The mentorship application is *"currently open"* with **no published deadline** — it can close without notice. **Nothing will ever warn.** Highest-risk expiry in the CRM |
| **Christopher Oelz** | Asserts *"I'm applying this fall"* to the same programme. Same uncomputable clock |
| **Hannah Figueroa** | Opens *"I'm an investment banking intern at Acquisition Network"* — present tense, and it is **Kenneth's own status**. **The only expiry in the ledger on Kenneth's side of the relationship.** Nothing here watches his facts, only theirs |

### ✅ Durable — no expiry (14)

Russo, Merino, Bader, Cahn, Roche, Freeman, Mackintosh, Farmer, Nur *(fixed)*,
Curnutt *(fixed)*, Rosario *(fixed)*, Wood ×2 *(fixed)*, Aarons *(new)*.

### Three standing rules earned

1. **Never cite a number that counts up.** Hedge to a floor (`260+`, `5M+`, `2M+`) or
   drop it. Re-verifying an exact figure before each send is a *"check X before
   sending"* clause, which the definition-of-done forbids — **so the number must be
   made durable, not made accurate.** `quinten-farmer.md` had this right by accident
   (*"Tolan gets 2M+ hours"*); Curnutt and Nur now have it by design.
2. **A reply-triggered draft may not contain an absolute date.** Where the send date is
   unknowable, a **relative** window is the *more* specific instruction, not the less —
   "specific dates beat soon" assumes a known send date. Swept the whole CRM; Reddy was
   the only other instance.
3. **A correction belongs in the artifact, not in a note about the artifact.**
   `melissa-rosario.md` read `Prerequisites to send: NONE` while its Notes told Kenneth
   to change a sentence first. **That is a "check X before sending" clause wearing a
   different hat — and it survived the 08-05 audit that certified 29/29 complete.**

---

## C2 — Source decay: the seats, re-verified for the first time ever

Eight drafted contacts re-checked against first-party pages, the **FINRA BrokerCheck
JSON API**, and fresh retrievals.

**Nobody had left their firm. Live wrong-message risk: ZERO.**

| Contact | Verdict | Detail |
|---|---|---|
| **Phil Mackintosh** | ⚠ **CHANGED** | Seat unchanged (*"Senior Vice President, Nasdaq Chief Economist"*) — **but the newsletter was renamed. *Market Makers* → *The Print*.** Nasdaq's own page: *"The Print, formerly Market Makers."* **This file asserted the old name in its Why-them field for six days.** Corrected |
| **Katie Kolchin** | ✅ **CLEAN — genuine negative result** | Sweep expected a Kevin-Grier-class stale title and **found the file already correct**: *"Managing Director, Head of Equity & Options Market Structure."* "Head of Research" is listed under *prior* experience, exactly as the file recorded and exactly as its Notes already forbade using |
| **Dean Curnutt** | ✅ affiliation unchanged | Macro Risk Advisors LLC (firm CRD 148143), Rye NY. ⚠ **New: status reads `CE_INACTIVE`** |
| **Michael Gormally** | ✅ verbatim | *"Executive Director and portfolio manager and trader for PGIM Credit's U.S. High Yield Bond Team"* |
| **Leah Traub** | ✅ verbatim | *"Partner & Portfolio Manager."* Pricing **as of 2026-08-05 — one day old**, freshest source in the CRM |
| **Michael Chizmar** | ✅ verbatim | *"Vice President, Convertible Strategies."* Bio independently corroborates the draft's CooperNeff→Palisade arc |
| **Will Gildea** | ✅ regulator-confirmed | BrokerCheck CRD 7803912 — Approved/Active at CJS, **Research Analyst**, branch effective **2023-09-05** (corroborates the draft's "Sept 2023") |
| **Hannah Figueroa** | ✅ verbatim | *"Originations Associate."* ⚠ Roster grew **28 → 31** — *first-party retrieved once is a snapshot, not a subscription* |

**The Mackintosh retrieval also un-blocked the hook that file was explicitly waiting
on.** Its Notes said: *"If the intern's guide can later be retrieved it is the single
best hook in this file… try again before the follow-up."* It was retrieved —
**"The 2026 Intern's Guide to Trading" (2026-07-09)** and **"…to ETFs" (2026-07-23)**,
both his byline, written for precisely Kenneth's cohort. Now usable.
**The "more than 66,000 subscribers" figure stays quarantined** — unverified, and a
counting number besides.

**Two things that must not go in a message:** Curnutt's `CE_INACTIVE` flag
(unflattering, irrelevant, would end the relationship on contact), and
**⚠ `alphaexchange.com`, which is a parked GoDaddy domain listed for sale — not the
podcast's site.** Checked: it appears nowhere in this CRM. Never add it.

**Retrieval notes for the next sweep:** the **BrokerCheck JSON API**
(`api.brokercheck.finra.org/search/individual/<CRD>`) is the right surface — the JS
front-end renders empty and the PDFs don't parse. `www.palisadecapital.com` **fails
TLS** (use the apex, no `www`). `nasdaq.com` times out and needs a headless browser —
which is why two prior passes failed on it. `cjssecurities.com/team` **404s**.

---

## C3 — The failed touchpoint, and the note that closes it

**This is the pass's most important output and it is not a networking draft.**

`decisions.json` was written **2026-08-01 19:15** — two decisions, both `hold`, zero
`yes`, zero `no`. **Both holds have since been resolved and he was never told.**

| His hold | What happened | When | Was he told? |
|---|---|---|---|
| `chris-droussiotis:0` | Unblocked — the address is **one click** on his SHU profile | 2026-08-02 | **No** |
| `cheryl-glory:0` | **Withdrawn** and handed to `pirate` — exactly the call he was implicitly asking for | 2026-08-04 | **No** |

**The file has not been written to in five days.** That is not disengagement. That is
a user who raised two blockers, got them fixed silently, and has had **no reason to
reopen the board since.** It is a failed touchpoint with a date, a cause, and a
remedy — and it is the one genuine gone-quiet in this system.

### → The note to Kenneth (140 words)

> **Both things you flagged on 08-01 are fixed. Nobody told you, which is the actual bug.**
>
> **Droussiotis** — you held it because the draft told you to go find his address. You were right, that was homework, not a send. It's now one click: open his SHU profile, click "Email Christakis Droussiotis," your mail client opens filled in. **Send this one first — SHU add/drop closes 09-08 and the whole email is a course-registration question.**
>
> **Cheryl Glory** — withdrawn. Pirate leads at her with a speaker invitation, which beats our ask. You don't have to decide anything.
>
> **Pure copy-paste right now, ~4 minutes total:** Reddy, Amatelli, Wood, Nur — all LinkedIn, nothing to look up.
>
> **Reddy and Amatelli both propose "the week of Aug 17." Send those two by 08-14 or the window is gone.**

---

## Drafts — 2 net-new

### 1. Will Aarons — `s-and-t` — LinkedIn — send 2026-09-29

**Channel:** connection note. **286 characters** (limit 300, machine-counted).
**Prerequisites to send: NONE. Hook expiry: NONE — durable.**

> Will — cold note, no mutual. Seton Hall '29, Math Finance, aiming at S&T. Your Second District tariff piece found ~80% of goods and retail firms passed at least some cost through. I run an ops consultancy working with NJ small businesses. One question: did pass-through track firm size?

**Why he closes the gap.** Research Analyst, Research and Statistics Group, Federal
Reserve Bank of New York. Co-author of **"Effect of Tariffs on U.S. Small Businesses"**
(Liberty Street Economics, **2026-07-09**), which reads the 2025 Small Business Credit
Survey for the **Second District — NY, NJ, CT**. Verbatim: *"About 80 percent of goods
and retail firms… reported passing on at least some of the costs to customers."*
**Kenneth's entire Auctus client base is NJ small businesses. He isn't admiring this
paper from outside; he works inside its sample.**

**Trade:** an analyst 2–5 years in has nothing to award, which is exactly why the ask
can be honest — one substantive question about his own work, from someone who read it
and lives in its data. **In 2029, when Kenneth recruits full-time, this cohort is on
desks.**

**Destination:** the Fed publishes no email and no profile URL. Passes the destination
test — *"Will Aarons" + "Federal Reserve Bank of New York"* resolves in one step.
**⛔ Do NOT construct an `@ny.frb.org` address** — the pattern is guessable, which is
precisely why it's forbidden. **Never assert a tenure figure**; the RA-programme page
403s.

**Follow-up if no reply/accept by 2026-11-03**, once, only if accepted:

> Will — following up once, then I'll stop. Narrower version: of the firms that didn't pass costs through, is it known whether they ate the margin or cut volume? If the survey doesn't split it, that's a fine answer and I'll stop asking.

Nothing by 12-08 → park to 2027-02-02.

### 2. Katherine Lombardi / LIBOR — `college` — email — send 2026-09-14

**Channel:** **`rulibor@gmail.com`** — published verbatim on Rutgers' own myRBS page.
**~190 words. Prerequisites to send: NONE. Hook expiry: 2026-12-01** (*"this fall"*).

**Subject:** Seton Hall finance student — how does LIBOR run its student fund?

> Hi —
>
> Kenneth Lionel, B.S. Mathematical Finance at Seton Hall, class of '29. I'm writing to the club inbox rather than to a named officer on purpose: your exec board page isn't dated, and I'd rather not open by addressing whoever held the role last year.
>
> LIBOR runs a Student Managed Fund and the Bender Trust. What I can't work out from the outside is the governance — who actually approves a trade, how often the book gets reviewed, and what happens to open positions when officers turn over in May. Seton Hall has a student fund too, and that last one is the question nobody here has a clean answer to.
>
> The other direction, so this isn't one-way: I'm an M&A deal-sourcing intern at Acquisition Network and I run an AI ops consultancy. If your members ever want an unvarnished account of what sourcing work is actually like day to day — what the job is and what it isn't — I'll do that for free, on your terms, in person or on a call.
>
> Whoever handles this, or whoever should: 20 minutes this fall works, or just type the answers.
>
> Kenneth Lionel
> B.S. Mathematical Finance '29, Seton Hall University

**The unblock is the interesting part.** This file was gated on `roster-currency` —
student officers turn over every May and the page is undated, so naming her risked
opening with a stale fact. **The message names no officer.** A message that never
asserts who holds the seat cannot be wrong about it. **`state.md` prescribed exactly
this on 08-05 and no pass executed it** — the 08-05 note diagnosed the fix, described
it, confirmed the destination, and then declined to write it because *"it is not a
message to this contact."* **Correct about the relationship, wrong about the outcome:
it left a contact file containing a solved problem and nothing Kenneth could do.**

⚠ **Do not personalise the salutation.** That re-introduces the exact failure the gate
existed to prevent.

**Follow-up if no reply by 2026-10-13**, once. Nothing by 11-10 → `dormant`; a club
inbox that goes quiet twice is unstaffed, not uninterested.

---

## Sourcing came in at 3, below the 5–10 target. Here is why, not padding.

**Seven people cleared the full five-field gate. Three were entered. One was drafted.**
The gap is not a sourcing failure — it is **one door per house**, applied harder than
this CRM has ever applied it.

| Person | Seat | Disposition |
|---|---|---|
| **Will Aarons** | Research Analyst, NY Fed R&S | **Entered + drafted** |
| **Ibrahima Diagne** | Research Analyst, NY Fed R&S | Entered, `blocked_by: will-aarons.md` |
| **Beck Pierce** | Research Analyst, NY Fed R&S | Entered, `blocked_by: will-aarons.md` |
| Elena Elbarmi · Michael Pham | Research Analyst, NY Fed R&S | Held in reserve, no file |
| Thu Pham | Research Analyst, NY Fed R&S | **Excluded — destination test** |
| Nick Montalbano | *"data analytics specialist"* | Excluded — tier |

**All seven sit in one Research and Statistics Group.** They co-author with each other.
Six cold notes from one freshman would be noticed **internally**, converting six
independent opportunities into one campaign. **The three DSGE co-authors are one slot,
not three.**

### The peer-tier gap was a SURFACE problem, not a gate problem

The 08-04 method note concluded the gate filters out juniors *by construction* because
they don't get first-party bio pages. **True of private firms. False of research
institutions.** Liberty Street Economics states each author's exact seat verbatim in
prose on every signed, dated post — **fields 1–5 satisfied by a single retrieved URL**,
the cleanest gate clearance in this CRM.

**The private-sector boutique lane is now comprehensively demonstrated closed.** Eleven
firms tried; every one hard-walled or publishing MDs only.

| Rejected | Failed | Detail |
|---|---|---|
| **Silvercrest — all bios** | Why-them + geography | `state.md` called this *"the highest-yield unexploited vein"* and predicted bio pages were *"likely fetchable."* **They are not** — `/team/<name>` 301s to `/team/`, confirmed by full browser render. **~160 staff, name + title only.** ⛔ **CLOSE THIS VEIN** |
| **Brendan McCarthy — Sidoti** | Exact title | **Closest near-miss.** PRNewswire 2026-05-29 names him, publishes no title. `sidoti.com/team` 404s, `research.sidoti.com` **522s** |
| Thu Pham · Michael Pham | **Destination test** | Cleared all five fields. *"Thu Pham"* + a large employer is a disambiguation problem. **Second application of the `justin-quan.md` line** — first time it excluded someone otherwise fully verified |
| **Christopher Gresh** | Currency | *"a **former** research analyst… is a Ph.D. candidate at Princeton."* **First-party says he is gone** — the same bio line that verifies a seat also retires one |
| Zacks (11) · Water Tower · Chardan · ACG On-the-Move | Tier + geography | Rosters retrieved cleanly; all senior, or Chicago/Florida/LA |
| HRT `/hrtbeat` · Clear Street | Author/title | No titles, no dates, no bylines |

⛔ **New walled list:** `rosenblattsecurities.com`, `thebenchmarkcompany.com`,
`diamondequityresearch.com`, `condorcapital.com/team`, `verdadcap.com/team`,
`sidoti.com/team`, `maximgrp.com/research`,
`newyorkfed.org/research/careers/research_analysts/` (403).

### ⚠ Correction: Kristina Ruggeri is NOT peer-tier

`state.md` and the 08-05 brief recorded her as *"the closest thing to a peer-tier
working seat since Figueroa."* She is a **~30-year veteran** — career begins at Price
Waterhouse, Bankers Trust in **1994**, Senior Director at S&P Global.

**The method failure: the inference ran from the noun, not the career.** In equity
research **"analyst" is frequently a veteran's terminal title, not an entry title.**
**Seat shape is not tenure.** This is a large part of why the peer gap survived three
passes that each believed they had partly closed it.

⚠ The correcting sources are aggregator-tier. **They may retire a hypothesis; they may
never support a claim.** Nothing from them goes in a message. She stays gated.

---

## Handoffs

- **`stark`** — unchanged and still the highest-value unbuilt thing here: **no
  write-back path for a send.** All 63 files carry `first_touch: ""`. **This pass
  sharpens the ask:** the board now computes an expiry per draft, which means it can
  finally say *"this one is about to become wrong"* — but with no `sent_at`, it still
  can't say *"this one already went."*
- **`hunter`** — **queue depth is 32 unsent. Do not add referral asks.** The
  December-2026 clock correction still needs propagating.
- **`pirate`** — Glory is yours, uncontested since 08-04. **None of the 3 new contacts
  carry pirate overlap.**
- **`bmw`** — no new referral-channel collisions this pass.
- **Kenneth, one ask, unchanged for six passes:** `work` and `personal` are still
  empty. No public surface lists his WOW manager, his teammates or his Acquisition
  Network colleagues, and inventing them breaks the no-fabrication rule.
  **Three fields each: name · how you know them · why they matter.**

---

## Files written

**New contacts (3):** `will-aarons.md` · `ibrahima-diagne.md` · `beck-pierce.md`

**Drafts fixed for decay (4):** `dean-curnutt.md` · `melissa-rosario.md` ·
`emily-wood.md` · `vina-reddy.md`

**Unblocked + drafted (1):** `katherine-lombardi.md`

**Seat re-verification recorded (8):** `michael-gormally.md` · `phil-mackintosh.md` ·
`katie-kolchin.md` · `leah-traub.md` · `dean-curnutt.md` · `michael-chizmar.md` ·
`will-gildea.md` · `hannah-figueroa.md`

**Corrected (2):** `kristina-ruggeri.md` *(not peer-tier)* · `phil-mackintosh.md`
*(newsletter renamed, intern's guide un-quarantined)*

**Expiry field added to all 31 drafted files.**

**State:** `areas/network/state.md` — counts reconciled from disk.
