---
employer: "Dalio Family Office"
role: "2027 Summer Intern, Investment Global Macro"
lane: "s-and-t"
status: "open"
term: "Summer 2027"
class_years: "stated: none (posting: 'Currently enrolled in a bachelor's degree, with exceptional academic performance'; 'All majors are welcome to apply')"
eligible: "yes"
location: "New York, NY (in-office)"
seat: "nyc"
seat_note: "posting: 'This internship will require in-office presence in New York City.' Application form (?questions=true, 2026-11-21): 'This role will be hybrid in office 3-5 days a week.' Greenhouse location 'New York, NY'"
housing: ""
housing_note: ""
work_mode: "hybrid"
pay: "paid"
pay_note: "stated: 'a weekly wage of $2,800- $3,461(based upon a 40-hour work week). This position is eligible for statutory benefits only.'"
opens: "2026-07-28"
closes: ""
date_confidence: "stated"
score: 83
score_note: "Eligibility 35/35: enrolled bachelor's, no class bar, 3.9 GPA meets 'exceptional academic performance'. Edge 15/25: Fed reaction-function model in Python and its published futures benchmark map to the posting's research-in-Python ask; no statistics coursework claimed. Vector 16/20: global macro markets research, closest buy-side seat to the S&T compass. Timing 7/10: no close stated, 2 seats. Logistics 10/10: NYC, Jun-Aug, ~$70-87/hr."
apply_url: "https://job-boards.greenhouse.io/dforeferrals/jobs/6127933004"
source_urls:
  - https://boards-api.greenhouse.io/v1/boards/dforeferrals/jobs/6127933004
lead_urls: []
crm_link: ""
packet: "drafted"
cv_variant: "S&T"
ats: "pass (2026-11-21)"
reviewed: "2026-11-21"
sourced: "2026-11-21"
applied: ""
revisit: ""
program: "not-insight"
last_verified: 2026-11-21
---

# Dalio Family Office — 2027 Summer Intern, Investment Global Macro

## Why this fits (or doesn't)
The best of this batch. Two seats on the Global Macro team, which works with Ray Dalio on macro and markets research and codifies investment rules "by programming them in Python". His Fed reaction-function model (ordered-logit, walk-forward, benchmarked against fed funds futures) is exactly that kind of work. It is a research seat, not deal investing or trading, but macro is the nearest buy-side lane to S&T.

## Eligibility check
Posting: "Currently enrolled in a bachelor's degree, with exceptional academic performance". No class year, "All majors are welcome to apply". Eligible yes, this cycle (Jun-Aug 2027: "typically starts in June and runs through the end of August"). "We are unable to provide immigration sponsorship for this position." Also: "Ability to work highly flexible hours", which conflicts with nothing in summer.

Work mode: the internship paragraph says in-office in NYC. The benefits list separately says "Hybrid work environment"; that reads as firm-wide boilerplate, so the role-specific line wins and it is recorded in-person.

Dates: the posting states no close date. A lead relayed that the 2026 cycle closed 2026-01-30; that is aggregator-sourced and unconfirmed, so it is not recorded as `closes:`. Two seats and a posting live since 2026-07-28 argue for applying early.

## Referral path
None in CRM.

## Packet

### Header
**Dalio Family Office · 2027 Summer Intern, Investment Global Macro (Greenhouse dforeferrals req 6127933004) · closes: none stated (posting live since 2026-07-28, updated 2026-10-09; 2 seats) · New York City, June through end of August 2027, $2,800-$3,461 a week (stated).**
**Time to submit: ~12 min.** Contact fields, one resume upload, the cover letter (paste or PDF), one required text answer ("How did you hear"), a typed e-signature, GPA, and eleven Yes/No selects. No transcript, no test score, no essay. Four of the answers are yours only (see What's missing).

### Where to apply
https://job-boards.greenhouse.io/dforeferrals/jobs/6127933004 (Greenhouse, no account needed). Form fields read from `boards-api.greenhouse.io/v1/boards/dforeferrals/jobs/6127933004?questions=true` on 2026-11-21. Form not opened.

### CV variant + ATS result
Attach `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf` (built 2026-11-20 22:29). `cv_route.py check -v`: OK, `niche=st (bin/resume/learn.py)`.
ATS 2026-11-21 on that file: **hard checks pass** (text layer 5,201 chars, 1 page; name, email, phone, LinkedIn all parse; sections read EDUCATION → PROFESSIONAL EXPERIENCE → EXTRACURRICULAR ACTIVITIES & PROJECTS → SKILLS). Keyword coverage 26.7% of the top 30. The misses are the firm's own nouns (dalio, dfo, family) and words the page can't honestly carry: "statistics" and "macro" never appear as words, though the FOMC engine is a statistical model of a macro policy rule. The letter's first sentence says "statistical model" for that reason. The page is generated from `content.py`, so nothing gets stuffed into it.
*Optional:* Greenhouse shows the uploaded filename to the reader. If "S&T" in the name bothers you on a macro research seat, save a copy as `Lionel, Kenneth Resume.pdf` and upload that. It's the same file.

### Tailored resume bullets: interview and backup (the form has no experience box; every line is on the attached page)
- **Statistics and Python.** Built an ordered-logit model of the Federal Reserve's reaction function in dependency-free Python, fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings on point-in-time ALFRED vintages filtered by publication date: 84.6% directional accuracy against a 68.7% always-hold baseline.
- **Testing a rule against the market.** Benchmarked it against the fed funds futures strip rather than a baseline it could beat, and published the loss: the market prices moves 18.5 points better at equal false-alarm cost.
- **Model against real data.** Calibrated a two-sided limit order book simulator (TypeScript, Hawkes-process arrivals) against 1.2 million messages of real NASDAQ order-book data across three names instead of against its own assumptions; the tape falsified 5 parameters and 1 missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks across six names.
- **Investment research.** Co-Vice President, Hall Street Fund (student-managed investment fund): pitch investment ideas to the investment committee; authored the thesis behind a 200-share allocation to Merck & Co. *(The page also says "industrials equity research", and Merck is pharma. The page lists the industrials research and the Merck thesis as separate items; if asked how they relate, answer from what actually happened. Nothing on file says.)*
- **"A strong coder, comfortable flexing into other work."** Founded Auctus Systems & Ops, an AI implementation consultancy; shipped 8 working systems on Node and Postgres backends (deal origination, distress scoring, a client portal with Stripe billing).

### Cover letter: optional field, attach it (263 words; drafted 2026-11-21 to `os/career/cover-letters/PLAYBOOK.md`)

*Paste into the "Cover Letter" text box, or attach `Downloads\resume-2026-08\Lionel, Kenneth Cover Letter - Dalio Family Office.pdf` (built from this section by `build_pdf.py`; see Log). The letter says "student", not "sophomore": the S&T page prints no class year.*

> Dear Dalio Family Office Recruiting Team,
>
> In September I built a statistical model of the Federal Reserve's reaction function in Python, tested it against the market, and published the result: the market won. I'm a Mathematical Finance student at Seton Hall's Stillman School of Business, applying for one of the two Global Macro internships for Summer 2027.
>
> The model is an ordered logit fitted on 36 years of Fed decisions, written in dependency-free Python. I scored it walk-forward across 233 scheduled meetings on point-in-time ALFRED vintages filtered by publication date. It scored 84.6% directional accuracy against a 68.7% always-hold baseline. Beating that baseline proved little, so I benchmarked it against the fed funds futures strip, which prices moves 18.5 points better at equal false-alarm cost. I published the loss.
>
> Your Global Macro team works with Mr. Dalio to codify investment understanding into timeless and universal systems, typically in Python, and much of its research is published and read by policymakers. My model is one reaction function for one central bank, and the question I'd bring is how your team tests whether a rule holds across eras rather than fitting the one it was built on. On AI's impact on the economy, my vantage point is narrow but direct: at Auctus Systems & Ops, the AI implementation consultancy I founded, I build automations and agent systems for operators across M&A, real estate, capital markets and consumer products.
>
> I'd welcome the chance to talk about the reaction-function model and where it broke. Thank you for your time. I'm reachable at 917-703-1115 or lionelke@shu.edu.
>
> Kenneth Lionel

### PLAYBOOK §8 pre-ship result
1. Firm name: "Dalio Family Office" and "Mr. Dalio" only. No other firm is named (grep for Bridgewater, Goldman, JPM, Citi, Point72: 0 hits). PASS.
2. Word count: 263 (`wc -w`, after the 2026-11-21 claims review), inside the 250-320 default. The form sets no cap. PASS.
3. The hook is sentence 1 (a result, and the market won). Identity is sentence 2. PASS.
4. Swap test: P3 rests on this posting's own lines: the team that works with Mr. Dalio, codifying "timeless and universal investment systems" in Python, research "read by the top policymakers", and AI's impact on the economy as a research topic. No other firm's name fits. PASS.
5. Numbers: 36 years, 233, 84.6%, 68.7% and 18.5 are all printed on the S&T PDF, in the page's wording. PASS.
6. Every claim is on the attached page: FOMC engine (Sep 2026, dependency-free Python, ALFRED vintages, published the loss), Mathematical Finance at Stillman, and the Auctus line ("automations, and agent systems for operators across M&A, real estate, capital markets, and consumer products"). "Student", not "sophomore", because the page prints no class year. PASS.
7. Slop: `bin/slop/score.py` scores 0.0, clean, no tells. PASS.
8. The close has thanks and contact. No availability line, since nothing on file backs one beyond the summer and the form asks it directly. PASS.
9. One page in Garamond: see the build line in the Log.
10. An outside read by someone who knows you: not done. Your call.

### Short-answer bank: every field on the form (read from `?questions=true`, 2026-11-21)

| Field | Answer |
|---|---|
| First / Last name | Kenneth / Lionel |
| Preferred first name (optional) | Leave blank unless you use one |
| Email / Phone | lionelke@shu.edu / 917-703-1115 |
| Location (required) | Hoboken, NJ (the page's contact line) |
| Resume/CV | The S&T PDF above |
| Cover Letter (optional) | The letter above |
| LinkedIn Profile (appears twice) | https://linkedin.com/in/kenneth-lionel73 |
| Website (optional) | **Your call:** https://fomc-dashboard-sigma.vercel.app/fed, the live FOMC engine (HTTP 200, title "FOMC · reaction function", checked 2026-11-21). The letter says "published", and this is where a reader can see it. Open it first; leave blank if you don't want it read. |
| Electronic Record and Signature Disclosure (required text box) | Read it, then type **Kenneth Lionel**. It's a consent to receive documents from Marino Management, LLC electronically. |
| Ever engaged in recruiting, or spoken to anyone about a role, at DFO **or Bridgewater**? | **No, if you submit this before Bridgewater.** Your Bridgewater 2028 IA packet (`bridgewater-investment-associate-intern-2028`) is drafted and unsubmitted. If you submit Bridgewater first, answer **Yes** and paste: *"I applied to Bridgewater Associates' 2028 Investment Associate Intern program on [date]."* Add any conversation about a role if one has happened; hunter can't see that. ⚠ confirm |
| Ever worked at or with DFO or Bridgewater in any capacity? | No |
| How did you hear about the Dalio Family Office? (required) | **Yours to confirm.** Draft: *"I found the Global Macro internship posting on the Dalio Family Office's Greenhouse job board."* Use it only if that's how it reached you; otherwise write what happened. |
| You, a relative, partner or household member affiliated with an asset manager, institutional investor (incl. endowment or family office), or a broker-dealer in sales/trading? (required) | **Yours to answer.** It covers your family, which hunter can't see. For yourself: the Hall Street Fund is a student-managed investment fund, and over-disclosing costs nothing. If you answer Yes, paste: *"I am Co-Vice President of the Hall Street Fund, Seton Hall University's student-managed investment fund."* Add anything about the fund's ties to DFO or Bridgewater only if you know it; nothing on file says. ⚠ confirm |
| Legally authorized to work in the US? | Yes (`profile.yml`) |
| Need sponsorship now or in future? | No (`profile.yml`) |
| Consent to Recording | I Agree (your call) |
| Non-compete or other agreements that hinder your ability to work? | No ⚠ confirm (none on file) |
| What is your current GPA? | **3.9** (the page prints "GPA: 3.9 / 4.0"). Type exactly what your transcript shows if it differs. |
| "This role will be hybrid in office 3-5 days a week. Please acknowledge…" | **Yes** ⚠ confirm. It's June to August in NYC, and your 10-20 rule is summer seats full time and in person. |
| Demographic questions (optional) | Yours. Never automation's to answer. |

### Likely first-round prompts (prep, not on the form)
**"Walk me through something you built." (~110 words)** In September I built an ordered-logit model of the Fed's reaction function in dependency-free Python, fitted on 36 years of decisions. I scored it walk-forward across 233 scheduled meetings on point-in-time ALFRED vintages filtered by publication date. It scored 84.6% directional accuracy against a 68.7% always-hold baseline. Then I benchmarked it against the fed funds futures strip, and the market priced moves 18.5 points better at equal false-alarm cost. I published the loss. *(What you took from the gap is yours to add; hunter wrote no interpretation.)*

**"18.5 points of what?"** Recall: on the meetings where the Fed moved, the strip caught 18.5 points more of them at the same false-alarm rate (`Downloads\fomc-engine\README.md`: "18.5 points of recall"). Say it this way out loud. The page and the letter keep the page's wording.

**"What's your macro view?"** Not drafted. The posting wants "new ideas and perceptions that drive the research agenda", and a view has to be yours. Bring one you actually hold, with the indicator that would make you wrong.

### Referral path
None at DFO in CRM. `areas/network/contacts/ankur-patel.md` is ex-Bridgewater (Founder & CEO, Multimodal), one degree from a sibling firm, not DFO. The Bridgewater packet already routes him to extro, and extro is past 20 unsent drafts, so this packet adds no second ask. The other "Bridgewater" CRM hits (`christopher-stout.md`, `gianni-del-sontro.md`, `stephen-g-waldis.md`) are Bridgewater, NJ, the town.

### What's missing: Kenneth must supply
- **Four answers only you have:** the household/family affiliation question, the non-compete question, the "how did you hear" wording, and the Bridgewater question, which depends on which of the two applications you submit first.
- **Order matters.** DFO and Bridgewater ask about each other. Submit either one, then answer the other form's cross-question truthfully (the paste line is above).
- **Not addressed, because nothing on file supports it:** the posting asks for "data visualization", a "strong statistics skillset" and "ability to work highly flexible hours". The page has no stats coursework and no charting work. The FOMC and order-book models are the statistics evidence. Expect a stats question in a first round (logit vs. linear models, why walk-forward, what false-alarm cost means). Hunter wrote nothing about hours, because nothing on file states your availability beyond the summer.
- **Class year.** The page prints no graduation date (`content.py`, your 11-11 call), and the form doesn't ask. The letter says "student". If a screener asks, the answer is class of 2029, rising junior in Summer 2027. The posting sets no class bar ("Currently enrolled in a bachelor's degree").
- **The board is named `dforeferrals`.** The posting is public and the form has no referral-code field, so a cold application goes in like any other. Nothing on the page says referrals are required. A referral would still help, and there's none in the CRM.

## Log
- 2026-11-21 — Sourced and verified first-party (Greenhouse boards-api dforeferrals/6127933004, first published 2026-07-28, updated 2026-10-09). No close date stated. Gate pass, score 83, open, packet owed.
- 2026-11-21 — ATS hard checks pass on the S&T PDF (keyword coverage 26.7% of top 30, a report only). cv_variant S&T per cv_route; BUYSIDE-SELLSIDE (hedge-fund page, Bridgewater family) is the alternative to weigh at packet time.
- 2026-11-21 — Packet drafted (packet mode). ATS re-run on the S&T PDF: hard checks pass, 26.7% coverage. Form read first-party (?questions=true): no transcript, test or essay; it asks 'This role will be hybrid in office 3-5 days a week', so work_mode moves in-person -> hybrid (role-specific form line beats the general in-office sentence). It also asks about prior Bridgewater recruiting, so the DFO and Bridgewater 2028 IA answers depend on submit order.
- 2026-11-21 — reviewer: fresh-context pass (claude -p, Opus 5.5, no tools) found no overstated qualification but 4 unsupported statements hunter drafted: a 'True draft' how-did-you-hear answer that invented a research motive, a Bridgewater paste line asserting no conversations, 'data published before that meeting' (the page says only 'filtered by publication date'), and 'the next version' implying work in progress. All four fixed. Also: 'industrials' dropped from the Merck bullet, generic lines cut ('That is the work I want to learn', the capital maxim, 'My view of that comes from'), posting paraphrase corrected (research is published and read by policymakers), 'statistical model' added to the hook, the 18.5 unit (recall) put in prep only, FOMC site offered for Website, class-year and dforeferrals notes added. Letter 300 -> 289 words, slop 0.0.
- 2026-11-21 — Cover letter PDF built: `python os/career/cover-letters/build_pdf.py dalio-family-office-summer-2027-intern-investment-global-macro --firm "Dalio Family Office"` -> Downloads/resume-2026-08/Lionel, Kenneth Cover Letter - Dalio Family Office.pdf (289 words, 11.5pt Garamond, 1 page, text ends 490/728pt). Preview PNG checked by eye: one page, white space visible, no clipping. Not queued: apply-queue.md is at its 5-item cap with dated closes, and this role states none.
- 2026-11-21 — claims review against the S&T PDF text (pypdf), 24 claims traced. Fixed 6: letter "not on today's revised data" cut (gloss past "filtered by publication date"); letter and prep "84.6% of decisions directionally right" restated to the page's "84.6% directional accuracy against a 68.7% always-hold baseline"; letter motive "because the gap ... is the most useful thing the model found" cut to "I published the loss."; prep "so it only saw data published by each meeting" cut (same gloss the reviewer removed from the letter) and its "the strip knows something my model doesn't" interpretation cut; Merck note no longer scripts "the Merck thesis was a separate pitch" (not on file); HSF paste line's "no interface with Bridgewater or DFO" sentence cut (not on file); score_note "published macro/markets research" -> "published futures benchmark". Letter 289 -> 263 words, slop 0.0, PDF rebuilt (11.5pt, 1 page, text ends 476/728pt; prior copy archived). The "18.5 points of recall" prep line stays: it is sourced to `Downloads\fomc-engine\README.md` line 76, not the PDF, and says so.
