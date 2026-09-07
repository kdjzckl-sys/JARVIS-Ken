---
area: career
owner: hunter
last_pass: 2026-09-07
last_verified: 2026-09-07
next_pass: 2026-09-08
board_status: live
roles_total: 87
queue_live: 5
---

# Career — opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

# ⛔ THE FINDING: THREE ROLES SCORING 84–86, WITH DEADLINES INSIDE 21 DAYS, WERE ON THIS BOARD AND NOT ON THE ACTION PAGE

**Sourced. Verified. Scored. Packeted. And then left off `apply-queue.md` entirely.**

| Role | Score | Closes | Days | Was it on the queue? |
|---|---|---|---|---|
| **JPMorganChase** — Career.edYOU Academy | 84 | 2026-09-18 *(estimated)* | **11** | **No** |
| **Churchill Asset Mgmt** (Nuveen/TIAA) — Portfolio Analytics | 84 | 2026-09-23 | **16** | **No** |
| **Federal Reserve Bank of New York** — Sophomore Career Exploration | 86 | 2026-09-28 | **21** | **No** |

Meanwhile the queue's #4 and #5 were **Point72 (24 days)** and **Blackstone (32 days)** — both
closing *later* than all three — on a page whose own header says *"ordered by close date."*

**All three role files were written at the very end of yesterday's pass, after the queue had
already been saved.** Nothing was hidden and nothing was wrong in the role files. The queue was
simply assembled by hand from what the pass remembered writing, and it finished before the
sourcing did.

> ### This is a worse failure mode than missing a source, and it should be weighted that way.
> A posting never found costs nothing visible. **A posting found, verified, scored 86 and then left
> off the one page Kenneth reads is work already paid for and thrown away — and the page still
> renders as complete.** Eleven passes of deadline-discipline do not help if the action file is
> assembled from memory.
>
> **The fix is mechanical, not a resolution to try harder.** The queue must be rebuilt from a query
> over the role files — `status: open` AND dated `closes:` AND `score >= 70`, sorted by `closes` —
> rather than hand-assembled. **That query is five lines, it is what caught this today, and it
> should run inside `bin/career/sweep.py` every morning so the sweep reports "queue disagrees with
> the board" as a FAIL alongside URL drift.** That is the highest-leverage change available to
> this lane and it is Class C, $0.

---

# ⏰ THE NEAREST DEADLINE ON THE BOARD IS TONIGHT, AND IT WAS UNTRACKED UNTIL TODAY

**Deutsche Bank Early Careers Recruitment Info Session — registration closes 2026-09-07,
11:59pm EST.** Verbatim from DB's own feed: *"Registration Deadline: 11:59pm EST, September 7th,
2026."*

**Yesterday's queue carried this exact registration URL** in the Deutsche Bank packet's link
table, labelled only with its *session* date (2026-09-08). **Its own deadline was never recorded.**

> **A link inside a packet, without its own deadline attached, is an untracked deadline.** It now
> has its own role file (`roles/deutsche-bank-early-careers-info-session.md`, score 74) because it
> is a separate programme from the Corporate Bank Insight Series, with separate eligibility and a
> separate cadence.

**And the part that stops this being a crisis:** the identical session **repeats 2026-10-08,
2026-11-10 and 2026-12-10**, each closing the evening before. **Missing tonight costs a month, not
a cycle.** Both halves are stated because manufactured urgency is as expensive as a missed date.

---

# ✅ RE-VERIFICATION CAME FIRST, AND IT CLEARED BOTH SWEEP FAILURES

**All five live apply URLs return HTTP 200. No deadline moved.**

| Re-verified | Result |
|---|---|
| **Evercore 2028 SA** (opens 09-08) | **Requisition NOT yet posted — checked today.** Evercore's portal carries one live item and it is not that. **Consistent with the stated 09-08 open date, i.e. tomorrow.** No packet written against a requisition that does not exist. |
| **Deutsche Bank** — sweep said `REFUSED_SSRF` | **False alarm.** All three registration URLs return **HTTP 200**. The checker refuses to follow plain `http://`, which these are, and logged its own refusal as a failure. |
| **Future Founders** — sweep said `403` | **False alarm** (les-00003 held, second pass running). Renders fine on retry. **Its content is the real finding** — see below. |
| **Anthropic** — closes 09-12 | **Live. 5 days.** Typeform 200, form record reports no close screen. |
| **Blackstone** | **Unchanged, 32 days.** *"11:59PM EST on Friday, October 9, 2026"* — and Oct 9 2026 **is** a Friday. |
| **Dorm Room Fund** | **Unchanged, 10 days.** *"Applications close 09/17 for ... NY & Midwest"*. **His chapter is 09/17; the 10/1 date belongs to SF & West Coast and is not his.** |
| **Churchill** | **Unchanged, 16 days.** `endDate: 2026-09-23` as a structured field *and* in the body. |
| **NY Fed** | **Unchanged, 21 days.** *"The application deadline is September 28th, 2026 (11:59 PM EST)"*. |

## 🩺 A summarizer tried to kill the highest-edge-fit item on the board

Asked to read Anthropic's programme page, a retrieval summarizer reported *"the application
deadline has passed"* and called it *"a historical page from a previous program cycle"* — **in the
same response in which it quoted the programme running "September 2026 to June 2027."**

**The quote was accurate. The inference drawn from it was not.** The form is live and returns 200.
**Had that conclusion been obeyed, the highest-edge-fit role on this board would have been killed
five days before its deadline.** This is the exact failure class `ROLE-SPEC` was written around
(the May 2022 → "May 2026" incident). **Trust the retrieved quote; never the summarizer's
inference about it.**

---

# 🧪 BOTH NEW PACKETS WERE BLOCKED BY THE REVIEWER — AND THE DEFECT MOVED

Both went to fresh-context reviewers holding only the posting, the verified profile facts, the
draft and the ATS output. **No score, no rationale.** Both came back blocked; both revised once.

## The pre-queue disclosure audit caught one fabrication before the reviewer did

The standing instruction is to **audit the sentence immediately after every disclosure.** Applied
deliberately for the first time, before shipping:

> Churchill's *"hardest thing you've had to be honest about"* answer disclosed *"my own company
> hasn't closed a client … the number is still zero"* — and then, **in the very next sentence**,
> claimed *"I spent **a year** optimising the part I could automate."*
>
> **`content.py:21` dates Auctus Jan 2026 – Present. It is September 2026. Eight months, not a
> year.** Corrected.

**Four consecutive passes, same structural position. The rule works, and it now runs before the
packet ships rather than after.**

## The defect has a second face nobody was checking: fabrications about the EMPLOYER

**JPMorganChase's packet attributed a quotation to JPMorganChase that JPMorganChase never wrote** —
the claim that participation is *"marked for early consideration."* Participation being tracked is
real; the early-consideration promise is not on the page. A true statement with a sharper invented
one welded into the same sentence, under the same attribution.

Its provenance box then **refuted itself in two sentences**: *"the registration form could not be
retrieved"* → *"the answer sheet below covers every field a Yello event form asks."* It cannot know
what a form it never saw asks.

> **Every prior instance of this defect inflated Kenneth. These two inflated the employer and the
> process — the side of the page the profile fact-check does not look at.** The disclosure audit
> has to cover claims about the employer too. That is new, and it is the lesson of this pass.

Also fixed on JPMorgan: a **bold day-countdown on a date no first-party page states** (now
`estimated`, no countdown); a line-of-business order that **cited the compass as its authority while
contradicting it** (the compass is *S&T at an investment bank, or S&T in asset management* — so AWM
is second, not IB); and an essay that **never once named JPMorganChase**, applying to a programme
whose stated criterion is *"interested in a career at JPMorganChase."*

## ⚠ Two reviewer findings were FALSE POSITIVES, and the cause was hunter's brief

The Churchill reviewer blocked on *"the evidence gate … and the intent layer … are both written in
Python"* and *"carried self-sourced leads through discovery calls and proposals."* **Both are
supported and checkable on this box:** `content.py`'s "tech" block states the evidence gate and
intent layer verbatim, `bin/intent/score.py` **is** that layer in Python, and *"carried self-sourced
leads through to proposal"* is `content.py:53` **inside the AUCTUS block** — the reviewer assumed it
had been lifted from Primerica.

> **Second consecutive pass with a false positive of this exact shape** (09-06: "routing"). Both
> times the cause is the same: **hunter hands the reviewer a hand-written fact list instead of the
> resume source, and the list is lossy.** The reviewer is reasoning correctly from what it was
> given.
>
> **Fix, on hunter's side: the reviewer brief must carry the actual `content.py` bullet blocks for
> the variant being attached, not a summary of them.** A reviewer finding is evidence, not a
> verdict — but two false positives in two passes is a defect in the brief, not bad luck.

**The reviewer's other Churchill findings were correct and all applied** — chiefly that the packet
**never said "Class of 2029", the criterion he MEETS**, while leading twice with "sophomore", the
criterion he fails, against a posting reading *"rising Junior or rising Senior (Class of 2028 or
2029)"*. And that the posting's **first listed duty — performance metrics and investment track
records — was addressed zero times**; the packet now concedes outright that he has never built or
audited a track record rather than papering over it.

---

# 🆕 SOURCED THIS PASS — 4 roles, all first-party. One is packet-eligible; three are `watch`.

| Employer | Role, verbatim | Eligibility, verbatim | Closes | Score | Status |
|---|---|---|---|---|---|
| **Deutsche Bank AG** | Deutsche Bank Early Careers Recruitment Info Session | *"Early Careers recruiters focus on the recruitment and development of undergraduate talent for our summer internship programs"* — no class year stated | **TONIGHT 09-07**, then 10-07 / 11-09 / 12-09 | **74** | open |
| **Deutsche Bank AG (UK)** | FIC + IBCM Virtual Spotlight | *"designed for students graduating between 2027 – 2029, but open to all"* | 2026-09-15 | 58 | watch |
| **Stifel Financial Corp.** | Stifel's Sophomore Explorers Program | ⚠ 2024 edition only: *"December 2025 and May 2026 graduate candidates may apply"* | none current | 52 | watch |
| **Evercore Group L.L.C.** | Evercore 2027 Summer Internship Wealth Management Panel | `stated: none` — *"for prospective 2027 Interns"* | 2026-09-17 | 45 | watch |

**The FIC Spotlight is the closest thing to Sales & Trading this board has surfaced as a dated,
open, class-year-eligible event** — *"Whether it's in Sales, Trading, Structuring or Financing"* —
**and it is capped at 58 because DB's own feed tags it `region: UK`.** It feeds the UK Spring
Insight / graduate pipeline, not the US Summer 2028 process he needs. **An hour of good information
from the wrong geography is worth recording and not worth a queue slot.**

> ### A date discrepancy inside Deutsche Bank's own copy, resolved by weekday cross-check
> The FIC event body reads *"Date: Tuesday 15 September **2025**"* while the feed's structured
> field says **2026-09-15**. **15 September 2026 is a Tuesday; 15 September 2025 was a Monday.**
> The stated weekday agrees with 2026 and contradicts its own printed year — stale copy from the
> prior cycle. **The same stale-year failure class as the May-2022 incident, this time in an
> employer's own text.** Worth running on every stated date that carries a day name; it also
> confirmed Blackstone (Friday Oct 9) and Evercore (Thursday Sept 17).

---

# 🔭 THE PEER-SET SWEEP — the honest answer is that Evercore is early and almost nobody else is open

The highest-leverage sourcing job this pass was the other firms on the Evercore/DB Summer-2028
clock. **Result: no net-new eligible opening.** Recorded so the set is not re-swept blindly.

| Firm | First-party finding |
|---|---|
| **Stifel** — Sophomore Explorers | **Not open.** Only the **2024** edition is published (*"Application deadline: Tuesday, October 31, 2023"*); its live iCIMS board returns **zero** hits for `sophomore` and `explorer`. Boarded `watch`, `revisit: 2026-10-01` — the historic apply path is **an email, not a portal**, so the action is one message when it opens. |
| **Alvarez & Marsal** | **Open, and not his.** A live campus wave with a hard **September 16, 2026** deadline — but all 12 US summer postings are Summer **2027**, *"Earliest Graduation Date: December 2027 Latest Graduation Date: June 2028."* **Class of 2028.** Zero Summer 2028 postings, no sophomore programme. |
| **Ducera Partners** (campus) · **Solomon Partners** (students & graduates) | Both Greenhouse boards: **"There are no current openings."** |
| **PJT Partners** · **Rothschild & Co** | No live 2028 requisition on either first-party surface. |

Together with the firms cleared on 09-06 — BofA, Jefferies, Wells Fargo, Guggenheim, Piper Sandler,
Mizuho, Lazard, Centerview, Perella Weinberg, William Blair — **the peer set is now largely mapped,
and it says one thing consistently: Evercore's 09-08 date is genuinely early, and the rest of the
boutique wave lands Dec 2026 – Feb 2027.** That is a calendar fact worth more than another
watch-item, and it means **the S&T lane's next real action is Evercore tomorrow, then the NY Fed.**

---

## Board — 87 roles

| Status | Count |
|---|---|
| `open` | **35** |
| `watch` | 40 |
| `killed` | 7 |
| `closed` | 3 |
| `unverified` | 2 |
| **Queue live** | **5** |

`python bin/career/cv_route.py check` → **ok=37 · missing=0 · review=0.**

### By lane

| Lane | Tracked | Open | Note |
|---|---|---|---|
| `s-and-t` | **40** (+6) | **17** | **The lane where today's defect lived.** JPMorganChase (84), Churchill (84) and the NY Fed (86) were all sitting open, dated and unqueued; two are now on the queue and the third is next in line. DB Early Careers (74) sourced and packeted with tonight's deadline. Stifel, the DB UK Spotlights and the Evercore WM panel added as `watch`. **Evercore's requisition is checked and still unposted — tomorrow.** Nomura still `unverified` behind ALTCHA |
| `pe-vc` | 14 | 3 | DRF re-verified — **10 days**, and his chapter's date is 09/17, not the 10/1 that belongs to SF. Still blocked on the one investment pick only he can make. No sourcing run: the peer-set sweep had the priority |
| `ai` | 10 | 4 | Unchanged. Quadrillion held at 91, Auctor (72) and Junior (70) live. No new sourcing — deliberate |
| `founder-edge` | 9 | 3 | **Anthropic (85) re-verified live and survived a summarizer that tried to kill it. 5 days.** Both its blockers are still open and neither is hunter's to close. Cursor (77) still deliberately unpacketed — its own FAQ prefers no concurrent advocacy programme and Anthropic's form asks about exactly that |
| `sales` | 5 | 3 | Unchanged. Simular (78), Revise Robotics (74), NewForm (70) all packeted; NewForm remains the cheapest complete application on the board at ~4 minutes |
| `fit-other` | 5 | 4 | Override-lane items only. No change |
| `corp-dev` | 4 | 1 | **Still empty for him, and still worth saying rather than padding.** Moelis's Discovery Series runs to 11-13; corporate development internships are junior-gated almost without exception |

---

## 🔪 KILLED / CLOSED THIS PASS

**Nothing killed.** Four programmes were checked and found closed, stale or ineligible, and
recorded above rather than given their own files: **Alvarez & Marsal** (class of 2028), **Ducera**,
**Solomon Partners**, **PJT/Rothschild** (nothing live).

**One correction that is not a kill but changes a field:** `future-founders-fellowship.md` carried
`opens: 2026-09-01`. Its own page, retrieved today, says *"Applications for the Fellowship are
currently closed. Join our waitlist to be the first to know when 2027 applications open up in
September 2026."* **It is September 2026 and they are still closed — the page contradicts itself.**
`opens:` is **cleared rather than guessed**, `revisit: 2026-10-01`. Score unchanged at 63, so it
never had a queue slot either way.

**And one schema violation fixed:** `jpmorganchase-career-edyou-academy.md` carried
`date_confidence: stated` while its own provenance box said, in terms, *"what hunter did not verify:
the date."* **Both cannot be true.** JPMorganChase's page states no deadline anywhere. Corrected to
`estimated`.

---

## Open threads

1. **⏰ TONIGHT — the DB Early Careers registration**, 11:59pm EST. Two minutes, zero blockers.
   Repeats monthly if missed.

2. **⭐ TOMORROW — Evercore's 2028 Summer Analyst application opens.** Checked today; not posted
   yet, as expected. **69 days from open to the stated 2026-11-15 close.** This is his flagship
   penultimate seat and the highest-value packet this board will write. `revisit: 2026-09-08`.

3. **A personal (non-SHU) email address.** **Unchanged and still a hard stop on the Anthropic form,
   which now closes in 5 days.** `profile.yml` carries only `lionelke@shu.edu`. Hunter cannot
   create one. **This is the single highest-value thirty seconds available this week.**

4. **One real number from a Hall Street Fund event.** **Unchanged.** The Anthropic application's
   only question that asks for a *result* — *"what was your role, and what was the result?"* — is
   answered without one, because no attendance, headcount or event-count figure exists in this repo
   or on his resume. **Hunter will not invent one.**

5. **The investment pick.** Unchanged, and still the only thing blocking DRF at 10 days. Research
   parked in `areas/career/drf-investment-pick-prep.md`. **No answer written and none will be.**

6. **Make the sweep check the queue against the board.** New today, and it is the concrete fix for
   this pass's finding. `bin/career/sweep.py` should report **"open + dated + score≥70 role absent
   from apply-queue.md"** as a FAIL beside URL drift. Class C, $0, five lines.

7. **Make the sweep treat `REFUSED_SSRF` as inconclusive, not FAIL.** The DB URLs are plain
   `http://` and return 200; the checker's refusal to follow them was logged as a broken link.
   Two of the sweep's two FAILs today were false alarms, which is how a checker gets ignored.

8. **The reviewer brief must carry the resume source, not a summary.** Two false positives in two
   passes, same cause. Hand the reviewer the `content.py` bullet blocks for the variant being
   attached.

9. **Still needs a browser, not another agent retry.** **Nomura** (ALTCHA ×3), **Goldman Sachs**
   (403 ×3), **Morgan Stanley** (ECONNRESET ×3). Standing since 08-24.

10. **⚠ HALF CLOSED — the portfolio link.** `auctussystemsops.com` is live and satisfies NewForm's
    required URL field. **A public code repo is still missing** and remains the weakest point of the
    Quadrillion and HOF packets, where the whole thesis is "I built this."

11. **The transcript and the SAT/ACT score.** Unchanged. Captain-only on Point72; the transcript was
    flagged again on Houlihan Lokey's campus portal. **Ten minutes in PirateNet closes the first
    one permanently.**

12. **The Merck memo is not in this repo.** Unchanged. Several packets offer it and nothing on this
    box can attach it; the Drive connector runs as `astanwa@`, not `lionelke@shu.edu`, so its
    absence here is not evidence of absence.

13. **The scheduled hunter pass still has not run.** Both `JARVIS-Career-Sweep` and
    `JARVIS-Agent-Hunter` remain held by `catchup-shepherd.ps1` while committed memory sits at or
    above `CommitCeiling = 88`. **This pass, like 09-03 and 09-06, was run by hand.** The $0 06:30
    sweep itself did run and its output was read first, as designed.
