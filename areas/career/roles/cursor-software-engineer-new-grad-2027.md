---
employer: Anysphere, Inc. (Cursor)
role: "Software Engineer, New Grad 2027"
lane: ai
status: killed
term: Full-time new-graduate role, start 2027
class_years: "Verbatim from the requisition: \"You may be a fit if: You're graduating in Spring 2027 (CS, software engineering, computer engineering, or a related technical field).\""
eligible: no
location: San Francisco
opens: ""
closes: ""
date_confidence: stated
score: 18
score_note: "Eligibility 0/35 - HARD BLOCK, stated verbatim: \"You're graduating in Spring 2027.\" Kenneth graduates May 2029, two full years out, and this is a full-time new-grad seat, not an internship that recurs on a cycle he will age into. Edge fit 8/25 - he ships production software, but the stated field gate is \"CS, software engineering, computer engineering, or a related technical field\" and BS Mathematical Finance is a stretch of that phrase, not a match. Career vector 4/20 - an SF software-engineering seat is orthogonal to an S&T compass. Timing 5/10, logistics 1/10 (San Francisco, and a full-time role is incompatible with a sophomore courseload by construction). TOTAL 18 -> KILLED, not watched."
apply_url: https://jobs.ashbyhq.com/cursor/d0e5b41d-84ab-4887-bd3a-55589b11dd7b
source_urls:
  - https://api.ashbyhq.com/posting-api/job-board/cursor
  - https://jobs.ashbyhq.com/cursor/d0e5b41d-84ab-4887-bd3a-55589b11dd7b
lead_urls: []
crm_link: ""
packet: none
cv_variant: "AI FOUNDER"
ats: ""
reviewed: ""
sourced: 2026-09-10
applied: ""
revisit: ""
---

# Anysphere (Cursor) — Software Engineer, New Grad 2027

> ## KILLED ON SOURCING DAY. Blocked on three independent axes, each one sufficient.
>
> **This was the sweep's only net-new posting on 2026-09-10.** It is recorded as a kill rather than
> dropped, so that no future sweep re-surfaces it and no future pass spends tokens rediscovering it.

## Why this fits (or doesn't)

**It doesn't, and the class year alone settles it.** Verbatim from Anysphere's own Ashby
requisition:

> *"You may be a fit if: **You're graduating in Spring 2027** (CS, software engineering, computer
> engineering, or a related technical field). You've already built something great — an app, OSS,
> or shipped product we can look at."*

**Kenneth graduates May 2029.** The gate is not a preference sentence buried in a nice-to-have list;
it is the first clause of the fit criteria.

**Three blocks, not one, which is why this is `killed` and not `watch`:**

| Axis | Stated | Kenneth | Verdict |
|---|---|---|---|
| **Class year** | *"graduating in Spring 2027"* | May **2029** | **Hard block — two years out** |
| **Field** | *"CS, software engineering, computer engineering, or a related technical field"* | BS **Mathematical Finance** | Stretch at best; not stated as covered |
| **Location / commitment** | **San Francisco**, full-time | NJ/NY, full-time sophomore courseload | **Structurally impossible** |

**And the second sentence of that quote is the honest sting.** *"You've already built something
great — an app, OSS, or shipped product we can look at"* is a bar Kenneth genuinely clears — eight
shipped systems. **This is a posting that selects on exactly his edge and excludes him on a field he
cannot change for two years.** Worth naming rather than glossing: the AI lane is where he is
strongest, and it is still possible to be blocked in it.

## Eligibility check

**No, this cycle, and no future cycle of this requisition.**

**A "New Grad 2027" full-time seat is not an internship that reopens on a rolling class-year
schedule he ages into.** His equivalent would be a hypothetical "New Grad 2029" posting, which does
not exist, would open in ~2028, and would still be an SF software-engineering role rather than a
markets seat. **There is nothing here to calendar**, which is precisely why it gets no `revisit:`
date — a `revisit:` on this would be the "monitor that nobody reads" failure in miniature.

**Recorded so this is never re-sourced:** Anysphere's Ashby board carried **128 live postings** on
2026-09-10. Enumerated via the public posting API; **the only student/new-grad seat among them is
this one.** Every other role is senior/experienced-hire or GTM leadership (multiple "Regional Vice
President" seats). **There is no Cursor internship and no sophomore programme.**

> **Note on `cursor-ambassadors.md`, which is a DIFFERENT and still-open item.** Cursor's Ambassadors
> programme (score 77, rolling, no packet) is class-agnostic and remains a live `open` role. **This
> kill applies only to the Software Engineer New Grad 2027 requisition. Do not let the shared
> employer name retire the ambassador item.**

## Referral path

**None in CRM at Anysphere or Cursor** (`areas/network/contacts/`, 197 files, checked 2026-09-10).
**Moot — no referral overcomes a stated graduation-year gate**, and generating one would add to
extro's unsent pile for a role he cannot hold.

## Packet

**None, and none will be written.** `score: 18` is far below the 70 bar, and a packet against a
posting he is ineligible for is the exact waste this board exists to prevent.

## Log
- 2026-09-10 — **Sourced as the single net-new posting from `bin/career/sweep.py` (06:33, Class C).**
- 2026-09-10 — **Verified first-party via Ashby's public posting API** (`api.ashbyhq.com/posting-api/
  job-board/cursor`, 128 postings). **`jobs.ashbyhq.com` renders as an empty JS shell to WebFetch** —
  an inconclusive fetch, not a dead page — **and the JSON API is the first-party path around it.**
  Same method class as Workday's `/wday/cxs/`: the ATS API is retrievable when the rendered page is
  not.
- 2026-09-10 — **KILLED at 18.** Class-year block quoted verbatim, plus a field gate and a
  geography/commitment block. **Reason recorded so no future pass re-sources it** (ROLE-SPEC:
  "killed stays killed").
- 2026-09-10 — **Encoding note for the next pass:** the Ashby JSON must be read as UTF-8 explicitly.
  Python on this box defaults to cp1252 and throws `UnicodeDecodeError` partway through the payload,
  which on a careless run looks like a truncated or malformed board rather than a decode failure.
