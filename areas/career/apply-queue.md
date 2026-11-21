---
area: career
owner: hunter
generated: "2026-11-21 ~16:30 ET (hunter daily). Slot 5 rebuilt: RBC 2028 Summer Associate ER (82, reviewed 11-21) in, New York Life (70) deferred. All closes re-read first-party 11-21 except RBC (Workday 429; 11-18 read stands)."
method: every packet extracted VERBATIM from its role file's ## Packet by script, in close-date order (bin/career/queue_query.py). New York Life got its first fresh-context reviewer pass today and was revised once before extraction.
cap: 5
---
# Apply queue

**Five live items. #1 Bessemer Summer Analyst 2028 closes 2026-11-30 (9 days, inside the 14-day pin). Ordered by close date.**
Kenneth submits every one of these himself. Nothing here has been or will be auto-submitted.

```queue-manifest
bessemer-summer-analyst-2028
traders-at-berkeley-berkeley-trading-competition-2027
thrive-capital-summer-fellowship
rbc-2028-capital-markets-global-markets-sales-trading-summer-analyst
rbc-2028-global-markets-summer-associate-equity-research
```

---
# THE COUNTDOWN - 2026-11-21 (Saturday)

Days are counted from **Saturday 11-21** (the 11-20 daily pass ran past midnight). Where a packet's own wording gives a different day-count, this table wins. First-party re-reads, 11-20 ~23:50 to 11-21 ~00:10 ET:
- **Berkeley** (traders.studentorg.berkeley.edu/competition, 200): *"Apply by December 6, 2026 at 11:59 PM PST"*.
- **Thrive** (fellows.thrivecap.com, 200): *"Application Deadline December 11, 2026"*.
- **RBC 2028**: Workday CXS returned **429 three times**, so it wasn't re-read. The 11-18 read stands: `canApply: true`, endDate 2027-01-01, *"accepted until 11:59 PM on the day prior to the application deadline date"*.
- **RBC 2028 Summer Associate ER**: same RBC Workday tenant, 429 on 11-20 and 11-21. Its close (2026-12-31) rests on the concurrent session's 11-21 read recorded in the role file.
- **Bessemer** (Greenhouse, 200, re-read 11-21): *"APPLICATION DEADLINE Monday, November 30th, 2026"*, rolling review.
- **Fox** (foxcareers.com R50034000, 200): *"General Application Deadline: Sunday, January 10, 2027"*.

| # | Role | Close | Last safe evening | Days | Mode | Attach | Time |
|---|---|---|---|---|---|---|---|
| 1 | Bessemer Venture Partners - Summer Analyst 2028 | 2026-11-30 (stated) | Sun 11-29 | **9** | on-site, New York | AI FOUNDER | ~35 min (transcript, peers answer and 1-min video are yours) |
| 2 | Traders at Berkeley - Berkeley Trading Competition (BTC 2027) | 2026-12-06 11:59 PM PST (stated) | Sat 12-05 | **15** | in person at Berkeley, Feb 27-28, 2027 | S&T | ~15-20 min (Google Form not readable without sign-in; see packet) |
| 3 | Thrive Capital - Thrive Capital Summer Fellowship | 2026-12-11 (stated) | Thu 12-10 | **20** | in person, New York or San Francisco | AI FOUNDER | ~35 min (A3 is your own investment view; read it and own it) |
| 4 | RBC Capital Markets - 2028 Global Markets Sales & Trading Summer Analyst, New York | 2026-12-31 11:59 PM (stated) | Wed 12-30 | **40** | on-site, New York | S&T | ~25 min (RBCEARLYTALENT1 account should exist from the 11-02 Delaware application) |
| 5 | RBC Capital Markets - 2028 Global Markets Summer Associate, Equity Research | 2026-12-31 (stated) | Wed 12-30 | **40** | on-site, New York | BUYSIDE-SELLSIDE | ~25 min (Workday; see packet header) |

**If one thing gets done this weekend, make it #1, Bessemer (closes first, 9 days, score 86); #4, RBC 2028 (score 88) is the flagship-cycle S&T seat and has until 12-31.** It and #5 are the only items here on his real flagship cycle: class of 2029, Summer 2028 SA, eligible as stated. Banks review SA pools on a rolling basis, so 12-31 is a hard stop, not a target. Berkeley sits first by date only.

**Approval is still the conversion step.** All five items above read `review: pending`. The review folder holds 33 drafts with 0 approved since 11-11.

**PINNED, 9 days: Bessemer Summer Analyst 2028 (score 86), closes Mon 2026-11-30, now item 1.** Packet complete and reviewed. Blocked only on what Kenneth must supply: transcript, Q3 peers, the 1-minute video, info-session and how-heard. **Fox (50 days, score 73) was deferred to make room**; it stays open in its role file and its draft is kept.

**Outside the cap, inside 14 days (packeted, `review: pending`):**
- **Broadridge Summer 2027 Business Internship** (score 52). Workday CXS re-read 11-21: `canApply: true`, endDate 2026-11-27, *"Application Deadline: November 27th."* **6 days.** 11-26 is Thanksgiving, so treat **Wed 11-25** as the last evening. Role file: `areas/career/roles/broadridge-business-internship-summer-2027.md`.
- **DTCC x2** (class-year rule: both ask *"Expected graduation date: Spring2028"*; he is May 2029). Oracle REST re-read 11-21: ExternalPostedEndDate **2026-12-04, 4:07-4:08 PM ET**. **13 days.**
  - Model Risk Management Intern, req 214401 (46): `areas/career/roles/dtcc-model-risk-management-intern-2027.md`. Attach FINANCE. Pick this one if you only do one.
  - Financial Risk & Governance Intern, req 214400 (44): `areas/career/roles/dtcc-financial-risk-governance-intern-2027.md`. Attach FINANCE.

**Rebuilt 11-21.** RBC 2028 Global Markets Summer Associate, Equity Research (82) took slot 5: packet drafted, ATS pass and claims review on 11-21 (31 claims checked, 5 fixed). **Deferred above the cap, both packeted and still open:** New York Life (70, 12-31) and Fox (73, 01-10). They are the lowest-scoring dated items, and neither closes inside 14 days.

**Behind the cap.** 37 undated open qualifiers (Quadrillion 91, Loop Capital Taxable 87, Optiver FutureFocus 84, BNP Open Sophomore Summit 83 and others). Cboe Enterprise Strategy & Corp Dev (86) was packeted 11-21. Dalio FO and Capstone now carry packets. Still unpacketed, all rolling: Coinbase FDE HR Tech 76, Decagon SDR 76, LangChain SDR 73, Coinbase Institutional Ops 72, Magic Founding BizOps 71, Dust BDR 70, Fireworks SDR 70, Rilla SDR 70. `python bin/career/queue_query.py` lists them.

---
## 1. Bessemer Venture Partners - Summer Analyst 2028

**Closes 2026-11-30 (stated in the posting body, re-read first-party 2026-11-21). Attach: AI FOUNDER. Apply: https://job-boards.greenhouse.io/bvpanalyst/jobs/4748559005** (packet carried VERBATIM from the role file; fresh-context reviewer pass done 2026-11-21)

**Header:** Bessemer Venture Partners, Summer Analyst 2028. Closes **Monday 2026-11-30** (stated, posting body). Rolling review, so earlier is better. About 35 min of Kenneth time: ~10 min pasting the form, ~5 min pulling the transcript, ~15 min recording the video (two takes), plus the peers question, which only he can answer. No cover letter field and no essay beyond the four boxes below.

**Where to apply:** https://job-boards.greenhouse.io/bvpanalyst/jobs/4748559005 (Greenhouse, no account needed). Fields were read first-party on 2026-11-21 from the Greenhouse questions endpoint.

**Attach:** `Lionel, Kenneth Resume - AI FOUNDER.pdf` (`C:\Users\lionelke\Downloads\resume-2026-08\`). Leads with the two founded companies, which answers the posting's "builder's instinct" line. The form also has a pasted-text resume box; leave it empty, the PDF is the resume.

**ATS (2026-11-21, `bin/resume/ats_check.py`):** pass. Text layer 5,542 chars on 1 page, name, email, phone and LinkedIn all read back, sections in order. Keyword coverage 36.7% of the top 30 terms; the misses (venture capital, startups, investors, partners) are things he has not done on a resume line, so none are added.

### Resume bullets to lead with (all from the AI FOUNDER PDF text, numbers exact)
The form takes only the PDF, so these are the order of talking points for the case interview and the video, not a field. Bullet 5's "18.5 points" is the resume's own wording; be ready to say in a sentence what it measures.
1. Founded Auctus Systems & Ops (Jan 2026 to present), an AI implementation consultancy building custom software, automations and agent systems; 8 working systems shipped to date, including an M&A deal-origination platform, a real-estate distress-scoring engine and a client portal with Stripe billing.
2. Architected and shipped the outbound system on Next.js, Node and Postgres: a multi-agent sourcing, verification and routing pipeline with 970+ verified targets and 210+ moved into active outreach.
3. Founder of Alt. Ego: shipped a V1 web app for a consumer identity-intelligence platform; its LLM mentor runs a tool-calling layer that schedules focus blocks and regenerates a user's weekly plan.
4. Acquisition Network, Investment Banking Intern: screened 300+ lower middle-market targets via CIMs, P&Ls and full financial statements; advanced 100+ to the pre-LOI stage.
5. FOMC Reaction-Function Engine: benchmarked against the fed funds futures strip rather than a baseline it could beat, and published the loss (the market prices moves 18.5 points better at equal false-alarm cost).

### Form answers
| Field | Answer | Source |
|---|---|---|
| Name, email, phone | Kenneth Lionel, lionelke@shu.edu, 917-703-1115 | resume PDF |
| LinkedIn (optional) | https://linkedin.com/in/kenneth-lionel73 | resume PDF |
| Graduate Dec 2028 to Jun 2029? | **Yes** | profile.yml, Expected May 2029. The PDF prints no grad date, so this answer plus the transcript carry eligibility. |
| GPA | **3.7-3.9** | PDF prints 3.9 / 4.0. The form's bands are 4.0 and above / 3.7-3.9 / 3.0-3.6 / 2.9 and below; 3.9 falls in the second. |
| Unofficial transcript | **KENNETH:** download from Banner/SHU and attach | cannot be drafted |
| Work authorization | **Yes: U.S. Citizenship or Permanent Residency**; leave the visa-detail box empty | profile.yml |
| Attended a BVP info session? | **KENNETH:** answer from memory. If none, "No". | not on file |
| How did you hear? | **KENNETH:** tick the true option(s). Not drafted. | not on file |

### Q1. Lived experiences and background, why suited to venture (1000 char limit; this is 827)
I founded two companies in January 2026 while I was still sourcing deals for others. At Auctus I build custom software, automations and agent systems for operators across M&A, real estate, capital markets and consumer products, and have shipped 8 working systems to date. At Alt. Ego I own product strategy and shipped a V1 web app for a consumer identity-intelligence platform. At Acquisition Network I screened 300+ lower middle-market targets from CIMs, P&Ls and full financial statements and advanced 100+ to the pre-LOI stage. At Hall Street Fund, a student-managed investment fund, I am Co-Vice President and authored the thesis behind a 200-share allocation to Merck & Co. That mix is what I would bring to venture: I know what is hard to ship, I can screen a long list against criteria, and I verify before I recommend.

*Kenneth-call: the question says "lived experiences and unique background". This answer is built only from what is on the resume. If a personal story shaped how you see technology or entrepreneurship, add one sentence of it in your own words (177 characters of room).*

### Q2. Industry trend plus a Seed or Series A startup (1200 char limit; this is 1013)
Trend: AI agents moving from drafting text to running an operator's workflow end to end, in industries software never fully reached. I work on this from the build side. At Auctus I build agent systems and automations for operators, and one of the systems I have shipped is a real-estate distress-scoring engine. My own pipeline taught me that the evidence layer around the model matters: I built a deterministic evidence gate that scores and filters every lead before it can be contacted. Company: Uniti AI, a New York startup deploying AI agents across real-estate operations (leasing, customer service, maintenance, payments and collections), which announced a $12M Series A led by Pathlight in July 2026. What I would test before investing: whether its integrations with property-management systems make it hard to replace, or whether a horizontal voice agent could copy the front end. I would start diligence with pilots-to-paid conversion, customer concentration and churn, then talk to operators who use it.

*Kenneth-call: "would consider investing in" is your opinion. Uniti AI is hunter's pick, taken from press coverage (AlleyWatch, Bisnow, Axios Pro, July 2026); its own site was not reachable, so confirm the round and lead on the company's page before submitting, or swap in a startup you actually follow. The distress-scoring engine is a shipped Auctus system per the resume; the "evidence layer matters" lesson is your framing, edit if it is not how you'd say it.*

### Q3. One to three peers with founder potential (1000 char max): BLOCKED ON KENNETH
Only he can name the people; hunter will not invent peers. Template, one entry per person, about 300 characters each:
> [Full name], [club or class]: [one thing they built or started, with the fact that proves it]. [One sentence on why that signals founder potential: what they did unprompted, or kept doing after it stopped being easy.]

Do not name anyone you have not checked is fine being named. This answer is read by the BVP team.

### Q4. One-minute video link (required): BLOCKED ON KENNETH (script ready, 146 words, about 60 seconds)
Record it as a link (Loom, YouTube unlisted, Drive with link access) and paste the URL.
> I'm Kenneth Lionel, a Mathematical Finance student at Seton Hall. I run two companies: Auctus, where I build AI agent systems for operators, and Alt. Ego, a consumer product. I also screened 300-plus lower middle-market targets at Acquisition Network. Why Bessemer: the analyst is often the first touchpoint a founder has with the firm, across 100-plus founders, from AI infrastructure to fintech. I already do a small version of that work. At WOW I grew a verified pool of small-business owners from 61 to 1,100-plus, and at Auctus I built the outbound system that sources and verifies targets. What I want to learn is the part building does not teach: how a partner decides in the room, and how to judge a founder before the numbers exist. I'd bring a builder's view of what is hard to ship, and a habit of verifying before I pitch.

*The "first touchpoint" and "100+ founders" lines are the posting's own words, so the "why Bessemer" reason is thin: sharpen it with something you actually find in Bessemer's published work, which hunter has not read. The "what I want to learn" sentence is a motive; edit it to what is true for you.*

### Availability line (use only if asked, e.g. a recruiter reply)
"I can work the full ten weeks, June to August 2028, on site in New York, Monday to Friday." **Kenneth-call:** nothing on file confirms Summer 2028 is free, so confirm before using it. The form itself has no availability field.

### Referral angle
`areas/network/contacts/chrys-bader.md`: Rosebud's founder; Bessemer led Rosebud's $6M seed (2025-06-04). He is a portfolio founder, not an employee. BVP states it cannot take "individual internship requests or coffee chats outside of our formal recruiting process", so any ask must be about a founder's view of working with Bessemer, never a request for a seat. Hand to extro for one ask at most; extro's queue is saturated. Do not mention it on the form. Questions about the process go to recruiting@bvp.com, the only channel the posting offers.

### What's missing (Kenneth supplies)
1. Unofficial transcript (required upload).
2. Q3 peers.
3. The one-minute video link.
4. Info-session answer and "how did you hear" (both required, not on file).
5. Confirm Summer 2028 availability before using the availability line.
6. Case-interview prep, not a form item: the resume says Alt. Ego is "targeting a 2026 beta" and it is late November 2026, so expect a question on status. Expect "how did you find Uniti AI" too; if you keep it, read its own site first and know one competitor.

---
## 2. Traders at Berkeley (student org, UC Berkeley) - Berkeley Trading Competition 2027 (BTC 2027)

**Closes 2026-12-06 (stated, re-read first-party 2026-11-17). Attach: S&T. Apply: https://docs.google.com/forms/d/e/1FAIpQLSduW_v7cIvBFvkImfNs2jzSWnlc9pXykZYE4oukNb1S6KQpnw/viewform** (packet below carried VERBATIM from the role file's ## Packet; where a packet's own day-count differs, the countdown above wins)

**Traders at Berkeley · "Berkeley Trading Competition" (BTC 2027) · "Apply by December 6, 2026 at 11:59 PM PST" (a Sunday, 24 days from 2026-11-12) · Time to submit: about 15-20 minutes if the form is contact fields, a resume upload and one or two short answers. The form could not be read, so that is an estimate, not a count.**

**Apply at:** https://docs.google.com/forms/d/e/1FAIpQLSduW_v7cIvBFvkImfNs2jzSWnlc9pXykZYE4oukNb1S6KQpnw/viewform (the "Apply for BTC 2027" button on https://traders.studentorg.berkeley.edu/competition/). Without a Google sign-in it returns HTTP 401, so its questions were not read. You sign in with your own Google account. Hunter doesn't sign in or fill it. The page's other Google Form is its "Subscribe to our mailing list" link, not the application.

**What the page says, re-read 2026-11-12 (HTTP 200):**
- Who: *"Open to all US-based undergraduate and graduate students interested in quantitative trading, targeting quantitative fields but built to welcome newcomers with no trading experience."* FAQ: *"targeting underclassmen. You don't need prior trading or finance experience; we're looking for strong quantitative ability."* No class-year or graduation-date gate.
- Individual, not a team: *"The competition is an individual event and each participant needs to sign up separately. Final scoring and prizes will be awarded based on individual performance."*
- When and where: *"February 27–28, 2027 · UC Berkeley"*, a Saturday and Sunday, *"150+ In-person participants"*. No virtual option is stated.
- Format: *"Two days of live trading and research. Competitors face a series of trading and quantitative research challenges built by Traders at Berkeley, alongside networking sessions with our industry sponsors."*
- Cost: no entry fee stated. *"Breakfast and lunch are served each day."*
- Selection: *"Accepted participants are notified within a few weeks of the deadline."*

**Travel, plainly.** It's in person in Berkeley, CA, a cross-country trip from Hoboken. *"Traders at Berkeley covers transportation and accommodation for traveling participants"*, and the FAQ adds *"Accommodation will be handled by Traders at Berkeley. Details about transportation reimbursement will be released to accepted participants. Participants should wait until acceptance emails are sent out before booking flights and transportation."* So lodging is handled. Transport is *reimbursement*, and its terms and any cap aren't published, which means you may front the fare. Nothing here assumes you go: applying commits you to nothing until acceptance, and whether you can be in California that weekend is your call. Your spring 2027 schedule isn't known here.

### Form answers (from `Lionel, Kenneth Resume - S&T.pdf` unless marked)
- Name: Kenneth Lionel
- Email: lionelke@shu.edu. The acceptance and the rules both arrive by email (*"Competition specifics go to accepted participants by email"*), so use an inbox you read daily.
- Phone: 917-703-1115
- LinkedIn: linkedin.com/in/kenneth-lionel73
- Location (US-based): Hoboken, NJ
- School: Seton Hall University, Stillman School of Business
- Level: Undergraduate
- Year: Sophomore *(from your profile; the PDF doesn't print a year)*
- Major: B.S. Mathematical Finance
- Expected graduation: May 2029 *(from your profile; the PDF doesn't print a date)*
- GPA, if asked: the PDF prints *"GPA: 3.9 / 4.0"*. Enter exactly that. If the box only takes a number, decide first which figure is current: the form may want a cumulative GPA, and the PDF labels 3.8 as expected.
- Resume upload: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`
- How did you hear about BTC: yours to answer. (Hunter found it on the Traders at Berkeley competition page on 2026-11-08.)
- Travel needed / where from: only once you've decided you can go. If so: traveling from Hoboken, NJ (Newark/NYC airports).

The form was never read, so the two answers below are written for the two questions an application like this usually asks. They are not the form's wording. Adapt each one to whatever it actually asks, and keep every number as written.

### Likely question: why do you want to compete? (136 words)
I want a test I can't design myself. In the last few months I've built two market models and checked both against data I didn't control. My limit order book simulator met 1.2 million real NASDAQ order-book messages, and the tape falsified 5 of my parameters. My Fed policy model was benchmarked against the fed funds futures strip, and I published that the market beat it. Both times the data taught me more than the build did. Your trading and quantitative research challenges are that kind of test, live, in a 150-plus field, with each game scored on its own as well as overall. That's how I like to compete: I'm a 2x high school chess champion. And I'd rather meet the firms on your floor with work they can question than with a resume line.

### Likely question: describe your trading or quantitative experience (114 words)
Two independent builds, both scored against real data rather than their own assumptions. The first is a two-sided limit order book in TypeScript: a market-making seat and an execution seat share one price-time-priority book, with self-trade prevention, Hawkes-process arrivals and a Nasdaq-style closing auction, and execution is scored against Almgren-Chriss implementation shortfall. After I calibrated it to NASDAQ ITCH data, the corrected model passes 59 of 60 stylized-fact checks across six names. The second is an ordered-logit model of Federal Reserve policy decisions, written in dependency-free Python and fitted on 36 years of decisions. Scored walk-forward across 233 scheduled meetings on point-in-time ALFRED vintages, it reaches 84.6% directional accuracy against a 68.7% always-hold baseline.

### Prep note (what the page states, nothing more)
1. It's individual and scored two ways, *"Top scorers across all games each win, and top players in each individual game win as well"*, so one blown game costs the overall but not every prize.
2. The games are *"trading and quantitative research challenges built by Traders at Berkeley"*. Rules go only to accepted competitors by email, so nothing game-specific can be prepped before acceptance.
3. Their stated bar is *"strong quantitative ability"*. Mental math, probability and expected-value speed are the transferable drill (belfort quiz mode or the /playground st-interview deck), since the games themselves are unknown.
4. Between rounds you meet firms *"recruiting on site"*: Citadel, Jane Street, Optiver, Jump, DRW, Susquehanna, Five Rings, HRT, Flow Traders, Virtu. Have a 30-second version of the order-book calibration ready, and bring printed copies of the S&T resume.

### Referral angle
None in the CRM for Traders at Berkeley. A grep of `areas/network/contacts/` for "Berkeley" hits two cold, never-contacted files: `max-dama.md` (Headlands co-chairman; the file says he "founded the Berkeley trading club", which isn't verified to be this org) and `aidan-reilly.md` (Citadel Securities trader, Berkeley math degree per the file). Neither is a relationship. This is a curated student-org application, so a referral isn't the lever. No ask generated; that's extro's call.

### CV and ATS
Attach `Lionel, Kenneth Resume - S&T.pdf` (cv_route: expect=S&T, has=S&T, OK). **ATS: PASS 2026-11-12, exit 0. "RESULT: hard checks pass. Soft warnings above are judgement calls."** All 5 hard checks are green (5,216 chars over 1 page; name, email, phone and LinkedIn readable). Keyword coverage is 10.0% of the top 30 terms: covered "trading", "education resources" and "quantitative". The misses are page vocabulary (berkeley, competition, prize pool, participants). Nothing was added.

### What's missing (yours only)
1. **The decision that you can be in Berkeley Sat-Sun Feb 27-28, 2027**, and whatever classes a cross-country trip around that weekend costs. Unknown until your spring schedule exists.
2. **The form's actual questions.** They weren't readable. If it asks something not covered above (a quant puzzle, a ranking of interests), answer it yourself or paste it back for a draft.
3. **A Google account to sign in with**, and the inbox the acceptance email goes to.
4. **Cash float for airfare**, if you're accepted: transport is reimbursed on terms not yet published.

---
## 3. Thrive Capital - Thrive Capital Summer Fellowship

**Closes 2026-12-11 (stated, re-read first-party 2026-11-17). Attach: AI FOUNDER. Apply: https://fellows.thrivecap.com/** (packet below carried VERBATIM from the role file's ## Packet; where a packet's own day-count differs, the countdown above wins)

**Where to apply:** https://fellows.thrivecap.com/ → the Apply button on that page. **Closes 2026-12-11 (stated).**

**Resume:** `Lionel, Kenneth Resume - AI FOUNDER.pdf` (`C:\Users\lionelke\Downloads\resume-2026-08\`). Every number below matches that page as read 10-27.

**Location choice:** New York.

**Time to submit:** ~35 minutes, *if* the form asks for the prompts below. Thrive does not publish its questions, so the bank covers the four a venture fellowship nearly always asks. **Open the form first and check which of these it actually wants before pasting anything.** The one instruction the page does state, verbatim: *"we encourage you to articulate in your application ideas that reflect your own interests."* So the "idea" answer (A3) is the one that carries this application. Spend your edit time there.

---

### A1: "Tell us about yourself" / "Why Thrive?" (~200 words)

> Thrive Holdings is running, at scale, the experiment I've been running small: put AI to work inside service businesses. This year I founded Auctus Systems & Ops to do that for operators in M&A, real estate, capital markets and consumer products, sold on a build fee plus a monthly retainer. I'm also building Alt. Ego, a consumer identity-intelligence platform headed to beta. I'm a Mathematical Finance sophomore at Seton Hall.
>
> Auctus taught me where these deployments break. The model is rarely the problem. The problem is wiring it into the spreadsheet, CRM and inbox the operator already runs, then checking the output before anyone acts on it. That's why every lead my own pipeline produces passes a deterministic gate before it can be contacted.
>
> That's the project I'd want at Thrive: embed with Holdings teams, measure where models fail on real work, and build the evaluation and verification tools that make each fix faster. I'd also bring a view Thrive may not share, laid out in my idea below, and I'd want to test it against your portfolio rather than defend it.

### A2: "What have you built?" (~220 words)

> **Auctus Systems & Ops.** The system I'd point to is the outbound engine, built on Next.js, Node and Postgres. It's a multi-agent pipeline that sources, verifies and routes leads. So far it has produced 970+ verified targets and moved 210+ into active outreach. Before anyone gets contacted, a deterministic evidence gate scores and filters the lead, and an intent layer ranks the pipeline on observed buying signals instead of static firmographics. I've shipped 8 working systems in total, including an M&A deal-origination platform, a real-estate distress-scoring engine, and a client portal with Stripe billing.
>
> **Alt. Ego.** It's pre-beta, targeting 2026. I architected the Node and Postgres stack, and I own product, AI workflow design and go-to-market. The V1 web app has an LLM mentor that runs a tool-calling layer to schedule focus blocks and regenerate a user's weekly plan.
>
> **Research.** I built an ordered-logit model of the Fed's reaction function in dependency-free Python. It's fitted on 36 years of decisions and scored walk-forward across 233 meetings: 84.6% directional accuracy against a 68.7% always-hold baseline. Then I benchmarked it against the fed funds futures strip and published the loss: the market prices moves 18.5 points better at equal false-alarm cost. I also built a limit order book simulator calibrated against 1.2 million NASDAQ messages. That data falsified 5 of my parameters before the model passed 59 of 60 stylized-fact checks.

### A3: "Share an idea / a company you'd back / what you're interested in" (~200 words). The page explicitly invites this. ⚠ Kenneth: this one is a draft of *your* view. Change it if it isn't the bet you'd make.

> Most small and mid-sized businesses will get AI through a person, not through a product.
>
> As a deal-sourcing intern at Acquisition Network I screened 300+ lower-middle-market companies from their CIMs and P&Ls, and through Auctus I build automation for operators. These businesses don't lack tools. What they lack is someone who can wire a model into the systems they already run.
>
> The company I'd back turns that service motion into software, starting with lower-middle-market deal teams: an agent that reads a CIM and a P&L and returns a screen ranked against the mandate. Services firms find the demand first. A product company captures it once the playbook stops changing.
>
> That's also my open question for Thrive Holdings. If a long-term owner can push AI through 75+ service businesses directly, the standalone vertical-software company may never get its opening. I'd want to find out which side is right. The metric I'd watch is deployment time per new business. If it falls with every deployment, the software is real. If it doesn't, it's still a services business with software margins on a slide.

### A4: "Anything else?" / optional (~60 words)

> I'm Co-Vice President of the Hall Street Fund, Seton Hall's student-managed investment fund. I oversee its pitch process and wrote the thesis behind its 200-share Merck allocation. I'd do the summer from the New York office.

---

### Short fields

Name · `lionelke@shu.edu` · 917-703-1115 · Seton Hall University · Mathematical Finance · **Expected graduation May 2029** · LinkedIn `linkedin.com/in/kenneth-lionel73` · Location preference: **New York**.

### Referral path

**None.** `areas/network/` grepped for "Thrive" on 10-27. The only hit is an alumni temp file (`areas/network/alumni/hs.tmp`), and it's not a contact record. No ask generated, and extro's queue is saturated anyway.

### What's missing (Kenneth must supply)

1. **US work authorization: confirm yes.** It's a stated requirement.
2. **Links.** If there's a field for them, `auctussystemsops.com` is the strongest. Whether to share a GitHub or the FOMC writeup is your call.
3. **A3 is your thesis, not mine.** Rewrite it if you'd back something else. A generic idea is the fastest way to lose this application.
4. **Check the actual form prompts** before pasting. The bank above is anticipated, not quoted.
5. **"Summer in New York"** in A4 assumes you're available June–August 2027. Confirm that before you submit.

---
## 4. RBC Capital Markets - 2028 Capital Markets, Global Markets Sales & Trading Summer Analyst

**Closes 2026-12-31 (stated, re-read first-party 2026-11-17). Attach: S&T. Apply: https://rbc.wd3.myworkdayjobs.com/RBCEARLYTALENT1/job/New-York-New-York-United-States-of-America/XMLNAME-2028-Capital-Markets--Global-Markets-Sales---Trading-Analyst_R-0000191757-1** (packet below carried VERBATIM from the role file's ## Packet; where a packet's own day-count differs, the countdown above wins)

**RBC Capital Markets — 2028 Global Markets Sales & Trading Summer Analyst, New York · Req R-0000191757 · deadline
2027-01-01, effectively 2026-12-31 at 11:59 PM ("Applications will be accepted until 11:59 PM on the day prior") · ~25
minutes**: ~5 to regenerate the S&T PDF and build the cover-letter PDF, ~15-20 for the Workday form. The RBCEARLYTALENT1
account from the 11-02 Delaware application should already exist, which saves the account setup. Apply early: banks review
SA pools on a rolling basis, and 12-31 is the hard stop.

**Apply at:** https://rbc.wd3.myworkdayjobs.com/RBCEARLYTALENT1/job/New-York-New-York-United-States-of-America/XMLNAME-2028-Capital-Markets--Global-Markets-Sales---Trading-Analyst_R-0000191757-1

**CV to attach: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`** (cv_variant set by
`cv_route.py`), **after regenerating it.** The current file (built 2026-11-12 11:05) still prints "GPA: 3.9 / 4.0";
content.py now reads "GPA: 3.9 / 4.0". Do not attach the 11-02 "S&T (RBC Conduit)" page, which was tailored to the conduit desk.
**ATS: PASS 2026-11-12**, exit 0: text layer 5,216 chars, name, email, phone and LinkedIn all parse, sections read in order.
Keyword coverage 46.7% of the top 30 terms. Misses are RBC boilerplate ("rbc capital", "north america", "largest") plus "fixed
income", "sales trading" and "communication skills". None was added: the page doesn't say fixed income, and stuffing it is a
fabrication.

### Resume bullets that carry this application (on the S&T page; trimmed here, full text on the PDF)
- Built an ordered-logit model of the Federal Reserve's reaction function in dependency-free Python, fitted on 36 years of
  decisions and scored walk-forward across 233 scheduled meetings: 84.6% directional accuracy against a 68.7% always-hold
  baseline. *(Posting: "analyzing and developing trade ideas in ... fixed income products".)*
- Benchmarked it against the fed funds futures strip rather than a baseline it could beat, and published the loss: the market
  prices moves 18.5 points better at equal false-alarm cost. *(Posting: "basic market knowledge".)*
- Built a two-sided limit order book in TypeScript where a market-making seat and an execution seat trade one shared
  price-time-priority book; calibrated it against 1.2 million messages of real NASDAQ order-book data, and the corrected model
  passes 59 of 60 stylized-fact checks. *(Posting: "technical knowledge of programming/coding languages preferred".)*
- Produce healthcare-sector equity research and pitch investment ideas to the investment committee; authored the thesis behind
  a 200-share allocation to Merck & Co. *(Posting: "trade ideas in equity". Weakest of the five: the page names the allocation, not the thesis or the outcome.)*
- Shipped 8 working systems on Node and Postgres backends (deal origination, distress scoring, a client portal with Stripe
  billing). *(Posting: "engineering tools and streamline processes to aid efficiency".)*

### Cover letter (save as PDF and attach in Workday's cover-letter slot, or "Additional documents")

> Dear RBC Capital Markets Recruiting Team,
>
> In September I built a model of the Federal Reserve's reaction function, scored it walk-forward across 233 meetings, and published the result when the fed funds futures strip beat it. I'm a Mathematical Finance sophomore at Seton Hall's Stillman School of Business with a 3.9, applying for the 2028 Global Markets Sales & Trading Summer Analyst program in New York.
>
> I've put my other work through the same kind of test. I built a two-sided limit order book simulator with a market-making seat and an execution seat, then calibrated it against 1.2 million messages of real NASDAQ order-book data. The tape falsified five parameters and exposed one missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks. At Acquisition Network I worked through CIMs, P&Ls and full financial statements on 300+ companies and advanced 100+ to the pre-LOI stage. As Co-Vice President of the Hall Street Fund, Seton Hall's student-managed fund, I oversee the pitch process, interview incoming analysts alongside the Presidents, and wrote the thesis behind a 200-share Merck allocation.
>
> Your program rotates summer analysts across Global Equities, Fixed Income and Currencies & Commodities, and it lists engineering tools next to developing trade ideas. Both halves fit how I work. My rates work is the Fed model and my equities work is the order book and the Merck pitch, so I want to see more than one desk before I pick one. I also build my own tools: both research projects are my own Python and TypeScript, and through Auctus Systems & Ops, the AI consultancy I founded, I've shipped 8 working systems on Node and Postgres.
>
> I'm available for the full ten-week program. I'd welcome the chance to talk about the Fed model and what losing to the futures strip taught me. I'm reachable at 917-703-1115 or lionelke@shu.edu. Thank you for your time.
>
> Kenneth Lionel

**Build:** `python os/career/cover-letters/build_pdf.py rbc-2028-capital-markets-global-markets-sales-trading-summer-analyst`, then look at the PNG preview. Re-angled from the letter Kenneth submitted 11-02 for the Delaware origination seat: same claims, with the conduit framing removed and the rotation and the tools line added.

**PLAYBOOK §8 checklist:** 1. Firm name: "RBC" only, no other bank anywhere. PASS. 2. 305 words, no stated cap, under 320. PASS. 3. Hook in sentence 1 (the Fed model and its loss), identity in sentence 2. PASS. 4. Swap test: **FAIL on P3.** It rests on the posting's rotation and its "engineering tools" line, which other banks' programs share. No RBC-specific fact or conversation is on file, so none was invented (see What's missing). 5. Numbers all map to the S&T page: 233, 1.2 million, five and one, 59 of 60, 300+, 100+, 200-share, 8. Kenneth-stated, marked: "3.9" (content.py 11-12; the PDF prints 3.8 until regenerated) and "sophomore" (profile.yml, class of 2029). 6. Every other claim is on the S&T page. PASS once the PDF is regenerated. 7. Slop: 0.0, clean. 8. Close: availability, thanks and contact. PASS. 9. PDF built 11-12 (`Lionel, Kenneth Cover Letter - RBC.pdf`, Garamond 11.5pt, one page, white space visible; preview checked). PASS. 10. A fresh-context reviewer read it on 11-12. A person who knows Kenneth has not.

### Short-answer bank (standard RBC campus Workday set, plus the S&T questions the form may ask)
| Question | Answer |
|---|---|
| Authorized to work in the US | Yes (profile.yml) |
| Require sponsorship now or in the future | No |
| Previously employed by RBC | No |
| Previously applied to RBC | Yes, if asked: 2027 Global Markets Summer Analyst, Origination – Delaware (R-0000188791), submitted 2026-11-02 |
| School / degree / graduation | Seton Hall University, Stillman School of Business · BS Mathematical Finance · **May 2029** |
| GPA | 3.9 / 4.0 |
| Programming languages | Python (the Fed model), TypeScript (the order-book simulator), Node and Postgres (Auctus systems) |
| Microsoft Excel / Word / PowerPoint / Outlook | Excel: yes (on the resume). Word, PowerPoint, Outlook: **your answer**; the page doesn't list them |
| How did you hear about this opportunity | **Your choice of the true one** (RBC careers site if that's how you found it) |
| Business / desk preference (if asked to rank) | **Your call.** Evidence lines up as Fixed Income (rates: the Fed model) and Global Equities (order book, Merck). The program is rotational, so a ranking isn't binding |
| Referral | Leave empty (nobody in the CRM has agreed to refer) |

**Why RBC Capital Markets? (~90 words)**
> Two things in your posting. The program rotates across Global Equities, Fixed Income and Currencies & Commodities, and I want to see more than one desk before I choose: my research so far touches rates (a Fed reaction-function model) and equities (an order-book simulator calibrated to NASDAQ data). And it lists engineering tools next to developing trade ideas. I write my own tools in Python and TypeScript, and through my AI consultancy I've shipped 8 working systems on Node and Postgres.

**Swap-test gap:** nothing above is true only of RBC. Add one RBC-specific line if a real one exists (a conversation, an RBC
event). None is on file, so none was written.

**Why sales & trading? (~80 words)**
> I like work that gets marked. My Fed model made a call on 233 scheduled meetings, and instead of grading it against a baseline it could beat, I benchmarked it against the fed funds futures strip and published that it lost: the market prices moves 18.5 points better at equal false-alarm cost. That number taught me more than the 84.6% accuracy did. On a desk, that grading happens daily.

**Sales or trading? (~70 words)** *Drafted as trading. It's your call: flip it if you'd rather say sales.*
> Trading. My research is built around positions getting marked: a Fed model scored against the futures strip, and an order-book simulator with a market-making seat and an execution seat. I've also sold. At WOW Brand I closed $3M+ in payment processing by identifying merchants, presenting the product and assessing each business's needs. The rotation would let me test that lean on a sales desk too.

**Tell us about something you built. (~80 words)**
> A two-sided limit order book simulator in TypeScript. A market-making seat and an execution seat trade one shared price-time-priority book, with self-trade prevention, Hawkes-process arrivals and a Nasdaq-style closing auction, and execution is scored against Almgren-Chriss implementation-shortfall benchmarks. Then I calibrated it against 1.2 million messages of real NASDAQ order-book data instead of against its own assumptions, which is the next answer.

**Tell us about a time you were wrong. (~75 words)**
> My order-book simulator ran on parameters I'd set from my own assumptions. When I calibrated it against 1.2 million messages of real NASDAQ data across three names, the tape falsified five of those parameters and exposed a mechanism I'd left out. After the fixes, the model passes 59 of 60 stylized-fact checks across six names. I now test a model against real data before I trust it.

**Describe a time you took initiative. (~60 words)**
> In January I founded Auctus Systems & Ops, an AI implementation consultancy, and built its 970+ target outbound pipeline in-house. I've since shipped 8 working systems on Node and Postgres backends, among them deal origination, distress scoring and a client portal with Stripe billing, scoped from gap research across 10+ industries.

**Teamwork. (~55 words)**
> For the Point72 equity research case study I worked in a team of four on Li Auto. We built a three-statement model, a DCF and comparable company analysis, and delivered a Buy-rated pitch with an explicit risk/reward case. At the Hall Street Fund I interview incoming analysts alongside the Presidents.

**Prioritizing under pressure. (~45 words)**
> This semester I'm Co-Vice President of the Hall Street Fund, running Auctus Systems & Ops and building Alt. Ego, alongside a Mathematical Finance courseload. **(Kenneth adds one concrete week or deadline where these collided and what he dropped. None is on file.)**

**Pitch a stock / give a market view:** not drafted. Nothing on file has current numbers verified today, and a stale pitch on
a markets form is worse than none. If the form asks, use the Merck thesis with today's price, or run it past belfort first.

### What's missing (you supply)
- **Regenerate the S&T PDF.** The file prints "GPA: 3.9 / 4.0"; content.py reads "GPA: 3.9 / 4.0". The letter and form
  say 3.9, and the attached page has to match.
- **Re-run the ATS gate on the regenerated PDF** (same command; the 11-12 pass was on the 3.8 build).
- **Cover-letter PDF built 11-12:** `Downloads
esume-2026-08ionel, kenneth cover letter - rbc.pdf` (one page, preview checked). rebuild only if the letter changes.
- **One RBC-specific line for the letter's P3 and Why RBC**, only if a real one exists. Both currently fail the swap test.
- **Graduation date:** the page no longer prints one, so final-year eligibility rests on the form's May 2029. Fill it.
- **Not evidenced, so not claimed:** Currencies & Commodities, and the desk-support work (news flow, client feedback
  reports, marketing data). Nothing on the page backs either.
- **Word / PowerPoint / Outlook** answer, **desk ranking** if asked, **how-heard**, **EEO**, and any **transcript** upload.
- **Workday sign-in** (your click). If RBC's candidate home shows an application cap per cycle, the Delaware application is a
  2027 seat and this is 2028. Unverified whether RBC caps applications at all.

---
## 5. RBC Capital Markets - 2028 Global Markets Summer Associate, Equity Research

**Closes 2026-12-31 (stated; RBC Workday 429 on 11-20 and 11-21). Attach: BUYSIDE-SELLSIDE. Apply: https://rbc.wd3.myworkdayjobs.com/RBCEARLYTALENT1/job/New-York-New-York-United-States-of-America/XMLNAME-2028-Global-Markets-Summer-Associate--Equity-Research_R-0000191769-1** (packet carried VERBATIM from the role file's ## Packet; claims review 2026-11-21; where a packet's own day-count differs, the countdown above wins)

**RBC Capital Markets — 2028 Global Markets Summer Associate, Equity Research, New York · Req R-0000191769 · deadline
2027-01-01, effectively 2026-12-31 at 11:59 PM ("Applications will be accepted until 11:59 PM on the day prior") · ~20
minutes**: ~5 to build the cover-letter PDF, ~15 for the Workday form. The RBCEARLYTALENT1 account from the 11-02 Delaware
application already exists. closing 2026-12-31, but apply early: banks review SA pools on a rolling basis.

**Apply at:** https://rbc.wd3.myworkdayjobs.com/RBCEARLYTALENT1/job/New-York-New-York-United-States-of-America/XMLNAME-2028-Global-Markets-Summer-Associate--Equity-Research_R-0000191769-1

**CV to attach: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.pdf`** (built
2026-11-20 22:33; prints "GPA: 3.9 / 4.0"). It leads with Investment Experience: the Hall Street Fund, then the Point72 Li
Auto case, which is the order an ER reader wants. Use this page here, not the markets page that goes with the trading req.
**ATS: PASS 2026-11-21**, exit 0: 5 of 5 hard checks, 5,469 chars, sections read in order. Keyword coverage 56.7% of the
top 30 terms. Misses are RBC boilerplate ("rbc capital", "north america", "largest", "employment") plus "academic
excellence". None was added.

### Resume bullets that carry this application (on the BUYSIDE-SELLSIDE page)
- Produce industrials equity research and pitch investment ideas to the investment committee; authored the thesis behind a
  200-share allocation to Merck & Co. in the fund's portfolio. *(Posting: "Proven interest in financial markets".)*
- Built a three-statement model, DCF, and comparable company analysis on Li Auto Inc. in a four-person team; delivered a
  Buy-rated pitch grounded in valuation, sensitivity, and an explicit risk/reward case. *(Posting: "Building and maintaining
  complex financial models and equity valuation tools".)*
- Produced the M&A analysis of ExxonMobil's $59.5 billion all-stock acquisition of Pioneer Natural Resources ($64.5 billion
  enterprise value) as the club's oil & gas analyst. *(Posting: the Energy sector team; "financial analysis prowess".)*
- Screened 300+ lower middle-market targets across manufacturing, automotive, transportation, and legacy industrials, working
  through CIMs, P&Ls, and full financial statements. *(Posting: "related capital markets work experience".)*
- Benchmarked the FOMC reaction-function model against the fed funds futures strip and published the loss: the market prices
  moves 18.5 points better at equal false-alarm cost. *(Posting: "market knowledge". Weakest fit of the five: macro, not a
  company.)*

### Cover letter (save as PDF and attach in Workday's cover-letter slot, or "Additional documents")

> Dear RBC Capital Markets Recruiting Team,
>
> I wrote the thesis behind the 200-share Merck & Co. allocation in the Hall Street Fund's portfolio. I'm a Mathematical Finance sophomore at Seton Hall's Stillman School of Business with a 3.9 GPA, applying for the 2028 Equity Research Summer Associate program in New York.
>
> As Co-Vice President of the fund, a student-managed investment fund, I produce industrials equity research, pitch ideas to the investment committee and oversee its pitch process. On a four-person Point72 equity research case, we built a three-statement model, a DCF and comparable company analysis on Li Auto and delivered a Buy-rated pitch with an explicit risk/reward case. For the High Finance Club I produced the M&A analysis of ExxonMobil's $59.5 billion all-stock acquisition of Pioneer Natural Resources. At Acquisition Network I screened more than 300 lower middle-market targets, working through CIMs, P&Ls and full financial statements to assess business quality and earnings durability.
>
> I hold my own models to the market. I built a model of the Federal Reserve's reaction function, benchmarked it against the fed funds futures strip and published that the market beat it. A research call is worth what it says consensus is missing, and I would rather learn early when mine doesn't.
>
> Your program puts each summer associate on one research sector for the full ten weeks, working with an established analyst and that sector's team, and two of the sectors you list are ones my work has touched: Healthcare, through the Merck thesis, and Energy, through the Exxon-Pioneer analysis I did as the club's oil & gas analyst. That is the summer I want: one coverage universe, models I maintain, and research the team publishes.
>
> The summer is full time and in person. I'd welcome the chance to walk through the Merck thesis and what I'd change in it now. I'm reachable at 917-703-1115 or lionelke@shu.edu. Thank you for your time.
>
> Kenneth Lionel

**Build:** `python os/career/cover-letters/build_pdf.py rbc-2028-global-markets-summer-associate-equity-research`, then look at
the PNG preview. **Name collision:** the trading-req letter already lives at `Lionel, Kenneth Cover Letter - RBC.pdf`. Check whether
build_pdf archives it before running; if it does, rename that one first, or the 11-12 letter PDF gets moved.

**PLAYBOOK §8 checklist:** 1. Firm name: "RBC" only, no other bank (Point72 appears as the case sponsor, not as a firm he's
applying to). PASS. 2. 311 words after the 11-21 fixes, no stated cap, under 320. PASS. 3. Hook in sentence 1 (the Merck thesis), identity in
sentence 2. PASS. 4. Swap test: **PARTIAL FAIL on P4.** The sector match rests on RBC's own posting list, but other banks run
one-analyst, one-sector programs too. No RBC-specific conversation or event is on file, so none was invented. 5. Numbers all
map to the BUYSIDE-SELLSIDE page: 200-share, four-person, $59.5 billion, 300+. "3.9" and "sophomore" are Kenneth-stated
(content.py 11-12, class of 2029). PASS. 6. "Healthcare, through the Merck thesis": the page calls the coverage industrials
and doesn't label Merck's sector, so the letter now says the sectors his work "has touched" (one Merck thesis, one Exxon-Pioneer
analysis), not sectors he has "worked in" (2026-11-21 claims review).
7. Slop: not run this pass. 8. Close: availability, thanks and contact. PASS.

### Short-answer bank (standard RBC campus Workday set)
| Question | Answer |
|---|---|
| Authorized to work in the US | Yes (profile.yml) |
| Require sponsorship now or in the future | No |
| Previously employed by RBC | No |
| Previously applied to RBC | Yes: 2027 Global Markets Summer Analyst, Origination – Delaware (R-0000188791), submitted 2026-11-02; and the 2028 Global Markets Sales & Trading Summer Analyst (R-0000191757) if it's in by then |
| School / degree / graduation | Seton Hall University, Stillman School of Business · BS Mathematical Finance · **May 2029** |
| GPA | 3.9 / 4.0 |
| Sector preference (if asked to rank) | **Your call.** Evidence lines up as Healthcare (Merck) and Energy (Exxon-Pioneer), then Industrials (fund coverage, where Industrials isn't on RBC's printed list; it may sit under another team) |
| How did you hear about this opportunity | **Your choice of the true one** (RBC careers site) |
| Referral | Leave empty (nobody in the CRM has agreed to refer) |

**Why equity research? (~75 words)**
> The part of the fund work I'd do for free is the research: taking a company apart from its filings and deciding what the market has wrong. I've done it on Merck for the Hall Street Fund, on Li Auto for a Point72 case, and on Exxon-Pioneer as an M&A analysis. A summer with one established analyst on one sector is the fastest way to learn what that work looks like when clients pay for it.

**Why RBC Capital Markets? (~60 words)**
> Your program assigns each summer associate to one sector team for the full ten weeks, and two of the sectors you list, Healthcare and Energy, are the two my work has touched. I'd rather go deep on one coverage universe and maintain the models than rotate through several.
*(Same swap-test gap as the letter. Add one RBC-specific line only if a real one exists.)*

**Tell us about a time you were wrong. (~60 words)**
> I built a model of the Federal Reserve's reaction function and scored it walk-forward across 233 meetings at 84.6% directional accuracy. Then I benchmarked it against the fed funds futures strip instead of a baseline it could beat. The market priced moves 18.5 points better at equal false-alarm cost, and I published the loss. A view is only worth something against consensus.

**Teamwork. (~50 words)**
> For the Point72 equity research case I worked in a team of four on Li Auto. We built a three-statement model, a DCF and comparable company analysis, and delivered a Buy-rated pitch with an explicit risk/reward case. At the Hall Street Fund I interview incoming analysts alongside the Presidents.

**Pitch a stock:** not drafted. Nothing on file has a price verified today. Use the Merck thesis with today's numbers, and
route it to `belfort` the moment this converts.

### What's missing (you supply)
- **Claims review done 2026-11-21** (`reviewed:` set): every claim traced to the BUYSIDE-SELLSIDE PDF text; five fixed,
  see Log. ATS passed.
- **Cover-letter PDF**: build it (see the name-collision note above).
- **One RBC-specific line** for P4 and Why RBC, only if a real one exists.
- **Graduation date:** the page doesn't print one, so final-year eligibility rests on the form's May 2029.
- **Application cap:** unverified whether RBC limits applications per cycle. This would be the second 2028 RBC application
  (with the trading req R-0000191757). If the candidate home shows a cap, the trading req goes first.
- **EEO, transcript if asked, the Workday sign-in and the submit click.**

---
