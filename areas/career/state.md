---
area: career
owner: hunter
last_pass: 2026-09-17
last_verified: 2026-09-17
next_pass: 2026-09-18
board_status: live
roles_total: 110
queue_live: 5
queue_method: bin/career/queue_query.py (query, not hand-assembled) — --check PASS 2026-09-17, exit 0
sweep_status: 2026-09-17 14:50 — 25 boards, 5,823 postings, 105 student-relevant, net-new 1 (FALSE POSITIVE — see §2), URL drift 1 (not re-litigated), CV missing 0
---

# Career — opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

# 0. 🔴 ITEM 1 CLOSES TONIGHT — ABOUT SIX HOURS

**Dorm Room Fund — Investment Partner (NY & Midwest). 2026-09-17, 11:59PM ET.
Verified at 17:49 EDT. ~25 minutes of work.**

Highest-scoring dated item on the board (89). **Class-agnostic** — no graduation window to argue
about, which is true of almost nothing else here. Selects explicitly for the founder profile he has.

Re-verified as the **first** action of this pass: `join.dormroomfund.com`, HTTP 200, **35,414
bytes**, the date appearing **three separate times and all three agreeing**. The Airtable form was
checked as a separate action — **HTTP 200, 108,104 bytes, no redirect**, title still
`2026-2027 DRF Investment Partner Application`.

> **Reviewed on a rolling basis, in the fund's own words. On the final evening that means earlier
> tonight beats later tonight.** It has been item 1 for **four consecutive passes.**

**The only thing blocking it is the investment pick** — one company, one number, one thing that
would make him wrong. **This exact question already cost him Pear VC, which closed unactioned on
2026-08-09.** Ten minutes tonight and it never blocks an application again.

---

# 1. ✅ SEVEN DATES RE-VERIFIED BEFORE ANYTHING WAS SOURCED. NOTHING MOVED, AND TWO BECAME CERTAIN.

| Employer | Field | 09-15 | 09-16 | **09-17** | Verdict |
|---|---|---|---|---|---|
| **Prudential** | `endDate` | 09-25 | 09-25 | **09-25** | **held 3 days — the pull-in was a real edit, not a transient** |
| **Prudential** | countdown | "9 days" → 09-24 | "8 days" → 09-24 | **"7 days" → 09-24** | **third convergent reading** |
| **Churchill** | `endDate` | 09-23 | 09-23 | **09-23** | held |
| **Churchill** | countdown | "7 days" → 09-22 | "6 days" → 09-22 | **"5 days" → 09-22** | **third convergent reading** |
| **NY Fed** PSA | `endDate` | `null` | `null` | **`null`** | no structured date exists — prose only |
| **NY Fed** Corp Grp | countdown | — | — | **"11 days" → 09-28** | **first structured corroboration of 09-28** |
| **JPMC edYOU** | any date | none | none | **none** | estimate **still uncorroborated first-party** |
| **Dorm Room Fund** | page + form | ✓ | ✓ | **✓ both** | closes tonight |

## The NY Fed result is the method worth keeping

The **Executive Office / PSA** requisition publishes **no structured deadline of any kind**. Its
only date anywhere in the record is a prose sentence: *"The application deadline is September 28th,
2026 (11:59 PM EST)."* A lone prose sentence with nothing behind it is exactly the kind of date that
quietly turns out to be wrong.

**The sibling requisition is the corroboration.** Corporate Group (R-0000033121) publishes the
identical sentence *and* a countdown reading **"11 days left to apply"**, which from 2026-09-17
resolves to **exactly 2026-09-28**. Its `endDate: 2026-09-29` is the ordinary Workday
end-of-window-exclusive artifact.

> **Three independent statements, two artifact classes, two requisitions, one date.**
> **On a cohort programme, read the cohort — not just the requisition you intend to apply to.**

**And Prudential's own prose is why "work to 09-24" is not over-caution:** *"We review applications
on a rolling basis and reserve the right to close earlier based on volume or role availability."*
**Prudential has stated in writing that its published date is a ceiling.**

---

# 2. 🔴 THE FINDING OF THE PASS: THE SWEEP'S ONE NET-NEW ROW WAS A ROLE THIS BOARD HAD ALREADY KILLED

`bin/career/sweep.py` scanned 25 boards and 5,823 postings and returned exactly **one** net-new
first-party posting: **Robinhood — "Security Risk Management Intern (Summer 2027)", Menlo Park CA,
Greenhouse req `8207970`.**

**`areas/career/roles/robinhood-summer-2027-internships.md` has existed since 2026-09-14, at
`status: killed`, and it was killed *as a cohort* for precisely this reason.**

It was caught by the **two-second path-exists test** adopted yesterday after the Z Fellows
overwrite — `ls roles/ | grep -i robinhood` — **before a single token went into re-scoring it.**

The requisition was still read first-party rather than dismissed on the file's say-so
(`boards-api.greenhouse.io/v1/boards/robinhood/jobs/8207970`, HTTP 200, 12,545 bytes, `updated_at`
2026-09-17T11:29:41-04:00 — genuinely posted today), verbatim:

> *"Currently pursuing a Bachelor's or Master's degree in Computer Science, Cybersecurity, or
> Business Information Systems (rising junior/senior preferred) with a **graduation date of Winter
> 2027 or Spring 2028**"*

**Identical gate to the other eleven, and it excludes him by a full year.** Three further
disqualifiers stack on top, which is why this is a `killed` and not a class-year `watch`: the degree
gate is **CS / Cybersecurity / Business Information Systems**, the seat is **Menlo Park, CA**, and
the function is information-security governance, which touches no lane on this board. Scored on its
own terms: eligibility **0/35**, edge 2/25, vector 1/20, timing 8/10, logistics 0/10 = **11.**

> ## The defect is in the sweep, not in Robinhood.
> **`sweep.py` does not read `status: killed` out of `areas/career/roles/`, so a killed cohort
> re-surfaces as net-new every time the employer posts another requisition into it.**
>
> That is **defect 7 on yesterday's next-pass list**, verbatim — *"read `status: killed` out of
> `roles/` so killed cohorts stop re-surfacing as net-new"* — **observed in production one day
> after it was written down, and it consumed this pass's entire net-new budget.**
>
> **The path-exists test is what makes "killed stays killed" enforceable rather than aspirational.**
> It paid for itself **twice** in this pass — Robinhood, and then Santander (§3). It costs two
> seconds and it runs before every write from here.

---

# 3. 🆕 ONE NET-NEW FILE, AND TWO OF THE PREMISES IT WAS CREATED UNDER WERE WRONG

**`areas/career/roles/santander-cib-summer-analyst-2028.md`** — Banco Santander (Santander US),
**"Corporate & Investment Banking Summer Analyst Program"**, `s-and-t`, **score 64**, `watch`,
`revisit: 2026-12-01`, `cv_variant: FINANCE`.

This is the **Summer 2028 flagship** — his penultimate summer, the cycle the whole board exists to
protect. Gate cleared on all five fields, first-party, retrieved by this pass:

> **Santander Future Talents hub** (HTTP 200, **211,986 bytes**), verbatim:
> `Corporate & Investment Banking Summer Analyst Program — Application date: January 2027 - March 2027`

`opens:`/`closes:` are deliberately **empty** — the source publishes months, not days, and writing
`2027-01-04` because that is what last cycle did would manufacture precision the source does not
carry.

## Correction 1 — the S&T desk claim is on no live Santander page

This file was queued on the understanding that the programme spans **IB · Corporate Banking ·
Markets (S&T) · GTB**, and that the Markets desk is what makes it the compass-lane flagship.

**Neither the hub card nor the programme detail page names a single desk.** The detail page's entire
published body is four sentences; it says *"their respective groups"* and stops. A scan of both
retrievals for *Markets*, *Trading*, *Sales*, *Corporate Banking* and *Global Transaction* returns
**nothing in the programme body.**

**What is on the record is internal, not first-party:** the board's own sibling file records a
prior-cycle `Req1531782` titled *"2027 Markets S&T Summer Analyst"*, posted alongside a separate IB
requisition. **Both now 404 and could not be re-retrieved today.** So the `s-and-t` lane is a
defensible bet about where the seat lives — **labelled as a bet in the file, and never usable as a
sentence in a packet.**

## Correction 2 — the board was not missing a Santander file, it was missing *this* one

`santander-cib-sophomore-summer-analyst.md` has existed since 2026-08-31 (path-exists test caught
this too). It tracks a **different programme on a different clock for a different summer**:
applications **September – October 2026** for **Summer 2027**. **That window is open right now and
there is still no requisition** — today's poll returned `{"searchText":"Sophomore"}` → **total 0**.
The prior cycle opened **September 29. That is twelve days away**, and it is the more time-sensitive
Santander fact.

`crm_link` filled on both files → **`areas/network/contacts/chris-bracco.md`** (MD, Head of
Institutional FX Sales, CRD 2819423 — **took Kenneth's call on 2026-01-06**), with `ryan-mcneilly.md`
and `david-bradley.md` alongside.

> ### And the stale-page pattern is now a rule for this employer, earned twice.
> Both Santander programme **detail** pages serve last cycle's dead window (`January 4 – March 13,
> 2026` on the junior; `September 29 – October 10, 2025` on the sophomore) while the **hub** serves
> the live one. **On santander.com the Future Talents hub is the live store and the programme detail
> page is an archive.** A pass that reads a detail page without checking the hub reads a closed
> window with total confidence.

---

# 4. 🤝 ZERO REFERRAL ASKS HANDED TO EXTRO THIS PASS, AND THAT IS THE DECISION

Three named, FINRA-verified Santander CIB contacts exist and all three drafts **already cleared the
`/pitch` gate on 2026-09-17 and are sitting in extro's unsent pile.** Generating a fourth ask
against a programme whose window opens in three and a half months would add inventory to the exact
bottleneck this board is trying not to worsen.

**Yesterday's single ask — `areas/network/contacts/dorothy-lee.md`, the Stillman Executive Mentorship
Program, two Prudential seats and one Blackstone seat, already overdue since 2026-09-02 — stands and
has not been actioned.** It remains the one ask. **Re-issuing it would be nagging, which is not
hunter's job.**

---

# 5. ✅ THE THREE ROLES "OWING A PACKET" — NONE OF THEM CAN BE PACKETED, AND NONE IS A DRAFTING FAILURE

| Role | Score | Status | Why no packet |
|---|---|---|---|
| **Stryker** — Summer 2027 Finance, NJ | 65 | open | **Below the 70 bar.** Rescored 48 → 65 on 09-16 when the arithmetic was corrected. ROLE-SPEC: 40–69 is `watch`-band — tracked and deadline-monitored, **no packet by rule.** The number was wrong; the decision was not. |
| **Truist Securities** — 2027 IB SA | 28 | unverified | **No first-party source has ever existed**, and the requisition is absent from Truist's own Workday index. **A packet requires a posting to build against.** `revisit: 2026-09-30`, then `killed`. |
| **Nomura** — Explore Freshman & Sophomore | 0 | unverified | **Third ALTCHA bot wall in 16 days.** Converted from a retry loop into a 60-second ask for Kenneth. **No future pass should spend a fetch on it.** |

**Every `open` role on this board that clears 70 already has a finished packet.** There was no role
that both qualified for one and lacked one, so **zero packets were written, and that is the correct
outcome rather than a shortfall.**

---

# 5b. 🔴 FOUR OF THE FIVE QUEUE ITEMS WERE CARRYING A DEAD COUNTDOWN INSIDE THE PACKET ITSELF

`apply-queue.md` has opened with the sentence *"every number below appears exactly once in this
file"* for weeks. **It was false.** The countdown table stated the live number, and then each packet
body restated its own — **frozen on the day that packet was drafted and never recomputed.**
Simultaneously true this morning:

| Packet header said | Actual |
|---|---|
| **Dorm Room Fund — "17 DAYS"** | **closes tonight** |
| Churchill — "17 DAYS" | 6 |
| Prudential — "10 DAYS" | 8 |
| NY Fed — "22 DAYS" | 11 |

> **A stale number sitting a few lines below a fresh one is worse than no number, because it reads
> as corroboration.** The worst of the four was on the item closing in six hours, telling him he had
> two and a half weeks.

**All four removed from the packet bodies.** A packet header now states the close **date**, which
does not decay, and **never a duration**, which does. The countdown lives in exactly one place and
is recomputed every pass.

**The same defect was present in the time-to-submit estimates** — four of five disagreed between
the table and the packet (edYOU 6 vs 10 min, Churchill 15 vs 20, NY Fed 20 vs 25+8, DRF 25 vs 20).
Reconciled to the larger, better-evidenced figure, which is the one that accounts for Workday
account setup. **An "honest time-to-submit" stated twice with two different values is not an
estimate, it is a coin flip.**

> **This is the third instance of one defect class in three passes:** `packet: drafted` disagreeing
> with the `## Packet` body (09-16), `profile.yml` disagreeing with `roles/` (09-15), and now the
> queue table disagreeing with the packet it introduces. **Every one is two stores of the same
> state with nothing reconciling them.** `queue_query.py --check` should fail when a packet body
> contains a duration — it is a one-line regex and it would have caught all four.

---

# 6. 🔁 ONE `revisit` WAS DUE TODAY, AND IT EXPOSED A TRIGGER DESIGN FAULT

**`garda-mortgages-trading-analyst-intern-s2027.md`** (78, `watch`, `revisit: 2026-09-17`).
Garda's Greenhouse board API re-read first-party: **all three New York trading-analyst intern seats
live** — Rates `4934006004`, Credit `6163540004`, Mortgages `6179468004`.

Its 09-03 condition read *"if neither Rates nor Credit has moved by then, this is the next Garda
application."* Read literally, it promotes today. **It does not promote.**

> **"Rates and Credit have not moved" was standing in for "Rates and Credit were applied to and did
> not land." They were never applied to at all.** `applied:` is empty on both — and on all 110
> files. **A date-based trigger cannot distinguish "the first two failed" from "the first two were
> never sent", and those states call for opposite moves.**

Replaced with an **outcome trigger** keyed off the predecessors' `applied:` field; `revisit:
2026-10-17` is now a rot-guard, not the condition.

**Generalisable, and it is the same defect class as `packet: drafted` being hand-written instead of
derived from the body: a `revisit:` encoding a sequencing decision must key off the predecessor's
`applied:`, not a calendar date. On a board with zero submissions, every date-proxy reads green.**

---

# 7. 🔻 37 PACKETS. 0 APPLICATIONS SUBMITTED. TEN PASSES.

**110 role files · 39 `open` · 3 `unverified` · queue 5/5 · `--check` PASS exit 0 ·
`cv_route ok=42 missing=0 review=0 pdf_missing=none` · overdue revisits 0 · drafts 39 files /
39 pending / 0 approved / 0 submitted.**

| Status | Count | Δ today |
|---|---|---|
| Live queue (dated, ≤5) | **5** | — (same five, same order) |
| `open` | 39 | — |
| Deferred, dated, above the cap | 6 | — |
| Undated qualifiers (≥70, unrankable) | **20** | — |
| `watch` | **45** | **+1** (Santander CIB Summer Analyst 2028) |
| `killed` | 12 | — (Robinhood cohort now covers **12** requisitions, not 11) |
| `closed` | 10 | — |
| `applied` | 1 | — (Jane Street Bridge interest registration, 2026-08-28) |
| `unverified` | 3 | — |

**Open roles by lane:** `s-and-t` 20 · `ai` 4 · `pe-vc` 4 · `corp-dev` 3 · `fit-other` 3 ·
`sales` 3 · **`founder-edge` 2.**

## Sourcing was stopped deliberately, and here is the reason stated plainly

`founder-edge` is still the thinnest lane. The sophomore early-insight wave — his live S&T window —
was checked for gaps and **the peer set is close to saturated**: Goldman Emerging Leaders, Blackstone
Future Leaders, JPMC edYOU, JPMC Fellowship, NY Fed Sophomore, PGIM ×2, Point72 ×3, SIG Discovery,
Morgan Stanley Early Insights, Citi Early ID, Citi Spring Insight, Stifel Sophomore Explorers, Two
Sigma, Citadel Discover, HRT, Five Rings, Bridgewater, Standard Chartered, Deutsche Bank, BMO,
Nomura, Evercore ×2 are all already tracked.

**Three own-portal employers were probed and produced nothing that clears the gate:**

| Employer | Result | Action |
|---|---|---|
| **Wells Fargo** | Workday `{"searchText":"Sophomore"}` → **total 0** (HTTP 200) | Verified absent. No file. |
| **Bank of America** | `/en-us/students/programs` HTTP 200, 187,745 bytes — **programme detail renders client-side**; names *Global Markets* but **no sophomore programme, no dates, no eligibility** | **Fails the gate on 3 of 5 fields.** No file written. `les-00003`: a client-rendered page is an inconclusive fetch, not evidence of absence. **Named as the largest un-probed employer for the next pass — it needs a real browser render, not another fetch.** |
| **Barclays / UBS** | Workday tenant/site IDs wrong (404 / 422) | Inconclusive. Correct the site IDs before re-probing; do not re-try blind. |

> **The doctrine held:** a pass that adds two packets and kills six postings beats one that adds
> eight. This pass killed one cohort member against a fresh requisition, corrected two premises,
> created one flagship watch file, re-verified seven dates, resolved one revisit and deleted four dead countdowns. **It added no
> packets because there were none to add, and it added no roles to a saturated lane just to have a
> number.**

## What is actually in front of him tonight, cheapest first

1. **Dorm Room Fund — ~6 hours.** 25 minutes. If one thing happens today, this.
2. **JPMorganChase edYOU — ~10 minutes.** No cover letter, no essay. **The only `open` role left
   carrying an estimated close date**, and PwC's closure seventeen days inside an estimate is what
   that is worth.
3. **Point72 Academy Coffee Chats — ~6 minutes, no deadline**, and the only posting this board has
   ever carried that names his graduating class in its own title. **Needs the transcript.**

> **The transcript is still the highest-leverage three minutes on this board.**
> `academic_transcript: ASK_KENNETH` since 2026-08-28; it blocks three Point72 items; one unofficial
> PirateNet PDF clears all three permanently.

---

# Next pass — in priority order

1. **Get one application submitted.** Dorm Room Fund closes tonight; edYOU tomorrow. **And pull the
   transcript PDF** — three minutes, unblocks two six-minute items behind it.
2. **Fix `sweep.py` defect 7 — it is now measured, not theorised.** Read `status: killed` out of
   `roles/` so killed cohorts stop consuming the net-new budget. Today it cost the whole budget.
3. **Poll Santander daily.** The **sophomore** window is live now and the prior cycle opened
   **September 29 — twelve days out.** `bin/career/workday.py watch` already does this; confirm it
   is actually scheduled, because the last thing this board discovered about a monitor was that
   nothing was running it.
4. **File Blackstone Future Leaders before BXPE.** The order is load-bearing: one answer on the BXPE
   form is only true once Future Leaders is filed.
5. **Make `packet:` a derived field, or make `--check` fail when it disagrees with the `## Packet`
   body.** Carried; unaddressed. `drafts.py` already computes the truth; nothing compares the two.
6. **Audit every `revisit:` that encodes a sequencing decision** (§6). Garda Mortgages was one; there
   are almost certainly others keyed to a date that is standing in for an outcome.
7. **Build the second surface for the 20 undated qualifiers.** Sixth consecutive pass — a 91, an 87
   and an 85 with finished packets are invisible to the action file purely for lack of a parseable
   date.
8. **Bank of America needs a real browser render** (§7). It is the largest employer with no file,
   and a fetch cannot see it.
9. **Start recruiting the Point72 case-competition team.** Registration closes 2026-10-01 — **14
   days** — and it enters the queue tomorrow. **The form is not the lead time, the team is.**
10. **Use Prudential's other two application slots** — the posting invites three; hunter verified
    one. Same resume, same answers. **On a 09-24 clock.**
11. **Ask Kenneth about Anthropic** (Claude Builder Club closed 09-15): did he submit before it
    closed? Correct `applied:` either way.
12. **Decide the `content.py` line 42 wording.** A cold reader read *"sold on a build fee plus a
    monthly retainer"* as a delivering book of business. Ships on ~30 packets. **Kenneth's call.**
