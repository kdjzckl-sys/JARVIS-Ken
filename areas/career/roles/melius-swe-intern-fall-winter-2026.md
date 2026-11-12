---
employer: Melius
role: Software Engineering Intern [Fall/Winter 2026]
lane: ai
status: closed
term: Fall/Winter 2026
class_years: "stated: none on class year. BUT a degree gate IS stated: \"Are pursuing a degree in CS (or equivalent)\". Also a demonstrated-artifact bar: \"have built something real: a side project people actually used, open source contributions, a previous internship where you shipped.\""
eligible: unclear
location: New York City — "In-person in NYC"
seat: nyc
seat_note: "In-person in NYC"
opens: rolling
closes: rolling
date_confidence: stated
score: 59
score_note: Stack match is genuine and the comp is real, but it is a full-time-equivalent in-person NYC seat running DURING his sophomore fall semester — logistics is the disqualifier, same class of finding as Scale AI.
apply_url: https://jobs.ashbyhq.com/melius/6a944911-dbbf-44c7-ba52-7866f7b433cf
source_urls:
  - https://api.ashbyhq.com/posting-api/job-board/melius
lead_urls: []
crm_link: ""
packet: none
cv_variant: "AI FOUNDER"
sourced: 2026-08-17
applied: ""
revisit: ""
---

# Melius — Software Engineering Intern [Fall/Winter 2026]

## Why this fits (or doesn't)

Found while re-verifying the Spring/Summer 2027 Melius requisition — Melius is running **two**
intern requisitions simultaneously, and this board only had one.

On paper the technical fit is the best in the `ai` lane: the stack is **Next.js, NestJS,
Postgres, and an agent/model orchestration layer**, and the posting asks for people who "have
played with LLMs beyond the chat box. Tool-calling, agent frameworks." Kenneth ships exactly
this, commercially, today, at Auctus. The comp is real and stated: **"$8500 monthly salary,"
"$2500 monthly stipend for housing," "$70 per diem for meals."**

**It still scores 59, and the reason is the calendar, not the fit.** This is a Fall/Winter 2026
seat — meaning it runs *during* his sophomore fall semester — and the posting is unusually
explicit that it is not a part-time arrangement: **"This is not a 'summer project' internship.
Expect to be treated exactly as a full time engineer would be from the first day."** Plus
**"In-person in NYC."** A full-time-equivalent in-person New York engineering job is not
compatible with a full-time sophomore courseload at Seton Hall, two operating companies, and an
existing M&A internship.

That is the same class of finding that took Scale AI from 74 to 58 — a logistics fact the board
would otherwise be tempted to treat as an open question rather than a disqualifier.

## Eligibility check

**No class year and no graduation window are stated.** Per this board's earned rule, that is
*not* the end of the eligibility read.

**Two gates ARE stated, and both cut against him:**

1. **Degree gate — "Are pursuing a degree in CS (or equivalent)."** Kenneth is **BS Mathematical
   Finance.** "Or equivalent" is the joint, and Math Finance is an argument rather than a match.
   Recorded explicitly.
2. **Artifact gate — "have built something real: a side project people actually used, open
   source contributions, a previous internship where you shipped."** He has genuinely built real
   things. **He has no public link to any of them.** This posting states the board's standing
   portfolio blocker as a literal screening criterion, for the second Melius requisition running.

## Referral path

**None in CRM.** 101 contact files grepped for Melius, General Catalyst, Vine Ventures, Genius
Ventures and Antifund (the posting's named backers). Zero hits.

## Packet

None. Score 59 → `watch`, below the 70 packet threshold. No packet is written for a role whose
own logistics disqualify it.

## Log

- 2026-08-17 — **Sourced** via the Melius Ashby posting API while re-verifying the Spring/Summer
  2027 requisition. Scored **59** → `watch`. Recorded so no future pass re-sources it and
  over-scores it on the stack match: **the seat is a full-time-equivalent in-person NYC role
  during his fall semester.** Degree gate and artifact gate both recorded explicitly.
  `revisit: 2027-04-01` — if Melius runs a Fall/Winter 2027 cycle it lands after he has more
  runway, but the semester conflict is structural and will likely recur.
- 2026-10-16 - seat gate (Kenneth 10-16, NY only): seat=nyc (In-person in NYC).
- 2026-10-27 — hunter daily (late re-fire): CLOSED: apply URL 404s (06:30 sweep) and the posting is absent from the Melius Ashby board API on re-check. The Fall/Winter 2026 term is under way; no successor posting.
- 2026-11-12 — Sweep FAIL 404 (case 2, already closed). Re-confirmed: jobs.ashbyhq.com/melius/6a944911-dbbf-44c7-ba52-7866f7b433cf returns HTTP 404. api.ashbyhq.com/posting-api/job-board/melius lists 5 jobs: Member of Technical Staff, Member of Growth Staff, Member of Creative Staff, Account Executive and Sales Development Rep. There is no SWE intern among them. The sweep kept flagging this closed role because its status was written as `"closed"` with quotes, and boards.py `cmd_verify` compares the raw token, so `"closed"` != `closed` and the role was never skipped. I unquoted it to `status: closed`, which is the same YAML value. No packet was drafted (packet: none).
