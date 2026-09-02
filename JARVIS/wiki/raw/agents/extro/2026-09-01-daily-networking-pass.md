---
agent: extro
date: 2026-09-02
type: daily-networking-pass
sourced: 5
drafted: 3
sendable_now: 13
supersedes: 2026-09-01-daily-networking-pass.md
revisions:
  - { iter: 1, prior_score: 16, new_score: 19, ts: 2026-09-02T14:09:13, source: autoresearch_loop }
---
# Extro daily pass â€” 2026-09-02

**Sends ever: 0. Contacts: 154 (149 + 5 sourced today). Dated touches: 93. Overdue (next_touch â‰¤ today): 15, of which 14 unblocked.**

Sourcing resumed this pass under Kenneth's 2026-07-28 directive (every pass produces net-new people and drafted touches); the "paused until 5 of 8 sent" condition in READ FIRST (19) was extro's own and is outranked. Only Kenneth's hand changes the first number above.

* * *

## 1. Gone quiet â€” with context

Seven contacts are overdue-and-unblocked with a draft on file, and **none of them appeared in the 09-01 send queue.** Days overdue are against `next_touch` as of 2026-09-02; "0" means due today.

| # | Contact | Lane | Seat Â· firm | `next_touch` | Overdue | Why it's surprising â€” from the file | Status today |
|---|---|---|---|---|---|---|---|
| 1 | **Chris Droussiotis** | faculty | Instructor of Finance, Seton Hall (ex-MD, $10B lev-loan book, SMBC) | 2026-09-01 | 1 d | Sits on the **same 2026-09-08 add/drop fuse as Xu**, who was #1 in the 09-01 queue â€” and was left out of it entirely. Body was rewritten 08-31 (register â†’ *add* a course), so it is clean. Six usable days left. | **SENDABLE.** Fixed: the chase trigger read "if no reply by 2026-09-04" â€” an absolute date off the never-executed 09-01 send; now relative (3 days after send, capped 09-07). Logged. |
| 2 | **Dorothy Lee** | faculty | Director of Volunteer & Strategic Engagement, SHU Advancement (Stillman Executive Mentorship) | 2026-09-02 | 0 | **HELD on 08-26** because the programme page said *"The application is currently open"* with **no published deadline** â€” an unbounded expiry â€” while eligibility (*"exclusively for full-time sophomore, junior, or senior students"*) only started including Kenneth on 08-31. Re-retrieved today: still open, still no deadline, day 33. | **NOT sendable until the Formstack application is submitted** â€” the email opens "I submitted the application." Kenneth's action, not a file fix. |
| 3 | **Emily Wood** | auctus | COO, Trivium Real Estate Advisors | 2026-09-01 | 1 d | **Her COO seat has never been verified on a Trivium page â€” 36 days, seven passes.** Only the 06-25 Bisnow release (+ ROI-NJ 403, + NYREJ surfaced today, not retrieved). The draft is safe *because it asserts no title.* Missed by every enumeration back to READ FIRST (17). 90-day new-COO window closes late Sept. | **SENDABLE.** Draft 4, 260 ch by `len()`, hook NONE. |
| 4 | **Gabino Roche Jr.** | college | CEO & Founder, Saphyre; SHU '98, 2023 Entrepreneur Hall of Fame | 2026-09-02 | 0 | Note led on a board seat whose only source was a 2020 three-year term; rewritten 08-10 to the dated 2023 induction. **The recorded count (280) was never recomputed after that rewrite â€” the string is 286.** | **SENDABLE.** Count corrected in file, logged. Confirm first name vs twin Stephen before sending. |
| 5 | **Kris Laskarzewski** | auctus | Chief Transformation Officer, Integris (Cranbury, NJ) | 2026-09-02 | 0 | Sourced 08-12 and staged for 09-02 specifically because "the week of 09-01 is otherwise open in the send queue" â€” then the 09-01 queue was built without it. | **SENDABLE.** 294 ch by `len()`, hook NONE. |
| 6 | **Nicolle Brescia** | s-and-t | Chairman of Education & Networking Programs, Municipal Bond Club of NY (day job Trumid â€” title *not* published, never asserted) | 2026-09-02 | 0 | Staged for 09-02 because club calendars set in early September â€” the one date the hook is worth most. Only s-and-t touch due today. The file nearly entered a colleague with a fabricated "CTO" seat; the check that caught it is worth re-reading. | **SENDABLE.** 291 ch by `len()`, 9 ch margin â€” cut before adding. |
| 7 | **Tendai Ndoro, PhD** | auctus | Regional Director, NJSBDC at Rutgersâ€“Newark | 2026-09-02 | 0 | **Original hook expired 08-28** ("the week of Aug 24"); the 08-26 repair re-dated it and re-committed the defect; the 08-27 durable rewrite fixed the *closing line only* â€” so the sendable message lived in two places with the expired line inside the copy path. | **SENDABLE.** Fixed: one consolidated `â›” SEND THIS` block (unchanged body + relative close). Logged. |

**Send-side reading:** six of seven are sendable as-is today; one (Lee) waits on a two-minute form. The pattern is not decay â€” every draft was already clean. It is coverage: prior queues were built from partial enumerations, and the two files that fell through (Droussiotis, Wood) are the two with the hardest external clocks.

### 7-day lookahead â€” one sweep no prior pass ran

Single `grep` over `next_touch:` across all files: **15 pre-existing contacts go overdue between 2026-09-03 and 2026-09-09** if sends stay at zero.

| Date | Contacts (lane) |
|---|---|
| 09-03 | carlos-merino (auctus) Â· fai-nur (alt-ego) Â· michael-chizmar (s-and-t) Â· vina-reddy (s-and-t) |
| 09-04 | christine-milano (faculty) Â· christopher-stout (auctus) Â· **andres-falcon-gimenez (s-and-t, new)** |
| 09-05 | michael-gormally (s-and-t) |
| 09-08 | jonathan-berg Â· joseph-saluzzi Â· phil-mackintosh Â· stephen-liberatore (all s-and-t) Â· matt-schlindwein (auctus) |
| 09-09 | daniel-reid-cahn (alt-ego) Â· laurence-saul (auctus) Â· madison-ryder (college) Â· **ryuta-makino (s-and-t, new)** |

That is 15 pre-existing + 2 new = 17 files with a `next_touch` inside the window. 09-08 is the crowded day (five), and it is also the Seton Hall add/drop cap. Nothing new was staged on 09-03, 09-05 or 09-08.

* * *

## 2. Net-new people â€” 5 sourced, all `s-and-t`, all NY-metro, all in the 2â€“5-year band

Every seat below is quoted verbatim from a page retrieved today. Two are `blocked_by` a door at the same house (one door per house) and carry no draft by design.

| Name | Network | Seat (verbatim) | Firm | Why-them | Source URL (retrieved 2026-09-02) | Planned first touch |
|---|---|---|---|---|---|---|
| **Andres Falcon Gimenez** | s-and-t | "Associate Analyst, Credit Research" | Belle Haven Investments, Rye Brook NY | Intern â†’ Trading Ops â†’ credit research, joined 2023 â€” the one path in the CRM that starts where Kenneth stands | bellehaven.com/team Â· bellehaven.com/contact | **2026-09-04** (LinkedIn) |
| Kevin Beneventine | s-and-t | "Assistant Portfolio Manager" (2026; taxable strategies) | Belle Haven Investments | Five years in, one step from running money | bellehaven.com/team | `blocked_by: andres-falcon-gimenez.md` |
| **Ryuta Makino** | s-and-t | "Research Analyst" (technology; semis and software) | Gabelli Funds / GAMCO, Rye NY | NYU econ (cum laude) â†’ ARGA internship â†’ Gabelli research seat in 2022, straight from undergrad; **email published on his own page** | gabelli.com/team/ryuta-makino/ Â· gabelli.com/contact/ | **2026-09-09** (email) |
| Michael Burgio | s-and-t | "Research Analyst" | Gabelli Funds / GAMCO | Junior analyst with a **retrievable whitepaper** ("Power by the Hour") â€” a hook Kenneth can actually read. Join year and degree seen only in snippets â†’ excluded | gabelli.com/podcast/power-by-the-hour-a-revolutionary-aviation-agreement/ | `blocked_by: ryuta-makino.md` |
| **Matthew Burns, CFA** | s-and-t | "Fixed Income Analyst" (joined June 2024) | Hamlin Capital Management, 640 Fifth Ave NY | Two years into a high-yield muni credit seat with the CFA already held â€” the junior credit band the lane lacks | hamlincm.com/about/team/ Â· hamlincm.com/contact/ | **2026-09-10** (LinkedIn) |

**Surfaces tried and what blocked them** (so nobody re-runs them tomorrow): STANY Emerging Leaders Committee 2026 â€” eight junior names at Citadel Securities, DASH, Cboe, IEX, XTX, Virtu, StoneX, but the page prints firm names only, no titles â†’ fails the seat field. Maxim Group research bios (Christine Jian, "Equity Research Associate" in a snippet) â€” every maximgrp.com page renders as a bare header, nothing retrievable. Tocqueville (Matthew Perakes, intern 2022â€“23 â†’ analyst 2024) â€” both bio paths render empty. Benchmark Company (Adam Friedman, ER associate) â€” 403 on release and bio. Cramer Rosenthal McGlynn â€” clean roster (Barton 2026, Shinn 2025, Newkirk 2021) but the contact page puts the firm in Stamford, CT â†’ outside the NJ/NY gate. Clinton Investment Management â€” Stamford, same. Drexel Hamilton â€” only junior is DCM, not a desk; skipped as a weak fit. Sidoti â€” the two-analyst release is dated April 2023 and both are MBA lateral hires, not the band. NY Fed research analysts â€” house already open via `will-aarons.md`/`beck-pierce.md`. No Auctus / Alt. Ego / college candidate cleared a sharp-fit bar this pass; none was padded in. Dedupe against 149 contacts and `areas/network/alumni/` â€” no collisions; Fordham's Gabelli Center (`paul-johnson.md`) is a different house from GAMCO.

* * *

## 3. New drafts â€” 3, verbatim, all written into the contact files

### 3a. Andres Falcon Gimenez â€” s-and-t â€” LinkedIn connection note â€” send 2026-09-04

**255 characters** (`len()` against the literal string). **Hook expiry: NONE.** Prerequisites: NONE. Confirm the firm on the profile before sending; no email exists and none may be built.

> Andres â€” cold note, no mutual. Stillman '29, Math Finance, NJ, aiming at a fixed income seat. Belle Haven's page has you intern â†’ trading ops â†’ credit research in three years. One question: what did the ops seat teach you that research now uses every day?

**Follow-up trigger:** accepted and no reply **14 days after the note goes out** â†’ one DM: *"Andres â€” following up once, then I'll leave it. Narrower, so it's answerable in a line: when you moved from ops to research, was there one thing you had already done that made the case, or did the seat just open? Either answer is useful."* Not accepted 6 weeks after send â†’ park, no re-request.

### 3b. Ryuta Makino â€” s-and-t â€” email to `RMakino@gabelli.com` (published on his gabelli.com page) â€” send 2026-09-09

**~120 words.** **Hook expiry: NONE.** Prerequisites: NONE. From Kenneth's Seton Hall address.

**Subject:** NYU econ to a Gabelli research seat â€” one question from a Seton Hall sophomore

> Ryuta â€”
>
> Cold email, no mutual. Kenneth Lionel, B.S. Mathematical Finance at Seton Hall, class of '29, aiming at a markets seat â€” trading, or research on the buy side.
>
> Your Gabelli page has you going NYU econ, an ARGA internship, then a research analyst seat covering semis and software in 2022. That's four years into exactly the seat I'm working toward, from someone close enough to remember how it happened.
>
> One question, answerable in a line: what did you do in your second year that turned out to matter for landing the ARGA internship? If the honest answer is "nothing, the interview did the work," that's useful too.
>
> No ask for time. A one-line reply beats a paragraph.
>
> Kenneth Lionel
> B.S. Mathematical Finance '29, Seton Hall

**Follow-up trigger:** no reply **21 days after sending** â†’ one reply on the same thread: *"Ryuta â€” following up once and then I'll leave it. Narrower: was the ARGA internship found through NYU's pipeline or cold? That's the whole question."* Then park.

### 3c. Matthew Burns, CFA â€” s-and-t â€” LinkedIn connection note â€” send 2026-09-10

**277 characters** (`len()`). **Hook expiry: NONE** ("two years out" is computed from a printed June 2024 join date; re-check the phrase if still unsent in 2027). Prerequisites: NONE. Common name â€” confirm "Hamlin Capital Management" + CFA on the profile.

> Matthew â€” cold note, no mutual. Stillman '29, Math Finance, NJ, aiming at fixed income. You joined Hamlin's high-yield muni team in June 2024 with the CFA already done. One question: for someone two years out, is the charter what got you the seat, or the credit work before it?

**Follow-up trigger:** accepted and no reply **14 days after the note goes out** â†’ one DM: *"Matthew â€” following up once, then I'll leave it. Narrower: is there one thing a second-year should be doing now that shows up later in a credit interview, or is it all the internship? If it's the internship, I'd rather know and stop optimising the rest."* Not accepted 6 weeks after send â†’ park.

**Lane spacing check:** s-and-t already has cold touches queued 09-03 (Ã—2), 09-05, 09-08 (Ã—4). The three new ones sit on 09-04, 09-09, 09-10 â€” no shared day, and no shared circuit with any queued message (`les-00007`): Belle Haven, Gabelli and Hamlin appear nowhere else in the CRM.

* * *

## 4. Send order for today, and the week

**Today, 2026-09-02** (in order):

1. **Chris Droussiotis** â€” email (one-click mailto on his SHU profile). The 09-08 fuse, instructor before chair.
2. **Tendai Ndoro** â€” email to the centre inbox; use the `â›” SEND THIS` block only.
3. **Nicolle Brescia** â€” LinkedIn note (291 ch). Only s-and-t touch today.
4. **Emily Wood** â€” LinkedIn note, Draft 4 (260 ch).
5. **Kris Laskarzewski** â€” LinkedIn note (294 ch). No circuit shared with Wood or Ndoro.
6. **Gabino Roche** â€” LinkedIn note (286 ch). Check first name vs Stephen.
7. **Dorothy Lee** â€” *first* the Formstack application (`setonhall.formstack.com/forms/ssmp_student_application`), *then* the email the following day.

**2026-09-03:** **Xiaoqing Eleanor Xu** â€” email (the 09-01 brief's #1; moved one day so the instructor's email lands before the chair's â€” both must be out by 09-08).

**Then the standing 09-01 queue, unchanged:** Wakiyama â†’ Gildea â†’ Russo (~1 wk after Wakiyama) â†’ Unger (~1 wk after Gildea) â†’ Traub â†’ Kirkos. And the new three on their staged dates: Falcon Gimenez 09-04, Makino 09-09, Burns 09-10.

Sendable now with a ready draft and no prerequisite: **13** (six above + the seven from 09-01). Fai Nur becomes sendable 09-03.

* * *

## 5. Files written this pass

New: `areas/network/contacts/andres-falcon-gimenez.md`, `kevin-beneventine.md`, `ryuta-makino.md`, `michael-burgio.md`, `matthew-burns.md`. Edited (changelog line in each): `chris-droussiotis.md` (relative chase trigger), `gabino-roche.md` (286-character count), `tendai-ndoro.md` (consolidated send block), `dorothy-lee.md` (09-02 re-check), `emily-wood.md` (09-02 seat note). Plus this brief and `areas/network/state.md`.

* * *

Kenneth sends every message above by hand. Nothing was sent, queued, scheduled or automated on any channel; no LinkedIn action of any kind was taken; no email address was guessed or pattern-built â€” the one address used (Makino) is printed on his own firm page. `compass.md`, `memory.md`, `decisions/` untouched.

