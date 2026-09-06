---
area: career
owner: hunter
last_pass: 2026-09-03
last_verified: 2026-09-06
next_pass: 2026-09-07
board_status: live
roles_total: 76
queue_live: 5
---

# Career — opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

## ⭐ THE FINDING: TWO PROGRAMMES ON THIS BOARD DO NOT EXIST

**`citadel-launch.md` and `palantir-path.md` are killed today because the programmes they name
are not real.**

Citadel's own page, rendered first-party, does not contain the word **"Launch"** anywhere.
Palantir's student page, DOM-checked across all three programme tabs, returns **zero matches for
"Path."** Both files had sat at `status: unverified, score: 0` behind a 403 — one of them since
**2026-08-11, twenty days.**

> ### The failure was not the 403. It was the drop-dead date.
> Lesson `les-00003` says an inconclusive fetch is a **fetch artifact, not evidence the thing is
> dead**, and the item is held *"with its own drop-dead date."* **That rule is right and this
> pass proves it four separate times** — Palantir's Lever 403, Airtable's browser wall, Amex's
> Akamai 404 and Citadel's 403 were **all artifacts**, and every one of them rendered fine under
> a normal user-agent.
>
> **What went wrong is the second half of the lesson.** `citadel-launch.md` carried
> `revisit: 2026-10-01` — **seven weeks out.** For a *deadline*, seven weeks is a reasonable
> hold. For the question *"does this programme exist at all,"* it is not, because the answer
> never changes and the cost of being wrong compounds every pass. **A held item's drop-dead date
> should scale to the question being asked, not to the calendar.**

**And the same class of error was caught in the opposite direction on Amex.**
`amex-sophomore-finance-2027.md` scored **66 for 23 days** on the strength of the word
"Sophomore" — **which is not in the real job title.** An aggregator supplied the word; this board
scored it. The real eligibility, now retrieved: *"Students must have a graduation date between
December 2027 and June 2028."* **Class of 2028. Not his.** Score 66 → 30.

> **ROLE-SPEC says aggregators are leads, never sources. The failure here was subtler than a bad
> URL: a lead's *paraphrase* leaked into the record and became the premise a score was built on.**

---

## ⛔ WHAT THE 7-DAY GAP COST — measured, not estimated

`last_pass` read **2026-08-24**, `next_pass` read **2026-08-27**. **Four scheduled passes were
missed.** Here is what actually moved in the window, checked rather than assumed:

| | |
|---|---|
| **Deadlines that moved** | **None.** DRF re-verified at 9/17 unchanged; Optiver, Quadrillion, Auctor, Junior, HOF, EV all live and unchanged. **The board got lucky, and that should be said plainly rather than treated as vindication.** |
| **Roles that closed unwatched** | **None** among tracked open roles. |
| **Windows that narrowed** | **DRF: 24 days → 17.** Quadrillion has now been live **38 days** with no stated deadline at a 12-person company. |
| **What was genuinely lost** | **Blackstone's US Future Leaders posted 2026-08-31 and Point72's case competition closes 2026-10-01** — both would have been found on the 27th with four more days of runway. Neither is lost, but the slack is thinner. |
| **The real cost** | **The CV gap was fixed on 2026-08-28 and this board did not know.** Every packet written before today was built from the profile table while four ATS-clean resume variants sat on disk. |

**Two automated board sweeps ran on 08-28 and 08-29** (`areas/career/leads/*.json`: 23 boards,
5,614 postings, 73 student-relevant, **72 not yet on board**) **and no pass consumed them.**
Reviewed this pass: they are Chicago quant reqs and class-of-2028 seats almost entirely — **low
yield, correctly low priority, but nobody had looked.**

---

## ⭐ THE CV GAP IS CLOSED — stop flagging it

Open since 2026-07-13. **49 days. Resolved 2026-08-28, three days before this pass found out.**

Four one-page variants exist at `C:\Users\lionelke\Downloads\resume-2026-08\` as both `.docx`
and `.pdf`, generated from `bin/resume/content.py`. **All four pass `bin/resume/ats_check.py`
hard checks** — text layer present, name/email/phone/LinkedIn all parse, section order intact.

**And reading the actual resume exposed the largest packet defect on this board:**

> ### No packet on this board had EVER mentioned the Hall Street Fund.
> `grep "Hall Street\|Merck\|Point72\|Li Auto"` across every role file and the queue returned
> **zero hits.**
>
> He is an **Equity Research Analyst and Portfolio Manager** on Seton Hall's student-managed
> investment fund and **authored the thesis behind a 200-share allocation to Merck & Co.** For
> applications to be a *student investment partner* (Dorm Room Fund), a *VC investment intern*
> (HOF), and an *equity research intern* (T. Rowe Price), **that is the single most on-point
> credential he owns.** Also absent: the **Point72 Li Auto case study** (three-statement model,
> DCF, comps), the **Stillman Exchange** writing seat, and every real Auctus number.
>
> **Every packet was built from the profile table, and the profile table is a summary.** The
> resume is the document. **All packets rebuilt this pass.**

**One live correction, and it is not keyword-stuffing.** The ATS report flags **`python` MISSING**
against Quadrillion, whose first requirement names it. Checked the repo: **`bin/loops/gates/boutique-filter.py`
is the evidence gate and `bin/intent/score.py` is the intent layer** — **114 commits touching
`.py` authored by Kenneth Lionel.** The two systems his packets lead with are written in Python
and his resume does not say so. **That is a gap in the document, not in him.** Flagged for his
decision; **hunter did not edit the claim in.**

---

## ⭐ THE SOPHOMORE WAVE IS LIVE, AND IT BARELY STARTED

The prompt was right to point here. **Six employers have a live, class-of-2029-gated application
today.** Everything else across ~60 employers checked is penultimate-year gated or unposted.

| Employer | Eligibility, verbatim | Closes | Score |
|---|---|---|---|
| **Blackstone** | *"open to current sophomores graduating between Fall 2028 – Spring 2029"* | **2026-10-09** | **86** |
| **Point72** case competition | *"first or second year of university"* + *"December 2028–July 2030"* | **2026-10-01** | **84** |
| **SIG** Discovery ×4 | *"planning to graduate in the winter of 2028 or the spring of 2029"* | **2026-11-16** (2 tracks) | **83** |
| **T. Rowe Price** | *"expected graduation date of December 2027 – May/June 2029"*, GPA 3.5 | none stated | **82** |
| **NY Fed** Sophomore | *"Students in their sophomore year"* | opens **Sept 2026** | 68 |
| **Moelis** Discovery | open to all students | **2026-09-11** | 58 |

**Say the important thing out loud: the S&T lane finally has something to DO.** Eleven passes of
this board have correctly reported that S&T is a 2027–28 event and that the work until then is
warmth and reps. **That is no longer the whole truth.** Four markets employers now name his
graduation year in writing, and **two of them have hard deadlines inside 40 days.**

**T. Rowe Price is the one to notice**, because it is **the only paid buy-side seat in the entire
wave** — everything else is an insight day, a coffee chat or a competition.

---

## 🔻 THE STRONGEST REFERRAL PATH THIS BOARD HAS FOUND — and it displaces last pass's

> ### `areas/network/contacts/abe-ejilemele.md` — Quantitative Researcher, **Two Sigma**

**Same employer AND same programme.** He was sourced into the CRM on 2026-08-08 **from Two
Sigma's own article page**, titled *"How New Seekers Summit Kick-Started One Quantitative
Researcher's Career at Two Sigma."* **He went through the programme this board tracks, then
interned, then joined full-time.**

**And he is unblocked.** `priority: high`, no `blocked_by`, `planned_first_touch: 2026-10-20`
already on extro's calendar.

**This displaces `dirk-willer.md` / Citi Early ID, and that should be said rather than left for a
future pass.** Willer is a markets MD who does not run Early ID; he is `priority: medium` and has
sat behind **`blocked_by: kenneth-confirmation` for 29 days with no first touch planned.**
On 08-24 he was called "the single best ask on the board." **He is not any more.**

**A third path also surfaced:** `cheryl-glory.md` — Morgan Stanley & Co. LLC, Seton Hall '91 who
came back to campus. **Recorded but NOT handed over** — she is `blocked_by: pirate-speaker-ask`
and a recruiting touch must not cut across an institutional speaker ask.

> **Method note, and it is the second consecutive pass to earn it: the CRM is now 147 files, up
> from 121 on 08-24.** The Two Sigma match **was already there on 08-24 and that pass missed it**,
> because it grepped for the finding it was chasing rather than re-running the full board sweep.
> **A zero is a snapshot. So is a one.**

---

## 2026-09-03 — Tier-1 gap close (seven LinkedIn saves → seven role files)

The 09-01 triage found **7 of the 10 highest-fit LinkedIn saves had no role file.** Closed today,
every posting retrieved first-party (LinkedIn was the lead on all seven and the source on none):

| Employer | Eligibility, verbatim | Score | Status | Closes |
|---|---|---|---|---|
| **Verition** — 2027 Investment Internship | *"Pursuing a Bachelor's … in finance, economics, applied mathematics …"* — no class-year gate | **82** | open | none stated |
| **Flow Traders** — QT Intern S27 | *"Class of 2028, preferred"* — a preference, not a gate | **75** | open | rolling until filled |
| **Tower Research** — QT/QR Intern S27 | *"Bachelor's, Master's, or PhD student"* — C++/Linux preferred | 68 | watch | none stated |
| **Verisk** — AI Intern, JC | *"Must be graduating in December 2027 or May/June 2028"* | 52 | open (override) | **2026-10-02** |
| **Anthelion** — Quant Dev/Research Intern | *"graduating December 2026 through Summer 2028"* | 48 | open (override) | none stated |
| **Citi** — Markets S&T SA 2027 | *"graduating in Fall 2027 or Spring 2028"* | 46 | open (override) | none — Workday `canApply: true`, page prints a Dec-2025 "anticipated close" that is an artifact |
| **Munich Re** — SLDP Underwriting | *"only open to students who are in their junior year"* | 28 | open (override) | none stated (recruiting Aug–Nov) |

**The headline the triage wanted — Citi Markets S&T — is class of 2028.** His Citi door this cycle
is Early ID (`citi-early-identification.md`, 79, ~Nov). **The two that are genuinely his are
Verition (82) and Flow Traders (75)**: no class-year wall, $140–160K and $150K prorated, both New
York, both first-party Greenhouse forms read field-by-field. Neither has a deadline, so neither
displaces a capped queue item today; both are the first promotion candidates when DRF frees a
slot on 09-17. **All seven packets went through the cold reviewer; two were blocked on unsupported
claims (Anthelion's "what went wrong" story, Verisk's "for a living") and revised once.** No
queue slot taken: none of the seven is both eligible and inside 45 days.

## Board — 76 roles

| Status | Count |
|---|---|
| `open` | **28** |
| `watch` | 37 |
| `killed` | 7 |
| `closed` | 2 |
| `unverified` | 2 |
| **Queue live** | **5** |

### By lane

| Lane | Tracked | Open | Note |
|---|---|---|---|
| `s-and-t` | **23** (+8) | **5** | **The pass's centre of gravity, and for the first time that is because things are ACTIONABLE rather than because they are watched.** Blackstone (86), Point72 case comp (84), SIG ×4 (83), T. Rowe Price (82) all net-new and all class-of-2029-gated in writing. Optiver's graduation window re-confirmed character-for-character. **Two phantom programmes killed here** (Citadel Launch, Palantir Path — the latter filed under `ai`). HRT **demoted 79 → 48**: its "apply" link is a mailing-list opt-in, not an application. Nomura stays `unverified` behind an ALTCHA gate and is escalated to a browser |
| `sales` | **5** (+4) | **4** | **The lane went from 1 role to 5 and it was the right pass to sweep it.** Simular GTM Growth Ops (76) is the **highest sales score this board has recorded** and the only strong role anywhere that is **remote** — which defeats the courseload objection that caps every other one. Revise Robotics (74) is deal sourcing by another name. Fresh Prints (66) is the only item on the entire board compatible with 10–20 hrs/week during term, and is honestly marked as cash-and-reps, not a compass move |
| `pe-vc` | 12 | 2 | DRF re-verified live, **17 days**, apply URL confirmed HTTP 200 against Airtable's client-render wall. **Packet rebuilt and reviewed — the reviewer killed three fabrications in it**, including a claim he "sits on an investment committee" when he pitches to one. HOF re-verified and its **full application field list captured first-party**, which converts a guessed packet into an answered one. **No sourcing run — deliberate** |
| `ai` | 9 | 3 | Quadrillion held at **91**, packet rebuilt twice; **$4K–$6K/week captured for the first time after three passes of scoring it 91 without knowing the comp.** Auctor 74→72, Junior 75→70 — both honestly re-capped, and **$80/hr + housing** newly captured on Auctor. **Palantir Year demoted 71 → 52** — eligibility is genuinely open to sophomores, but it is *"a full-year internship for students who want to take time away from school"*, which is a leave of absence, not an application |
| `founder-edge` | 7 | 1 | Emergent Ventures held at 81 with **three application constraints captured for the first time: a 1,500-word cap, a mandated four-part structure, and NO PDF UPLOADS.** The last one matters — **every other item in the queue takes the PDF and this one takes the `.docx`** |
| `corp-dev` | 4 (+2) | 1 | Swept for the first time since 08-08. **Moelis Discovery Series is dated, first-party and open to all students** (seven Friday sessions, weekday-checked). Guidepoint boarded **class-year-blocked at 25 as a calendar entry**, because it re-cuts annually with a stable Nov 1 shape |
| `fit-other` | 1 | 0 | Amex only — **now verified, and the verification killed it** (class of 2028). 66 → 30, `unverified` → `watch`, `revisit: 2027-08-01` |

---

## 🔪 KILLED THIS PASS — recorded so no future pass re-sources them

| Role | Was | Reason |
|---|---|---|
| **Citadel Launch** | unverified, 0 | **Programme does not exist.** No "Launch" anywhere on Citadel's rendered page. Replaced by `citadel-discover.md` (Discover Citadel — *"first- and second-year undergraduates"*, real, 58) |
| **Palantir Path** | unverified, 0 | **Programme does not exist.** Zero DOM matches across all three tabs. Palantir's real internship is class-of-2028-only **and** *"must be your final internship"* — 2029 barred twice |

**Demoted rather than killed** (each with a reason and a revisit): **HRT Inside HRT** 79 → 48,
**Palantir Year** 71 → 52, **Amex** 66 → 30, **Auctor** 74 → 72, **Junior** 75 → 70.

**Class-year-blocked and filed as calendar entries, not rejections:** Guidepoint BD (2028,
`revisit: 2027-08-01`), Amex (`revisit: 2027-08-01`), plus verified-and-blocked without their own
files — Barclays Discovery, RBC Pathways, UBS Tomorrow's Talent, PJT, Apollo, Invesco, BlackRock,
DRW, Bessemer Summer Analyst 2027, Walleye, Akuna, S&P Global Ratings Forward, PGIM/Prudential.

---

## 🧪 THE REVIEWER PASS EARNED ITS PLACE THIS RUN

Every packet went to a fresh-context reviewer that saw **only** the posting, the verified profile
facts, the draft and the ATS output — **no score, no rationale.** It blocked all of them.

- **Dorm Room Fund** — three fabrications. *"already sits on an investment committee"* (he
  **pitches to** one); an invented *"Newark startup base"*, twice; *"in conversations with NJ/NY
  operators every week"*, which no record supports.
- **Quadrillion** — seven, plus a strategic error worth the whole pass: **the posting says
  *"Python or React"*, React is the first line of his skills section, and the draft never used
  the word once** while apologising for Python.
- **Cross-packet** — *"every packet inflates a collaborative or architectural contribution into
  sole authorship."* Fixed in one editing pass across seven files.

> **The defect to stop repeating, stated as a defect in how hunter drafts:** the fabrications
> were not random. **All of them made the same trade — a vaguer true thing swapped for a
> sharper false one.** "Pitches to the committee" is less punchy than "sits on it." The fix is
> not more review, it is to write the true version first and accept that it is quieter.

---

## What this pass actually changed

| Before (2026-08-24) | After (2026-08-31) |
|---|---|
| 46 roles / 9 open / queue 2 | **61 roles / 16 open / queue 5** |
| Citadel Launch + Palantir Path: unverified, held | **Both KILLED — the programmes do not exist** |
| Amex: 66, "sophomore" track | **30, `watch` — verified as class of 2028. The word wasn't in the title** |
| HRT: queue item, "~2 min signup" | **48, `watch` — the link is a mailing list, not an application** |
| CV: "un-hydrated iCloud stub", open 42 days | **CLOSED. Four ATS-clean variants. Named per packet** |
| Packets built from the profile table | **Rebuilt from the actual resume — Hall Street Fund, Merck, Point72 had NEVER appeared** |
| Packets unreviewed | **Every packet cold-reviewed; all blocked; all revised once and shipped** |
| S&T: "nothing actionable this month" | **Four employers naming class of 2029 in writing; two closing inside 40 days** |
| `sales` lane: 1 role, never swept | **5 roles. Top score 76, and it's remote** |
| Referral: Dirk Willer / Citi (blocked 29d) | **`abe-ejilemele.md` / Two Sigma — same PROGRAMME, unblocked, already staged** |

---

## Open threads

1. **⚠ CORRECTED 2026-09-06 — IT IS NOT THE CRASH. HUNTER IS BEING BUDGET-STARVED.**
   The previous entry blamed `0xC0000142` (DLL-init cluster crash). **`runtime/agent-usage.log`
   does not support that.** Every line for hunter since 2026-08-25 reads
   `status=skipped reason=budget` — **eleven of the last twelve days.** The single exception is
   **2026-08-31**, which ran `status=ok` at `cost_usd=62.17`.

   **The arithmetic is the whole story.** `registry.ps1:631` sets the shared pool at
   **`$30.00/day`**, and hunter has **no `DailyBudgetUsd` carve-out**, so it draws from that
   shared pool. **A hunter pass costs ~$62 — more than twice the entire pool it is drawing
   from.** It fires at 08:00 and the recorded `today_spend` at skip time was $31–$77 on every
   one of those days. This is not a flaky run to retry. **Under the current numbers hunter can
   only ever run by accident, and when it does run it exhausts the pool for every other agent.**

   **Consequence for the board:** the 09-03 pass that added seven role files was **Kenneth at
   the keyboard**, not the scheduled agent — the log shows 09-03 skipped. The board advances
   manually or not at all.

   **Today, 2026-09-06, is a third failure mode:** the task shows `LastTaskResult 0x800710E0`
   at 13:43 and wrote **no usage-log line at all**, so it did not even reach the budget check.
   `MultipleInstances = IgnoreNew`, so a hung prior instance is the first thing to rule out.

   **RESOLVED 2026-09-06 — Kenneth ratified a dedicated carve-out.** `registry.ps1` now carries
   `DailyBudgetUsd = 40.00` on the hunter entry, parser-checked, BOM intact, verified loading
   (`hunter DailyBudgetUsd = 40`). **No `install-cron` re-run was needed** — `_runner.ps1:48`
   dot-sources the registry at run time, and the schedule was not touched.

   **$40 is deliberately below the $62 single-pass cost, and that is the whole design.** The gate
   tests spend *before* the run, so any cap above zero lets the day's first pass start; the cap
   only decides how many passes stack, which matters because hunter carries `Autoresearch
   Mode 247`. $40 buys exactly one pass a day and refuses the second. **Standing cost ~$62/day**
   on top of the $30 shared pool — revisit against `docs/jarvis-usage-control.md` if this board
   is still at zero submissions.

   **⛔ AND IT STILL WILL NOT RUN TODAY, FOR A SECOND AND UNRELATED REASON.** The budget gate was
   never the only thing stopping it. `catchup-shepherd.ps1` holds every task while committed
   memory is at or above `CommitCeiling = 88`, and **this box sat at 98.1%** — which is why
   `JARVIS-Career-Sweep` and `JARVIS-Agent-Hunter` both fired at **13:43:21–22** today and both
   returned `0x800710E0`, the scheduler refusing the start. Same second, same code, two
   different tasks: the wake/catch-up signature from `project_overnight_loops_wake_fix`, not an
   agent fault.

   **The disk was the upstream cause and it is fixed: C: went from 1.18 GB free to 4.23 GB**
   (npm cache + `%LOCALAPPDATA%\Temp`, 3,153 items, 73 locked and skipped). **Commit only fell
   98.7% → 96.4%, still above the ceiling**, because the real demand is ~43.5 GB against a
   45.17 GB limit and the system-managed pagefile has not grown off 29.72 GB. **The remaining
   lever is not disk and not JARVIS** — 71 Chrome processes and 70 `msedgewebview2` processes are
   the load, and closing browser windows is Kenneth's call. The 67 node/bash/powershell processes
   were checked and are 0–18 MB each; reaping them recovers nothing.

   **Until commit drops under 88%, no scheduled task drains.** The deterministic sweep was run by
   hand instead — see below.
2. **No public repo or portfolio link.** Now recorded in **four** role files. It is the literal
   screen on both Melius requisitions and the weakest point of the Quadrillion and HOF packets,
   where the entire thesis is "I built this" and there is nothing to point at. **This is now the
   highest-value non-writing task on the board.**
3. **The Python line in `content.py`.** Sixty seconds, verifiable in his own commit history,
   applies to the whole `ai` lane. His call, not hunter's.
4. **The investment pick.** One named company unblocks DRF permanently. It also blocked Pear,
   which closed unactioned on 08-09. **2026-09-06 — the research half is now done and parked in
   `drf-investment-pick-prep.md`:** three candidates with live figures, each a test of Kenneth's
   own services-margin thesis, plus the counterexample a screener will reach for
   (**Palantir at an 85% gross margin in Q2 2026**, which cuts against the strong form of that
   thesis). **No answer was written and none will be** — the name, the number and the falsifier
   are his by rule. What is left is ten minutes of judgment, not an afternoon of reading.

5. **Nomura opens 2026-09-01 behind an ALTCHA gate**, and **Goldman (403 ×3) / Morgan Stanley
   (ECONNRESET ×3)** remain unretrieved. **All three need a browser, not a fourth agent retry.**
6. **Santander and NY Fed both open in September on short windows** and both currently publish
   prior-cycle text. `revisit` set to **2026-09-07** and **2026-09-21** respectively — tighter
   than the usual cadence on purpose.

7. **⭐ NEW 2026-09-06 — TWO PERSONAL DOCUMENTS THIS BOARD CANNOT PRODUCE, AND BOTH HAVE NOW
   BLOCKED MORE THAN ONE ITEM EACH.** Recorded in `profile.yml` under `documents:` so the next
   pass stops rediscovering them.
   - **An unofficial transcript.** Held the Point72 coffee-chat registration, and the Point72
     case competition requires one **from the team captain**. Ten minutes in PirateNet.
   - **An SAT or ACT score.** Knocked HOF Capital off the queue and is a required captain field
     on the case comp. Not inferable from anything in this repo.
   **Both are captain-only on Point72** — a member-2 slot needs neither, which makes "who
   captains" a real strategic choice rather than an afterthought.

8. **⚠ 2026-09-06 — THE MERCK MEMO IS NOT IN THIS REPO.** Four packets on this board *offer it to
   employers* and a full-tree search finds no such file. The Drive connector cannot settle it
   either — it runs as `astanwa@`, not `lionelke@shu.edu`, so it was never looking in the right
   Drive (`project_connectors_own_identity`). **This is not "the memo doesn't exist"; it is
   "nothing on this box can attach it."** Until Kenneth locates it, four packets are promising a
   document they cannot produce.

9. **⭐ 2026-09-06 — `url_drift` 5 → 1, and one of the five was not drift at all.** The sweep had
   reported `url_drift=5` unchanged for four days, which is what an unread signal looks like.
   Followed all five today:
   - **Point72** — plain host migration, `boards.greenhouse.io` → `job-boards.greenhouse.io`. Fixed.
   - **z-fellows** — normal Google Forms canonicalisation to the `/d/e/…` form id. Fixed.
   - **Tower Research** — `www` → apex. Cosmetic. Fixed.
   - **Scale AI Builder Intern** — **the requisition is GONE.** It resolves to
     `job-boards.greenhouse.io/scaleai?error=true`, the board index in an error state. Status
     moved `watch` → `closed`, file kept so no future pass re-sources it.
   - **future-founders-fellowship** — 403, a bot wall. Needs a browser, not a retry (`les-00003`).

   **The lesson worth keeping: all four "MOVED" entries returned HTTP 200 and only three were
   alive.** A 200 at the end of a redirect chain says the chain terminated, not that the posting
   exists. **Read the final URL, not the status code.**

10. **The $0 sweep is caught up by hand for 2026-09-06** — `net_new=0`, `cv_missing=0`,
    `drafts=21 (pending 21, submitted 0)`, `url_drift=1`. It cost nothing and needed no model.
    **This is the half of the career automation that was always worth running**; the $62 LLM pass
    is the half that has been skipping.
