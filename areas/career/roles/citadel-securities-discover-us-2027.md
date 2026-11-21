---
employer: Citadel Securities
role: "Discover Citadel Securities - US [title from first-party search index; page not rendered]"
lane: s-and-t
status: unverified
term: "Early April 2027 (one event)"
class_years: "first-party snippet (not rendered): 'Must be a first-year or second-year to apply (December 2028 - June 2030 graduation date)'"
eligible: "yes"
location: "New York (per first-party snippet)"
seat: nyc
seat_note: "New York, in person (snippet)"
pay: "unverified (stated: none; insight program, exempt from the paid rule)"
opens: ""
closes: 2027-03-05
date_confidence: estimated
score: 0
score_note: "UNVERIFIED, 0 by rule: citadelsecurities.com 403s to fetch, so every fact here is a search-index snippet of the first-party page, not a retrieval. On those facts it would score ~85: eligibility 35 (May 2029 sits inside Dec 2028 - Jun 2030), vector 20 (the top US market maker, NYC), edge 12, timing 10 (March 5 deadline), logistics 8. date_confidence stays estimated until the page is read."
apply_url: https://www.citadelsecurities.com/careers/programs-and-events/discover-citadel-securities/apply/
source_urls: []
lead_urls:
  - https://www.citadelsecurities.com/careers/programs-and-events/discover-citadel-securities/
  - https://www.citadelsecurities.com/careers/programs-and-events/discover-citadel-securities/apply/
  - https://www.extern.com/post/sophomore-internships-2027-guide
crm_link: ""
packet: none
cv_variant: "S&T"
ats: ""
reviewed: ""
sourced: 2026-10-27
applied: ""
revisit: 2026-12-01
program: insight
track_class: st
---

# Citadel Securities - Discover Citadel Securities (US, 2027)

## Why this fits (or doesn't)
A first- and second-year markets event at the top US market maker, in New York, whose 2027 window
(December 2028 - June 2030 grads) contains his May 2029 graduation. The 2026 cycle used Dec 2027 - Jun 2029.
Don't mix the two up. Strongest S&T insight fit on the board after JPM Markets, but nothing is read first-party.

## Eligibility check
Eligible on the snippet: first- or second-year, grad between Dec 2028 and Jun 2030. A resume with cumulative GPA
is required (snippet).

## Referral path
None in CRM.

## Packet
None. Unverified. The March 5 deadline leaves time. Kenneth: open the program page in your own browser once; if it
renders the 2027 dates, tell hunter and the packet gets built that day.

## Log
- 2026-10-27 - Sourced (hunter scan, verification sweep). First-party pages 403 to WebFetch; facts from
  allowed-domain search snippets of citadelsecurities.com: "Apply For Discover Citadel Securities - US",
  "December 2028 - June 2030 graduation date", "Application Deadline: March 5, 2027", notified by March 12, event
  "Early April 2027". Lead (extern) agrees on March 5. Unverified, revisit 12-01.
- 2026-11-08 (hunter): re-probed both the program page and the /apply/ page; both still return HTTP 403 to the fetcher (WebFetch and a plain GET), so NOT retrieved and still unverified. No portal or browser automation used, by rule. Gate: pass on the rules (st track, NYC, insight exempt from pay, eligible on either graduation window quoted across Citadel pages: Dec 2028 - Jun 2030 this cycle, Dec 2027 - Jun 2029 last cycle). Search-index snippet of the apply page adds: undergraduates in good standing, 18+, attending a school in the US, territories, DC or Canada; US/DC/Canada applicants considered only for the US event. All still snippet-grade. Unchanged: closes 2027-03-05 (estimated), notified 2027-03-12. Hong Kong / London / Singapore editions exist but are not NYC.
- 2026-11-08 (hunter): NEW LEAD, not filed: snippet of Citadel Securities Spark (separate sophomore program) shows a U.S. deadline of February 9, 2027 and "graduating in winter 2028 or spring 2029", which would contain May 2029. Unretrieved (same 403), so no role file; the next sweep should check whether `citadel-securities-spark` already exists before sourcing.
- 2026-11-12 — Sweep FAIL 403 (case 3): bot/login wall, not closure evidence. I re-checked the /apply/ page with a plain GET under the sweep UA and again under a browser UA. Both returned HTTP 403, so the page is still not retrieved. Alternate first-party confirmation: citadelsecurities.com/sitemap_index.xml and page-sitemap.xml both return HTTP 200, and page-sitemap.xml lists https://www.citadelsecurities.com/careers/programs-and-events/discover-citadel-securities/apply/ with `<lastmod>2026-10-23T14:22:23+00:00</lastmod>`, alongside the hong-kong, singapore and emea-apply editions. That proves the page exists and was updated on 10-23. It does not verify any content. Status stays unverified, closes 2027-03-05 (estimated) unchanged, apply_url unchanged.
- 2026-11-21 (hunter verify): Both URLs (/apply/ and the program page) still HTTP 403 to WebFetch. Not retrieved, so status stays unverified and score stays 0 by rule. New today: a site-restricted search (citadelsecurities.com only) returns the /apply/ page's indexed text agreeing with every fact on file: "Application Deadline: March 5, 2027", selected attendees notified by March 12, 2027, in person in New York, early April 2027, undergraduates at a school in the 50 states, territories, DC or Canada, "expected graduation date between December 2028 and June 2030". May 2029 is inside. Other regions differ (EMEA/Singapore Jan 29, HK/India Feb 14). Gate: pass on the rules (st track, NYC, insight exempt from pay, eligible). Blocker unchanged: one human page-open in Kenneth's own browser to confirm the form is live; packet gets built that day (S&T variant). No portal touched. closes 2027-03-05 (estimated) unchanged; revisit 2026-12-01 unchanged. Lead noted, not filed: Citadel Securities Spark US, Feb 9 2027 deadline, rolling review (snippet).
