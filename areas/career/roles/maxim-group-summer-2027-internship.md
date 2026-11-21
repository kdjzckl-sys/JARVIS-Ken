---
employer: Maxim Group LLC
role: "Summer 2027 Internship (Not Open)"
lane: s-and-t
status: watch
program: not-insight
term: "Summer 2027, full-time 8-week program in 2 cohorts (dates TBD)"
class_years: '"To be eligible, students must have completed their Junior year and entering their Senior year in the fall" · "Students entering their Junior year in the fall may be considered but priority will be given to Seniors."'
eligible: yes
location: "New York, NY (Midtown corporate office)"
seat: nyc
seat_note: "Midtown corporate office"
work_mode: in-person
pay: "Hourly (stated as payRange 'Hourly' on the careers API; no amount)"
opens: ""
closes: ""
date_confidence: stated
score: 64
score_note: "Eligibility 20/35: rising juniors 'may be considered', and seniors get priority. Edge 12/25. Vector 14/20: a rotational program whose departments include Capital Markets, but the posting frames it as 'the world of Investment Banking'. Timing 8/10: posted but '(Not Open)'; 'Applications are being accepted through December'. Logistics 10/10: Midtown NYC, hourly. Watch until the title drops '(Not Open)'. Letter pre-drafted because the posting requires the letter to name departments and a cohort."
apply_url: https://www.maximgrp.com/careers/19/summer-2027-internship-not-open
source_urls:
  - https://www.maximgrp.com/careers/19/summer-2027-internship-not-open
  - https://api.maximhub.com/careers/getAllMaximCareers?limit=100
lead_urls: []
crm_link: ""
packet: none
cv_variant: "S&T"
ats: "pass (2026-10-15) - S&T page, hard checks pass; 13.3% coverage vs a program description"
reviewed: ""
sourced: 2026-10-15
applied: ""
revisit: 2026-11-28
---

# Maxim Group — Summer 2027 Internship (Not Open)

## Why this fits (or doesn't)

A rotational summer program at a 100% employee-owned Midtown sell-side bank. The departments include Capital Markets,
Investment Banking, Research and Wealth Management. **The OUTCRY rule applies:** apply only through Capital Markets
(Research second), never IB. Weak spots: the posting frames the whole program as "the world of Investment Banking",
seniors get priority, and it is not open yet.

## Eligibility check

"Students entering their Junior year in the fall may be considered but priority will be given to Seniors." He enters
junior year in fall 2027, so he is eligible at lower priority. "Must be eligible to work in the US": yes (`profile.yml`).

## Referral path

None in CRM. **The posting says "Please do NOT randomly reach out to our staff regarding this internship."** No outreach
on this one. Not to extro, not cold.

## Pre-drafted cover letter (not a packet until the posting opens)

The posting says to "include in your cover letter the departments you are interested in AND the specific cohort you
are available to attend." Cohort dates are TBD, so the cohort line is his to fill in.

> Dear Maxim Group Recruiting Team,
>
> I'm applying to the Summer 2027 Internship Program. Departments of interest: Capital Markets first, Equity Research second. Cohort: [first / second / either; fill in once dates post]. I'll be entering my junior year in fall 2027, and I understand seniors receive priority.
>
> Capital Markets is where my own work points. I built a two-sided limit order book simulator, with a market-making seat and an execution seat trading one shared book, and calibrated it against 1.2 million messages of real NASDAQ order-book data. I also built a model of the Federal Reserve's reaction function, scored walk-forward across 233 FOMC meetings at 84.6% directional accuracy against a 68.7% always-hold baseline, and published that the fed funds futures strip beat it.
>
> Research is my second choice because I already do a student version of it. As Co-Vice President of the Hall Street Fund, Seton Hall's student-managed fund, I wrote the thesis behind its 200-share Merck position. In a four-person Point72 case study, we built a three-statement model, DCF and comps on Li Auto and delivered a Buy-rated pitch. At Acquisition Network I screened 300+ lower middle-market companies through CIMs and full financial statements.
>
> I'm a Mathematical Finance sophomore at Seton Hall with a 3.9, graduating in May 2029.
>
> Sincerely,
> Kenneth Lionel

## Log

- 2026-10-15 — Sourced into a role file in the Lane A packet pass, from `os/career/small-firm-2027/firms.md` (#3). **First-party:** the careers page is JS-rendered (curl/WebFetch return the shell only). Maxim's own careers API `api.maximhub.com/careers/getAllMaximCareers` (the endpoint the site's JS calls) returned HTTP 200: id 19 "Summer 2027 Internship (Not Open)", status active, payRange "Hourly", experience "Undergraduate Juniors/Seniors", created/updated 2026-10-06. Body: "Applications are being accepted through December and interviews will be conducted in early 2027." "Please do NOT randomly reach out to our staff regarding this internship." Not open, so watch, score 64, revisit weekly. Letter pre-drafted, no packet.
- 2026-10-15 — ATS run on the attached variant (hard checks PASS, exit 0). **reviewer: OWED.** This pass ran in a worker fork that cannot spawn the fresh-context reviewer; the input bundle (posting + profile + packet + ATS) is at `C:/Users/lionelke/AppData/Local/Temp/claude/C--Users-lionelke-Downloads-JARVIS/70c7671d-b7a7-4d65-affe-722c67e34bed/scratchpad/laneA/review_maxim.md`. `reviewed:` stays blank, so this file is NOT queue-eligible until the reviewer runs and one revision lands.
- 2026-10-16 - hunter (OUTCRY apply-board dispatch, 15:30 ET re-verify): Maxim careers API HTTP 200: still "Summer 2027 Internship (Not Open)", "Applications are being accepted through December". Stays watch.
- 2026-10-16 - seat gate (Kenneth 10-16, NY only): seat=nyc (Midtown corporate office).
- 2026-10-22: Revisit was due today; not re-read this pass (apply URL slug still reads 'not-open'). Pushed to 10-29.
- 2026-10-30 (hunter daily): overdue revisit actioned. Maxim careers API HTTP 200: id 19 'Summer 2027 Internship (Not Open)'. Not open; held watch. Revisit 11-12.
- 2026-11-12 — KEEP watch 64, revisit 11-12 -> 11-19. Maxim careers API HTTP 200: id 19 still titled "Summer 2027 Internship (Not Open)", status active, updatedAt 2026-10-06 (no change in five weeks); cohort dates still "TBD to TBD"; no application link in the body. Verbatim: "Applications are being accepted through December and interviews will be conducted in early 2027." Weekly check, since a December close leaves little room once it flips to open. https://api.maximhub.com/careers/getAllMaximCareers?limit=100
- 2026-11-21 hunter verify pass (overdue 11-19 revisit actioned). Maxim careers API (api.maximhub.com/careers/getAllMaximCareers?limit=100) HTTP 200: id 19 still "Summer 2027 Internship (Not Open)", status "active", payRange "Hourly" (no amount), experience "Undergraduate Juniors/Seniors", updatedAt 2026-10-06T15:11:23Z (unchanged in 6+ weeks), cohort dates TBD, no application URL in the entry. Verbatim: "Applications are being accepted through December and interviews will be conducted in early 2027." "Students entering their Junior year in the fall may be considered but priority will be given to Seniors." Gate ASK: the program is framed as "the world of Investment Banking" and only its Capital Markets department fits the no-IB/M&A rule, and the hourly amount is unstated, so >= $20/hr is unconfirmed. Stays watch 64, no packet. Revisit 11-19 -> 11-28; a December close leaves about a month once it flips open.
