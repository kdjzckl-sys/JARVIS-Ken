---
area: career
owner: hunter
generated: 2026-09-08
method: bin/career/queue_query.py — QUERY over areas/career/roles/, not hand-assembled
cap: 5
---

# Apply queue

**Five live items. Packets inline. Ordered by close date, soonest first.**
Kenneth submits every one of these himself. Nothing here has been or will be auto-submitted.

```queue-manifest
deutsche-bank-virtual-insight-series
bmo-capital-markets-spotlight-series-2026
anthropic-claude-builder-club
dorm-room-fund-investment-partner
jpmorganchase-career-edyou-academy
```

---

## ✅ THIS PAGE WAS REBUILT BY QUERY, WHICH IS THE FIX 09-07 ASKED FOR

Yesterday's finding was that three roles scoring 84–86 with deadlines inside 21 days were sourced,
verified, scored and packeted — **and then left off this page**, because the queue was assembled by
hand from what the pass remembered writing and finished before the sourcing did.

**That cannot happen again by construction.** `bin/career/queue_query.py` now runs the query —
`status: open` AND a dated `closes:` AND `score >= 70`, sorted by `closes` ascending — over all
**93** role files, and this page is built from its output. It was run **after** all sourcing
finished, not before.

```
Roles scanned: 93   Qualifying: 12   Rolling qualifiers: 7   Today: 2026-09-08
```

**`--check` compares this page's `queue-manifest` block against that query and exits 1 on
disagreement.** It should run inside the daily 06:30 sweep alongside the URL check.

> **The checker's first version was wrong and that is worth recording.** It matched role *slugs*
> against the page text and reported **four false FAILs** against a queue that was correct — this
> page names its items in prose ("Deutsche Bank · Early Careers Info Session"), so no slug appears
> in it. **A check that guesses is worse than no check**, so the queue now declares a machine-readable
> manifest and the checker reads that instead.

---

## ⏱ THE WHOLE QUEUE, IN ORDER, WITH THE CLOCK — computed 2026-09-08

| # | Role | Score | Closes | Days | Time to submit |
|---|---|---|---|---|---|
| **1** | **Deutsche Bank · Virtual Insight Series (Institutional Cash Management)** | 77 | **2026-09-08, 8PM EST** | **TODAY** | **~4 min** |
| **2** | **BMO Capital Markets · Global Markets Spotlight** | 78 | **2026-09-09, 5PM ET** | **1** | **~3 min** |
| 3 | Anthropic · Claude Campus Ambassador (Builder Club) | 85 | 2026-09-12, 11:59pm PT | 4 | ~25 min |
| 4 | Dorm Room Fund · Investment Partner | 89 | 2026-09-17, 11:59pm ET | 9 | ~20 min |
| 5 | JPMorganChase · Career.edYOU Academy | 84 | 2026-09-18 *(estimated)* | 10 | ~15 min |

> **The cap is five items, but the constraint is his time, and those are not the same thing.**
> **Items 1 and 2 are event registrations totalling about seven minutes.** The real application load
> on this page is three items and roughly an hour. **Both of the cheap ones expire within 24 hours,
> at which point Churchill (84, closes 09-23) and NY Fed (86, closes 09-28) move up automatically —
> they are #6 and #7 in the query and their packets are already written.**

---

# ⏰ TWO THINGS ON THIS PAGE EXPIRE IN THE NEXT 24 HOURS

**Tonight, 8:00 PM EST — Deutsche Bank Virtual Insight Series, Institutional Cash Management.**
Verbatim from DB's own events feed: *"September 8th at 8PM EST."*

**Tomorrow, 5:00 PM ET — BMO Capital Markets Global Markets Spotlight.**

**Neither is a cliff.** DB runs the same series twice more (registration closes 09-11 and 09-18) and
BMO runs a Recruiter Insights session on 09-24. **Missing either costs a week, not a cycle** — said
plainly because manufactured urgency costs the same attention as the real kind.

---

# ⭐ WHAT CHANGED TODAY — AND THE BIGGEST ITEM IS NOT ON THIS PAGE

**Goldman Sachs · 2026 Emerging Leaders Series · score 87 · closes 2026-10-04 · 26 days.**

It is **#10 in the query by close date**, so under the cap it is deferred. **Read the next three
lines anyway, because it is the most valuable thing found this pass.**

- Goldman's own recruiting portal: **"Undergraduate and master's students graduating between
  December 2028 - June 2029."** He is **expected May 2029 — inside the window.**
- **The first track on its list is "FICC and Equities (Sales and Trading)."** That is the compass,
  verbatim.
- **This file had been sitting at `watch` with an empty close date and a `revisit: 2026-09-01` that
  seven passes never actioned.** It has been open the whole time.

**Its packet is complete, ATS-passed and reviewer-revised** in
`areas/career/roles/goldman-sachs-emerging-leaders-series.md`. **It enters this page the moment a
slot frees — which is tomorrow.** With 26 days left it is not at risk this week; it was at risk of
never being looked at, and that has been fixed.

**Also new and also not on this page — PGIM's two Sophomore Externships (87 and 83).** Newark, NJ.
Graduation window *"between December 2028 and May 2029"* — **it terminates on his month.** They end
in **first-round interviews for the Summer 2028 Internship Program**, with travel and lodging paid.
**They have no stated deadline, which is why the query cannot rank them and why they are listed
under "rolling" below rather than here.**

---

## 🟥 1 — Deutsche Bank · Virtual Insight Series, Corporate Bank · **CLOSES TONIGHT 2026-09-08, 8PM EST — 0 DAYS**

**Time to submit: ~4 minutes.** Name, email, school, graduation year on a Yello event form.

### Where to register
**Institutional Cash Management — session 2026-09-10, registration closes tonight 8PM EST:**
`http://db.recsolu.com/app/collect/event/C_38jqs1kGUKpJT73k1TlA`

### The other two sessions — separate registrations, separate links, not lost if tonight is missed

| Session | Date | Registration closes (verbatim) | Link |
|---|---|---|---|
| Strategic Corporate Lending | 2026-09-15 | *"September 11th at 8PM EST"* | `http://db.recsolu.com/app/collect/event/_yN1gDt6eyK7WoY7H7Su3g` |
| Corporate Cash Management | 2026-09-22 | *"September 18th at 8PM EST"* | `http://db.recsolu.com/app/collect/event/AQWdujo2yvzx3ZU4Z8S3DA` |

### Eligibility — quoted, and he clears it
> *"Eligibility Requirements: • Undergraduate sophomores and juniors • Any major • Pursuing a
> 4-year degree"* — identical on all three sessions.

### Form answer sheet
- **Name:** Kenneth Lionel · **Email:** lionelke@shu.edu · **Phone:** 917-703-1115
- **School:** Seton Hall University, Stillman School of Business
- **Major:** BS Mathematical Finance · **GPA:** 3.9 · **Graduation:** May 2029 · **Class of 2029**
- **Year:** Sophomore · **Location:** Hoboken, NJ
- **LinkedIn:** linkedin.com/in/kenneth-lionel73
- **Work authorization:** US, no sponsorship required
- **If it asks "area of interest":** Sales & Trading / Markets

### ⛔ A correction made to this item today
**Its `closes:` field read 2026-09-18 while its link pointed at the session closing tonight.** Both
fields were individually correct and together they were misleading — 09-18 is the *last* of three
deadlines, and this page sorts on `closes`, so the item sat ten days further down than its own link
allowed. **Fixed: when a file bundles sessions, `closes:` takes the nearest live one.**

### Why bother at all
Corporate Bank cash management is **not** S&T, and career vector is scored 12/20 for that reason.
**The reason it is here is that Deutsche Bank is the one bulge bracket publicly recruiting Class of
2029 for Summer 2028 FIC Sales, Trading and Structuring** — *"Sophomores (graduating between
December 2028 and July 2029)"*, recruiting October 2026. **This is the cheapest way to be a name to
that recruiting team before October.**

**Full file:** `areas/career/roles/deutsche-bank-virtual-insight-series.md`

---

## 🟧 2 — BMO Capital Markets · Global Markets Spotlight · **closes 2026-09-09, 5PM ET — 1 DAY**

**Time to submit: ~3 minutes.** An event registration, nothing more.

### Where to register
`https://jobs.bmo.com/ca/en/event/6a85c24994ad778dc887c084/BMO-CM-Spotlight-2026-Global-Markets-Virtual`

**Also register for Recruiter Insights, 2026-09-24, 5–6PM ET** — the session built for questions:
`https://jobs.bmo.com/us/en/event/6a724987fb658cc5ff3b7bc1/BMO-CM-Spotlight-2026-Recruiter-Insights-Ask-Us-Anything!-Virtual`

### Eligibility — quoted, and it is unusually well aimed
> **"Second-year undergraduate students are invited to connect with business representatives and the
> campus recruitment team to learn more about BMO Capital Markets internship opportunities for
> Summer 2028."**

**His class standing, his flagship cycle, and the compass, in one sentence.** No graduation window,
GPA or major is stated — recorded as `stated: none`, nothing inferred.

### Form answer sheet
Same as item 1. Register with **lionelke@shu.edu**.

### 🎯 The actual deliverable — three questions to ask on the call
An hour of recruiter time is worth what he takes out of it, and **the first question below is the
single highest-value unknown on this entire board.**

1. **"When does the Summer 2028 Global Markets application actually open, and does BMO recruit
   outside its core campus list?"** — *Evercore states three different Summer 2028 open dates on
   three of its own pages; Deutsche Bank points at October 2026. Nobody has given this board a
   straight answer, and a campus recruiter on a call built for the question will.*
2. **"Are these Spotlight sessions tracked — does attending show up when I apply?"** — *Answers
   whether the hour compounds or evaporates, and calibrates every other insight event on this board.*
3. **"What separates a second-year who gets a Global Markets interview from one who doesn't?"** —
   *Asks the recruiter to state the bar, in their words, for his exact class year.*

### Honest framing
**Attending is not applying.** Edge fit is scored 8/25 because a webinar selects for showing up, and
BMO Capital Markets is a solid mid-tier franchise rather than a compass destination (career vector
15/20). **This is a cheap, well-timed hour — not a strategic priority.** Skip the Investment Banking
(09-10) and Corporate Banking (09-15) sessions; three BMO webinars in one week is padding.

**One flag, unresolved:** two of the four registration links sit on BMO's Canadian `/ca/en/` path.
The host page is BMO's **US** student-events page and states no geographic restriction, so he is not
blocked — **but it is worth asking on the call**, given Deutsche Bank's FIC events turned out to be
the UK pipeline.

**Full file:** `areas/career/roles/bmo-capital-markets-spotlight-series-2026.md`

---

## 🟦 3 — Anthropic · Claude Campus Ambassador (Builder Club) · **closes 2026-09-12, 11:59pm PT — 4 DAYS**

**Employer:** Anthropic PBC · **Role:** Claude Campus Ambassador, undergraduate track ·
**Closes 2026-09-12, 11:59pm PT — 4 DAYS** · **Time to submit: ~25 minutes**, and the number is
honest: the form is 30+ fields, but four of the five long answers are written below and the rest
are dropdowns.

**Apply at:** https://form.typeform.com/to/ghysMPIY
*(Retrieved from the "Apply now" button on `claude.com/programs/campus`, 2026-09-06. Typeform's
own public form record confirms the title: "Claude Campus Ambassadors Application".)*

**CV to attach: `Lionel, Kenneth Resume - AI FOUNDER.pdf`** from
`C:\Users\lionelke\Downloads\resume-2026-08\`. **ATS: PASS (2026-09-06).** The resume upload is a
**required** field on this form.

### The form, section by section — retrieved from Typeform's own public form record 2026-09-06

**Personal Information** — all required

| Field | Answer |
|---|---|
| First name / Last name | Kenneth / Lionel |
| School name (dropdown) | **Seton Hall University** — pick from the list, do not type "Other" |
| Are you 18 or older? | **Yes** |
| Eligible to work in the country where your university is located? | **Yes** |
| Full-time student (12+ credit hours) or postdoc? | **Yes** |
| International student? | **No** |

**Contact** — all required

| Field | Answer |
|---|---|
| University email | lionelke@shu.edu |
| Personal email | ⚠ **YOURS** — `profile.yml` carries only the SHU address |
| Phone number | 917-703-1115 |

**Academics** — all required except the study-abroad follow-up

| Field | Answer |
|---|---|
| Major (dropdown) | **Mathematical Finance** if listed; otherwise **"Finance, General"** or **"Applied Mathematics, General"** — pick one and be consistent with your resume |
| Minor (dropdown) | ⚠ **YOURS** — not in `profile.yml`. If none, choose the closest N/A option. |
| Expected graduation semester | **Spring** |
| Expected graduation year | **2029** |
| Planning to study abroad in 2026–27? | **No** |
| Hours per week you can commit | **5-10 hours per week** — the only two options are 0-5 and 5-10; take the top band |
| Upload a copy of your resume | `Lionel, Kenneth Resume - AI FOUNDER.pdf` |

**Academic Level:** *Undergraduate student.*

> **A note on the branching.** The Typeform record also contains a **Graduate Track** and a
> **Science PhD Track** group, each with a *"What does human flourishing in a post-AGI world look
> like to you? (100 words)"* question. **On the undergraduate branch these should not appear.**
> If one does, an answer is drafted at the bottom of this packet so you are not writing it cold
> at 1am.

### Campus Leadership — three required long answers, all written below

**"Were you a Claude Campus Ambassador in the 2025/26 year?"** → **No.**

**"What activities and student organizations are you currently involved with on campus?"** — paste

> Hall Street Fund, Seton Hall's student-managed investment fund — I'm Co-Vice President.
> Consult Your Community, where I'm a business analyst on the Cramer Connect engagement.
> Stillman Exchange, where I'm a staff writer publishing equity and macro research on a weekly
> deadline. In October 2025 I competed in the Crowe National Case Competition and in a Point72
> equity research case study, both in four-person teams.
>
> Off campus I run two companies — Auctus Systems & Ops, an AI implementation consultancy, and
> Alt. Ego, a consumer platform heading for a beta. That's the reason I'm applying: the people I
> build with are all outside school, and I'd rather they weren't.

**"List any leadership positions you hold or have held in those organizations."** — paste

> **Co-Vice President, Hall Street Fund** — I oversee the fund's pitch process, set the agenda
> for general meetings, interview incoming analysts alongside the Presidents, and run our
> external programming: speaker events, office visits and networking nights.
>
> **Founder, Auctus Systems & Ops** and **Founder, Alt. Ego** — both started in January 2026.
>
> **Business Analyst, Consult Your Community (ex-IMPACT team)** — I structure the client analysis
> and brand-strategy recommendations on our Cramer Connect engagement.

**"Tell us about something you helped make happen on campus — an event, a club, a project. What
was your role, and what was the result?"** *(150 words max, or a link to a 60-second video)* —
paste

> I run the Hall Street Fund's external programming — the speaker events, the office visits and
> the networking nights — plus the analyst interviews and the pitch process that decide who is in
> the room for them. **[INSERT ONE REAL NUMBER HERE: events run last year, or people who came, or
> analysts interviewed out of how many applicants.]**
>
> Booking a working professional, getting students to actually show up, and making the hour worth
> the speaker's time is the same job as "organize workshops featuring Anthropic guest speakers."
> It is the part of this I have already been doing, on a schedule, since August 2025.
>
> I'd run a builder club the same way. Recruit a founding cohort out of the fund and Consult Your
> Community, where I already know who ships and who talks. One build night a month where people
> leave with something running in ninety minutes, not a lecture. And spend the speaker slot on
> people who have shipped rather than people with opinions about shipping.

> **⭐ THE ONE THING THAT WOULD MAKE THIS ANSWER MUCH STRONGER, AND ONLY YOU HAVE IT: A NUMBER.**
> How many speaker events have you run? How many people came? How many analysts did you
> interview, out of how many applicants? **This board will not invent one.** The answer above is
> deliberately written without numbers because none are on your resume — but the question asks
> *"what was the result"*, and a result with a number beats a result without one every time.
> **Add one true figure before you submit.**

**"Are you currently a formal ambassador, representative, partner, or lead for another company or
program on your campus?"** — ⚠ **DECIDE THIS DELIBERATELY. DO NOT DEFAULT TO "No."**

> **The cold reviewer flagged it and the flag is fair.** Your Primerica title is **Financial
> Services Representative**, you work a self-sourced warm market, and you are a full-time student
> — a screener could read that as a formal representative relationship with another company
> touching your campus. **It is on the resume you are uploading**, so answering "No" and being
> read the other way is the bad outcome.
>
> **The defensible reading is "No"**: Primerica is a job, not a campus ambassador or advocacy
> programme, and the question is plainly aimed at competing brand-advocacy roles. **If you answer
> No, that is the reason.** If you would rather not carry the ambiguity, answer **Yes** and put
> *"Primerica — Financial Services Representative; a part-time job, not a campus program"* in the
> follow-up field. **Either is honest. Drifting into one is not.** And keep the real exclusivity
> clean until this lands — see the box above.

### You & AI — two required long answers plus one optional

**"Which AI tools do you currently use?"** *(choose as many as apply)* — ⚠ **answer this
honestly from your own usage.** The listed options are Claude (app), Claude Code, Claude API,
ChatGPT, Codex, Gemini, Copilot, Kimi. **Do not tick a box to look better; this is a programme
that will ask you about it.**

**"Describe one way you use Claude (or AI more broadly) that you think more students should know
about."** *(150 words max)* — paste

> Use it as something you check, not something you trust.

> The most useful thing I built this year is the least impressive-sounding: a deterministic
> evidence gate in front of my company's lead pipeline. Nothing gets contacted unless a specific,
> checkable piece of evidence exists for it. I built it because model output is plausible whether
> or not it's correct, and plausible output is exactly the kind you stop checking — you read the
> first ten, they're all fine, and by the hundredth you have stopped reading. That was me, not a
> hypothetical.
>
> Generate, skim, ship is the habit I had to break in myself, and it's the one I'd teach against
> first. The thing worth building isn't a better prompt, it's the check that tells you when the
> model was wrong. Nobody runs that workshop, because "here's how to verify" is a worse demo than
> "look what it made."

**"Have you built anything with Claude or the Claude API? If yes, share a link or a short
description."** *(optional)* — paste, **after checking the note below**

**⛔ THIS ANSWER IS NOT WRITTEN FOR YOU, AND THAT IS DELIBERATE — THE COLD REVIEWER BLOCKED IT.**
The draft opened with the word **"Yes."** **Nothing in your resume or in `bin/resume/content.py`
records which LLM provider your systems call.** "Yes" to *"have you built anything with Claude or
the Claude API"* is a claim you would be making **to the company that owns the API logs.** The
field is **optional**. Two versions; you pick, and only you can:

**IF the Auctus or Alt. Ego systems genuinely call Claude — paste this and NAME THE SPECIFIC
SURFACE** (the API, Claude Code, a named model, MCP, an agent loop). A generic "yes" to a Claude
programme, with no Claude-specific noun in the answer, is worse than silence:

> Yes. The outbound system behind Auctus Systems & Ops is a multi-agent sourcing, verification
> and routing pipeline on Next.js, Node and Postgres — 970+ verified NJ/NY targets, 210+ moved
> into active outreach — with a deterministic evidence gate in front of it and an intent layer
> that ranks the pipeline on observed buying signals rather than static firmographics. The agent
> layer runs on **[NAME THE CLAUDE SURFACE]**. Alt. Ego's V1 mentor runs a tool-calling layer that
> schedules focus blocks and regenerates a user's weekly plan. https://auctussystemsops.com

**IF they do not, or you are not sure — leave the field blank.** It is optional, and an
unsupported "Yes" to the model vendor is the single worst sentence in this application.

> **⚠ CHECK ONE THING BEFORE YOU PASTE THIS.** The question says *"with Claude or the Claude
> API."* Your resume says "multi-agent LLM system design" and does not name a provider, and this
> board is not going to assert which model calls sit behind which system. **If these run on
> Claude, say so explicitly — it is the strongest sentence available to you here. If some run on
> another provider, say "LLM" and name Claude only where it's true.** A programme run by the
> model vendor is the worst possible place to be imprecise about this.

**"What's something you've changed your mind about recently?"** *(500 characters max)* — paste

> That my problem was the top of the funnel. I built my pipeline to 970+ verified targets and
> moved 210+ into outreach on the assumption that volume was the constraint. It wasn't — I still
> haven't closed a client. The constraint was that I optimised the part I could automate instead
> of the part I'm bad at, which is the conversation itself. Building was the comfortable answer,
> and it cost me most of a year.

*(~430 characters. **Deliberately NOT the "I used to think the model was the hard part" answer**
— the reviewer flagged that as both a repeat of the answer above it and the most common epiphany
in the applicant pool.)*

### Community & Socials

| Field | Answer |
|---|---|
| Personal website (optional) | **https://auctussystemsops.com** — live, verified HTTP 200 on 2026-09-06 |
| Level of interest in social media (required) | ⚠ **YOURS.** Four options from "Low — I barely use it" to "Extremely interested". **Answer truthfully.** This programme runs on campus convening; over-claiming here buys you an obligation you don't want. |
| LinkedIn (required) | https://linkedin.com/in/kenneth-lionel73 |

### Other

| Field | Answer |
|---|---|
| How did you hear about this program? (required) | ⚠ There is **no "company website" option.** The list is: Next Gen Recruiter, Friend, Past/Current Ambassador, Professor, LinkedIn, Instagram, TikTok, Handshake, University job board, Career fair, Google search, Online ad, Other. **"Other"** is the accurate answer. |
| Which Anthropic student programs have you been part of? (required) | ⚠ The three options are all *"yes, this one"* — Claude Builder Clubs, CBC campus hackathon, Anthropic hackathon. **If none apply, leave the multi-select empty if the form allows it; if it forces a choice, say so in "Anything else".** |
| Anything else you'd like us to know? (optional, 500 chars) | **Written below** |
| Signature (required) | Sign it |

**"Anything else you'd like us to know?"** — paste

> I'd start the club inside Stillman, Seton Hall's business school, because the students who'd
> get the most out of it are the ones who don't call themselves builders yet — getting a finance
> sophomore to ship something is a different job from running a hackathon for people who already
> do. On capacity: I carry a lot, so I'd rather commit to 5-10 hours I actually spend. One build
> night a month and one speaker a semester is what that buys, and I'd rather over-deliver on that
> than drop a calendar in November.

*(~490 characters.)*

### Held in reserve — "What does human flourishing in a post-AGI world look like to you?"

**This question sits on the Graduate and Science PhD branches, not the undergraduate one.** If
the form shows it to you anyway, do not improvise at 1am. Paste this (100 words):

> Flourishing is having something real to be responsible for. The failure mode I'd worry about
> isn't scarcity, it's that judgment stops being anyone's job — the model proposes, everyone
> approves, and no one is on the hook for being wrong. I study finance, where the whole apparatus
> exists to make someone accountable for a call. I'd want the post-AGI version to keep that: work
> where a person still holds a view, defends it, and finds out. Abundance without accountability
> isn't flourishing, it's spectating. The useful question is what we choose to stay responsible
> for.

*(100 words.)*

### What's missing — you must supply

1. **A personal (non-SHU) email address.** Required field; `profile.yml` carries only
   `lionelke@shu.edu`. **This is a hard stop on the form.**
2. **Your minor**, or the correct N/A option. Not in `profile.yml`.
3. **One real number in the campus-leadership answer** — events run, attendance, analysts
   interviewed. See the flag above. **This is the single highest-value ten seconds in the
   application.**
4. **Which AI tools you actually use**, and **whether the Auctus systems run on Claude.** Both
   are yours by rule and one of them is the strongest sentence in the packet if it's true.
5. **Your social-media interest level.** Answer it truthfully, not strategically.
6. **The clock.** 11:59pm PT Saturday 12 September = **2:59am ET Sunday 13 September.**
   Applications are *"reviewed on a rolling basis"*, so filing on the 8th is read against a
   thinner pool than filing on the 12th.

---


---

## 🔴 4 — Dorm Room Fund · Investment Partner · **closes 2026-09-17 · 9 DAYS**

**Fit 89 — the highest-scoring role on this board that is open to you.** Re-verified live today;
deadline unchanged, apply URL confirmed live (HTTP 200, form title *"2026-2027 DRF Investment
Partner Application"*).

**Reviewed on a rolling basis**, so 9/17 is a backstop, not the decision date. **Applications
read in early September are read against a thinner pool than the ones read on the 17th.**

**Employer:** Dorm Room Fund (backed by First Round Capital) · **Role:** Investment Partner ·
**Closes 2026-09-17, 11:59PM ET — 9 DAYS** · **Time to submit: ~20 minutes.**

**Apply at:** https://airtable.com/appqmPpADYnxsdX19/shrqSqeIWppZTobUN
*(re-verified live 2026-08-31: HTTP 200, form title "2026-2027 DRF Investment Partner
Application")*

**CV to attach: `Lionel, Kenneth Resume - AI FOUNDER.pdf`** from
`C:\Users\lionelke\Downloads\resume-2026-08\`.
**ATS: PASS (2026-08-31)** — text layer 4,481 chars; name, email, phone and LinkedIn all parse;
section order intact. The 26.7% keyword figure is a false alarm — the misses are the fund's own
name split into bigrams ("dorm", "room", "room fund") and page furniture ("accepting",
"boston", "canadian"). **Nothing was added to the resume to chase it.** The one genuine
vocabulary gap is real and worth knowing: **"diligence" and "memo" appear nowhere on the
resume**, and they are core verbs in this posting.

**Reviewed 2026-08-31 — and the review killed three claims. This is the revised text.** The
first draft said he *"sits on an investment committee"* (he pitches to it), invented a
*"Newark startup base"*, and claimed *weekly conversations with NJ/NY operators* that no record
supports. All three are gone. **Read the version below, not any earlier one.**

### The one-liner to lead with

> Sophomore at Seton Hall who screened 300+ M&A targets professionally, pitches equity research
> to an investment committee, and runs an AI consultancy that does portfolio-support work for a
> living.

### Resume bullets — use as-is

- **Investment Banking Intern — Deal Sourcing, Acquisition Network** (Oct 2025–Mar 2026) —
  **screened 300+ lower middle-market targets** across manufacturing, automotive,
  transportation and legacy industrials via CIMs, P&Ls and full financial statements;
  **advanced 100+ to the pre-LOI stage.**
- **Co-Vice President, Hall Street Fund** (Seton Hall's
  student-managed investment fund) — produce healthcare-sector equity research and **pitch
  ideas to the investment committee**; authored the thesis behind a **200-share allocation to
  Merck & Co.**
- **Founder, Auctus Systems & Ops** — AI implementation consultancy for NJ/NY small and
  mid-market businesses, sold on a fixed build fee plus a monthly retainer; **shipped eight working systems** — an M&A deal-origination platform, a real-estate
  distress-scoring engine, a client portal with Stripe billing — on Node and Postgres backends.
  Architected and shipped the outbound system on Next.js, Node and Postgres — **970+ verified
  targets, 210+ moved into active outreach.**
- **Point72 Case Study (Oct 2025)** — built a three-statement model, DCF and comparable company
  analysis on Li Auto Inc. in a four-person team; delivered a Buy-rated pitch grounded in
  valuation, sensitivity and risk/reward analysis.
- **Founder, Alt. Ego** — consumer identity-intelligence platform on a Next.js and Postgres
  stack with an LLM-driven personalization layer; **targeting a 2026 beta.**
  *(Deliberately last and deliberately short — it is the only line here without a number, and
  next to Auctus it weakens the founder claim rather than doubling it.)*
- **BS Mathematical Finance, Seton Hall University** (Stillman School of Business), **GPA
  3.9/4.0**, expected May 2029.

### Statement of interest — paste

> I pitch to an investment committee. I'd like to sit on one that writes checks.
>
> At the Hall Street Fund, Seton Hall's student-managed fund, I cover healthcare and pitch
> ideas to the committee — including the thesis behind our 200-share position in Merck.
> Writing that and defending it to people who could vote it down is the closest thing I've done
> to this job, and I'll attach it if you want to see how I actually write. At Acquisition
> Network I screened over 300 lower middle-market targets through CIMs, P&Ls and full
> financials and moved 100-plus to pre-LOI — sourcing and triage at volume, on a clock.
>
> Where I'd be most useful is the half of the job most applicants skip. I run an AI
> implementation consultancy: I build and ship AI infrastructure into small and mid-market
> operations for a fee. Portfolio support isn't something I'd be learning to do here. It's what
> I sell.
>
> The honest gap: my network is operators, not student founders. I built the Auctus pipeline to
> 970 verified NJ/NY targets myself and taken self-sourced leads through discovery calls and proposals out of it. That's a real map of
> the New Jersey owner-operator base, and it's a region student VC doesn't cover — but it isn't
> a rolodex of nineteen-year-olds with repos, and I'd rather tell you that than dress it up.
> I'd be building that side, not inheriting it.

### Short answers — paste

**Why venture capital?**
> Because it's the only seat where building and evaluating are the same job. I've spent this
> year on both sides — screening 300 companies with financials in front of me, and building two
> of my own with nothing in front of me. What I don't have is early-stage judgment:
> underwriting a company that has a founder and a demo instead of two years of P&L. That's a
> specific thing, it's learnable, and it isn't available to me anywhere else.

**Why Dorm Room Fund specifically?**
> Because you back student founders, and that's the one category where I've been on the other
> side of the table this year rather than reading about it. And because the loop closes. At the
> Hall Street Fund I pitch and we allocate, but the universe is public equities and being wrong
> costs a grade. Here being wrong costs money with my name attached to it. I want the version
> where the scoreboard is real.

**Tell us about your network — what founders do you know?**
> Straight answer, because I think the dressed-up version is obvious: my network is operators,
> not student founders. Auctus sells AI implementation into NJ/NY small and mid-market
> businesses — I built that pipeline to 970+ verified targets and have carried self-sourced leads
> through discovery calls and proposals — no close yet, and I say so. At WOW Brand I grew the verified pool of New York small-business owners from 61 to
> over 1,100, each with a named owner and a direct line. That's a genuine, working map of the
> NY/NJ owner-operator base, and it's worth something concrete to a portfolio company trying to
> sell into that market. It is not a student-founder network and I'm not going to call it one.
> What I'd do about it is the reason I'm applying rather than asking to help from a distance:
> Seton Hall has no DRF presence, and I'd be building that network instead of inheriting one.
> I've built a network from zero twice this year — that's most of what Auctus and WOW Brand
> actually were.

**How would you support portfolio companies?**
> This is the part I could do on day one. Auctus implements AI infrastructure into operating
> businesses for a fee — sourcing systems, workflow automation, the plumbing between a model
> that works and a business that actually uses it. A pre-seed company with three engineers and
> no go-to-market motion is the customer I already serve; the only difference is I'd be doing it
> for the fund instead of on a retainer. Concretely: I'd help them build the outbound system I
> built for myself, which went from nothing to 970 verified targets and 210 in active outreach.
> Most partners can offer introductions. I can offer build hours.

**What industries are you most interested in, and why?**
> Applied AI in unglamorous operations — the layer between a working model and a business that
> uses it. I sell into that gap commercially, so I've watched the failure mode up close: the
> model is almost never the problem, the data and the trust are. Second, healthcare — I cover it
> at the Hall Street Fund, so I already read the filings and know where reimbursement risk
> sits, which is not something most people applying to a venture role can say. Third, consumer
> AI with a compounding data asset, which is what I'm building toward at Alt. Ego.

**What's a trend you think is underpriced right now?**
> The consensus answer is "wrappers have no moat, own the data," so I'll give you the one I
> actually hold, which comes from selling this stuff rather than reading about it: **AI
> deployment is a services business being underwritten as a software business.** Every implementation I've scoped for an operator took weeks of work that will never be
> productized, because the mess lives in the customer's own data and process, not in the model.
> Investors keep treating that services drag as an early-stage artifact that disappears at
> scale. For the operations layer I don't think it does — and the winners will be the ones who
> priced for it from the start rather than the ones promising a gross margin they'll spend
> three years failing to reach. Practically: I'd want services revenue disclosed separately
> instead of buried inside ARR, and I'd treat a company that resists that as having told me the
> answer.

**What company would you invest in and why?** ⚠ **THIS ONE NEEDS YOU — do not paste a
placeholder.**
> **Name one specific company and one number.** This is the closest thing to a work sample in
> the application and the one question where Auctus can't carry you. Hunter will not invent an
> investment view you'd have to defend in an interview. Build it on the services-margin answer
> above: name the company, name the figure you'd want to see before writing a check, and name
> what would make you wrong. **This has now blocked two applications — it was Pear's blocker
> too, and Pear closed unactioned on 08-09.** Ten minutes of your thinking unlocks it
> permanently.

**How would you spend 10-15 hours a week?**
> Roughly five sourcing, five on diligence and memos, the rest in partner meetings. The
> sourcing hours are genuinely cheap for me because they overlap with work I'm doing anyway —
> I'm in operator and founder conversations for Auctus regardless, and adding a DRF lens to
> them costs me almost nothing. The hours I'm actually buying are the diligence hours, and
> those are the ones I'm here for.

**How long could you serve?**
> I graduate in May 2029, so three full years. Your page says partners stay until they
> graduate — I'm early enough that you'd get most of that rather than a final-year cameo.

### ⭐ Attach or offer the Merck memo

The posting names **memo-writing as core to the job**, and the packet's strongest asset is a
written artifact he already owns: **the healthcare thesis behind the Hall Street Fund's
200-share Merck & Co. allocation.** If the form has any upload or link field, attach it. If it
doesn't, the statement of interest already offers it — *"I'll attach it if you want to see how I
actually write."* **A screener who reads one real memo learns more than the rest of the
application tells them.**

### What's missing — you must supply

1. **The investment pick.** See the flagged answer. It is the only thing genuinely blocking.
   **⭐ 2026-09-06: `areas/career/drf-investment-pick-prep.md`** now carries the research — three
   candidates with live figures, each framed as a test of your own services-margin thesis, plus
   the counterexample a screener will raise (**Palantir's 85% gross margin in Q2 2026**, which
   cuts against the strong form of your view). **It contains no answer and will not be given
   one** — the name, the number and the falsifier are yours.
2. **The Merck memo, in a sendable form.** ⚠ **2026-09-06 — IT IS NOT IN THIS REPO.** A
   full-tree search returns no memo, no draft, no file with the thesis in it; the only Merck hits
   are packet copy on this board and passing MRK mentions in kenny's market briefs. **The
   connected Google Drive cannot see it either, and that is not evidence of absence** — the Drive
   connector runs under `astanwa@`, not your `lionelke@shu.edu` account, so it was never able to
   look in the right place (`project_connectors_own_identity`). **Check your SHU Drive or the
   Hall Street Fund's shared folder yourself.** Four packets on this board offer this memo to
   employers. **Nothing on this box can produce it.**
3. **A live Alt. Ego link or public repo, if one exists.** If nothing is public, say nothing —
   do not link a half-built surface.
4. **The 10-15 hrs/week decision.** The real gate, and it is yours. You're carrying a full
   sophomore courseload, Auctus client work, Alt. Ego's beta, the Hall Street Fund, Consult
   Your Community and Stillman Exchange. **Applying is cheap; accepting is not.**

---

---


---

## 🟠 5 — JPMorganChase · Career.edYOU Academy · **closes 2026-09-18 (estimated) · 10 DAYS**

> **New to this queue today, and it should have been here yesterday.** It was sourced,
> scored 84 and packeted on 09-06 — and then never added to the queue page. See the
> defect note at the top of the not-in-queue section.

**Employer:** JPMorganChase · **Role:** Career.edYOU Academy ·
**No deadline is stated on JPMorganChase's own page. 2026-09-18 is an ESTIMATE from a second-hand
render of the registration form — read the provenance box before you trust it.** ·
**Time to submit: ~10 minutes.**

**Register at:** https://jpmc.recsolu.com/app/collect/event/HgFqy1_UgpzWpb1C54nl3g/registration

**CV to attach if asked: `Lionel, Kenneth Resume - FINANCE.pdf`** from
`C:\Users\lionelke\Downloads\resume-2026-08\`. **ATS: PASS.**

> **⚠ The registration form could not be retrieved — Yello renders entirely client-side** (529
> bytes, same wall as the Deutsche Bank sessions). **So the field list below is not the form's
> field list — it is every field `profile.yml` holds, which is a superset of what any event
> registration has ever asked.** If the form asks something not on it, that is expected and it is
> a question for you, not a defect in this sheet. **Nothing here was submitted, filled or
> automated.**

### The answer sheet — from `profile.yml`, zero `ASK_KENNETH` fields

| Field | Answer |
|---|---|
| First / Last name | Kenneth / Lionel |
| Email | lionelke@shu.edu |
| Phone | 917-703-1115 |
| School | Seton Hall University |
| College | Stillman School of Business |
| Degree | Bachelor of Science |
| Major | Mathematical Finance |
| GPA | 3.9 / 4.0 |
| Expected graduation | **May 2029** |
| Class year | Sophomore |
| Location | Hoboken, NJ |
| LinkedIn | https://linkedin.com/in/kenneth-lionel73 |
| Authorized to work in the US | Yes |
| Requires sponsorship now or in future | No / No |
| Resume | `Lionel, Kenneth Resume - FINANCE.pdf` |

### If there is a "why are you interested" or "areas of interest" box — paste

> JPMorganChase is the firm I've been aiming at since I chose the major, and I'd rather say that
> plainly than dress it up as general curiosity about the industry.
>
> I'm a Mathematical Finance sophomore at Seton Hall, Class of 2029, 3.9. I cover healthcare on
> our student-managed investment fund and wrote the thesis behind our Merck position, and across
> six months as a deal-sourcing intern I screened over 300 lower middle-market companies through
> CIMs and full financial statements.
>
> What I can't work out from the outside is how those two habits — forming a view, then having to
> defend it — actually map to a seat at a firm that runs Markets and Asset & Wealth Management
> and Investment Banking under one roof. Which of them owns which decision, what Markets looks
> like day to day against AWM, and what your process rewards in a sophomore rather than merely
> tolerates. A semester of sessions is a better way to learn that than inferring it from a job
> description the week applications open.

*(~155 words. Names the firm, names the specific businesses, and asks a question only this
programme answers — the three things the prior draft did not do.)*

### If it asks which lines of business interest you

**Markets / Sales & Trading first, then Asset & Wealth Management, then Investment Banking.**
That order is the compass as actually written — *S&T at an investment bank, or S&T in asset
management* — so AWM is the second seat, not IB. **Do not pick technology to look
differentiated.** The technology track will read his founder profile and route him away from the
markets seat he actually wants.

### The thing to do inside the programme, not on the form

**The value here is not the registration — it is the tracked participation and the sessions that
connect you to the recruiting team.** JPMorganChase's page states the programme is delivered as a
syllabus of sequential sessions across the semester. **It does NOT promise early consideration,
interview access, or any recruiting advantage — do not go in expecting one.** What it reliably
buys is exposure and a named recruiter. **Attend live, ask one specific question per session, and
get one recruiter's name out of it.** That name goes to extro. **A registration nobody attends is
worth less than the ten minutes it cost.**

### What's missing — you must supply

1. **Confirm the deadline on the registration page. JPMorganChase's own programme page states no
   deadline at all.** The 2026-09-18 date is second-hand, from a render of the Yello form this box
   could not reproduce. **It is the one field this packet cannot stand behind, and it is why this
   item is labelled `estimated` rather than given a countdown.**
2. **The semester decision, and it is real.** Sequential sessions with tracked participation
   through the fall, on top of a full courseload and — potentially — the Anthropic Builder Club,
   which runs September 2026 – June 2027 and closes in five days. **Registering is cheap. Being
   marked as an incomplete participant at the firm you most want is not.**
3. **The three numbers that decide #2 are not published anywhere.** The page says the syllabus must
   be *"completed in sequential order over the course of the semester"* and says **nothing about
   how many sessions, how long each runs, or hours per week.** That is not a retrieval failure —
   the information does not exist publicly. **Ask on the form or in session one, and decide after
   you have the answer.**

---


---

## 🚫 WHAT IS **NOT** ON THIS PAGE, AND WHY — the cap is 5 and it was not padded

**Thirteen roles qualify on the query and five fit.** Every deferral below is deliberate, and each one
names the date it enters.

| # | Role | Score | Closes | Days | Why deferred | Packet? |
|---|---|---|---|---|---|---|
| 6 | **Churchill Asset Mgmt** (Nuveen/TIAA) · Portfolio Analytics | 84 | 2026-09-23 | 15 | Enters **tomorrow** when items 1–2 expire | ✅ complete |
| 7 | **Federal Reserve Bank of New York** · Sophomore Career Exploration | 86 | 2026-09-28 | 20 | Enters when item 3 clears | ✅ complete |
| 8 | **Prudential Financial** · Finance Internship Program (FIP) | 78 | 2026-09-28 | 20 | **Blocked on a decision, not on time** — see below | ⏸ withheld |
| 9 | **Point72** · National Case Competition | 84 | 2026-10-01 | 23 | Behind three higher-scoring items | ✅ complete |
| 10 | **PwC** · Deals — Financial Due Diligence Intern, **Summer 2028** | 81 | 2026-10-02 *(est.)* | 24 | **His flagship cycle, and the only PwC Summer 2028 door open to a non-accounting major** | ✅ complete |
| 11 | **⭐ Goldman Sachs** · 2026 Emerging Leaders Series | **87** | 2026-10-04 | 26 | **Highest-value find of the pass. Deferred on date only.** | ✅ complete, reviewed |
| 12 | **Deutsche Bank** · Early Careers Info Session (Oct instance) | 74 | 2026-10-07 | 29 | Lowest score on the list | ✅ complete |
| 13 | **Blackstone** · Future Leaders | 86 | 2026-10-09 | 31 | Furthest out | ✅ complete |

**On #8, Prudential FIP — the only item here withheld for a reason other than the clock.** It is a
**paid 10-week Summer 2027 internship in Newark** whose stated window, *"graduating between December
2027 and May 2029,"* actually contains him — which almost no Summer 2027 seat at a large financial
institution does. **But Prudential caps applications at three per season** (*"Apply to up to three
roles that best match your interests and skills"*), he is eligible for **five** of their doors, and
FIP is the least on-compass of them (Corporate Finance, not markets — career vector 11/20).
**Writing its packet would silently argue for spending a scarce key on it. That call is Kenneth's
and it is due before 2026-09-28.** Say the word and the packet takes fifteen minutes.

---

## 🔄 ROLLING QUALIFIERS — seven packet-eligible roles this page structurally cannot rank

**The query requires a dated `closes:`. Seven open roles scoring ≥70 have none, so no ordering
exists for them and they can never enter this page on their own.** That is the same defect as
09-07 in a different costume — work already paid for that the action file cannot see — so they are
listed here rather than dropped.

| Role | Score | Packet | Note |
|---|---|---|---|
| **⭐ PGIM · 2027 Public and Private Credit, Sophomore Externship** | **87** | ✅ complete | **Graduation window terminates on his May 2029.** Newark. Ends in **first-round interviews for the Summer 2028 Internship Program**, travel and lodging paid. **No deadline is a reason to move, not to wait** — Prudential reserves the right to close on volume. |
| Garda Capital · Rates Trading Analyst Intern (S2027) | 84 | ✅ complete | Standing rolling item |
| PGIM Real Estate · 2027 Sophomore Externship | 83 | — | Same cohort, same three days, same building. **A second key in the cap.** |
| Garda Capital · Credit Trading Analyst Intern (S2027) | 82 | ✅ complete | Standing rolling item |
| HOF Capital · VC Investment Intern | 80 | ✅ complete | Standing rolling item |
| Cursor · Ambassadors | 77 | — | Standing rolling item |
| Flow Traders · Quantitative Trading Intern (S2027) | 75 | ✅ complete | Standing rolling item |
| KPMG · Advisory Talent Program 2027 interest form | 71 | ✅ complete | **Two minutes, live now.** KPMG's campus board is otherwise shut — zero Summer 2027 and zero Summer 2028 internships posted. This converts an unpublished date into an email. |

**`bin/career/queue_query.py` now prints this block on every run** so a rolling role cannot go
missing the way a dated one did on 09-07.

---

# ⭐ THE ITEM THAT IS NOT AN APPLICATION AND STILL MATTERS MOST

> ## The Summer 2028 cycle — your flagship, penultimate seat — is being recruited NOW, and this board spent eleven passes saying it was 18 months away.
>
> **Evercore, on its own candidate portal:** *"The 2028 Summer Analyst application will open on
> **September 8, 2026** and close on **November 15, 2026**."*
>
> **Deutsche Bank, on its own campus events:** *"Sophomores (graduating between December 2028 and
> July 2029) interested in our 2028 FIC **Sales, Trading and Structuring** summer internship
> program"* — recruiting **October 2026**.
>
> **BMO, today, on its own student-events page:** *"**Second-year undergraduate students** … BMO
> Capital Markets internship opportunities for **Summer 2028**."*
>
> **PGIM, today, on its own requisition:** *"graduating between December 2028 and **May 2029**"* →
> *"Complete first-round interviews for the **2028 Summer Internship Program**."*
>
> **Four employers, independently, in their own words.** `ROLE-SPEC.md` said this cycle opens
> "~early–mid 2027"; it was wrong by roughly six months and has been corrected.

### ✅ Checked again today, 2026-09-08 — the stated open date is TODAY and Evercore has NOT posted it

**The full external job board was retrieved and all 11 live vacancies enumerated.** The 2028 Summer
Analyst application is **not among them**. The only three "2028 Summer Analyst" items are
**school-restricted on-site intro registrations — UT Austin (10 Sep), UVA (24 Sep), Notre Dame
(5 Nov). None is Seton Hall and none is actionable.**

**Holding `watch`, `revisit: 2026-09-09`** — a requisition stated to open today can still post later
in the business day. **68 days remain to the stated 2026-11-15 close, which is enough to write that
packet once, properly, and not enough to write it twice.**

⚠ **And a related correction to something you believed coming into this pass.** You thought Evercore
**ISI**'s Summer 2027 applications opened today. **They closed on 2026-02-01, and you were never
eligible** — the requisition reads *"graduation date between December 2027 and June 2028."* The ISI
lane is real and it is the most on-compass seat on this board (**score 87**), but its next window is
the **2028** programme, estimated to open between now and January 2027.
See `roles/evercore-isi-equities-sales-trading-2028.md`.

⚠ **Do not register for the Evercore Wealth Management panel or programme.** Both are class of 2028
— the programme requisition says *"Undergraduate – Junior (Class of 2028)"* in three words. Boarded
at 45 and 31 (`watch`) purely so no future pass mistakes a 15 November deadline for an opening.

---

## 📌 STILL NEEDS A BROWSER, NOT AN AGENT

1. **Nomura** — Explore Nomura Freshman & Sophomore Program. First-party posting exists at
   `nomuracampus.tal.net/candidate/postings/249`; an **ALTCHA bot gate** has stopped retrieval three
   times. Standing since 08-31.
2. **Morgan Stanley** — ECONNRESET / 403 on every attempt. Standing since 08-24.
3. **Citadel Securities** — "Discover Citadel Securities" 403s on every route including headless.
   Reported grad window *"December 2027 – June 2029"* would be his; **unverified, aggregator-only,
   and it is not being boarded on that basis.**

> ### ✅ RESOLVED TODAY — Goldman Sachs comes off this list after four passes.
> It sat here as "403 ×3, hand to Kenneth." **The 403 was `goldmansachs.com`, the marketing
> domain — not the programme.** Goldman's actual ATS, `recruiting360.avature.net`, returns 200 and
> renders in full. **Standing method, and it should be tried before anything else is escalated to a
> manual browser check: when a careers marketing page blocks, go to the employer's ATS** — Avature,
> Workday, Greenhouse, tal.net, Taleo. **Workday specifically is retrievable through its public
> `/wday/cxs/` JSON endpoint even when the rendered page is an empty shell**, which is how all four
> PGIM/Prudential requisitions were verified today.

## 🔻 ONE REFERRAL, NAMED AND NOT DRAFTED

**`areas/network/contacts/mehmet-kinak.md` — Global Head, Equity Trading, T. Rowe Price.**
`priority: high`, no first touch and no planned first touch, sourced 2026-08-27 from T. Rowe Price's
own bio page. **Carried over unchanged from 09-07 and still not drafted.**

**Extro is 20+ drafts deep unsent, so nothing new was generated this pass either.** Two facts were
produced today that belong to extro rather than to hunter, and they are handed over as facts:

- **PGIM is headquartered in Newark, NJ — one town from Seton Hall — and the alumni CRM has no PGIM
  or Prudential contact.** That is a gap for `pirate`'s Seton Hall alumni lane, not an outreach task.
- **The Summer 2028 warm-up window is ~68 days, not 18 months.** Every cadence assumption behind the
  markets-contact outreach calendar was built on the wrong date.
