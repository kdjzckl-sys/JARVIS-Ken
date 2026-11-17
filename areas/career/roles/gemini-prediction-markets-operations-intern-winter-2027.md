---
employer: Gemini
role: "Prediction Markets Operations Intern (Winter 2027)"
lane: s-and-t
status: applied
term: "Spring semester 2027: January to April 2027, 3 days a week in person (in-semester, part-time)"
class_years: "stated: none ('Currently pursuing a Bachelor's, Associate's, or Master's degree.')"
eligible: "yes"
location: New York, NY (hybrid; 'semester long internship program with 3 days a week in person at our New York City, NY office from January to April 2027')
seat: nyc
seat_note: "'3 days a week in person at our New York City, NY office' (Greenhouse 8240204, read 2026-10-20)"
opens: 2026-10-02
closes: ""
date_confidence: stated
score: 81
score_note: "Eligibility 35/35: any current degree student. Edge 17/25: contract research, authoritative resolution sources and pre-launch QA; his Fed model (point-in-time vintages, futures benchmark), the Auctus evidence gate and 70-100 invoices a day in SHU Accounts Payable are the same discipline. Vector 14/20: event contracts are a markets product and the team works with liquidity partners, but this is operations, not trading. Timing 9/10: no close stated, posted 10-02. Logistics 6/10: NYC hybrid at $40/hr, but 3 office days a week plus a light evening/weekend rotation during the spring semester; his spring timetable is unconfirmed."
apply_url: https://job-boards.greenhouse.io/embed/job_app?for=gemini&token=8240204
source_urls:
  - https://boards-api.greenhouse.io/v1/boards/gemini/jobs/8240204
lead_urls: []
crm_link: ""
packet: drafted
cv_variant: "AI FOUNDER"                 # set by hand 10-20 after review: cv_route gave S&T, but the evidence-gate and WOW verified-records lines the packet uses are only on AI FOUNDER, which also carries the full FOMC block
ats: "pass (2026-10-20)"
reviewed: 2026-10-20
sourced: 2026-10-20
applied: "2026-11-11"
revisit: ""
program: not-insight
pay: "$40/hr (stated: 'The hourly pay rate for this role is $40/hour in the State of New York.')"
work_mode: hybrid
last_verified: 2026-11-04
---

# Gemini — Prediction Markets Operations Intern (Winter 2027, NYC hybrid)

## Why this fits (or doesn't)
The best in-semester seat this sweep found: paid ($40/hr), hybrid in NYC, January to April, any class year. The work is
turning real-world questions into precise event contracts, picking authoritative resolution sources, QA before launch,
and resolving them correctly. That is close to how he built the Fed model: point-in-time data, sources dated by
publication, and a market benchmark he published a loss against. It is operations, not a trading seat, which caps the
vector. The real constraint is time: three office days a week during the spring semester.

## Eligibility check
No class year. "Currently pursuing a Bachelor's, Associate's, or Master's degree." He qualifies. In-semester rule
(Kenneth 10-20): hybrid or remote only during the semester; this is hybrid, and the packet says so.

## Referral path
None in CRM at Gemini.

## Packet

### Header
**Gemini · Prediction Markets Operations Intern (Winter 2027), NYC hybrid, Jan-Apr 2027 · $40/hr · no close stated (posted 10-02).**
**Time to submit: ~10 min.** Greenhouse form: upload the CV, paste the letter, answer the screening questions.
**Check your Spring 2027 timetable first:** the role is three office days a week.

### Where to apply
https://boards.greenhouse.io/embed/job_app?for=gemini&token=8240204

### CV variant + ATS result
`C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - AI FOUNDER.pdf`. ATS 2026-10-20: hard checks pass on
the S&T and AI FOUNDER pages (same contact block). Keyword misses ("prediction markets", "resolution", "contract") are
the posting's own nouns, not claims to add.

### Tailored resume bullets
- Built an ordered-logit model of Federal Reserve policy decisions on point-in-time ALFRED data vintages filtered by publication date, scored walk-forward across 233 scheduled meetings: 84.6% directional accuracy against a 68.7% always-hold baseline.
- Benchmarked the model against the fed funds futures strip rather than a baseline it could beat, and published the loss: the market priced moves 18.5 points better at equal false-alarm cost.
- Founder, Auctus Systems & Ops: built a deterministic evidence gate that scores and filters every lead before it can be contacted.
- Business Development Intern, WOW Brand: grew the verified pool of NY small-business owners from 61 to 1,100+, every record carrying a named owner, a direct phone line and a sourced hook.

### Cover letter (~200 words)

*SUBMITTED with this text (the version before the 2026-11-11 playbook rebuild). It stays as sent so interview prep matches what the reader saw. Don't paste it anywhere else; new letters follow `os/career/cover-letters/PLAYBOOK.md`.*
I'm applying for the Prediction Markets Operations internship because the part of a market I care most about is the
question it settles on.

This fall I built a model of Federal Reserve decisions as independent research. Most of the work was not the math. It
was making sure every input was what the market could have known on that date: point-in-time data vintages, filtered by
publication date, with the baselines fixed before I saw a result. Then I benchmarked it against the fed funds futures
strip, which beat it, and I published that.

Two other things I've done are closer to this job's daily work. At Seton Hall's Accounts Payable office I processed 70 to
100 vendor invoices a day and ran document control behind each payment, where one wrong field is a wrong payment. At
WOW Brand I rebuilt our sourcing process and grew a verified pool of small-business owners from 61 to 1,100+, each record carrying a named owner, a direct line
and a sourced detail, and I founded Auctus, an AI consultancy where I built a gate that checks every lead before it can
be contacted.

I'm a Mathematical Finance sophomore at Seton Hall. During the semester I can only work hybrid or remote.

Kenneth Lionel

### Short-answer bank
**Why Gemini / why prediction markets?** A prediction market is only as good as its contract. A vague question or a weak
resolution source turns a forecast into an argument. I want to learn how a regulated venue writes, QAs and settles those
contracts, and the Fed is the question I know best.

**Write an example binary contract (if asked).**
*Question:* Will the FOMC announce an increase in the target range for the federal funds rate at its March 16-17, 2027
meeting?
*Resolves Yes* if the upper bound of the target range stated in the FOMC statement released at the conclusion of that
meeting is higher than the upper bound in effect immediately before the meeting. *Resolves No* otherwise, including a
cut or no change.
*Source:* the FOMC statement on federalreserve.gov. *Excluded:* any intermeeting move announced before March 16, 2027,
which does not count toward this contract.
*Expiration:* 11:59 PM ET on March 17, 2027 (03:59 UTC, March 18). *If the meeting is rescheduled:* the contract
follows the rescheduled meeting if it concludes by March 31, 2027; otherwise it resolves No. *(The Fed lists the 2027
dates as tentative until confirmed at the preceding meeting: check before using this.)*

**Tell us about detailed, repeatable process work.** Seton Hall Accounts Payable, October 2025 to April 2026: 70 to 100
vendor invoices a day through Unimarket and Banner Finance, plus document control for every payment.

**Describe a time you escalated uncertainty instead of guessing.** Yours to answer with a real instance. Hunter has no
verified escalation example on file. Do not use the Fed-model loss here: publishing a result is not escalating.

**Are you available 3 days a week in person, January to April 2027?** Answer from your actual spring timetable.

**Available for the scheduled evening/weekend monitoring rotation?** Yours to answer honestly.

### What's missing: Kenneth must supply
- **Spring 2027 class schedule:** confirm three weekdays can be in the NYC office before submitting.
- A real escalation example, if the form asks.
- EEO / work authorization fields, the submit click.
- Note: the Accounts Payable job is on the FINANCE page, not the attached AI FOUNDER page. Naming it in the letter is fine.

## Log
- 2026-10-20 — Sourced and verified first-party (Greenhouse boards API 8240204: title, location New York, first published
  2026-10-02, $40/hr in the body, Jan-Apr 2027 3 days in office). Score 81, packet drafted.
- 2026-10-20 — reviewer: BLOCKED, fixed. Cut the "research half of that work" stretch; the semester line now states the
  constraint only (no implied 3-day commitment); the escalation answer no longer passes off the Fed-model loss as an
  escalation; the sample contract is fully specified (named 2027 meeting from federalreserve.gov, expiry with UTC,
  intermeeting and reschedule rules); CV moved to AI FOUNDER so every cited line is on the attached page; added the AP
  invoice work (70-100/day) and WOW verified records the posting's process emphasis asked for.
- 2026-10-28 (hunter via JARVIS): live. boards-api.greenhouse.io/v1/boards/gemini/jobs/8240204 HTTP 200, "Prediction Markets Operations Intern (Winter 2027)", first_published 2026-10-02, "January to April 2027", 3 days/week NYC; no deadline stated. Start is ~9 weeks out, so selection likely runs through November.
- 2026-11-04 hunter-daily: Greenhouse 8240204 live via API (sweep MOVED = embed redirect).
- 2026-11-12 — Drift resolved (sweep MOVED, case 1: same posting, new canonical host). boards.greenhouse.io/embed/job_app?for=gemini&token=8240204 now 301s to job-boards.greenhouse.io/embed/job_app?for=gemini&token=8240204, HTTP 200. boards-api.greenhouse.io/v1/boards/gemini/jobs/8240204 returns HTTP 200 with title "Prediction Markets Operations Intern (Winter 2027)", updated_at 2026-10-02T18:12:16-04:00. apply_url is updated to the job-boards.greenhouse.io URL. source_urls (the API) is unchanged. Status open, packet drafted, closes still blank (no deadline stated).
- 2026-11-17 hunter-daily: status open -> applied. areas/career/drafts/gemini-prediction-markets-operations-intern-winter-2027.md carries Kenneth's own marks 'review: approved' and 'submitted: yes / submitted_on: 2026-11-11'; the role file was never moved, so queue_query kept counting it as an open undated qualifier.
