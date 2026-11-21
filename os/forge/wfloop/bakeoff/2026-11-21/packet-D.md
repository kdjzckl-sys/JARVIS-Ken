Attach: C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf

# Packet D: Cboe Global Markets, Enterprise Strategy & Corporate Development Intern (R-4805)

- **Role file:** `areas/career/roles/cboe-enterprise-strategy-corp-dev-intern-2027.md` (`cv_variant: "S&T"`, score 86, gate pass)
- **Apply URL:** https://cboe.wd1.myworkdayjobs.com/External_Career_CBOE/job/Chicago-IL/Enterprise-Strategy---Corporate-Development-Intern_R-4805
- **Posting re-read first-party:** 2026-11-21, Cboe Workday CXS API (`/wday/cxs/cboe/External_Career_CBOE/job/Chicago-IL/Enterprise-Strategy---Corporate-Development-Intern_R-4805`). Returned: title "Enterprise Strategy & Corporate Development Intern", jobReqId R-4805, location Chicago, IL, additionalLocations New York, NY, startDate 2026-11-04, timeType Full time, canApply true, no end date. Pay stated: "$22.00 - $42.00 per hour". Eligibility stated: "should not be scheduled to graduate before December of the internship year". Program: "runs from June to August". Nothing in the posting changed against the role file.
- **Cover letter:** the posting does not ask for one. None drafted. If the Workday form shows an optional cover-letter upload, leave it empty.
- **Office:** select **New York** ("Must be able to commute to Chicago, New York, or Lenexa office location").
- **Submit tier:** B (named requisition) and C (Workday account with password). Kenneth creates the account and clicks submit. Nothing here was submitted and no portal was opened.
- **Time to submit:** about 30 minutes. Workday account creation and email verification take about 5, resume upload and fixing Workday's parsed experience fields take about 15, and the questions take about 10.
- **ATS gate:** `bin/resume/ats_check.py --cv "...S&T.pdf" --posting <posting text>` exited 0. All 5 hard checks pass. Keyword coverage is 46.7% of the top 30 terms. "Corporate development" and "market structure" are missing as literal terms; the resume supports neither phrase verbatim, so nothing was inserted.

---

## 1. Resume variant

**`Lionel, Kenneth Resume - S&T.pdf`** (1 page, text layer read with pypdf on 2026-11-21).

This is the PDF the role file's `cv_variant: "S&T"` names, and ROLE-SPEC requires the packet to name the same PDF the field does. Every claim below was checked against this PDF's extracted text and nothing else. The PDF does **not** print a graduation date or PowerPoint, so neither appears below as a resume claim (see section 5).

---

## 2. Tailored bullets (ordered for this desk)

Use these to fix Workday's parsed experience fields, or as talking points. They are the PDF's own bullets, trimmed and reordered to lead with what the posting asks for (evaluating acquisitions, financial modeling and valuation, strategic research, management communication). No number or scope goes past the PDF.

**Acquisition Network | Hoboken, NJ | Investment Banking Intern, Deal Sourcing | Oct 2025 to Mar 2026**
- Screened 300+ lower middle-market targets across manufacturing, automotive, transportation, and legacy industrials, working through CIMs, P&Ls, and full financial statements to assess business quality, earnings durability, and acquisition fit.
- Advanced 100+ opportunities to the pre-LOI stage by synthesizing diligence findings, weighing downside and upside drivers, and prioritizing the pipeline against mandate criteria.

**High Finance Club | South Orange, NJ | M&A Analyst, Oil & Gas | Sep 2025 to Present**
- Produced the M&A analysis of ExxonMobil's $59.5 billion all-stock acquisition of Pioneer Natural Resources ($64.5 billion enterprise value).

**Point72 Equity Research Case Study | Seton Hall University | Team of Four: Li Auto Inc. (NASDAQ: LI) | Oct 2025**
- Built a three-statement model, DCF, and comparable company analysis on Li Auto Inc. in a four-person team.
- Delivered a Buy-rated pitch grounded in valuation, sensitivity, and an explicit risk/reward case.

**Trading Floor | Independent Research | Two-Sided Limit Order Book Simulator, Calibrated to NASDAQ ITCH Data | Sep 2026**
- Built a two-sided limit order book in TypeScript with price-time priority, self-trade prevention, Hawkes-process arrivals, and a Nasdaq-style closing auction; execution is scored against Almgren-Chriss implementation-shortfall benchmarks.
- Calibrated it against 1.2 million messages of real NASDAQ order-book data across three names; the tape falsified 5 parameters and 1 missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks across six names.

**FOMC Reaction-Function Engine | Independent Research | Sep 2026**
- Built an ordered-logit model of the Federal Reserve's reaction function in dependency-free Python, fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings: 84.6% directional accuracy against a 68.7% always-hold baseline.
- Benchmarked it against the fed funds futures strip and published the loss: the market prices moves 18.5 points better at equal false-alarm cost.

**Hall Street Fund (Student-Managed Investment Fund) | South Orange, NJ | Co-Vice President | Aug 2025 to Present**
- Produce industrials equity research and pitch investment ideas to the investment committee; authored the thesis behind a 200-share allocation to Merck & Co.
- Oversee the fund's pitch process and general-meeting programming, and interview incoming analysts alongside the Presidents.

**Auctus Systems & Ops | Hoboken, NJ | Founder | Jan 2026 to Present**
- Founded an AI implementation consultancy building custom software, automations, and agent systems for operators across M&A, real estate, capital markets, and consumer products; built a 970+ target outbound pipeline in-house.
- Shipped 8 working systems on Node and Postgres backends (deal origination, distress scoring, a client portal with Stripe billing), scoped from gap research across 10+ industries.

**WOW Brand | New York, NY | Business Development Intern, Outbound | May 2026 to Aug 2026**
- Closed $3M+ in payment processing by identifying merchants, presenting WOW Brand's payment solutions, and assessing each business's needs.

**Alt. Ego | Hoboken, NJ | Founder | Jan 2026 to Present**
- Own product strategy, AI workflow design, and go-to-market for a consumer identity-intelligence platform building toward a 2026 beta.

**Skills line for Workday's skills field** (from the PDF's Technical line): Financial statement analysis; valuation (DCF, comps, precedent transactions); three-statement modeling; equity research; M&A accretion/dilution; Excel; Python.

---

## 3. Short-answer bank

These are drafts in Kenneth's voice for him to read and edit. Every fact about him traces to the PDF (trace table in section 6). Facts about Cboe come only from the posting. The posting itself has no written questions, so these cover what Workday screening questions and a first-round screen usually ask.

**Tell us about yourself (about 100 words)**
I study Mathematical Finance at Seton Hall's Stillman School of Business and hold a 3.9 GPA. From October 2025 to March 2026 I was an investment banking intern on deal sourcing at Acquisition Network. There I screened 300+ lower middle-market targets through CIMs, P&Ls and full financial statements and advanced 100+ to the pre-LOI stage. I founded Auctus Systems & Ops, an AI implementation consultancy, and have shipped 8 working systems on Node and Postgres. On the markets side, I built a limit order book simulator calibrated to 1.2 million messages of NASDAQ order-book data. I am also Co-Vice President of the Hall Street Fund, a student-managed investment fund.

**Why Cboe?**
Most of what I have built points at the same question: how a market actually clears. My order-book simulator runs price-time priority, self-trade prevention and a Nasdaq-style closing auction. When I calibrated it against real NASDAQ data, the tape falsified 5 of my parameters. That taught me the plumbing matters more than the model you put on top of it. Cboe builds that plumbing for a living, and its business is the market infrastructure and tradable products itself. An exchange's strategy team is where questions about product, competition and market structure get decided for real, and the Options Institute courses would let me learn the exchange side properly instead of from the outside.

**Why Enterprise Strategy & Corporate Development?**
The corporate development half of this role is the work I did at Acquisition Network: deciding whether a business fits a mandate. I screened 300+ lower middle-market targets for business quality, earnings durability and acquisition fit, then moved 100+ to pre-LOI. The modeling half is what I have practiced on my own. That includes a three-statement model, DCF and comps on Li Auto, and an M&A analysis of ExxonMobil's $59.5 billion all-stock acquisition of Pioneer. The strategy half is the part I want to learn. Seeing how an exchange weighs an acquisition or a partnership against building in-house is the view I can't get from a target's CIM.

**Describe an analysis you are proud of.**
I built an ordered-logit model of the Fed's reaction function, fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings. It hit 84.6% directional accuracy against a 68.7% always-hold baseline, on point-in-time ALFRED vintages filtered by publication date. Then I benchmarked it against the fed funds futures strip instead of a baseline I knew I could beat, and published the result: the market prices moves 18.5 points better at equal false-alarm cost. I'm proud of it because I reported the loss. A business case is only useful to leadership if it's tested against the real alternative.

**Tell us about a time you synthesized complex information into a recommendation.**
At Acquisition Network, each target arrived as a CIM, P&Ls and full financial statements. My job was to turn that into a call: does this business fit the mandate, and how durable are its earnings? I weighed downside and upside drivers for each one and prioritized the pipeline against the mandate criteria. 100+ of the 300+ targets I screened advanced to the pre-LOI stage. I did similar work at the Hall Street Fund, where I authored the thesis behind a 200-share allocation to Merck & Co. and pitched it to the investment committee.

**How do you manage multiple assignments and priorities?**
From January to March 2026 I was interning at Acquisition Network on deal sourcing while founding Auctus Systems & Ops and Alt. Ego, and serving as Co-Vice President of the Hall Street Fund. At the fund I oversee the pitch process and general-meeting programming, interview incoming analysts alongside the Presidents, and run its speaker events, office visits and networking nights. At the same time I was an M&A Analyst in the High Finance Club, where I produced the ExxonMobil and Pioneer analysis.

> Note for Kenneth: this answer lists what he carried at once, all dated on the PDF. It says nothing about how he manages it, because no method is on the resume. Add his own sentence on that if the form asks "how".

**What is your interest in capital markets, exchanges, derivatives and market structure?**
My main project is a two-sided limit order book where a market-making seat and an execution seat trade one shared book. Execution is scored against Almgren-Chriss implementation-shortfall benchmarks, and the corrected model passes 59 of 60 stylized-fact checks across six names. On derivatives, my FOMC model is benchmarked against the fed funds futures strip. I've also done the Citi Markets & Securities Services training and the Forage Bank of America Global Markets S&T and Citi Markets Quantitative Analysis programs. I'd like to learn listed options, Cboe's core product, through the Options Institute.

> Do not expand the derivatives line past this. The PDF shows the fed funds futures benchmark and the Forage and Citi programs, and nothing that supports claiming options experience.

**Cross-functional collaboration example**
In the Point72 equity research case study I built a three-statement model, DCF and comparable company analysis on Li Auto in a four-person team, and we delivered a Buy-rated pitch grounded in valuation, sensitivity and an explicit risk/reward case. At the Hall Street Fund I interview incoming analysts alongside the Presidents and run the fund's speaker events, office visits and networking nights.

**How did you hear about this role?**
Kenneth's answer. The lead came through his LinkedIn saves and Built In; the application itself is on Cboe's Workday. Pick whichever source the dropdown offers.

**Referred by an employee?**
**No.** Bill Cody (`areas/network/contacts/bill-cody.md`, Cboe Sales & Institutional Relationship Management) is a cold contact and has not agreed to refer. Don't name him on the form. The role file has already handed the referral angle to extro.

---

## 4. Availability line

> Available for the full June to August 2027 program, in person at the New York office.

Kenneth confirms before submitting: `profile.yml` has `earliest_start_date: ASK_KENNETH`, so the full-window availability is his to state. This is not a resume claim.

---

## 5. Form fields (not resume claims; sourced from `areas/career/profile.yml`, and Kenneth confirms each)

| Workday field | Answer | Source |
|---|---|---|
| Office | New York, NY | posting additionalLocations; seat gate |
| School / degree / major | Seton Hall University, Bachelor of Science, Mathematical Finance | PDF + profile.yml |
| GPA | 3.9 / 4.0 | PDF |
| Expected graduation | May 2029 | profile.yml (**not printed on the PDF**) |
| Currently enrolled | Yes | PDF lists Seton Hall with no end date; profile.yml |
| Legally authorized to work in the US | Yes | profile.yml (confirmed by Kenneth 2026-08-28) |
| Requires sponsorship now or in future | No | profile.yml (confirmed by Kenneth 2026-08-28) |
| Phone / email / LinkedIn | 917-703-1115 / lionelke@shu.edu / linkedin.com/in/kenneth-lionel73 | PDF |
| EEO self-identification | Kenneth only | profile.yml `kenneth_only` |

---

## 6. Claim trace (every number and scope against the PDF text)

| Claim used | PDF text (verbatim) |
|---|---|
| 3.9 GPA, Mathematical Finance, Stillman | "Bachelor of Science in Mathematical Finance \| GPA: 3.9 / 4.0"; "Seton Hall University, Stillman School of Business" |
| Acquisition Network, Oct 2025 to Mar 2026 | "Acquisition Network \| Hoboken, NJ Oct 2025 – Mar 2026 / Investment Banking Intern, Deal Sourcing" |
| 300+ targets; CIMs, P&Ls, full financial statements | "Screened 300+ lower middle-market targets ... working through CIMs, P&Ls, and full financial statements" |
| 100+ to pre-LOI | "Advanced 100+ opportunities to the pre-LOI stage" |
| ExxonMobil / Pioneer $59.5B, $64.5B EV | "ExxonMobil's $59.5 billion all-stock acquisition of Pioneer Natural Resources ($64.5 billion enterprise value)" |
| Li Auto 3-statement, DCF, comps; four-person team; Buy-rated pitch | "Built a three-statement model, DCF, and comparable company analysis on Li Auto Inc. in a four-person team." / "Delivered a Buy-rated pitch grounded in valuation, sensitivity, and an explicit risk/reward case." |
| Order book: price-time priority, self-trade prevention, closing auction, Almgren-Chriss | "one shared price-time-priority book, with self-trade prevention, Hawkes-process arrivals, and a Nasdaq-style closing auction; execution is scored against Almgren-Chriss implementation-shortfall benchmarks" |
| 1.2 million messages; 5 parameters + 1 mechanism; 59 of 60 across six names | "Calibrated it against 1.2 million messages of real NASDAQ order-book data across three names ... the tape falsified 5 parameters and 1 missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks across six names" |
| FOMC: 36 years, 233 meetings, 84.6% vs 68.7%, ALFRED vintages | "fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings: 84.6% directional accuracy against a 68.7% always-hold baseline, on point-in-time ALFRED vintages filtered by publication date" |
| Fed funds futures, 18.5 points | "Benchmarked it against the fed funds futures strip rather than a baseline it could beat, and published the loss: the market prices moves 18.5 points better at equal false-alarm cost." |
| Hall Street Fund Co-VP since Aug 2025; Merck 200 shares; interviews alongside Presidents | "Hall Street Fund (Student-Managed Investment Fund) \| South Orange, NJ Aug 2025 – Present / Co-Vice President"; "authored the thesis behind a 200-share allocation to Merck & Co."; "interview incoming analysts alongside the Presidents, and run its speaker events, office visits, and networking nights" |
| Auctus founded Jan 2026; 8 systems; Node and Postgres; 10+ industries; 970+ pipeline | "Auctus Systems & Ops \| Hoboken, NJ Jan 2026 – Present / Founder"; "Shipped 8 working systems on Node and Postgres backends ... scoped from gap research across 10+ industries"; "built a 970+ target outbound pipeline in-house" |
| Alt. Ego founded Jan 2026, 2026 beta | "Alt. Ego \| Hoboken, NJ Jan 2026 – Present / Founder"; "toward a 2026 beta" |
| WOW Brand $3M+ | "Closed $3M+ in payment processing" |
| Citi / Forage / BofA programs | "Markets & Securities Services (Citi); ... Forage virtual programs: Bank of America Global Markets S&T, Citi Markets Quantitative Analysis" |
| Excel, Python, valuation skills | "valuation (DCF, comps, precedent transactions); three-statement modeling; equity research; M&A accretion/dilution; ... Excel; Python" |

**Deliberately not claimed** (the posting asks for them and the PDF does not show them): PowerPoint, market sizing, options or listed-derivatives experience, slides or memos to executives, and an expected graduation date.
