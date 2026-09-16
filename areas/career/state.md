---
area: career
owner: hunter
last_pass: 2026-09-15
last_verified: 2026-09-15
next_pass: 2026-09-16
board_status: live
roles_total: 109
queue_live: 5
queue_method: bin/career/queue_query.py (query, not hand-assembled) — --check PASS 2026-09-15
sweep_status: HEALTHY 2026-09-15 — 25/25 boards, 5,807 postings, but its "net-new" figure is wrong; see §1
---

# Career — opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

# 1. ✅ THE SWEEP RECOVERED — AND ITS HEADLINE NET-NEW NUMBER IS STILL WRONG BY 4×

`bin/career/sweep.py` ran clean at 14:40 today: **25/25 boards, 5,807 postings, 105 student-relevant,
1 URL drift, CV missing 0.** Yesterday's total false-zero (25/25 `URLError`, blanket `REFUSED_SSRF`)
did not recur. **The transport is healthy and the boards are reachable.**

## But the "100 net-new" is an artifact, and the true figure is 25

The sweep diffs against **yesterday's** snapshot. Yesterday's snapshot was the empty one. So it
diffed a full pull against nothing and called the whole pull new.

Diffed instead against **`2026-09-13-boards.json`, the last good snapshot:**

| | |
|---|---|
| Sweep's headline "net-new today" | **100** |
| **True net-new vs the last valid baseline** | **25** |
| …of which already killed on 09-14 (Robinhood cohort) | **19** |
| …Figma (4) + Scale AI Doha (2) | **6** |
| **Rows that disappeared since 09-13** | 1 (Robinhood — Customer Experience Associate, New Grad) |

> **A diff is only as good as its baseline, and a failed run leaves a baseline that is technically
> present and semantically empty.** The 09-14 file is 146 bytes; the 09-13 file is 25,113. **The
> sweep cannot tell those apart and reported 100 net-new with total confidence.**
>
> **This is the transport-trust defect wearing a fifth costume.** The previous four all corrupted a
> single fetch. This one corrupts *state* — yesterday's failure poisoned today's healthy run.
> **`sweep.py` should refuse to diff against a snapshot with zero rows and fall back to the most
> recent non-empty one.**

**Of the 25 true net-new, 19 were already killed yesterday** — the Robinhood Summer 2027 cohort,
gated to *"an expected graduation date of Winter 2027/Summer 2028."* They re-surfaced because the
kill is recorded in `roles/` and the sweep does not read kills. That is the second thing to fix.

## The 1 URL-drift line was a transport artifact, and the check took two minutes

`[FAIL] future-founders-fellowship.md 403`. Re-fetched from this box with a browser user-agent:
**HTTP 200, 246,748 bytes, page renders.** A 403 is a bot wall — a statement about the fetch, never
about the posting (`les-00003`). **No demotion. The apply URL is live.** The re-read also recovered
new first-party programme dates, now in the role file.

---

# 2. 🚨 A DEADLINE MOVED **IN** BY THREE DAYS. THAT IS THE DIRECTION THAT COSTS A SUBMISSION.

**`roles/prudential-finance-internship-program-2027.md` · `closes: 2026-09-28 → 2026-09-25`.**

Re-retrieved from the same first-party Workday `/wday/cxs/` endpoint that produced the 09-28
(HTTP 200, 10,638 bytes, `canApply: true`). **The record now states its own deadline three ways and
all three disagree:**

| Where in the record | Says | Lands on |
|---|---|---|
| Structured `endDate` | `2026-09-25` — **was `2026-09-28` yesterday** | **2026-09-25** |
| `timeLeftToApply` widget | *"9 days left to apply"* | **2026-09-24** |
| Description prose | *"Application Deadline: Monday, September 28, 2026, at midnight ET"* | 2026-09-28 |

The standing rule from 09-14 applies unchanged — **where a source states its own deadline more than
once and the statements disagree, the earlier one governs.** `closes:` is 2026-09-25; the queue tells
him to plan for 09-24. It moved from queue slot 5 to slot 4 as a direct result.

The posting always warned it would do this: *"We review applications on a rolling basis and reserve
the right to close earlier based on volume or role availability."* **It exercised that right eleven
days before its own published date.**

> **Every deadline movement this board had previously caught moved OUT.** Anthropic's Typeform
> extended 33 hours and the cost of catching it late was a postmortem. **A deadline that pulls in
> costs a submission, and there is no postmortem available for it.**

---

# 3. 🔴 AND A DEFERRED ITEM AT SCORE 81 WITH A FINISHED PACKET IS ALREADY FILLED

**`roles/pwc-deals-financial-due-diligence-intern-summer-2028.md` → `status: closed`.**

Its `revisit:` came due today. The requisition URL returns **HTTP 200** and the extracted body is now
1,324 characters reading, verbatim:

> *"We're sorry — the job you are trying to apply for has been filled."*

**Yesterday the same URL returned 112,964 bytes of full requisition content.**

**This is a real close and not a transport artifact, and the distinction is the whole reason it can be
asserted:** a 403, a DNS answer, a 302 to a board root and an SSRF refusal are all statements about a
fetch. **An HTTP 200 carrying the employer's own sentence is a statement about the posting.**

## It closed seventeen days inside the date the board was carrying

`closes: 2026-10-02`, `date_confidence: estimated`, derived from PwC's *Destination CPA* deadline —
which the 09-10 and 09-14 entries both correctly noted **does not cover this requisition.** The board
was right that the date was an estimate and still behaved as though seventeen days of runway existed.

> **An `estimated` close date on a rolling requisition is not runway. It is a guess about how fast
> somebody else hires.**
>
> **26 role files carry `date_confidence: estimated`. Exactly one is still `open`: JPMorganChase
> Career.edYOU, at queue slot 2.** JPMorganChase's own page states no deadline at all. **Register
> today.**

---

# 4. ✅ THE ANTHROPIC CONTRADICTION RESOLVED ITSELF, FIRST-PARTY, IN ONE DAY

Yesterday the Claude Builder Club form's renderer state was internally inconsistent —
`formCloseTimestampLimit` passed, `isFormClosed: false`, no third signal, browser render forbidden —
and the board declined to pick a side.

Re-fetched today, cache-busted, HTTP 200, 550,375 bytes:

```
accessScheduling: {"closeScreenData":{},"formCloseTimestampLimit":1789398000,"isFormClosed":true}
```

**`isFormClosed` has flipped to `true`.** The fields agree. **The form is closed, on Typeform's own
statement, with nothing inferred and nothing rendered.**

> **The 09-14 pass was right to say it could not tell.** One cycle of waiting produced a definitive
> answer that no amount of reasoning could have produced a day earlier. **A contradiction between two
> fields of the same record is a reason to wait one cycle, not a reason to guess.**

**The open question stands and is still owed to him: did he submit it before it closed?** `applied:`
is empty because nothing ever wrote to it — a record of hunter's ignorance, not of his inaction.

---

# 5. 🔁 EVERY OTHER DEADLINE RE-VERIFIED FIRST-PARTY, BEFORE ANY SOURCING. NONE MOVED.

| Item | Board said | Retrieved first-party today | Verdict |
|---|---|---|---|
| **Dorm Room Fund** | 2026-09-17 | *"11:59PM ET on 9/17"* for NY & Midwest; *"reviewed on a rolling basis"*. **Airtable apply URL re-checked separately: HTTP 200, no redirect** | Unchanged · **2 days** |
| **JPMorganChase edYOU** | 2026-09-18 `estimated` | Page HTTP 200 (122,259 B), *"designed for **college sophomores** in the United States"*, **still no date anywhere.** Yello form still a 529-byte SPA shell | Unchanged · **3 days**, still `estimated` |
| **Churchill** | 2026-09-23 | `endDate 2026-09-23`, `canApply true`, widget *"7 days left"* → 09-22 | Unchanged · **8 days**, plan for 7 |
| **Prudential FIP** | 2026-09-28 | **MOVED — see §2** | **10 days**, plan for 9 |
| **NY Fed** (both desks) | 2026-09-28 | *"September 28th, 2026 (11:59 PM EST)"* verbatim on both; Corporate Group `endDate 2026-09-29`, PSA `endDate: null` | Unchanged · **13 days** |
| **Point72 case comp** | 2026-10-01 | *"The deadline for registration is October 1, 2026."* | Unchanged · 16 days |
| **PwC Deals FDD 2028** | 2026-10-02 `estimated` | **FILLED — see §3** | **CLOSED** |
| **Goldman ELS** | 2026-10-04 | *"close on Sunday, October 4 at 11:59pm ET"*, *"graduating between December 2028 - June 2029"* | Unchanged · 19 days |
| **Deutsche Bank info session** | 2026-10-07 | Events page renders its listing client-side; no dates in static HTML | **Close still inferred.** A render limit, not a fact |
| **Blackstone Future Leaders** | 2026-10-09 | *"11:59PM EST on Friday, October 9, 2026"*; Pymetrics **and** Digital Interview must be complete by then | Unchanged · 24 days |
| **Evercore ISI / M&A 2028** | 2026-11-15 | Not re-fetched at requisition level — 61 days, confirmed 09-14. **Events board WAS read: see below** | Unchanged · 61 days |
| **Future Founders** | watch | 403 was a bot wall; **HTTP 200** on retry, *"reopen in October 2026"* | `revisit: 2026-10-06` correct |
| **NEA Undergraduate Fellowship** | watch, 82 | Page **still the prior-cycle page**, byte-identical in substance to 08-24 | No 2027 cycle yet · `revisit: 2026-09-29` |

## ⚠ New context on Evercore, retrieved today, that should change his expectation and not his score

Evercore's own events board (HTTP 200, 67,542 B) lists **seven** *"2028 Summer Analyst Intro to
Evercore"* sessions, and **every one is school-specific: Princeton, UVA, Columbia, UChicago, UPenn,
Cornell, Notre Dame. Seton Hall is not among them.**

His two Evercore applications (score 90 and 88, the highest-scoring dated items on the board) are
**cold submissions into a funnel being actively warmed at seven other schools.** The stated
eligibility is open and he clears it, so the score does not move. **But this is exactly the kind of
fact a board owes him before he spends a permit**, and it argues for choosing between ISI and M&A on
fit rather than on the $5,000 salary delta the 09-14 pass surfaced.

---

# 6. 🔎 SOURCING — 1 NET-NEW ROLE BOARDED, 1 WATCH, 1 COHORT KILL

Verification came first and consumed most of the pass, which is the correct order. Sourcing worked
the 25 true net-new rows plus the thinnest lanes.

### Boarded: **Point72 Academy Coffee Chats — Class of 2029 (US)** · score 85 · `s-and-t` · packet drafted

**The only item this board has ever carried that names his graduating class in its own title.**
Retrieved first-party from Point72's Greenhouse board (HTTP 200, `updated_at` today). Verbatim:

> *"Students must be attending an accredited U.S. university and have an expected graduation date
> **between December 2028 and July 2029** to be eligible for this event."*

He graduates **May 2029.** No inference required anywhere.

**It is an event registration form, not a job application** — Point72's own words — with **no essay,
no cover letter and no short answers.** Thirteen structured fields. **~6 minutes**, and the score is
capped at 85 rather than higher precisely because the posting disclaims consequence: *"Being invited,
or not invited, will not impact your eligibility for… any future Point72 Academy application
process."*

**Where it earns its place is the lane.** The S&T playbook for a sophomore is *warmth and reps, not
cold applications* — Summer 2028 is where the applications go. **A firm proactively offering a
no-pressure conversation to his exact class year is the warmth half of that playbook arriving
unsolicited.** Full sequence run: draft → ATS PASS → cold reviewer → one revision → boarded.

### `watch`: **Figma — Summer/Winter 2027 cohort (5 requisitions)** · score 61

Four of the five are genuinely net-new today. **No graduation window, class year or degree
requirement appears anywhere in any of the five postings** — recorded as `stated: none` and
`eligible: unclear`, never inferred either way. $55/hr plus housing, and a **New York** hub for the
SWE and Data Science seats.

**It fails on career vector (5/20), not eligibility.** A Figma engineering summer does not move a CV
pointed at a trading floor, and Figma is a design tool, not an AI lab. Brand and Product Design are
SF-only and want a portfolio he does not have.

### Killed: **Scale AI — Human Frontier Collective Fellowship (6 tracks)** · score 14

**This cohort has re-surfaced in every sweep since 2026-08-28 — eighteen consecutive days — with no
role file and no kill record.** Read first-party today. The Finance Fellow requires *"5+ years in
FP&A, Investment Banking, Portfolio Management"*, *"PhD, Master, BBA"*, *"CFA or CPA strongly
preferred"*, and all six are **1099 independent contractor** engagements.

**The block is career stage, not class year, so there is no `revisit:` date. It does not come back.**

> **The lesson repeats from 09-14 and is now confirmed twice:** *Ambassador*, *Fellow*, *Campus* and
> *Residency* are title words a student-keyword filter reads as signal and that firms also use for
> senior commercial and expert-contractor work. **Read the requirements line before the title line.**

---

# 7. 🔴 THE FINDING OF THE PASS: `profile.yml` AND `roles/` ARE TWO STORES OF THE SAME STATE AND NOTHING RECONCILES THEM

Found **twice today, independently**, and it is the reason this board has been miscounting itself.

## 7a. Jane Street Bridge was actioned eighteen days ago and the board did not know

`profile.yml` carries an append-only `submitted:` block whose own comment reads *"Hunter reads this so
the board stops reporting 0 submissions."* It has held this since **2026-08-28**:

> `employer: Jane Street` · `program: Bridge (notification list)` · `date: 2026-08-28` ·
> `channel: Google Form` · `resume_attached: false`

**`roles/jane-street-bridge.md` sat at `status: watch`, `applied: ""` for eighteen days.** Corrected
today to `applied: 2026-08-28`.

**Be precise about what this changes.** What was submitted is a *notification signup* — Bridge has no
application, and the signup is the only action that exists. **So the headline is not "1 application
submitted."** It is: **0 applications submitted, and 1 completed Tier-A interest registration the
board has been failing to count since 2026-08-28.**

## 7b. The Point72 coffee chat already existed in `profile.yml` and had no role file

`in_flight:` has carried it with eligibility already verified and `blocked_on:
academic_transcript missing`. **It never got a role file.** Anything living only in `profile.yml` is
invisible to `queue_query.py`, `drafts.py`, `cv_route.py` and every deadline sweep. It has one now.

> **Two stores, no reconciliation, and the board's most-quoted number was wrong in both directions
> because of it.** `profile.yml` is the answer sheet; `roles/` is the board. Nothing reads one into
> the other. **That reconciliation is now the top item on the next-pass list.**

## 7c. One missing PDF is the highest-leverage unblock on this board

`academic_transcript: ASK_KENNETH` since 2026-08-28. It has now blocked **three separate Point72
items** — the Academy application (08-28), the case-competition captain slot (09-06), and today's
coffee chat. **18 role files reference a transcript requirement.**

**One unofficial PDF, pulled once from PirateNet, unblocks all of them permanently.** Three minutes.

---

# 8. 📦 ONE PACKET WRITTEN, NOT FIVE — AND ONE DEFERRED PACKET DELIBERATELY *NOT* WRITTEN

**Point72 Academy Coffee Chats is the only packet added this pass.** ATS: FINANCE.pdf, **all five
hard checks PASS** (4,815-char text layer, name/email/phone/LinkedIn parse, section order intact).
Keyword coverage 16.7%, which is noise — the misses are the programme's own name.

## 🔬 The cold reviewer took two findings and blocked on a third that hunter overrode

| # | Finding | Outcome |
|---|---|---|
| 1 | The draft told him to answer *"How did you learn about this event?"* with *"Point72's own careers board."* **Hunter does not know how he found it and was putting an answer in his mouth on a factual question about his own history.** | **Taken.** Replaced with "whatever is actually true." |
| 2 | The draft called the transcript *"the whole blocker"* and dismissed the CRM contact with *"the coffee chat is itself the introduction"* — **circular, since the chat is what he is competing for.** | **Taken.** Split into a submission blocker and an invitation variable; the referral section now gives the real sequencing reason. |
| 3 | **BLOCKING:** `content.py` line 42, shipped on FINANCE.pdf — *"…sold on a build fee plus a monthly retainer"* — reads as a delivering book of business when **no Auctus client has ever signed.** | **Overridden, and recorded so the override is auditable.** See below. |

**Why finding 3 was overridden.** The line describes the **pricing model**, not realized revenue, and
it is literally true — that is what the offer is sold on. The closed-client claim was already removed
from `content.py` on 2026-09-02 for exactly this reason. **Why it is recorded anyway:** a fresh reader
with no context read it the other way in twenty seconds, which is the only reading that matters, and
**FINANCE.pdf is the attachment on roughly thirty packets.** Changing it is a one-line edit to
`content.py` regenerated through `bin/resume/fit.py`, never a hand edit — **and that is Kenneth's
call, not hunter's.** It is item 3 on the next-pass list.

> ## The recurring drafting defect, third instance in four passes — and it has now changed shape.
>
> 09-12: *"modelled an oil and gas transaction"* for *"produced the M&A analysis."*
> 09-14: *"my Accounts Payable **year**"* for *"seven months."*
> **09-15: asserting an answer to "how did you learn about this event?" that hunter had no fact for.**
>
> **The first two were overstatement by rounding. This one is a gap filled with a plausible value —
> the same instinct, applied to a hole instead of a number.** A self-consistency diff would have
> caught the first two and would **not** have caught this one. **The generalised rule: when a packet
> needs a fact hunter does not hold, the packet says so. It does not supply a likely one.**

## `roles/cursor-ambassadors.md` (77, `founder-edge`, rolling) — the 09-14 trigger is NOT fired, deliberately

The 09-14 pass wrote: *"next pass writes it unless at least one application has been submitted by
then."* Zero have been submitted, so the plain reading fires the trigger. **Hunter is not firing it,
and is saying so rather than quietly skipping it.**

**The trigger as worded is backwards.** Its plain reading produces "add a 39th packet to a pile of 38
unsubmitted ones" — the exact behaviour the deferral existed to prevent. The intent was clearly *hold
until he moves*. **Corrected wording, recorded here as the new trigger: write the Cursor packet when
at least one application has actually been submitted.** It is rolling with no cliff, so nothing is at
risk from waiting. If Kenneth disagrees, the packet is a short one and takes one pass.

---

# 9. 🔻 38 PACKETS DRAFTED. 0 APPLICATIONS SUBMITTED. THE CONSTRAINT IS NOT INVENTORY AND HAS NOT BEEN FOR EIGHT PASSES.

**109 role files · 40 open · 38 open roles carrying a finished packet · 38 pending review ·
0 approved · 0 submitted · 1 Tier-A interest registration (Jane Street Bridge, 2026-08-28).**

**The packet count did not grow this pass: 38 yesterday, 38 today.** Point72 came in, PwC went out.
That is deliberate — adding to a pile he is not consuming makes the pile harder to start.

## What I think is actually blocking the submit click, stated plainly because the standing constraint demands it

Three passes have now measured a cost, and the pattern across them is not "too much inventory":

1. **Two of the last three closures were things he could not have acted on without one missing
   artifact.** The transcript blocks three Point72 items. An SAT/ACT score blocks two more. **These
   are not review-throughput failures — they are a single unfilled field in `profile.yml` that no
   amount of packet-writing can route around.**
2. **The queue is honest but it is not a starting point.** Item 1 is a 25-minute application. **Item 2
   is six minutes and item 2-adjacent — the Point72 coffee chat — is six minutes with no deadline.**
   A board whose first item costs 25 minutes gets opened and closed. **The fix is not fewer packets;
   it is putting the cheapest real thing where he sees it first**, which is why the six-minute item
   is at the top of the queue page and not buried in the deferred table.
3. **He may have already acted and the board cannot see it.** §7 proves this happened once. **The
   board has no observation channel for a submission** — `applied:` is written by hunter or by nobody.

> **The single highest-value thing this week is unchanged: Dorm Room Fund, item 1, TWO DAYS.**
> Highest score on the board (89), reviewed rolling so early genuinely helps, class-agnostic so no
> eligibility argument can kill it, and it selects explicitly for the founder profile he has.
>
> **Then two more that together cost twelve minutes:** JPMorganChase edYOU (item 2, ~6 min, and its
> deadline is an estimate that §3 just showed is worth nothing) and **the Point72 coffee chat (~6
> min, no deadline, names his class year).** Both need the transcript. **Pull it once.**

## The 3 live roles with no packet — named, and why each stays that way

| Role | Score | Eligible | Why no packet |
|---|---|---|---|
| Stryker — Summer 2027 Internship, Finance (NJ) | 48 | yes | Below the 70 bar. `watch` in substance. |
| Blackstone — 2027 BXPE Summer Analyst | 30 | **no** | Class-year blocked. Below 40 by construction. |
| Truist Securities — 2027 IB Summer Analyst | 28 | **no** | Class-year blocked. |
| Nomura — Explore Nomura Freshman & Sophomore | 0 | unclear | `unverified` — no first-party eligibility retrieved. |
| Richmond Fed — Summer 2027 Internships | 69 | yes | **One point under the bar.** Tracked, no packet. |

**The only role above the bar without a packet is `cursor-ambassadors` at 77**, deferred on purpose
with the corrected trigger in §8.

---

# 10. 📊 BOARD

**109 role files · 11 dated qualifiers · 20 undated qualifiers · queue 5/5 · `--check` PASS ·
`cv_route ok=43 missing=0 review=0` · overdue revisits 0 · 6 revisits actioned · drafts 38 pending /
0 approved / 0 submitted**

| Status | Count | Δ today |
|---|---|---|
| Live queue (dated, ≤5) | **5** | — (order changed: Prudential 5 → 4) |
| `open` | 40 | — (Point72 chats in, PwC out) |
| Deferred, dated, above the cap | **6** | **−1** |
| Undated qualifiers (≥70, unrankable) | **20** | **+1** |
| `watch` | 44 | — (Figma in, DB-UK out) |
| `killed` | **12** | **+1** |
| `closed` | **10** | **+2** |
| `applied` | **1** | **+1** — Jane Street Bridge, corrected, see §7a |
| `unverified` | 2 | — |

**Open roles by lane:** `s-and-t` 20 · `pe-vc` 4 · `fit-other` 4 · `ai` 4 · `sales` 3 ·
`corp-dev` 3 · **`founder-edge` 2.**

**`founder-edge` is the thinnest lane and it is where his edge is sharpest** — two open roles, one
with a deliberately deferred packet. It has not recovered since the Anthropic closure. **That is the
lane to source next, and this pass did not, because verification ate the budget and the cap says
fewer-and-better.**

**Applications submitted to date: 0.** Still the only number that matters.

> **Today's defects, all five, and not one of them was a sourcing problem:** a diff run against a
> poisoned baseline that reported 100 net-new when the answer was 25; a deadline that pulled in three
> days; a finished packet at score 81 whose seat was filled seventeen days inside an estimated date;
> two stores of the same state that have disagreed with each other since 2026-08-28; and a packet
> that filled a gap with a plausible value instead of leaving it open.
>
> **Every one of them would have been made worse by sourcing more.**

---

# Next pass — in priority order

1. **Reconcile `profile.yml` with `roles/`, and make it a check rather than a habit** (§7). Two
   instances found today by accident. `submitted:` and `in_flight:` entries must map to a role file
   with matching `status`/`applied:`, and `queue_query.py --check` should fail when they do not.
   **This is the one that has been silently corrupting the board's headline number.**
2. **Get one application submitted. Dorm Room Fund, 2 days.** Everything else is second to that.
   **And pull the transcript PDF first** — it is three minutes and it unblocks the two six-minute
   items behind it.
3. **Decide the `content.py` line 42 wording** (§8). A cold reader read *"sold on a build fee plus a
   monthly retainer"* as a delivering book of business. It ships on ~30 packets. One edit to
   `content.py` + `bin/resume/fit.py`, never a hand edit. **Kenneth's call.**
4. **Fix `sweep.py`'s two remaining defects.** (a) **Refuse to diff against a zero-row snapshot** —
   fall back to the most recent non-empty one, or print `BASELINE INVALID`. (b) **Read `status:
   killed` out of `roles/`** so 19 already-killed Robinhood rows stop re-surfacing as net-new.
5. **Build the second surface for the 20 undated qualifiers.** Unchanged for five passes. **A 91, an
   87 and now an 85 with finished packets are invisible to the action file** purely for lack of a
   parseable date.
6. **Source the `founder-edge` lane.** Two open roles, thinnest on the board, sharpest edge. It has
   not recovered since Anthropic closed.
7. **Ask Kenneth about Anthropic** (§4) and correct `applied:` either way.
8. **Start recruiting the Point72 case-competition team.** Registration closes 2026-10-01 (16 days);
   2–4 Seton Hall first- or second-years plus a captain. **The form is not the lead time, the team
   is** — and the captain slot needs both the transcript and an SAT/ACT score.
9. **Use Prudential's other two application slots** — the posting invites three, hunter verified one.
   Same resume, same answers. **Now on a 09-24 clock, not 09-28.**
10. **BMO Recruiter Insights (2026-09-24)** still returns *"The event has already ended"* for a future
    date. Needs a real browser render and is out of reach. **Not asserted either way.**
