**Resume to attach:** `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`

# Cboe Global Markets - Enterprise Strategy & Corporate Development Intern (R-4805)

**Role file:** `areas/career/roles/cboe-enterprise-strategy-corp-dev-intern-2027.md` (score 86, gate pass, not edited by this packet).
**Where to apply:** https://cboe.wd1.myworkdayjobs.com/External_Career_CBOE/job/Chicago-IL/Enterprise-Strategy---Corporate-Development-Intern_R-4805
**Close date:** none stated. Cboe's student page says "We review applications on a rolling basis." Posted 2026-11-04, 17 days ago.
**Time to submit: about 25 minutes (estimate).** Workday needs an account with a password, so the sign-up, the resume upload, the parsed-experience cleanup and the questionnaire are yours. Nothing here was opened in a portal or submitted.
**Select New York** as the office. In person. Pay stated: $22.00 to $42.00 per hour.

---

## 1. Posting, re-read first-party (2026-11-21)

Retrieved from Cboe's own Workday CXS endpoint (HTTP 200): `https://cboe.wd1.myworkdayjobs.com/wday/cxs/cboe/External_Career_CBOE/job/Chicago-IL/Enterprise-Strategy---Corporate-Development-Intern_R-4805`. No drift from the role file.

| Field | What the posting says (verbatim where quoted) |
|---|---|
| Title / req | "Enterprise Strategy & Corporate Development Intern", R-4805, `canApply: true`, Full time |
| Locations | Primary "Chicago, IL"; `additionalLocations: ['New York, NY']`; text: "Must be able to commute to Chicago, New York, or Lenexa office location" |
| Eligibility | "applicants must be enrolled in a university or college program and should not be scheduled to graduate before December of the internship year" |
| Term | "Our internship program runs from June to August and you will wrap up your internship with a final presentation and retreat." The year is not printed. Posted 2026-11-04, so Summer 2027 is an inference. |
| Work authorization | "This position is not eligible for visa sponsorship. Candidates must be legally authorized to work in the United States without the need for employer sponsorship now or in the future." |
| Pay | "The national new hire base pay range for this job in the United States is $22.00 - $42.00 per hour." and "individual pay is determined by years of education completed." |
| Cover letter | **Not asked for.** The posting never mentions one. Cboe's student page (`careers.cboe.com/us/en/student`, linked from the posting, read through a fetch summary) says: "Our simple application needs only your latest resume." |
| Form questions | Workday carries a questionnaire for this req (`questionnaireId` is set). Its questions sit behind sign-in and were **not read**. |

What the desk does, in the posting's words: "Conduct research on industry & product trends, competitive positioning, and market structure developments"; "Build analytical frameworks and conduct financial analysis on business initiatives including business case development"; "Assist in evaluating potential acquisitions, partnerships, and investments including financial modeling, market sizing and valuation analysis"; "drafting slides and memos that distill complex analysis into actionable insights for leadership discussion."

Stand-outs it lists: "Prior experience working in the financial industry, investment banking, consulting, private equity or corporate strategy"; "familiarity with derivatives and market structure"; "Financial modeling skills"; "Proficiency in excel and PowerPoint".

---

## 2. Resume variant and ATS result

- **Variant: S&T.** It matches `cv_variant: "S&T"` on the role file, and `cv_route.py check` (run 2026-11-21) lists this role as OK, not REVIEW.
- **Why this page fits:** it is the only routed page that carries the limit order book simulator, which is the market-structure evidence the posting asks for. It also keeps the deal-sourcing seat, the Li Auto model and the ExxonMobil/Pioneer analysis.
- **ATS check, run 2026-11-21 against the full posting text:** all hard checks PASS (text layer present, 5,201 chars, 1 page; name, email, phone and LinkedIn all parsed). Exit 0. Keyword coverage 46.7% of the top 30 terms. The missing terms are mostly posting furniture (pay range, graduate December, student page). Two are real: "corporate development" and "market structure" do not appear on the page as phrases.
- **Read with pypdf before writing anything below.** Every claim about you in sections 3 to 6 is in that PDF's text. What the page does **not** print is listed in section 8.
- A `STRATEGY` page was built into the resume folder today at 13:02. It is not in `profile.yml` or in the router's known variants, and it is not what the role file names, so it is not used here. Your call if you want it instead.

---

## 3. Tailored bullets (5)

Each one: the posting line it answers, the bullet as the S&T page prints it, and a re-angled version for a Workday "My Experience" box or a recruiter screen. The re-angled versions reorder words. They add no fact and change no number.

**1. Acquisition screening** - answers "Assist in evaluating potential acquisitions, partnerships, and investments"
- On the page: "Screened 300+ lower middle-market targets across manufacturing, automotive, transportation, and legacy industrials, working through CIMs, P&Ls, and full financial statements to assess business quality, earnings durability, and acquisition fit."
- Re-angled: Screened 300+ lower middle-market acquisition targets across manufacturing, automotive, transportation and legacy industrials, working through CIMs, P&Ls and full financial statements to assess business quality, earnings durability and acquisition fit.

**2. Synthesis and prioritization** - answers "Ability to synthesize complex information into clear insights" and "manage multiple assignments & priorities"
- On the page: "Advanced 100+ opportunities to the pre-LOI stage by synthesizing diligence findings, weighing downside and upside drivers, and prioritizing the pipeline against mandate criteria."
- Re-angled: Synthesized diligence findings, weighed downside and upside drivers and prioritized the pipeline against mandate criteria, advancing 100+ opportunities to the pre-LOI stage.

**3. Financial modeling and valuation** - answers "Financial modeling skills" and "financial modeling, market sizing and valuation analysis"
- On the page: "Built a three-statement model, DCF, and comparable company analysis on Li Auto Inc. in a four-person team." and "Delivered a Buy-rated pitch grounded in valuation, sensitivity, and an explicit risk/reward case."
- Re-angled: Built a three-statement model, DCF and comparable company analysis on Li Auto Inc. (NASDAQ: LI) in a four-person team, and delivered a Buy-rated pitch grounded in valuation, sensitivity and an explicit risk/reward case.

**4. M&A analysis** - answers "evaluating potential acquisitions ... valuation analysis"
- On the page: "Produced the M&A analysis of ExxonMobil's $59.5 billion all-stock acquisition of Pioneer Natural Resources ($64.5 billion enterprise value)."
- Re-angled: As M&A Analyst, Oil & Gas, in the High Finance Club, produced the M&A analysis of ExxonMobil's $59.5 billion all-stock acquisition of Pioneer Natural Resources ($64.5 billion enterprise value).

**5. Market structure** - answers "market structure developments" and "familiarity with derivatives and market structure"
- On the page: "Built a two-sided limit order book in TypeScript where a market-making seat and an execution seat trade one shared price-time-priority book, with self-trade prevention, Hawkes-process arrivals, and a Nasdaq-style closing auction; execution is scored against Almgren-Chriss implementation-shortfall benchmarks." and "Calibrated it against 1.2 million messages of real NASDAQ order-book data across three names instead of against its own assumptions; the tape falsified 5 parameters and 1 missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks across six names."
- Re-angled: Built a two-sided limit order book in TypeScript with a shared price-time-priority book, self-trade prevention and a Nasdaq-style closing auction, then calibrated it against 1.2 million messages of real NASDAQ order-book data across three names. The tape falsified 5 parameters and 1 missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks across six names.

**Two spares, verbatim from the page:**
- For "Management Presentations": "Produce industrials equity research and pitch investment ideas to the investment committee; authored the thesis behind a 200-share allocation to Merck & Co."
- For derivatives: "Benchmarked it against the fed funds futures strip rather than a baseline it could beat, and published the loss: the market prices moves 18.5 points better at equal false-alarm cost."

---

## 4. Short-answer bank

Written for the questionnaire or a recruiter screen. Every fact about you is on the S&T page. Cboe facts come from the posting or from `cboe.com/about` (read 2026-11-21 through a fetch summary).

**Why Cboe? (96 words)**
Cboe calls itself a derivatives and exchange network, with options, futures, cash equities and FX in one company. I've built the mechanism layer of that at small scale: a two-sided limit order book with price-time priority and a Nasdaq-style closing auction, calibrated against 1.2 million messages of real NASDAQ order-book data. That project taught me how a matching book behaves. It taught me nothing about how an exchange decides what to list, buy or build next. That question belongs to this team, and the Options Institute courses are the derivatives education my resume doesn't have yet.

**Why Enterprise Strategy & Corporate Development? (85 words)**
The posting describes two kinds of work: research on competitive positioning and market structure, and support on evaluating potential acquisitions and investments. I've done an early version of the second. At Acquisition Network I screened 300+ lower middle-market targets and advanced 100+ to the pre-LOI stage. In the High Finance Club I produced the M&A analysis of ExxonMobil's $59.5 billion all-stock acquisition of Pioneer Natural Resources. I want to do that work inside a company, where the test is whether a deal fits the strategy.

**Walk us through a financial model you built. (65 words)**
For the Point72 Equity Research Case Study I built a three-statement model, a DCF and a comparable company analysis on Li Auto (NASDAQ: LI) in a four-person team. We delivered a Buy-rated pitch grounded in valuation and sensitivity work, with an explicit risk/reward case. My technical line covers the rest of the toolkit: precedent transactions, M&A accretion/dilution and financial statement analysis, with Excel and Python.

**Tell us about a time you turned complex information into a clear recommendation. (58 words)**
At Acquisition Network the inputs were CIMs, P&Ls and full financial statements. The output was a call on business quality, earnings durability and acquisition fit, ranked against the mandate. I screened 300+ lower middle-market targets that way and advanced 100+ opportunities to the pre-LOI stage by synthesizing diligence findings and weighing the downside and upside drivers on each.

**How familiar are you with derivatives and market structure? (103 words)**
Market structure is the stronger half. I built a two-sided limit order book in TypeScript where a market-making seat and an execution seat trade one shared book, with self-trade prevention, Hawkes-process arrivals and a Nasdaq-style closing auction. I calibrated it against 1.2 million messages of real NASDAQ order-book data across three names. The tape falsified 5 parameters and 1 missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks across six names. My derivatives evidence is narrower. I benchmarked my Fed reaction-function model against the fed funds futures strip, and my training includes Forage's Bank of America Global Markets S&T program.

**Tell us about a time your analysis was wrong. (69 words)**
In September I built an ordered-logit model of the Federal Reserve's reaction function, fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings. It reached 84.6% directional accuracy against a 68.7% always-hold baseline. Then I benchmarked it against the fed funds futures strip instead of a baseline it could beat. The market priced moves 18.5 points better at equal false-alarm cost, and I published that loss.

**Describe your experience presenting analysis to decision-makers. (56 words)**
At the Hall Street Fund, a student-managed investment fund, I produce industrials equity research and pitch investment ideas to the investment committee. I authored the thesis behind a 200-share allocation to Merck & Co. As Co-Vice President I also oversee the fund's pitch process. The Li Auto case ended the same way, in a Buy-rated pitch.

**How do you manage multiple assignments and priorities? (63 words)**
By ranking them, the same way I prioritized a deal pipeline against mandate criteria. Since January 2026 I've been the founder of Auctus Systems & Ops and Alt. Ego while serving as Co-Vice President of the Hall Street Fund and as an M&A analyst in the High Finance Club, with a 3.9 GPA. Through March 2026 that overlapped with the Acquisition Network internship.

**Which office? (one line)**
New York. I'm based in Hoboken, NJ.

---

## 5. Cover letter

**The posting does not ask for one, so none is required.** Cboe's student page says the application "needs only your latest resume." If the Workday form shows an optional cover-letter upload or a free-text box, use the statement below (paste-box length, 197 words in the body). Not built as a PDF.

> Dear Cboe Enterprise Strategy & Corporate Development Team,
>
> In September I built a limit order book simulator with a Nasdaq-style closing auction, calibrated it against 1.2 million messages of real NASDAQ order-book data, and watched the tape falsify 5 of my parameters. I'm a Mathematical Finance student at Seton Hall (3.9 GPA), applying for the Enterprise Strategy & Corporate Development internship in New York.
>
> The other half of your posting is deal work, and I've done the first stage of it. As an investment banking intern in deal sourcing at Acquisition Network, I screened 300+ lower middle-market targets through CIMs, P&Ls and full financial statements, and advanced 100+ to the pre-LOI stage. I've built a three-statement model and a DCF on Li Auto, with a comparable company analysis, in a four-person team.
>
> Cboe puts both on one desk: market structure research and acquisition evaluation, inside a company that calls itself a derivatives and exchange network. Derivatives is where my resume is thinnest. Your posting pairs the internship with Options Institute courses, the education I'm missing.
>
> I'm based in Hoboken and available in the New York office for the June to August program. Thank you for your time. I can be reached at lionelke@shu.edu or 917-703-1115.
>
> Best,
> Kenneth Lionel

**Playbook §8 checklist:** 1. Firm name "Cboe" throughout. "Acquisition Network", "Li Auto" and "NASDAQ" appear because they are on the resume; NASDAQ is the data source, and a reader at a rival exchange will see it on the page anyway. Your call whether to keep it in sentence one. 2. 197 words in the body, inside the 150 to 200 paste-box range. 3. Hook in sentence one, identity in sentence two. PASS. 4. Swap test: paragraph 3 names the desk's two functions, Cboe's own self-description and the Options Institute. PASS. 5 and 6. Numbers on the S&T page: 1.2 million, 5, 3.9, 300+, 100+, four-person. PASS. "Available ... for the June to August program" is availability, not a resume fact, and is yours to confirm. 7. Slop score 0.0, clean. 8. Close carries availability, thanks and contact. PASS. 9. No PDF built. 10. Nobody has read it. Reviewer pass NOT run (this worker cannot spawn one).

---

## 6. Availability line

> Available in person at Cboe's New York office for the full June to August program. Based in Hoboken, NJ.

"Hoboken, NJ" is on the resume. The June to August window is the posting's. **The commitment itself is yours to confirm:** the posting prints no year and no exact dates, and `profile.yml` has `earliest_start_date: ASK_KENNETH`.

---

## 7. Form fields (from `areas/career/profile.yml`, not from the resume)

| Field | Answer | On the S&T page? |
|---|---|---|
| Name | Kenneth Lionel | yes |
| Email | lionelke@shu.edu | yes |
| Phone | 917-703-1115 | yes |
| Location | Hoboken, NJ | yes |
| LinkedIn | https://linkedin.com/in/kenneth-lionel73 | yes |
| School | Seton Hall University, Stillman School of Business | yes |
| Degree / major | Bachelor of Science, Mathematical Finance | yes |
| GPA | 3.9 / 4.0 | yes |
| Expected graduation | May 2029 | **no, profile.yml only** |
| Authorized to work in the US | Yes | no, profile.yml (you confirmed 2026-08-28) |
| Requires sponsorship (now / future) | No / No | no, profile.yml (you confirmed 2026-08-28) |
| Office | New York | profile.yml preference |
| Website | ASK_KENNETH | - |
| Transcript | ASK_KENNETH (the posting does not ask for one) | - |
| Date of birth, EEO self-identification | yours only | - |

Eligibility against the posting: a May 2029 graduation is after December 2027, so the "should not be scheduled to graduate before December of the internship year" line clears. Workday parses the resume on upload (`includeResumeParsing: true`), so check the auto-filled experience entries against the PDF before you continue.

---

## 8. What's missing (you supply)

- **The graduation date is not printed on the S&T page**, or on any variant checked today (MASTER, FINANCE, IB, STRATEGY). The posting's only eligibility test is a graduation date, and a recruiter reading the PDF alone cannot see that you pass it. The form field covers it if Workday asks. Nothing in this packet states your class year in prose for that reason.
- **PowerPoint is not on the page.** The posting lists "Proficiency in excel and PowerPoint". Excel is on the technical line; PowerPoint is not, so no answer here claims it. If the form asks, answer it yourself.
- **No derivatives product work and no market-sizing work on the page.** The short answers say so plainly and do not stretch the futures-strip benchmark into either.
- **No corporate strategy or consulting entry on the S&T page.** The "Strategy Consulting (BCG)" training line is the only strategy item, and it is not used above.
- **The Workday questionnaire was not read.** If it asks something the bank above doesn't cover, don't improvise a number. Everything usable is in section 3.
- **Availability and start date** (section 6), and any pay-expectation field. The posting sets pay "by years of education completed"; that field is yours.
- **Referral.** `areas/network/contacts/bill-cody.md` is the only Cboe contact in the CRM: Director of Sales & Institutional Relationship Management, status cold, never touched, and blocked behind `kimberly-unger.md`. He is not on the strategy desk. He is not named anywhere in this packet's application text, and should not be until you've spoken. The role file already hands this to extro.

---

## Verification (2026-11-21)

- Posting fetched first-party from the Workday CXS endpoint, HTTP 200, 9,426 bytes. Quotes above are copied from that response.
- Resume text extracted with pypdf from the S&T PDF (1 page). All five "On the page" bullets and both spares matched the extracted text as exact strings after rejoining wrapped lines. Every number in sections 3 to 6 was checked against the same text.
- `ats_check.py` exit 0. `cv_route.py check`: this role is not in the REVIEW list.
- `bin/slop/score.py` on sections 4 and 5 together: 0.0, clean, no tells. Three list-of-three hits in the first draft were reworded.
- Not done: reviewer pass, cover-letter PDF, any portal action. The role file's `packet:` field still reads `none` because this worker was told to write only this file.
