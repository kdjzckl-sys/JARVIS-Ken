---
employer: "BNY"
role: "2027 BNY Summer Internship Program - Trading (New York, NY)"
lane: s-and-t
status: unverified
term: "Summer 2027, 10-week internship (no start or end dates on the req)"
class_years: "\"Graduating in Dec 2027 or May 2028 (U.S.)\"; \"Minimum cumulative GPA of 3.0 or better\"; \"Does not require sponsorship for employment visa status (now or in the future)\" (BNY Oracle req 81350). bny.com internship page: \"graduating between December 2027 and May 2028 with limited opportunities for those graduating August 2028\"."
eligible: no
location: "New York, NY, United States (hybrid)"
seat: nyc
seat_note: "Req 81350 PrimaryLocation \"New York, NY, United States\", WorkplaceType Hybrid"
housing: unverified
housing_note: ""
work_mode: hybrid
pay: paid
pay_note: "\"The base salary for this position is expected to be between $52,000 and $95,000 per year at the commencement of employment.\" (req 81350; annualized, roughly $25/hr at the floor)"
opens: 2026-08-24
closes: ""
date_confidence: estimated
score: 34
score_note: "Eligibility 0/35 (class-year miss, verbatim). Edge 12, vector 10 (Trading Execution/CIO Practice: trade support, transaction processing, operational controls, reconciliations; middle-office leaning, not sales or trading desk), timing 3 (req not externally posted: no posted start date and absent from BNY's own job search on 11-21), logistics 9 (NYC hybrid, paid). Held at unverified, not killed: the class-year zero is not a kill reason, and liveness is unconfirmed rather than disproven."
apply_url: "https://eofe.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/job/81350"
source_urls:
  - "https://eofe.fa.us2.oraclecloud.com/hcmRestApi/resources/latest/recruitingCEJobRequisitionDetails?expand=all&onlyData=true&finder=ById;Id=%2281350%22,siteNumber=CX_1001"
  - https://www.bny.com/corporate/global/en/about-us/careers/students/internship-program.html
lead_urls:
  - https://app.joinrunway.io/explore/job/cmt7jwzwr000r8338v40iibj4
crm_link: "areas/network/contacts/harry-moumdjian.md"
packet: none
cv_variant: "S&T"
ats: ""
reviewed: ""
sourced: 2026-11-21
applied: ""
revisit: ""
---

# BNY — 2027 BNY Summer Internship Program - Trading (New York, NY)

## Why this fits (or doesn't)
The title says Trading, the content says operations. BNY's own req text puts it in the "Trading Execution/CIO Practice" with "trade support, transaction processing, operational controls, client servicing and process improvement", plus monitoring trade activity and reconciliations. That is a middle-office seat at a custody bank, not a desk. It is paid (stated base $52,000 to $95,000 a year) and in New York, hybrid. It is a markets-adjacent credential, weaker than the BNY Global Markets Trading desk that Harry Moumdjian runs sales for.

## Eligibility check
Verbatim, first-party (req 81350): "Graduating in Dec 2027 or May 2028 (U.S.)", "Minimum cumulative GPA of 3.0 or better". Kenneth graduates May 2029. **eligible: no.** Apply regardless of class year is the standing rule; grad date entered as Expected May 2029, never altered.

**Liveness is unconfirmed.** BNY's Oracle detail endpoint returns req 81350 (title, NYC, hybrid, pay), but its `ExternalPostedStartDate` is empty where every live sibling (e.g. 81235 Client Service NYC) shows 2026-08-24. The req is also absent from BNY's own job search: 285 reqs across three keyword searches on 11-21 list every other NYC 2027 Summer Internship req (Client Service, Client Coverage, Risk and Compliance, Audit, Office of the CFO, Engineering x3, People) but not Trading. Most likely pulled or filled. bny.com still says "Applications are now open!" for the program overall.

## Referral path
`areas/network/contacts/harry-moumdjian.md` (MD, Head of Sales, Global Markets Trading, BNY) and `areas/network/contacts/jacob-douglas-walker.md` (Global Investments and Wealth Strategy Summer Analyst, BNY). Harry is the GMT desk, which is the better BNY door than this req. Hand to extro only if Kenneth wants BNY worked; extro's queue is saturated.

## Packet
None. Not packet-eligible while unverified.

## Log
- 2026-11-21 (hunter): Sourced from a Runway lead (aggregator, not a source), whose apply link names BNY Oracle req 81350. Req detail retrieved first-party from BNY's Oracle HCM API: title "2027 BNY Summer Internship Program - Trading (New York, NY)", New York hybrid, eligibility and pay as quoted above. No external posted date, and not returned by BNY's own job search (285 reqs scanned). Candidate page not opened (portal). Simplify's "$25-45.67/hr" not relied on; first-party pay is the annual base quoted. Filed `unverified`, score 34. Gate: ask, Kenneth's call (ops-side trading seat, req likely not live). If he wants it, open the apply_url in a browser: an "expired" or not-found page means kill. cv_variant S&T set from `cv_route.py check` (niche=st, learn.py); seat_gate --check 0 violations.
