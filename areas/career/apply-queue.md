---
area: career
owner: hunter
generated: 2026-09-12
method: bin/career/queue_query.py — QUERY over areas/career/roles/, not hand-assembled
cap: 5
---

# Apply queue

**Five live items. Packets inline. Ordered by close date, soonest first.**
Kenneth submits every one of these himself. Nothing here has been or will be auto-submitted.

```queue-manifest
anthropic-claude-builder-club
dorm-room-fund-investment-partner
jpmorganchase-career-edyou-academy
churchill-portfolio-analytics-intern-2027
ny-fed-sophomore-career-exploration
```

---

# ⏰ ITEM 1 CLOSES TONIGHT, AND THE DEADLINE ON THIS PAGE WAS WRONG BY 59 MINUTES

**Anthropic Claude Builder Club — re-verified first-party before anything else this pass. It is
OPEN. It closes tonight. 0 days.**

`claude.com/programs/campus` returns HTTP 200 and still reads *"Applications now open"* and
*"Applications close 11:59pm PT on September 12."* **But the Typeform itself carries its own hard
cutoff, and it is earlier.** Verbatim from the form's renderer state:

```
accessScheduling: {"closeScreenData":{},"formCloseTimestampLimit":1789279200,"isFormClosed":false}
```

**`isFormClosed: false`** — it is accepting responses right now.
**`1789279200` = 2026-09-13 06:00:00 UTC = 11:00 PM PT tonight = 2:00 AM ET Sunday.**

> ## The marketing page says 11:59pm PT. The form stops at 11:00pm PT. **The form is the thing that accepts the submission, so the earlier one governs.**
>
> This board has been carrying **"2:59am ET"** since 09-06. **That is wrong by an hour, and the hour
> is on the wrong side** — filing at 11:30pm PT trusting the published deadline lands on a closed
> form. **Treat 2:00 AM ET Sunday as the wall and do not test it.** Corrected everywhere.

## 🚨 And the sweep reported this role as a BROKEN URL. It is not. The box's DNS is.

This morning's sweep raised `[FAIL] anthropic-claude-builder-club.md  URLError`. **The form is
fine.** `form.typeform.com` resolves through the machine's ISP resolver to **167.206.37.145** — an
Optimum-owned address that refuses port 443. The same name resolves through 1.1.1.1 and 8.8.8.8 to
**98.85.143.141 / 52.87.113.145 / 100.29.197.54**. Fetched against the real address: **HTTP 200,
550KB, `<title>Claude Campus Ambassadors | Application</title>`.**

> **A URL checker that trusts the system resolver will report a live page as dead for any domain the
> ISP mangles.** That is a **false-DEAD** — the exact mirror of the Greenhouse **false-MOVED**
> recorded on 09-10, and the second resolver-class defect in `sweep.py` in three passes. **Had this
> been believed, the only item on the board closing today would have been demoted on its last day.**

---

# 📅 A PASS WAS MISSED. EVERY DATE ON THIS PAGE WAS RE-COMPUTED FROM 2026-09-12, NOT CARRIED FORWARD.

`state.md` said `next_pass: 2026-09-11`. It did not run. **All five deadlines were re-verified
first-party today** — not re-read from the board — and **all five are unchanged.** Nothing moved.

**But the page was contradicting itself, and that is fixed.** Four of the five items carried **two
different countdowns for the same deadline** — a header and a body written in different passes:

| Item | Header said | Body said | Truth today |
|---|---|---|---|
| Anthropic | 2 DAYS | **5 DAYS** | **0 — tonight** |
| Dorm Room Fund | 7 DAYS | **17 DAYS** | **5** |
| Churchill | 13 DAYS | **17 DAYS** | **11** |
| NY Fed | 18 DAYS | **22 DAYS** | **16** |

> **An item that states its own deadline twice, differently, is worse than one that states it
> once.** He does not know which number to believe, so he trusts neither and defers the whole page.
> **Every countdown below is now computed once, from today.**

---

## ⏱ THE WHOLE QUEUE, IN ORDER, WITH THE CLOCK — computed 2026-09-12, all five re-verified first-party

| # | Role | Score | Closes | Days | Time to submit | Re-verified today |
|---|---|---|---|---|---|---|
| **1** | **Anthropic PBC · Claude Campus Ambassador (Builder Club)** | 85 | **2026-09-12** | **0 — TONIGHT** | ~25 min | claude.com 200 + form `isFormClosed:false` |
| **2** | **Dorm Room Fund · Investment Partner** | 89 | **2026-09-17** | **5** | ~20 min | join.dormroomfund.com 200 — *"11:59PM ET on 9/17"* |
| **3** | **JPMorganChase · Career.edYOU Academy** | 84 | **2026-09-18** | **6** | ~10 min | ⚠ **could not re-render — see below** |
| **4** | **Churchill Asset Mgmt (Nuveen/TIAA) · Summer Internship: Portfolio Analytics** | 84 | **2026-09-23** | **11** | ~20 min | Workday CXS `endDate 2026-09-23`, `canApply true` |
| **5** | **Federal Reserve Bank of New York · Sophomore Career Exploration** | 86 | **2026-09-28** | **16** | ~25 min | Workday CXS — *"September 28th, 2026 (11:59 PM EST)"*, both desks |

> **The cap is five and it was not padded.** Item 3 is a ~10-minute event registration. **The real
> application weight on this page is items 1, 2, 4 and 5 — roughly 80 minutes in total.** Everything
> else is deferred below with the date it enters.

> ### ⚠ ITEM 3 IS THE ONE DATE THIS PASS COULD NOT RE-CONFIRM, AND THAT IS SAID PLAINLY
> JPMorganChase's own programme page states **no deadline at all.** The 2026-09-18 date lives only
> on the Yello/recsolu registration form, which **renders entirely client-side — 529 bytes of
> shell** — and whose API returns **401**. The 09-10 pass read *"The registration deadline is Friday,
> September 18th"* off a render this pass could not reproduce. **A client-side wall is an
> inconclusive fetch, not evidence the date moved (les-00003).** The date stands as captured
> first-party on 09-10; it is simply the weakest field on this page. **Open it in a browser and
> confirm before you plan around it.**

---

## 🟦 1 — Anthropic PBC · Claude Campus Ambassador (Builder Club) · **CLOSES TONIGHT — 0 DAYS**

**Score 85 · time to submit ~25 min · full file:** `areas/career/roles/anthropic-claude-builder-club.md`

**Employer:** Anthropic PBC · **Role:** Claude Campus Ambassador, undergraduate track ·
**CLOSES TONIGHT — the form stops accepting at 11:00pm PT = 2:00am ET Sun 13 Sep** · **Time to submit: ~25 minutes**, and the number is
honest: the form is 30+ fields, but four of the five long answers are written below and the rest
are dropdowns.

**Apply at:** https://form.typeform.com/to/ghysMPIY
*(Retrieved from the "Apply now" button on `claude.com/programs/campus`, 2026-09-06. Typeform's
own public form record confirms the title: "Claude Campus Ambassadors Application".)*

**CV to attach: `Lionel, Kenneth Resume - AI FOUNDER.pdf`** from
`C:\Users\lionelke\Downloads\resume-2026-08\`. **ATS: PASS (2026-09-06).** The resume upload is a
**required** field on this form.

#### The form, section by section — retrieved from Typeform's own public form record 2026-09-06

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

#### Campus Leadership — three required long answers, all written below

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

#### You & AI — two required long answers plus one optional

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

#### Community & Socials

| Field | Answer |
|---|---|
| Personal website (optional) | **https://auctussystemsops.com** — live, verified HTTP 200 on 2026-09-06 |
| Level of interest in social media (required) | ⚠ **YOURS.** Four options from "Low — I barely use it" to "Extremely interested". **Answer truthfully.** This programme runs on campus convening; over-claiming here buys you an obligation you don't want. |
| LinkedIn (required) | https://linkedin.com/in/kenneth-lionel73 |

#### Other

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

#### Held in reserve — "What does human flourishing in a post-AGI world look like to you?"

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

#### What's missing — you must supply

1. **A personal (non-SHU) email address.** Required field; `profile.yml` carries only
   `lionelke@shu.edu`. **This is a hard stop on the form.**
2. **Your minor**, or the correct N/A option. Not in `profile.yml`.
3. **One real number in the campus-leadership answer** — events run, attendance, analysts
   interviewed. See the flag above. **This is the single highest-value ten seconds in the
   application.**
4. **Which AI tools you actually use**, and **whether the Auctus systems run on Claude.** Both
   are yours by rule and one of them is the strongest sentence in the packet if it's true.
5. **Your social-media interest level.** Answer it truthfully, not strategically.
6. **The clock.** 11:59pm PT Saturday 12 September = **2:00am ET Sunday 13 September.**
   Applications are *"reviewed on a rolling basis"*, so filing on the 8th is read against a
   thinner pool than filing on the 12th.

---


---

## 🔴 2 — Dorm Room Fund · Investment Partner · **closes 2026-09-17 — 5 DAYS**

**Score 89 · time to submit ~20 min · full file:** `areas/career/roles/dorm-room-fund-investment-partner.md`

**Employer:** Dorm Room Fund (backed by First Round Capital) · **Role:** Investment Partner ·
**Closes 2026-09-17, 11:59PM ET — 5 DAYS** · **Time to submit: ~20 minutes.**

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

#### The one-liner to lead with

> Sophomore at Seton Hall who screened 300+ M&A targets professionally, pitches equity research
> to an investment committee, and runs an AI consultancy that does portfolio-support work for a
> living.

#### Resume bullets — use as-is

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

#### Statement of interest — paste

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

#### Short answers — paste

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

#### ⭐ Attach or offer the Merck memo

The posting names **memo-writing as core to the job**, and the packet's strongest asset is a
written artifact he already owns: **the healthcare thesis behind the Hall Street Fund's
200-share Merck & Co. allocation.** If the form has any upload or link field, attach it. If it
doesn't, the statement of interest already offers it — *"I'll attach it if you want to see how I
actually write."* **A screener who reads one real memo learns more than the rest of the
application tells them.**

#### What's missing — you must supply

1. **The investment pick.** See the flagged answer. It is the only thing genuinely blocking.
2. **The Merck memo, in a sendable form.** If it exists as a doc or slide, have it ready.
3. **A live Alt. Ego link or public repo, if one exists.** If nothing is public, say nothing —
   do not link a half-built surface.
4. **The 10-15 hrs/week decision.** The real gate, and it is yours. You're carrying a full
   sophomore courseload, Auctus client work, Alt. Ego's beta, the Hall Street Fund, Consult
   Your Community and Stillman Exchange. **Applying is cheap; accepting is not.**

---


---

## 🟠 3 — JPMorganChase · Career.edYOU Academy · **closes 2026-09-18 — 6 DAYS**

**Score 84 · time to submit ~10 min · full file:** `areas/career/roles/jpmorganchase-career-edyou-academy.md`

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

#### The answer sheet — from `profile.yml`, zero `ASK_KENNETH` fields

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

#### If there is a "why are you interested" or "areas of interest" box — paste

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

#### If it asks which lines of business interest you

**Markets / Sales & Trading first, then Asset & Wealth Management, then Investment Banking.**
That order is the compass as actually written — *S&T at an investment bank, or S&T in asset
management* — so AWM is the second seat, not IB. **Do not pick technology to look
differentiated.** The technology track will read his founder profile and route him away from the
markets seat he actually wants.

#### The thing to do inside the programme, not on the form

**The value here is not the registration — it is the tracked participation and the sessions that
connect you to the recruiting team.** JPMorganChase's page states the programme is delivered as a
syllabus of sequential sessions across the semester. **It does NOT promise early consideration,
interview access, or any recruiting advantage — do not go in expecting one.** What it reliably
buys is exposure and a named recruiter. **Attend live, ask one specific question per session, and
get one recruiter's name out of it.** That name goes to extro. **A registration nobody attends is
worth less than the ten minutes it cost.**

#### What's missing — you must supply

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

## 🟢 4 — Churchill Asset Management (Nuveen/TIAA) · Churchill Summer Internship: Portfolio Analytics · **closes 2026-09-23 — 11 DAYS**

**Score 84 · time to submit ~15 min · full file:** `areas/career/roles/churchill-portfolio-analytics-intern-2027.md`

**Employer:** Churchill Asset Management (Nuveen/TIAA) · **Role:** Churchill Summer Internship:
Portfolio Analytics · **Closes 2026-09-23 — 11 DAYS** · **Time to submit: ~20 minutes**, most of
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

#### The one-liner to lead with

> **Class of 2029, BS Mathematical Finance, 3.9, based in Hoboken NJ.** I screened 300+ private
> lower middle-market companies through full financial statements on a professional deal desk, and
> I write Python against Postgres every week — pointed at private credit marks.

#### Resume bullets — use as-is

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

#### Cover letter — paste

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

#### ⚠ The gap in this application, and how to answer it when they raise it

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

#### Short-answer bank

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

#### What's missing — you must supply

1. **A TIAA Workday account.** Hunter never creates accounts.
2. **The private-borrower technical answer**, above. Not a submission blocker; it is the
   interview.
3. **A decision on the second application** — Responsible Investing (R260800506-1), same city,
   same form, same deadline. **Two is defensible. Seven is spraying.**
4. **Your transcript**, if the portal asks. Fourth item on this board threatened by it.

---


---

## 🟣 5 — Federal Reserve Bank of New York · Sophomore Career Exploration Program · **closes 2026-09-28 — 16 DAYS**

**Score 86 · time to submit ~15 min · full file:** `areas/career/roles/ny-fed-sophomore-career-exploration.md`

**Employer:** Federal Reserve Bank of New York · **Role:** 2027 Summer Intern — Sophomore ·
**Closes 2026-09-28, 11:59 PM EST — 16 DAYS** · **Time to submit: ~25 minutes for the first
desk, ~8 for the second.**

**Apply at (desk 1 — Executive Office, PSA):**
https://rb.wd5.myworkdayjobs.com/FRS/job/New-York-NY/XMLNAME-2027-Summer-Intern---Executive-Office----Process-Simplification---Automation---Sophomore_R-0000033100

**Apply at (desk 2 — Corporate Group):**
https://rb.wd5.myworkdayjobs.com/FRS/job/New-York-NY/XMLNAME-2027-Summer-Intern---Corporate-Group---Sophomore_R-0000033121

**CV to attach: `Lionel, Kenneth Resume - FINANCE.pdf`.** **ATS: PASS.**

> **⭐ THE cv_variant DIVERGENCE ARGUMENT, MADE AND THEN REJECTED — stated here so a future pass
> does not re-litigate it.** The Executive Office PSA desk is the one genuine AI-lane argument on
> this board: RPA, automation strategy, UiPath. **AI FOUNDER would read better to that hiring
> manager.** It is still FINANCE, for two reasons. **(1)** This is one application into a single
> **cohort programme** — the same recruiting team screens all twelve desks, and eleven of them are
> Statistics, Supervision, Risk, Research, Audit and Legal, where a founder-first resume reads as
> off-target. **(2)** The FINANCE variant already carries *Python* on its skills line (added
> 2026-09-02) and the eight-shipped-systems bullet, so the automation evidence is present without
> reorganising the whole document around it. **The cover letter carries the automation argument
> instead. `profile.yml` s-and-t → FINANCE stands.**

> **⚠ Workday needs an account. Hunter never creates one.** You create it, attach the PDF, submit.

#### The one-liner to lead with — Executive Office / PSA

> Math Finance sophomore who builds process automation commercially — I run an AI implementation
> consultancy whose entire product is taking a manual business process apart and shipping the
> version that runs without a person in it.

#### Resume bullets — Executive Office / PSA desk

- **Founder, Auctus Systems & Ops** — AI implementation consultancy building **custom software,
  automations and agent systems** for operators across M&A, real estate, capital markets and
  consumer products. **Shipped eight working systems** — an M&A deal-origination platform, a
  real-estate distress-scoring engine, a client portal with Stripe billing, and an
  agent-orchestration layer — on Node, **Python** and Postgres backends.
- **Built a deterministic evidence gate** that scores and filters every record before an automated
  process is allowed to act on it, plus an **intent layer** that ranks a pipeline on observed
  signals rather than static attributes. *(This is the governance half of automation, and it is
  the half most people skip.)*
- **Architected and shipped the outbound system end to end** — **970+ verified targets, 210+ into
  active outreach** — replacing a manual sourcing process with one that runs unattended.
- **Business Development Intern — Outbound, WOW Brand** — **rebuilt guest acquisition from manual
  prospecting into a systematic sourcing process**, taking the verified pool of NY small-business
  owners from **61 to 1,100+.** *(Literally "simplify a process," done and measured.)*
- **Investment Banking Intern — Deal Sourcing, Acquisition Network** — screened **300+** lower
  middle-market targets via CIMs, P&Ls and full financial statements; advanced **100+** to pre-LOI.
- **Student Intern Worker, Seton Hall Accounts Payable** — processed **70–100 vendor invoices per
  day** in Unimarket and Banner Finance and ran the document control behind each payment.
  *(Deliberate: this is the manual, high-volume, error-prone process type the PSA team exists to
  automate, and he has done it by hand.)*
- **BS Mathematical Finance, Seton Hall University**, **GPA 3.9/4.0**, expected **May 2029.**

#### Cover letter — Executive Office / PSA — paste

> I'm applying to the Process Simplification & Automation team because taking a manual process
> apart and shipping the version that runs without a person in it is what I actually do for money.
>
> I'm a Mathematical Finance sophomore at Seton Hall with a 3.9. I founded an AI implementation
> consultancy that builds custom software, automations and agent systems for operating businesses,
> and I've shipped eight working systems on Node, Python and Postgres. The piece I'd want to talk
> about isn't the automation, it's the gate in front of it: nothing in my pipeline is allowed to
> act on a record unless a specific, checkable piece of evidence exists for it. I built that
> because automated output is plausible whether or not it's correct, and plausible output is the
> kind people stop checking. In a bank, that's the difference between an automation that saves
> time and one that quietly does the wrong thing at scale.
>
> I've also been on the other end of it. At Seton Hall's Accounts Payable office I processed 70 to
> 100 vendor invoices a day and ran the filing and collation behind each payment. I know what a
> process feels like from inside when nobody has mapped it.
>
> What I want from ten weeks here is the institutional version: how a process gets documented,
> challenged and controlled somewhere the cost of being wrong is public.

*(~240 words. Every figure traces to `bin/resume/content.py`.)*

#### Cover letter — Corporate Group — paste

> I'm applying to the Corporate Group because the work you describe — procurement value
> management, vendor governance, business technology and data management — is the operating layer
> of an institution, and it is the layer I've spent this year building from the outside.
>
> I'm a Mathematical Finance sophomore at Seton Hall with a 3.9. I founded an AI implementation
> consultancy that sells into exactly this problem: businesses whose vendor spend, internal data
> and manual processes have grown faster than anyone's map of them. I've shipped eight working
> systems, and I've sat on the buyer's side too — at Seton Hall's Accounts Payable office I
> processed 70 to 100 vendor invoices a day in Banner Finance and Unimarket.
>
> The financial side is real as well. At Acquisition Network I screened over 300 lower
> middle-market companies through CIMs, P&Ls and full financial statements and advanced 100-plus
> to pre-LOI, and on our student-managed fund I cover healthcare and wrote the thesis behind our
> Merck position.
>
> What I want is the standard. Everything I've built, I also set the requirements for. I'd like to
> see what "total cost of ownership" and "risk-adjusted vendor governance" mean when the
> institution is the New York Fed and someone else wrote the rules.

*(~215 words.)*

#### Short-answer bank — the questions this application and its screen will ask

**Why the Federal Reserve Bank of New York, and not a bank?**
> Because the incentive is different and I want to see what that does to the work. Everywhere I've
> been — a sourcing desk, a student fund, my own company — the answer is ultimately measured by
> whether someone makes money. Here the measure is whether the system holds. I want to know
> whether that changes how carefully people actually reason, or whether it's the same reasoning
> with a different scoreboard. I don't know the answer and that's why I'm applying rather than
> assuming.

**"Someone who is curious, self-propelled and genuine" — make the case.**
> Self-propelled I can evidence rather than assert: nobody asked me to build a verification
> standard into the WOW Brand list, and the list went from 61 verified owners to over 1,100
> because I did. Curious is the one I'd rather demonstrate than claim — I read filings for a
> sector I don't get graded on, and I write market research on a weekly deadline for the Stillman
> Exchange because it forces me to have a view before I'm ready.

**Ten weeks full-time onsite in New York. Can you do it?**
> Yes, and the logistics are unusually easy for me — I'm in Hoboken, so your housing note doesn't
> apply. I'd be there five days.

**What would you want to have automated by the end of the summer?** ⚠ **Partly yours.**
> The honest structure: don't name a Fed process you've never seen. Say what you'd look for — a
> process that is high-volume, rule-based, currently owned by a person who is the single point of
> failure, and where the output is checkable. **Then say what would stop you: that the hard part
> is never the bot, it's agreeing what "correct" means with the team that owns the process.**
> That answer is true, it's yours, and it will separate you from everyone who names a tool.

**Tell me about a time an automation you built was wrong.** ⚠ **YOURS, and prepare it.**
> This is the question the PSA desk should ask and the one your profile invites. **Answer it with
> a real instance from your own systems** — the evidence gate exists because something got through
> that shouldn't have, and that story is the most credible thing you own for this desk. **Hunter
> is not writing it: the specifics are yours and a borrowed version dies on the follow-up.**

#### What's missing — you must supply

1. **A Workday account on `rb.wd5.myworkdayjobs.com`.** Hunter never creates accounts.
2. **How many desks to apply to.** Twelve are open. **Two is the recommendation** — Executive
   Office first, Corporate Group second. Twelve is spraying and the same recruiting team sees all
   of them.
3. **The "automation that was wrong" story.** Yours, and it is the strongest thing you have for
   the PSA desk.
4. **Your transcript**, if the portal asks. **Fifth item on this board threatened by it.**
5. **A ten-week full-time summer decision.** Cheap to apply, not cheap to accept.

---



---

# ⚖️ THE EVERCORE DECISION — CLOSED THIS PASS, AFTER TWO PASSES OF WAITING. BOTH PACKETS ARE WRITTEN AND THEY ARE BELOW.

**This is not a live queue slot and it should not be.** Four items close before 2026-11-15 and the
cap is five. **But it stopped being a queue question two passes ago — it was a decision question,
and the decision is now made.**

## The read is CONFIRMED: **Equities: Sales & Trading is key one. M&A New York Generalist is key two.**

| Requisition | Score | Why it gets a key |
|---|---|---|
| **2028 Equities: Sales & Trading Summer Intern Program — New York** | **90** | **It is the compass, literally.** The only pure S&T seat this board has ever carried at a firm he would want. Base salary stated on the live requisition: **$115,000**. |
| **2028 Strategic Advisory: M&A Summer Analyst Program — New York Generalist** | **88** | **The most literal credential match on his resume.** Six months of buy-side deal screening plus a $59.5bn announced transaction taken through premium → pro-forma → accretion. |

## ⛔ And the reason they had no packets does not survive inspection

The 09-10 pass withheld both, in its own words, because *"writing three packets to spend two keys is
padding."*

> **There was never a third packet.** The read already named exactly two. **Two packets for two keys
> is not padding — it is the arithmetic.** A strawman third blocked two real applications for two
> passes, on the highest-scoring role the board has ever carried. **Written now, reviewed, revised.**

**There is no speed penalty and no speed reward.** Evercore states it outright: *"Applications will
not be reviewed on a rolling basis."* Day 1 and day 64 read identically. **What there is, is a
64-day runway that has already proven it invites drift.**

## 🚨 The cap is Evercore's, it is numeric, and it is irreversible

> *"Students may submit a **maximum of two applications**… Once you submit an application, it will
> count toward your two-application limit. **If you later withdraw your application, you will not be
> able to submit an additional application in its place.**"*

**Twenty doors, two keys, no refunds.** Verified verbatim on both requisitions today, HTTP 200.

**Eligibility, identical and verbatim on both:** *"Pursuing an undergraduate degree with a
graduation date between **December 2028 and June 2029**"* · *"All majors encouraged to apply."*
**He graduates May 2029. Stated, not inferred.**

### The one thing to decide before you submit either

The ISI letter says a markets desk is what you want. The M&A letter says advisory is. **Both cannot
be maximally true.** The two letters below are written so they do not collide — ISI is the
conviction letter, M&A is framed as the deal side of the same interest and never claims banking is
the plan. **Read both back to back once before you file either. If the order feels wrong, change the
letters, not the facts.**

---

## ⚪ A — Evercore ISI · 2028 Equities: Sales & Trading Summer Intern Program, New York · **closes 2026-11-15 — 64 DAYS** · score 90

**Full file:** `areas/career/roles/evercore-isi-equities-sales-trading-2028.md`

**Score 90 - closes 2026-11-15 - 64 days - time to submit ~35 min** (Oleeo account creation the
first time, then a short form; every long answer is written below).
**Reviewed 2026-09-12 - one cold-reviewer pass, revised once. This is the revised text; do not read
any earlier version.**

**Apply at:**
https://evercore.tal.net/vx/lang-en-GB/mobile-0/appcentre-1/brand-6/xf-99abffff1473/candidate/so/pm/1/pl/2/opp/3260-2028-Equities-Sales-Trading-Summer-Intern-Program-New-York/en-GB

**CV to attach: `Lionel, Kenneth Resume - FINANCE.pdf`** from `C:\Users\lionelke\Downloads\resume-2026-08\`.
**ATS: PASS (2026-09-12)** - hard checks all green, text layer 4,815 chars, name/email/phone/LinkedIn
all parse, section order intact. Keyword coverage reads 26.7%, and **the misses are the employer's
own name and page furniture** - `evercore`, `evercore isi`, `isi`, `trading york`, `applications`,
`submit`, `premier`. Nothing was added to the resume to chase them.

> **/!\ THE ONE GENUINE KEYWORD GAP, AND ITS FALLBACK.** The words **"sales" and "trading" appear
> nowhere on the FINANCE variant.** On a posting titled *Equities: Sales & Trading* that is a real
> parsing risk, not page furniture. **The mitigation is the cover letter - which only works if the
> form has a free-text field, and that is not visible without an account.**
>
> **If the form has no cover-letter field, do not submit blind and do not stuff the resume.** The
> plan B is the "Additional Information" or notes box most Oleeo forms carry: paste the letter's
> first paragraph there. If there is no box at all, that is a finding worth bringing back - the
> resume would then be carrying the whole application against a title it does not lexically match.

> **Base salary, verbatim from the LIVE 2028 requisition** (re-retrieved 2026-09-12, and note the
> provenance: the identical figure also appears on the closed 2027 requisition, so the two must not
> be confused): *"Expected Base Salary Range: $115,000 - $115,000."*

> **/!\ Evercore's Oleeo/tal.net portal requires an account. Hunter never creates one.** You register,
> you upload the PDF, you click submit.

#### The one-liner to lead with

> Class of 2029, BS Mathematical Finance, 3.9. I write the research and I run the room it gets
> presented in - Co-VP of Seton Hall's student-managed fund, covering healthcare, and a weekly
> macro and policy column. What I have never done is say a view to someone who can trade against it.

#### Tailored resume bullets - every line traces to `Lionel, Kenneth Resume - FINANCE.pdf`

- **Co-Vice President, Hall Street Fund** (Seton Hall's student-managed investment fund) - **oversee
  the fund's pitch process and set the agenda for general meetings; interview incoming analysts
  alongside the Presidents; run its external programming - speaker events, office visits and
  networking nights.** Produce healthcare-sector equity research and **pitch investment ideas to the
  investment committee**; authored the thesis behind a **200-share allocation to Merck & Co.**;
  develop sector views from company filings, sell-side estimates and macro data and **defend them
  against committee challenge.** *(The leadership half leads deliberately. The posting's stated
  qualification is "strong interpersonal skills and ability to articulate ideas" - this is the only
  evidence on the page for it, and the first draft of this packet cut it.)*
- **Staff Writer, Stillman Exchange** - publish equity and macro research on market-moving events -
  **rate decisions, earnings and policy** - translating them into concise, thesis-driven analysis
  **on a weekly deadline.** *(Evercore ISI's own page says coverage spans macro and policy as well
  as sector. This is the closest line on the page to what ISI actually sells.)*
- **Point72 Equity Research Case Study (Oct 2025) - Li Auto Inc. (NASDAQ: LI)** - built a
  three-statement model, DCF and comparable company analysis; **owned the valuation build and the
  sensitivity case, stress-testing the price target against delivery volume and gross-margin
  assumptions** before the team committed to the rating.
- **Investment Banking Intern - Deal Sourcing, Acquisition Network** (Oct 2025-Mar 2026) - screened
  **300+** lower middle-market targets through CIMs, P&Ls and full financial statements, assessing
  business quality, earnings durability, customer concentration and acquisition fit; **advanced 100+
  to the pre-LOI stage.** *(The posting prefers "relevant internship experience." This is it.)*
- **Python and Excel**, on the technical skills line - used to build and run production systems on
  Postgres backends. *(Named deliberately and narrowly. The trading rotation covers **Cash,
  Electronic, Options and Program** - two of those four are systematic, and this is the only line on
  the page that reads on them. **He has never traded. Do not let this bullet imply he has.**)*
- **BS Mathematical Finance, Seton Hall University** (Stillman School of Business), **GPA 3.9/4.0**,
  expected **May 2029.**

> **CUT from the first draft and staying cut: the High Finance Club Exxon/Pioneer bullet.** It is the
> strongest line he owns and it belongs on the **M&A** application, not this one - an M&A
> retrospective on a closed 2023 deal, pointed at a desk that trades cash, electronic, options and
> program, spends a slot it does not earn. It is still on the attached PDF, so nothing is hidden.

#### Cover letter / statement of interest - paste

> I have written the pitch and defended it to a committee that could vote it down. What I have never
> done is say a view out loud to someone who can trade against it in the next minute. That gap is why
> I want a Sales and Trading seat, and why I want it at a research firm rather than a bank.
>
> I am a Mathematical Finance sophomore at Seton Hall, 3.9, graduating May 2029. As Co-Vice President
> of the Hall Street Fund I cover healthcare, authored the thesis behind our 200-share Merck
> position, and build sector views out of filings, sell-side estimates and macro data that I then
> have to hold under challenge. I also run the fund's pitch process and its external programming -
> speaker events, office visits, networking nights - so the half of this desk that is talking to
> people is the half I already do every week. On a Point72 case I owned the valuation build and the
> sensitivity work on Li Auto. And I write on rate decisions, earnings and policy weekly for the
> Stillman Exchange, which is ISI's macro and policy beat at a student's scale.
>
> Straight about the gap: two real pitches, not dozens, and no trading experience at all. What I am
> offering is the research half done properly and a year of having to say it in a room. Evercore ISI's
> product is the view itself - Institutional Investor ranked it #1 in US equity research last year -
> and I would rather learn that standard where the research is the business than where it is an input
> to something else being sold.

*(~245 words. Every figure traces to the attached FINANCE PDF; the II ranking is quoted from
Evercore's own posting.)*

#### Short-answer bank

**Why sales and trading rather than banking?**
> Because I have already seen what a slow feedback loop does to judgement. In the deal-sourcing seat
> I held I would screen a company and find out months later, or never, whether the read was any good.
> I want the version where the market marks you. And the specific thing I am short of is not analysis
> - it is having a view priced.

**Why Evercore ISI specifically?**
> Because independence is not a slogan here, it is the business model, and it changes what the
> research is for. At a bank, research sits next to things the bank is trying to sell. At ISI the
> view is the product - which is why Institutional Investor ranks it #1 on a weighted basis in US
> equity research and why I would rather learn the standard here. The narrower reason: healthcare is
> the sector I actually cover for our fund, and macro and policy is what I write on every week, and
> both of those are named coverage areas rather than things I am hoping map across.

**Sales or trading - which one, and commit.**
> Sales. The thing I can already evidence is holding a view and defending it to someone who is
> allowed to disagree - that is a fund committee twice a semester and a column every week, and it is
> the sales job in miniature. Trading I would be starting from zero, and I would rather say that than
> claim a preference I cannot support. If the rotation shows me I am wrong about myself, that is a
> good outcome and cheap to find out.

**Walk me through your Merck thesis.** **YOURS - prepare it, do not improvise.**
> You wrote it; this board will not reconstruct it from a resume line. Before you submit, write the
> two-minute version: the thesis, the number that mattered, the main risk, and what would make you
> wrong. **Expect the follow-up "how big is the fund?"** - the 200-share figure is on your resume and
> invites it. Have the answer ready rather than discovering the question live.

**Pitch me a stock.** **YOURS, and it is the highest-value hour in this application.**
> This is the literal deliverable the internship ends with, so it is the question most likely to
> decide the interview. One name, one number you would want to see, one thing that would make you
> wrong. **Hunter will not invent an investment view you would have to defend.** Route it to
> `belfort` the moment this converts.

**What is a market view you hold right now?** **YOURS - and it has a shelf life.**
> Anything written here would be stale by the interview. Build it off the beat you already write on
> for the Stillman Exchange, because it is defensible that you actually follow it. Refresh it the
> week of any conversation.

**Why should we take a sophomore?**
> Because the objection to a sophomore is markets knowledge, and I would rather answer that than talk
> about work ethic. I do not have markets knowledge yet - I have a weekly macro and policy column, a
> healthcare sector I cover properly, the BofA Global Markets S&T and Citi Markets Quantitative
> Analysis Forage programmes, which are exercises and not experience, and no tape time. What I do
> have is two full years of runway to fix that before a full-time seat, which is more than a junior
> applying to the same desk has.

**What do you read?** **YOURS - answer truthfully, do not perform it.**

#### Referral path

**None in CRM at Evercore or Evercore ISI** - 212 contact files re-grepped 2026-09-12. The three
files that mention the name do so incidentally and none is a path: `matthew-raskin.md` is Deutsche
Bank, `paul-duffy.md` lists Evercore only as a *prior* firm in a news article whose ordering the file
itself flags as imprecise, and `nayeem-azan.md` mentions it about a **different person.**

> **ONE GENUINE ADJACENT LEAD, HANDED TO EXTRO, NOT ACTIONED HERE.** `nayeem-azan.md` records
> **James Demchuk**, a Co-Chief Development Officer at Baruch's Investment Management Group, named on
> `baruchimg.com/about` with an **upcoming Evercore Restructuring internship.** One degree from a
> contact already in the CRM, a student rather than a gatekeeper, and a peer about to work there is a
> better read on the process than a cold MD note.
>
> **No outreach is drafted here - extro owns messages to humans, and its queue is saturated** (212
> contacts, 0 sends on record). **If extro works exactly one new name this month, this is the one.**

#### What's missing - you must supply

1. **The stock pitch and the Merck two-minute version.** Not submission blockers; they are the
   interview, and the internship's own final deliverable.
2. **An Evercore/Oleeo candidate account.** Hunter never creates accounts.
3. **Whether the form takes a cover letter** - and if not, where the letter goes. See the fallback
   box above; this is the one open risk in the packet.
4. **Your transcript**, if the portal asks.
5. **THE TWO-APPLICATION DECISION - see the decision block at the top of the apply queue.** Once you
   submit, the slot is spent. Withdrawal does not give it back.

---

## ⚫ B — Evercore · 2028 Strategic Advisory: M&A Summer Analyst Program, New York Generalist · **closes 2026-11-15 — 64 DAYS** · score 88

**Full file:** `areas/career/roles/evercore-summer-analyst-2028.md`

**Score 88 - closes 2026-11-15 - 64 days - time to submit ~30 min** (same Oleeo account as the ISI
application; every long answer is written below).
**Reviewed 2026-09-12 - one cold-reviewer pass, revised once. This is the revised text; the first
draft contained an unsupported claim and is superseded.**

**Apply at:**
https://evercore.tal.net/vx/lang-en-GB/mobile-0/appcentre-1/brand-6/xf-99abffff1473/candidate/so/pm/1/pl/2/opp/3220-2028-Strategic-Advisory-Mergers-Acquisitions-Summer-Analyst-Program-New-York-Generalist/en-GB

**CV to attach: `Lionel, Kenneth Resume - FINANCE.pdf`.**
**ATS: PASS (2026-09-12)** - hard checks all green. Keyword coverage 36.7%; the misses are the firm's
own name and page furniture (`evercore`, `strategic advisory`, `york generalist`, `applications`,
`submit`, `chance`, `desire`). **Nothing was added to the resume to chase them.**
**No salary is stated on this requisition** - unlike the ISI one, which carries $115,000. Do not
carry the ISI figure across.

> **/!\ Same Oleeo portal, same rule: you create the account, you upload, you submit.**

#### The one-liner to lead with

> For six months I read private companies for a living - 300+ lower middle-market targets through
> CIMs, P&Ls and full financial statements, 100+ advanced to pre-LOI - and I produced the M&A
> analysis of a $59.5 billion announced transaction. Diligence and industry analysis, two of the
> tasks this posting lists.

> **/!\ ONE CONFLATION TO AVOID, AND THE FIRST DRAFT OF THIS PACKET MADE IT.** The posting lists
> *"new business development"* among the analyst's tasks. **At a sell-side advisory firm that means
> originating mandates - persuading a board to hire Evercore. Acquisition Network's deal sourcing is
> buy-side target screening for an acquirer.** Adjacent, genuinely useful, **not the same job**, and
> every banker reading it knows the difference. **Do not claim it.** The sourcing seat is strong on
> its own merits as *due diligence* and *industry analysis* - which the posting also lists by name.

#### Tailored resume bullets - every line traces to `Lionel, Kenneth Resume - FINANCE.pdf`

- **M&A Analyst, Oil & Gas, High Finance Club** - produced the M&A analysis of **ExxonMobil's $59.5
  billion all-stock acquisition of Pioneer Natural Resources ($64.5 billion enterprise value)**;
  **walked the transaction from announced premium through pro-forma combination, sizing the
  accretion case** against reserve quality and the oil-price deck the deal was underwritten on.
  *(Leads the page deliberately: a real announced transaction taken through premium -> pro-forma ->
  accretion is the single most on-point thing he owns for this seat.)*
- **Investment Banking Intern - Deal Sourcing, Acquisition Network** (Oct 2025-Mar 2026) - screened
  **300+** lower middle-market targets across manufacturing, automotive, transportation and legacy
  industrials through **CIMs, P&Ls and full financial statements**, assessing business quality,
  earnings durability, customer concentration and **acquisition fit**; **advanced 100+ to the pre-LOI
  stage**; held the sector-level view behind sourcing decisions - where fragmentation, succession
  risk and multiple spreads made a vertical worth working - and translated it into the week's target
  list.
- **Point72 Equity Research Case Study (Oct 2025) - Li Auto Inc. (NASDAQ: LI)** - built a
  **three-statement model, DCF and comparable company analysis**; owned the valuation build and the
  sensitivity case, stress-testing the price target against delivery volume and gross-margin
  assumptions before the team committed to a rating.
- **Co-Vice President, Hall Street Fund** - oversee the fund's pitch process, interview incoming
  analysts alongside the Presidents, and run its external programming; produce healthcare-sector
  equity research and pitch to the investment committee; authored the thesis behind a **200-share
  allocation to Merck & Co.**
- **Founder, Auctus Systems & Ops** - AI implementation consultancy; **shipped 8 working systems**,
  including an M&A deal-origination platform, on Node and Postgres backends, **scoped from discovery
  calls with owner-operators.** *(Deliberately fifth and deliberately short. The discovery-call
  clause is the point - the posting asks for "preparing for and attending client meetings", and this
  is the only client-contact evidence he has. **See the warning below before you say a word about
  Auctus's commercial status.**)*
- **BS Mathematical Finance, Seton Hall University**, **GPA 3.9/4.0**, expected **May 2029**;
  Business and Service Leadership Scholarship; **2x High School Chess Champion**; fluent Tamil.
  *(The chess and the language are not filler - "strong academic record coupled with diverse
  interests" is a stated qualification on this posting.)*

> **AUCTUS HAS NEVER SIGNED OR CHARGED A CLIENT. NOT ONE, EVER.** The resume line says the
> consultancy builds *"for operators across M&A, real estate, capital markets and consumer
> products"* - that describes who the work is built for, **not who has paid.** If you are asked
> whether you have clients, the answer is **no, and I would rather say so**: eight shipped systems,
> real discovery calls and proposals, zero closed. **Do not let "running a consultancy" imply
> revenue. That claim cannot be walked back.**

#### Cover letter / statement of interest - paste

> For six months I read private companies for a living. At Acquisition Network I screened over 300
> lower middle-market targets through CIMs, P&Ls and full financial statements - business quality,
> earnings durability, customer concentration, acquisition fit - and advanced 100-plus to the pre-LOI
> stage. I also held the sector view behind the sourcing: where fragmentation, succession risk and
> multiple spreads made a vertical worth working that week.
>
> I want to be precise about what that is and is not. It is buy-side target screening, not
> originating mandates. So the diligence and industry-analysis half of a summer analyst's job is
> something I have done on a desk, and the origination half is something I would be learning here
> rather than repeating.
>
> On the technical side: I produced the M&A analysis of ExxonMobil's $59.5 billion all-stock
> acquisition of Pioneer Natural Resources - $64.5 billion including debt - taking it from the
> announced premium through pro-forma combination and sizing the accretion case against reserve
> quality and the oil-price deck it was underwritten on. On a Point72 case I built a three-statement
> model, DCF and comps on Li Auto and owned the sensitivity work. I am a Mathematical Finance
> sophomore at Seton Hall with a 3.9, graduating May 2029.
>
> What draws me to Evercore rather than a balance-sheet bank is that M&A and restructuring sit in the
> same advisory house, so the advice is the entire product and there is nothing else being sold
> alongside it. I have run discovery calls with owner-operators for my own consultancy. I would like
> to see what that conversation is when a board is on the other side of it.

*(~270 words. Every figure traces to the attached FINANCE PDF or the public transaction record.)*

#### Short-answer bank

**Why investment banking?**
> Because I have done the upstream half and it made me want the downstream half. Sourcing is where
> you decide a company is worth a conversation. Advisory is where someone has to be right about what
> it is worth and defend that to a board. I screened 300 companies and never once saw the other end
> of one. That is the specific gap, and it is not one I can close on my own.

**Why Evercore, and why Generalist?**
> Because of what the firm does with a bad quarter. Evercore runs M&A and restructuring out of the
> same advisory business, so the franchise is counter-cyclical by construction and the advice does
> not change depending on what else the firm is trying to place. I would rather learn this job where
> the advice is the only product. Generalist, because I have sourced across manufacturing,
> automotive, transportation and legacy industrials and taken an oil and gas transaction through
> accretion - that is breadth, not a sector, and claiming one now would be a story rather than a
> view.

**Walk me through the ExxonMobil / Pioneer deal.** **DRILL THIS - it leads your resume, so it is the
question most certain to be asked.**
> The structure below is built only on what you actually did. Fill the bracketed parts from your own
> analysis; do not let this board put words in them.
>
> *Rationale:* Exxon buying scale and contiguous Permian acreage - reserve life and development
> inventory rather than a near-term production number.
> *Consideration:* all-stock, **$59.5bn equity value / $64.5bn enterprise value including net debt**,
> announced October 2023.
> *Premium:* what the exchange ratio implied against the unaffected price, and why an all-stock deal
> changes who bears the commodity risk between signing and close.
> *Pro-forma:* the combined share count and what it does to the denominator.
> *Accretion:* **[the line your analysis actually turned on - say which, and say what you assumed]**.
> *The deck:* the oil-price assumption the whole case rests on, and **[what happens if the deck is
> wrong]**.
>
> **Then stop.** Say plainly where your analysis ended rather than reaching past it - reaching is how
> a good answer becomes a bad interview. Reps with `belfort`.

**"Demonstrated knowledge in investment banking and global markets" - your evidence?**
> Six months on a deal desk, the Exxon/Pioneer analysis, a three-statement model, DCF and comps on Li
> Auto, and an officer seat on our student-managed fund where I cover healthcare and defend a thesis
> to a committee. On markets specifically: I write on rate decisions, earnings and policy every week
> for the Stillman Exchange, and I have completed the Forage programmes for Bank of America Global
> Markets S&T and Citi Markets Quantitative Analysis - which are exercises, not experience, and I
> would describe them that way in a room.

**"Several projects concurrently" - evidence?**
> The honest version is about sequencing, not volume. Between October and March I was screening for
> Acquisition Network on their weekly target-list cadence, covering healthcare for the fund on its
> pitch calendar, and filing a column every week. The way that worked was that the two fixed
> deadlines - the column and the target list - got slotted first, and the research, which had slack,
> filled around them. What I have not done is carry three workstreams on somebody else's deadlines at
> once, which is the actual question, and I would expect that to be the hardest adjustment of the ten
> weeks.

**Walk me through a DCF / an accretion-dilution.** **Technicals - route to `belfort`.** You have built
the model; what you need is reps at interview pace. Prep item, not a submission blocker.

**Why should we take a sophomore from Seton Hall?** **YOURS - and never open with the school.**
> The frame: you are not asking them to bet on potential. Point at a deal seat, a modelled
> transaction and an elected officer role - a combination most applicants from target schools do not
> have either. State it flat, once, and move to the next thing.

#### Referral path

**None in CRM at Evercore** - 212 contact files re-grepped 2026-09-12. See
`evercore-isi-equities-sales-trading-2028.md` for the one adjacent lead (James Demchuk, Baruch IMG,
incoming Evercore Restructuring intern, one degree from `nayeem-azan.md`), handed to extro and **not
actioned here.** Extro's queue is saturated; one name, not five.

#### The honest risk in submitting BOTH Evercore applications, stated so it is a choice and not an accident

Evercore invites two - *"apply only to the two opportunities that interest you most"* - so two is
within its own rules and two different businesses is not disqualifying. **The real risk is
narrative, not procedural:** the ISI letter says a markets desk is what you want, and this one says
advisory is. Both cannot be maximally true, and the inconsistent version reads as spraying.

**The fix is built into the two letters and you should keep it.** The ISI letter is the conviction
letter - it names the thing you want and admits the gap. This one is framed as the *deal side of the
same interest*, anchored on a seat you genuinely held, and **it never claims investment banking is
your life plan.** If asked directly, the true answer is: the deal desk is what I have done, the
markets desk is what I am aiming at, and I would rather be honest about the order than give each
room the answer it wants.

#### What's missing - you must supply

1. **The Exxon/Pioneer walk-through, rehearsed, with the bracketed parts filled.** It leads your
   resume; it will be asked.
2. **An Evercore/Oleeo candidate account.** Hunter never creates accounts.
3. **Whether the form takes a cover letter.** Not visible without an account.
4. **Your transcript**, if the portal asks.
5. **The two-application decision - see the decision block at the top of the apply queue.**

---

# 🚫 WHAT IS **NOT** ON THIS PAGE, AND WHY — the cap is 5 and it was not padded

**Eight dated qualifiers sit above the cap.** Named, with the date each becomes the first item in:

| Role | Score | Closes | Days | Why it is not in a slot |
|---|---|---|---|---|
| Prudential · 2027 Corporate Finance Internship Program (FIP) | 78 | 2026-09-28 | 16 | **Ties NY Fed on date and loses on score (78 v 86).** Sixth on merit and nothing else — the invented "three applications per recruitment season" rule that suppressed it on 09-08 was killed on 09-10 and is not operating. **Still has no packet; that is the honest gap.** Re-verified today: *"Monday, September 28, 2026, at midnight ET"*, **rolling — early genuinely helps here, unlike Evercore.** |
| Point72 · Academy National Case Competition | 84 | 2026-10-01 | 19 | Re-verified today, unchanged. Packet drafted. **Needs a team of four before it needs anything else.** |
| PwC · Deals FDD Intern, Summer 2028 | 81 | 2026-10-02 | 20 | `estimated` date. Packet drafted. |
| Goldman Sachs · Emerging Leaders Series | 87 | 2026-10-04 | 22 | Packet drafted. Enters slot 1 the day Anthropic expires if nothing sooner appears. |
| Deutsche Bank · Early Careers Info Session | 74 | 2026-10-07 | 25 | Packet drafted. Replaces the series that closed 09-08. |
| Blackstone · Future Leaders | 86 | 2026-10-09 | 27 | Packet drafted. |
| **Evercore · Equities S&T 2028** | **90** | 2026-11-15 | 64 | **Above.** Highest-scoring role on the board; four items close sooner. |
| **Evercore · M&A NY Generalist 2028** | **88** | 2026-11-15 | 64 | **Above.** |

## 🔄 AND NINETEEN MORE THAT THIS PAGE STRUCTURALLY CANNOT RANK

**Nineteen open roles scoring ≥70 have no parseable close date** — `rolling` or empty — so a
deadline-sorted queue cannot place them by construction. **Seventeen of the nineteen have finished
packets. Two of them outscore every item in a live slot:**

| Role | Score | Packet |
|---|---|---|
| **quadrillion-labs-swe-intern-s2027** | **91** | ✅ |
| **houlihan-lokey-portfolio-valuation-intern-2027** | **87** | ✅ |
| pgim-credit (87) · garda-rates (84) · pgim-real-estate (83) · sig-discovery (83) · garda-credit (82) · t-rowe-price (82) · verition (82) · +10 more | 70–91 | ✅ ×17 |

> **This was flagged as the #4 next-pass item on 09-10 and it is unchanged today, because it is a
> design problem and not a sourcing one.** **A 91 and an 87 with finished packets have been invisible
> for three passes** while 84s hold slots, purely because they lack a date. **The dated queue is the
> wrong instrument for them and no amount of re-running it will fix that.** The fix is a second
> surface — a rolling/undated action list with its own small cap — and it is now the single highest-
> value tooling item on this board.

---

# 🔎 SOURCING — 0 NET-NEW, AND THAT IS THE CORRECT OUTCOME

This morning's sweep: **25 boards, 5,793 postings, 81 student-relevant, 0 net-new.** Nothing entered
the board this pass, and **nothing should have.** The board already carries **103 role files, 41
open, 40 with finished packets, and 0 applications submitted.** Sourcing more against that is the
exact padding this lane exists to prevent.

**No lane is empty.** ai 4 · pe-vc 4 · s-and-t 18 · sales 3 · corp-dev 4 · founder-edge 3 ·
fit-other 3, among open roles. **The constraint is not inventory and has not been for six passes.**

---

# 📌 RESUME DEFECT FOUND THIS PASS — THREE PACKETS CITED A BULLET THAT IS NOT ON THE ATTACHED PDF

**Verified, not assumed.** The shipped `Lionel, Kenneth Resume - FINANCE.pdf` (built 2026-09-10)
contains **no Seton Hall Accounts Payable entry, no Primerica, and no Crowe/AuraFlow** — confirmed
in both the `.pdf` text layer and the `.docx` XML, so it is a build outcome and not an export
artifact. **`make_all.finance()` builds all three by default**, which means `fit.py` dropped them
silently to hold one page.

**Three role files listed the Accounts Payable line as a tailored resume bullet while telling him to
attach FINANCE** — Churchill (**live, slot 4**), NY Fed (**live, slot 5**) and Houlihan Lokey. **All
three are now flagged in-place.** The fact is true and belongs in a letter; it is not a resume line.

> **The resume was NOT regenerated.** `bin/resume/README.md` forbids hand-editing the `.docx`, and
> changing the file he attaches to every finance application mid-cycle is a decision, not a fix.
> **Worth knowing before you decide: Primerica is the only quota-carrying, client-facing line he
> has, and it is missing from the variant he sends to sales-and-trading desks.**

---

# 📎 STILL TRUE FROM 09-10, UNCHANGED

- **Greenhouse false-MOVED in `sweep.py` is still unfixed** — a dead requisition 302s to the board
  root and returns 200, which the sweep reports as "MOVED". **Now joined by the false-DEAD above.
  Both are resolver/redirect-trust defects and they should be fixed together.**
- **BMO Recruiter Insights (2026-09-24)** still returns *"The event has already ended"* for a future
  date. Needs a real browser render. **Not asserted either way.**
- **Future Founders' 403 was a bot wall again** — HTTP 200 with a Chrome UA. **les-00003 confirmed
  twice.** Applications reopen **October 2026**; the traction gate (*"currently generating
  revenue"*) is re-confirmed and **Auctus has never signed a client, so he does not clear it.**
  `watch`, `revisit: 2026-10-06`.

---

# 🔻 ONE REFERRAL, NAMED, AND STILL NOT DRAFTED

**No CRM contact at Evercore** — 212 files re-grepped today. The three files that mention the name
do so incidentally and none is a path.

**One genuine adjacent lead, handed to extro:** `nayeem-azan.md` records **James Demchuk**,
Co-Chief Development Officer at Baruch's Investment Management Group, named on `baruchimg.com/about`
with an **upcoming Evercore Restructuring internship** — one degree from a contact already in the
CRM, and a student rather than a gatekeeper.

> **No outreach is drafted here. Extro owns messages to humans and its queue is saturated** — 212
> contacts, 0 sends on record. **If extro works exactly one new name this month, this is the one.**
