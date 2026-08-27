---
area: career
owner: hunter
last_pass: 2026-08-24
next_pass: 2026-08-27
board_status: live
roles_total: 46
queue_live: 2
---

# Career — opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

## ⭐ THE FINDING: THE BOARD HAS A REAL REFERRAL PATH FOR THE FIRST TIME, AND IT WAS HIDING IN A STALE GREP

Nine passes reported **"zero hits"** grepping `areas/network/contacts/` against every board
employer. That result was true when it was taken and **it expired without anyone noticing.**

> ### `dirk-willer.md` — MD, Global Head of Macro Strategy, **Citigroup Global Markets Inc.**
>
> The CRM is now **121 files**, up from 101 last pass and 90 the pass before. Dirk Willer was
> sourced into it on **2026-08-02** — regulator-verified (FINRA CRD 5030637, Active, no
> disclosures), New York. **Citi Early Identification has been on this board since 08-17** at
> **79**, sophomore-gated first-party.
>
> **Why this is not another "adjacency."** The standing rule — set on `david-silber.md` and
> repeated across six role files — is that *Citadel Securities is not Citadel*, so an
> employer-class lookalike is never a referral path. **That rule does not bite here.
> Citigroup Global Markets *is* Citi.** This is a same-employer match against a boarded,
> first-party-verified, sophomore-gated programme. It is the first one this board has produced.
>
> **The honest limits, before the value.** Willer is a **markets MD, not a campus recruiter** —
> he does not run Early ID and cannot wave anyone into it. He is `status: cold`, `how_met: cold`,
> `priority: medium`, **`blocked_by: kenneth-confirmation`** with no `planned_first_touch` set,
> so extro cannot move until Kenneth clears that flag. And the programme opens in **69 days**.
>
> **⭐ THE LESSON, AND IT IS THE POINT: A CRM GREP IS ONLY AS GOOD AS ITS DATE.** A zero-hit
> result is not a durable fact about the CRM — it is a snapshot of a file count that is growing
> ~10 files a week. This board carried one as durable for three passes and it went stale
> underneath. **Re-grep against the live directory every pass; never cite a prior pass's zero.**
>
> **🔻 HANDED TO EXTRO — one ask, named, NOT drafted.** This **replaces** `david-silber.md` /
> Citadel Launch as the single best ask on the board, because Citadel Launch is still
> `unverified` and may not exist while Citi Early ID is verified with a known window. **Extro is
> 23+ drafts deep unsent, so this is handed over as one ask and explicitly not as a batch.**

## The apply-URL rule earned on 08-17 found six more bad links — and two stale-cycle traps

The standing order is now: **re-read the apply URL against the first-party page every pass, not
just the deadline.** Applied to every open role this pass, it returned:

| Role | Was | Now |
|---|---|---|
| Quadrillion Labs | posting page | `…/a4acc44c…/application` |
| HOF Capital | posting page | `…-66411a4b/apply?locale=en` |
| Junior | posting page | `…/23ee686b…/application` |
| Auctor | posting page | `…/9d67c881…/application` |
| Palantir (Year at Palantir) | posting page | `…/655f9937…/apply` |
| Future Founders | *navigation instruction* | `https://www.futurefounders.com/fellowship-interest/` |
| Z Fellows | *(none recorded)* | Google Form URL now on file |

**State the severity honestly rather than inflating the find.** The 08-17 DRF failure was severe
because the old link led to a **live but wrong form** — he would have submitted, believed he was
done, and never found out. **These six are one click short of the form, not into a void.** They
cost seconds. They are fixed because they are the same defect, not because they were dangerous.

**DRF and Optiver were re-checked and confirmed already correct** — the 08-17 DRF fix held and
did not drift back.

### ⭐ AND THE INVERSE PROBLEM, NEW TODAY: TWO PAGES PUBLISHED LAST CYCLE'S DEADLINE AS IF LIVE

- **NEA Undergraduate Fellowship** publishes **"Friday, November 7 at 11:59pm PT"** and labels
  the cohort **"Spring 2026."** **November 7 is a Friday in 2025. In 2026 it is a Saturday.**
  That sentence describes the cycle that closed **2025-11-07**. Taken at face value it would
  have put a confident, wrong deadline on the board — **the exact error class ROLE-SPEC cites**
  (the "May 2022 read as May 2026" case). It also published an Airtable application form URL,
  **which was deliberately NOT recorded as `apply_url`** — it belongs to the closed cohort, and
  a prior-cycle Airtable link is precisely the shape of the DRF failure. Filed as a lead.
- **Thrive Capital** states **"Application is closed"** and **"Application Deadline, December 1,
  2025"** for a Summer 2026 cohort that has run.

**Both boards' existing `estimated` dates survive and are NOT upgraded to `stated`.** NEA's
`~2026-11-06 (est)` is now shown to be *well* derived rather than guessed — the prior cycle
closed on the Friday of the first full week of November, and **the equivalent Friday in 2026 is
2026-11-06.**

> **⭐ METHOD NOTE EARNED: weekday arithmetic is a cheap, decisive staleness test.** A month/day
> with a weekday attached pins the year. Two roles were saved by it in one pass.

## ⛔ TEN PASSES, ZERO SUBMISSIONS — reported as a number, not re-litigated

**Submissions to date: 0.**

Four interventions have been tried and none converted: pricing the queue in minutes (08-11),
cutting 5 → 3 with a pull rule (08-12), holding at 3 (08-16), cutting 3 → 2 (08-17, explicitly
labelled low confidence). The 08-17 diagnosis — *the queue file is not being opened* — was
stated at low confidence and **is not re-argued here.**

**This pass adds no fifth intervention, does not re-cut the queue, and does not make the banner
louder.** That was ruled out last pass, and repeating a failed intervention is not a new one.
The 3 → 2 cut is one week old and **has not had a fair test**, because the 08-22 pass never
rewrote the queue (see below).

**What this pass did instead was fix things that were actually wrong** — six apply links, a
false "no CV required" claim, two stale-cycle deadlines, and a waitlist whose window opens in
about eight days. **If the file is being opened, those errors were costing him. If it is not,
fixing them was still correct, because the failure mode of a wrong link is silent.**

## ⚠ RECONCILIATION: `last_pass: 2026-08-22` MOVED WITHOUT THE BODY — SAY IT PLAINLY

The frontmatter this pass inherited read **`last_pass: 2026-08-22`** while **the entire body was
still the 08-17 pass.** Checked against git rather than assumed: the 08-22 commit touched exactly
**two** things — this file's `last_pass` / `next_pass` lines, and a log entry on
`morgan-stanley-early-insights.md`.

**So 08-22 was a single-role re-verification, not a pass.** It did not re-verify the board, did
not source, and **did not rewrite `apply-queue.md`.** The header advertised a full pass that had
not happened, which is a quiet integrity problem: it makes a 7-day-old board look 2 days old.

**Corrected here.** 08-22 is recorded below as what it was. **The rule: `last_pass` moves only
when the body moves with it.**

## The clock that governs everything — class of 2029

| Summer | His year | What it is | Opens |
|---|---|---|---|
| **2027** | after sophomore | Sophomore programs, early-ID, off-cycle, startups | **Aug 2026 – Jan 2027 — LIVE NOW** |
| **2028** | after junior | **The flagship SA cycle** (JPM S&T lives here) | ~early–mid 2027 |
| 2029 | after senior | Full-time analyst | 2028, mostly via return offer |

**A "Summer 2027 Summer Analyst" posting at a bulge bracket is class of 2028 — not his.**
Watch for *"approaching their final year"* / *"penultimate year"* / *"rising senior"*.

**The standing exceptions:**

- **The prop-shop sophomore carve-out is ONE Optiver requisition, not a pattern.** Re-verified
  live today, unchanged (*"Expected graduation between December 2027 and June 2029, with
  sophomore standing or higher"*). Still deferred pending `belfort` — the 8-month cool-off means
  an unprepared attempt closes it until ~April 2027.
- **The word "Sophomore" in a TITLE means nothing. Read the graduation window.** bp gates to
  Dec 2027–June 2028; Standard Chartered is reported at the same window (aggregator-grade,
  probable kill at the 10-01 check).
- **The word "sophomore" in the ELIGIBILITY BODY is a real gate.** Citi: *"US sophomores enrolled
  in a four-year bachelor's degree."* **The heuristic is not "distrust the word sophomore" — it
  is "read where the word sits."**
- **Student VC funds gate in the opposite direction** — DRF excludes recent graduates with no
  class-year floor.
- **⭐ Employers that ask for sophomores EXPLICITLY — now six, and Thrive's line was re-quoted
  first-party today:** Quadrillion (*"We prefer sophomores and juniors"*), **Thrive** (*"Current
  college freshman, sophomore, or junior with US work authorization"*), **Palantir Year**
  (*"open to freshmen and sophomores"*), HOF, **Citi Early ID**, JPMorganChase, HRT Inside HRT,
  Two Sigma.
- **⭐ NEW — "including, without limitation" is NOT an affinity gate.** JPMorganChase Fellowship
  reads *"sophomore students, including, without limitation, Black, Hispanic and Latino
  students."* That is a sophomore programme with an inclusion emphasis, **not** one of the
  affinity-gated programmes this board has correctly killed. Recorded so no future pass moves it
  onto the affinity list on a skim.
- **An ABSENT class gate is not an OPEN one.** Re-confirmed on HRT for the fourth pass: four
  distinct class gates on one page load, and Inside HRT is the only one naming first- and
  second-year students.
- **`stated: none` on class year is NOT `stated: none` on eligibility.** Junior's CS degree gate
  re-confirmed verbatim for a third pass; Melius carries a CS degree gate *and* a public-artifact
  gate with no class year at all.

## Board — 46 roles

> **Count method.** Counted by script directly off `areas/career/roles/` this pass: **46 files —
> 9 open / 27 watch / 5 killed / 3 unverified / 2 closed.** Count the directory, never the last
> pass's number. *(45 → 46: one net-new, Citi Spring Insight, entered `watch`.)*

| Status | Employer / role | Lane | Score | Close / next |
|---|---|---|---|---|
| 🟠 **open** | **Dorm Room Fund — Investment Partner** | pe-vc | **89** | **2026-09-17 · 24 days · queue #1** |
| 🟢 **open** | **Hudson River Trading — Inside HRT** | s-and-t | **79** | express interest · **queue #2c ⚠ now needs a CV** |
| ⭐ open | **Quadrillion Labs — SWE Intern (Summer 2027)** | ai | **91** | rolling · **off queue — pull #2** · URL fixed |
| 🟢 open | **Mercatus / Emergent Ventures** | founder-edge | **81** | rolling · **off queue — pull #1** |
| 🟢 open | **HOF Capital — VC Investment Intern Fall 2026** | pe-vc | **80** | rolling · **off queue — pull #3** · URL fixed |
| 🟢 open | **Optiver — Quantitative Intern (Summer 2027)** | s-and-t | 79 | rolling · deferred pending `belfort` |
| 🟢 open | **Junior — SWE Intern — Fall 2026** | ai | 75 | rolling · CS degree gate re-confirmed ×3 |
| 🟢 open | **Auctor — SWE Intern** | ai | 74 | rolling · **still seasonless ×3 — Sept demotion stands** |
| 🟢 open | **Palantir — Year at Palantir, SWE Internship** | ai | **71** | ⭐ **RENDERED today after 08-17's 403** · leave-of-absence decision |
| ⚠ unverified | **Palantir Path / Accelerate** | ai | — | **browser check · DROP-DEAD 09-15 · 22 days · ATS route EXHAUSTED** |
| ⚠ unverified | **Citadel Launch / Discover Citadel** | s-and-t | — | **browser check · DROP-DEAD 10-01 · 38 days** |
| ⚠ unverified | American Express — 2027 Sophomore Finance | fit-other | 66* | 4 routes failed · Kenneth-only |
| 👁 watch | **Thrive Capital — Summer Fellowship** | pe-vc | **84** | **prior-cycle page confirmed** · ~2026-12-01 *(est)* · check 10-01 |
| 👁 watch | **NEA — Undergraduate Fellowship** | pe-vc | **82** | ⭐ **stale-date trap caught** · ~2026-11-06 *(est)* · check 09-15 |
| 👁 watch | Goldman Sachs — Emerging Leaders Series | s-and-t | 81 | **403 ×3 — never once rendered** · → Kenneth-browser 09-01 |
| 👁 watch | Contrary — Venture Partner | pe-vc | 80 | **never cleared the gate on a real page — demote if it fails again** |
| 👁 watch | **Two Sigma — New Seekers Summit** | s-and-t | **80** | **LAST eligible year · NO notify form** · check 10-01 |
| 👁 watch | **Citi — Early Identification** | s-and-t | **79** | ⭐ **TWO cohorts found** · Nov + **Feb** · check 11-01 · **CRM MATCH** |
| 👁 watch | **Z Fellows** | founder-edge | 79 | rolling · re-verified live · decision loop stays CLOSED |
| 👁 watch | **JPMorganChase — Fellowship Program** | s-and-t | **78** | **NOT affinity-gated** · ~Nov 2026 *(est)* · check 10-15 |
| 👁 watch | Jane Street — Bridge | s-and-t | 75 | **form verified live, 5 fields, no CV · queue #2b** |
| 👁 watch | Morgan Stanley — Early Insights | s-and-t | 74 | **ECONNRESET ×3** · → Kenneth-browser 09-01 |
| 👁 watch | Standard Chartered — Insight Program (NY) | s-and-t | 72 | 2 snippets say class of 2028 · probable kill 10-01 |
| 👁 watch | SpotHopper — BDR | sales | 70 | rolling · held by judgment |
| 👁 watch | Collide Capital — Undergraduate Campus Scouts | pe-vc | 68 | closed 07-31 · revisit 2027-04-01 |
| 👁 watch | **Melius — SWE Intern [Spring/Summer 2027]** | ai | **67** | CS degree + public-artifact gate |
| 👁 watch | Virtu Financial — 2027 Quantitative Researcher | s-and-t | 65 | Summer 2027 · check 10-01 |
| 👁 watch | **Future Founders — Fellowship** | founder-edge | **63** | ⭐ **opens ~8 days · waitlist URL fixed · queue #2a** |
| 👁 watch | General Catalyst — GC Venture Fellows | pe-vc | 62 | revisit 2027-01-05 |
| 👁 watch | Five Rings — LINK | s-and-t | 62 | revisit 2027-02-01 |
| 👁 watch | Microsoft — Copilot Student Ambassador | founder-edge | 61 | eligibility unclear |
| 👁 watch | **Melius — SWE Intern [Fall/Winter 2026]** | ai | **59** | in-person NYC during his fall semester |
| 👁 watch | Scale AI — AI Builder Intern | ai | 58 | SF on-site · 11-01 |
| 👁 watch | Kleiner Perkins — Fellows | founder-edge | 55 | revisit 2026-10-01 |
| 👁 watch | **⭐ Citi — Spring Insight** | s-and-t | **54** | **NET-NEW · eligibility CLEAN but LONDON on-site** · 10-15 |
| 👁 watch | 8VC — Fellowship | founder-edge | 50 | revisit 2026-11-01 |
| 👁 watch | Underscore VC — Venture Fellow | pe-vc | 45 | Boston on-site · not actionable |
| 👁 watch | Houlihan Lokey — Corp Dev Intern S27 | corp-dev | 38 | revisit 2027-04-01 |
| 👁 watch | D. E. Shaw — Strategy & BD Intern S27 | corp-dev | 35 | revisit 2027-04-01 |
| ⛔ closed | **Pear VC — Pear Fellows** | pe-vc | 88 | **EXPIRED 08-09 UNSUBMITTED** · revisit 2027-06-15 |
| ⛔ closed | **OpenAI — Undergraduate Campus Leads** | founder-edge | 74* | **EXPIRED 08-10 UNVERIFIED** · revisit 2027-06-01 |
| ☠ killed | Susa Ventures — Susa Venture Fellows | pe-vc | 32 | SF in-person, structural |
| ☠ killed | Whitney Museum — AI Product Engineering | ai | 12 | 2nd-years excluded |
| ☠ killed | Jane Street — FOCUS | s-and-t | 10 | first-year only |
| ☠ killed | Battery Ventures — Fellowship | pe-vc | 0 | unverifiable, 3 passes |
| ☠ killed | Bessemer — Fellowship Program | pe-vc | 0 | paused by firm |

\* provisional — an unverified role cannot enter the apply queue regardless of score. **The two
browser-check entries carry NO score at all**, deliberately.

### By lane

| Lane | Tracked | Open | Note |
|---|---|---|---|
| `s-and-t` | 15 | **2** | **The pass's work concentrated here, because it is the one genuinely live window.** ⭐ **The referral finding lives here** — `dirk-willer.md` at Citigroup Global Markets against the boarded Citi Early ID. ⭐ **Citi's record was INCOMPLETE**: the board carried one application window; Citi publishes **two cohorts** — *"March (applications open in February), December (applications open in November)"* — so a second calendar entry at **~2027-02-01** was missing. **Reading the rest of Citi's page surfaced five sibling programmes; exactly one was boardable** (Spring Insight, 54, London) and four were recorded as structurally out. JPMorganChase re-verified and its *"including, without limitation"* language resolved as **not** affinity-gated. Two Sigma rendered and re-confirmed *"first-and second-year undergraduates"* — **and still publishes no notification mechanism at all.** **Goldman (403 ×3) and Morgan Stanley (ECONNRESET ×3) have now failed every agent-side route this board has; both are escalated to Kenneth-browser checks on 09-01 rather than a fourth silent retry.** Optiver and HRT re-verified live and unchanged |
| `pe-vc` | 12 | **2** | ⭐ **Both stale-cycle traps live here.** NEA published a prior-cycle Friday deadline and a prior-cycle Airtable form; Thrive states *"Application is closed"* over a Dec 1 **2025** date. **Neither `estimated` date was upgraded and neither prior-cycle apply link was recorded** — the DRF failure was exactly this shape. DRF re-verified live, deadline unchanged, **apply URL re-checked and confirmed the 08-17 fix held.** HOF re-verified live; URL corrected to the application form. **Contrary flagged honestly: it has never cleared the five-field gate on a real programme page and sits at 80 on a blog URL — demote to `unverified` if the next pass can't retrieve one.** **No sourcing run — deliberate deferral to the spring sweep** |
| `ai` | 9 | **4** | ⭐ **Palantir Year RENDERED after last pass's 403**, and its eligibility is now re-quoted first-party rather than carried forward: *"open to freshmen and sophomores, as well as juniors and seniors in college."* **This vindicates the hold-don't-demote rule** — it was held at 71 on 08-17 and holding was right. Quadrillion, Junior and Auctor all re-verified live and unchanged; **all four apply URLs corrected to the application path.** Auctor is **seasonless for a third consecutive pass** — the September demotion stands. **No sourcing run — the Summer-2027 wave is a mid-September re-run, not a weekly one** |
| `founder-edge` | 7 | 1 | Emergent Ventures re-verified live — **every form field unchanged**, including the two budget fields that are Kenneth's own blocker — and a new first-party detail captured: *"Responses are typically sent within a week."* Z Fellows re-verified live, **apply URL recorded where the file had none**, decision loop stays closed. ⭐ **Future Founders: eligibility retrieved verbatim for the first time and it is CLEANER than recorded** — *"open to ANY young entrepreneur (18-30) who is a founder and equity holder"* + *"School enrollment is not a factor"* — **and its waitlist URL was a navigation instruction, now a direct link. It opens in ~8 days.** The **63 was NOT raised**: what caps it is Chicago retreats and a fixed Tuesday 4pm CT slot, and clean eligibility does not make Chicago closer. **No broad sweep — one ran 7 days ago for zero boardable results; the lane is between cohorts, and re-sweeping it weekly is the waste this board warns about** |
| `corp-dev` | 2 | 0 | **Correctly NOT swept — on a September re-run since 08-08** |
| `sales` | 1 | 0 | **Correctly NOT swept — monthly check, next due ~09-07** |
| `fit-other` | 1 | 0 | Amex only. **Deliberately not re-attempted** — four routes exhausted, Kenneth-only |

## What this pass actually changed

| Before (2026-08-17 / 08-22) | After (2026-08-24) |
|---|---|
| CRM: "zero hits, 101 files" treated as durable | **⭐ 121 files. `dirk-willer.md` (MD, Citigroup Global Markets) matches boarded Citi Early ID. First real referral path in ten passes** |
| Re-verification meant: deadline + apply URL | **Same, applied to every open role — and it found SIX more wrong apply URLs plus TWO stale-cycle deadlines** |
| Citi Early ID: one window (November) | **⭐ TWO cohorts — November AND February. A calendar entry was missing** |
| Palantir Year: 403, held on faith | **⭐ Rendered. Eligibility re-quoted first-party. The hold-don't-demote rule paid off** |
| NEA / Thrive dates assumed current | **⭐ Both pages are prior-cycle. Weekday arithmetic pinned NEA's to 2025. Neither `estimated` upgraded; neither prior-cycle apply link recorded** |
| HRT signup: "~2 min, no CV" | **⚠ FALSE for the route that works. Linked path 404s; the working Talent Community form asks for a resume. Corrected in the packet AND the queue** |
| `last_pass: 2026-08-22` over an 08-17 body | **Reconciled. 08-22 was a single-role Morgan Stanley check, not a pass. `last_pass` moves only when the body moves** |
| Board 45 roles / 9 open / queue 2 | **46 roles / 9 open / queue 2 (held, not re-cut)** |

## Open threads

1. **⚠ THE SCHEDULER STILL CRASHES.** `JARVIS-Agent-Hunter` fires daily but exits `0xC0000142`
   (DLL-init cluster crash — memory `project_overnight_loops_wake_fix.md`). **P0 and NOT hunter's
   fix — it is infrastructure.** The 08-22 header-only pass is consistent with this.
2. **The CV is still an un-hydrated iCloud stub. Open since 2026-07-13 — 42 days.** All packets
   are built from `compass.md` + `memory.md` and the profile table. **Nothing invented to fill
   it.** **It now blocks a five-minute signup (HRT), not just full applications.**
3. **No public portfolio or repo link.** The `ai` lane's literal screen — both Melius
   requisitions state it verbatim — and the cause of the 08-17 demotion.
4. **The investment pick.** One named company unblocks DRF permanently. It was also Pear's
   blocker, and Pear is gone.
5. **Two browser checks, restated ONCE with numbers:** Palantir Path (**09-15, 22 days** — the
   ATS workaround is exhausted, so this needs Kenneth's browser or it dies), Citadel Launch
   (**10-01, 38 days**). **No headless browser driven at either.**
6. **⭐ TWO MORE now need Kenneth's browser:** Goldman ELS (**403 ×3, never once rendered**) and
   Morgan Stanley (**ECONNRESET ×3**), both due **09-01 — 8 days.** A fourth silent agent retry
   would be waste.
7. **The fall calendar is NINE programmes on one clock and should run as one job:**
   Future Founders (**~09-01, opens in ~8 days**) · Goldman ELS / Morgan Stanley browser checks
   (09-01) · NEA (09-15) · Palantir Path browser check (09-15) · Two Sigma / Thrive / Standard
   Chartered / Virtu / Kleiner Perkins (10-01) · **Citi Spring Insight (10-15)** ·
   JPMorganChase (10-15) · Citi Early ID (11-01) · **Citi Early ID March cohort (~2027-02-01).**
8. **Three programmes expire with his sophomore year and never return:** Two Sigma New Seekers
   Summit, HRT Inside HRT, JPMorganChase Fellowship. **KKR Scholars has ALREADY been missed.**
   Two Sigma is sharpest — **re-confirmed today that it publishes no notification mechanism at
   all**, so the 10-01 manual check is the only safety net.
9. **Extro is 23+ drafts deep unsent — ONE ask named, none drafted.** `dirk-willer.md` for Citi
   Early ID, gated on his own `blocked_by: kenneth-confirmation` flag.
10. **"Loki" / "Unlocked" / "Haiku"** — still unresolved from 2026-07-13. One word each.

## Checked this pass and NOT entered — recorded so no future pass re-sources them

**One net-new role entered** (Citi Spring Insight, `watch`, 54). Sourcing was confined to the
**sophomore early-insight wave**, because `corp-dev` (September), `sales` (~09-07), `pe-vc`
(spring), `ai` Summer-2027 (mid-September), `founder-edge` (swept 7 days ago for zero) and
`fit-other`/Amex (Kenneth-only) are all on deliberate deferrals. **Re-sweeping a deferred lane
burns the pass.**

**New this pass — first-party, and NOT boarded:**

- **⭐ Citi's four other pre-internship programmes, all read first-party off the same page as
  Early ID, all structurally out.** Recorded verbatim so they are never re-sourced:
  - **Freshman Discovery** — *"All first-year students…"* He enters year two. **Not his.**
  - **D1 Athlete Development Program** — *"NCAA Division I students participating in a D1
    collegiate sports team…"* **A new gate type for this board: athletic-status-gated.** Not his.
  - **Citi Insight Program hosted by the Social Mobility Network** — London hybrid, affinity.
  - **Citi Insight Program hosted by the Black Heritage Network** — London on-site, affinity.
- **Bank of America — 2027 sophomore programmes: FIRST-PARTY NEGATIVE.** The campus-experience
  page names **no** sophomore programme and describes internships as **"for penultimate-year
  students."** An aggregator claims the 2027 sophomore cycle opens **2026-09-01** — that is now a
  **second** aggregator data point and it is still **not boarded**. **Re-check BofA in September.**
- **HRT `/hrt-job/inside-hrt` — 404 on direct retrieval.** Held as a fetch artifact, not a
  negative; the parent page still lists the programme. A **working** first-party alternative was
  found and recorded (Campus Talent Community).

*(Everything below is carried forward from prior passes and remains binding.)*

**Class-year blocked (prop shops / market makers):** IMC S2027 · CTC S2027 · **Optiver Trading
Automation & SWE S2027** · Virtu 2027 SWE (*"Rising juniors"*) · HRT Algo Dev & SWE S2027 ·
HRT Explore HRT · Akuna S2027 · PEAK6 Trading Bootcamp · Jump / Tower / XTX / Old Mission /
Belvedere / Wolverine / Transmarket / Group One.

**Class-year blocked (banks):** BofA Global Markets S&T Rotational SA 2027 + GCM + GIB ·
**bp Supply, Trading & Shipping "Sophomore Experience"** (Dec 2027–June 2028) · Palantir FDSE
Internship · Sierra Agent Development · **New York Life 2027 Technology, Data, AI & Ventures**.

**Affinity-gated:** Jefferies J-NOBLE / J-VETS / J-WIN · JPMorgan Advancing Black Pathways
Fellowship – Markets Track · Black Venture Capital Consortium · Girls Who Invest · HRT Women in
Trading & Technology · Moelis Young Leaders · **Citi Social Mobility / Black Heritage Insight**.
*(Note: JPMorganChase **Fellowship Program** is NOT on this list — see the "including, without
limitation" ruling above.)*

**School-restricted:** Wharton Undergraduate Venture Fellows · Georgetown Venture Fellows ·
USM Venture Fellowship · Columbia Venture Fellows · Clemens Angel Analyst Fellowship ·
YZi Labs Atlas Scout · Vanderbilt Summer Venture Immersion.

**Geography kills:** Truveta (Seattle) · Crest Operations (Pineville LA) · Xsolla (KL/LA) ·
Detroit Venture Partners (**check back December 2026 for Summer 2027**) · Primordial Ventures
(Durham NC) · NationGraph (Toronto) · HOF Capital VC Analyst (full-time SF).

**Structurally past or permanently missed:** **KKR Scholars (*"rising sophomores"*) — the 2026
edition WAS his and has run. Permanently past.** · Impact Labs · LinkedIn First Play (**track
Sept–Nov 2026**) · Harlem Capital Fall 2026 · PledgeLA · True Ventures Fellowship · BlackRock
Founders Scholarship · .406 Student Fellows · Vencapital · Alumni Ventures ·
**Citi Freshman Discovery** (first-year only) · **Citi D1 Athlete Development** (D1 athletes).

**Dormant / discontinued (first-party negative):** Greycroft Fellowship · **D. E. Shaw Nexus /
Discovery / Latitude / Momentum — treat the suite as discontinued** · Google Student Ambassador ·
NVIDIA Ignite (no open requisition; track ~Oct 2026).

**Failed the first-party gate — perks-only or unreadable:** SIG Discovery Programs (**retry Sept
2026**) · Cursor/Anysphere Campus Leads · GitHub Campus Experts · Replit Campus Leaders · AWS
Student Builder Group Leader · Databricks Student Fellows · ElevenLabs / Mistral Ambassadors ·
**Handshake AI Fellowship** (scored 69, deliberately not boarded — a gig marketplace, not a
role) · Figma / Canva / Perplexity / Notion campus programmes (**standing — stop sweeping**).

**AI lane, no class-year hit in the body (≈90 boards grepped first-party via ATS JSON):**
Deepgram · Georgian · CTGT · Rilla · Rollstack · Bestow · Branch · Centerfield · Ellipsis Labs ·
OpusClip · Phonic · Prior Labs · Rho · Skydio · Base Power · Browserbase · Circleback · Etched ·
Snowflake · Eight Sleep · Harvey · Suno · Figma · Faire · Appian · Samaya AI · Together AI ·
QuEra · MatX · Field AI · Pivotal · Kalshi · Firework · and the standing YOE-floor list.

**Carried from prior passes, still not to be re-sourced:** Neo Scholars · Campus Founders Fund
Scout · Lightspeed Scout · Soma Fellows · Anthropic Claude Campus Ambassador · Super.com Corp
Strategy · Mercor · ACLU Fall 2026 · Doji · a16z · Sequoia / Craft / BCV scouts · **Sequoia OSS
Fellowship** (open-source history gate) · Insight Partners · On Deck · Founders Inc · Included VC ·
South Park Commons · Fusion Fund · Comma Capital · Hesperian · Rough Draft Ventures ·
**NYCEDC Founder Fellowship** · **BES / ASPA Founders' Fellows** · **RBC Insights** (404, October
target) · **Evercore Young Leaders / Lazard-SEO** (December target) · every Summer 2026 corp-dev
req.

## Method notes — reusable

- **⭐ NEW — A CRM GREP IS ONLY AS GOOD AS ITS DATE.** Nine passes cited "zero hits" against a
  directory that grew 90 → 101 → 121. **A zero-hit result expires.** Re-grep the live directory
  every pass; never carry forward a prior pass's zero as a fact.
- **⭐ NEW — WEEKDAY ARITHMETIC IS A CHEAP, DECISIVE STALENESS TEST.** *"Friday, November 7"* is
  only a Friday in 2025. A weekday attached to a month/day pins the year, and it caught NEA's
  prior-cycle page in one step. Run it on every dated deadline that names a day.
- **⭐ NEW — A PRIOR-CYCLE APPLY LINK IS MORE DANGEROUS THAN NO LINK.** NEA published a live-looking
  Airtable form belonging to a closed cohort. **That is the DRF failure shape exactly.** File it
  as a lead, never as `apply_url`, and re-read the link off the first-party page when the cycle
  reopens.
- **⭐ NEW — "including, without limitation" is an INCLUSION emphasis, not an affinity GATE.**
  JPMorganChase Fellowship is a sophomore programme, not a diversity programme. Read the whole
  clause before routing something to the affinity-killed list.
- **⭐ NEW — A NAVIGATION INSTRUCTION IS NOT AN APPLY URL.** "Go to the site and find the button"
  hid two defects at once (HRT's link 404s; Future Founders' form has a direct URL). The
  08-17 rule must be read as: *record a URL, then re-read that URL.*
- **⭐ NEW — WHEN A PACKET'S TIME ESTIMATE IS FALSIFIED, CORRECT IT LOUDLY.** "~2 min, no CV" was
  wrong for five passes. A queue that flatters its own items is worse than a slow one.
- **⭐ NEW — `last_pass` MOVES ONLY WHEN THE BODY MOVES.** A header advertising a pass that did
  not happen makes a 7-day-old board look 2 days old.
- **⭐ NEW — WHEN AN EMPLOYER RUNS SEVERAL PROGRAMMES, READ THEM ALL** *(strengthened from the
  Melius two-requisition rule)*. Citi's page carried a second cohort window for a role already
  boarded, plus four sibling programmes. **The gap was in a role this board thought it had
  finished.**
- **A first-party negative satisfies the gate**; a 403, a 404, an ECONNRESET or a client-rendered
  shell does not. **Applied six times today** — Goldman (403), Morgan Stanley (ECONNRESET),
  Palantir Path (shell), Citadel (403), HRT `/hrt-job/` (404), Citi `/early-id` (loading shell) —
  all held, none demoted. **And it paid off directly: Palantir Year, held through a 403 on 08-17,
  rendered clean today.**
- **When a manual route has failed on every attempt, escalate it instead of retrying silently.**
  Goldman ×3 and Morgan Stanley ×3 are now Kenneth-browser checks.
- **A stale prior-cycle page is bad for deadlines and the best available source on what the
  commitment actually is.**
- **Hunt for the notification signup on every calendar item.** Pear and OpenAI died to windows
  closing unwatched. **Two Sigma has none — that is the finding, not an omission.**
- **A manual check needs a drop-dead date, not a louder banner.**
- **Don't score an unverified role.**
- **Don't record a URL you guessed.** A 404 against a path this board invented is not evidence
  (applied to Contrary today).
- **Sweep calendars must match each lane's cycle.** `ai` Summer 2027 opens **Sept–Nov 2026**;
  `pe-vc` fellowships need a **spring** sweep; sophomore bank programmes open **Sept 2026 – Mar
  2027**. **Not sweeping a deliberately deferred lane is correct behaviour, not a gap.**
- **A role gated on an unmade personal decision is not a live queue item** — Optiver, Z Fellows,
  Palantir Year. **And hunter does not ask twice.**
- **Two roles blocked on the SAME missing artifact should not hold two slots.**

## Referral paths — the finding, and the standing bars

**One ask named, zero drafted.** Extro is **23+ drafts deep unsent**. All **121** files in
`areas/network/contacts/` were re-grepped this pass against every board employer.

- **⭐ Citi Early Identification → `areas/network/contacts/dirk-willer.md`** — MD, Global Head of
  Macro Strategy and Asset Allocation, **Citigroup Global Markets Inc.** **This is now the single
  best referral ask on the board**, superseding the queued Citadel ask. Gated on his own
  `blocked_by: kenneth-confirmation` flag. **Handed to extro; hunter drafted nothing.**
- **Citi → `dana-peterson.md` is NOT the ask.** Ex-Citi, now The Conference Board,
  `blocked_by: yelena-shulyatyeva.md`. Alumni adjacency, weaker.
- **Dorm Room Fund → nothing.** `aaron-price.md` cold/low/`blocked_by: anthony-russo.md`;
  `sari-azout.md` `blocked_by: alt-ego-lane-throughput`.
- **Quadrillion / HRT / Optiver → `david-silber.md` (Citadel Securities) is an employer-class
  adjacency, NOT a referral path.** Recorded across six role files. **And it must NOT be
  stretched to cover Citi** — different firm, and Citi now has a real path anyway.
- **Two Sigma → `abe-ejilemele.md` is NOT a referral path.** `status: cold`, `how_met: cold`,
  `planned_first_touch: 2026-10-20` — a cold target **extro already owns on a schedule extro
  already set.** Hunter must not reach around extro.
- **Citadel Launch → `david-silber.md`** — still queued, still unspent, now second in line.
- **Two Sigma's campus mailbox (`m&tcampus@twosigma.com`) — recorded and NOT acted on.**
- **Morgan Stanley → `cheryl-glory.md`** — alum, not a recruiter, unresolved `pirate_overlap`.

## Rules that govern this area

- **Nothing is ever submitted by an agent.** Hunter builds complete packets; Kenneth clicks
  submit. An application is a claim made under his name.
- **No portal automation, no account creation, no headless browser against a careers site, no
  LinkedIn automation** (`CLAUDE.md` §6). **Held again today on Citadel, Palantir, Goldman and
  Morgan Stanley — four sites that failed, and none was escalated to a browser.**
- **Five-field gate** — employer · verbatim title · stated eligibility · stated dates ·
  retrieved first-party URL. Aggregators are leads, never sources. **Plus: the apply URL is
  re-read against the first-party page every pass.**
- **Fewer, better.** Queue capped at 5 — **at 2 today, held rather than re-cut.**
- **Killed stays killed**, and **closed stays closed with a revisit date.**
- **No inflation in a packet.** Rising sophomore, never a metric he didn't produce.
- **Not a task manager.** Hunter records the clock. It does not nag.

## Recent context

- **2026-08-27 — P0 CORRECTNESS DEFECT: every packet claims a job Kenneth no longer holds.** **Acquisition Network ended MARCH 2026** (confirmed by Kenneth). The board has been writing packets for five months on the premise that he currently sits in that seat. **9 files carry present-tense claims** — `apply-queue.md` plus `dorm-room-fund-investment-partner`, `emergent-ventures`, `hof-capital-vc-investment-intern`, `hudson-river-trading-inside-hrt`, `junior-swe-intern-fall-2026`, `optiver-quantitative-intern-s2027`, `pear-vc-fellows`, `quadrillion-labs-swe-intern-s2027`. **This is worse than a stale deadline: these are paste-ready blocks in Kenneth's own voice** — *"Sophomore at Seton Hall who sources M&A deals professionally"*, *"At Acquisition Network I source M&A targets across sectors"*, *"I source M&A deals at Acquisition Network"* — that he pastes into an application under his name. A wrong deadline costs a cycle; **a present-tense claim about a role that ended five months ago is a misrepresentation in a submitted application.** ⚠ **Two fit scores rest on the same false premise and must be re-derived, not just reworded:** `dorm-room-fund-investment-partner.md:34` (*"the job Kenneth already holds at Acquisition Network"*) and `hof-capital-vc-investment-intern.md:40` (*"already does at Acquisition Network"*). **The queue's live DRF packet was corrected in place today; the 8 role files were NOT** — they are hunter's to sweep on the next pass, and the sweep is a tense change plus a score re-derivation, not a find-and-replace. **New standing rule: an end date is a verifiable field like any other. A role recorded as `Present` decays the same way an apply URL does — re-confirm it with Kenneth, not with the resume that asserted it.** Root cause: the profile table this board builds packets from inherited `Oct 2025 – Present` from `Lionel, Kenneth Resume.docx`, and nothing ever re-asked.
- **2026-08-27 — NOT A PASS. P1 CLOSED: the CV exists.** The board's longest-standing blocker — `Kenneth Lionel CV FINAL.pdf` as an un-hydrated iCloud stub, flagged in every brief since 2026-07-13 (**45 days**) and escalated to P1 on 08-24 when it began blocking a five-minute signup — is **resolved.** Four one-page resumes were built from `Lionel, Kenneth Resume.docx` and verified at 1 page each (Word `ComputeStatistics`), .docx + .pdf, in `Downloads/resume-2026-08/`: **MASTER**, **MARKETS S&T**, **IB M&A**, **AI FOUNDER**. **ROLE-SPEC's `No CV fabrication` rule is satisfied by construction** — every number traces to a repo file: 860 Auctus deals / 169 contacted / 1 won (`areas/auctus/lambo/deals.json`), 964 WOW leads + 963 outreach packets (`areas/internships/wow-brand/`), and the 150+/70+ Acquisition Network figures carried verbatim from Kenneth's own prior resume. **Three gaps in the prior resume were closed:** WOW Brand was absent entirely, Alt. Ego sat under Projects rather than as a founded company, and the Forage programs + Spanish were missing. **One fact was corrected on Kenneth's instruction, which makes `memory.md` wrong rather than the resume:** Tamil is **fluent** (memory.md records "Tamil conversational") and Spanish is **elementary** (memory.md records "Spanish fluent"). ⚠ **Packets that instruct "reconcile against the CV" should now be re-read against these files, and the DRF packet's `What's missing` list drops from 4 items to 3.** **Deadline re-verification ran first-party on the two most urgent:** DRF **HELD** — `join.dormroomfund.com` re-quoted verbatim (*"11:59PM ET on 9/17"* for NY, apply link `appqmPpADYnxsdX19/shrqSqeIWppZTobUN` unchanged, status *"Application Opens (Rolling)—Now!"*) — **21 DAYS**; HOF Capital (80) **HELD live**, builder gate re-quoted (*"Experience building software applications/infrastructure and/or AI/ML models"*), **no class-year requirement**. ⚠ **The HOF *apply* form returned "Your application has been submitted" to an agent-side fetch — treated as a client-rendered shell artifact per this board's own hold-don't-demote rule, NOT as evidence Kenneth applied. It needs his browser to confirm state before he fills it.** P1 is now the DRF investment pick and the portfolio link. **0 submitted.**
- **2026-08-24 — TENTH PASS: the CRM grep was stale and the board's first real referral path was sitting in it.** **Board 45 → 46 (9 open / 27 watch / 5 killed / 3 unverified / 2 closed), queue HELD at 2, 1 net-new role, 0 new packets, 1 packet materially corrected, 0 submitted.** **Headline: `areas/network/contacts/dirk-willer.md` — MD and Global Head of Macro Strategy at Citigroup Global Markets Inc. — matches the boarded, sophomore-gated Citi Early Identification (79).** Nine passes reported "zero hits" against a CRM that has grown 90 → 101 → **121** files; Willer was sourced 2026-08-02 and the zero-hit result went stale underneath. **New rule: a CRM grep is only as good as its date.** Handed to extro as **one** ask, undrafted, gated on his own `blocked_by: kenneth-confirmation` flag. **Re-verification ran before all sourcing and produced more than the sourcing did.** **Six apply URLs were pointing at job-description pages instead of application forms** (Quadrillion, HOF, Junior, Auctor, Palantir Year, Future Founders) — all corrected, and the severity stated honestly as one-click-short rather than the into-a-void DRF failure. **DRF re-verified: deadline unchanged and re-quoted verbatim (11:59PM ET 9/17, 24 DAYS), and the 08-17 apply-URL fix HELD.** ⭐ **Two stale-cycle traps caught: NEA publishes "Friday, November 7" — a Friday only in 2025, a Saturday in 2026 — plus a prior-cycle Airtable form that was deliberately NOT recorded as `apply_url`; and Thrive states "Application is closed" over a Dec 1 2025 date. Neither `estimated` date was upgraded.** **New method note: weekday arithmetic pins the year and is a decisive staleness test.** ⭐ **Citi's record was incomplete — it runs TWO Early ID cohorts ("March (applications open in February), December (applications open in November)"), so a ~2027-02-01 calendar entry was missing; reading the rest of Citi's page surfaced five sibling programmes of which exactly one was boardable (Spring Insight, 54, watch — eligibility clean at "second year of a four-year undergraduate course" but LONDON on-site mid-semester) and four were recorded as structurally out, including a new gate type: D1-athlete-gated.** ⭐ **Palantir Year RENDERED after 08-17's 403, eligibility re-quoted first-party ("open to freshmen and sophomores") — the hold-don't-demote rule paid off directly.** ⚠ **The HRT signup's "~2 min, no CV" claim was FALSIFIED: its linked path 404s and the working Campus Talent Community route asks for a resume — corrected in the packet and the queue rather than left flattering.** **JPMorganChase's "including, without limitation" language resolved as NOT affinity-gated.** **Goldman (403 ×3) and Morgan Stanley (ECONNRESET ×3) have now failed every agent-side route and are escalated to Kenneth-browser checks on 09-01 (8 days) rather than a fourth silent retry — joining Palantir Path (09-15, 22 days) and Citadel (10-01, 38 days).** **Frontmatter reconciled: `last_pass: 2026-08-22` sat over an 08-17 body; git shows 08-22 touched only that header and one Morgan Stanley log line, so it was a single-role check, not a pass.** **Queue held at 2 and NOT re-cut — the 08-17 cut is one week old and never got a fair test because 08-22 never rewrote the queue; no fifth intervention was invented and the banner was not made louder.** **P0 remains the `0xC0000142` scheduler crash — infrastructure, not hunter.** P1: the CV (**42 days**, and it now blocks a five-minute signup). P2: the portfolio link, the DRF investment pick.
- **2026-08-22 — NOT A PASS. Single-role re-verification only.** Morgan Stanley re-checked (CAPTCHA on the ATS, ECONNRESET on the marketing path — both non-evidence, held at 74). **`last_pass`/`next_pass` were advanced in this file's frontmatter without the body being rewritten and without `apply-queue.md` being touched**, which made a 7-day-old board read as 2 days old. Recorded as the reason for the new rule that `last_pass` moves only when the body moves.
- **2026-08-17 — NINTH PASS: re-verification caught a WRONG APPLY URL, and two net-new roles entered.** Board 43 → 45, queue CUT 3 → 2, 0 new packets, 0 submitted. **Dorm Room Fund's application link had changed and this board carried the old one for five passes** — `appCfqw6GzgU4uyqg/shrJDjG8KU6jHuwte` → `appqmPpADYnxsdX19/shrqSqeIWppZTobUN`, a different Airtable base, not a redirect. **A wrong deadline is a visible failure; a wrong apply URL is an invisible one.** **New standing rule: re-verify the apply URL, not just the date.** Net-new: Citi Early Identification (79, watch) and Melius Fall/Winter 2026 (59, watch); Melius Spring/Summer 2027 demoted 72 → 67 on a CS degree gate + public-artifact gate. Palantir Path's ATS workaround exhausted. Queue cut labelled LOW confidence.
- **2026-08-16 — EIGHTH PASS (re-verification only): gate was STALE (4 days), task fires but crashes.** Root cause: `JARVIS-Agent-Hunter` exits `0xC0000142` before writing state.
- **2026-08-12 — Seventh pass. A deadline MOVED and the queue was CUT rather than filled.** DRF 09/11 → 09/17. Queue 5 → 3. Three downward corrections (Future Founders 79 → 63, Scale AI 74 → 58, Junior's CS degree gate).
- **2026-08-11 — Sixth pass. A missed pass cost two roles.** Pear VC (88) and OpenAI Campus Leads (74) both closed unsubmitted. Board 34 → 43. New rule: an **absent** class gate is not an **open** one.
- **2026-08-09 — Fifth pass. Board 27 → 34.** Top find Quadrillion Labs (91). First logistics kill (Susa 72 → 32).
- **2026-08-08 — Fourth pass. Board 21 → 27.** Auctor found (74). `corp-dev` swept for a structural zero.
- **2026-08-07 — Third pass. Board 17 → 21.** Top find Dorm Room Fund (89). Killed Battery Ventures on unverifiability — a new kill *type*.
- **2026-08-05 — Second pass. Board 8 → 17. All six lanes covered.** Corrected the Jane Street read — `Bridge` takes second-years.
- **2026-08-01 — Board stood up. 8 roles.** Caught a live 8-day deadline (Pear, 88) nothing was watching. Closed the class-year question (2029).
