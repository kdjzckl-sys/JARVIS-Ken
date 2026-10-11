---
area: career
owner: hunter
generated: 2026-10-11
method: packets extracted VERBATIM from areas/career/roles/ (## Packet section) - order and cap from bin/career/queue_query.py; the undated section is produced by bin/career/undated.py. Neither is hand-assembled. Insight programs pass bin/career/track_gate.py (S&T-only rule, 2026-10-11) before score is read.
cap: 5
---

# Apply queue

**Five live items. Packets inline and complete. Ordered by close date, soonest first.**
Kenneth submits every one of these himself. Nothing here has been or will be auto-submitted.

```queue-manifest
nea-undergraduate-fellowship
bracebridge-capital-sophomore-winternship-2027
pgim-credit-sophomore-externship-2027
td-securities-first-look-invest-in-success
morgan-stanley-early-insights
```

---

# THE COUNTDOWN - RE-VERIFIED FIRST-PARTY 2026-10-11 (hunter daily, afternoon)

Every date below was re-read from the employer's own surface today: Greenhouse boards API, Workday CXS JSON, neafellowship.com, MS tal.net. All five are **live**. Days are counted from 10-11.

| # | Role | Stated close (first-party, read 10-11) | Last safe evening | Days left |
|---|---|---|---|---|
| 1 | Bracebridge Sophomore Winternship | "DEADLINE TO APPLY: October 16, 2026 at 12PM EST" (Greenhouse API) | **10-15** (noon close) | **5** to the close, **4** to the last safe evening. Do it first |
| 2 | NEA Undergraduate Fellowship | "open until Friday, October 16 at 11:59pm PT" (neafellowship.com) | 10-16 | **5** |
| 3 | PGIM Public & Private Credit Sophomore Externship | Workday endDate 10-21, canApply true | 10-20 | **10** to endDate, **9** to the last safe evening. **Two stale resume bullets were cut today** (Stillman Exchange column, "sector views" line); the packet below now matches the attached page |
| 4 | TD Securities 2027 Invest in Success (Markets track) | **Now stated in the posting body:** "Application deadline: Wednesday, October 28, 2026 11:59 PM ET" (endDate 10-28). Resume **plus essay**, attached as a second document | 10-27 | **17** |
| 5 | Morgan Stanley 2026 Early Insights (Sales & Trading track) | **none stated** (page live 10-11, "graduating between December 2028 and June 2029"); 10-30 is an aggregator estimate | **10-16** (MS closed its UK edition early) | **19** to the estimate |

**New packets today, undated, outside the cap:** DV Trading F&O Trading Analyst Intern (78) and Group One Trading Analyst Intern (72, Chicago, decide relocation first). Both are in `drafts/`.

Workday `endDate` is the day the requisition disappears, not the last evening (les-00017).

---

# WHAT CHANGED TODAY: INSIGHT PROGRAMS ARE S&T-ONLY

Kenneth, 2026-10-11: *"I only want S&T related tracks for insight programs no IB unless the S&T track is
through that."* It is enforced in code (`bin/career/track_gate.py`), not by score: a blocked program cannot reach
this file, the undated block or `drafts/`, whatever it scores.

- **Off the queue:** William Blair Fast Track to IB (10-18) and Houlihan Lokey IB Insight Day (10-19). Both
  IB-only, both `killed`. Moelis Leadership Development Program (10-22, above the cap) is out too: Moelis is
  advisory-only. Packets stay in the role files as history; their review drafts retire.
- **On the queue, scoped:** TD and Morgan Stanley are bank-wide programs. Apply through the Markets / S&T track
  only. Both packets were edited today so no answer names IB as a choice.
- **Buy-side, OUTCRY's call, yours to overrule:** PGIM Credit **kept** (fixed-income desk at an asset manager,
  the "S&T in asset management" half of the compass). PGIM Real Estate and Point72 Academy Coffee Chats
  **dropped** (real-estate investing; fundamental equity research). Neither has a close date, so an overrule
  costs nothing. To overrule: set `track_call: keep`, `track_call_by: kenneth`, `status: open` in the role file.

---

# NEXT IN, ABOVE THE CAP

- Evercore ISI Equities S&T 2028 (90, drafted): 11-15.
- Evercore 2028 Strategic Advisory M&A Summer Analyst (88, drafted): 11-15. **This is an IB summer analyst seat,
  not an insight program**, so today's rule does not reach it as worded. Kenneth decides whether it stays.
- Kleiner Perkins Fellows (72, drafted): 2027-01-31.
- **Citi Early Identification, Markets track** (79, `unverified`, est. 10-23): the Markets req has never posted.
  One browser look at jobs.citi.com settles it.

---

# STILL OPEN FROM 10-10

- **Blackstone Future Leaders** closed 10-09 with `applied:` empty and no Gmail confirmation. **If you submitted it,
  set `applied: 2026-10-09` in the role file.**

---

# 1. New Enterprise Associates (NEA) - NEA Undergraduate Fellowship

**Employer:** New Enterprise Associates (NEA) · **Role:** NEA Undergraduate Fellowship (2027 cohort, spring semester) ·
**Closes 2026-10-16, 11:59pm PT** · **Time to submit: ~20 minutes** once you have the form open -
the answers below are written; the form itself has not been read.

**Apply at:** https://airtable.com/appZW1wQIX9ki0dUE/pagtT0idgPmbZyNSY/form (the "Apply here" link on neafellowship.com).

> **The form's questions were NOT read by hunter** - it is a JavaScript-rendered Airtable form and
> hunter does not drive a browser against application portals. The answers below cover the
> questions a venture fellowship form almost always asks. **Open the form first, spend one minute
> reading its questions, and paste the matching answers.** If it asks something not covered here,
> that is the only writing left.

**CV to attach: `Lionel, Kenneth Resume - AI FOUNDER.pdf`** from `C:\Users\lionelke\Downloads\resume-2026-08\`.
**ATS: PASS 2026-09-30, exit 0 - all five hard checks green (text layer 5,562 chars, 1 page, contact fields readable). Keyword coverage 6.7% - meaningless here: the only first-party text is a marketing homepage and FAQ ("fellows faq", "friday october"), not a job description. No keyword added.**

**Referral path:** none in CRM - `areas/network/contacts/` has no NEA or New Enterprise Associates
contact. Cold application.

### The strategy, in one line

NEA says it wants *"students who are involved in their campus venture and entrepreneurship
ecosystem or who have backgrounds in engineering, product, or design."* **He is both halves of
that "or".** Lead with the two companies and what he shipped; the fund work proves he can think
like an investor.

### Resume bullets - use as-is (all on the attached page)

- Founded Auctus Systems & Ops (Jan 2026), an AI implementation consultancy building custom software, automations and agent systems for operators across M&A, real estate, capital markets and consumer products.
- Shipped 8 working systems, including an M&A deal-origination platform, a real-estate distress-scoring engine and a client portal with Stripe billing, on Node, Python and Postgres.
- Founded Alt. Ego, a consumer identity-intelligence platform targeting a 2026 beta; own product strategy and go-to-market, and shipped a V1 web app whose LLM mentor schedules focus blocks and regenerates a user's weekly plan.
- Co-Vice President of the Hall Street Fund, Seton Hall's student-managed investment fund; run its speaker events, office visits and networking nights and authored the thesis behind a 200-share Merck allocation.
- Screened 300+ lower middle-market companies at Acquisition Network through CIMs and full financials; advanced 100+ to pre-LOI.

### Statement of interest - paste if the form asks "why NEA / why this fellowship" (~200 words)

I run two companies and co-lead a student investment fund, and the fellowship is the chance to see the decision from the investor's side of the table.

Auctus Systems & Ops is an AI implementation consultancy; I have shipped 8 working systems for it, including an M&A deal-origination platform and a multi-agent pipeline that has produced 970+ verified targets. Alt. Ego is a consumer identity-intelligence platform I am taking to a beta this year. Building both has taught me how long it takes to find a first customer, and how easy it is to mistake a busy pipeline for a real one.

NEA invests across technology and healthcare, from seed to IPO. I build in the first and research the second: as Co-Vice President of the Hall Street Fund, Seton Hall's student-managed fund, I wrote the healthcare thesis behind the fund's 200-share Merck position. The market map is where I would put both to work. I would start with AI tooling for lower middle-market operators and deal origination - the market I sell into at Auctus, and the one I saw from the buy side screening 300+ companies at Acquisition Network.

I study Mathematical Finance at Seton Hall and graduate in 2029.

Kenneth Lionel

### Short-answer bank - paste the ones the form asks

**Tell us about something you have built.**
The outbound engine behind Auctus. It is a multi-agent pipeline that sources prospects, verifies each record, and routes it to an outreach channel. The core is a deterministic evidence gate every record must pass before anyone can contact it, because a pipeline that looks full but is wrong costs more than an empty one. It has produced 970+ verified targets and moved 210+ into active outreach, on Next.js, Node and Postgres.

**Describe your involvement in the venture / entrepreneurship ecosystem.**
I founded two companies in January 2026: Auctus Systems & Ops, an AI implementation consultancy, and Alt. Ego, a consumer platform heading to beta. On campus I am Co-Vice President of the Hall Street Fund, where I run the speaker events, office visits and networking nights that bring practitioners to Seton Hall, and I work as a business analyst with Consult Your Community - the client work that led directly to founding Auctus. [Kenneth: if you are part of any Seton Hall founder or entrepreneurship programme, add one line here. NEA's first criterion is campus venture involvement and this answer is thin on it.]

**What is a market or company you would invest in, and why?**
[Kenneth: pick ONE company you would defend in an interview and write this yourself - hunter will not state facts about a startup it has not verified.] A market thesis you can defend from your own work, if the form allows it: AI-assisted deal origination for the lower middle market. At Acquisition Network I screened 300+ lower middle-market companies from CIMs, and most of the work was sorting, not judging - exactly the part software can take over. Tools that do that sorting well could sit in front of search funds and independent sponsors, and that is also the market map I would build first.

**Why you / what would you contribute?**
A builder's read in founder meetings. I have shipped 8 systems for my consultancy and I am still closing the gap between a working demo and a product someone depends on, so I know what to ask about it. Add the diligence habit from screening 300+ companies at an M&A sourcing firm, and a healthcare equity thesis from the student fund for NEA's other half.

**Hours / availability.**
The fellowship is about one day per week, remote. [Kenneth: confirm the honest number of hours you can give in the spring alongside both companies and your courses.]

**Sector for your market map (the fellowship's core deliverable).**
AI tooling for lower middle-market operations and deal origination. It is the market I sell into at Auctus, and I have seen its buyers from the other side at Acquisition Network.

### What's missing - you must supply

- **Read the Airtable form's questions first** - not captured by hunter.
- **The company pick** for the "what would you invest in" question, in your own words.
- **Honest spring hours** number.
- **LinkedIn / GitHub / personal site** links if the form asks.

---

# 2. Bracebridge Capital, LLC - 2027 Sophomore Winternship

**Bracebridge Capital - 2027 Sophomore Winternship · closes 2026-10-16 at 12:00 PM EST · ~30 minutes: two PDFs to save, one short answer to put in your own words.**

**Apply here:** https://job-boards.greenhouse.io/bracebridgecapital/jobs/4729561005 (Greenhouse, no account).

**CV to attach:** `Lionel, Kenneth Resume - S&T.pdf` from `C:\Users\lionelke\Downloads\resume-2026-08\` (the `cv_route`
pick). ATS 2026-10-09: hard checks PASS (5,692 chars; name, email, phone, LinkedIn parse; sections intact). Keyword
coverage is 50%. Every miss is a firm or format noun (bracebridge, boston, nbsp, presentations), so nothing was added.

### Form answers (13 fields, read from the boards API)

| Field | Answer |
|---|---|
| First / Last / Email / Phone | Kenneth / Lionel / lionelke@shu.edu / 917-703-1115 |
| Resume/CV | S&T PDF above |
| **Cover Letter (required, file)** | The letter below, saved as a PDF |
| **Transcript (required)** | ⚠ **YOURS:** unofficial transcript PDF from the Seton Hall portal (the same file LINK needs) |
| Expected undergraduate graduation date | **2029** |
| Willing and able to come to Boston Jan 4-8? | **Yes**. This takes the place of Five Rings LINK[0]; use LINK[1] or LINK[2] there. |
| Why are you personally interested in the Winternship at Bracebridge? (required) | The answer below, ⚠ **put in your own words** |
| EEO questions (voluntary) | Your choice |
| LinkedIn | https://linkedin.com/in/kenneth-lionel73 |
| Website | leave blank |

### Cover letter — paste into a doc, save as PDF, attach (~205 words)

> Dear Bracebridge Recruiting Team,
>
> This fall I built a model of the Federal Reserve's reaction function, and the most useful thing it produced was evidence against itself. It is an ordered logit fitted on 36 years of FOMC decisions and scored walk-forward across 233 scheduled meetings on point-in-time ALFRED data, with 84.6% directional accuracy against a 68.7% always-hold baseline. Then I tested it on the 196 meetings the fed funds futures strip covers. When the Fed actually moved, the strip caught 18.5 points more of those moves than my model did, at the same false-alarm rate. I published that result instead of the flattering one.
>
> The project left me with the question Bracebridge is built on: how a fixed-income book earns returns that don't depend on where rates go. I'd like to spend January 4-8 hearing your Portfolio Managers answer it.
>
> I'd bring two things to the group research project. I've done this kind of work in a team: in the Point72 equity research case study, four of us built a three-statement model, DCF and comps on Li Auto and delivered a Buy-rated pitch. And I've built trading mechanics rather than only studying them: a limit order book simulator with a market-making seat and an execution seat, calibrated against 1.2 million NASDAQ messages.
>
> Sincerely,
> Kenneth Lionel

### "Why are you personally interested?" — SPINE, rewrite in your own words before pasting (~115 words)

> The first reason is the strategy. Bracebridge invests in global fixed income but aims for returns uncorrelated with equity, interest-rate and FX markets, and I don't yet understand how a fixed-income fund does that. My own research tries to predict the Fed's next move. Your funds are built so they don't need that prediction to be right. I want to hear PMs explain the risk in their own areas, because that is the part I can't learn from public sources.
>
> The second is the group project. My best work so far, on our student fund's investment committee and in the Point72 case, came from teams that challenged each other's numbers. I'd like a week of that with people who do it professionally.

### What's missing — you must supply

1. **Unofficial transcript PDF** (required).
2. **The "why interested" answer in your own words.** The spine above is accurate; the voice should be yours.
   The posting also asks for "curiosity about international capital markets". The packet doesn't invent one. If you have a real one (EM rates, a foreign central bank you follow), add it in your own words.
3. **The cover letter as a PDF** (required file upload).
4. **Submit before 12:00 PM EST on Oct 16.** It closes at noon, not midnight.

---

# 3. PGIM (the asset management business of Prudential Financial, Inc.) - PGIM: 2027 Public and Private Credit, Sophomore Externship Program

### Header
**PGIM · 2027 Public and Private Credit, Sophomore Externship · WORKDAY POSTING ENDS 2026-10-21 (last safe evening 2026-10-20) · externship
January 5-7, 2027 · Newark, NJ.**
**Time to submit: ~15 minutes for the application itself.** It is a Workday form plus a resume
upload — **there are no essay questions.** The real cost is the **recorded video interview** that
follows, and that is pre-answered below so it does not become the reason this stalls.

### Where to apply
`https://pru.wd5.myworkdayjobs.com/Careers/job/Newark-NJ-USA/PGIM--2027-Public-and-Private-Credit--Sophomore-Externship-Program_R-124932-2`

### 🔑 Which three roles to spend the cap on

The requisition's only guidance is verbatim: *"Apply to up to three roles that best match your
interests and skills."* **See the correction box above — the season-wide framing this file used to
carry was not sourced.** Recommended priority, in order:

1. **PGIM: 2027 Public and Private Credit, Sophomore Externship Program** *(this file)* — his exact
   cohort, ends in Summer 2028 first-round interviews, closest to the compass.
2. **PGIM: 2027 Real Estate, Sophomore Externship Program** — same cohort window, same January 5-7
   dates, same Newark HQ, same conversion mechanic. See
   `roles/pgim-real-estate-sophomore-externship-2027.md`. **A second shot at the same building.**
3. **Prudential: 2027 Corporate, Finance Internship Program (FIP)** — a **paid Summer 2027
   internship** (7 June – 13 August 2027), deadline **2026-09-28**, feeding the Finance Leadership
   Development Program. See `roles/prudential-finance-internship-program-2027.md`.

**Lower priority:** the Actuarial and Risk Management internships. Both are eligible and neither is
on the compass; applying to them to feel busy is exactly the behaviour this board exists to prevent.

### CV variant + ATS result
**Attach `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.pdf`.**

**ATS: PASS (2026-09-08), exit 0.** All five hard checks green — text layer, name, email, phone,
LinkedIn all parser-readable; section structure intact.

### Tailored resume bullets

Drawn only from `bin/resume/content.py`. **Ordered to put fundamental analysis first, because that
is what a credit externship screens for.**

- **Screened 300+ lower middle-market targets** across manufacturing, automotive, transportation and
  legacy industrials, working through **CIMs, P&Ls and full financial statements to assess business
  quality, earnings durability and acquisition fit**; advanced 100+ to the pre-LOI stage.
- **Authored the thesis behind a 200-share allocation to Merck & Co.**, producing healthcare-sector
  equity research and pitching it to the Hall Street Fund's investment committee.
- **Develop sector views from company filings, sell-side estimates and macro data, and defend them
  against committee challenge.**
- **Publish equity and macro research on market-moving events — rate decisions, earnings and
  policy — on a weekly deadline** for the Stillman Exchange.
- **Co-Vice President, Hall Street Fund (student-managed investment fund)** — oversee the pitch
  process, set the agenda for general meetings, and interview incoming analysts alongside the
  Presidents.

### 🎥 The recorded video-interview bank — this is the actual work

PGIM states: *"Complete a first round video interview | If selected, you'll be invited to record
responses to a few interview questions."* **A recorded round is the highest-friction step in this
whole application and it is why people drop out.** These are the questions that format asks.
**Answers are written to be spoken, not read** — short sentences, no subordinate clauses.

**"Tell me about yourself."**
> I'm a sophomore at Seton Hall studying Mathematical Finance, graduating May 2029. I've spent the
> last year doing two things: fundamental analysis, and building. On the analysis side, I'm
> Co-Vice President of our student-managed investment fund — I wrote the healthcare thesis behind
> our Merck position and defended it to the investment committee. I also write equity and macro
> research every week for the campus business paper. On the building side, I founded an AI
> consultancy and shipped eight working systems. And as an investment banking intern at Acquisition
> Network I screened over 300 lower middle-market companies through their financials. That last one
> is why I'm applying here — I spent six months asking whether a business's earnings would hold up,
> and that's a credit question.

**"Why credit? Why PGIM?"**
> Honestly, because I came at it from the wrong side and it pointed me here. My analysis background
> is equity and M&A — Merck, ExxonMobil–Pioneer, lower middle-market screening. But the question I
> kept actually working on at Acquisition Network was earnings durability. Whether the cash flow
> survives a bad year. That's the credit question, and I'd rather learn it properly than keep
> approaching it sideways. PGIM specifically because it's a nine-hundred-billion-dollar public
> fixed income book and a hundred-billion private credit book in the same firm — I'd get to see
> both sides of the same borrower, which almost nowhere else offers. It's also in Newark, twenty
> minutes from my campus, which is not a reason but it is a fact.

**"Walk me through something you analyzed."**
> The Merck pitch. Healthcare sector, and I wrote the thesis behind a 200-share allocation for our
> fund. I built the view off company filings, sell-side estimates and macro data, then pitched it
> to our investment committee and defended it against their challenge — that's a room whose job is
> to find the hole in it. That part is the reason I'd want this. It's the first time I'd had a view
> of mine taken apart by people who knew more than I did, and I'd rather have that happen early and
> often than find out on a desk.
>
> ⚠ **KENNETH — ADD THE REAL OBJECTION THE COMMITTEE RAISED, IN ONE SENTENCE.** **The prior version
> of this answer invented one** — *"I under-weighted the patent cliff timing in the first draft, and
> got pushed on it."* **`patent cliff` appears in no source file on this box.** It was cut
> 2026-09-10, but **it had already been exported into `areas/career/drafts/`**, which is the folder
> you read and approve from. A recorded video answer cannot be retracted. **A real objection is
> worth more than the rest of this paragraph; an invented one is worth less than silence.**

**"Tell me about something you built."**
> The outbound engine for my consultancy, Auctus Systems and Ops. Sourcing, decision-maker
> verification, multi-channel routing — Next.js, Node and Postgres. It's produced over 970 verified
> New Jersey and New York targets and moved more than 210 into active outreach. The piece I'm
> proudest of is a deterministic evidence gate that scores and filters every lead before anyone can
> touch it. I built it because my early lists were full of records that looked right and weren't. I
> would rather have a small list I trust than a big one I don't — which I think is the same instinct
> credit work runs on.

**"What's a weakness?"**
> Almost everything I know about markets is self-taught. Nobody has ever checked my work against
> the standard it would actually be held to on a desk. So I can't yet tell the difference between a
> view that's good and a view that just sounds good to me. That's the specific reason I want an
> externship now rather than waiting a year.

**"Where do you see yourself?"**
> On a markets floor. I'd rather be somewhere the decision gets marked every day than somewhere I
> find out in three years whether I was right. Long term I want to be an investor. Short term I
> want to be the analyst who does the unglamorous half correctly.

### What's missing — Kenneth must supply
1. **Which of the three credit tracks to express interest in** if the form asks: **Private Credit**,
   **Public Credit — Research**, or **Public Credit — Portfolio Analysis**. Hunter's read is
   **Public Credit Research** (closest to the fundamental equity work he already does) with
   **Portfolio Analysis** second. **The Summer 2028 location differs by track** — Private Credit can
   land in Atlanta, Chicago, Dallas, San Francisco, LA, Minneapolis, Newark or New York; **Public
   Credit is Newark only.** That is a genuine life decision and it is his.
2. **Transcript**, if requested. 3.9, well clear of the stated 3.0.
3. **January 5-7, 2027 must be free.** That is inside winter break for most calendars but he should
   confirm against Seton Hall's academic calendar before applying, not after being selected.
4. **Confirmation that he is happy to spend one of three season keys here.** The cap is real.

### 🔍 Two ATS misses that are real, and are not being patched
Coverage is 26.7%. Most misses are proper nouns (`pgim`, `prudential`, `newark`, `externship`) and
are noise. **Two are not: `credit` and `portfolio`.**

**Neither is being added.** He has **no credit experience** — his research record is equity and M&A
— and `content.py` records that a *"support portfolio management"* bullet was **deliberately
removed** from the Hall Street Fund block because it overstated his role. **Writing either word back
onto the page to satisfy a parser would re-introduce a claim the resume's own author already
rejected as unsupported.** The gap is addressed in the video answers, where it is framed honestly as
the reason he is applying rather than as experience he already has.

---

# 4. TD Securities - 2027 Invest in Success Program (New York)

### TD Securities — 2027 Invest in Success Program (New York) · closes 2026-10-28 11:59 PM ET · ~15 min

**Time to submit, honestly:** ~15 min — Workday account (if he has no TD account yet) ~5, upload CV ~1, attach the essay as a second document ~2, the standard questions below ~5.

**Where to apply:** https://td.wd3.myworkdayjobs.com/TD_Bank_Careers/job/New-York-New-York/XMLNAME-2027-Invest-in-Success-Program--New-York-_R_1515362

> **Two rules from the posting, verbatim — get these right or the application is incomplete.**
> 1. Eligibility: *"Sophomores currently enrolled in a bachelor's degree program (Class of 2029). Must be authorized to work in the U.S."* — he is Class of 2029 and authorized; no conflict.
> 2. The essay is NOT a text box: *"please attach as secondary document under 'Resume/CV' to application."* Save the essay below as a PDF and attach it as a second file in the Resume/CV slot.

**What it is:** two days in TD Securities' NYC office, January 19 & 20, 2027 — IB and Global Markets (Fixed Income and U.S. Equities). Selected students get *"guaranteed on-site interviews for TD Securities' 2028 U.S. Summer Analyst Program."* That interview is the whole point: it is his Summer 2028 cycle.

#### CV to attach
`Lionel, Kenneth Resume - S&T.pdf` (role `cv_variant: S&T`). ATS gate 2026-10-07: **hard checks PASS** (text layer, name, email, phone, LinkedIn all read back). Keyword coverage 53.3%. Real gap, not patched: `sales`, `fixed income` read as missing because he has never worked a desk. That gap is closed honestly in the essay (the D2D sales line, the investment-committee line), not stuffed into the CV.

#### Resume bullets, re-angled for this posting (reference — the attached S&T PDF already carries these; use them if a form asks for an experience summary)
- Built an ordered-logit model of the Federal Reserve's reaction function in Python, fit on 36 years of decisions and scored walk-forward across 233 meetings: 84.6% directional accuracy against a 68.7% always-hold baseline. Benchmarked it against the fed funds futures strip rather than a baseline it could beat, and published the loss: the market prices moves 18.5 points better at equal false-alarm cost.
- Built a two-sided limit order book simulator in TypeScript and calibrated it against 1.2 million messages of NASDAQ order-book data; the tape falsified 5 parameters, and the corrected model passes 59 of 60 stylized-fact checks.
- Investment Banking Intern, Acquisition Network: screened 300+ lower middle-market targets through CIMs, P&Ls and full financial statements; advanced 100+ to the pre-LOI stage.
- Co-Vice President, Hall Street Fund (Seton Hall's student-managed investment fund): oversee the fund's pitch process and defend sector views against the investment committee; authored the thesis behind a 200-share allocation to Merck & Co.

#### Essay — attach as a PDF (prompt: "In 300 words or less, please share how this program would benefit your career advancement.")

Last month a model I built lost to the fed funds futures market, and I published the loss.

The model is an ordered-logit read of the Fed's reaction function, fit on 36 years of decisions and scored walk-forward across 233 meetings. It called direction correctly 84.6% of the time against a 68.7% always-hold baseline. The futures strip still priced moves 18.5 points better at equal false-alarm cost. I wrote that down instead of quietly picking an easier benchmark, because a market view that is never graded against the market is not a view.

I took the same approach with a limit order book simulator I calibrated against 1.2 million messages of NASDAQ order-book data. The real tape falsified five of my parameters, and I rebuilt around what it showed.

That is the half of Sales & Trading I can practise alone. The other half I have practised in person: direct door-to-door sales, where a weak pitch gets a closed door. And as Co-Vice President of Seton Hall's student-managed fund, I oversee our pitch process and defend sector views against our investment committee.

I also worked as an investment banking intern at Acquisition Network, screening 300+ lower middle-market targets and advancing 100+ to pre-LOI. It taught me how slowly a deal moves, and that I want the faster feedback of markets.

What I have never had is a conversation with people who do this for a living about which desk fits how I think: rates, where my Fed work lives, or the electronic and ETF trading my order book models. Invest in Success gives me those conversations in TD's New York office before the 2028 Summer Analyst cycle, and the chance to earn the on-site interview that follows.

> **The essay is 287 words against a 300 cap.** Any added sentence beyond 13 words means cutting one.

> **The optional second half of the prompt is his call, not hunter's.** The posting adds: *"Please add, if relevant to you, if you have experienced life situations in which opportunities were diminished significantly by factors outside of your control..."* Hunter has no facts on this and will not write one. If it applies to him, he adds two honest sentences inside the 300-word cap; if not, he leaves it out. Leaving it out costs nothing.

#### Short-answer bank (standard TD Workday questions)
- **Are you legally authorized to work in the U.S.?** Yes.
- **Will you now or in the future require sponsorship?** No.
- **School / degree / graduation:** Seton Hall University, Stillman School of Business — B.S. Mathematical Finance — expected May 2029.
- **Class year:** Sophomore, Class of 2029.
- **GPA:** 3.9 / 4.0.
- **Area of interest (if asked to choose):** Global Markets (Sales & Trading). If it asks for a second, pick the other Global Markets desk (Fixed Income or U.S. Equities), not Investment Banking (S&T-only rule, 2026-10-11).
- **How did you hear about the program?** Answer truthfully. If his only route was the Workday link in this packet: "TD Securities careers site."

#### Referral angle
`areas/network/contacts/reid-noch.md` — **Vice President, Sales & Trading, TD Securities**, status cold, priority high. Same firm, same division as his target. Second path: `sergio-ferreira.md` (Equity Research Associate, TD Securities). **Extro's queue is saturated (20+ unsent), so one ask only: Reid Noch**, and only after the application is in — a note that says "I just applied to Invest in Success" is a better first touch than a cold ask. Handed to extro; hunter drafts no outreach.

#### What's missing — only Kenneth can supply
1. A TD Workday account (create it himself; hunter never creates accounts).
2. The decision on the optional adversity sentence above.
3. The essay saved as a PDF to attach in the Resume/CV slot.

---

# 5. Morgan Stanley - Morgan Stanley 2026 Early Insights Program

### Header
**Morgan Stanley · Morgan Stanley 2026 Early Insights Program (US, virtual) · program dates November 2nd and November 5th, 5:30pm ET.**
**Close date: none stated on the first-party page.** 2026-10-30 is an aggregator estimate (ProspectRock). Morgan Stanley closed
its UK 2026 edition early "due to exceptionally high demand." **Register by 2026-10-16** and that risk is gone.
**Time to submit: ~12 min.** Create the tal.net account, upload the S&T PDF, and paste from below whatever the form asks.

> **Confirm before you type anything.** The opp title must read **"Morgan Stanley 2026 Early Insights Program"**, opp **22166**,
> eligibility *"second-year undergraduate students graduating between December 2028 and June 2029"*. If it reads "Early Insights
> **Series**" (opp 20971), you are on the UK page, which is closed. Leave it and use the link below.

### Where to apply
https://morganstanley.tal.net/vx/lang-en-GB/mobile-0/brand-2/candidate/so/pm/1/pl/2/opp/22166-Morgan-Stanley-2026-Early-Insights-Program/en-GB

### CV variant + ATS result
`C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`. ATS 2026-10-10: **hard checks pass** (text layer,
contact block first, name first, sections intact). The keyword report is meaningless here because the tal.net page text is mostly page chrome.

> **Hunter has not read the registration form.** Hunter does not open application portals. The answers below cover what Early
> Insights forms usually ask. Paste the ones the form actually asks and skip the rest.

### Tailored resume bullets: for any free-text "experience" box (all four are on the attached page)
- Built an ordered-logit model of Federal Reserve policy decisions, fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings: 84.6% directional accuracy against a 68.7% always-hold baseline. Benchmarked it against the fed funds futures strip and published the loss.
- Built a two-sided limit order book simulator in TypeScript, calibrated against 1.2 million messages of NASDAQ order-book data. The real tape falsified 5 parameters, and the corrected model passes 59 of 60 stylized-fact checks across six names.
- Investment Banking Intern (Deal Sourcing), Acquisition Network: screened 300+ lower middle-market targets and advanced 100+ to the pre-LOI stage.
- Co-Vice President, Hall Street Fund (student-managed investment fund): oversee the pitch process and interview incoming analysts. Authored the healthcare thesis behind the fund's 200-share Merck & Co. allocation.

### Statement: "Why are you interested in this program?"
I want to see how a trading desk prices what I have only been able to model from outside it. This fall I built an ordered-logit model of FOMC decisions and scored it walk-forward across 233 meetings. It reached 84.6% directional accuracy, against 68.7% for always predicting a hold. Against the fed funds futures strip it lost, by 18.5 points at equal false-alarm cost, and I published the loss. I also built a limit order book simulator calibrated to 1.2 million NASDAQ order-book messages, and the real data falsified five of my parameters. That is why I am applying for Sales & Trading. My deal-sourcing internship at Acquisition Network taught me how slowly a deal moves, and that I want the faster feedback of markets. I am a Mathematical Finance sophomore at Seton Hall and Co-Vice President of the Hall Street Fund.

### Short-answer bank
**Which business area interests you most?** Sales & Trading. Both of my independent projects are markets questions: Fed decisions and order-book behavior. *(If the form forces a second choice, pick the nearest markets-side option it offers. Investment Banking and Global Capital Markets are off the table under the 2026-10-11 S&T-only rule.)*

**Describe a market topic you have been following (≤100 words).** What a rules-based model of the Fed can and cannot see. I fitted one to 36 years of FOMC decisions. Scored walk-forward, it gets 84.6% of directional calls right, against 68.7% for always predicting a hold. The fed funds futures strip still beats it by 18.5 points at equal false-alarm cost. I don't yet know what the market is pricing that the model misses. That is the first thing I would ask a rates trader.

**How did you hear about the program?** Answer this one yourself, honestly. Hunter cannot know it.

**Expected graduation:** May 2029. **Major:** BS Mathematical Finance, Stillman School of Business. **GPA:** 3.9 / 4.0.

**Anything else you'd like us to know? (only if asked)** I founded Auctus Systems & Ops, an AI implementation consultancy, and have shipped eight working systems for it, including deal origination and distress scoring.

**Prep, not paste:** the agenda includes a case study. One 20-minute `belfort` drill before 11-02 covers it.

### Referral path
None usable. `areas/network/contacts/cheryl-glory.md` (Morgan Stanley & Co. LLC, Seton Hall '91) is **claimed by pirate** for a Hall Street Fund speaker ask, and she is not a recruiter. Do not route a registration through her. Extro is not asked to draft anything.

### What's missing: Kenneth must supply
- **Human-only:** create the tal.net account, confirm the opp title and number (above), answer "how did you hear", the EEO and work-authorization fields, and click submit.
- **Read on the form, not here:** the actual question set. Anything not covered above is new. Note it in one line in this file so the next pass can answer it.
- **Possibly requested:** an unofficial transcript or a current GPA. The 2025 edition asked for the GPA.

---

<!-- UNDATED-SURFACE:START -->

# THE UNDATED QUALIFIERS — 21 roles the deadline sort CANNOT see

*Generated by `bin/career/undated.py` (Class C, deterministic, $0) — 2026-10-11.*

**These are NOT queue items and they do not count against the cap of five.** Every row is
`status: open`, scores **≥70**, and publishes **no close date**, so `queue_query.py` — which
sorts by deadline — can never rank one. They were printed to stdout and rendered nowhere.

> **What that cost, measured:** Houlihan Lokey R3535 (**87**, the highest-scoring undated
> role on this board) and Optiver Quantitative Intern (**80**) both died unsurfaced in the
> week of 2026-09-21. Both had finished packets. Neither was ever ranked, because neither
> had a date. This block is the fix.

**Ranked by score, then by staleness** — an undated role's only real urgency is *decay
risk*: it can close with no announcement. `stale` is days since a pass last opened the file
and wrote down what it found. **A high score nobody has looked at in three weeks is the
dangerous row**, and the sort says so.

| # | Score | Stale | Employer — role | Lane | Closes | Packet | Resume |
|---|---|---|---|---|---|---|---|
| 1 | **91** | 10d | Quadrillion Labs — Software Engineering Intern (Summer 2027) | `ai` | (empty) | ✅ ready | AI FOUNDER |
| 2 | **89** | 2d | Graham Capital Management, L.P. — 2027 Graham Capital Summer Internship – CT … | `s-and-t` | (empty) | ✅ ready | S&T |
| 3 | **87** | 2d | Loop Capital Markets LLC — Taxable Sales & Trading 2027 Summer Intern | `s-and-t` | (empty) | ✅ ready | S&T |
| 4 | **84** | 0d | Garda Capital Partners — Trading Analyst Intern, Rates | `s-and-t` | rolling | **none** | BUYSIDE-SELLSIDE |
| 5 | **83** | 0d | Five Rings LLC — LINK 2027: Software Development Intensive Program | `s-and-t` | (empty) | ✅ ready | S&T |
| 6 | **83** | 0d | Susquehanna International Group (SIG) — Discovery Program: Capital Markets (O… | `s-and-t` | (empty) | ✅ ready | S&T |
| 7 | **82** | 12d | T. Rowe Price — Equity Research Internship Opportunity - Summer 2027 | `s-and-t` | (empty) | **none** | BUYSIDE-SELLSIDE |
| 8 | **82** | 12d | Verition Fund Management LLC — 2027 Investment Internship (US) | `s-and-t` | (empty) | **none** | BUYSIDE-SELLSIDE |
| 9 | **82** | 10d | Lazard Asset Management LLC — 2027 Portfolio Manager Summer Internship | `s-and-t` | rolling | ✅ ready | BUYSIDE-SELLSIDE |
| 10 | **82** | 0d | Garda Capital Partners — Trading Analyst Intern, Credit | `s-and-t` | rolling | **none** | BUYSIDE-SELLSIDE |
| 11 | **81** | **19d ⚠** | Mercatus Center at George Mason University — Emergent Ventures | `founder-edge` | (empty) | ✅ ready | AI FOUNDER |
| 12 | **80** | **19d ⚠** | HOF Capital — Venture Capital Investment Intern Fall 2026 | `pe-vc` | rolling | ✅ ready | AI FOUNDER |
| 13 | **78** | **19d ⚠** | Simular — GTM Intern, Growth Operations | `sales` | (empty) | ✅ ready | SALES |
| 14 | **78** | 0d | DV Trading, LLC (DV Securities) — Futures & Options Trading Analyst Intern - … | `s-and-t` | (empty) | ✅ ready | BUYSIDE-SELLSIDE |
| 15 | **75** | **19d ⚠** | Contrary (Contrary Capital) — Venture Partner | `pe-vc` | (empty) | ✅ ready | AI FOUNDER |
| 16 | **74** | **19d ⚠** | Revise Robotics — Business Development Intern – Summer/Fall 2026 | `sales` | (empty) | ✅ ready | SALES |
| 17 | **74** | 10d | Rilla — Generalist Intern, 2027 | `sales` | (empty) | ✅ ready | SALES |
| 18 | **72** | **19d ⚠** | Auctor — Software Engineering Intern | `ai` | (empty) | ✅ ready | AI FOUNDER |
| 19 | **72** | 0d | Group One Trading, LP — Trading Analyst Intern | `s-and-t` | (empty) | ✅ ready | BUYSIDE-SELLSIDE |
| 20 | **71** | 6d | Anysphere, Inc. (Cursor) — Cursor Ambassadors | `founder-edge` | rolling | ✅ ready | AI FOUNDER |
| 21 | **70** | **19d ⚠** | Junior (Junior AI) — Software Engineering Intern — Fall 2026 | `ai` | (empty) | ✅ ready | AI FOUNDER |

**7 row(s) have not been re-verified in 14+ days.** That is the Houlihan Lokey shape —
a good role, a finished packet, and nobody checking whether the page still exists:

- **Mercatus Center at George Mason University** (81, 19d stale) — `areas/career/roles/emergent-ventures.md`
- **HOF Capital** (80, 19d stale) — `areas/career/roles/hof-capital-vc-investment-intern.md`
- **Simular** (78, 19d stale) — `areas/career/roles/simular-gtm-intern-growth-ops.md`
- **Contrary (Contrary Capital)** (75, 19d stale) — `areas/career/roles/contrary-venture-partner.md`
- **Revise Robotics** (74, 19d stale) — `areas/career/roles/revise-robotics-bd-intern.md`
- **Auctor** (72, 19d stale) — `areas/career/roles/auctor-swe-intern.md`
- **Junior (Junior AI)** (70, 19d stale) — `areas/career/roles/junior-swe-intern-fall-2026.md`

**4 row(s) score ≥70 and carry NO packet:** `garda-rates-trading-analyst-intern-s2027`, `t-rowe-price-equity-research-intern`, `verition-investment-internship-2027`, `garda-credit-trading-analyst-intern-s2027`. A `## Packet` heading is not a packet —
the `packet:` field is what this reads.

**How to use this block.** Work the five dated items first — they expire. When a slot clears,
pull the top row here whose packet reads `✅ ready`; its full packet is in its role file and
its review draft is at `areas/career/drafts/<slug>.md`. **Nothing here is inlined on purpose:**
the five dated packets stay inline because they are today's work, and reproducing eighteen more
would turn the action file back into the wall of text that produced 0 sent from 23 drafted.

<!-- UNDATED-SURFACE:END -->
