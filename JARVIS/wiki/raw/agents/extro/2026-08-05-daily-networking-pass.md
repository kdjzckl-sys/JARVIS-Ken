---
agent: extro
mode: campaign
date: 2026-08-06
network: mixed
people_count: 3
top_priority: The decay layer â€” 4 drafts were expiring before their own send date, and nothing in this CRM was measuring that
revisions:
  - { iter: 1, prior_score: 16, new_score: 19, ts: 2026-08-06T15:58:41, source: autoresearch_loop }
---
# Daily networking pass â€” 2026-08-06

**Fourteenth pass.** 3 sourced Â· 2 drafted Â· **31/31 drafts now carry a hook-expiry
field** Â· 8 seats re-verified Â· 4 decayed drafts fixed.

**Reconciled from disk, not self-report:**

| Metric | Command | 08-05 | 08-06 |
|---|---|---|---|
| Files | `ls *.md \| wc -l` | 61 | **64** (63 contacts + README) |
| Draft blocks | `grep -h '^## Draft' *.md \| wc -l` | 30 | **32** |
| Declaring prerequisites | `grep -l 'Prerequisites to send' *.md \| wc -l` | 29 | **31** |
| **Declaring hook expiry** | `grep -l 'Hook expiry:' *.md \| wc -l` | **0** | **31** |

---
agent: extro
mode: campaign
date: 2026-08-06
network: mixed
people_count: 3
top_priority: The decay layer â€” 4 drafts were expiring before their own send date, and nothing in this CRM was measuring that
revisions:
  - { iter: 1, prior_score: 16, new_score: 19, ts: 2026-08-06T15:58:41, source: autoresearch_loop }
---
## C1 â€” The hook-expiry ledger

Every one of the 32 draft blocks was read from disk and checked for time-bound
claims. **All 31 drafted files now carry an explicit `Hook expiry:` field.**

### â›” Expired before its own send date â€” 4 found, 4 fixed

| Draft | Send date | Expired | The decaying claim | Fix |
|---|---|---|---|---|
| `dean-curnutt.md` | 2026-10-07 | **2026-07-31** | *"264 Alpha Exchange episodes"* â€” verified from the Apple directory 07-31, on a show publishing **~5.5â€“6/month**. **Confirmed 265 on 08-06.** Wrong the week it was written; **~10 wrong** by its send date | `264` â†’ **`260+`** |
| `melissa-rosario.md` | 2026-09-22 | **every date before 2027-01-14** | *"six months on"* about a cohort that ended **2026-07-14** â€” ten weeks before the send, not six months | Time claim **removed entirely** |
| `emily-wood.md` **Draft 2** | *2â€“3 days after she accepts* | **2026-08-14** | *"20 minutes the week of Aug 10"* â€” a **fixed window on a reply-triggered message**. Draft 1 unsent since 07-29; the trigger cannot be guaranteed to fire before the window closes | â†’ *"next week"* |
| `vina-reddy.md` **follow-up** | *after she accepts* | **2026-08-21** | *"the week of Aug 17 or Aug 24"* â€” same defect, found by sweeping the rule the Wood fix produced | â†’ *"in the next two weeks"* |

### â³ Expires after its send date â€” live, dated, sorted by expiry

| Expiry | Contact | Send | Margin | The clock |
|---|---|---|---|---|
| **2026-08-21** âš  | **Vina Reddy** | *on sight* (was 07-30) | **15 days** | *"15 min the week of Aug 17."* **Practical send-by 08-14** â€” sent 08-19 it offers two days' notice, which reads worse than not writing. **Shortest fuse in the CRM.** Deliberately NOT rewritten: the dated window *is* the ask |
| **2026-08-21** âš  | **Aubrey Amatelli** | *on sight* (was 08-03) | **15 days** | *"20 min the week of Aug 17."* Identical window, identical dates |
| **2026-08-28** | Tendai Ndoro | 08-13 | 15 days | *"week of Aug 24."* Send-by 08-21 |
| **2026-09-01** | Will Gildea | 08-12 | 20 days | *"Sept 2023â€¦ two years back"* â€” becomes three in September |
| **2026-09-08** ðŸ”´ | **Chris Droussiotis** | **OVERDUE 07-29** | **âˆ’8 days** | **SHU add/drop closes.** *"Which course should I register for."* **38 of 41 usable days spent. Send before 08-31** |
| **2026-09-08** ðŸ”´ | **Hongfei Frank Tang** | 08-31 | **8 days** | Same deadline. **Tightest scheduled margin in the CRM** |
| **~2026-09-30** | Jim Kirkos | 08-27 | ~34 days | ThoughtLeaders Conference 2026. **Date estimated, not asserted** â€” the chamber publishes none |
| **2026-10-02** | Abe Kasbo | 09-16 | 16 days | *"week of Sept 28"* |
| **~2026-10-15** | Katie Kolchin | 08-19 | ~57 days | SIFMA **2Q26** quarterly superseded by 3Q26 |
| **2026-12-01** | Kimberly Unger | 08-24 | 99 days | *"this fall"* |
| **2026-12-01** | Katherine Lombardi | 09-14 | 78 days | *"20 minutes this fall"* |
| **2026-12-31** | Gideon Pell | 10-14 | 78 days | Page-state claim. **"Interim" seat is the sharper risk** |

### â™¾ï¸ Uncomputable â€” worse than a near expiry

| Contact | Why |
|---|---|
| **Dorothy Lee** | The mentorship application is *"currently open"* with **no published deadline** â€” it can close without notice. **Nothing will ever warn.** Highest-risk expiry in the CRM |
| **Christopher Oelz** | Asserts *"I'm applying this fall"* to the same programme. Same uncomputable clock |
| **Hannah Figueroa** | Opens *"I'm an investment banking intern at Acquisition Network"* â€” present tense, and it is **Kenneth's own status**. **The only expiry in the ledger on Kenneth's side of the relationship.** Nothing here watches his facts, only theirs |

### âœ… Durable â€” no expiry (14)

Russo, Merino, Bader, Cahn, Roche, Freeman, Mackintosh, Farmer, Nur *(fixed)*,
Curnutt *(fixed)*, Rosario *(fixed)*, Wood Ã—2 *(fixed)*, Aarons *(new)*.

### Three standing rules earned

1. **Never cite a number that counts up.** Hedge to a floor (`260+`, `5M+`, `2M+`) or
   drop it. Re-verifying an exact figure before each send is a *"check X before
   sending"* clause, which the definition-of-done forbids â€” **so the number must be
   made durable, not made accurate.** `quinten-farmer.md` had this right by accident
   (*"Tolan gets 2M+ hours"*); Curnutt and Nur now have it by design.
2. **A reply-triggered draft may not contain an absolute date.** Where the send date is
   unknowable, a **relative** window is the *more* specific instruction, not the less â€”
   "specific dates beat soon" assumes a known send date. Swept the whole CRM; Reddy was
   the only other instance.
3. **A correction belongs in the artifact, not in a note about the artifact.**
   `melissa-rosario.md` read `Prerequisites to send: NONE` while its Notes told Kenneth
   to change a sentence first. **That is a "check X before sending" clause wearing a
   different hat â€” and it survived the 08-05 audit that certified 29/29 complete.**

---
agent: extro
mode: campaign
date: 2026-08-06
network: mixed
people_count: 3
top_priority: The decay layer â€” 4 drafts were expiring before their own send date, and nothing in this CRM was measuring that
revisions:
  - { iter: 1, prior_score: 16, new_score: 19, ts: 2026-08-06T15:58:41, source: autoresearch_loop }
---
## C3 â€” The failed touchpoint, and the note that closes it

**This is the pass's most important output and it is not a networking draft.**

`decisions.json` was written **2026-08-01 19:15** â€” two decisions, both `hold`, zero
`yes`, zero `no`. **Both holds have since been resolved and he was never told.**

| His hold | What happened | When | Was he told? |
|---|---|---|---|
| `chris-droussiotis:0` | Unblocked â€” the address is **one click** on his SHU profile | 2026-08-02 | **No** |
| `cheryl-glory:0` | **Withdrawn** and handed to `pirate` â€” exactly the call he was implicitly asking for | 2026-08-04 | **No** |

**The file has not been written to in five days.** That is not disengagement. That is
a user who raised two blockers, got them fixed silently, and has had **no reason to
reopen the board since.** It is a failed touchpoint with a date, a cause, and a
remedy â€” and it is the one genuine gone-quiet in this system.

### â†’ The note to Kenneth (140 words)

> **Both things you flagged on 08-01 are fixed. Nobody told you, which is the actual bug.**
>
> **Droussiotis** â€” you held it because the draft told you to go find his address. You were right, that was homework, not a send. It's now one click: open his SHU profile, click "Email Christakis Droussiotis," your mail client opens filled in. **Send this one first â€” SHU add/drop closes 09-08 and the whole email is a course-registration question.**
>
> **Cheryl Glory** â€” withdrawn. Pirate leads at her with a speaker invitation, which beats our ask. You don't have to decide anything.
>
> **Pure copy-paste right now, ~4 minutes total:** Reddy, Amatelli, Wood, Nur â€” all LinkedIn, nothing to look up.
>
> **Reddy and Amatelli both propose "the week of Aug 17." Send those two by 08-14 or the window is gone.**

---
agent: extro
mode: campaign
date: 2026-08-06
network: mixed
people_count: 3
top_priority: The decay layer â€” 4 drafts were expiring before their own send date, and nothing in this CRM was measuring that
revisions:
  - { iter: 1, prior_score: 16, new_score: 19, ts: 2026-08-06T15:58:41, source: autoresearch_loop }
---
## Sourcing came in at 3, below the 5â€“10 target. Here is why, not padding.

**Seven people cleared the full five-field gate. Three were entered. One was drafted.**
The gap is not a sourcing failure â€” it is **one door per house**, applied harder than
this CRM has ever applied it.

| Person | Seat | Disposition |
|---|---|---|
| **Will Aarons** | Research Analyst, NY Fed R&S | **Entered + drafted** |
| **Ibrahima Diagne** | Research Analyst, NY Fed R&S | Entered, `blocked_by: will-aarons.md` |
| **Beck Pierce** | Research Analyst, NY Fed R&S | Entered, `blocked_by: will-aarons.md` |
| Elena Elbarmi Â· Michael Pham | Research Analyst, NY Fed R&S | Held in reserve, no file |
| Thu Pham | Research Analyst, NY Fed R&S | **Excluded â€” destination test** |
| Nick Montalbano | *"data analytics specialist"* | Excluded â€” tier |

**All seven sit in one Research and Statistics Group.** They co-author with each other.
Six cold notes from one freshman would be noticed **internally**, converting six
independent opportunities into one campaign. **The three DSGE co-authors are one slot,
not three.**

### The peer-tier gap was a SURFACE problem, not a gate problem

The 08-04 method note concluded the gate filters out juniors *by construction* because
they don't get first-party bio pages. **True of private firms. False of research
institutions.** Liberty Street Economics states each author's exact seat verbatim in
prose on every signed, dated post â€” **fields 1â€“5 satisfied by a single retrieved URL**,
the cleanest gate clearance in this CRM.

**The private-sector boutique lane is now comprehensively demonstrated closed.** Eleven
firms tried; every one hard-walled or publishing MDs only.

| Rejected | Failed | Detail |
|---|---|---|
| **Silvercrest â€” all bios** | Why-them + geography | `state.md` called this *"the highest-yield unexploited vein"* and predicted bio pages were *"likely fetchable."* **They are not** â€” `/team/<name>` 301s to `/team/`, confirmed by full browser render. **~160 staff, name + title only.** â›” **CLOSE THIS VEIN** |
| **Brendan McCarthy â€” Sidoti** | Exact title | **Closest near-miss.** PRNewswire 2026-05-29 names him, publishes no title. `sidoti.com/team` 404s, `research.sidoti.com` **522s** |
| Thu Pham Â· Michael Pham | **Destination test** | Cleared all five fields. *"Thu Pham"* + a large employer is a disambiguation problem. **Second application of the `justin-quan.md` line** â€” first time it excluded someone otherwise fully verified |
| **Christopher Gresh** | Currency | *"a **former** research analystâ€¦ is a Ph.D. candidate at Princeton."* **First-party says he is gone** â€” the same bio line that verifies a seat also retires one |
| Zacks (11) Â· Water Tower Â· Chardan Â· ACG On-the-Move | Tier + geography | Rosters retrieved cleanly; all senior, or Chicago/Florida/LA |
| HRT `/hrtbeat` Â· Clear Street | Author/title | No titles, no dates, no bylines |

â›” **New walled list:** `rosenblattsecurities.com`, `thebenchmarkcompany.com`,
`diamondequityresearch.com`, `condorcapital.com/team`, `verdadcap.com/team`,
`sidoti.com/team`, `maximgrp.com/research`,
`newyorkfed.org/research/careers/research_analysts/` (403).

### âš  Correction: Kristina Ruggeri is NOT peer-tier

`state.md` and the 08-05 brief recorded her as *"the closest thing to a peer-tier
working seat since Figueroa."* She is a **~30-year veteran** â€” career begins at Price
Waterhouse, Bankers Trust in **1994**, Senior Director at S&P Global.

**The method failure: the inference ran from the noun, not the career.** In equity
research **"analyst" is frequently a veteran's terminal title, not an entry title.**
**Seat shape is not tenure.** This is a large part of why the peer gap survived three
passes that each believed they had partly closed it.

âš  The correcting sources are aggregator-tier. **They may retire a hypothesis; they may
never support a claim.** Nothing from them goes in a message. She stays gated.

---
agent: extro
mode: campaign
date: 2026-08-06
network: mixed
people_count: 3
top_priority: The decay layer â€” 4 drafts were expiring before their own send date, and nothing in this CRM was measuring that
revisions:
  - { iter: 1, prior_score: 16, new_score: 19, ts: 2026-08-06T15:58:41, source: autoresearch_loop }
---
## Files written

**New contacts (3):** `will-aarons.md` Â· `ibrahima-diagne.md` Â· `beck-pierce.md`

**Drafts fixed for decay (4):** `dean-curnutt.md` Â· `melissa-rosario.md` Â·
`emily-wood.md` Â· `vina-reddy.md`

**Unblocked + drafted (1):** `katherine-lombardi.md`

**Seat re-verification recorded (8):** `michael-gormally.md` Â· `phil-mackintosh.md` Â·
`katie-kolchin.md` Â· `leah-traub.md` Â· `dean-curnutt.md` Â· `michael-chizmar.md` Â·
`will-gildea.md` Â· `hannah-figueroa.md`

**Corrected (2):** `kristina-ruggeri.md` *(not peer-tier)* Â· `phil-mackintosh.md`
*(newsletter renamed, intern's guide un-quarantined)*

**Expiry field added to all 31 drafted files.**

**State:** `areas/network/state.md` â€” counts reconciled from disk.

