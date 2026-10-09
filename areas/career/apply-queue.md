---
area: career
owner: hunter
generated: 2026-10-09
method: packets extracted VERBATIM from areas/career/roles/ (## Packet section) - order and cap from bin/career/queue_query.py; the undated section is produced by bin/career/undated.py. Neither is hand-assembled.
cap: 5
---

# Apply queue

**Five live items. Packets inline and complete. Ordered by close date, soonest first.**
Kenneth submits every one of these himself. Nothing here has been or will be auto-submitted.

```queue-manifest
blackstone-future-leaders
nea-undergraduate-fellowship
bracebridge-capital-sophomore-winternship-2027
william-blair-fast-track-investment-banking-2026
houlihan-lokey-ib-insight-day-2026
```

---

# THE COUNTDOWN - UPDATED 2026-10-09 ~10:30 ET

**Days left are computed from 2026-10-09 and appear only in this table.** All five close within 10 days.

| # | Item | Closes | Days left | Score | CV | Time to submit |
|---|---|---|---|---|---|---|
| **1** | **Blackstone - 2026 US Future Leaders Program** | 2026-10-09 11:59PM EST | **0 (TONIGHT)** | 86 | S&T | ~15 min form + ~45 min Pymetrics games and digital interview, all done BY the deadline |
| **2** | **NEA - Undergraduate Fellowship (Spring 2027)** | 2026-10-16 11:59pm PT | **7** | 82 | AI FOUNDER | ~20 min |
| **3** | **Bracebridge Capital - 2027 Sophomore Winternship** | 2026-10-16 **12:00 PM EST (noon)** | **7** | 80 | S&T | ~30 min: cover letter PDF, transcript, one short answer in your own words |
| **4** | **William Blair - Fast Track to Investment Banking (Fall 2026)** | 2026-10-18 EOD | **9** | 77 | IB | ~25 min + pre-interview assessment (unlocks after submit, length unknown) |
| **5** | **Houlihan Lokey - 2026 Investment Banking Insight Day** | 2026-10-19 (Workday drop: treat **10-18** as the last evening) | **10** (9 to the safe date) | 82 | IB | ~15 min form + the essay, which is yours to write (~30-45 min; HL asks for no AI) |

**Total: ~2.5 hours for all five. Blackstone closes TONIGHT and the Pymetrics games are the long pole: start them first.**
The Blackstone packet below says "do the written part this week and the assessments the week after". That line was
written on 09-19. Today it means: everything, this evening, assessments first.
Bracebridge closes at **noon** on the 16th, not midnight. Do it before NEA, which closes the same day.

**Re-verified first-party this pass (2026-10-09 ~10:30 ET), plain HTTP and public JSON only:**
- **Blackstone:** Workday CXS req 45140, canApply true, no endDate set, eligibility unchanged. **Live.**
- **Piper Sandler Equity S&T: confirmed gone.** Piper's Workday index lists 15 Summer Internship postings, R-100702 is not
  one of them, and the direct req returns 403. It stays `closed` with `applied:` empty.
- **NEA:** neafellowship.com rendered statically today: "Applications are open until Friday, October 16 at 11:59pm PT".
  This is the first first-party read of the date since 10-07.
- **Bracebridge:** Greenhouse API, "DEADLINE TO APPLY: October 16, 2026 at 12PM EST".
- **William Blair:** Greenhouse API (updated 10-08), "Apply Before EOD October 18th".
- **Houlihan Lokey:** Workday CXS R3628, canApply true, **endDate 2026-10-19, Workday's own counter reads "9 days left"**.

> **The Workday endDate is when the posting disappears.** Piper's endDate was 10-09, and the req was gone by
> 01:07 ET on 10-09. Houlihan Lokey (endDate 10-19), PGIM (10-21) and TD (10-28) all set the endDate to the stated close
> day. So the real last evening for each is the day before: **HL 10-18, PGIM 10-20, TD 10-27.** Blackstone has no
> endDate set, so its posting text ("11:59PM EST") governs.

---

# NEXT IN, ABOVE THE CAP

| Role | Closes | Days left | Score | Packet | Why deferred |
|---|---|---|---|---|---|
| **PGIM - 2027 Public and Private Credit, Sophomore Externship** | 2026-10-21 (Workday drop: submit by **10-20**) | 12 | 87 | drafted, reviewed | Cap. Takes Blackstone's slot after tonight. Newark, NJ. Re-verified today. |
| **Moelis - 2026 Leadership Development Program, New York** | 2026-10-22 11:55pm ET | 13 | 82 | drafted, reviewed | Cap. Re-verified today. The Suited assessment is his; two sentences need his confirmation. |
| **Citi - Early Identification (Fall 2026)** | 2026-10-23 11:59 PM ET | 14 | 79 | **none - blocked** | Markets-track req still not posted. Today's Citi Workday search did not surface ANY Early ID req, including yesterday's Corporate Banking NY req. Close date rests on the 10-08 read. |
| TD Securities - 2027 Invest in Success (NY) | 2026-10-28 (Workday drop: submit by **10-27**) | 19 | 88 | drafted | Outside 14 days. Re-verified today. |
| **Morgan Stanley - 2026 Early Insights Program** (NEW TODAY) | **2026-10-30, ESTIMATED** | 21 | 87 | **none** | See below. |
| Evercore ISI Equities S&T / Evercore SA (2028) | 2026-11-15 | 37 | 90 / 88 | drafted | Outside 14 days. S&T re-verified today. |
| Kleiner Perkins Fellows | 2027-01-31 | 114 | 72 | drafted | Bay Area summer yes/no still open. |

> **Morgan Stanley posted its US 2026 Early Insights Program on its own board** (tal.net opp 22166): *"open to
> second-year undergraduate students graduating between December 2028 and June 2029"*, with Sales & Trading named as a
> track. It runs virtually on **November 2 and November 5, 5:30pm ET**. **The page states no registration deadline.**
> 10-30 is an aggregator's figure, so it is labelled estimated. Morgan Stanley closed its UK edition early "due to
> exceptionally high demand". This is the cheapest compass-line action on the board: a registration, not an essay.
> It has no packet because this pass builds none (see below), and because hunter has not read the form's fields.
> Apply at: https://morganstanley.tal.net/vx/lang-en-GB/mobile-0/brand-2/candidate/so/pm/1/pl/2/opp/22166-Morgan-Stanley-2026-Early-Insights-Program/en-GB
> with `Lionel, Kenneth Resume - S&T.pdf`.

**Undated, from the small-firm sweep (see the undated surface at the bottom; no close date, so never auto-queued):**
- **Graham Capital 2027 Summer Internship, CT/NYC (89).** The highest-value submit from the sweep. Eligible as written
  ("completed at least two (2) years of undergraduate studies"), no essays, ~15 min. Its URL moved hosts today and was
  re-verified at job-boards.greenhouse.io/grahamcapitalmanagement/jobs/4721074005.
- **Loop Capital Taxable S&T 2027 Summer Intern, NY (87).** One opening; "rising college Junior or Senior in Summer of 2027".
- **Five Rings LINK 2027 (83).** "current sophomores", NYC, Jan 11-15 or Aug 9-13 (Jan 4-8 clashes with Bracebridge).

---

# OUT OF THE QUEUE / OFF THE BOARD TODAY

- **Piper Sandler - 2027 Equity Sales & Trading (83)** has been `closed` since 01:07 ET, and the 10:30 ET re-check
  confirmed it. If you submitted before it came down, set `applied:` in the role file.
- Bain (10-05) and Deutsche Bank (10-07) closed earlier this week with `applied:` empty.

---

# BUILT THIS PASS: NOTHING, ON PURPOSE

**Zero packets built or rebuilt.** les-00015: when the top item closes within 24 hours unsubmitted, the pass builds no
new packets. Blackstone closes tonight and `applied:` is empty. Inventory is not the constraint: dozens of open roles
already carry drafted packets, and `applied:` is set on only two files on the whole board, Goldman Emerging Leaders
(2026-10-04) and the Jane Street Bridge notification signup.

What this pass did instead: re-verified the five queue items and four of the next-in items first-party, promoted
Morgan Stanley Early Insights, and triaged the sweep's 49 net-new postings. 1 entered as `watch` (Bracebridge
Investment Operations, 61), 2 were already on the board (TransMarket), and **46 were killed with reasons** in
`state.md`.

**Open roles scoring >=70 with no packet:** Morgan Stanley Early Insights (87; les-00015 hold, form unread), Citi
Early ID (79; Markets req not posted), DV Trading F&O Analyst (78) and Group One Trading Analyst (72) (les-00015 hold,
undated). T. Rowe (82) and Verition (82) are `drafted-stale` for the Stillman citation. Rebuild after the first
submission.

**Referral:** extro is saturated, so there are no new asks. The CRM's only Morgan Stanley name (`cheryl-glory.md`) is a
cold, sourced registered representative, not a path, and a registration doesn't need one.

---

# 1. Blackstone - 2026 US Future Leaders Program

_Source: `areas/career/roles/blackstone-future-leaders.md`, ## Packet, verbatim. CV: **S&T**. Closes 2026-10-09 11:59PM EST._

**Employer:** Blackstone Inc. · **Role:** 2026 Blackstone US Future Leaders Program ·
**Closes 2026-10-09, 11:59PM EST** · **Time to submit: ~35 minutes of writing, plus ~45 minutes
of assessments that cannot be done in the same sitting — see the box.**

**Apply at:**
https://blackstone.wd1.myworkdayjobs.com/Blackstone_Campus_Careers/job/New-York/XMLNAME-2026-Blackstone-US-Future-Leaders-Program_45140

**CV to attach: `Lionel, Kenneth Resume - S&T.pdf`** from
`C:\Users\lionelke\Downloads\resume-2026-08\`. **ATS: PASS 2026-09-19, exit 0** — all five hard
checks green (text layer 5,179 chars/1 page; name, email, phone, LinkedIn all parser-readable).

> **⚠ The keyword report on this one is NOT all noise, and the posting says why.** Blackstone
> states in the requisition: *"Please note that we use an AI resume screening tool to help with the
> initial review of applications."* Coverage is **13.3%**, and while most misses are proper nouns
> (`blackstone`, `future leaders`) or boilerplate (`duties responsibilities`, `status`), **four are
> substantive: `alternative asset`, `asset manager`, `blackstone funds`, `marketing`.** Those are
> the firm's own self-description. **They are still not being added to the resume, because he has
> never worked in alternatives and writing the words onto the page to satisfy a parser is
> fabrication under ROLE-SPEC.** The gap is closed below, in the answers, where it can be closed
> truthfully — the "why financial services" answer now names credit and private equity explicitly.

**Eligibility, verbatim from the requisition retrieved 2026-09-19:** *"Blackstone's Future Leaders
Program is open to current sophomores graduating between Fall 2028 – Spring 2029"* and
*"Anticipated graduation date: Fall 2028 – Spring 2029."* **He is a current sophomore graduating
May 2029. This programme names his class in its own eligibility line.**

> ### ⚠ START THIS BEFORE YOU NEED TO. THE DEADLINE IS NOT THE WORK.
> Verbatim from the posting: *"Complete all steps in the application process, inclusive of
> Pymetrics Games and Digital Interview by the application deadline"* and *"your application is
> not considered complete until all steps above have been actioned."*
> **Pymetrics is ~25–30 minutes of timed cognitive games; the digital interview is recorded video
> responses. Neither can be rushed on the last evening**, and a Workday application sitting
> incomplete at 11:59PM on October 9 is the same as not applying.
> **Do the written part this week and the assessments the week after.**

### Resume bullets — use as-is

- **Co-Vice President, Hall Street Fund** (student-managed investment fund) — oversee the fund's
  pitch process and general-meeting programming, and interview incoming analysts alongside the
  Presidents; produce healthcare-sector equity research and **authored the thesis behind a
  200-share allocation to Merck & Co.**
- **Investment Banking Intern — Deal Sourcing, Acquisition Network** — **screened 300+ lower
  middle-market targets** across manufacturing, automotive, transportation and legacy industrials
  via CIMs, P&Ls and full financial statements; **advanced 100+ to the pre-LOI stage.**
- **Point72 Case Study (Oct 2025)** — built a three-statement model, DCF and comparable company
  analysis on Li Auto Inc. in a four-person team and delivered a Buy-rated pitch.
- **Founder, Auctus Systems & Ops** — AI implementation consultancy for NJ/NY small and
  mid-market businesses; architected and shipped the outbound system end to end
  (**970+ verified targets**); has shipped eight working systems to date, including an M&A
  deal-origination platform and a client portal with Stripe billing.
- **BS Mathematical Finance, Seton Hall University**, GPA **3.9/4.0**, expected **May 2029** —
  current sophomore.

### "Why are you interested in financial services?" — paste

> Because I have spent the last year doing two versions of the same work and I want to do the
> harder one. At Acquisition Network I screened over 300 lower middle-market companies through
> CIMs, P&Ls and full financials and moved 100-plus to pre-LOI — deciding, fast and on incomplete
> information, whether a business's earnings would hold. At the Hall Street Fund I produce
> healthcare-sector equity research and wrote the thesis behind our 200-share Merck position, then
> defended it to the investment committee.
>
> Those two taught me I like the judgment part more than the building part, which surprised me,
> because I also run an AI consultancy and I am reasonably good at that. The difference is that in
> my own company I decide what "right" means. In markets, someone else already decided, and you
> find out.
>
> What draws me to Blackstone specifically is that the judgment call is made on assets that do not
> reprice every day. In credit and in private equity you underwrite a business, you are illiquid
> for years, and you cannot be rescued by the tape being kind to you — which means the diligence
> has to carry the whole weight. I have only ever done that on lower middle-market companies where
> being wrong cost an hour. I want to see it done where being wrong costs real money.

### "Tell us about yourself" / the video interview — the spine, don't memorise it

> Three things, and I would keep them in this order.
>
> **One: I am a Mathematical Finance sophomore at Seton Hall with a 3.9, and I have been on both
> sides of a deal this year.** Deal sourcing at Acquisition Network — over 300 companies screened,
> 100-plus to pre-LOI. Equity research at our student-managed fund, where I wrote the Merck thesis
> and defended it to the investment committee.
>
> **Two: I run two companies, and the relevant part is what building one taught me about evidence.**
> Auctus is an AI implementation consultancy. I built its outbound engine myself — over 970 verified
> targets — and the piece I care about is the gate that scores and filters every record before
> anyone may contact it. I built that because my early lists were full of entries that looked right
> and were not. I would rather have a smaller set I trust than a large one I do not.
>
> **Three: what I do not have.** I have never seen institutional underwriting up close. My feedback
> loops are all long and all my own — my consulting work tells me whether I was right in a quarter,
> my equity thesis in years. I want to be somewhere the standard is not mine.

### The video-interview note — ⭐ read this before recording

**Answer as a sophomore who has done unusual things, not as an executive.** The failure mode on a
recorded interview is over-polish: rehearsed cadence reads as coached, and the whole point of your
profile is that it is not the standard one. **Say "I built" in plain past tense and stop talking.**
Two takes maximum — the third is always worse.

**One thing to have ready, because the programme is three days of exposure to Blackstone's
businesses:** be able to name which of them you want to see and why. Real estate, private equity,
credit, infrastructure, life sciences, growth, secondaries, hedge fund solutions. **"Credit,
because underwriting downside is the part I have actually practised" is a better answer than any
version of "all of them."**

### Referral path — read this honestly, it is NOT a warm intro

The CRM holds two Blackstone names: **`areas/network/contacts/ben-steiner.md`** (Principal) and
**`areas/network/contacts/mark-janiak.md`** (AVP). **Neither is a referral path today.** Both are
`status: cold`, `entry: sourced`, with no email, no LinkedIn URL, no recorded contact and
`last_touch` empty; mark-janiak's `planned_first_touch` is **2026-12-10**, which is two months
after this deadline and a week after the programme itself ends.

> **They are sourced names, not relationships. This application goes in cold and should be written
> to stand on its own.** Warming either of them is extro's lane and a separate clock.

### What's missing — you must supply

1. **A Workday account.** Hunter does not create accounts, ever. **You create it; you submit.**
2. **The Pymetrics + Digital Interview time.** See the box above. **This is the real cost of this
   application and it is not writing.**
3. **December 1–3 availability, in its entirety.** Verbatim: *"Available to attend the program in
   New York in its entirety from Tuesday, December 1 through Thursday, December 3."* Check it
   against finals **before** you apply, not after.

---

# 2. NEA - Undergraduate Fellowship (Spring 2027)

_Source: `areas/career/roles/nea-undergraduate-fellowship.md`, ## Packet, verbatim. CV: **AI FOUNDER**. Closes 2026-10-16 11:59pm PT._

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

# 3. Bracebridge Capital - 2027 Sophomore Winternship

_Source: `areas/career/roles/bracebridge-capital-sophomore-winternship-2027.md`, ## Packet, verbatim. CV: **S&T**. Closes 2026-10-16 12:00 PM EST._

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

# 4. William Blair - Fast Track to Investment Banking (Fall 2026)

_Source: `areas/career/roles/william-blair-fast-track-investment-banking-2026.md`, ## Packet, verbatim. CV: **IB**. Closes 2026-10-18 EOD._

### Header
**William Blair · Fast Track to Investment Banking - Fall 2026 Event · apply before EOD 2026-10-18** (stated in the posting). In person, Chicago HQ, **Thu 2026-11-19 to Fri 2026-11-20**, and it ends in **final-round interviews for the 2028 IB Summer Analyst program**, "should you apply to the summer analyst role".
**Time to submit: ~25 minutes for the application, then a pre-interview assessment of unknown length** that unlocks after submission. The application questions are not visible before the form, so the answers below cover the questions this kind of application asks. Trim to the box.

### Where to apply
https://www.williamblair.com/Careers/job-description?gh_jid=5235891007 (Greenhouse, job 5235891007)

### CV variant + ATS result
**Attach `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - IB.pdf`.**
**ATS: PASS (2026-10-05), exit 0.** Text layer 4,587 chars on 1 page, all contact fields parse, section order intact. Coverage 30.0% of top-30 terms. Misses are firm name, boilerplate and privacy-notice text (`william blair`, `nbsp`, `unsolicited resumes`), plus `investment management` / `private wealth`, which describe William Blair's other businesses, not this role. **No keyword was added.**

### Tailored resume bullets
- Screened 300+ lower middle-market targets across manufacturing, automotive, transportation and legacy industrials as an Investment Banking Intern at Acquisition Network, working through CIMs, P&Ls and full financial statements to assess earnings durability, customer concentration and acquisition fit.
- Advanced 100+ opportunities to the pre-LOI stage by synthesizing diligence findings and prioritizing the pipeline against mandate criteria.
- Produced the M&A analysis of ExxonMobil's $59.5 billion all-stock acquisition of Pioneer Natural Resources ($64.5 billion enterprise value) as the High Finance Club's oil & gas analyst.
- Built a three-statement model, DCF and comparable company analysis on Li Auto Inc. in a four-person team for the Point72 equity research case, and delivered a Buy-rated pitch.
- Founded Auctus Systems & Ops, an AI implementation consultancy, and shipped 8 working systems, including an M&A deal-origination platform.

### Short-answer bank
**"Why investment banking?"**
> I have already done the front end of the job and I want the rest of it. At Acquisition Network I screened more than 300 lower middle-market companies through CIMs and financial statements and moved over 100 to pre-LOI. That taught me how a deal starts. It did not teach me how one gets valued, negotiated and closed, and that is the part a bank does. I also run a small AI consultancy and have run discovery calls with owner-operators. Advising an owner on the sale of the company is a far more serious version of that conversation, and I want to learn how it is done properly.

**"Why William Blair?"**
> Three reasons. Your banking group names owner/entrepreneurs alongside corporations and sponsors as clients, and owner-led lower middle-market companies are exactly where I sourced at Acquisition Network. William Blair is an independent partnership that keeps banking, institutional sales and trading and equity research under one roof, and I am interested in both sides of that house. And this program ends in a final-round interview for the 2028 Summer Analyst class, so I meet the bankers who would actually decide, in person, a year early.

**"Tell us about a leadership experience."**
> I am Co-Vice President of the Hall Street Fund, Seton Hall's student-managed investment fund. I oversee the pitch process, set the agenda for general meetings, interview incoming analysts alongside the Presidents and run our speaker events and office visits. The part that takes judgment is the pitch process. In a student fund the most confident idea moves fastest, and my job is to make sure an idea has been tested before it reaches the investment committee. My own Merck thesis went through the same committee before the fund allocated to it.

**"Tell us about a problem you solved."**
> Lists that looked right and weren't. When I started sourcing targets for my consultancy, too many records had the right shape and the wrong facts. I built a deterministic evidence gate that scores every lead and blocks it from contact until it passes. The list got smaller and I could trust it. Acquisition Network taught me the same discipline from the other side: of the 300+ targets I screened, 100+ were worth advancing to pre-LOI, and the value was in knowing which ones.

### Referral path
**`areas/network/contacts/brandon-vazquez.md`** — Research Analyst, Healthcare, William Blair NY. Same firm but **equity research, not investment banking**, so he is a culture read, not a banking referral. CRM `planned_first_touch: 2026-10-27`, after this closes. **Not the ask this pass.** Extro is saturated, and the Piper Sandler ask (Ashley Teti) is the one named. Apply cold.

### What's missing — his to supply
1. **Two class days in Chicago (Thu 11-19, Fri 11-20).** Travel terms are not stated in the posting. His call against the term calendar.
2. **Whether to also apply to the 2028 IB Summer Analyst role.** The final-round interview only happens "should you apply to the summer analyst role". Separate decision, make it before 10-18.
3. **The pre-interview assessment** after submission. Budget ~45 minutes and do it the same week.
4. **The application questions themselves.** Hunter has not seen the form. The answers above are written for the standard questions.

---

# 5. Houlihan Lokey - 2026 Investment Banking Insight Day

_Source: `areas/career/roles/houlihan-lokey-ib-insight-day-2026.md`, ## Packet, verbatim. CV: **IB**. Closes 2026-10-19._

### Header
**Houlihan Lokey · 2026 Houlihan Lokey Investment Banking Insight Day · closes Mon 2026-10-19** (stated: "by Monday, October 19, 2026"). In person, **New York 2026-11-10**; travel and accommodation provided for eligible attendees. Select attendees "may also be considered for an accelerated interview process for our 2028 Summer Analyst Program."
**Time to submit: ~15 minutes of form work, plus the essay, which only he can write (~30-45 min).**

### Where to apply
https://hl.wd1.myworkdayjobs.com/Campus/job/New-York-NY-USA/XMLNAME-2026-Houlihan-Lokey-Investment-Banking-Insight-Day_R3628
**Apply to New York only.** "If you submit multiple applications, only your first submission will be reviewed."

### CV variant + ATS result
**Attach `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - IB.pdf`.**
**ATS: PASS (2026-10-05), exit 0.** Text layer 4,587 chars, all contact fields parse. Coverage 33.3%, and the misses are the firm name and event logistics (`houlihan`, `insight day`, `travel`, `november`). **No keyword was added.**

### The essay — deliberately NOT drafted
Houlihan Lokey's posting, verbatim: *"We strongly discourage the use of AI tools in your response, as the essay is intended to reflect your own unique perspective."* **Hunter will not write it.** Submitting a machine-drafted essay against an explicit request not to is a misrepresentation made under his name. The essay prompt is not visible outside the Workday form.

What hunter can do without writing it: the facts from his record that map to the stated eligibility lines, so he is not starting from a blank page.
- **"Demonstrated interest in finance"** → Acquisition Network (300+ screened, 100+ to pre-LOI), the ExxonMobil / Pioneer analysis, the Merck thesis.
- **"Proven leadership experience"** → Co-Vice President, Hall Street Fund; Founding Father of the Unity chapter at Seton Hall (charter in progress, so say "in progress").
- **HL-specific** → the posting's first paragraph names M&A, capital solutions, financial restructuring and valuation advisory. His sourcing seat was lower middle-market M&A.

### Tailored resume bullets
- Screened 300+ lower middle-market targets across manufacturing, automotive, transportation and legacy industrials via CIMs, P&Ls and full financial statements, and advanced 100+ to the pre-LOI stage.
- Produced the M&A analysis of ExxonMobil's $59.5 billion all-stock acquisition of Pioneer Natural Resources ($64.5 billion enterprise value).
- Co-Vice President, Hall Street Fund: oversee the pitch process and interview incoming analysts alongside the Presidents; authored the thesis behind a 200-share allocation to Merck & Co.
- Founded Auctus Systems & Ops and shipped 8 working systems, including an M&A deal-origination platform.

### Standard Workday fields
Graduation **May 2029** (Class of 2029 sophomore, which the posting names verbatim) · Seton Hall University · BS Mathematical Finance · GPA **3.9** · location **New York, 11-10**.

### Referral path
None in CRM (Houlihan re-grepped 2026-10-05, zero files). Apply cold.

### What's missing — his to supply
1. **The essay.** His own words, per HL's request.
2. **Availability on Tue 2026-11-10 in New York.** His calendar.
3. **Workday account creation.** His.

---

---

<!-- UNDATED-SURFACE:START -->

# THE UNDATED QUALIFIERS — 24 roles the deadline sort CANNOT see

*Generated by `bin/career/undated.py` (Class C, deterministic, $0) — 2026-10-09.*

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
| 1 | **91** | 8d | Quadrillion Labs — Software Engineering Intern (Summer 2027) | `ai` | (empty) | ✅ ready | AI FOUNDER |
| 2 | **89** | 0d | Graham Capital Management, L.P. — 2027 Graham Capital Summer Internship – CT … | `s-and-t` | (empty) | ✅ ready | S&T |
| 3 | **87** | 0d | Loop Capital Markets LLC — Taxable Sales & Trading 2027 Summer Intern | `s-and-t` | (empty) | ✅ ready | S&T |
| 4 | **85** | 9d | Point72 Asset Management, L.P. — Point72 Academy Coffee Chats — Class of 2029… | `s-and-t` | (empty) | ✅ ready | BUYSIDE-SELLSIDE |
| 5 | **84** | 0d | Garda Capital Partners — Trading Analyst Intern, Rates | `s-and-t` | rolling | ✅ ready | BUYSIDE-SELLSIDE |
| 6 | **83** | **17d ⚠** | PGIM Real Estate (a business of PGIM / Prudential Financial, Inc.) — PGIM: 20… | `pe-vc` | rolling | ✅ ready | BUYSIDE-SELLSIDE |
| 7 | **83** | 8d | Susquehanna International Group (SIG) — Discovery Program: Capital Markets (O… | `s-and-t` | (empty) | ✅ ready | S&T |
| 8 | **83** | 0d | Five Rings LLC — LINK 2027: Software Development Intensive Program | `s-and-t` | (empty) | ✅ ready | S&T |
| 9 | **82** | 10d | T. Rowe Price — Equity Research Internship Opportunity - Summer 2027 | `s-and-t` | (empty) | **none** | BUYSIDE-SELLSIDE |
| 10 | **82** | 10d | Verition Fund Management LLC — 2027 Investment Internship (US) | `s-and-t` | (empty) | **none** | BUYSIDE-SELLSIDE |
| 11 | **82** | 8d | Lazard Asset Management LLC — 2027 Portfolio Manager Summer Internship | `s-and-t` | rolling | ✅ ready | BUYSIDE-SELLSIDE |
| 12 | **82** | 0d | Garda Capital Partners — Trading Analyst Intern, Credit | `s-and-t` | rolling | ✅ ready | BUYSIDE-SELLSIDE |
| 13 | **81** | **17d ⚠** | Mercatus Center at George Mason University — Emergent Ventures | `founder-edge` | (empty) | ✅ ready | AI FOUNDER |
| 14 | **80** | **17d ⚠** | HOF Capital — Venture Capital Investment Intern Fall 2026 | `pe-vc` | rolling | ✅ ready | AI FOUNDER |
| 15 | **78** | **17d ⚠** | Simular — GTM Intern, Growth Operations | `sales` | (empty) | ✅ ready | SALES |
| 16 | **78** | 0d | DV Trading, LLC (DV Securities) — Futures & Options Trading Analyst Intern - … | `s-and-t` | (empty) | **none** | BUYSIDE-SELLSIDE |
| 17 | **75** | **17d ⚠** | Contrary (Contrary Capital) — Venture Partner | `pe-vc` | (empty) | ✅ ready | AI FOUNDER |
| 18 | **74** | **17d ⚠** | Revise Robotics — Business Development Intern – Summer/Fall 2026 | `sales` | (empty) | ✅ ready | SALES |
| 19 | **74** | 8d | Rilla — Generalist Intern, 2027 | `sales` | (empty) | ✅ ready | SALES |
| 20 | **72** | **17d ⚠** | Auctor — Software Engineering Intern | `ai` | (empty) | ✅ ready | AI FOUNDER |
| 21 | **72** | 0d | Group One Trading, LP — Trading Analyst Intern | `s-and-t` | (empty) | **none** | BUYSIDE-SELLSIDE |
| 22 | **71** | **17d ⚠** | KPMG LLP (US) — KPMG Advisory Talent Program — 2027 cycle interest form | `corp-dev` | rolling | ✅ ready | FINANCE |
| 23 | **71** | 4d | Anysphere, Inc. (Cursor) — Cursor Ambassadors | `founder-edge` | rolling | ✅ ready | AI FOUNDER |
| 24 | **70** | **17d ⚠** | Junior (Junior AI) — Software Engineering Intern — Fall 2026 | `ai` | (empty) | ✅ ready | AI FOUNDER |

**9 row(s) have not been re-verified in 14+ days.** That is the Houlihan Lokey shape —
a good role, a finished packet, and nobody checking whether the page still exists:

- **PGIM Real Estate (a business of PGIM / Prudential Financial, Inc.)** (83, 17d stale) — `areas/career/roles/pgim-real-estate-sophomore-externship-2027.md`
- **Mercatus Center at George Mason University** (81, 17d stale) — `areas/career/roles/emergent-ventures.md`
- **HOF Capital** (80, 17d stale) — `areas/career/roles/hof-capital-vc-investment-intern.md`
- **Simular** (78, 17d stale) — `areas/career/roles/simular-gtm-intern-growth-ops.md`
- **Contrary (Contrary Capital)** (75, 17d stale) — `areas/career/roles/contrary-venture-partner.md`
- **Revise Robotics** (74, 17d stale) — `areas/career/roles/revise-robotics-bd-intern.md`
- **Auctor** (72, 17d stale) — `areas/career/roles/auctor-swe-intern.md`
- **KPMG LLP (US)** (71, 17d stale) — `areas/career/roles/kpmg-advisory-talent-program-2027.md`
- **Junior (Junior AI)** (70, 17d stale) — `areas/career/roles/junior-swe-intern-fall-2026.md`

**4 row(s) score ≥70 and carry NO packet:** `t-rowe-price-equity-research-intern`, `verition-investment-internship-2027`, `dv-trading-fo-trading-analyst-intern-s2027`, `group-one-trading-analyst-intern-s2027`. A `## Packet` heading is not a packet —
the `packet:` field is what this reads.

**How to use this block.** Work the five dated items first — they expire. When a slot clears,
pull the top row here whose packet reads `✅ ready`; its full packet is in its role file and
its review draft is at `areas/career/drafts/<slug>.md`. **Nothing here is inlined on purpose:**
the five dated packets stay inline because they are today's work, and reproducing eighteen more
would turn the action file back into the wall of text that produced 0 sent from 23 drafted.

<!-- UNDATED-SURFACE:END -->
