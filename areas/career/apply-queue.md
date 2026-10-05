---
area: career
owner: hunter
generated: 2026-10-05
method: packets extracted VERBATIM from areas/career/roles/ (## Packet section) - order and cap from bin/career/queue_query.py; the undated section is produced by bin/career/undated.py. Neither is hand-assembled.
cap: 5
---

# Apply queue

**Five live items. Packets inline and complete. Ordered by close date, soonest first.**
Kenneth submits every one of these himself. Nothing here has been or will be auto-submitted.

```queue-manifest
goldman-sachs-emerging-leaders-series
bain-consulting-kickstart-2026
deutsche-bank-early-careers-info-session
blackstone-future-leaders
nea-undergraduate-fellowship
```

---

# THE COUNTDOWN - COMPUTED ONCE, TODAY, 2026-10-04

**Every number below appears exactly once in this file.** Packet headers state the close **date**;
the duration lives here only (`les-00007`). All five close within 14 days.

| # | Item | Closes | Days | Score | Time to submit |
|---|---|---|---|---|---|
| **1** | **Goldman Sachs - 2026 Emerging Leaders Series** | 2026-10-04 11:59pm ET | **0 (TONIGHT)** | 87 | ~25 min |
| **2** | **Bain & Company - Consulting Kickstart** | 2026-10-05 11:59pm PST | **1** | 79 | ~10 min |
| **3** | **Deutsche Bank - Early Careers Info Session (10-08 session)** | 2026-10-07 11:59pm EST | **3** | 74 | ~2 min |
| **4** | **Blackstone - 2026 US Future Leaders Program** | 2026-10-09 11:59PM EST | **5** | 86 | ~15 min form + ~45 min Pymetrics/digital interview |
| **5** | **NEA - Undergraduate Fellowship (Spring 2027)** | 2026-10-16 11:59pm PT | **12** | 82 | ~20 min |

**Total to clear the queue: roughly 2 hours.** Goldman and Bain together are 35 minutes and both are
gone inside 48 hours. If you have 35 minutes today, that is the whole decision.

**All five re-verified first-party today (2026-10-04), every date unchanged:** Goldman's own program page
("will close on Sunday, October 4 at 11:59pm ET", eligibility "graduating between December 2028 - June 2029"),
Bain's own page ("Monday, October 5th at 11:59pm PST"), Deutsche Bank events feed (same register URL,
session 2026-10-08 16:00 ET), Blackstone Workday req 45140 (canApply true), NEA home + FAQ
("Friday, October 16 at 11:59pm PT").

**Afternoon re-check (after the 15:55 sweep), all five unchanged again.** The sweep flagged Goldman's Avature
link as 404. That is the portal's status code for a logged-out visitor: it still serves the candidate shell,
and goldmansachs.com (raw HTML, HTTP 200) still says "will close on Sunday, October 4 at 11:59pm ET" with
Apply Now pointing at the same projectId=26455. **Goldman is live until 11:59pm ET tonight.** If the link
misbehaves in your browser, click Apply Now on the program page instead.

---

# OUT OF THE QUEUE TODAY

**Nothing left the live five.** Off the wider board: **Verisk AI Intern (52, watch-grade, closed 10-02)**
is gone. The Oracle requisition returns 0 items. `applied:` is empty. It was below the queue line, so it
doesn't count as a queue miss.

Still open questions only you can answer: Point72 case comp (10-01), Amex (09-30), NY Fed (09-28).
Did you apply to any of them?

---

# BUILT THIS PASS

**Nothing, on purpose.** 32 packets in review, 0 submitted. The 3 net-new sweep leads are filed below
the packet line (Affirm x2 watch, Stripe already on board class-blocked). Building more inventory while
Goldman closes unsubmitted is the failure this system exists to prevent.

Afternoon pass: still nothing built. Two sophomore-wave S&T leads filed `unverified`, score 0, neither
first-party readable: **BofA Campus Insight Forum (Fall 2026)**, where a search snippet says it closed 08-21,
and **Macquarie 2026 Insight Days NY**, where the requisition 404s. Neither touches this queue.

---

# DEFERRED ABOVE THE CAP

| Role | Closes | Score | Why deferred |
|---|---|---|---|
| **PGIM - 2027 Public and Private Credit, Sophomore Externship** | 2026-10-19 | 87 | Sixth by date, re-verified 2026-10-04 (Workday CXS endDate 2026-10-19, canApply true). Enters when Goldman clears tomorrow. Packet ready in its role file. |
| **Evercore ISI - Equities S&T Summer 2028** | 2026-11-15 | 90 | Re-verify tal.net in a browser first. |
| **Evercore - M&A Summer Analyst 2028** | 2026-11-15 | 88 | Same. |
| **Kleiner Perkins - 2027 Engineering Fellow** | 2027-01-31 | 72 | Rolling review; blocked on your Bay Area decision. |

---

# 1. Goldman Sachs - 2026 Emerging Leaders Series

*Packet reproduced verbatim from `areas/career/roles/goldman-sachs-emerging-leaders-series.md`. The days-remaining for this item are in the countdown table above and nowhere else.*

### Header
**Goldman Sachs · 2026 Emerging Leaders Series · closes Sunday 2026-10-04, 11:59pm ET.**
**Time to submit: ~25 minutes** — create the Avature profile (~5 min), paste the resume fields,
upload the S&T PDF, select the track, paste the answers below. **The answers are the work and
they are already written.**

### Where to apply
`https://recruiting360.avature.net/candidates/Projectdetailinvitations?projectId=26455`

**Select the FICC and Equities (Sales and Trading) track.** Not Investment Banking, not Asset
Management. The essays below are written for that track; choosing another makes them incoherent.

### CV variant + ATS result
**Attach `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`.**

**ATS: PASS (re-run 2026-09-19), exit 0.** All five hard checks green — text layer present (5,059 chars,
1 page, via pypdf), name, email, phone and LinkedIn all readable by the parser; section structure
intact. **Keyword coverage 36.7% of the top-30 posting terms, and every miss is a proper noun or
title fragment** (`goldman`, `sachs`, `emerging`, `leaders`, `series`, `undergraduate`, `master`).
**No keyword was added.** Coverage is a report, not an instruction.

### Tailored resume bullets

Drawn only from `bin/resume/content.py`. Nothing below is new; every number traces to that file.

**Order changed after review.** The Co-VP line led the first draft and three of its four verbs were
event administration — the first thing a markets screener read contained no market, no security and
no view. **The Merck thesis leads now.**

- **Authored the thesis behind a 200-share allocation to Merck & Co.**, producing healthcare-sector
  equity research and pitching it to the Hall Street Fund's investment committee.
- **Develop sector views from company filings, sell-side estimates and macro data, and defend them
  against committee challenge.**
- **Publish equity and macro research on market-moving events — rate decisions, earnings and
  policy — on a weekly deadline** for the Stillman Exchange.
- **Co-Vice President, Hall Street Fund (student-managed investment fund)** — oversee the fund's
  pitch process, set the agenda for general meetings, and interview incoming analysts alongside the
  Presidents.
- **Screened 300+ lower middle-market targets** across manufacturing, automotive, transportation
  and legacy industrials as an Investment Banking Intern at Acquisition Network, working through
  CIMs, P&Ls and full financial statements; **advanced 100+ to the pre-LOI stage.**

### Statement of interest (~195 words — ready to paste)

> I want to sit on a trading floor. Since my first semester at Seton Hall I have built the closest
> approximations to one the school offers, and I graduate in May 2029.
>
> I am Co-Vice President of the Hall Street Fund, where I wrote the healthcare thesis behind our
> 200-share Merck position and defended it in front of the investment committee. I write for the
> Stillman Exchange every week on rate decisions, earnings and policy — a fixed deadline that
> forces a macro view whether or not I have one ready, and it is the closest thing to the FICC side
> of the desk I can practise on campus. I develop sector views from filings, sell-side estimates
> and macro data, then get questioned on them by people trying to find the hole.
>
> I also founded an AI consultancy and have shipped eight working systems, including an M&A
> deal-origination platform. As an investment banking intern at Acquisition Network I screened over
> 300 lower middle-market targets and advanced more than 100 to pre-LOI.
>
> What I have not had is a desk, or anyone qualified to tell me where my read of a market is wrong.
> That is what I am applying for.

### Short-answer bank

**"Why Goldman Sachs?"**
> Because of the shape of this specific programme. I have been tracking sophomore-eligible markets
> programmes since the spring, and this is the only one I have found that lets someone in my
> graduating class choose FICC and Equities as a track a full cycle before Summer Analyst
> recruiting opens — most firms make you wait until you are already a junior and already committed
> to a story. I would rather be corrected early than be consistent. It also runs from the autumn
> through the spring rather than as a single day, which is long enough to be told I am wrong about
> something and still have time to fix it.

**"Why sales and trading?"**
> Because I already do the unglamorous half of it and I like it. Writing for the Stillman Exchange
> means committing to a view on a rate decision on a weekly deadline. Pitching Merck to the Hall
> Street Fund committee meant being questioned by people trying to find the hole in it. Both are
> the same muscle: form a view fast, size your confidence honestly, defend it, and update when the
> facts move. Banking rewards the memo you wrote in March. Trading rewards the fact that you
> changed your mind in April. I would rather be graded on the second one.

**"Tell us about a time you led."**
> The Hall Street Fund. As Co-Vice President I set the agenda for general meetings, oversee the
> pitch process, and interview incoming analysts alongside the Presidents. The part that takes
> actual leadership is the pitch process: in a student fund the loudest idea travels fastest, and
> my job is to make sure an idea has been tested before it reaches the investment committee. I also
> run our external programming — speaker events, office visits and networking nights. Separately, I
> am the Founding Father of the Unity chapter at Seton Hall and am carrying it through the
> university's chartering process now.

**"Tell us about something you built."**
> The outbound engine behind my consultancy, Auctus Systems & Ops — sourcing, decision-maker
> verification and multi-channel outreach, on Next.js, Node and Postgres. It has produced over 970
> verified NJ/NY targets and moved more than 210 into active outreach. The part I am actually proud
> of is a deterministic evidence gate that scores and filters every lead before anyone can contact
> it. I built it because my early lists were full of records that looked right and were not, and I
> would rather have a smaller list I trust than a big one I do not. That is a risk-management
> instinct before it is an engineering one.

**"What is a strength and a weakness?"**
> Strength: I finish things without being asked to. Eight working systems exist because nobody
> assigned them. Weakness: almost everything I know about markets is self-taught and unsupervised.
> I have never had a professional check my work against the standard it would actually be held to,
> so I cannot currently tell the difference between a view that is good and one that merely sounds
> good to me. That is a real gap and it is the specific reason I am applying to this programme
> rather than waiting a year.

**"What do you want to get out of the series?"**
> Three things, in order. An accurate picture of what an S&T desk does hour to hour, so my interest
> survives contact with the reality. Direct feedback on how I interview, because I have had almost
> no reps against a markets bar. And to be a known name rather than a resume when the Summer 2028
> process opens.

### What's missing — Kenneth must supply
1. **Whether the form asks for a transcript.** Not visible on the public page. Have the Seton Hall
   unofficial transcript (3.9) ready as a PDF before starting.
2. **The track selection is a real decision and it is his.** This packet commits to **FICC and
   Equities (Sales and Trading)**. If he wants Investment Banking or Asset Management instead, the
   statement and two of the answers must be rewritten — say so and hunter rewrites them, rather
   than pasting answers aimed at a different desk.
3. **Preferred in-person location** if asked (New York, Dallas or Salt Lake City) — **New York**.
4. **A calendar answer if the form asks about availability.** The series runs **Fall 2026 through
   Spring 2027**, against a sophomore courseload plus Auctus, Alt. Ego, the Hall Street Fund,
   Primerica and WOW Brand. Hunter cannot answer that for him and will not guess.

### ⚠ Know this before you say the number out loud
**The 970+ verified / 210+ into active outreach figures are supported verbatim by `content.py` and
they ship.** But `content.py:6` warns those counts drift weekly, and the standing record on the
adjacent outbound lanes is **0 sends and 1 call ever**. **If an interviewer asks how many of the
210 were actually contacted, the honest answer is "very few — I built the machine before I ran
it."** That is a good answer. It is only a bad answer if the number surprises him.

### 🔍 One ATS finding that is real, and is deliberately not being fixed
The keyword report flags **`sales` and `trading` as absent from the resume's text layer** on an
application to the Sales and Trading track. **That is not noise like `goldman` and `sachs` are — it
is a genuine hole.** It is not being patched, because the reason those words are missing is that
**he has never worked on a sales and trading desk**, and writing them onto the page to satisfy a
parser is fabrication under ROLE-SPEC. **The gap is closed in the statement and the answers, where
it can be closed truthfully.**

---

# 2. Bain & Company - Consulting Kickstart

*Packet reproduced verbatim from `areas/career/roles/bain-consulting-kickstart-2026.md`. The days-remaining for this item are in the countdown table above and nowhere else.*

**Where to apply:** https://careers.bain.com/rsvp/Registration?folderId=109301 — **Job ID 109301**,
reached from the "Apply now" button on the programme page.

**Resume:** `Lionel, Kenneth Resume - MASTER.pdf`. ATS run 2026-09-22 against the retrieved posting
text: **all five hard checks green, exit 0.** FINANCE was measured as a control and also passed;
MASTER covers one substantive term FINANCE misses and is the better reader for a management
consulting programme. **This diverges from the routing table on purpose** - `profile.yml` routes
`corp-dev` to FINANCE, and `cv_route.py check` therefore reports this file as **REVIEW, not
MISSING**. The reason is recorded in the frontmatter.

**Time to submit: ~10 minutes**, and **most of it is creating the Bain RSVP account.** The portal
is a login / "CREATE ACCOUNT" screen before any form is visible.

---

### ⚠ What hunter cannot pre-fill, and will not invent

**The registration form's fields sit behind account creation, which hunter does not do** — no
account creation is a hard rule, and the submit click is his. So **the field list below is not
claimed to be retrieved**; it is what this registration type asks and what to have ready. **Nothing
here is presented as a quote from a form hunter has seen.**

Have ready: name · `lionelke@shu.edu` · phone · Seton Hall University · Stillman School of Business
· BS Mathematical Finance · expected graduation **May 2029** · current year **sophomore** ·
office preference · resume PDF.

**Office preference, if asked: New York.** It is on Bain's listed location set for this programme
and it is 20 minutes from Hoboken.

---

### If the registration offers a free-text "why this program" field

Most RSVP portals include one optional box. If it appears, this is the answer — it is ~90 words
because a webinar registration is not a cover letter and a long answer to a short question reads as
noise.

> I found consulting by doing it. I've spent the last year on the Cramer Connect engagement with
> Consult Your Community, structuring client analysis and building the brand-strategy
> recommendations — and that work is what led me to found Auctus, an AI implementation consultancy
> where I now build the systems for operators across M&A, real estate and capital markets. So I
> know the work from the inside of a small shop. What I don't know is what it looks like at Bain's
> scale, or how the recruiting process actually runs, and both of those are what I'm registering
> for.

**Every clause is on the MASTER resume.** Consult Your Community, the Cramer Connect engagement,
the brand-strategy recommendations, and the explicit line that the engagement *"led directly to
founding Auctus"* are all resume text, not inference.

---

### Tailored resume bullets

If the portal asks for a short background summary rather than a file. All from the MASTER page.

- Business Analyst on the ex-IMPACT team at Consult Your Community, structuring client analysis for
  the Cramer Connect engagement and turning qualitative findings into frameworks and data-informed
  decisions.
- Founder of Auctus Systems & Ops, an AI implementation consultancy building custom software,
  automations and agent systems for operators across M&A, real estate, capital markets and consumer
  products.
- Investment Banking Intern at Acquisition Network: screened 300+ lower middle-market targets across
  manufacturing, automotive, transportation and legacy industrials via CIMs, P&Ls and full financial
  statements, advancing 100+ to the pre-LOI stage.
- Co-Vice President of the Hall Street Fund, overseeing the pitch process and general-meeting
  programming and interviewing incoming analysts alongside the Presidents.

---

### What's missing — his to supply

1. **Bain RSVP account.** Account creation is his; hunter does not create accounts.
2. **Office preference**, if it is a required field. Recommendation above; the choice is his.
3. **October availability.** Three webinars across October, against a sophomore courseload plus
   Auctus, Alt. Ego, the Hall Street Fund and WOW Brand. **The session schedule is only released
   after registration** (*"Once you've registered, you'll receive full details on the session
   schedule"*), so nobody can check the conflict in advance — including him. **Register anyway; the
   schedule is the thing registration buys.**

---

### Where this sits in the queue, honestly

**Fourth in the live queue as of 2026-09-29**, closes **2026-10-05**, one day after Goldman. ~10 minutes.

---

# 3. Deutsche Bank - Early Careers Info Session (10-08 session)

*Packet reproduced verbatim from `areas/career/roles/deutsche-bank-early-careers-info-session.md`. The days-remaining for this item are in the countdown table above and nowhere else.*

**Employer:** Deutsche Bank AG · **Role:** Early Careers Recruitment Info Session ·
**Registration for the 2026-10-08 (4:00pm ET, virtual) session closes 2026-10-07, 11:59pm EST** ·
**Time to submit: ~2 minutes.**

**Register:** http://db.recsolu.com/app/collect/event/uTnVHqbf3dEnDrzaHzD28A

**If October is missed, these are the same session later — each a separate registration:**

| Session date | Registration closes | Register |
|---|---|---|
| 2026-10-08, 4:00pm ET | 2026-10-07, 11:59pm EST | http://db.recsolu.com/app/collect/event/uTnVHqbf3dEnDrzaHzD28A |
| 2026-11-10, 4:00pm ET | 2026-11-09, 11:59pm EST | http://db.recsolu.com/app/collect/event/EJKrhIAlovFPiBDmNCs37A |
| 2026-12-10, 4:00pm ET | 2026-12-09, 11:59pm EST | http://db.recsolu.com/app/collect/event/u79y511PEUz8LpfND-zZgQ |

**CV if the form asks for one:** `Lionel, Kenneth Resume - S&T.pdf` from
`C:\Users\lionelke\Downloads\resume-2026-08\`.

### The answer sheet — every field these DB forms ask, from `profile.yml`

- **Name:** Kenneth Lionel
- **Email:** lionelke@shu.edu
- **Phone:** 917-703-1115
- **School:** Seton Hall University
- **Major:** Mathematical Finance
- **Expected graduation:** May 2029
- **GPA:** 3.9 / 4.0
- **LinkedIn:** https://linkedin.com/in/kenneth-lionel73
- **Work authorization:** authorized to work in the United States
- **Class year:** Sophomore (Class of 2029)

### The two questions to ask on the call

These exist because an attendee-driven Q&A rewards the person who brings a real question, and
because both answers are things this board currently cannot resolve from any public page.

1. *"Your campus feed says you're seeking Class of 2029 sophomores for Summer 2028 — but the
   resume-submission links are attached to specific campus visits. What's the route for a
   sophomore at a school that isn't on that list?"*
2. *"For FIC Sales, Trading and Structuring specifically, does the 2028 process open on the same
   timeline as IBCM Coverage, or later?"*

### What's missing — you must supply

**Nothing.** Every field resolves from `profile.yml`. There are no `ASK_KENNETH` fields, no essay,
no transcript, no portfolio link. **This is a two-minute form with zero blockers.**

---

# 4. Blackstone - 2026 US Future Leaders Program

*Packet reproduced verbatim from `areas/career/roles/blackstone-future-leaders.md`. The days-remaining for this item are in the countdown table above and nowhere else.*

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

# 5. NEA - Undergraduate Fellowship (Spring 2027)

*Packet reproduced verbatim from `areas/career/roles/nea-undergraduate-fellowship.md`. The days-remaining for this item are in the countdown table above and nowhere else.*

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

<!-- UNDATED-SURFACE:START -->

# THE UNDATED QUALIFIERS — 19 roles the deadline sort CANNOT see

*Generated by `bin/career/undated.py` (Class C, deterministic, $0) — 2026-10-04.*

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
| 1 | **91** | 3d | Quadrillion Labs — Software Engineering Intern (Summer 2027) | `ai` | (empty) | ✅ ready | AI FOUNDER |
| 2 | **85** | 4d | Point72 Asset Management, L.P. — Point72 Academy Coffee Chats — Class of 2029… | `s-and-t` | (empty) | ✅ ready | BUYSIDE-SELLSIDE |
| 3 | **84** | 3d | Garda Capital Partners — Trading Analyst Intern, Rates | `s-and-t` | rolling | ✅ ready | BUYSIDE-SELLSIDE |
| 4 | **83** | 12d | PGIM Real Estate (a business of PGIM / Prudential Financial, Inc.) — PGIM: 20… | `pe-vc` | rolling | ✅ ready | BUYSIDE-SELLSIDE |
| 5 | **83** | 3d | Susquehanna International Group (SIG) — Discovery Program: Capital Markets (O… | `s-and-t` | (empty) | ✅ ready | S&T |
| 6 | **82** | 12d | Garda Capital Partners — Trading Analyst Intern, Credit | `s-and-t` | rolling | ✅ ready | BUYSIDE-SELLSIDE |
| 7 | **82** | 5d | T. Rowe Price — Equity Research Internship Opportunity - Summer 2027 | `s-and-t` | (empty) | **none** | BUYSIDE-SELLSIDE |
| 8 | **82** | 5d | Verition Fund Management LLC — 2027 Investment Internship (US) | `s-and-t` | (empty) | **none** | BUYSIDE-SELLSIDE |
| 9 | **82** | 3d | Lazard Asset Management LLC — 2027 Portfolio Manager Summer Internship | `s-and-t` | rolling | ✅ ready | BUYSIDE-SELLSIDE |
| 10 | **81** | 12d | Mercatus Center at George Mason University — Emergent Ventures | `founder-edge` | (empty) | ✅ ready | AI FOUNDER |
| 11 | **80** | 12d | HOF Capital — Venture Capital Investment Intern Fall 2026 | `pe-vc` | rolling | ✅ ready | AI FOUNDER |
| 12 | **78** | 12d | Simular — GTM Intern, Growth Operations | `sales` | (empty) | ✅ ready | SALES |
| 13 | **75** | 12d | Contrary (Contrary Capital) — Venture Partner | `pe-vc` | (empty) | ✅ ready | AI FOUNDER |
| 14 | **74** | 12d | Revise Robotics — Business Development Intern – Summer/Fall 2026 | `sales` | (empty) | ✅ ready | SALES |
| 15 | **74** | 3d | Rilla — Generalist Intern, 2027 | `sales` | (empty) | ✅ ready | SALES |
| 16 | **72** | 12d | Auctor — Software Engineering Intern | `ai` | (empty) | ✅ ready | AI FOUNDER |
| 17 | **71** | 12d | Anysphere, Inc. (Cursor) — Cursor Ambassadors | `founder-edge` | rolling | ✅ ready | AI FOUNDER |
| 18 | **71** | 12d | KPMG LLP (US) — KPMG Advisory Talent Program — 2027 cycle interest form | `corp-dev` | rolling | ✅ ready | FINANCE |
| 19 | **70** | 12d | Junior (Junior AI) — Software Engineering Intern — Fall 2026 | `ai` | (empty) | ✅ ready | AI FOUNDER |

**2 row(s) score ≥70 and carry NO packet:** `t-rowe-price-equity-research-intern`, `verition-investment-internship-2027`. A `## Packet` heading is not a packet —
the `packet:` field is what this reads.

**How to use this block.** Work the five dated items first — they expire. When a slot clears,
pull the top row here whose packet reads `✅ ready`; its full packet is in its role file and
its review draft is at `areas/career/drafts/<slug>.md`. **Nothing here is inlined on purpose:**
the five dated packets stay inline because they are today's work, and reproducing eighteen more
would turn the action file back into the wall of text that produced 0 sent from 23 drafted.

<!-- UNDATED-SURFACE:END -->
