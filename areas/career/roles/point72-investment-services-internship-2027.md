---
employer: Point72 Asset Management, L.P.
role: "2027 Investment Services Internship - PIPELINE"
lane: corp-dev
status: watch
term: "10-week summer internship (Summer 2027)"
class_years: "stated: none — the only stated gate is 'Currently pursuing a bachelor's degree'"
eligible: unclear
location: New York, NY / Stamford, CT
seat: nyc
seat_note: "New York or Stamford: select New York"
opens: ""
closes: ""
date_confidence: stated
score: 67
score_note: "Eligibility 26/35 — the posting states NO class-year gate at all, which is why this is a watch and not a class-year kill like every other '2027' seat on this board; capped because the title year plus Point72's own class-gated Academy programmes leave real ambiguity the posting does not resolve. Edge 12/25 and vector 10/20: Investment Services is explicitly the NON-investing half of the firm and he cannot choose his team."
apply_url: https://job-boards.greenhouse.io/point72/jobs/8811167002
source_urls:
  - https://boards-api.greenhouse.io/v1/boards/point72/jobs/8811167002
lead_urls:
  - bin/career/sweep.py 2026-09-19 net-new row
crm_link: ""
packet: none
cv_variant: "BUYSIDE-SELLSIDE"
ats: ""
reviewed: ""
sourced: 2026-09-19
applied: ""
revisit: 2026-12-01
last_verified: 2026-11-01
---

# Point72 — 2027 Investment Services Internship (PIPELINE)

## Why this fits (or doesn't)

One of two net-new rows on today's sweep. Path-exists test run first: `ls roles/ | grep -i point72`
returned two existing files (Coffee Chats, National Case Competition), **neither of which is this
requisition** — so this is genuinely new, not a re-surfaced kill.

It is a **paid 10-week summer internship at a top-tier hedge fund, in New York or Stamford, at
$75,000 prorated**, for the summer after his sophomore year. That is a real opportunity and it
deserved a careful read rather than a dismissal on the "2027" in its title.

**But it is explicitly the non-investing half of the firm.** The posting is candid: *"Our Investment
Services colleagues... support our investment professionals across areas including strategy,
operations, finance, technology, compliance, tax, HR and legal."* The ten teams are Communications,
Compliance, Finance, Operations (Trade Support), Strategic Implementation, Strategy, Regulatory
Reporting, Treasury, Human Capital and Legal. **Three of those are genuinely interesting for him** —
Corporate Strategy (*"a small, multidisciplinary group reporting to the Chief Operating Officer...
new business and special situations"*), Treasury, and Trade Support — but **he does not choose**:
*"you will be considered for a variety of teams based on your interests and experience and our
business needs."*

Scored honestly: the seat is good, the firm is excellent, the function is adjacent to the compass
rather than on it, and a corporate-functions pool that selects for *"strong attention to detail"*
and *"ability to manage multiple tasks and deadlines"* is not selecting for the founder profile
that is his actual edge. **67 — a real watch, not a packet.**

## Eligibility check

**This is the one "2027" posting on this board that does NOT class-year-block him, because it does
not state a class year at all.** The complete stated requirement list, verbatim, retrieved
first-party 2026-09-19:

> *"What's Required — Currently pursuing a bachelor's degree · Interest in the asset management
> industry · Ability to manage multiple tasks and deadlines in a fast-paced environment · Strong
> attention to detail · Strong analytical, writing, verbal communication, and technical skills ·
> Demonstrated ability to work cooperatively with all levels of the team · Demonstrate
> professionalism and integrity in all interactions · Commitment to the highest ethical standards"*

**No graduation window. No class year. No "rising junior."** Per the five-field gate, eligibility is
recorded **as stated** and never inferred, so `class_years: stated: none`.

`eligible: unclear` rather than `yes`, and the reason is stated rather than assumed: **Summer 2027
is his summer** (after sophomore year), but Point72's sibling Academy requisitions on the same
board *do* gate on graduation windows, and a firm that gates its investment programmes and not its
corporate ones may simply be screening informally instead. **The posting does not resolve it and
this board does not guess.**

It is also a **`PIPELINE` requisition** — an evergreen pool rather than a dated opening. That is
why `opens`/`closes` are empty rather than filled with a plausible-looking date: the source
publishes none.

## Referral path

`areas/network/contacts/reha-tutuncu.md` — Head of Portfolio Research, Point72. **Not a referral
path:** `status: cold`, `entry: sourced`, no recorded contact, and the file flags its own email as
an unverified hypothesis. He is also on the investing side, which is not this posting.

## Log
- 2026-09-19 — CREATED as `watch`, score 67. Surfaced by today's sweep as net-new; path-exists test run before any scoring. Read first-party via the Greenhouse job API (8811167002, `updated_at` 2026-09-18T17:01:15-04:00 — genuinely posted yesterday). **Recorded specifically so a future pass does not kill it on the title:** the brief's standing heuristic is that a "2027" seat at a major firm is class-of-2028 and therefore `watch`-never-`apply`, and that heuristic is right nine times in ten — but **this posting states no class year whatsoever**, and the gate requires eligibility to be recorded as stated, never inferred. It is a watch because the function is off-compass and he cannot pick his team, **not** because the class year blocks him. `revisit: 2026-11-01`, by which point the dated non-pipeline Investment Services requisitions should have posted and will carry real windows.
- 2026-09-30 - re-verified: Greenhouse API 8811167002 HTTP 200, live. Sweep TimeoutError was transient.
- 2026-10-16 - seat gate (Kenneth 10-16, NY only): seat=nyc (New York or Stamford: select New York).
- 2026-11-01 20:55 hunter-daily: Greenhouse 8811167002 re-read: live, updated 2026-10-30, 'New York ... Stamford', 'currently pursuing a bachelor's degree', annual base $90,000 prorated. Still no class-year or graduation line. Held at watch 67: a corporate-functions seat, not a desk, so the vector cap stands. Next revisit 11-15.
- 2026-11-15 19:35 ET (hunter daily): Greenhouse 8811167002 HTTP 200, still live, application_deadline null. Held at watch 67, revisit 12-01.
