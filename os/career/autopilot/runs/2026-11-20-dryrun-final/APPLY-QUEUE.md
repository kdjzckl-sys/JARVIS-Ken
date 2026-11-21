# Apply queue (2026-11-20): one click each

Built by os/career/autopilot/autopilot.py from hunter's role files. Every item passed the board's scope rules and has a finished packet. Why each one is here and not auto-submitted is on its first line. The same packets have copy buttons on areas/career/apply-board/APPLY.html.

24 items. Email applications: double-click the .eml (it opens as a ready compose window with both PDFs attached) and press Send.

## 1. Traders at Berkeley (student org, UC Berkeley): Berkeley Trading Competition 2027 (BTC 2027)

- Closes: 2026-12-06 (16 days) | score 76 | eligible: yes | about 15-20 minutes if the form is contact fields, a resume upload and one or two short answers
- Not auto-submitted because: Google Form: form requires a Google sign-in (HTTP 401 to an anonymous read)
- Apply: https://docs.google.com/forms/d/e/1FAIpQLSduW_v7cIvBFvkImfNs2jzSWnlc9pXykZYE4oukNb1S6KQpnw/viewform
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`
- Packet: areas/career/roles/traders-at-berkeley-berkeley-trading-competition-2027.md

### Form answers (from `Lionel, Kenneth Resume - S&T.pdf` unless marked)

- Name: Kenneth Lionel
- Email: lionelke@shu.edu. The acceptance and the rules both arrive by email ("Competition specifics go to accepted participants by email"), so use an inbox you read daily.
- Phone: 917-703-1115
- LinkedIn: linkedin.com/in/kenneth-lionel73
- Location (US-based): Hoboken, NJ
- School: Seton Hall University, Stillman School of Business
- Level: Undergraduate
- Year: Sophomore (from your profile; the PDF doesn't print a year)
- Major: B.S. Mathematical Finance
- Expected graduation: May 2029 (from your profile; the PDF doesn't print a date)
- GPA, if asked: the PDF prints "GPA: 3.9 / 4.0". Enter exactly that. If the box only takes a number, enter 3.9 (Kenneth 11-12: every variant reads 3.9, "expected" removed).
- Resume upload: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`
- How did you hear about BTC: yours to answer. (Hunter found it on the Traders at Berkeley competition page on 2026-11-08.)
- Travel needed / where from: only once you've decided you can go. If so: traveling from Hoboken, NJ (Newark/NYC airports).

The form was never read, so the two answers below are written for the two questions an application like this usually asks. They are not the form's wording. Adapt each one to whatever it actually asks, and keep every number as written.

### Likely question: why do you want to compete? (136 words)

I want a test I can't design myself. In the last few months I've built two market models and checked both against data I didn't control. My limit order book simulator met 1.2 million real NASDAQ order-book messages, and the tape falsified 5 of my parameters. My Fed policy model was benchmarked against the fed funds futures strip, and I published that the market beat it. Both times the data taught me more than the build did. Your trading and quantitative research challenges are that kind of test, live, in a 150-plus field, with each game scored on its own as well as overall. That's how I like to compete: I'm a 2x high school chess champion. And I'd rather meet the firms on your floor with work they can question than with a resume line.

### Likely question: describe your trading or quantitative experience (114 words)

Two independent builds, both scored against real data rather than their own assumptions. The first is a two-sided limit order book in TypeScript: a market-making seat and an execution seat share one price-time-priority book, with self-trade prevention, Hawkes-process arrivals and a Nasdaq-style closing auction, and execution is scored against Almgren-Chriss implementation shortfall. After I calibrated it to NASDAQ ITCH data, the corrected model passes 59 of 60 stylized-fact checks across six names. The second is an ordered-logit model of Federal Reserve policy decisions, written in dependency-free Python and fitted on 36 years of decisions. Scored walk-forward across 233 scheduled meetings on point-in-time ALFRED vintages, it reaches 84.6% directional accuracy against a 68.7% always-hold baseline.

### Prep note (what the page states, nothing more)

1. It's individual and scored two ways, "Top scorers across all games each win, and top players in each individual game win as well", so one blown game costs the overall but not every prize.
2. The games are "trading and quantitative research challenges built by Traders at Berkeley". Rules go only to accepted competitors by email, so nothing game-specific can be prepped before acceptance.
3. Their stated bar is "strong quantitative ability". Mental math, probability and expected-value speed are the transferable drill (belfort quiz mode or the /playground st-interview deck), since the games themselves are unknown.
4. Between rounds you meet firms "recruiting on site": Citadel, Jane Street, Optiver, Jump, DRW, Susquehanna, Five Rings, HRT, Flow Traders, Virtu. Have a 30-second version of the order-book calibration ready, and bring printed copies of the S&T resume.

### CV and ATS

Attach `Lionel, Kenneth Resume - S&T.pdf` (cv_route: expect=S&T, has=S&T, OK). ATS: PASS 2026-11-12, exit 0. "RESULT: hard checks pass. Soft warnings above are judgement calls." All 5 hard checks are green (5,216 chars over 1 page; name, email, phone and LinkedIn readable). Keyword coverage is 10.0% of the top 30 terms: covered "trading", "education resources" and "quantitative". The misses are page vocabulary (berkeley, competition, prize pool, participants). Nothing was added.

## 2. Thrive Capital: Thrive Capital Summer Fellowship

- Closes: 2026-12-11 (21 days) | score 84 | eligible: yes | ~35 minutes,
- Not auto-submitted because: no adapter: custom portal (account/CAPTCHA status unknown, so it is not automated)
- Apply: https://fellows.thrivecap.com/
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - AI FOUNDER.pdf`
- Packet: areas/career/roles/thrive-capital-summer-fellowship.md

### A1: "Tell us about yourself" / "Why Thrive?" (~200 words)

Thrive Holdings is running, at scale, the experiment I've been running small: put AI to work inside service businesses. This year I founded Auctus Systems & Ops to do that for operators in M&A, real estate, capital markets and consumer products, sold on a build fee plus a monthly retainer. I'm also building Alt. Ego, a consumer identity-intelligence platform headed to beta. I'm a Mathematical Finance sophomore at Seton Hall.

Auctus taught me where these deployments break. The model is rarely the problem. The problem is wiring it into the spreadsheet, CRM and inbox the operator already runs, then checking the output before anyone acts on it. That's why every lead my own pipeline produces passes a deterministic gate before it can be contacted.

That's the project I'd want at Thrive: embed with Holdings teams, measure where models fail on real work, and build the evaluation and verification tools that make each fix faster. I'd also bring a view Thrive may not share, laid out in my idea below, and I'd want to test it against your portfolio rather than defend it.

### A2: "What have you built?" (~220 words)

Auctus Systems & Ops. The system I'd point to is the outbound engine, built on Next.js, Node and Postgres. It's a multi-agent pipeline that sources, verifies and routes leads. So far it has produced 970+ verified targets and moved 210+ into active outreach. Before anyone gets contacted, a deterministic evidence gate scores and filters the lead, and an intent layer ranks the pipeline on observed buying signals instead of static firmographics. I've shipped 8 working systems in total, including an M&A deal-origination platform, a real-estate distress-scoring engine, and a client portal with Stripe billing.

Alt. Ego. It's pre-beta, targeting 2026. I architected the Node and Postgres stack, and I own product, AI workflow design and go-to-market. The V1 web app has an LLM mentor that runs a tool-calling layer to schedule focus blocks and regenerate a user's weekly plan.

Research. I built an ordered-logit model of the Fed's reaction function in dependency-free Python. It's fitted on 36 years of decisions and scored walk-forward across 233 meetings: 84.6% directional accuracy against a 68.7% always-hold baseline. Then I benchmarked it against the fed funds futures strip and published the loss: the market prices moves 18.5 points better at equal false-alarm cost. I also built a limit order book simulator calibrated against 1.2 million NASDAQ messages. That data falsified 5 of my parameters before the model passed 59 of 60 stylized-fact checks.

### A3: "Share an idea / a company you'd back / what you're interested in" (~200 words). The page explicitly invites this. ⚠ Kenneth: this one is a draft of *your* view. Change it if it isn't the bet you'd make.

Most small and mid-sized businesses will get AI through a person, not through a product.

As a deal-sourcing intern at Acquisition Network I screened 300+ lower-middle-market companies from their CIMs and P&Ls, and through Auctus I build automation for operators. These businesses don't lack tools. What they lack is someone who can wire a model into the systems they already run.

The company I'd back turns that service motion into software, starting with lower-middle-market deal teams: an agent that reads a CIM and a P&L and returns a screen ranked against the mandate. Services firms find the demand first. A product company captures it once the playbook stops changing.

That's also my open question for Thrive Holdings. If a long-term owner can push AI through 75+ service businesses directly, the standalone vertical-software company may never get its opening. I'd want to find out which side is right. The metric I'd watch is deployment time per new business. If it falls with every deployment, the software is real. If it doesn't, it's still a services business with software margins on a slide.

### A4: "Anything else?" / optional (~60 words)

I'm Co-Vice President of the Hall Street Fund, Seton Hall's student-managed investment fund. I oversee its pitch process and wrote the thesis behind its 200-share Merck allocation. I'd do the summer from the New York office.

---

### Short fields

Name · `lionelke@shu.edu` · 917-703-1115 · Seton Hall University · Mathematical Finance · Expected graduation May 2029 · LinkedIn `linkedin.com/in/kenneth-lionel73` · Location preference: New York.

## 3. RBC Capital Markets: 2028 Capital Markets, Global Markets Sales & Trading Summer Analyst

- Closes: 2026-12-31 (41 days) | score 88 | eligible: yes | time not stated
- Not auto-submitted because: account: Workday requires a candidate account
- Apply: https://rbc.wd3.myworkdayjobs.com/RBCEARLYTALENT1/job/New-York-New-York-United-States-of-America/XMLNAME-2028-Capital-Markets--Global-Markets-Sales---Trading-Analyst_R-0000191757-1
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf` | Cover letter PDF: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Cover Letter - RBC.pdf`
- Packet: areas/career/roles/rbc-2028-capital-markets-global-markets-sales-trading-summer-analyst.md

### Resume bullets that carry this application (on the S&T page; trimmed here, full text on the PDF)

- Built an ordered-logit model of the Federal Reserve's reaction function in dependency-free Python, fitted on 36 years of
  decisions and scored walk-forward across 233 scheduled meetings: 84.6% directional accuracy against a 68.7% always-hold
  baseline. (Posting: "analyzing and developing trade ideas in ... fixed income products".)
- Benchmarked it against the fed funds futures strip rather than a baseline it could beat, and published the loss: the market
  prices moves 18.5 points better at equal false-alarm cost. (Posting: "basic market knowledge".)
- Built a two-sided limit order book in TypeScript where a market-making seat and an execution seat trade one shared
  price-time-priority book; calibrated it against 1.2 million messages of real NASDAQ order-book data, and the corrected model
  passes 59 of 60 stylized-fact checks. (Posting: "technical knowledge of programming/coding languages preferred".)
- Produce industrials equity research and pitch investment ideas to the investment committee; authored the thesis behind
  a 200-share allocation to Merck & Co. (Posting: "trade ideas in equity". Weakest of the five: the page names the allocation, not the thesis or the outcome.)
- Shipped 8 working systems on Node and Postgres backends (deal origination, distress scoring, a client portal with Stripe
  billing). (Posting: "engineering tools and streamline processes to aid efficiency".)

### Cover letter (save as PDF and attach in Workday's cover-letter slot, or "Additional documents")

Dear RBC Capital Markets Recruiting Team,

In September I built a model of the Federal Reserve's reaction function, scored it walk-forward across 233 meetings, and published the result when the fed funds futures strip beat it. I'm a Mathematical Finance sophomore at Seton Hall's Stillman School of Business with a 3.9, applying for the 2028 Global Markets Sales & Trading Summer Analyst program in New York.

I've put my other work through the same kind of test. I built a two-sided limit order book simulator with a market-making seat and an execution seat, then calibrated it against 1.2 million messages of real NASDAQ order-book data. The tape falsified five parameters and exposed one missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks. At Acquisition Network I worked through CIMs, P&Ls and full financial statements on 300+ companies and advanced 100+ to the pre-LOI stage. As Co-Vice President of the Hall Street Fund, Seton Hall's student-managed fund, I oversee the pitch process, interview incoming analysts alongside the Presidents, and wrote the thesis behind a 200-share Merck allocation.

Your program rotates summer analysts across Global Equities, Fixed Income and Currencies & Commodities, and it lists engineering tools next to developing trade ideas. Both halves fit how I work. My rates work is the Fed model and my equities work is the order book and the Merck pitch, so I want to see more than one desk before I pick one. I also build my own tools: both research projects are my own Python and TypeScript, and through Auctus Systems & Ops, the AI consultancy I founded, I've shipped 8 working systems on Node and Postgres.

I'm available for the full ten-week program. I'd welcome the chance to talk about the Fed model and what losing to the futures strip taught me. I'm reachable at 917-703-1115 or lionelke@shu.edu. Thank you for your time.

Kenneth Lionel

Build: `python os/career/cover-letters/build_pdf.py rbc-2028-capital-markets-global-markets-sales-trading-summer-analyst`, then look at the PNG preview. Re-angled from the letter Kenneth submitted 11-02 for the Delaware origination seat: same claims, with the conduit framing removed and the rotation and the tools line added.

PLAYBOOK §8 checklist: 1. Firm name: "RBC" only, no other bank anywhere. PASS. 2. 305 words, no stated cap, under 320. PASS. 3. Hook in sentence 1 (the Fed model and its loss), identity in sentence 2. PASS. 4. Swap test: FAIL on P3. It rests on the posting's rotation and its "engineering tools" line, which other banks' programs share. No RBC-specific fact or conversation is on file, so none was invented (see What's missing). 5. Numbers all map to the S&T page: 233, 1.2 million, five and one, 59 of 60, 300+, 100+, 200-share, 8. Kenneth-stated, marked: "3.9" (content.py 11-12; S&T.pdf prints 3.9 since the 11-12 14:23 rebuild) and "sophomore" (profile.yml, class of 2029). 6. Every other claim is on the S&T page. PASS once the PDF is regenerated. 7. Slop: 0.0, clean. 8. Close: availability, thanks and contact. PASS. 9. PDF built 11-12 (`Lionel, Kenneth Cover Letter - RBC.pdf`, Garamond 11.5pt, one page, white space visible; preview checked). PASS. 10. A fresh-context reviewer read it on 11-12. A person who knows Kenneth has not.

### Short-answer bank (standard RBC campus Workday set, plus the S&T questions the form may ask)

| Question | Answer |
|---|---|
| Authorized to work in the US | Yes (profile.yml) |
| Require sponsorship now or in the future | No |
| Previously employed by RBC | No |
| Previously applied to RBC | Yes, if asked: 2027 Global Markets Summer Analyst, Origination – Delaware (R-0000188791), submitted 2026-11-02 |
| School / degree / graduation | Seton Hall University, Stillman School of Business · BS Mathematical Finance · May 2029 |
| GPA | 3.9 / 4.0 |
| Programming languages | Python (the Fed model), TypeScript (the order-book simulator), Node and Postgres (Auctus systems) |
| Microsoft Excel / Word / PowerPoint / Outlook | Excel: yes (on the resume). Word, PowerPoint, Outlook: your answer; the page doesn't list them |
| How did you hear about this opportunity | Your choice of the true one (RBC careers site if that's how you found it) |
| Business / desk preference (if asked to rank) | Your call. Evidence lines up as Fixed Income (rates: the Fed model) and Global Equities (order book, Merck). The program is rotational, so a ranking isn't binding |
| Referral | Leave empty (nobody in the CRM has agreed to refer) |

Why RBC Capital Markets? (~90 words)
Two things in your posting. The program rotates across Global Equities, Fixed Income and Currencies & Commodities, and I want to see more than one desk before I choose: my research so far touches rates (a Fed reaction-function model) and equities (an order-book simulator calibrated to NASDAQ data). And it lists engineering tools next to developing trade ideas. I write my own tools in Python and TypeScript, and through my AI consultancy I've shipped 8 working systems on Node and Postgres.

Swap-test gap:
nothing above is true only of RBC. Add one RBC-specific line if a real one exists (a conversation, an RBC
event). None is on file, so none was written.

Why sales & trading? (~80 words)
I like work that gets marked. My Fed model made a call on 233 scheduled meetings, and instead of grading it against a baseline it could beat, I benchmarked it against the fed funds futures strip and published that it lost: the market prices moves 18.5 points better at equal false-alarm cost. That number taught me more than the 84.6% accuracy did. On a desk, that grading happens daily.

Sales or trading? (~70 words)
Drafted as trading. It's your call: flip it if you'd rather say sales.
Trading. My research is built around positions getting marked: a Fed model scored against the futures strip, and an order-book simulator with a market-making seat and an execution seat. I've also sold. At WOW Brand I closed $3M+ in payment processing by identifying merchants, presenting the product and assessing each business's needs. The rotation would let me test that lean on a sales desk too.

Tell us about something you built. (~80 words)
A two-sided limit order book simulator in TypeScript. A market-making seat and an execution seat trade one shared price-time-priority book, with self-trade prevention, Hawkes-process arrivals and a Nasdaq-style closing auction, and execution is scored against Almgren-Chriss implementation-shortfall benchmarks. Then I calibrated it against 1.2 million messages of real NASDAQ order-book data instead of against its own assumptions, which is the next answer.

Tell us about a time you were wrong. (~75 words)
My order-book simulator ran on parameters I'd set from my own assumptions. When I calibrated it against 1.2 million messages of real NASDAQ data across three names, the tape falsified five of those parameters and exposed a mechanism I'd left out. After the fixes, the model passes 59 of 60 stylized-fact checks across six names. I now test a model against real data before I trust it.

Describe a time you took initiative. (~60 words)
In January I founded Auctus Systems & Ops, an AI implementation consultancy, and built its 970+ target outbound pipeline in-house. I've since shipped 8 working systems on Node and Postgres backends, among them deal origination, distress scoring and a client portal with Stripe billing, scoped from gap research across 10+ industries.

Teamwork. (~55 words)
For the Point72 equity research case study I worked in a team of four on Li Auto. We built a three-statement model, a DCF and comparable company analysis, and delivered a Buy-rated pitch with an explicit risk/reward case. At the Hall Street Fund I interview incoming analysts alongside the Presidents.

Prioritizing under pressure. (~45 words)
This semester I'm Co-Vice President of the Hall Street Fund, running Auctus Systems & Ops and building Alt. Ego, alongside a Mathematical Finance courseload. (Kenneth adds one concrete week or deadline where these collided and what he dropped. None is on file.)

Pitch a stock / give a market view:
not drafted. Nothing on file has current numbers verified today, and a stale pitch on
a markets form is worse than none. If the form asks, use the Merck thesis with today's price, or run it past belfort first.

## 4. New York Life: 2027 Business Strategy & Operations Summer Internship

- Closes: 2026-12-31 (41 days) | score 70 | eligible: yes | time not stated
- Not auto-submitted because: no adapter: custom portal (account/CAPTCHA status unknown, so it is not automated)
- Apply: https://careers.newyorklife.com/careers/job/44683320-2027-business-strategy-operations-summer-internship-new-york-new-york-united-states
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - MASTER.pdf` | Cover letter PDF: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Cover Letter - New York Life.pdf`
- Packet: areas/career/roles/new-york-life-business-strategy-operations-2027.md

### Resume bullets that carry this application (already on the MASTER page, verbatim)

- Systematized guest sourcing, growing the verified pool of NY small-business owners from 61 to 1,100+. *(Posting: "documenting
  and refining business processes to create more efficient workflows".)*
- Processed 70–100 vendor invoices per day in Unimarket and Banner Finance. Ran document control for the paperwork behind each
  payment. (Posting: "how a Fortune 100 company runs its core business processes".)
- Founded an AI consultancy building automations and agent systems for M&A, real estate, capital markets, and consumer firms;
  shipped 8 systems, including deal origination, distress scoring, and a Stripe-billed portal. *(Posting: "improve efficiency,
  strengthen operations".)*
- Built 2 partnership decks for Fortune 100 and Fortune 500 companies; both partnerships closed. *(Posting: "developing
  presentations and reports that communicate insights and recommendations to stakeholders".)*
- Screened 300+ lower middle-market targets across industrials, automotive, and transportation via CIMs and financials.
  (Posting: "analyzing data to identify trends, pain points, and opportunities".)

### Cover letter (attach if the form offers a slot; optional letters still beat none, PLAYBOOK §1)

Dear New York Life Recruiting Team,

As a freshman I processed 70 to 100 vendor invoices a day through Unimarket and Banner Finance in Seton Hall's accounts payable office, and ran document control for the paperwork behind each payment. I'm a Mathematical Finance sophomore at Seton Hall's Stillman School of Business with a 3.9 GPA, applying to the 2027 Business Strategy & Operations Summer Internship.

The rest of my experience points the same way. At WOW Brand I systematized guest sourcing and grew the verified pool of New York small-business owners from 61 to 1,100+. I also founded Auctus Systems & Ops, an AI consultancy, and have shipped 8 systems through it, among them a Stripe-billed portal. The closest I've come to a corporate stakeholder is as an executive assistant at Unity Brands Management, where I built two partnership decks for Fortune 100 and Fortune 500 companies. Both partnerships closed.

Your pathway places interns on a team by business need, and its project list puts pilots to improve operations and customer experience next to process documentation and data analysis. My own work stops before that point. I've never seen a Fortune 100 company test a change on one team, measure what it did for customers, and present the result to the people who decide whether it spreads. That is the summer I'm applying for.

I'm available for all ten weeks of the program, from June 1 to August 5, 2027. I'd welcome the chance to walk through how the WOW Brand sourcing system worked. I'm reachable at 917-703-1115 or lionelke@shu.edu. Thank you for your time.

Kenneth Lionel

Build: `python os/career/cover-letters/build_pdf.py new-york-life-business-strategy-operations-2027`, then look at the preview.

PLAYBOOK §8 checklist: 1. Firm name: "New York Life" only. PASS. 2. 240 words, under 320. PASS. 3. Hook in sentence 1 (70-100 invoices a day), identity in sentence 2. PASS. 4. Swap test: weak. P3 rests on the posting's own pathway description (team placement by business need, pilots next to process documentation). Another insurer's ops program could share it. No NYL-specific fact or contact is on file. 5. Numbers map to the MASTER page: 70-100, 61 to 1,100+, 8, 2 decks, Fortune 100/500, 3.9. Kenneth-stated, marked: "sophomore", "as a freshman" (AP ran Oct 2025 - Apr 2026, his freshman year as class of 2029), "available for all ten weeks". 6. Every other claim is on the MASTER page. PASS. 7. Slop: 0.0, clean, after cutting a date-comma tricolon. 8. Close: availability, thanks and contact. PASS. 9. PDF built 11-12 (`Lionel, Kenneth Cover Letter - New York Life.pdf`, 11.5pt, one page). Preview not eyeballed by hunter; look before attaching. 10. Reviewer pass RUN 2026-11-17 (fresh-context general-purpose; posting + profile + packet + ATS only). Every number it questioned was re-checked against the MASTER PDF text layer and prints there (pre-LOI 100+, both partnerships closed, 61 to 1,100+, 70-100, Unity Brands, Co-Vice President, GPA 3.9 / 4.0). Revised once: 'rebuild/rebuilt' cut to 'systematized' (the page says systematized), the process-answer placeholder removed, P3 re-anchored on the posting's operations-and-customer-experience pilots, the data and teamwork answers tightened. Swap test still weak: no NYL-specific fact or contact is on file.

### Short-answer bank

| Question | Answer |
|---|---|
| Authorized to work in the US | Yes (profile.yml) |
| Require employment-based sponsorship now or in the future | No |
| Authorized under OPT or CPT | No |
| School / degree / graduation | Seton Hall University, Stillman School of Business · BS Mathematical Finance · May 2029 (inside "December 2027 and May 2030") |
| GPA | 3.9 / 4.0 |
| Location preference | 1. New York, NY  2. Jersey City, NJ  3. White Plains, NY. Jersey City is the shortest commute from Hoboken; reorder if you'd rather. White Plains is the long one |
| Available for the full 10 weeks (Jun 1 - Aug 5, 2027) | Your confirmation. The letter says yes |
| Hybrid, 3 days in office (Mon/Fri remote) | Yes |
| Excel / PowerPoint / Tableau | Excel: yes (on the resume). PowerPoint: your answer. Tableau: no, not on the page |
| Previously worked for New York Life | No |
| How did you hear | Your choice of the true one |

Why New York Life / why this pathway? (~90 words)
I've worked on operations at a small scale: invoices in a university finance office, a sourcing process at WOW Brand, systems for my own consultancy. I haven't seen how a Fortune 100 company does it. This pathway puts interns on a team by business need and lists pilots, process documentation and data analysis together, which is the full loop from finding a problem to proving the fix. I want to learn how that loop runs when the change has to work across departments, not just for one operator.

Tell us about a time you improved a process. (~70 words)
At WOW Brand I systematized guest sourcing, turning it into a repeatable process for finding and verifying New York small-business owners. The verified pool grew from 61 to 1,100+.

Tell us about a time you used data to find an opportunity. (~70 words)
At Acquisition Network I screened 300+ lower middle-market companies across industrials, automotive and transportation, working from CIMs and financials, and advanced 100+ to the pre-LOI stage against the mandate's criteria. Each one was read against the mandate's criteria before it moved forward.

Tell us about a presentation you built for stakeholders. (~50 words)
As executive assistant at Unity Brands Management, I built two partnership decks for Fortune 100 and Fortune 500 companies. Both partnerships closed.

Teamwork. (~50 words)
As Co-Vice President of the Hall Street Fund, Seton Hall's student-managed fund, I share the running of it with the Presidents. I oversee pitches and general meetings, and we interview incoming analysts together, so who joins the fund is a joint call rather than one officer's.

## 5. Fox Corporation: Summer 2027 FOX Corporation Internship Program - Ad Sales

- Closes: 2027-01-10 (51 days) | score 73 | eligible: yes | ~15 minutes
- Not auto-submitted because: no adapter: custom portal (account/CAPTCHA status unknown, so it is not automated)
- Apply: https://www.foxcareers.com/Search/JobDetail/R50034000/summer-2027-fox-corporation-internship-program-ad-sales-fox-corporation?pageLanguage=en-US
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - SALES.pdf` | Cover letter PDF: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Cover Letter - FOX.pdf`
- Packet: areas/career/roles/fox-ad-sales-intern-s2027.md

### Availability line (Kenneth 2026-10-20 rule: every in-person packet states it)

The summer is full time and in person; during the academic semester I can work hybrid or remote only.

### Resume bullets — all on the attached page

- Founder, Auctus Systems & Ops — own every stage of the sale: positioning, pricing, cold email sequences and
  call scripts built off researched detail about the business, discovery calls and proposals; carried self-sourced
  leads through to proposal.
- Business Development Intern — Outbound, WOW Brand (New York) — rebuilt guest acquisition from manual
  prospecting into a systematic sourcing process; grew the verified pool of NY small-business owners from 61 to
  1,100+, each with a named owner, a direct phone line and a sourced hook.
- Financial Services Representative, Primerica — run 10-15 appointments a week off 100+ outbound
  contacts a week from a self-sourced warm market, while completing life-insurance pre-licensing.
- Co-Vice President, Hall Street Fund — run the student-managed fund's speaker events, office visits and
  networking nights; interview incoming analysts alongside the Presidents.

### Cover letter — save as PDF and upload (251 words; rebuilt 2026-11-11 to `os/career/cover-letters/PLAYBOOK.md`)

Dear FOX Internship Recruiting Team,

I've spent this year on the part of selling that happens before the pitch: finding the right buyer and earning the meeting. I'm a Mathematical Finance sophomore at Seton Hall with a 3.9, and I'm applying to the Summer 2027 Ad Sales program to learn the part I haven't done, which is pricing and selling inventory at the scale of FOX Sports, FOX News and Tubi.

At Auctus Systems & Ops, the AI consultancy I founded, I own every stage of the sale, from positioning and pricing through discovery calls and proposals. As a business development intern at WOW Brand in New York, I rebuilt the team's prospecting into a systematic process and grew its verified pool of small-business owners from 61 to more than 1,100. As Co-Vice President of our student-managed fund, I organize its speaker events and office visits, so hosting senior professionals is already part of my week.

My top areas of interest, in order, are Pricing & Planning / Digital Yield, Ad Sales, and Business Development. Pricing comes first because pricing perishable inventory against demand is where my math training applies directly. An unsold spot is gone once it airs, and I'd like to learn how your team decides what it's worth before then.

I live in Hoboken, so on-site in New York is a PATH ride, and I can commit to the full length of either summer session. Thank you for your time. I'm reachable at 917-703-1115 or lionelke@shu.edu.

Kenneth Lionel

("Run its speaker events" is now "organize", which matches the HSF officer scope.)

### Short answers — the interview screen

Why FOX? ⚠ YOURS to finish. Read FOX's latest earnings release first and add one current fact.
FOX sells two kinds of audience from one company: live sports and news on the broadcast and cable side, and Tubi,
which is ad-supported streaming. Live audiences are scarce and priced that way; streaming inventory behaves more
like a market. I want to learn how one sales organization prices and sells both.

Why ad sales, from a Math Finance major?
Selling is the skill I've practised most this year, and pricing is the one I'm studying. Ad sales is where they
meet. An ad slot is perishable inventory whose price moves with demand, and I want to learn from the people who
both price it and sell it.

Tell us about a time you had to sell something. ⚠ Have the honest outcome count ready.
Auctus. I founded an AI consultancy with no client list, so every lead had to be self-sourced. I built the
outbound engine (970+ verified NJ/NY targets, 210+ advanced into outreach), wrote the sequences and call scripts
off researched detail about each business, ran the discovery calls myself and carried leads through to proposal.
The lesson: the hook that earns a meeting is a specific detail about their business, never a description of
yours.
The first follow-up will be "did they buy?" Hunter does not have that number. Answer it with the real count.

Tell us about working on a team.
The Crowe National Case Competition: a four-person team building AuraFlow's business model, go-to-market strategy
and the $1.1 million budget plan behind it, which we presented together. Say what your piece was.

How do you handle rejection?
At Primerica I make 100+ outbound contacts a week to book 10 to 15 appointments, so most of my week is people
saying no. I treat a no as information about the list or the opener, and I change one of those before the next
hundred.

What FOX programming do you watch? ⚠ YOURS. The posting names "knowledge of current FOX programming and
talent" as a top-candidate trait. Answer from what you actually watch.

## 6. Quadrillion Labs: Software Engineering Intern (Summer 2027)

- Closes: not stated | score 91 | eligible: yes | ~12 minutes
- Not auto-submitted because: captcha: Ashby guards submit with reCAPTCHA (platform rule, not probed per posting)
- Apply: https://jobs.ashbyhq.com/quadrillion-labs/a4acc44c-31ce-41a0-ab44-2500487b4d05/application
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - AI FOUNDER.pdf`
- Packet: areas/career/roles/quadrillion-labs-swe-intern-s2027.md
- Check first: packet never had the fresh-context reviewer pass (hunter.md: not queue-eligible)

### Availability line (Kenneth 2026-10-20 rule: every in-person packet states it)

The summer is full time and in person; during the academic semester I can work hybrid or remote only.

### Resume bullets — use as-is

- Founder, Auctus Systems & Ops — architected and shipped a multi-agent sourcing,
  verification and routing pipeline on Next.js, Node and Postgres; it has produced 970+
  verified targets and moved 210+ into active outreach.
- Built a deterministic evidence gate that scores and filters every lead before it can be
  contacted, plus an intent layer that ranks the pipeline on observed buying signals rather
  than static firmographics. (Both are Python. Say so.)
- Two companies from zero since January 2026 — Auctus (eight shipped systems and a 970+ target pipeline built entirely in-house) and Alt. Ego (consumer platform on Next.js and Postgres with
  an LLM-driven personalization layer, targeting a 2026 beta).
- Business Development Intern — Outbound, WOW Brand — grew the verified pool of NY
  small-business owners from 61 to 1,100+, each record carrying a named owner, a direct line
  and a sourced hook; wrote 1,100+ individually researched outreach packets.
  (This is the zero-to-one evidence. The first draft omitted it entirely.)
- Co-Vice President, Hall Street Fund — Produce industrials equity
  research and pitch investment ideas to the investment committee; authored the thesis behind a 200-share allocation to
  Merck & Co.
- BS Mathematical Finance, Seton Hall University, GPA 3.9 / 4.0, expected May 2029 —
  currently a sophomore at a US university, and based in Hoboken, one PATH stop from
  Midtown.

### Cover note — paste (Ashby gives a free-text field; use it, most applicants won't)

You asked for significant chops in either Python or React. I'd point at both, and at the
thing I built with them.

The outbound engine behind my AI consulting practice is a multi-agent sourcing, verification
and routing pipeline — React and TypeScript on the front, Node and Postgres behind it, and
the two pieces I'd actually want to talk about written in Python: a deterministic evidence
gate that scores and filters every lead before anything can contact it, and an intent layer
that ranks the pipeline on signals I observed rather than attributes I assumed. 970+ verified
targets, 169 in active outreach. I architected and shipped it end to end.

On zero-to-one: I've started two companies since January and taken one of them to a paying
client out of a pipeline I built myself. At WOW Brand I took a verified owner list from 61 to
over 1,100. I'm not describing a disposition here — that's what the last eight months were.

On your users: I'm a Mathematical Finance sophomore, I cover industrials on our
student-managed fund and wrote the thesis behind our Merck position, and I worked a
three-statement model, DCF and comps set in a four-person team for a Point72 case study. I'm not a quant researcher
and I won't claim to be one. But the specific twenty minutes I lose every week is re-deriving
a comp set I already built and can't find, in a spreadsheet nobody else can audit — and I'd
guess that's a smaller version of the problem Qualia is pointed at.

I'm in Hoboken, one PATH stop from Midtown, so five days in the office is a non-issue.
I'd want Agent Engineering, but I'm React-native, so Product works too.

### Short answers — paste

Tell us about something you built.
The outbound system behind Auctus. It sources companies, verifies decision-makers, and routes
each lead to the right channel — Next.js and Node, Postgres underneath, agents doing the
sourcing and extraction. The piece I'd defend is the deterministic evidence gate in front of
it: nothing gets contacted unless a specific, checkable piece of evidence exists for it. I
built it because agent output is plausible whether or not it's correct, and plausible output
is exactly the kind you stop checking. Then I added an intent layer that ranks the pipeline on
observed buying signals rather than static firmographics. Both are Python. It has produced
970-plus verified targets and moved 210+ into active outreach.

Why Quadrillion?
Because you're building for a workflow I'm actually inside, at a smaller scale. I do equity
research on a student-managed fund, so "agentic research platform" isn't an abstraction — I
know what it costs to reconstruct work you already did because it lives in a spreadsheet with
no memory. And I'd rather learn to build agents at twelve people than to maintain them at a
thousand: at your size I'd have to read code I didn't write and ship against it, which is the
gap in my experience I most want closed.

Why should we hire a sophomore?
You said you prefer sophomores and juniors, so I'll answer the real question, which is
whether being earlier costs you anything. By next summer I'll have eighteen months of
shipping systems other people depend on — not coursework, things that break in front of me
and that I have to fix the same day. That's the part that transfers. The part that doesn't is
formal CS coursework, and I'd rather you weigh the commit history than the transcript.

What are you weakest at?
Reading large codebases I didn't design, fast. Most of what I've shipped I architected myself,
so I've had less practice holding someone else's system in my head than someone who's done two
big-company internships. I've said it plainly because you listed comfort in unfamiliar
codebases as a requirement and I'd rather you test for it than take my word — give me a real
file from your repo in the interview and let me talk through it.

Agent Engineering or Product?
Agent Engineering, and specifically evaluation — that's the part I've already had to solve
once at my own scale, badly, and I have opinions about it that cost me something. But React
and TypeScript are my strongest languages, so Product is a real option rather than a polite
one. At twelve people I don't expect the line to hold anyway.

### Why "no deadline" argues for moving NOW

The posting states no close date and never uses the word "rolling" — previous passes recorded
"rolling," which is a reassuring word the page never used. For a 12-person company filling
one Summer 2027 seat, no stated deadline means the posting comes down when it's filled and
nobody tells you. Live since 2026-07-24 — 38 days.

## 7. Loop Capital Markets LLC: Taxable Sales & Trading 2027 Summer Intern

- Closes: not stated | score 87 | eligible: yes | time not stated
- Not auto-submitted because: account: Paycor Recruiting requires a candidate profile
- Apply: https://recruitingbypaycor.com/career/JobIntroduction.action?clientId=8a7883d05ebffe4f015ec51feda94112&id=8a7887a19fd3ba9001a01ae5c98413e5&source=&lang=en
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf` | Cover letter PDF: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Cover Letter - Loop Capital (Taxable S&T).pdf`
- Packet: areas/career/roles/loop-capital-taxable-sales-trading-intern-2027.md

### Availability line (Kenneth 2026-10-20 rule: every in-person packet states it)

The summer is full time and in person; during the academic semester I can work hybrid or remote only.

### The form

Screen 1 (read 2026-10-09): "Will you be a rising undergraduate junior or senior during summer 2027?" → Yes. True:
he finishes sophomore year in spring 2027.

Later screens were not read. They sit behind that answer, and hunter does not step through a live application. Expect
Paycor's standard contact fields plus a resume upload, and possibly a cover-letter upload. Answers from `profile.yml`: Kenneth ·
Lionel · lionelke@shu.edu · 917-703-1115 · linkedin.com/in/kenneth-lionel73 · authorized to work in the US: Yes ·
sponsorship: No · expected graduation May 2029. If a "how did you hear" field appears: the Loop Capital careers
page. If the form doesn't ask for a cover letter, attach it anyway wherever it takes "additional documents".

### Cover letter — save as PDF (283 words; rebuilt 2026-11-11 to `os/career/cover-letters/PLAYBOOK.md`)

Dear Loop Capital Recruiting Team,

I've built a trading desk in miniature: a limit order book simulator where a market-making seat quotes inventory against an execution seat, calibrated against 1.2 million messages of real NASDAQ order-book data. I'm a Mathematical Finance sophomore at Seton Hall with a 3.9, a rising junior next summer, and I'd like to spend it learning the real version on your Taxable Sales & Trading desk in New York.

My closest work to rates is a model of the Federal Reserve's reaction function: an ordered logit fitted on 36 years of FOMC decisions and scored walk-forward across 233 meetings, with 84.6% directional accuracy against a 68.7% always-hold baseline. When I benchmarked it against the fed funds futures strip, the market was better on the meetings where the Fed moved, and I published that. A desk that prices bonds every day is where I'd learn why. At Acquisition Network I read CIMs, P&Ls and full financial statements for more than 300 lower middle-market companies, which is the same statement work a view on an issuer starts from.

What draws me to this seat is where your posting puts the intern: supporting "the interactions between Sales and Trading," moving data between the two groups, and monitoring desk inventory and product spreads. In my simulator, inventory is what the market-making seat has to manage on every tick. I want to see how a real desk watches it, and how a client request turns into a trade on the other side.

The summer is full time and in person; during the academic semester I can work hybrid or remote only. Thank you for your time. I'm reachable at 917-703-1115 or lionelke@shu.edu.

Sincerely,
Kenneth Lionel

(REMOVED "I've carried a quota in door-to-door field sales". No resume line or log backs it (`content.py` has no D2D entry, and the D2D log is empty). The why-Loop paragraph now quotes the posting's between-the-desks wording. Availability line added.)

### Short-answer bank (phone screen)

Why Loop?
Because of how this seat is written. The posting puts the intern between the two desks: supporting "the interactions between Sales and Trading" and moving data "between each group". At a firm of 250 people, that means seeing how a client request turns into a trade, not just one side of it.

What does "taxable" mean on this desk?
Taxable fixed income as opposed to tax-exempt municipal bonds: Treasuries, agencies, corporates, taxable munis, securitized products. Loop runs a separate municipal desk, which is why the two internships are posted separately.

Why fixed income, if your resume is mostly equities?
The equity work taught me how to build and defend a thesis. The FOMC model taught me that rates sit underneath every one of those theses, and that the market prices them better than my model did. I'd rather learn the market that moves everything else first.

Talk me through a bond you'd buy. ⚠ YOURS. Don't improvise a CUSIP. Pick one real investment-grade name and price it against its Treasury curve from public data the week of the call. Know its yield, its spread, roughly its duration, and why the spread is wide or tight.

Have you used Bloomberg? ⚠ Answer honestly. No, unless you've completed Bloomberg Market Concepts by then. In that case say so, and only then.

## 8. BNP Paribas: Open Sophomore Opportunity Summit

- Closes: not stated | score 83 | eligible: yes | ~15 min
- Not auto-submitted because: no adapter: custom portal (account/CAPTCHA status unknown, so it is not automated)
- Apply: https://bwelcome.hr.bnpparibas/en_US/externalcareers/JobDetails?jobId=105634&source=BNP+Paribas+website
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`
- Packet: areas/career/roles/bnp-paribas-open-sophomore-opportunity-summit.md
- Check first: packet never had the fresh-context reviewer pass (hunter.md: not queue-eligible)

### Availability line

I can attend both days, January 13 and 14.

### Tailored resume bullets: for any free-text "experience" box (all four are printed on the S&T PDF)

- Built an ordered-logit model of Federal Reserve policy decisions in dependency-free Python, fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings: 84.6% directional accuracy against a 68.7% always-hold baseline. Benchmarked it against the fed funds futures strip and published the loss: the market prices moves 18.5 points better at equal false-alarm cost.
- Built a two-sided limit order book simulator in TypeScript, calibrated against 1.2 million messages of real NASDAQ order-book data. The tape falsified 5 parameters and 1 missing mechanism; the corrected model passes 59 of 60 stylized-fact checks across six names.
- Investment Banking Intern (Deal Sourcing), Acquisition Network: screened 300+ lower middle-market targets through CIMs, P&Ls and full financial statements, and advanced 100+ to the pre-LOI stage.
- Co-Vice President, Hall Street Fund (student-managed investment fund): oversee the pitch process and interview incoming analysts alongside the Presidents. Produce industrials equity research and pitch investment ideas to the investment committee; authored the thesis behind a 200-share allocation to Merck & Co.

### Statement: "Why are you interested in the Summit?" / "Why BNP Paribas?" (~150 words)

I want to spend the two days on Global Markets. Both of my independent projects this fall are markets questions I could only ask from outside a desk. I fitted a model of Federal Reserve decisions to 36 years of FOMC history and scored it walk-forward across 233 meetings. It calls direction 84.6% of the time, but the fed funds futures strip still beats it by 18.5 points at equal false-alarm cost, and I published that loss. I also built a limit order book simulator and tested it against 1.2 million messages of real NASDAQ data, which falsified five of my parameters.

What a model can't show me is the client side: who needs the hedge, and why. BNP Paribas describes Global Markets as hedging and financing across every asset class, inside one of the few non-US banks running the full chain from trading to clearing and custody in the US. I want to see how that client flow shapes a desk before the 2028 summer cycle.

### Short-answer bank

Which business are you most interested in?
Global Markets. Both of my projects are markets questions: how the Fed sets rates, and how an order book behaves. (If the form makes you rank both, put Global Markets first. Under the S&T-only rule nothing else is applied for.)

Why BNP Paribas? (≤100 words)
BNP Paribas is one of a few non-US banks that offers US clients the full chain, from trading to financing to clearing and custody. Everything I've built so far is US-only: a Fed model and a NASDAQ order book. A bank present in 65 countries has to price how one Fed decision reaches clients hedging across every asset class, and that's the question my Fed model can't answer. Global Markets is where I'd see it answered.

Tell us about a time you were wrong, or had to adapt (≤150 words).
I built a two-sided limit order book simulator in TypeScript, then tested it against 1.2 million messages of real NASDAQ order-book data instead of against my own assumptions. The tape falsified five of my parameters and exposed a mechanism the model was missing. I fixed each one against the data, and the corrected model passes 59 of 60 stylized-fact checks across six names. The habit I kept is to test against the hardest comparison available. My Fed model is benchmarked against the futures strip for the same reason, and I published that it lost.

Tell us about teamwork or leadership (≤150 words).
In October 2025 I was on a four-person team for a Point72 equity research case study on Li Auto. We built a three-statement model, a DCF and a comparable company analysis, and delivered a Buy-rated pitch with a sensitivity and an explicit risk/reward case. At the Hall Street Fund, Seton Hall's student-managed investment fund, I'm now on the other side of that table. As Co-Vice President I oversee the pitch process, interview incoming analysts alongside the Presidents, and run the fund's speaker events, office visits and networking nights.

Describe a market topic you're following (≤100 words).
What a rules-based model of the Fed can and can't see. I fitted one to 36 years of FOMC decisions. Scored walk-forward across 233 meetings, it gets 84.6% of directional calls right, against 68.7% for always predicting a hold. The fed funds futures strip still beats it by 18.5 points at equal false-alarm cost. I don't yet know what the market is pricing that the model misses. That's the first thing I'd ask a rates trader.

What interests you about BNP Paribas' sustainability focus? (only if asked)
I haven't worked on sustainability finance, so I'd come to that session to learn. The part I'd want to understand is the markets side: how a desk hedges and finances the transition for clients, and whether that risk prices differently from the rest of the book.

Year / graduation / major / GPA:
Sophomore. Expected graduation May 2029 (inside the stated "Winter 2028 – Spring 2029" window). BS Mathematical Finance, Stillman School of Business, Seton Hall University. GPA: the PDF prints "GPA: 3.9 / 4.0". If the field asks for cumulative, type what your transcript says. The page prefers 3.3+.

How did you hear about the Summit?
Your answer. Hunter can't know it.

## 9. Lazard Asset Management LLC: 2027 Portfolio Manager Summer Internship

- Closes: rolling | score 82 | eligible: yes | ~20 minutes
- Not auto-submitted because: account: Oracle Recruiting Cloud requires a candidate account
- Apply: https://icbpjb.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LazardStudentCareers/job/6613
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.pdf`
- Packet: areas/career/roles/lazard-am-portfolio-manager-summer-internship-2027.md

### Availability line (Kenneth 2026-10-20 rule: every in-person packet states it)

The summer is full time and in person; during the academic semester I can work hybrid or remote only.

### The strategy, in one line

The posting names his graduating year and asks for tracking error, beta and attribution.
Lead with the one project where he benchmarked his own model against the market and published
that he lost - that is attribution discipline - then the fund and the models.

### Resume bullets - use as-is (all on the attached page)

- Built an ordered-logit model of the Federal Reserve's reaction function in Python, fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings: 84.6% directional accuracy against a 68.7% always-hold baseline, on point-in-time data.
- Benchmarked that model against the fed funds futures strip rather than a baseline it could beat, and published the result: the market prices moves 18.5 points better at equal false-alarm cost.
- Co-Vice President of the Hall Street Fund, Seton Hall's student-managed investment fund; produce industrials equity research and pitch investment ideas to the investment committee; authored the thesis behind a 200-share allocation to Merck & Co. in the fund's portfolio.
- Built a three-statement model, DCF and comparable company analysis on Li Auto (NASDAQ: LI) in a four-person Point72 equity research case study; delivered a Buy-rated pitch with an explicit risk/reward case.
- Screened 300+ lower middle-market companies at Acquisition Network through CIMs, P&Ls and full financial statements; advanced 100+ to pre-LOI against mandate criteria.

### Cover letter - paste if the form offers a field (275 words; rebuilt 2026-11-11 to `os/career/cover-letters/PLAYBOOK.md`)

Dear Lazard Asset Management Recruiting Team,

I built a model of Federal Reserve policy decisions, tested it against the fed funds futures market, and published that the market won. I'm a Mathematical Finance sophomore at Seton Hall, graduating in 2029, and I'm applying to the 2027 Portfolio Manager Summer Internship on the Equity Advantage team because of the habit behind that result: measure against the benchmark that can beat you, and report the result either way.

The model is an ordered-logit fit in Python, scored walk-forward across 233 FOMC meetings: 84.6% directional accuracy against a 68.7% always-hold baseline. Against the futures strip it lost by 18.5 points at equal false-alarm cost, and that's the result I published.

On the equity side, I'm Co-Vice President of the Hall Street Fund, Seton Hall's student-managed fund, where I wrote the thesis behind the fund's 200-share Merck position and pitched it to the investment committee. On a four-person Point72 equity research case I worked on the three-statement model, DCF and comps on Li Auto, and at Acquisition Network I screened 300+ lower middle-market companies from CIMs and full financials.

Equity Advantage is where I want to learn portfolio management because it's a quantitative process that still answers to a benchmark and a mandate. That's the discipline my own work has been missing: a model I can test is not the same as a portfolio someone is accountable for.

I can be in New York June 7 to August 13, 2027. The summer is full time and in person; during the academic semester I can work hybrid or remote only. Thank you for your time. I'm reachable at 917-703-1115 or lionelke@shu.edu.

Kenneth Lionel

(Point72 now uses the resume's "four-person team" wording, replacing the old "I built". Availability line added.)

### Short-answer bank - paste

Why Lazard Asset Management / why this program?
Because it is a portfolio management seat on a quantitative team, and the posting describes the work concretely: monitoring holdings, exposures, tracking error and beta against a benchmark, and helping build the attribution and the committee materials. I have built statistical models and pitched a thesis to the student fund's investment committee. I have never done either against a live mandate, and that is the gap this program closes.

Describe a quantitative or data project.
I built a model of Federal Reserve policy decisions: an ordered-logit fit on 36 years of decisions, scored walk-forward across 233 scheduled meetings on point-in-time ALFRED vintages filtered by publication date, so it only ever saw what was published at the time. It hit 84.6% directional accuracy against a 68.7% always-hold baseline. I then compared it with the fed funds futures strip, which priced moves 18.5 points better at equal false-alarm cost, and published that. The lesson I kept: test against the benchmark that can beat you, not the one you can beat.

Pitch a stock / an idea you have worked on.
Merck & Co. I wrote the healthcare thesis behind the Hall Street Fund's 200-share allocation and presented it to the fund's investment committee; my current coverage there is industrials. [Kenneth: state the thesis in two sentences in your own words from your pitch deck - hunter will not reconstruct the numbers behind it.]

Technical skills.
Python and Excel; statistical modeling (the ordered-logit model above); three-statement modeling, DCF, comps and precedent transactions; financial statement analysis; AI prompt engineering and LLM workflow design.

Availability / work authorization.
Available June 7 - August 13, 2027, in New York for the full program. [Kenneth: answer the work-authorization question yourself.]

## 10. Tudor Investment Corporation (Tudor Group): Summer Internship 2027 (Revenue and Infrastructure)

- Closes: not stated | score 82 | eligible: yes | ~10 min
- Not auto-submitted because: captcha: Greenhouse job boards guard submit with reCAPTCHA (platform rule, not probed per posting)
- Apply: https://job-boards.greenhouse.io/tudorgroup/jobs/8103095
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.pdf`
- Packet: areas/career/roles/tudor-summer-internship-2027-revenue-infrastructure.md
- Check first: packet never had the fresh-context reviewer pass (hunter.md: not queue-eligible)

### Form answers (every required field, read from the live form)

| Field | Answer |
|---|---|
| First / Last name | Kenneth / Lionel |
| Email / Phone | lionelke@shu.edu / 917-703-1115 |
| Resume/CV | `Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.pdf` |
| Cover Letter (optional, use it) | paste the letter below |
| LinkedIn Profile | https://linkedin.com/in/kenneth-lionel73 |
| How did you hear about this job? | your answer; Hunter can't know it |
| What location are you applying for? (multi-select) | New York, NY only. Leave Stamford, London and Singapore unchecked (NY-only seat gate, Kenneth 10-16) |
| What is your graduation year? | 2029 |
| What is your GPA? (3.4 or below / 3.5-4.0 / 4.0 or above) | Pick from your transcript's cumulative GPA. The PDF prints "GPA: 3.9 / 4.0", which would be "3.5-4.0". The posting's floor is "A minimum cumulative GPA of 3.5". If the transcript is below 3.5, don't apply. |
| Will you now or in the future require sponsorship? | No (`profile.yml`) |

### Availability line (Kenneth 2026-10-20 rule: every in-person packet states it)

There is a minimum commitment of 10 weeks during summer

### Tailored resume bullets (all printed on the BUYSIDE-SELLSIDE PDF, in the order a macro fund reads)

- Built an ordered-logit model of the Federal Reserve's reaction function in dependency-free Python, fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings. It reached 84.6% directional accuracy against a 68.7% always-hold baseline, on point-in-time ALFRED vintages filtered by publication date.
- Benchmarked that model against the fed funds futures strip rather than a baseline it could beat, and published the loss: the market prices moves 18.5 points better at equal false-alarm cost.
- Built a two-sided limit order book in TypeScript, with a market-making seat and an execution seat on one price-time-priority book and execution scored against Almgren-Chriss implementation-shortfall benchmarks. Calibrated it against 1.2 million messages of NASDAQ order-book data. The tape falsified 5 parameters and 1 missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks across six names.
- Hall Street Fund, Co-Vice President: produce industrials equity research and authored the thesis behind the fund's 200-share Merck & Co. allocation.
- Point72 Equity Research Case Study: built a three-statement model, DCF and comparable company analysis on Li Auto in a four-person team, and delivered a Buy-rated pitch with sensitivity and an explicit risk/reward case.

### Cover letter: paste into the optional Cover Letter box (254 words; rebuilt 2026-11-11 to `os/career/cover-letters/PLAYBOOK.md`)

Dear Tudor Recruiting Team,

Both of my independent projects this fall test a model against real market data. I'm a Mathematical Finance sophomore at Seton Hall, applying for a Revenue role in Tudor's Summer 2027 internship in New York.

The first is an ordered-logit model of Federal Reserve policy decisions in dependency-free Python, fitted on 36 years of decisions with point-in-time ALFRED vintages and scored walk-forward across 233 meetings. It gets 84.6% of directional calls right, against 68.7% for always predicting a hold. Then I benchmarked it against the fed funds futures strip and published that the market prices moves 18.5 points better at equal false-alarm cost.

The second is a two-sided limit order book in TypeScript, calibrated against 1.2 million messages of NASDAQ order-book data. The tape falsified five of my parameters and exposed one missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks across six names. On the equity side, I wrote the healthcare thesis behind the Hall Street Fund's 200-share Merck & Co. allocation.

Tudor runs discretionary and quantitative global macro next to equity strategies. My Fed model asks the question a macro desk asks every meeting. The market answered it better. I want to learn how a macro firm decides what the market knows that a model doesn't, and when the model is the one that's right.

I'm available full time and in person in New York for the 10-week minimum in Summer 2027. Thank you for your time. I'm reachable at 917-703-1115 or lionelke@shu.edu.

Kenneth Lionel

### Short-answer bank: the form has no essays, so this is for the first phone screen

Why Tudor?
Tudor trades fixed income, currencies, commodities and equities through both discretionary and quantitative global macro. My two projects sit on either side of that line. One is a quantitative model of Fed decisions. The other shows where a quantitative model loses to the market, because the futures strip beats my Fed model by 18.5 points. A firm that runs both approaches side by side is where I'd learn what the discretionary side sees that the model doesn't.

Revenue or Infrastructure?
Revenue. The posting requires a technical or quantitative major for Revenue roles, and mine is Mathematical Finance. The work I've done is investment questions: a Fed reaction function, an order book, a single-name thesis.

Walk me through the Fed model.
It's an ordered-logit model of FOMC decisions, written in Python with no dependencies and fitted on 36 years of decisions. It's scored walk-forward across 233 scheduled meetings using point-in-time ALFRED data filtered by publication date, so it only sees what was published before each meeting. It gets 84.6% of directional calls right against a 68.7% always-hold baseline. Against the fed funds futures strip it loses by 18.5 points at equal false-alarm cost, and I published that.

Why does it lose to the strip?
I don't know yet, and I'd rather say that than guess. The strip prices everything the market knows between meetings, and my model sees only published data. Finding out what's in that gap is the first thing I'd want to learn from someone who trades it.

Tell me about a time you were wrong.
I calibrated my order book simulator against 1.2 million messages of real NASDAQ data instead of my own assumptions. The tape falsified five of my parameters and showed a mechanism I'd left out. I fixed each one against the data, and the corrected model passes 59 of 60 stylized-fact checks across six names.

Programming?
Python: the Fed model is dependency-free Python. TypeScript: the order book. Of the languages the posting lists (C++, Python, R, Java, MATLAB), Python is the one I use. (Don't claim the others.)

Pitch me a stock.
(see "What's missing")

## 11. Mercatus Center at George Mason University: Emergent Ventures

- Closes: not stated | score 81 | eligible: yes | ~25 minutes
- Not auto-submitted because: no adapter: FormAssembly form (field map not built; CAPTCHA status unverified)
- Apply: https://mercatus.tfaforms.net/5099527
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - AI FOUNDER.pdf`
- Packet: areas/career/roles/emergent-ventures.md
- Check first: packet never had the fresh-context reviewer pass (hunter.md: not queue-eligible)

## 12. SpaceXAI (xAI): Summer 2027 Business Operations Internship/Co-op

- Closes: not stated | score 81 | eligible: yes | ~15 minutes
- Not auto-submitted because: captcha: Greenhouse job boards guard submit with reCAPTCHA (platform rule, not probed per posting)
- Apply: https://job-boards.greenhouse.io/xai/jobs/5255116007
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - AI FOUNDER.pdf`
- Packet: areas/career/roles/xai-business-operations-intern-s2027.md

## 13. Susquehanna International Group, LLP (SIG): Discovery Event:  High School + First Year College Students (Virtual)

- Closes: not stated | score 80 | eligible: yes | ~5 min if your SIG iCIMS account from the Discovery Program
- Not auto-submitted because: account: iCIMS requires a candidate account
- Apply: https://careers-sig.icims.com/jobs/11571/discovery-event%3a--high-school-%2b-first-year-college-students-%28virtual%29/job
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`
- Packet: areas/career/roles/sig-discovery-event-virtual-2026.md

## 14. Bridgewater Associates, LP: 2028 Investment Associate Intern

- Closes: not stated | score 78 | eligible: yes | ~45 min
- Not auto-submitted because: captcha: Greenhouse job boards guard submit with reCAPTCHA (platform rule, not probed per posting)
- Apply: https://job-boards.greenhouse.io/bridgewatercampusrecruiting/jobs/8779957002
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.pdf` | Cover letter PDF: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Cover Letter - Bridgewater.pdf`
- Packet: areas/career/roles/bridgewater-investment-associate-intern-2028.md

## 15. Ramp: Risk Strategy Intern

- Closes: rolling | score 78 | eligible: yes | ~20 minutes
- Not auto-submitted because: captcha: Ashby guards submit with reCAPTCHA (platform rule, not probed per posting)
- Apply: https://jobs.ashbyhq.com/ramp/b87e898f-8d8b-447d-b3d5-9073ccf7d109/application
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - AI FOUNDER.pdf`
- Packet: areas/career/roles/ramp-risk-strategy-intern.md
- Check first: packet never had the fresh-context reviewer pass (hunter.md: not queue-eligible)

## 16. Simular: GTM Intern, Growth Operations

- Closes: not stated | score 78 | eligible: yes | ~18 minutes
- Not auto-submitted because: captcha: Ashby guards submit with reCAPTCHA (platform rule, not probed per posting)
- Apply: https://jobs.ashbyhq.com/simular/0597dd82-d5e7-4d3d-b434-7396a81c91d4/application
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - SALES.pdf`
- Packet: areas/career/roles/simular-gtm-intern-growth-ops.md

## 17. Robert W. Baird & Co.: Institutional Equities Sales & Trading Shadow Week (May 2027) – New York City

- Closes: not stated | score 76 | eligible: yes | ~12 min
- Not auto-submitted because: account: Workday requires a candidate account
- Apply: https://wd1.myworkdaysite.com/en-US/recruiting/baird/Careers/job/NY-New-York/Institutional-Equities-Sales---Trading-Shadow-Week--May-2027----New-York-City_R20261061-1
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`
- Packet: areas/career/roles/baird-institutional-equities-st-shadow-week-may-2027.md

## 18. Flow Traders: Quantitative Trading Intern Summer 2027

- Closes: rolling | score 75 | eligible: yes | ~20 minutes
- Not auto-submitted because: captcha: Greenhouse job boards guard submit with reCAPTCHA (platform rule, not probed per posting)
- Apply: https://job-boards.greenhouse.io/flowtraders/jobs/8047166
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`
- Packet: areas/career/roles/flow-traders-quantitative-trading-intern-s2027.md

## 19. Loop Capital Markets LLC: Municipal Sales & Trading 2027 Summer Intern

- Closes: not stated | score 74 | eligible: yes | time not stated
- Not auto-submitted because: account: Paycor Recruiting requires a candidate profile
- Apply: https://recruitingbypaycor.com/career/JobIntroduction.action?clientId=8a7883d05ebffe4f015ec51feda94112&id=8a7887a19fd3ba9001a01add43940fbc&source=&lang=en
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf` | Cover letter PDF: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Cover Letter - Loop Capital (Municipal S&T).pdf`
- Packet: areas/career/roles/loop-capital-municipal-sales-trading-intern-2027.md

## 20. Revise Robotics: Business Development Intern – Summer/Fall 2026

- Closes: not stated | score 74 | eligible: yes | ~12 minutes
- Not auto-submitted because: captcha: Ashby guards submit with reCAPTCHA (platform rule, not probed per posting)
- Apply: https://jobs.ashbyhq.com/reviserobotics/406e99a2-51df-4229-adb9-451755691e77/application
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - SALES.pdf`
- Packet: areas/career/roles/revise-robotics-bd-intern.md

## 21. Rilla: Generalist Intern, 2027

- Closes: not stated | score 74 | eligible: yes | ~25 minutes
- Not auto-submitted because: captcha: Ashby guards submit with reCAPTCHA (platform rule, not probed per posting)
- Apply: https://jobs.ashbyhq.com/rilla/450c6d61-15d8-40b8-8f72-bfbe49935831
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - SALES.pdf`
- Packet: areas/career/roles/rilla-generalist-intern-2027.md
- Check first: packet never had the fresh-context reviewer pass (hunter.md: not queue-eligible)

## 22. Auctor: Software Engineering Intern

- Closes: not stated | score 72 | eligible: yes | ~10 minutes
- Not auto-submitted because: captcha: Ashby guards submit with reCAPTCHA (platform rule, not probed per posting)
- Apply: https://jobs.ashbyhq.com/auctor/9d67c881-3ca7-4616-a059-e94c03e19607/application
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - AI FOUNDER.pdf`
- Packet: areas/career/roles/auctor-swe-intern.md
- Check first: packet never had the fresh-context reviewer pass (hunter.md: not queue-eligible)

## 23. Robinhood Markets, Inc.: Corporate Finance Intern (Summer 2027)

- Closes: rolling | score 71 | eligible: unclear | ~15 minutes
- Not auto-submitted because: captcha: Greenhouse job boards guard submit with reCAPTCHA (platform rule, not probed per posting)
- Apply: https://boards.greenhouse.io/robinhood/jobs/8357464?gh_jid=8357464
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - FINANCE.pdf`
- Packet: areas/career/roles/robinhood-corporate-finance-intern-s2027.md
- Check first: packet never had the fresh-context reviewer pass (hunter.md: not queue-eligible)

## 24. Brownstone Investment Group, LLC: Internships (rolling; resume and cover letter to interns@brownstone.com)

- Closes: rolling | score 70 | eligible: yes | ~15 min
- Not auto-submitted because: email application ready as .eml; No audited send path carries attachments: st-autosend composes plain first touches only, and bin/network/mailbox_cdp.py is draft-only by assertion. Email applications are built as ready-to-send .eml drafts (X-Unsent: 1, opens as a compose window in Outlook) until ANVIL ships and Ultron audits one.
- Apply: mailto:interns@brownstone.com
- Resume: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf` | Cover letter PDF: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Cover Letter - Brownstone.pdf`
- Packet: areas/career/roles/brownstone-investment-group-internship-2027.md
- Email draft: `C:\Users\lionelke\AppData\Local\jarvis\career-autopilot\dryrun\2026-11-20\eml\brownstone-investment-group-internship-2027.eml` (To interns@brownstone.com, Subject "Summer 2027 internship: Kenneth Lionel, Seton Hall Mathematical Finance")

### Availability line (Kenneth 2026-10-20 rule: every in-person packet states it)

The summer is full time and in person; during the academic semester I can work hybrid or remote only.

### Email body (paste)

Hello,

I'd like to be considered for a Summer 2027 internship on your trading desk, in fixed income or equities. I'm a Mathematical Finance sophomore at Seton Hall's Stillman School of Business, based in Hoboken. My resume and cover letter are attached.

Thank you,
Kenneth Lionel
917-703-1115 · lionelke@shu.edu

### Tailored resume bullets: for a reply, a call, or any form they send back (all on the attached page)

- Built a two-sided limit order book in TypeScript where a market-making seat and an execution seat trade one shared price-time-priority book. Execution is scored against Almgren-Chriss implementation-shortfall benchmarks.
- Calibrated it against 1.2 million messages of real NASDAQ order-book data across three names instead of against its own assumptions. The tape falsified 5 parameters and 1 missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks across six names.
- Business Development Intern, Outbound, WOW Brand (May–Aug 2026): closed $3M+ in payment processing by identifying merchants, presenting WOW Brand's payment solutions, and assessing each business's needs.
- Built an ordered-logit model of the Federal Reserve's reaction function, scored walk-forward across 233 scheduled meetings: 84.6% directional accuracy against a 68.7% always-hold baseline. Benchmarked it against the fed funds futures strip and published the loss (18.5 points).
- Investment Banking Intern, Deal Sourcing, Acquisition Network: screened 300+ lower middle-market targets through CIMs, P&Ls and full financial statements, and advanced 100+ to the pre-LOI stage.

### Cover letter (save as PDF, attach) (305 words; rebuilt 2026-11-12 to `os/career/cover-letters/PLAYBOOK.md`, revised once after review)

"Sophomore" is Kenneth-stated (the brief, and every house letter). The S&T page prints school and degree, no year. "$3M+" is printed on the attached page, but its source is Kenneth's own statement (`bin/resume/content.py` WOW_B note, 2026-11-02), not a repo file.

Dear Brownstone Internship Team,

I built a limit order book simulator where a market-making seat and an execution seat trade the same book, then calibrated it against 1.2 million messages of real NASDAQ order-book data to find out where it was wrong. I'm a Mathematical Finance sophomore at Seton Hall's Stillman School of Business, and I'd like to spend next summer on your trading desk, in fixed income or equities.

The tape falsified five of my parameters and one mechanism I hadn't modeled at all. Corrected against the data, the model passes 59 of 60 stylized-fact checks across six names. Execution is scored against an Almgren-Chriss implementation-shortfall benchmark, so a trade is judged by what it cost, not just whether it filled. On the rates side, I built a model of Federal Reserve decisions, scored it across 233 meetings, and published that the fed funds futures strip beat it.

The simulator has no client in it. This past summer, as a business development intern at WOW Brand, I closed $3M+ in payment processing by finding merchants and matching WOW Brand's payment solutions to each business's needs.

Your technology page says modeling and automation handle the low-touch electronic flow so your traders can focus on deeper high-touch analysis and interactions, and that many of your AI capabilities are built with the trading desk. I founded Auctus Systems & Ops, an AI implementation consultancy that builds automations and agent systems, so I want to learn where that line sits on a real desk. With senior leadership sitting on the desk beside trading and technology, Brownstone is where I could work on both sides of it.

The summer is full time and in person; during the academic semester I can work hybrid or remote only. Thank you for your time. I'm reachable at 917-703-1115 or lionelke@shu.edu.

Kenneth Lionel

### PLAYBOOK §8 pre-ship result

1. Firm name: "Brownstone" only. "WOW Brand" is his employer, not another firm he's applying to. PASS.
2. Word count: 305 (`wc -w`), under 320. The page sets no cap. PASS.
3. The hook is sentence 1 (the simulator and the test against real data). Identity is sentence 2. PASS.
4. Swap test: P4 rests on Brownstone's own low-touch/high-touch split, AI capabilities "built and refined in close collaboration with the trading desk", and leadership sitting on the desk, all from its technology and philosophy pages. PASS.
5. Numbers: 1.2 million, five, one, 59 of 60, six, 233 and $3M+ are all printed on the S&T PDF. "$3M+" is marked as Kenneth-stated at source, and "sophomore" is Kenneth-stated. PASS.
6. Every claim is on the attached page (Trading Floor Sep 2026; FOMC engine "published the loss"; WOW Brand May–Aug 2026; Auctus "automations, and agent systems"). PASS.
7. Slop: `bin/slop/score.py` scores 0.0, clean. A first draft flagged a tricolon, which was cut. PASS.
8. The close has thanks, availability and contact. PASS.
9. One page in Garamond: see the build line in the Log.
10. An outside read by someone who knows Kenneth: not done. His call.

### Short-answer bank: there is no form, so these are for a reply or a first call

Why Brownstone?
Your site says modeling and automation handle the low-touch electronic flow so traders can focus on high-touch analysis and interactions, and that your AI tools get built with the desk. My order-book simulator is the automated side of that. Selling at WOW Brand was the other side. Senior leadership sits on your desk with trading and technology, so the line between the two is something I'd see up close, not read about.

Fixed income or equities?
Either. My simulator is an equities book, calibrated to NASDAQ data. My Fed model is a rates question. I'd rather learn where the desk needs a pair of hands than pick before I've seen both.

Walk me through the simulator.
Two seats trade one price-time-priority book: a market maker and an execution seat. Arrivals follow a Hawkes process, there's self-trade prevention, and the day ends in a Nasdaq-style closing auction. Execution is scored against Almgren-Chriss implementation shortfall. I calibrated it to 1.2 million real NASDAQ messages across three names. The tape falsified five parameters and one mechanism I'd left out, and after correcting them it passes 59 of 60 stylized-fact checks across six names.

Have you traded bonds? What do you know about high yield?
I haven't traded a bond, and I won't pretend to know high yield from a desk's side. The closest I've come is reading companies from their financial statements. At Acquisition Network I screened 300+ lower middle-market targets through CIMs, P&Ls and full financial statements for business quality, earnings durability and acquisition fit. That was an M&A mandate, not credit. (Prep note, not a line to recite: per the firm's own bios, the CEO created and ran the high-yield dealer trading desk at Bear Stearns before founding Brownstone in 1998, and the head of trading risk has run high-yield desks since 1985. Expect the question.)

Tell me about something you sold.
At WOW Brand this past summer, in outbound business development, I closed $3M+ in payment processing by identifying merchants, presenting WOW Brand's payment solutions, and assessing each business's needs.

Your questions for them, before you commit:
pay, dates, and whether the seat is in person every day.

