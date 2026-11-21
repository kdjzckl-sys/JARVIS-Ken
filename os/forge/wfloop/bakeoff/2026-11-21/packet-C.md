Resume to attach: Lionel, Kenneth Resume - S&T.pdf (C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf)

# Cboe Global Markets, Enterprise Strategy & Corporate Development Intern (R-4805): application packet

Built 2026-11-21 against `areas/career/roles/cboe-enterprise-strategy-corp-dev-intern-2027.md`. Not submitted, no portal opened, no account created. The submit click is Kenneth's.

Apply (Workday, account-gated): https://cboe.wd1.myworkdayjobs.com/External_Career_CBOE/job/Chicago-IL/Enterprise-Strategy---Corporate-Development-Intern_R-4805

Time to submit: about 25 minutes. Workday account creation, the resume upload and parse cleanup, the questionnaire (not visible from outside the portal), and the self-ID screens that only Kenneth can answer.

Close date: none printed. Posted 2026-11-04. Pay $22.00 to $42.00 an hour. Score 86.

## Status: what Kenneth must supply before he clicks submit

1. **Start-date confirmation.** The program "runs from June to August." The posting prints no year, and the profile has `earliest_start_date: ASK_KENNETH`. The availability line below says Kenneth is available for the June to August program. He confirms that it holds against his spring finals date and any other offer before he pastes it. I do not know either.
2. **PowerPoint.** The posting lists "Proficiency in excel and PowerPoint." The attached PDF names Excel and does not name PowerPoint, so nothing below claims PowerPoint skill. If a Workday skills box asks, only Kenneth knows the honest answer.
3. **Form fields that are not on the PDF** (graduation date, work authorization, address, self-ID): the table under "Form fields" says which come from `areas/career/profile.yml` and which are Kenneth-only.
4. **No fresh-context reviewer pass was run.** I am a leaf and cannot spawn. I ran a mechanical check instead (see "Verification"). `.claude/agents/hunter.md` still wants the fresh-read before this goes into the queue.

## Posting, re-read first-party today

Source: Cboe's own Workday tenant. The public HTML page renders blank to a plain fetch, so the same tenant's CXS JSON for the same requisition was read (retrieved 2026-11-21): `https://cboe.wd1.myworkdayjobs.com/wday/cxs/cboe/External_Career_CBOE/job/Chicago-IL/Enterprise-Strategy---Corporate-Development-Intern_R-4805`. It returned `canApply: true`, `posted: true`, `startDate: 2026-11-04`, `timeType: Full time`, location Chicago, IL with additional location New York, NY, `includeResumeParsing: true`, and a `questionnaireId` (ffbfc05a525810010a1c51f95b490000). The questions inside it are not in the record.

Quoted from the posting text:

- Eligibility: "applicants must be enrolled in a university or college program and should not be scheduled to graduate before December of the internship year."
- Program: "Our internship program runs from June to August and you will wrap up your internship with a final presentation and retreat."
- Location: "Must be able to commute to Chicago, New York, or Lenexa office location". Select New York.
- Work mode: offices are named and no remote days are stated, so in-person.
- Authorization: "This position is not eligible for visa sponsorship. Candidates must be legally authorized to work in the United States without the need for employer sponsorship now or in the future."
- Pay: "The national new hire base pay range for this job in the United States is $22.00 - $42.00 per hour." Pay is set "by years of education completed."
- Duties: strategic analysis ("industry & product trends, competitive positioning, and market structure developments"); financial analysis ("business case development"); cross-functional work with "finance, product, data, and technology"; corporate development support ("evaluating potential acquisitions, partnerships, and investments including financial modeling, market sizing and valuation analysis"); management presentations ("drafting slides and memos").
- Stand-outs: "Prior experience working in the financial industry, investment banking, consulting, private equity or corporate strategy"; "Interest in capital markets, exchanges, or financial technology and familiarity with derivatives and market structure"; "Financial modeling skills"; "Proficiency in excel and PowerPoint".
- Cover letter: the posting text does not ask for one. See below.

## Gate check

- Five-field gate: employer, verbatim title, eligibility, dates and a first-party URL are all present.
- Track gate: `program: not-insight`; a paid internship. Seat gate: `seat: nyc`, in-person (25% bucket).
- Resume route: the role file's `cv_variant` is `S&T`, and this packet names the same PDF. `python bin/career/cv_route.py check` prints a REVIEW line for this role because the lane table expects FINANCE for `corp-dev`. I did not edit the role file. If Kenneth would rather lead with the FINANCE page, say so and this packet's bullets change; the S&T page was kept because it carries the order-book work that answers the posting's "market structure" line.
- ATS gate: `bin/resume/ats_check.py --cv "...S&T.pdf" --posting <posting text>` exit 0. Name, email, phone and LinkedIn all read from the text layer (5,201 characters, one page, pypdf). Keyword coverage 46.7% of the top 30 terms. Terms the PDF does not carry, reported and not stuffed: "corporate development", "market structure", "cboe". Nothing was added to chase them.

## Attach and form settings

- Resume: `Lionel, Kenneth Resume - S&T.pdf`.
- Cover letter: none attached.
- Office: New York, NY. Do not pick Chicago or Lenexa.
- Let Workday parse the resume, then check each parsed field against the PDF. Do not let it add skills the PDF does not list.

## Tailored bullets

Every line below is copied from the text layer of the S&T PDF (line wraps joined, nothing reworded). Use them as the Workday experience descriptions. They are grouped by the posting's own duty headings. The order is the order to lead with.

Corporate development support, "evaluating potential acquisitions":

> Screened 300+ lower middle-market targets across manufacturing, automotive, transportation, and legacy industrials, working through CIMs, P&Ls, and full financial statements to assess business quality, earnings durability, and acquisition fit.

> Advanced 100+ opportunities to the pre-LOI stage by synthesizing diligence findings, weighing downside and upside drivers, and prioritizing the pipeline against mandate criteria.

Financial analysis, modeling and valuation:

> Produced the M&A analysis of ExxonMobil's $59.5 billion all-stock acquisition of Pioneer Natural Resources ($64.5 billion enterprise value).

> Built a three-statement model, DCF, and comparable company analysis on Li Auto Inc. in a four-person team.

Market structure research:

> Calibrated it against 1.2 million messages of real NASDAQ order-book data across three names instead of against its own assumptions; the tape falsified 5 parameters and 1 missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks across six names.

(That bullet begins "it", so in a form field paste the line above it first: "Built a two-sided limit order book in TypeScript where a market-making seat and an execution seat trade one shared price-time-priority book, with self-trade prevention, Hawkes-process arrivals, and a Nasdaq-style closing auction; execution is scored against Almgren-Chriss implementation-shortfall benchmarks.")

Management presentations and judgment under challenge:

> Delivered a Buy-rated pitch grounded in valuation, sensitivity, and an explicit risk/reward case.

> Produce industrials equity research and pitch investment ideas to the investment committee; authored the thesis behind a 200-share allocation to Merck & Co.

Analytical honesty (use when a field asks for one more analytical project):

> Benchmarked it against the fed funds futures strip rather than a baseline it could beat, and published the loss: the market prices moves 18.5 points better at equal false-alarm cost.

## Cover letter

None. The posting text does not ask for one, and the task is to write one only when it does. If the Workday form shows an optional upload, the "Why Cboe" answer below is sized as a paste-box statement (under 200 words) and doubles as the letter's core. If Kenneth wants a full letter built to `os/career/cover-letters/PLAYBOOK.md`, that is a separate pass.

## Short-answer bank

The posting text has no application questions and the Workday questionnaire is not retrievable from outside the portal. These cover what this form type usually asks. Every number in them is printed on the S&T PDF or in the posting.

**Why Cboe, and why this team?** (paste-box length)

> This team does two things at once: it researches market structure and competitive position, and it builds the business case for what an exchange should build, buy or partner on. Those are the two halves of what I've done. On the market-structure side I built a limit-order-book simulator with a price-time-priority book and a Nasdaq-style closing auction, then calibrated it against 1.2 million messages of real NASDAQ order-book data. The tape falsified 5 of my parameters and 1 missing mechanism, and I rebuilt around what it showed. On the deal side I screened 300+ lower middle-market targets at Acquisition Network and advanced 100+ to the pre-LOI stage against mandate criteria. Your posting names the Options Institute courses, and that is the fastest way I can see to close my one real gap, which is derivatives: my only direct exposure so far is the fed funds futures strip I benchmarked my FOMC model against. I'd like to learn it inside an exchange, supporting the executive group's decisions.

**Why corporate development and strategy?**

> Because the hard part of deal work comes before the model: deciding what is worth modeling. At Acquisition Network I screened 300+ targets and advanced 100+ against mandate criteria, so every pass was a strategy question: why this business, what does it earn through a cycle, and what breaks the thesis. The Cboe seat adds the acquirer's side, plus competitor and market-structure research feeding that call. I can already build the three-statement model and the DCF; what I want is to see which questions executive management actually asks of them.

**Tell us about an analysis you built, and what it concluded.**

> The Li Auto case study, the Point72 Equity Research Case Study at Seton Hall. In a team of four I built the three-statement model, the DCF and the comparable company analysis, and we delivered a Buy-rated pitch grounded in valuation, sensitivity and an explicit risk/reward case. I also produced the M&A analysis of ExxonMobil's $59.5 billion all-stock acquisition of Pioneer Natural Resources ($64.5 billion enterprise value) as M&A Analyst, Oil & Gas, in the High Finance Club.

(Kenneth: the PDF prints what those two analyses were, not what they concluded, and I do not have your findings. If you want the answer to state the Li Auto price target or the ExxonMobil/Pioneer takeaway, add it from your own work files. I did not invent one.)

**Describe a time you turned complex information into a clear insight.**

> My FOMC model. I built an ordered-logit model of the Fed's reaction function in dependency-free Python and scored it walk-forward across 233 scheduled meetings on point-in-time ALFRED vintages filtered by publication date. It hit 84.6% directional accuracy against a 68.7% always-hold baseline. The line I'd hand an executive is the next one: I then benchmarked it against the fed funds futures strip, and the market prices moves 18.5 points better at equal false-alarm cost. So the model beats a naive baseline and loses to the market, and I published that result instead of the flattering one.

**How would you describe your financial modeling skills, and Excel and PowerPoint?**

> I've built a three-statement model, a DCF and a comparable company analysis on Li Auto, and run an M&A analysis on ExxonMobil and Pioneer; my resume lists valuation (DCF, comps, precedent transactions), three-statement modeling and M&A accretion/dilution, plus Excel and Python. On presenting, I've delivered a Buy-rated pitch on Li Auto and pitched investment ideas to the Hall Street Fund investment committee, where I authored the thesis behind a 200-share allocation to Merck & Co.

(Do not add a PowerPoint proficiency claim here. See Status item 2.)

**What is your familiarity with derivatives and market structure?**

> Market structure I know from building it: a two-sided limit order book on price-time priority with a market-making seat and an execution seat, self-trade prevention, Hawkes-process arrivals and a Nasdaq-style closing auction, calibrated to real NASDAQ order-book data. Derivatives I know from the pricing side only. I benchmarked a Fed model against the fed funds futures strip, and I did the Bank of America Global Markets S&T and Citi Markets Quantitative Analysis Forage programs. I am not going to claim options expertise I don't have; that is what I want the Options Institute courses for.

**Tell us about a time you worked in a team or led one.**

> At the Hall Street Fund I'm Co-Vice President. I oversee the fund's pitch process and general-meeting programming, interview incoming analysts alongside the Presidents, and run the speaker events, office visits and networking nights. Separately, I built the Li Auto three-statement model, DCF and comparable company analysis in a four-person team and delivered the Buy-rated pitch with it.

**How do you manage multiple assignments and priorities?**

> My resume shows four commitments running at once right now: Auctus Systems & Ops and Alt. Ego since January 2026, and the Hall Street Fund and High Finance Club since fall 2025, alongside a Mathematical Finance degree. Before that, from October 2025 to March 2026, the Acquisition Network internship had me screening 300+ targets and advancing 100+, prioritizing the pipeline against mandate criteria. That is the habit I would bring to several assignments landing at once.

**Why should we hire you?** (short)

> Because I've done the two things this desk does, in miniature: I screened and prioritized acquisition targets against a mandate, and I built and calibrated a model of how a market trades. I also publish the result when my model loses, which is the habit you want from someone feeding numbers to executive management.

**Tell us about a project you built.**

> Auctus Systems & Ops, an AI implementation consultancy I founded in January 2026. I built a 970+ target outbound pipeline in-house and shipped 8 working systems on Node and Postgres backends, scoped from gap research across 10+ industries. Deciding what to build from research across industries, before writing code, is the part of that work I'd bring to a strategy team.

## Availability line

Paste as the last line of any "anything else" or availability box (Kenneth's 2026-10-20 rule for in-person seats, summer seat version):

> The summer is full time and in person; during the academic semester I can work hybrid or remote only. I'm available for the June to August program in the New York office.

Confirm the second sentence against finals and any other commitments first (Status item 1). Do not state a start date.

## Form fields

| Field | Answer | Source |
|---|---|---|
| Name | Kenneth Lionel | on the PDF |
| Email / phone | lionelke@shu.edu / 917-703-1115 (digits only: 9177031115) | on the PDF |
| LinkedIn | https://linkedin.com/in/kenneth-lionel73 | on the PDF |
| City | Hoboken, NJ | on the PDF. Street address: Kenneth only |
| School / degree | Seton Hall University, Stillman School of Business; Bachelor of Science in Mathematical Finance | on the PDF |
| GPA | 3.9 / 4.0 | on the PDF |
| Expected graduation | May 2029 | `profile.yml` (Kenneth-stated). The PDF prints no graduation date. The posting's limit is "should not be scheduled to graduate before December of the internship year," and May 2029 clears it. |
| Currently enrolled | Yes | `profile.yml` (Kenneth-stated); not printed on the PDF |
| Authorized to work in the US without sponsorship, now or future | Yes. No sponsorship needed now or later. | `profile.yml`, confirmed by Kenneth 2026-08-28. Not on the PDF. |
| Willing to commute to / work in New York | Yes. Based in Hoboken, NJ; willing to relocate for the internship. | Hoboken on the PDF; relocation per Kenneth 2026-11-11 (`profile.yml`) |
| Office | New York, NY | posting |
| Salary or pay expectation | Do not enter a number I made up. The posting range is $22.00 to $42.00 an hour, "determined by years of education completed." Kenneth's call if a field forces a figure. | posting |
| How did you hear about this role | Kenneth's answer. The role file lists a Built In lead and a LinkedIn save; neither is a Cboe channel. | n/a |
| EEO / veteran / disability / DOB | Kenneth only. Never filled by an agent. | `profile.yml` |
| Transcript | Not requested in the posting text. If the questionnaire asks, `profile.yml` lists none on file. | `profile.yml` |

## Referral angle

`areas/network/contacts/bill-cody.md`: Bill Cody, Director of Sales & Institutional Relationship Management at Cboe and President of STANY. Status cold, no first touch made, `next_touch` 2026-11-03 is past. He is not on the strategy team and Kenneth has not spoken to him. So the application does not mention him, and no sentence above implies a conversation. If a note to him goes out, extro owns the draft and the ask is a 15-minute question about how the internship class is run, not a referral request. No contact in `areas/network/contacts/` sits on Cboe's strategy or corporate development team.

## Verification

- PDF text layer read with pypdf (1 page, 5,201 characters). Each quoted bullet in "Tailored bullets" was matched against the extracted text with whitespace and line-wrap hyphens normalized.
- Every figure in the short answers (300+, 100+, $59.5 billion, $64.5 billion, 1.2 million, 5 parameters, 1 missing mechanism, 233, 84.6%, 68.7%, 18.5 points, 200-share, 970+, 8 working systems, 10+ industries, four-person, 3.9 / 4.0) was matched to the PDF text. Pay and dates were matched to the posting JSON.
- Claims deliberately not made: PowerPoint skill, any client signed, any Cboe-specific fact beyond the posting text, any derivatives expertise, any conversation with Bill Cody, any conclusion of the Li Auto or ExxonMobil/Pioneer analysis, the WOW Brand payment-processing line (on the S&T PDF but unrelated to this seat and not needed).
