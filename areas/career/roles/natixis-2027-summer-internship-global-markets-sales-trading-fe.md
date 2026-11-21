---
employer: "Natixis Corporate & Investment Banking (Americas)"
role: "2027 Summer Internship Program, Global Markets: Sales, Trading and Financial Engineering"
lane: s-and-t
status: unverified
term: "Summer 2027 (10 weeks, per lead; unverified)"
class_years: "UNVERIFIED. Lead (Extern guide): rising juniors, class of 2028; US work authorization with no sponsorship. Natixis Americas careers page, first-party but program-generic: the internship program is for \"rising juniors\"."
eligible: no
location: "New York, NY (per lead; unverified)"
seat: nyc
seat_note: "Lead says New York; the first-party posting would not render"
housing: unverified
housing_note: ""
work_mode: unverified
pay: unverified
pay_note: "Lead only: $43.27/hr (Extern guide). Not stated on any page retrieved first-party."
opens: ""
closes: ""
date_confidence: estimated
score: 45
score_note: "Eligibility 0: rising juniors / class of 2028 (generic first-party line, and the lead says the same). Edge 10. Vector 20: a markets S&T summer seat at a global bank, dead on the compass. Timing 7: the lead says it opened about 11-12 and can close within weeks. Logistics 8: NYC. Unverified, so no packet until confirmed."
apply_url: "https://recrutement.natixis.com/en/job/2027-summer-internship-program-global-markets-sales-trading-and-financial-engineering-2"
source_urls: []
lead_urls:
  - https://www.extern.com/post/natixis-internship-guide
  - https://recrutement.natixis.com/en/job/2027-summer-internship-program-global-markets-sales-trading-and-financial-engineering-2
crm_link: ""
packet: none
cv_variant: "S&T"
ats: ""
reviewed: ""
sourced: 2026-11-21
applied: ""
revisit: ""
last_verified: ""
---

# Natixis CIB — 2027 Summer Internship Program, Global Markets: Sales, Trading and Financial Engineering

## Why this fits (or doesn't)
Natixis's NYC Global Markets summer program, which rotates through two desks. This is exactly the
BBVA Global Markets shape Kenneth applied to on 11-11 despite a class-year miss, so it's the strongest
match to his revealed pattern of the six rows sourced 11-21. The trouble is verification: nothing about
this specific posting has been confirmed first-party.

## Eligibility check
The Natixis Americas careers page (americas.cib.natixis.com/career, retrieved 11-21) describes its
internship program as for "rising juniors". The lead puts this requisition at class of 2028 and says US
work authorization with no sponsorship. He is class of 2029, so `eligible: no`. Under the
apply-regardless-of-class-year rule this would be `open` with a packet once verified. It stays
`unverified` because the posting, pay and open state have no first-party read.

## What was tried on 2026-11-21 (so the next pass doesn't repeat it)
- WebFetch and curl on the job URL both returned only the React shell (`<title>BPCE</title>`).
- The site's WordPress API, `recrutement.natixis.com/app/wp-json/bpce/v1/routes`, lists 376 job routes,
  and **none contains "2027" or "summer"**. The `search/<keyword>/from/0` endpoint returned 0 hits for
  "summer" and nothing matching this program for "2027", "financial-engineering" or "sales-trading".
- The lead says the board hands off to Natixis's Oracle application site, which wasn't reached.
- Possible readings: the route index excludes US/Oracle-handoff jobs, or the req has already come down.
  The board alone can't tell which.

**Gate: ask.** About 60 seconds for Kenneth: open the job URL in his own browser. If it renders and
shows pay, note the pay line, the class-year line and the close date, then this goes to `open`.
Pay must be stated first-party before any packet.

## Referral path
None in CRM.

## Packet
None (unverified; pay unconfirmed first-party).

## Log
- 2026-11-21: sourced from relayed lead. First-party read failed (JS shell; absent from the bpce/v1
  route index and search). Filed unverified, gate ask. Do not re-source; re-verify only.
