---
employer: Gemini
role: "Prediction Markets Operations Intern (Winter 2027)"
lane: s-and-t
status: open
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
score_note: "Eligibility 35/35: any current degree student. Edge 17/25: contract research, authoritative resolution sources and pre-launch QA; his Fed model (point-in-time vintages, futures benchmark) and the Auctus evidence gate are the same discipline. Vector 14/20: event contracts are a markets product and the team works with liquidity partners, but this is operations, not trading. Timing 9/10: no close stated, posted 10-02. Logistics 6/10: NYC hybrid at $40/hr, but 3 office days a week plus a light evening/weekend rotation during the spring semester; his spring timetable is unconfirmed."
apply_url: https://boards.greenhouse.io/embed/job_app?for=gemini&token=8240204
source_urls:
  - https://boards-api.greenhouse.io/v1/boards/gemini/jobs/8240204
lead_urls: []
crm_link: ""
packet: drafted
cv_variant: "S&T"
ats: "pass (2026-10-20)"
reviewed: ""
sourced: 2026-10-20
applied: ""
revisit: ""
program: not-insight
pay: "$40/hr (stated: 'The hourly pay rate for this role is $40/hour in the State of New York.')"
work_mode: hybrid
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

### Where to apply
https://boards.greenhouse.io/embed/job_app?for=gemini&token=8240204

### CV variant + ATS result
See frontmatter `cv_variant` / `ats` (set by `cv_route.py fix` and `ats_check.py`, 10-20).

### Tailored resume bullets
- Built an ordered-logit model of Federal Reserve policy decisions on point-in-time ALFRED data vintages filtered by publication date, scored walk-forward across 233 scheduled meetings: 84.6% directional accuracy against a 68.7% always-hold baseline.
- Benchmarked the model against the fed funds futures strip rather than a baseline it could beat, and published the loss: the market priced moves 18.5 points better at equal false-alarm cost.
- Founder, Auctus Systems & Ops: built a deterministic evidence gate that scores and filters every lead before it can be contacted, inside an outbound pipeline of 970+ verified targets.
- Co-Vice President, Hall Street Fund: oversee the pitch process and defend research against investment-committee challenge.

### Cover letter (~190 words)
I'm a Mathematical Finance sophomore at Seton Hall, and I'm applying for the Prediction Markets Operations internship
because the part of a market I care most about is the question it settles on.

This fall I built a model of Federal Reserve decisions. Most of the work was not the math. It was making sure every
input was what the market could have known on that date: point-in-time data vintages, filtered by publication date,
with the baselines fixed before I saw a result. Then I benchmarked it against the fed funds futures strip, which beat it,
and I published that. Writing a contract that resolves cleanly takes the same habit: one authoritative source, an
exact timestamp, and saying "unclear" before guessing.

I also founded Auctus, an AI implementation consultancy, where I built a gate that checks every lead against evidence before
anyone can contact it. Pre-launch QA on a contract is the same idea.

During the semester I can work hybrid or remote only, so the January-to-April, three-days-in-office structure is the
one I'm applying for.

Kenneth Lionel

### Short-answer bank
**Why Gemini / why prediction markets?** A prediction market is only as good as its contract. A vague question or a weak
resolution source turns a forecast into an argument. I want to learn how a regulated venue writes, QAs and settles
those contracts, and I've already done the research half of that work on Fed decisions.

**Write an example binary contract (if asked).** "Will the FOMC raise the target range for the federal funds rate at its
[month] 2027 meeting? Resolves Yes if the upper bound in the Federal Reserve's implementation note released after the
meeting is higher than the upper bound in effect before the meeting. Source: federalreserve.gov FOMC statement and
implementation note. If the meeting is postponed past [date], resolves per rule [X]." *(Kenneth: adjust the month; the
point is one named source and one numeric test.)*

**Describe a time you escalated uncertainty instead of guessing.** When my Fed model lost to the futures market, the
easy move was to quietly pick a weaker baseline. I published the loss and the margin instead, because a number someone
might plan around has to be the real one.

**Are you available 3 days a week in person, January to April 2027?** Answer from your actual spring timetable. Do not
say yes until it is checked.

**Available for the scheduled evening/weekend monitoring rotation?** Yours to answer honestly.

### What's missing: Kenneth must supply
- **Spring 2027 class schedule:** confirm three weekdays can be in the NYC office before submitting.
- EEO / work authorization fields, the submit click.

## Log
- 2026-10-20 — Sourced and verified first-party (Greenhouse boards API 8240204: title, location New York, first published
  2026-10-02, $40/hr in the body, Jan-Apr 2027 3 days in office). Score 81, packet drafted.
