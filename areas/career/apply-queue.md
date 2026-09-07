---
owner: hunter
updated: 2026-09-07
live_count: 5
last_verified: 2026-09-07
---

# Apply queue

**Everything you need is on this page.** Every packet below is finished text with the resume
named, the ATS run, and a cold reviewer's corrections already applied.

**5 live items · ~63 minutes for all five · every one has a real, re-verified deadline.**

**Submissions to date: 0.** Stated once, as a number.

---

## ⏱ THE WHOLE QUEUE, IN ORDER, WITH THE CLOCK — days recomputed 2026-09-07

| # | Employer | Closes | **Days** | Time | The one thing that blocks it |
|---|---|---|---|---|---|
| **1** | **Deutsche Bank** — Early Careers Info Session + 3 Insight Series | **TONIGHT 2026-09-07**, 11:59pm EST | **0** | ~8 min all four | **Nothing. Zero blockers, zero ASK_KENNETH fields.** |
| **2** | **Anthropic** — Claude Campus Ambassador / Builder Club | **2026-09-12**, 11:59pm PT | **5** | ~25 min | A personal (non-SHU) email, and one real number from a Hall Street event. |
| **3** | **Dorm Room Fund** — Investment Partner | **2026-09-17** | **10** | ~20 min | One named investment pick. Yours. |
| **4** | **JPMorganChase** — Career.edYOU Academy | **2026-09-18** *(estimated)* | **11** | ~10 min | **Nothing.** Confirm the date on the form — it is the one field not first-party verified. |
| **5** | **Churchill Asset Mgmt** (Nuveen/TIAA) — Portfolio Analytics | **2026-09-23** | **16** | ~20 min | A TIAA Workday account. Paid, $30.00/hr, New York. |

### ⚠ Three items were pushed OFF this queue by the cap. Two of them have lead times, so read this rather than assuming they can wait.

| Was | Closes | Days | Why it still needs your calendar |
|---|---|---|---|
| **NY Fed** — Sophomore Career Exploration (86) | 2026-09-28 | **21** | **The highest-scoring dated role on the board that is not on this page.** 12 open requisitions, *"Expected graduation between Winter 2028 & Spring 2029"* verbatim. Re-verified today. **First in line the moment Anthropic closes on 09-12.** |
| **Point72** — Academy National Case Competition (84) | 2026-10-01 | **24** | **The form is 10 minutes; finding 1–3 Seton Hall teammates is not.** That lead time does not shrink because the item moved down a list. Start asking now. |
| **Blackstone** — US Future Leaders (86) | 2026-10-09 | **32** | **Pymetrics games + a digital interview must be COMPLETE by the deadline, not started.** Re-verified today: *"11:59PM EST on Friday, October 9, 2026."* A 32-day runway on a multi-step assessment is not the same as a 32-day runway on a form. |

**All three keep their full packets in `areas/career/drafts/`. Nothing was deleted — they were
out-ranked on close date, which is the rule this queue is sorted by.**

---

# ⏰ THE ONLY THING ON THIS PAGE THAT EXPIRES TODAY

> ## Deutsche Bank's Early Careers Info Session closes **tonight, 11:59pm EST.** It is a two-minute form with no blockers.
>
> Verbatim from DB's own events feed, retrieved today:
> *"Registration Deadline: 11:59pm EST, September 7th, 2026"*
>
> **This board carried that registration link yesterday with no deadline attached to it.** It sat
> in the DB packet's link table labelled only with its *session* date (2026-09-08). **A link in a
> packet without its own deadline is an untracked deadline**, and this one had less than 48 hours
> on it. It is now its own tracked role file, `roles/deutsche-bank-early-careers-info-session.md`.
>
> **And now the part that should stop you sprinting.** The same session **repeats on 2026-10-08,
> 2026-11-10 and 2026-12-10**, each closing the evening before. **Missing tonight costs a month,
> not a cycle.** Both halves are stated because a deadline you can't act on is worth less than a
> deadline you can plan around.

---

# ⭐ WHAT CHANGED TODAY

**1. Every deadline on this queue was re-verified first-party before anything new was sourced.**
All five apply URLs return HTTP 200. Blackstone still reads *"11:59PM EST on Friday, October 9,
2026"*; DRF still reads *"Applications close 09/17 for ... NY & Midwest"*; Anthropic's Typeform is
still live. **Nothing moved. Days-remaining recomputed and restated above as numbers.**

**2. The sweep's two FAILs were both false alarms, and both would have cost something if obeyed.**
- `deutsche-bank-virtual-insight-series.md` → `REFUSED_SSRF`: **all three registration URLs return
  HTTP 200.** The checker refuses to follow plain `http://`, which these are, and reported its own
  refusal as a failure.
- `future-founders-fellowship.md` → `403`: **transient bot wall, renders fine on retry** (les-00003
  held for the second pass running). Its content is a separate problem — see below.

**3. A summarizer tried to kill the Anthropic application today.** Asked to read the programme
page, it reported *"the application deadline has passed"* and called it *"a historical page from a
previous program cycle"* — **in the same breath as quoting the programme running "September 2026
to June 2027."** The quote was right; the inference was wrong. The form is live and returns HTTP
200. **Had that been taken at face value, the highest-edge-fit item on the board would have been
killed five days before its deadline.**

**4. Evercore's 2028 Summer Analyst requisition has NOT posted yet — checked today.** Its portal
carries one live item and it is not that. **This is consistent with the recorded open date of
2026-09-08, i.e. tomorrow.** No packet written against a requisition that does not exist. See the
box at the bottom.

---

## 🟥 1 — Deutsche Bank · Early Careers Info Session + Virtual Insight Series · **NEAREST DEADLINE TONIGHT 2026-09-07, 11:59pm EST — 0 DAYS**

> **Read this first: this is the only item on the queue with NO blocker of any kind.** Every field
> resolves from `profile.yml` with no `ASK_KENNETH`. It is two minutes. **If the submitted counter
> is going to move off zero this week, it moves here.**

**Employer:** Deutsche Bank AG · **Role:** Virtual Insight Series, Corporate Bank ·
**Nearest registration deadline: the Early Careers Info Session, TONIGHT 2026-09-07 11:59pm EST — 0 DAYS** ·
**Time to submit: ~2 minutes each, ~8 minutes for all four.**

**Register at** (each session is a separate link, all retrieved from DB's own feed):

| Session | Register |
|---|---|
| Institutional Cash Management | http://db.recsolu.com/app/collect/event/C_38jqs1kGUKpJT73k1TlA |
| Strategic Corporate Lending | http://db.recsolu.com/app/collect/event/_yN1gDt6eyK7WoY7H7Su3g |
| Corporate Cash Management | http://db.recsolu.com/app/collect/event/AQWdujo2yvzx3ZU4Z8S3DA |
| ⏰ **Early Careers Info Session** — session 2026-09-08 4pm ET, **registration closes TONIGHT 2026-09-07 11:59pm EST** | http://db.recsolu.com/app/collect/event/YFj83aiwLRHC8pVbk88Ynw |

**CV to attach if asked: `Lionel, Kenneth Resume - FINANCE.pdf`** from
`C:\Users\lionelke\Downloads\resume-2026-08\`.

> **⚠ The registration form itself could not be retrieved — it renders client-side (the page is a
> 529-byte shell over a JS app).** The links return HTTP 200 and are live; the field list is not
> knowable without opening them in a browser. **That is a fetch limitation, not a problem with
> the event** (`les-00003`). Everything a Yello event form normally asks is answered below.

### The answer sheet — everything these forms ask, from `profile.yml`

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

### If there is a free-text "why are you interested" box — paste

> I'm a Mathematical Finance sophomore at Seton Hall and I cover healthcare on our
> student-managed fund, so I read filings and form views for a living already. What I have never
> seen is the plumbing underneath — how corporate clients actually move and hold cash, and how a
> bank prices that. That's a gap I can't close from the outside, and an hour with the people who
> do it is the cheapest way to start.

### The one question to ask on the call

**Ask about the Summer 2028 timeline, not about the product.** Everyone on that Zoom will ask a
product question. **Deutsche Bank's own campus events say they are seeking class of 2029 for
Summer 2028 now** — so ask when the 2028 Summer Analyst applications open for students at
schools DB does not visit on campus, and how a Seton Hall student should be in that process.
**That is a question the recruiter can act on and the other attendees will not ask.**

### What's missing — you must supply

1. **Nothing.** Every field resolves from `profile.yml` with no `ASK_KENNETH`. **This is a Tier A
   reversible interest signal by `profile.yml`'s own submit policy** — an event registration, not
   a scored application — and it is still yours to click.
2. **One hour on 2026-09-10, 09-15 and/or 09-22, 5:00–6:00pm** for the Insight Series. Register
   for all three if you want; they are separate sessions on separate products.
3. **One hour on 2026-09-08, 4:00–5:00pm ET** for the Early Careers Info Session — the one whose
   registration closes tonight. If tonight is gone, the identical session runs **2026-10-08**
   (`.../uTnVHqbf3dEnDrzaHzD28A`), **2026-11-10** (`.../EJKrhIAlovFPiBDmNCs37A`) and **2026-12-10**
   (`.../u79y511PEUz8LpfND-zZgQ`), each closing the evening before.

---

## 🟦 2 — Anthropic · Claude Campus Ambassador (Builder Club) · **closes 2026-09-12, 11:59pm PT — 5 DAYS**

**Employer:** Anthropic PBC · **Role:** Claude Campus Ambassador, undergraduate track ·
**Closes 2026-09-12, 11:59pm PT — 5 DAYS** · **Time to submit: ~25 minutes**, and the number is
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

## 🔴 3 — Dorm Room Fund · Investment Partner · **closes 2026-09-17 · 10 DAYS**

**Fit 89 — the highest-scoring role on this board that is open to you.** Re-verified live today;
deadline unchanged, apply URL confirmed live (HTTP 200, form title *"2026-2027 DRF Investment
Partner Application"*).

**Reviewed on a rolling basis**, so 9/17 is a backstop, not the decision date. **Applications
read in early September are read against a thinner pool than the ones read on the 17th.**

**Employer:** Dorm Room Fund (backed by First Round Capital) · **Role:** Investment Partner ·
**Closes 2026-09-17, 11:59PM ET — 10 DAYS** · **Time to submit: ~20 minutes.**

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

## 🟠 4 — JPMorganChase · Career.edYOU Academy · **closes 2026-09-18 (estimated) · 11 DAYS**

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

## 🟡 5 — Churchill Asset Management (Nuveen/TIAA) · Portfolio Analytics · **closes 2026-09-23 · 16 DAYS**

> **Also new to this queue today, same reason.** Scored 84 on 09-06 with a dated 16-day
> deadline and never reached this page. **Re-verified first-party today:** TIAA's Workday
> returns `endDate: 2026-09-23` as a structured field *and* *"Anticipated Posting End Date:
> 2026-09-23"* in the body, and the eligibility line reads *"rising Junior or rising Senior
> **(Class of 2028 or 2029)**"* — his class year, in writing, on a **paid ($30.00/hour) New
> York seat**. That combination is rare enough on this board to outrank two items that
> close later.

**Employer:** Churchill Asset Management (Nuveen/TIAA) · **Role:** Churchill Summer Internship:
Portfolio Analytics · **Closes 2026-09-23 — 16 DAYS** · **Time to submit: ~20 minutes**, most of
it Workday account setup the first time.

**Apply at:**
https://tiaa.wd1.myworkdayjobs.com/Search/job/New-York-NY-USA/Churchill-Summer-Internship--Portfolio-Analytics_R260800505-1

**CV to attach: `Lionel, Kenneth Resume - FINANCE.pdf`.** **ATS: PASS.**
**Attach FINANCE and not AI FOUNDER even though the posting names Python** — FINANCE carries
Python on its skills line *and* leads with Acquisition Network, the Hall Street Fund and the Li
Auto model, which is what a portfolio-analytics screener is reading for. AI FOUNDER buries all
three under founder material.

> **⚠ TIAA's Workday needs an account. Hunter never creates one.** You create it, you attach the
> PDF, you click submit.

### The one-liner to lead with

> **Class of 2029, BS Mathematical Finance, 3.9, based in Hoboken NJ.** I screened 300+ private
> lower middle-market companies through full financial statements on a professional deal desk, and
> I write Python against Postgres every week — pointed at private credit marks.

### Resume bullets — use as-is

- **Investment Banking Intern — Deal Sourcing, Acquisition Network** — **screened 300+ lower
  middle-market targets** across manufacturing, automotive, transportation and legacy industrials
  through **CIMs, P&Ls and full financial statements**, assessing business quality, earnings
  durability and customer concentration; **advanced 100+ to the pre-LOI stage.** *(This is private
  credit's underlying skill: reading a private borrower's statements when there is no market
  price.)*
- **Co-Vice President, Hall Street Fund** (student-managed investment fund) — produce
  healthcare-sector equity research and pitch to the investment committee; **authored the thesis
  behind a 200-share allocation to Merck & Co.**; develop sector views from filings, sell-side
  estimates and macro data and defend them against committee challenge.
- **Point72 Equity Research Case Study (Oct 2025)** — built a **three-statement model, DCF and
  comparable company analysis** on Li Auto Inc. in a four-person team; Buy-rated pitch grounded in
  valuation, sensitivity and an explicit risk/reward case.
- **Founder, Auctus Systems & Ops** — architected and shipped the outbound system end to end on
  Next.js, Node and **Postgres**; built a deterministic evidence gate that scores and filters every
  record before it can be used, and **wrote the intent-scoring layer in Python** — time-decayed,
  inverse-prevalence-weighted signal scoring with a stored evidence trail per record. 970+
  verified targets, 210+ into active outreach.
- **Student Intern Worker, Seton Hall Accounts Payable** — processed **70–100 vendor invoices per
  day** through Accounts Payable, inbound and outbound, in Unimarket and Banner Finance.
- **BS Mathematical Finance, Seton Hall University** (Stillman School of Business), **GPA
  3.9/4.0**, expected **May 2029.**

### Cover letter — paste

> I'm applying to Portfolio Analytics because the hard part of private credit is the part I've
> already had to do badly and then do properly: forming a view on a company when there is no
> market price to check yourself against.
>
> I'm a Mathematical Finance sophomore at Seton Hall with a 3.9. At Acquisition Network I screened
> over 300 lower middle-market companies through CIMs, P&Ls and full financial statements —
> earnings durability, customer concentration, what the add-backs were hiding — and advanced
> 100-plus to pre-LOI. That is the same evidence base a private credit mark rests on, just used
> for a different decision. On the Hall Street Fund I cover healthcare and wrote the thesis behind
> our 200-share Merck position, and I built a three-statement model, DCF and comps set on Li Auto
> for a four-person Point72 case study.
>
> On the technical line, straight: **I have not used Power BI or Tableau.** What I do use is
> Python against Postgres. The scoring layer in my own pipeline is mine — it ranks records on
> observed, dated signals with decay and inverse-prevalence weighting instead of static
> firmographics, and it writes out the evidence trail behind every score. That is closer to
> performance attribution than to a dashboard, which is the half of this seat I'd be useful in on
> day one and the half I'd be learning.
>
> What I want from a summer here is a standard that isn't mine. Every number I've produced, I also
> chose the assumptions for. Marking illiquid positions is where that stops being possible.

*(~250 words.)*

### ⚠ The gap in this application, and how to answer it when they raise it

**The posting's first listed duty is *"Calculation, review and delivery of performance metrics and
investment track records."* He has never done that.** Not IRR, not MOIC, not TWR, not gross-vs-net,
not vintage-year track-record construction. **Every piece of evidence in this packet is
underwriting evidence, and underwriting is a different job from measuring what the underwriting
returned.** Do not paper over it — they will find out in fifteen seconds.

**If asked "what do you know about performance measurement?" — say this:**

> Honestly, less than I know about the underwriting side. I've built the view on a company —
> screening 300-plus private borrowers through CIMs and full statements, and writing an equity
> thesis I had to defend to a committee. What I have not done is construct or audit a track
> record: IRR versus MOIC, gross versus net, how a vintage gets compared to a benchmark that
> doesn't really match it. I know those are the questions and I know I can't answer them yet. The
> closest thing I've built is a scoring layer that has to reproduce why it scored something the
> way it did, months later, from stored evidence — which is the same discipline pointed at a
> different problem.

### Short-answer bank

**Why private credit?**
> Because it is the version of company analysis where you cannot outsource the judgment to a
> price. In public equities I can be wrong and the tape tells me within a quarter. In a private
> credit book the mark *is* the judgment, and it has to survive an auditor and an investor who
> both want to know why. I spent six months reading private company statements for a sourcing
> desk and the thing that stayed with me is how much of the answer is not in the numbers — it's
> customer concentration, it's whether the owner is the business. That's the muscle this uses.

**Why Churchill?**
> Because of who you lend to. Churchill finances **U.S. middle market private equity firms and
> their portfolio companies** — first lien, unitranche, second lien, mezzanine — and the companies
> I spent six months reading are the same companies, one rung down. I screened lower middle-market
> manufacturers, transportation and legacy industrials through their CIMs and P&Ls for a sourcing
> desk. I already know what those financials look like, what the owner-operator concentration
> problem looks like, and how little of the story is in the EBITDA line.
>
> The second reason is scale against structure: **$52 billion of committed capital run by roughly
> 200 professionals across five offices.** That ratio is why analytics has to be a real function
> here rather than a spreadsheet someone maintains on the side — and it is why the analytics seat
> sits next to the Investor Solutions Group rather than behind it.

**Walk me through how you'd analyse a private borrower.** ⚠ **YOURS — prepare it, don't improvise.**
> Structure: capital structure and where the loan sits · leverage and coverage (net debt/EBITDA,
> interest coverage, fixed-charge coverage) · quality of earnings and what the add-backs are doing
> · cash conversion, not just EBITDA · customer and supplier concentration · covenant package and
> what actually trips first · sponsor behaviour and what happens in a downside. **You have the raw
> reps from screening 300+ CIMs and P&Ls — build it on those, and say plainly where a method stops
> applying rather than reaching.**

*(Prep note, not for pasting: if this converts to an interview, this is the question to drill.)*

**How comfortable are you with SQL and Python, honestly?**
> Honestly: Python I use to build things that run without me, Postgres is where the data sits, and
> I write the SQL against it. What I have not done is production data engineering or BI dashboard
> work — no Power BI, no Tableau. If the seat needs a dashboard built in a tool I haven't used, I'd
> pick it up, but I'd rather you know which half of that line I actually clear.

**What's the hardest thing you've had to be honest about recently?**
> That my own company hasn't closed a client. I've built the pipeline — 970-plus verified targets,
> 210-plus into outreach — carried self-sourced leads through discovery calls and proposals, and
> the number is still zero. I spent eight months optimising the part I could automate instead of the
> part I'm bad at. It's the most useful thing I've learned and it's not on a resume.

### What's missing — you must supply

1. **A TIAA Workday account.** Hunter never creates accounts.
2. **The private-borrower technical answer**, above. Not a submission blocker; it is the
   interview.
3. **A decision on the second application** — Responsible Investing (R260800506-1), same city,
   same form, same deadline. **Two is defensible. Seven is spraying.**
4. **Your transcript**, if the portal asks. Fourth item on this board threatened by it.

---

## 🚫 WHAT IS **NOT** IN THIS QUEUE, AND WHY — the cap is 5 and it was not padded

> ### ⚠ THE DEFECT THAT CHANGED THIS PAGE TODAY: three dated roles scoring 84–86 were on the board and not on the queue.
>
> **JPMorganChase (84, 11 days), Churchill (84, 16 days) and the NY Fed (86, 21 days) were all
> sourced, scored, packeted — and never added to this page.** All three role files were written
> at the very end of yesterday's pass, **after** the queue had already been saved. Yesterday's
> queue then described itself as *"ordered by close date"* while three items closing sooner than
> its #4 and #5 sat outside it.
>
> **This is a worse failure than a missed source.** A role that was never found costs nothing you
> can see. A role that was found, verified, scored 86 and then left off the action page is work
> already paid for and thrown away — and the page still reads as complete.
>
> **The fix is mechanical, not a resolution to be more careful:** the queue must be rebuilt from a
> query over the role files (`status: open` + dated `closes:` + `score >= 70`, sorted by
> `closes`), not assembled by hand from what the pass happens to remember writing. That query is
> five lines and it is what caught this today.

**Roles on this board with complete, cold-reviewed packets that did not get a slot.** That
is the cap working. Every one of them is reproduced in full in `areas/career/drafts/`.

### The cheap ones — if you want to move the counter, these are the shortest paths

| Role | Score | Time | Why it lost the slot |
|---|---|---|---|
| **NewForm** — BD Intern | 70 | **~4 min** | **The cheapest complete application this board has ever produced.** Four fields: name, email, resume, and a required Portfolio URL — which `auctussystemsops.com` satisfies. No essay, no account. It lost only because five items have hard dates and it has none. `roles/newform-bd-intern.md` |
| **Garda Capital** — Rates, then Credit | 84 / 82 | ~10 min each | Rolling, day 8. On-compass S&T desk seats, $55/hr, no class-year wall, letters written. **One page: `areas/career/garda-fill-sheet.md`** |
| **Revise Robotics** — BD Intern | 74 | ~12 min | Five fields, two essays, **both written**. In-person Brooklyn; hours are unstated and that is the question to ask. `roles/revise-robotics-bd-intern.md` |
| **Simular** — GTM Intern, Growth Ops | 78 | ~18 min | **The only remote, part-time-eligible role on the board.** Needs two dates and a salary number only you can give. `roles/simular-gtm-intern-growth-ops.md` |

### The peer-set sweep — banks checked today on the Evercore/DB Summer-2028 clock, and what they said

**The sweep's job was to find the other firms opening a class-of-2029 application this fall. The
honest result is that Evercore is early and almost nobody else is open yet.**

| Firm | First-party finding |
|---|---|
| **Stifel** — Sophomore Explorers | **Not open.** The only edition Stifel publishes is the **2024** one (*"Application deadline: Tuesday, October 31, 2023"*); its live iCIMS board returns **zero** hits for `sophomore` and `explorer`. **Boarded at 52 `watch` with `revisit: 2026-10-01`** because the historic apply path is a single email, not a portal — `roles/stifel-sophomore-explorers.md` |
| **Alvarez & Marsal** | **Open, and not his.** A live campus wave with a hard **September 16, 2026** deadline — but all 12 US summer postings are Summer **2027** with *"Earliest Graduation Date: December 2027 Latest Graduation Date: June 2028"*. **Class of 2028.** Zero Summer 2028 postings, no sophomore programme. |
| **Ducera Partners** (campus) · **Solomon Partners** (students & graduates) | Both Greenhouse boards: **"There are no current openings."** |
| **PJT Partners** · **Rothschild & Co** | No live 2028 requisition on either first-party surface. |

**Recorded so no future pass re-sweeps them blindly.** Together with the firms already cleared on
09-06 (BofA, Jefferies, Wells Fargo, Guggenheim, Piper Sandler, Mizuho, Lazard, Centerview,
Perella Weinberg, William Blair), **the peer set is now largely mapped, and it says the same
thing: Evercore's 09-08 date is genuinely early, and the rest of the boutique wave lands
Dec 2026 – Feb 2027.**

### Sourced today and deliberately NOT queued — both are `watch`, both below the 70 bar

| Role | Score | Why it is not here |
|---|---|---|
| **Deutsche Bank (UK)** — FIC + IBCM Virtual Spotlight, 2026-09-15 | 58 | **The closest thing to a Sales & Trading event this board has found** — *"Whether it's in Sales, Trading, Structuring or Financing"* — and its stated window, *"students graduating between 2027 – 2029, but open to all"*, contains you. **But DB's own feed tags both events `region: UK`.** They feed the UK Spring Insight / graduate pipeline, not the US Summer 2028 process you actually want, and 17:00 UKT is noon ET on a class day. `roles/deutsche-bank-virtual-spotlight-uk.md` |
| **Evercore** — 2027 Summer Internship Wealth Management Panel, 2026-09-17 | 45 | Class of 2028's event. See the box at the bottom of this page. `roles/evercore-wealth-management-panel-2027.md` |

### The high scorers with no deadline

| Role | Score | Why it lost the slot |
|---|---|---|
| **Houlihan Lokey** — Summer 2027 Research Intern, Portfolio Valuation, NY | **87** | **Net-new today, and the second paid Summer 2027 seat ever found whose stated window contains May 2029** — *"graduation date between December 2027 and June 2029."* No close date stated, so it does not displace a dated item. **First promotion when Anthropic closes on 09-12.** `roles/houlihan-lokey-portfolio-valuation-intern-2027.md` |
| **Quadrillion Labs** — SWE Intern | 91 | Highest score on the board. No deadline, live 44 days. |
| **T. Rowe Price** — Equity Research Intern | 82 | No deadline. Baltimore is a relocation decision, not a packet decision. |
| **Verition** (82) · **SIG Discovery** (83) · **Emergent Ventures** (81) · **HOF Capital** (80) · **Optiver** (80) · **Flow Traders** (75) | | All packeted, none dated inside 40 days, or blocked on something only you hold (HOF: SAT/ACT; Emergent: two budget fields). |

### Deliberately not packeted

**Cursor Ambassadors** (77) — and this one is a real decision, not a cap. **Cursor's own FAQ
prefers you not hold another advocacy programme, and Anthropic's form asks whether you already
do.** Applying to Cursor this week would cost you the better-paid, better-fitting Anthropic seat
for nothing. **Anthropic first. Cursor is rolling with no cliff.** `roles/cursor-ambassadors.md`

---

# ⭐ THE THING ON THIS PAGE THAT IS NOT AN APPLICATION, AND MATTERS MORE THAN FOUR OF THEM

> ## Your Summer 2028 cycle opens on Tuesday. This board has been telling you it was 18 months away.
>
> **Evercore, on its own candidate portal, retrieved 2026-09-06:**
> *"The 2028 Summer Analyst application will open on **September 8, 2026** and close on
> **November 15, 2026**."*
>
> **Deutsche Bank, on its own campus events, same day:**
> *"We are currently seeking current sophomores (**Class of 2029**) for Summer 2028 Internship
> opportunities"* — and, for markets: *"Sophomores (graduating between December 2028 and July
> 2029) interested in our 2028 FIC **Sales, Trading and Structuring** summer internship program."*
> Recruiting **October 2026**.
>
> **Summer 2028 is the summer after your junior year. It is the penultimate seat — the one that
> converts to a full-time offer.** `ROLE-SPEC.md` said that cycle opens "~early–mid 2027." It was
> wrong by about six months, the spec is corrected, and **eleven passes of this board told you the
> S&T lane had nothing to do until 2027.** That advice is retired.
>
> **What it changes, concretely:** the warm-up window for every markets contact in the CRM is
> **69 days, not 18 months.** `roles/evercore-summer-analyst-2028.md` — `revisit: 2026-09-08`,
> and hunter writes that packet the day the requisition exists and not before.
>
> ### ✅ Checked again today, 2026-09-07: the requisition has NOT posted early.
> Evercore's public vacancy list carries exactly one live item — *"Evercore 2027 Summer
> Internship Wealth Management Panel"* (17 Sept) — and no 2028 Summer Analyst application.
> **That is confirmation, not a problem:** the stated open date is tomorrow. **Tomorrow's pass
> writes that packet.**
>
> ⚠ **And do not register for that Wealth Management panel.** It is *"for prospective 2027
> Interns"* — Evercore's Summer 2027 seat is the penultimate summer for the **class of 2028**,
> not yours. Turning up to it nine days before your own cycle opens at the same firm is a bad
> first impression for no gain. Boarded at 45 (`watch`) purely so no future pass mistakes it for
> an opening: `roles/evercore-wealth-management-panel-2027.md`.

---

## 📌 STILL NEEDS A BROWSER, NOT AN AGENT

1. **Nomura** — Explore Nomura Freshman & Sophomore Program. First-party posting exists at
   `nomuracampus.tal.net/candidate/postings/249`; an **ALTCHA bot gate** has stopped retrieval
   three times. Standing since 08-31.
2. **Goldman Sachs (403 ×3)** and **Morgan Stanley (ECONNRESET ×3)** — still unretrieved.
   Standing since 08-24.

## 🔻 ONE REFERRAL, NAMED AND NOT DRAFTED

**`areas/network/contacts/mehmet-kinak.md` — Global Head, Equity Trading, T. Rowe Price.**
`priority: high`, **no first touch and no planned first touch**, sourced 2026-08-27 from T. Rowe
Price's own bio page. **This displaces nothing and adds nothing to extro's pile: it is named
because it attaches to a packet already on this board** (T. Rowe Price Equity Research), which the
Two Sigma path does not — that one attaches to a `watch` item. Same firm, different function
(trading, not research), so it is an awareness touch and not a referral ask, and it should be
weighed on that basis.

**Extro is 20+ drafts deep unsent. This is one name, handed over, with nothing drafted.**
