---
employer: "Bridgewater Associates, LP"
role: "2028 Investment Associate Intern"
lane: s-and-t
role_status: open
eligible: yes
score: 78
closes: ""
days_left: none stated
apply_url: https://job-boards.greenhouse.io/bridgewatercampusrecruiting/jobs/8779957002
cv_variant: "BUYSIDE-SELLSIDE"
cv_file: "C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.pdf"
source_role_file: areas/career/roles/bridgewater-investment-associate-intern-2028.md
generated: 2026-11-20
review: pending
reviewed_on: ""
submitted: ""
submitted_on: ""
---

# Bridgewater Associates, LP - 2028 Investment Associate Intern

**Review status: `pending`.** Set `review:` to `approved` / `changes` and `submitted:` to `yes` with the date once you have clicked submit yourself. Text edits belong in the role file (`areas/career/roles/bridgewater-investment-associate-intern-2028.md`) - this draft is regenerated from it.

## Kenneth's review notes

_(write here - this section is yours and survives every regeneration)_

## Attach this resume

- **BUYSIDE-SELLSIDE** - `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.pdf`
- Routed by `bin/career/cv_route.py` from `areas/career/profile.yml`; exists on disk.

## Form answers (from profile.yml)

| Field | Answer |
|---|---|
| Name | Kenneth Lionel |
| Email | lionelke@shu.edu |
| Phone | 917-703-1115 |
| Location | Hoboken, NJ |
| LinkedIn | https://linkedin.com/in/kenneth-lionel73 |
| Website | ASK_KENNETH |
| School / degree | Seton Hall University - Bachelor of Science, Mathematical Finance (GPA 3.9/4.0, expected May 2029) |
| Authorized to work in the US | Yes |
| Requires sponsorship (now / future) | No / No |
| Hours available per week | 10-15 |
| Transcript | ASK_KENNETH |

`ASK_KENNETH` / `kenneth_only` = only you answer it. Never guessed onto a form.

## Packet (verbatim from the role file)

## Packet

### Availability line (Kenneth 2026-10-20 rule: every in-person packet states it)
Paste as the last line of the cover letter or the "anything else" box. Summer seat: *"The summer is full time and in person; during the academic semester I can work hybrid or remote only."* In-semester seat: *"During the academic semester I can work hybrid or remote only."* Insight day or one-week program: skip it unless the form asks about availability.

### Header
**Bridgewater Associates, LP · 2028 Investment Associate Intern (Greenhouse req 8779957002) · closes: none stated (API `application_deadline: null`, no date in the posting; re-read first-party 2026-11-12) · New York City, in person, 8 weeks in Summer 2028, $71,000 including a sign-on bonus, plus housing.**
**Time to submit: ~45 min**, if the transcript and test score are already on hand. The form has 40+ fields and three uploads (resume, transcript, cover letter), plus an optional writing sample. Add the time to download an unofficial transcript from the SHU portal if one isn't saved.

> **The one hard date on this board is 2027-01-08.** The Macro Investing Immersion (req 8916600002) is a full day at the NYC office on January 8, 2027. It is "designed for students graduating in 2029", and the only way to be considered is through an application to this req. The Hackathon (8916615002) and Macro Research in Markets (8916612002) immersions are "designed for students in their sophomore year", and their own pages say "applications for this year's Immersion Event are not yet open". Both also route through this application. No close is published, so applying in November keeps all three open.

### Where to apply
https://job-boards.greenhouse.io/bridgewatercampusrecruiting/jobs/8779957002 (Greenhouse, no account needed). Page returned HTTP 200 on 2026-11-12.

### CV variant + ATS result
`C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.pdf` (regenerated 2026-11-20 22:33; it prints "GPA: 3.9 / 4.0" and industrials, and no "Expected" line). `cv_route.py check` returns OK: `niche=hf (bin/resume/learn.py)`. Run it with the AppData Python. Plain `python` lacks python-docx, falls back to the lane table and shows a false REVIEW (expects S&T).
ATS 2026-11-12, measured on the older build and not yet re-run on the 11-20 rebuild: **hard checks pass.** The text layer reads (5,502 chars, 1 page), name, email, phone and LinkedIn all parse, the contact block reads first, and the section order is EDUCATION → INVESTMENT EXPERIENCE → PROFESSIONAL EXPERIENCE → SKILLS. Keyword coverage is 23.3%. The misses are Bridgewater's own nouns and posting prose ("investment associate", "human machine", "collaboration", "systematic"). He can honestly claim "systematic" (walk-forward scoring, a rules-based model), but the page is generated from `content.py` and never hand-edited, so the cover letter carries it instead.

### Tailored resume bullets: interview and backup (the form has no free-text experience box; all five are on the attached page)
- Built an ordered-logit model of the Federal Reserve's reaction function in dependency-free Python, fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings on point-in-time ALFRED vintages: 84.6% directional accuracy against a 68.7% always-hold baseline.
- Benchmarked it against the fed funds futures strip rather than a baseline it could beat, and published the loss: the market prices moves 18.5 points better at equal false-alarm cost.
- Calibrated a two-sided limit order book simulator (TypeScript) against 1.2 million messages of real NASDAQ order-book data across three names instead of against its own assumptions. The tape falsified 5 parameters and 1 missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks across six names.
- Co-Vice President, Hall Street Fund (student-managed investment fund): produce industrials equity research and pitch investment ideas to the investment committee; authored the thesis behind a 200-share allocation to Merck & Co. in the fund's portfolio.
- Point72 Equity Research Case Study (Oct 2025), in a team of four: built a three-statement model, DCF and comparable company analysis on Li Auto, and delivered a Buy-rated pitch grounded in valuation, sensitivity and an explicit risk/reward case. *(This is the collaboration evidence. The posting says "If you prefer to work as an individual, this is not for you.")*

### Cover letter: optional field, attach it (314 words; drafted 2026-11-12 to `os/career/cover-letters/PLAYBOOK.md`, revised once after review, Hall Street Fund sentence updated 2026-11-20)

*Paste into the "Cover Letter" text box. **Do not attach the existing cover-letter PDF** (`Downloads\resume-2026-08\Lionel, Kenneth Cover Letter - Bridgewater.pdf`, built 2026-11-12): it is stale and still says "where I pitch healthcare ideas". Rebuild it from this section first (`python os/career/cover-letters/build_pdf.py bridgewater-investment-associate-intern-2028 --firm "Bridgewater"`), then attach the new PDF. "Sophomore" is Kenneth-stated (the brief, and every house letter). The attached resume page prints no class year. "18.5 points … on the meetings where the Fed actually moved" is recall on moves, per `Downloads\fomc-engine\README.md` ("18.5 points of recall"). The page prints the 18.5.*

> Dear Bridgewater Recruiting Team,
>
> In September I built a model of how the Federal Reserve sets rates, benchmarked it against the fed funds futures strip, and published the result: the strip won. I'm a Mathematical Finance sophomore at Seton Hall's Stillman School of Business, applying for the 2028 Investment Associate internship.
>
> The model is an ordered logit of the Fed's reaction function, fitted on 36 years of decisions. I scored it walk-forward across 233 scheduled meetings on point-in-time ALFRED vintages, so at each meeting it saw only the data published by then. It called 84.6% of decisions directionally right, against 68.7% for always predicting a hold. That beat the easy baseline, so I tested it against the hard one. On the meetings where the Fed actually moved, the futures strip caught 18.5 points more of them at the same false-alarm cost, and I published that loss. The market knew something my rules didn't, and working out what is the question I'd bring to the internship.
>
> Your posting describes investors who form their own views every day and reconcile them against the System's output, and interns who take positions in the Investor Track Record with Bridgewater on the other side. I want to learn how your investors decide whether the model or the market is missing a factor. The closest I've come to that argument is the Hall Street Fund, where I pitch industrials ideas to the investment committee; I also wrote the thesis behind the fund's 200-share Merck allocation. I'd also ask for the projects that use LLMs to turn qualitative logic into systematic indicators. I build automations and agent systems at Auctus Systems & Ops, the AI implementation consultancy I founded.
>
> The summer is full time and in person; during the academic semester I can work hybrid or remote only. Thank you for your time. I'm reachable at 917-703-1115 or lionelke@shu.edu.
>
> Kenneth Lionel

### PLAYBOOK §8 pre-ship result
1. Firm name: "Bridgewater" only, no other firm named. PASS.
2. Word count: 314 (`wc -w`), under the 320 default. The form sets no cap. PASS.
3. The hook is sentence 1 (a result and a twist). Identity is sentence 2. PASS.
4. Swap test: P3 rests on the Investor Track Record, reconciling views against the System, and LLM-to-indicator projects, all quoted from this posting. No other firm's name fits. PASS.
5. Numbers: 36 years, 233, 84.6%, 68.7%, 18.5 and 200 are all printed on the BUYSIDE-SELLSIDE PDF. The 18.5's unit comes from the fomc-engine README. "Sophomore" is marked Kenneth-stated. PASS.
6. Every claim is on the attached page (FOMC engine Sep 2026; Hall Street Fund pitches to the investment committee and the 200-share Merck allocation; Auctus "automations, and agent systems"). PASS.
7. Slop: `bin/slop/score.py` scores 0.0, clean, no tells. PASS.
8. The close has thanks, availability and contact. PASS.
9. One page in Garamond: see the build line in the Log.
10. An outside read by someone who knows Kenneth: not done. His call.

### Short-answer bank: every question on the form (read from `boards-api ... /jobs/8779957002?questions=true`, 2026-11-12; form not opened)

| Field | Answer |
|---|---|
| First / Last name | Kenneth / Lionel |
| Preferred first name (optional) | Leave blank unless you use one |
| Email / Phone | lionelke@shu.edu / 917-703-1115 |
| Resume/CV | BUYSIDE-SELLSIDE PDF above |
| Cover Letter (optional) | The letter above (paste, or a PDF rebuilt from it; the 11-12 PDF is stale) |
| Privacy Policy | Ok |
| How did you hear about Bridgewater? (From an employee / Other) | **Yours to answer.** Ankur Patel is ex-Bridgewater, not a current employee. Pick "From an employee" only if that's actually how you heard. |
| How did you hear about this position? | **Yours to answer.** Hunter can't know it. |
| Expected graduation year | **2029** (the true answer. `content.py` keeps it off the page "for now" but says forms get it) |
| GPA band | **3.7-4.0**. The page prints "GPA: 3.9 / 4.0". |
| Exact undergraduate GPA | **What's missing.** Enter exactly what your transcript shows, since the transcript is uploaded on the same form. |
| Standardized test + Composite / Math / Verbal percentiles (all required) | **What's missing.** Hunter has no record of any score. If you took none of the four: "None of the above", then "Did not take any of these tests" on all three percentile questions. |
| Transcript upload (required) | **What's missing.** Official or unofficial. |
| Writing sample (optional) | See What's missing. "A trade pitch for an investment club" is named as acceptable. |
| Awards multi-select | Leave blank. None of the listed awards is on the page. |
| Other awards or accomplishments (optional) | Business and Service Leadership Scholarship (Seton Hall). The page also prints "2x High School Chess Champion". Add it only if you want to: it's high school and reads thin on a 2028 application. |
| Recruiting Terms and Agreement | I Agree, after reading it |
| Ever engaged in BW recruiting, or spoken to anyone about a role? | **No**, unless a conversation about Bridgewater happens before you submit (see Referral path). Then answer Yes and name it. ⚠ confirm |
| Ever employed by Bridgewater? | No |
| You, a relative or household member affiliated with an asset manager, institutional investor, broker-dealer in sales/trading, or a senior official? | **Yours to answer.** It covers your family, which hunter can't see. ⚠ confirm |
| Deloitte / BNY Mellon Asset Servicing / Northern Trust HFS / KPMG in the past two years? | None of the Above (none is on the page) |
| Legally authorized to work in the US? | Yes (`profile.yml`) |
| Need sponsorship now or in future? | No (`profile.yml`) |
| F-1 / OPT / STEM / treaty visa / departure conditions | N/A for the sponsorship questions. "Is your major STEM eligible?" is optional: answer only if you know SHU's classification, otherwise skip it. |
| Conflict-of-interest categories (public board, investment committee, expert network, government, competing business) | **Yours to answer.** Hunter's read: the Hall Street Fund pitches to an investment committee, so over-disclosing costs nothing in a conflict check. If you answer Yes, the elaboration can say: *"I am Co-Vice President of the Hall Street Fund, Seton Hall's student-managed investment fund, where I oversee the pitch process and pitch equity ideas to its investment committee. I also founded Auctus Systems & Ops, an AI implementation consultancy, and Alt. Ego, a consumer software platform."* |
| Non-compete or other agreements? | No ⚠ confirm (none is on file) |
| Other personal commitments or conflicts? | No ⚠ confirm |
| Actively interviewing for Summer 2028, or holding another offer? | **Yours to answer.** If Yes, note any final rounds or offer expiry dates. |
| Gender / Race-Ethnicity (required; "Prefer not to say" offered) | **Yours.** Never automation's to answer. |
| Consent to Recording | I Agree |
| Generative-AI interview rule | I agree. No generative AI in interviews or assessments unless a specific exercise allows it. Prep accordingly. |
| Immersion programs (select all that apply) | **Macro Investing · Economic Research · Hackathon.** All three are designed for his class year (see Header). Mapping "Economic Research" to the "Macro Research in Markets" req is hunter's inference, not stated. |

### Referral path
CRM: `areas/network/contacts/ankur-patel.md`, Founder & CEO of Multimodal, **ex-Bridgewater**. He's one degree away, not a current employee. Kenneth emailed him on 2026-10-14 about the Seton Hall E-Club session, which was postponed on 10-20 with no new date. The relationship is live but about something else. That makes him a warm read on the IA process, not an internal referral. Hand to **extro** for a separate ask, and keep it apart from the E-Club thread. If that conversation happens before you submit, the "spoken to anyone about a role" answer becomes Yes. The other "Bridgewater" hits in the CRM (`christopher-stout.md`, `gianni-del-sontro.md`, `stephen-g-waldis.md`) are Bridgewater, NJ, the town, not the firm.

### What's missing: Kenneth must supply
- **Required uploads and fields only you have:** the transcript, the test choice and three percentile bands, the exact GPA (it must match the transcript), both "how did you hear" answers, the family/household affiliation question, the conflict questions, the interviewing/offers question and the EEO fields. Then click submit.
- **Optional writing sample:** use something that already exists. Hunter found only `Downloads\Merck and CO DCF model .xlsx` for the Merck thesis, which is a model, not writing. If there is a written Merck pitch or a written FOMC project summary, attach that. Otherwise skip it. The form says there's "no expectation you write something new".
- **Two things to redo before you submit.** (1) The cover-letter PDF (built 2026-11-12) is stale: it predates the Industrials edit and the 314-word text. Rebuild it from the letter above, then attach the new one. (2) The BUYSIDE-SELLSIDE resume PDF was regenerated 2026-11-20 22:33 (it prints "GPA: 3.9 / 4.0" and industrials, and no "Expected" line), but the ATS check (5,502 chars, 23.3%) was run on the older build. Re-run it. The exact GPA you type must match your transcript.
- **Not addressed, because nothing on file supports it:** a stated macro view of your own (the posting wants views "from the first week"), and the posting's named research priorities (modern mercantilism, the macro effects of AI). Expect both in a first round. Bring a view you actually hold. Hunter won't write one for you.
