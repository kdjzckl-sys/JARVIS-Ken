---
employer: Robinhood Markets, Inc.
role: "Summer 2027 Internship class (US) — Crypto Partnership Intern, Crypto Operations Intern, Brokerage Operations Intern, Brokerage Risk Analyst Intern, Futures & Prediction Market Operations Intern, Accounting Intern, People Partner Intern, SWE Intern (Backend/Web/Android)"
lane: fit-other
status: killed
term: Summer 2027
class_years: "Verbatim, and identical across every seat checked: \"expected graduation date of Winter 2027/Summer 2028\""
eligible: no
location: New York, NY · Chicago, IL · Menlo Park, CA · Bellevue, WA
opens: ""
closes: ""
date_confidence: stated
score: 12
score_note: "KILLED 2026-09-14. Eligibility 0/35 — every seat states \"expected graduation date of Winter 2027/Summer 2028\". Kenneth graduates May 2029. This is the class-of-2028 penultimate-summer class wearing a \"Summer 2027\" label, which is exactly the trap ROLE-SPEC's class-year table names. Killed as a COHORT so no future pass re-sources eleven individual requisitions one at a time."
apply_url: ""
source_urls:
  - https://boards-api.greenhouse.io/v1/boards/robinhood/jobs/8193710
  - https://boards-api.greenhouse.io/v1/boards/robinhood/jobs/8193484
  - https://boards-api.greenhouse.io/v1/boards/robinhood/jobs/8198223
lead_urls: []
crm_link: ""
packet: none
cv_variant: "S&T"
ats: ""
reviewed: ""
sourced: 2026-09-14
applied: ""
revisit: 2028-08-01
---

# Robinhood Markets, Inc. — Summer 2027 US internship class

## Why this fits (or doesn't)

It doesn't, and the reason is worth recording once rather than eleven times.

Robinhood's Summer 2027 intern class is **eleven-plus US requisitions**, several of them in New York
and several of them squarely on Kenneth's interests — *Crypto Partnership Intern* is business
development at a brokerage, *Crypto Operations* and *Brokerage Operations* are markets-adjacent ops,
*Brokerage Risk Analyst* explicitly wants Finance or Data Science students. On title alone this is
the most attractive net-new cohort the manual sweep surfaced.

**Every one of them is gated to the wrong class year.**

## Eligibility check

Retrieved first-party from Robinhood's own Greenhouse board API on 2026-09-14 (`updated_at`
2026-09-14T08:00:09-04:00 — these are live, current postings, not stale ones):

> **Crypto Partnership Intern (Summer 2027), New York, NY:** *"Currently enrolled in an
> undergraduate or graduate program in Business, Finance, Economics, Computer Science, or a related
> field with an expected graduation date of **Winter 2027/Summer 2028**"*
>
> **Crypto Operations Intern (Summer 2027), New York, NY:** *"Currently pursuing an undergraduate
> degree in Business, Data Science, Information Systems, Finance, Economics, or a related analytical
> field with an expected graduation date of **Winter 2027/Summer 2028**"*
>
> **Brokerage Risk Analyst Intern (Summer 2027), Chicago, IL:** *"…with an expected graduation date
> of **Winter 2027/Summer 2028**"*

Kenneth graduates **May 2029**. He is outside the stated window by a full year, in the direction
that cannot be argued.

> ### The generalisable finding, and it is the point of this file
>
> **A posting titled "Summer 2027 Intern" is, at most firms, the class-of-2028 penultimate summer.**
> Robinhood's own language makes it explicit: the students they want for Summer 2027 graduate in
> Winter 2027 or Summer 2028 — current juniors. Kenneth's Summer 2027 seats do not come from the
> general intern class at all. They come from **sophomore-specific programmes** (NY Fed Sophomore
> Career Exploration, PGIM's sophomore externships, Stifel Sophomore Explorers) and from the rare
> posting whose graduation window runs late enough to contain May 2029 — Prudential FIP is the only
> one on this board that does.
>
> His equivalent Robinhood seat is the **Summer 2029** class, posted in 2028. `revisit: 2028-08-01`.

## Referral path

None in CRM.

## Log
- 2026-09-14 — **Sourced manually** from Robinhood's Greenhouse board API after `bin/career/sweep.py`
  returned a false zero across all 25 boards. Eleven US student requisitions surfaced.
- 2026-09-14 — **KILLED as a cohort, eligibility 0/35.** Three requisitions read first-party; all
  three carry the identical *"Winter 2027/Summer 2028"* graduation gate. Recorded once so no future
  pass spends tokens rediscovering eleven separate dead ends. `revisit: 2028-08-01` for the Summer
  2029 class.
- 2026-09-17 - **THE KILL HELD AGAINST A FRESH REQUISITION, AND THE SWEEP'S "NET-NEW 1" WAS A
  FALSE POSITIVE.** `bin/career/sweep.py` reported today's only net-new posting across 25 boards
  and 5,823 listings as **Robinhood - "Security Risk Management Intern (Summer 2027)", Menlo Park,
  CA, Greenhouse req `8207970`.** It is a twelfth member of the cohort this file killed on 09-14.

  **Read first-party before trusting the kill** (`boards-api.greenhouse.io/v1/boards/robinhood/jobs/8207970`,
  HTTP 200, 12,545 bytes, `updated_at` 2026-09-17T11:29:41-04:00 - genuinely posted today),
  verbatim:
  > *"Currently pursuing a Bachelor's or Master's degree in Computer Science, Cybersecurity, or
  > Business Information Systems (rising junior/senior preferred) with a **graduation date of
  > Winter 2027 or Spring 2028**"*

  **Identical gate to the other eleven, one cycle's wording apart, and it excludes him by a full
  year.** Three further disqualifiers stack on top, and they are why this is a `killed` and not a
  class-year `watch` with a revisit: the degree gate is **CS / Cybersecurity / Business Information
  Systems** and he reads Mathematical Finance; the seat is **Menlo Park, CA**; and the function is
  information-security governance, which touches no lane on this board. Scored on its own terms -
  eligibility **0/35**, edge 2/25, vector 1/20, timing 8/10, logistics 0/10 = **11**, below the
  cohort's own 12. **The cohort kill stands and now covers twelve requisitions.**

  > ### The finding is about the sweep, not about Robinhood.
  > **`sweep.py` does not read `status: killed` out of `areas/career/roles/`, so a killed cohort
  > re-surfaces as net-new every time the employer posts another requisition into it.** That is
  > defect 7 on yesterday's next-pass list - *"read `status: killed` out of `roles/` so killed
  > cohorts stop re-surfacing as net-new"* - **observed in production one day after it was written
  > down, and it consumed this pass's entire net-new budget.** The board's one net-new row today
  > was a role it had already decided and recorded.
  >
  > **The two-second path-exists test caught it** (`ls roles/ | grep -i robinhood`) before a single
  > token went into re-scoring it from scratch - the test adopted yesterday after the Z Fellows
  > overwrite. **It has now paid for itself twice in one pass** (see also
  > `santander-cib-sophomore-summer-analyst.md`). It is what makes "killed stays killed"
  > enforceable rather than aspirational, and it is cheap enough to run before every single write.
