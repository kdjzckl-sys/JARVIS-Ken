---
area: career
owner: hunter
last_pass: 2026-09-06
last_verified: 2026-09-06
next_pass: 2026-09-07
board_status: live
roles_total: 81
queue_live: 5
---

# Career — opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

# ⭐ THE FINDING: HIS FLAGSHIP CYCLE OPENED WHILE THIS BOARD SAID IT WAS 18 MONTHS AWAY

**`ROLE-SPEC.md` said the Summer 2028 flagship SA cycle opens "~early–mid 2027." Two employers
contradict it in their own words, both retrieved first-party today.**

> **Evercore Group L.L.C.**, on its own candidate portal:
> *"The 2028 Summer Analyst application will open on **September 8, 2026** and close on
> **November 15, 2026**."*
>
> **Deutsche Bank**, on its own campus events feed:
> *"We are currently seeking current sophomores (**Class of 2029**) for Summer 2028 Internship
> opportunities"* — and, for markets specifically, *"Sophomores (graduating between December 2028
> and July 2029) interested in our 2028 FIC **Sales, Trading and Structuring** summer internship
> program."* Recruiting **October 2026**.

**Summer 2028 is the summer after his junior year — the penultimate seat, the one that converts
to a full-time offer.** It opens in **two days** and closes in **70**.

**Eleven passes of this board have said the S&T lane has nothing actionable until 2027 and that
the work until then is warmth and reps. That advice is retired today.** `ROLE-SPEC.md`'s
class-year table is corrected in place so no future pass reasons from the old date.

**What it changes concretely:** the warm-up window for every markets contact in the CRM —
`abe-ejilemele.md`, `mehmet-kinak.md`, `cheryl-glory.md`, `dirk-willer.md` — is **70 days, not
18 months.** The whole outreach cadence was built on the wrong date.

> **No packet was written for Evercore, deliberately.** The requisition does not exist until
> Tuesday, and writing a packet against an unpublished posting is the aggregator-paraphrase error
> that scored Amex at 66 for 23 days. `roles/evercore-summer-analyst-2028.md`,
> `revisit: 2026-09-08`.

---

# ⛔ WHY THE SWEEP RETURNED net_new=0 ON A DAY WITH FIVE NET-NEW ROLES

**The 06:30 sweep read 25 boards and 5,762 postings and found nothing new. It was not broken.**
Every one of today's five finds is invisible to it **by construction**:

| Find | Why a board sweep can never see it |
|---|---|
| **Deutsche Bank** insight series | DB publishes its sophomore surface as **calendar events**, not job-board postings. Its careers page is client-rendered; the data lives in a feed at `project-ouroboros-p-pub.s3.amazonaws.com/db/feeds/events.xml`. |
| **Anthropic** Claude Builder Club | A **programme page**, not a requisition. No ATS, no board. |
| **Evercore** 2028 SA | The requisition **does not exist yet**. The date was published inside an *event description* on a school-restricted page. |
| **Houlihan Lokey** | On its own **Workday campus tenant**, which `boards.json` does not carry. |
| **Cursor** | A marketing page with an embedded form. |

**The lesson, and it is a coverage gap rather than a bug:** `net_new=0` means *no new postings on
25 job boards*. It does **not** mean nothing opened. **The highest-value roles on this board this
year have all been off-board** — and the sweep's own header says so, which is why the pass is
instructed to search what the sweep cannot see. **Today it paid: five roles, three deadlines
inside seven days, zero of them on a job board.**

---

# ✅ THE FIVE CARRIED SWEEP LINES ARE AT ZERO. THEY HAD BEEN OPEN FOUR STRAIGHT DAYS.

`python bin/career/cv_route.py check` → **ok=33 · missing=0 · review=0.**

| Role | Was | Now | How it was decided |
|---|---|---|---|
| `anthelion-capital` | AI FOUNDER | **FINANCE** | **Measured, not argued.** `ats_check.py` against the retrieved posting: **FINANCE 46.7% vs AI FOUNDER 36.7%.** The 09-03 override claimed AI FOUNDER carried the stack line — while its own note recorded FINANCE ahead on coverage and chose against it anyway. |
| `simular-gtm` | AI FOUNDER | **SALES** | SALES 23.3% > AI FOUNDER 20.0% > MASTER 13.3%. Table and measurement agree. |
| `newform-bd` | AI FOUNDER | **SALES** | SALES 30.0% > AI FOUNDER 26.7% = MASTER 26.7%. |
| `revise-robotics` | AI FOUNDER | **SALES** | Ties at 16.7% across all three, so the `profile.yml` table decides. |
| `fresh-prints` | MASTER | **SALES** | Table. Also demoted `open` → `watch` — see below. |

**Every one of the four resolved divergences went the way the table already said.** The 09-03
pass set them by judgment and the judgment was wrong four times out of four. **That is worth
recording as a bias, not as four separate mistakes: this board over-trusts the AI FOUNDER variant
because his edge is the founder story, and it does that even on postings where the edge is
irrelevant.**

## And the "9 live roles with NO packet" is now 5, four of which are not debt

| Role | Resolution |
|---|---|
| **Simular** (78) · **Revise Robotics** (74) · **NewForm** (70) | **Packets written, ATS-passed, cold-reviewed, revised once.** Real debt, now paid. |
| **Fresh Prints** (66) | **Not debt — a status bug.** ROLE-SPEC says 40–69 is `watch`; this sat at `open` with a 66, so the tool correctly listed a role that was never packet-eligible. Demoted to `watch`. |
| **Stryker** (48) · **Blackstone BXPE** (30) · **Truist** (28) · **Barclays** (15) | **Not debt and never will be.** These are Kenneth's 09-03 override-lane items — he chose to apply despite `eligible: no`. **ROLE-SPEC bars a packet under 70.** They will appear on that list every day forever, and that is correct. The FINANCE resume plus the `profile.yml` answer sheet is the whole packet these get. |
| **Nomura** (unverified, 0) | **Genuinely blocked.** ALTCHA bot gate, three failed retrievals. Needs a browser. |

---

# 🆕 SOURCED THIS PASS — 5 roles, all first-party, 3 with deadlines inside 7 days

| Employer | Role, verbatim | Eligibility, verbatim | Closes | Score | Status |
|---|---|---|---|---|---|
| **Evercore Group L.L.C.** | 2028 Summer Analyst (window announced; req not yet posted) | *"introduce Freshman and Sophomores to the Firm in advance of recruitment for the Summer 2028 Junior Internship program"* | **opens 09-08, closes 11-15** | **88** | `watch` |
| **Houlihan Lokey, Inc.** | Summer 2027 Research Intern, Portfolio Valuation, New York | *"Finance, Accounting, or Economic majors **with a graduation date between December 2027 and June 2029**"* | none stated | **87** | open |
| **Anthropic PBC** | Claude Campus Ambassador — undergrad track (Claude Builder Club) | *"Students anywhere in the world can apply… 18+ and have work authorization"* — no class-year gate | **2026-09-12** | **85** | open |
| **Deutsche Bank AG** | Virtual Insight Series — Corporate Bank ×3 | *"• Undergraduate sophomores and juniors • Any major • Pursuing a 4-year degree"* | **09-08 / 09-11 / 09-18** | **77** | open |
| **Anysphere (Cursor)** | Cursor Ambassadors | *"You must be at least 18 years of age"* | rolling | 77 | open |

**Houlihan Lokey is the one to notice.** It is only the **second paid Summer 2027 seat this board
has ever found whose stated graduation window contains May 2029** — the other is T. Rowe Price.
**Everything else in the sophomore wave is an insight day, a coffee chat or a competition.**
Scored 87 with **edge fit deliberately capped at 15/25**: the responsibilities are *"observe"*,
*"shadow"*, *"help with data entry and organizing documents"* — his founder and AI profile is
worth nothing against them, and what carries it is Acquisition Network, the Li Auto model, the
Merck thesis, and (genuinely, for once) 70–100 vendor invoices a day through Banner Finance.

---

# 🧪 THE REVIEWER BLOCKED ALL FOUR PACKETS, AND TWO OF THE DEFECTS WERE FABRICATIONS

Every packet went to a fresh-context reviewer that saw only the posting, the verified profile
facts, the draft and the ATS output — **no score, no rationale.** All four came back blocked.

| Packet | The finding that blocked it |
|---|---|
| **NewForm** | *"the stack you listed is the one I already run"* — **false.** The posting names **Apollo and HubSpot** and he has used **neither**. Falsifiable against the resume in the same envelope. |
| **Revise Robotics** | The draft called Primerica *"cold-opening conversations with owner-operators."* The resume says a **self-sourced warm market**. It also turned 970+ *verified targets* into 970 *conversations*. |
| **Anthropic** | The answer to *"have you built anything with Claude or the Claude API"* opened with **"Yes"** — and **nothing on this box records which provider his systems call.** A claim made to the company that owns the API logs. Also: **"Seton Hall is a business school" is simply false** — Seton Hall is a full university, Stillman is its business school — and it was stated twice. |
| **Simular** | *"I learned it the expensive way"* — **nothing was expensive; no client has ever signed.** A manufactured cost, and it was the load-bearing line of the paragraph. |

> ### The defect in how hunter drafts, stated as a defect and not as four incidents.
> On 2026-08-31 the reviewer found that every fabrication *"made the same trade — a vaguer true
> thing swapped for a sharper false one,"* and the fix recorded was *"write the true version
> first and accept that it is quieter."* **Six days later, three of the four blocks are the exact
> same trade.** "Warm market" → "cold-opening." "Verified targets" → "conversations." "I built a
> gate" → "I learned it the expensive way."
>
> **The 08-31 lesson was correct and did not take.** What is different about today's is where
> they sit: **all three were in the sentence immediately after an honest admission.** The packet
> says "I haven't closed a client" and then, one clause later, inflates something else. **The
> honesty device is being used as cover, and the reviewer said so in those words.** That is a
> sharper rule than "write the quieter version," and it is the one to carry forward: **audit the
> sentence AFTER the disclosure, every time.**

**One reviewer finding was a false positive and it is recorded as such rather than silently
obeyed.** It flagged *"routing"* as unsupported on the Simular packet. `bin/resume/content.py:57`
says *"a multi-agent sourcing, verification, and **routing** pipeline"* verbatim. The reviewer had
been handed the SALES-variant skills line, which omits it. **The claim stands.** A reviewer's
finding is evidence, not a verdict.

---

# ⭐ THREE THINGS THIS BOARD HAS BEEN WRONG ABOUT, FOUND BY READING ITS OWN FILES

**1. It has been asking him to do something he already did.** Open thread #3 — *"add Python to
`SKILLS_BUILD` in `content.py`, sixty seconds, his call"* — has been on this board and in the
Quadrillion packet since 08-31. **He did it on 2026-09-02.** `content.py:280` carries Python on
the build line, `:276` on the finance line, and the shipped PDF text layer says *"on Node,
Python, and Postgres backends."* **CLOSED.** A board that keeps asking for something already
delivered is the same failure as a board that misses a deadline, pointed the other way.

**2. "No public portfolio link" is half wrong, and the half that is wrong was blocking an
application.** Open thread #2 has recorded this in five role files. **`https://auctussystemsops.com`
is live** (HTTP 200, *"Auctus Systems & Ops — Growth & Operations Infrastructure"*), and so is
`portal.auctussystemsops.com`. **NewForm's form has a REQUIRED `Portfolio/projects` URL field** —
that gap would have been a hard stop on a live application, and it is not one, because his own
company's site has been up the whole time. **The code-repo half of the gap is still real** and
still costs him in the `ai` lane. **The "no portfolio" half is closed.**

**3. A deadline on this board was a session date, not a close date.** `moelis-discovery-and-ldp.md`
carried `closes: 2026-09-11`, which this pass would have surfaced as a five-day cliff.
Re-retrieved first-party: **2026-09-11 is the date of the first of seven sessions**, which run
through **2026-11-13**. Corrected. **Wrong in the safe direction this time — but a date this board
would have acted on was not a deadline at all.**

---

## Board — 81 roles

| Status | Count |
|---|---|
| `open` | **31** |
| `watch` | 38 |
| `killed` | 7 |
| `closed` | 3 |
| `unverified` | 2 |
| **Queue live** | **5** |

### By lane

| Lane | Tracked | Open | Note |
|---|---|---|---|
| `s-and-t` | **34** (+2) | **13** | **The lane's premise changed today.** Evercore (88) and Houlihan Lokey (87) are both net-new and both are class-of-2029-eligible in writing — one is his flagship penultimate seat opening on Tuesday, the other the second paid Summer 2027 buy/sell-side seat ever found here. Deutsche Bank (77) added with three dated sophomore sessions. **Anthelion's CV variant corrected to FINANCE on measurement.** Nomura still `unverified` behind ALTCHA |
| `founder-edge` | **9** (+2) | **3** | **From the thinnest lane to the one holding a 6-day deadline.** Anthropic's Claude Builder Club (85) is the highest edge-fit item this lane has produced — class-agnostic, remote, USD3,600, and it runs on his own campus at 5–10 hrs/week, which defeats the courseload objection outright. Cursor (77) boarded and **deliberately not packeted**: its own FAQ prefers no concurrent advocacy programme and Anthropic's form asks about exactly that. Emergent Ventures held at 81, still blocked on two budget fields only he can fill |
| `sales` | 5 | 3 | **The lane's packet debt is paid.** Simular **76 → 78** — the retrieved form has an explicit part-time lane and an hours field, so remote-plus-part-time makes it the only role on the whole board structurally compatible with a full sophomore term. Revise Robotics (74) and NewForm (70) both packeted; NewForm is **~4 minutes**, the cheapest complete application this board has produced. Fresh Prints (66) demoted `open` → `watch` — 66 was never packet-eligible |
| `pe-vc` | 14 | 3 | DRF re-verified: Airtable form live, title *"2026-2027 DRF Investment Partner Application"*, **11 days**. No sourcing run — deliberate; the founder-edge and S&T lanes had the yield today |
| `ai` | 10 | 4 | Quadrillion held at 91 and re-verified — **44 days live** at a twelve-person company filling one seat. **Its packet's standing "add Python" instruction is retired: he did it on 09-02.** Auctor (72) and Junior (70) both re-verified live via Ashby |
| `corp-dev` | 4 | 1 | **Swept, and the honest answer is that this lane is empty for him.** Moelis re-verified and its deadline corrected. Corporate development internships are junior-gated almost without exception — **this lane should be expected to produce nothing until 2027 and padding it would be dishonest** |
| `fit-other` | 5 | 4 | Override-lane items only. No change |

---

## 🔪 KILLED / CLOSED THIS PASS — recorded so no future pass re-sources them

**Nothing killed.** Five programmes were checked, found closed or stale, and recorded inside
`roles/cursor-ambassadors.md` rather than given their own files:

| Programme | Finding, verbatim where possible |
|---|---|
| **OpenAI Student Collective / Campus Lead** | *"Applications for the Fall 2026 cohort have closed in the United States, Canada, and India."* **He would have been eligible** — *"expect to graduate after December 2027."* Note for next cycle; demands 4–6 hrs/week Aug 2026–June 2027 with an explicit exclusivity clause |
| **Perplexity Campus Strategist** | First-party page still describes the **Fall 2025** cycle. Prior-cycle, not reposted |
| **Mistral AI Ambassadors** | Rolling and open, but a stated criterion is *"Has previously advocated for Mistral AI."* He does not clear it |
| **Neo Scholars** | *"The application deadline has passed."* |
| **Interact Fellowship** | *"Sign up to be notified when applications for the 2026 Interact Fellowship open."* Not open |

**Checked and correctly ruled out on logistics, not on fit** — Y Combinator W27 (*"January to March in San Francisco"*), a16z SPEEDRUN (*"IRL in San Francisco… 12 intensive weeks"*, buried in the FAQ), Antler US (*"at least one founder needs to be full-time in residency"*), On Deck ODF28 (*"You must attend the full SF sprint"*), Bain Capital Ventures Fellowship (prior cycle, SF-gated, rising-senior bar).

**Banks swept with nothing sophomore-eligible live**, recorded so the peer set is not re-swept
blindly: Bank of America (148 campus reqs, 0 sophomore; the 2025 Wealth Management Sophomore page
now 404s), Jefferies (49 reqs, all penultimate-year or London Spring Weeks), Wells Fargo (both
Sophomore Discovery Fellowship pages dead), Guggenheim (Sophomore FOCUS described but not posted),
Piper Sandler, Mizuho, Lazard, Centerview (*"a summer internship to college juniors"*), Perella
Weinberg (Prep Program stale), William Blair. **Evercore ISI Early Explorers** — *"Applicants must
be in their sophomore year of college"*, structurally his best S&T fit, but the retrieved posting
is the 2025 edition and reads *"closed to applications."* **Watch for a repost, Sept–Oct,
ESTIMATED from the prior cycle only.**

---

## Open threads

1. **✅ CLOSED — the Python line in `content.py`.** Done 2026-09-02. See above. **Stop asking.**

2. **⚠ HALF CLOSED — the portfolio link.** `auctussystemsops.com` is live and satisfies NewForm's
   required URL field. **A public code repo is still missing** and is still the weakest point of
   the Quadrillion and HOF packets, where the entire thesis is "I built this."

3. **Two personal documents this board cannot produce, and both blocked something again today.**
   `profile.yml` `documents:`. **An unofficial transcript** — captain-only on the Point72 case
   comp, and now flagged a third time on Houlihan Lokey's campus portal. **An SAT/ACT score** —
   captain-only on Point72, and it is what knocked HOF Capital off the queue. **Ten minutes in
   PirateNet closes the first one permanently.**

4. **A personal (non-SHU) email address.** New today. **It is a required field on the Anthropic
   form**, which closes in six days, and `profile.yml` carries only `lionelke@shu.edu`.
   **This is a hard stop on the highest-value application of the week.**

5. **One real number from a Hall Street Fund event.** New today. The Anthropic application's only
   question that asks for a **result** — *"what was your role, and what was the result?"* — is
   answered without one, because **no attendance, headcount or event-count figure exists anywhere
   in this repo or on his resume.** Hunter will not invent one. **One true figure is the highest-
   value ten seconds in that application.**

6. **The investment pick.** Unchanged and still the only thing blocking DRF. Research parked in
   `areas/career/drf-investment-pick-prep.md` — three candidates with live figures plus the
   counterexample a screener will reach for. **No answer written and none will be.**

7. **The Merck memo is not in this repo.** Unchanged. Four packets offer it to employers and
   nothing on this box can attach it; the Drive connector runs as `astanwa@`, not `lionelke@shu.edu`
   (`project_connectors_own_identity`), so its absence here is not evidence of absence.

8. **Three things still need a browser, not another agent retry.** **Nomura** (ALTCHA gate, three
   failures), **Goldman Sachs** (403 ×3), **Morgan Stanley** (ECONNRESET ×3). Standing since 08-24.

9. **The scheduled hunter pass still has not run.** `registry.ps1` carries the ratified
   `DailyBudgetUsd = 40.00` carve-out as of 09-06, but `catchup-shepherd.ps1` holds every task
   while committed memory is at or above `CommitCeiling = 88` and this box was at 96.4% after the
   disk fix. **Both `JARVIS-Career-Sweep` and `JARVIS-Agent-Hunter` returned `0x800710E0` at
   13:43 today.** The remaining lever is 71 Chrome and 70 `msedgewebview2` processes, which is
   Kenneth's call. **This pass, like 09-03, was run by hand.**

10. **The $0 sweep is the half of this lane that works and it needs a second source.** It read 25
    boards and 5,762 postings this morning for nothing, correctly reported `net_new=0`, and was
    structurally blind to all five of today's finds. **A `boards.json` entry for own-portal
    Workday tenants (Houlihan Lokey), employer event feeds (Deutsche Bank) and programme pages
    would have caught three of the five.** That is a concrete, cheap, Class C improvement and it
    is the highest-leverage change available to this lane.
