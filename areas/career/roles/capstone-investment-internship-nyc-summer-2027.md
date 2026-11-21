---
employer: "Capstone Investment Advisors"
role: "Summer 2027 - Investment Internship NYC"
lane: "s-and-t"
status: "open"
term: "Summer 2027 (ten-week program)"
class_years: "stated: 'Current enrollment in a bachelor's or master's degree program in a quantitative discipline, such as Economics, Econometrics, Finance, Applied Mathematics, Statistics, or a related field.'"
eligible: "yes"
location: "New York, New York"
seat: "nyc"
seat_note: "Greenhouse location 'New York, New York'"
housing: ""
housing_note: ""
work_mode: "in-person"
pay: "paid"
pay_note: "stated: 'The applicable hourly range for this role is $29.00 - $40.00/hr USD.'"
opens: "2026-09-21"
closes: ""
date_confidence: "stated"
score: 81
score_note: "Eligibility 35/35: currently enrolled in a quantitative bachelor's, no class-year gate. Edge 14/25: requires 'Proficiency in Python and/or Java'; the resume shows a dependency-free Python ordered-logit Fed model plus Node and Postgres backends, but no derivatives work. Vector 18/20: volatility and derivatives buy-side pods (rates RV, equity vol, convertible arb), markets-flavored. Timing 6/10: live since 09-21 with no close date, so it may fill. Logistics 8/10: NYC, in person."
apply_url: "https://job-boards.greenhouse.io/capstoneinvestmentadvisors/jobs/8827973002"
source_urls:
  - https://boards-api.greenhouse.io/v1/boards/capstoneinvestmentadvisors/jobs/8827973002
  - https://job-boards.greenhouse.io/capstoneinvestmentadvisors/jobs/8827973002
lead_urls:
  - "LinkedIn saved 4469952864 (os/career/2026-11-10-linkedin-saved-p1.md)"
crm_link: ""
packet: "drafted"
cv_variant: "S&T"
ats: "pass (2026-11-21)"
reviewed: "2026-11-21"
sourced: "2026-11-21"
applied: ""
revisit: ""
program: "not-insight"
gate: "pass"
last_verified: 2026-11-21
---

# Capstone Investment Advisors — Summer 2027 - Investment Internship NYC

## Why this fits (or doesn't)
A paid summer seat at a $14.6B derivatives and volatility manager, on an investment pod. Named placements are "Sovereign Rates Relative Value, Global Equity Volatility, Quantitative Strategies, Convertible Bond Arbitrage, and Equity Capital Markets". This is the closest buy-side seat to the S&T compass on today's list, and Kenneth saved Capstone 3 times. The posting also wants "a keen curiosity about technology and artificial intelligence", which his shipped systems answer. What caps it: the hard skill is Python and/or Java applied to data analysis, and he has no derivatives or vol work to point to.

## Eligibility check
Verbatim: "Current enrollment in a bachelor's or master's degree program in a quantitative discipline, such as Economics, Econometrics, Finance, Applied Mathematics, Statistics, or a related field." BS Mathematical Finance qualifies, and there is no class-year or graduation-window text. **Eligible this cycle.** The bonus is "Prior internship, academic, or professional experience within financial services, investment management, or a related field", which the Acquisition Network seat and Hall Street Fund research cover.

Work mode: the posting names New York and states no remote days, so `in-person` per spec. The LinkedIn save labelled it "hybrid".

## Referral path
None in CRM. The only grep hit (kory-kirshenbaum.md) matches the word "capstone" in a degree description, not the firm.

## Packet

### Header
**Capstone Investment Advisors · Summer 2027 - Investment Internship NYC (Greenhouse 8827973002) · no close date stated (live since 2026-09-21, rolling, so it may fill) · $29.00-$40.00/hr · New York, in office (the form asks about 5 days a week).**
**Time to submit: ~7 min.** It's Greenhouse, so there's no account. Upload one PDF, answer 9 selects and paste the two essays below. The form has no cover-letter field.
resume_as_of: 2026-11-21 (S&T PDF text layer, read with pypdf).

### Where to apply
https://job-boards.greenhouse.io/capstoneinvestmentadvisors/jobs/8827973002

### CV variant + ATS result
**Attach `Lionel, Kenneth Resume - S&T.pdf`** from `C:\Users\lionelke\Downloads\resume-2026-08\`. `cv_route.py check` returns OK, has=S&T, expect=S&T.
**ATS (2026-11-21): pass.** `bin/resume/ats_check.py` ran the S&T PDF against the full Greenhouse posting text and exited 0. It read 5,201 chars on 1 page. Name, email, phone and LinkedIn all read back, and the sections are in order. Keyword coverage is 23.3% of the top 30 terms, and most of the misses are boilerplate ("nbsp", "see world differently", "particular approach"). The other two misses are "investment management" and "intellectual curiosity". Both are reported, not added.
Note: the S&T page prints no graduation date. Only the form's "Spring 2029" select tells Capstone your year.

### Tailored resume bullets
These come from the S&T page as printed, re-angled to the posting's "quantitative methods, automation" and "Python ... applied to data analysis" language. The attached PDF is unchanged. Use them in the interview and in any free-text field.
- Built an ordered-logit model of Federal Reserve policy decisions in dependency-free Python, fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings on point-in-time ALFRED vintages: 84.6% directional accuracy against a 68.7% always-hold baseline.
- Benchmarked it against the fed funds futures strip rather than a baseline it could beat, and published the loss: the market prices moves 18.5 points better at equal false-alarm cost.
- Built a two-sided limit order book simulator in TypeScript, with a market-making seat and an execution seat trading one price-time-priority book. Calibrated it against 1.2 million messages of NASDAQ ITCH data across three names. The tape falsified 5 parameters and 1 missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks across six names.
- Co-Vice President, Hall Street Fund (student-managed investment fund): produce industrials equity research, pitch investment ideas to the investment committee, and authored the thesis behind a 200-share allocation to Merck & Co.
- Investment Banking Intern (Deal Sourcing), Acquisition Network: screened 300+ lower middle-market targets through CIMs, P&Ls and full financial statements, and advanced 100+ to the pre-LOI stage.

### Cover letter
Not asked. The form has a Resume/CV field and no cover-letter or additional-documents field, so nothing was built.

### Short-answer bank (paste-ready)

**What's one way AI has improved efficiency in your work?** *(required textarea, no stated limit, ~60 words)*
> Sourcing. Auctus Systems & Ops, the AI implementation consultancy I founded, builds custom software, automations, and agent systems for operators, and I used the same tools to build Auctus's own 970+ target outbound pipeline in-house. My resume lists the skills as AI prompt engineering and LLM workflow design, and they're what I'd bring to the automation side of a pod's project.

*One sentence here is your statement, not the page's: "I used the same tools to build" the pipeline. The S&T page prints the pipeline and the AI skills, but not the link between them. `bin/resume/content.py` (the AI FOUNDER multi-agent pipeline line) backs that link. Confirm it before you paste.*

**What motivated you to apply for this internship, and what do you hope to gain from the experience?** *(required textarea, no stated limit, ~210 words)*
> In September I built an ordered-logit model of the Fed's reaction function in dependency-free Python and scored it walk-forward across 233 meetings: 84.6% directional accuracy against a 68.7% always-hold baseline. Then I benchmarked it against the fed funds futures strip, and the market prices moves 18.5 points better at equal false-alarm cost. I published the loss. It's the main reason I'm applying here.
>
> What I took from the loss: a market-implied price can carry information one model doesn't. Capstone's pods, from Sovereign Rates Relative Value to Global Equity Volatility, are built around finding where an implied price is still off. I want to learn how a team finds those cases and tells them apart from noise. The program's structure suits that: one pod and one defined project against a real business need, done in Python on the desk's data instead of mine.
>
> The investing side isn't new to me. At the Hall Street Fund, Seton Hall's student-managed fund, I pitch industrials research to the investment committee. I wrote the thesis behind its 200-share Merck allocation. In a four-person team I built the three-statement model, DCF and comps behind a Buy-rated Li Auto pitch for a Point72 case study. That committee is where I practice explaining an analysis to people who didn't build it.

**Form selects** (from `areas/career/profile.yml`, verified 2026-08-28 unless marked)
| Question | Answer |
|---|---|
| Authorized to work in the US? | **Yes** (profile: authorized without sponsorship). Confirm it yourself. |
| Will you require sponsorship in the future? | **No** (profile). Confirm it yourself. |
| Willing to work in office 5 days a week? | **Your call.** Nothing on file says. You live in Hoboken, and the profile lists New York as your primary office. Answering No probably screens you out. |
| What is your GPA? | **3.7+**. The page prints 3.9 / 4.0, and "4.0+" would overstate it. |
| Master's degree, full-time position in between? | **No**. You're not a master's student, but the field is required. |
| What semester are you on track to graduate? | **Spring 2029** (profile: May 2029, class of 2029) |
| Coding language(s) proficient in | **Python.** Tick **Other** too only if you'd call TypeScript proficient (the page lists the order book simulator as TypeScript). Do **not** tick Java or C++, since neither is on the page. |
| How did you hear about this job? | **LinkedIn** (you saved it there as LinkedIn saved 4469952864) |
| Preferred First Name | leave blank |
| EEO / veteran status | yours to answer, voluntary |

### Referral path
None in the CRM. A grep of `areas/network/contacts/` for "Capstone Investment" returns nothing. The only "capstone" hit (kory-kirshenbaum.md) is in a degree description. No referral ask goes to extro.

### What's missing: Kenneth must supply
- **The 5-days-in-office answer.** Only you know it.
- **The AI answer's one Kenneth-stated link** (the note under that answer). Confirm or cut it.
- **Work authorization and sponsorship.** They're on file, but the attestation is yours.
- **TypeScript under "Other", yes or no.** It's your call on the word "proficient".
- You do the upload, the EEO answers and the submit. Hunter never touches the portal.

## Log
- 2026-11-21 — Verified first-party through Greenhouse boards-api 8827973002 (first published 2026-09-21, updated 2026-09-21, still live). Class-year text read verbatim. No class gate. Pay of $29-$40/hr is stated. No close date. Gate pass, score 81, open.
- 2026-11-21 — packet drafted (packet mode). Re-read Greenhouse boards-api 8827973002 ?questions=true (200, updated_at 2026-09-21, still live, no close). The form has 2 required essays (AI efficiency, motivation) and 9 selects, and no cover-letter field. CV S&T (cv_route OK); ATS pass, exit 0, coverage 23.3% (boilerplate misses). Slop clean. CRM: none.
- 2026-11-21 — reviewer: BLOCKED on draft 1. The AI essay chained resume phrases into an unsupported claim (that Auctus's deal-origination system does AI first-pass screening for operators). The motivation essay carried an unconnected order book line and no team, communication or investment-management evidence. Revised once: the AI answer was rebuilt on the page's own lines, with its one Kenneth-stated link (that the pipeline was built with the same AI tools, backed by content.py and not printed on S&T) marked for him to confirm. The motivation essay now uses the HSF committee and the Point72 four-person case. The weak Auctus bullet was swapped for the HSF bullet.
- 2026-11-21 — queue: held behind the 5-cap. Recommendation for the next queue pass: Capstone (81, in-person) displaces Fox Ad Sales (73, in-person, closes 2027-01-10, which keeps the same work-mode bucket). The queue is not edited here; queue_query.py owns the extraction.
- 2026-11-21 — slop after revision: TELLS none. The structure flag is a tricolon at p51 vs the fleet median, and it comes from the Li Auto "three-statement model, DCF and comps" list, which is verbatim from the resume and stays. Two non-list triads were split.
- 2026-11-21 — claims review vs S&T PDF (pypdf), 38 claims traced. Fixed 3: score_note "Python and Node backends" -> "Node and Postgres backends" (page says Node and Postgres); AI essay cut "Without them, a pipeline that size would have meant buying a list or adding people. I did neither." (counterfactual not on the page) and re-anchored the skills line to "my resume lists"; motivation essay "The strip beat me because..." restated as his takeaway (the page reports the 18.5-point loss, not its cause). HOLD: the AI essay still rests on "I used the same tools to build" the pipeline, which S&T does not print (content.py AI FOUNDER line 68 does). Kenneth confirms or the answer needs a new example.
