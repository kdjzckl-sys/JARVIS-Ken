---
employer: Deutsche Bank AG (Deutsche Bank UK — EMEA Early Careers)
role: Fixed Income and Currencies Virtual Spotlight Event · Investment Banking and Capital Markets Virtual Spotlight
lane: s-and-t
status: closed
term: Two one-hour virtual events, both 2026-09-15
class_years: "FIC: \"The event is designed for students graduating between 2027 – 2029, but open to all.\" · IBCM: \"This event is designed for students graduating between 2027 and 2029, but all students interested in learning more about Investment Banking & Capital Markets are welcome to attend.\" — both verbatim. He graduates May 2029, INSIDE the stated window."
eligible: yes
location: Virtual — Microsoft Teams. **Region UK / country United Kingdom in DB's own feed metadata.**
opens: ""
closes: 2026-09-15
date_confidence: stated
score: 58
score_note: "Eligibility 28/35 — the graduation window 2027-2029 contains him verbatim and it is explicitly 'open to all', so nothing bars him; docked because this is DB's UK/EMEA early-careers surface (region=UK in the feed) feeding a Spring Insight Week / UK graduate pipeline, so attending does NOT put him into the US Summer 2028 process he actually wants. Career vector 12/20 — the FIC session is literally 'Sales, Trading, Structuring or Financing', which is the closest any event on this board sits to his compass, and hearing desk-level content plus recruiter application tips has real value even from the wrong geography. Edge fit 5/25 — a webinar selects for nothing. Logistics 5/10 — 17:00 UKT is 12:00pm ET on a Tuesday, i.e. squarely inside a sophomore class day. Timing 8/10. WATCH, not queue: 58 is below the 70 bar and it would be dishonest to give a UK-pipeline webinar a slot over a US application."
apply_url: https://db.recsolu.com/app/collect/event/6zp4Hj2WcILPRE8Gw5932g
source_urls:
  - https://project-ouroboros-p-pub.s3.amazonaws.com/db/feeds/events.xml
lead_urls: []
crm_link: ""
packet: none
cv_variant: "FINANCE"
ats: ""
reviewed: ""
sourced: 2026-09-07
applied: ""
revisit: ""
---

# Deutsche Bank (UK) — FIC and IBCM Virtual Spotlight Events

## Why this fits (or doesn't)

**The FIC session is the closest thing to Sales & Trading that this board has surfaced as an
open, dated, class-year-eligible event** — verbatim, *"Whether it's in Sales, Trading, Structuring
or Financing there is something for everyone"*, with employees covering *"their day-to-day roles,
the structure and products of Fixed Income and Currencies"* and a recruiter giving *"top tips for
navigating the application process and assessment centre."*

**And then the metadata caps it.** Both Spotlights carry `region: UK` and `country: United
Kingdom` in DB's own feed. The give-away in the copy is *"Spring Insight Week"* — a UK
construct, not a US one — and the stated time, *"17:00 – 18:00 UKT."*

**So the honest read:** he is *allowed* to attend (both say "open to all", and his 2029 graduation
sits inside the stated 2027–2029 window), and the content is genuinely on his compass. But
**attending does not enter him into the US Summer 2028 FIC process**, which is the thing he
actually needs, and which DB runs through its US campus visits and its US Early Careers team.
**This is an hour of good information from the wrong geography.** 58 → `watch`. It does not take
a queue slot from a US application, and this file exists so a future pass does not re-source it
and mistake it for a US S&T opening.

> ### ⚠ A date discrepancy inside Deutsche Bank's own record, resolved but recorded
>
> The FIC event's description body reads **"Date: Tuesday 15 September 2025"** while the feed's
> structured `event_start_date_time` is **2026-09-15**.
>
> **Resolved in favour of 2026 on the weekday, not on preference:** 15 September **2026 is a
> Tuesday**; 15 September **2025 was a Monday**. The body's stated weekday agrees with the 2026
> date and contradicts its own printed year, so the "2025" is stale copy carried over from the
> prior cycle.
>
> **This is the May-2022-read-as-May-2026 failure class showing up in an employer's own copy
> rather than in a summarizer**, and the weekday cross-check is what caught it. Worth doing on
> every stated date that carries a day name.

## Eligibility check

Class of 2029, graduating **May 2029**, entering sophomore year.

Both events state a graduation window of **2027–2029** and both add that they are open to
students outside it. **May 2029 is inside the window as written.** He is not class-year-blocked
here — the cap is geography and pipeline relevance, not eligibility, and those are scored
separately rather than dressed up as an eligibility failure.

## Referral path

**None in CRM.** No Deutsche Bank contact in `areas/network/contacts/`.

## Log
- 2026-09-07 — Sourced first-party from DB's own events feed while re-verifying the Insight
  Series. Both Spotlights recorded in one file because they are the same programme family on the
  same day with identical eligibility language. Scored 58 → `watch`; **no packet, by rule.**
  Region UK captured explicitly so no future pass promotes this as a US S&T opening. Date
  discrepancy in DB's own copy resolved by weekday cross-check and recorded above.

- 2026-09-08 (JARVIS) — **`apply_url` upgraded http:// -> https://, and it was never drift.** The sweep has reported this file as `[FAIL] REFUSED_SSRF` every run. That code is `bin/career/boards.py`'s own SSRF gate refusing a non-https scheme — **a fact about the URL we stored, not about the employer's page.** The identical URL returns **200 over https**, verified today. Three Deutsche Bank files carried this, so 3 of the 4 daily "URL drift" alarms were our own guard, reported as the posting's failure. A checker that cries wolf three times out of four is a checker nobody reads.
- 2026-09-14 - **`revisit` was due today and is answered: NO CHANGE, and it stays `watch`.** This is
  the **UK** Spotlight series; the board carries it at score 58 for that reason, and 2026-09-15 is
  tomorrow. **Nothing about a UK insight event becomes actionable for a New Jersey sophomore in 24
  hours.** Not re-fetched this pass - a first-party re-check would cost a request to change nothing,
  and the item is one day from expiring on its own. `revisit` cleared; it closes 2026-09-15 and will
  fall out of the dated set by itself.
- 2026-09-15 - **`closes: 2026-09-15` is TODAY, so the item expires by its own clock. `status: watch`
  -> `closed`, `revisit` cleared.** No re-fetch: this is the **UK** Spotlight series, it scored 58 for
  exactly that reason, and a first-party request on its last day could only confirm a date the board
  already holds first-party. **Nothing is being asserted about whether the event ran** - only that the
  board's stated window ends today and the item leaves the dated set.
