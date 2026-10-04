---
employer: Truist Securities
role: 2027 Truist Securities - Investment Banking - Summer Analyst Program (Internship) - New York City - Multiple Groups
lane: fit-other
status: killed
term: Summer 2027 (~10 weeks, New York City)
class_years: "\"Scheduled graduation of your final degree by December 2027 – June 2028\""
eligible: no                      # KENNETH OVERRIDE 2026-09-03 - applying regardless of the stated graduation window
location: New York (on-site)
opens: ""
closes: ""
date_confidence: stated
score: 28
score_note: KILLED 2026-10-01 - absent from the employer's own ATS on a second probe (Truist Workday cxs search - R0109960 total=0; "Summer Analyst" total=8 and "2027 Truist Securities" total=2, none of them the IB Summer Analyst NYC req). Never had a first-party source. Score 28 retained for the record; also class-year-blocked (Dec 2027 - Jun 2028 graduation = class of 2028). Do not re-source the 2027 req; a 2028 posting would be a new role.
apply_url: https://truist.wd1.myworkdayjobs.com/Careers/job/New-York-NY/XMLNAME-2027-Truist-Securities---Investment-Banking---Summer-Analyst-Program--Internship----New-York-City---Multiple-Groups_R0109960
source_urls: []
lead_urls:
  - https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/4462440959
crm_link: ""
packet: none
cv_variant: "IB"
sourced: 2026-09-03
applied: ""
revisit: ""
---

# Truist Securities — IB Summer Analyst 2027, New York

## Why this fits (or doesn't)

Generalist IB summer analyst across FIG / Financial Sponsors / Healthcare / Life Sciences /
Industrials & Services / Technology, New York only. Lane is `fit-other` — IB is adjacent to the
S&T target, not on it — but the healthcare group and the Acquisition Network sourcing rep make it
a reasonable 2028-cycle application. **Not this cycle:** *"Minimum Requirements: Scheduled
graduation of your final degree by December 2027 – June 2028."*

## Eligibility check

Class of 2028 required. **No.** Work authorization: Truist will not sponsor anything — not a
factor for him (profile.yml: authorized, no sponsorship).

## Log

- 2026-09-03 — Surfaced by the LinkedIn "Finance Intern" alert (job 4462440959). Eligibility
  quoted verbatim from the guest API description. Watch, revisit 2027-08-01.

- 2026-09-03 (later) — **Kenneth override:** "apply to anything regardless of the graduation date because if I can do the work that's all that matters." Status forced to open; eligibility line kept verbatim so the board still shows what the posting says. Packet = the FINANCE resume + the profile.yml answer sheet; no letter unless the portal asks.

- 2026-09-16 — **`open` → `unverified`, and `packet: drafted` → `packet: none`. This role never
  cleared the five-field gate and has been sitting on the board as `open` for thirteen days anyway.**

  Its only `source_url` was `linkedin.com/jobs-guest/jobs/api/jobPosting/4462440959` — an aggregator in
  the source field, which ROLE-SPEC forbids outright. **No page on Truist's own site was ever
  retrieved for it.** Demoted to `lead_urls`; `source_urls` is now honestly empty.

- 2026-09-16 — **What first-party retrieval found today, and what it does and does not prove.**

  | Probe | Result |
  |---|---|
  | `wday/cxs/` requisition endpoint for R0109960 | **403** — a bot wall, and per `les-00003` a statement about the fetch, not the posting |
  | Workday search, `searchText: "R0109960"` | **total = 0** |
  | Workday search, "Summer Analyst" / "Investment Banking" / "2027 Summer" / "Intern" | 4 · 2027 internship programmes surfaced (Consumer & Small Business Banking, Wealth, Risk Management, Out 4 Undergrad pipeline). **None is Truist Securities IB.** |
  | The `apply_url` path itself | HTTP 200, 6,520 bytes |

  **The 6,520-byte response is the one that needed a control, and it got one.** A *known-live* Truist
  requisition (2027 Wealth Internship Program, R0118659, present in the search index) returns **120
  bytes** from the same fetcher; a **deliberately fabricated** requisition path returns **115 bytes**.
  So byte-size separates nothing here — and 6,520 matches neither the live control nor the dead one.

  **What that supports:** the requisition is not in Truist's own index under its own req id. **What it
  does not support:** the claim that it closed. The board's own standard from the PwC finding on
  2026-09-15 is that *an HTTP 200 carrying the employer's own sentence* is a statement about the
  posting — and no such sentence exists here. **So this is `unverified`, not `closed`.** The
  distinction is the difference between "we know it ended" and "we cannot see it", and only one of
  those is a fact.

- 2026-09-16 — **No packet, and the class-year override does not change that.** Kenneth's 2026-09-03
  instruction is to apply regardless of a stated graduation window — it is not an instruction to write
  an application against a posting nobody can read. **A packet needs a posting.** `revisit: 2026-09-30`
  to re-probe the index once; if it is still absent it goes to `killed` with "absent from the
  employer's own ATS" as the recorded reason, and it does not come back.
- 2026-10-01 — revisit due 09-30 was missed by the 09-30 pass. Not re-fetched this pass (score 28, class-of-2028 seat, unverified; deadline work took priority). Re-dated to 2026-10-08. No change in status.
- 2026-10-01 — revisit: **killed — absent from the employer's own ATS, as the 09-16 entry pre-committed.** Re-probed Truist's Workday index (`truist.wd1.myworkdayjobs.com/wday/cxs/truist/Careers/jobs`): req-id `R0109960` returns `total 0`; `"Summer Analyst"` returns 8 jobs and `"2027 Truist Securities"` returns 2 — the only Truist Securities IB intern req live is *"2027 Truist Securities - Investment Banking - Summer Associate Program (Internship) - Houston - Energy (MBA)"* (posted 2 days ago), an MBA seat and not his. No first-party source ever existed for this file. `status: killed`, `revisit: ""`. Do not re-source the 2027 req.
