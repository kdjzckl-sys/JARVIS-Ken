---
employer: Churchill Asset Management (Nuveen / TIAA)
role: "Churchill Summer Internship: Portfolio Analytics"
lane: s-and-t
status: closed
term: Summer internship, New York
class_years: "Verbatim from careers.tiaa.org and the TIAA Workday CXS JSON: \"Preferred candidate will be a rising Junior or rising Senior (Class of 2028 or 2029) expected to graduate with a Bachelor's Degree in Finance, Computational Finance, Economics, Accounting or other quantitively focused curriculum\". CORRECTED 2026-09-10 - the board previously carried \"Class of 2027 or 2028\", which came from aggregator summaries, not first-party."
eligible: yes
location: New York, NY, USA
opens: 2026-08-28
closes: 2026-09-22
date_confidence: stated   # endDate 09-23; Workday countdown resolves to 09-22 and the countdown is the operative last day
score: 84
score_note: "Eligibility 35/35 — 'Class of 2029' appears verbatim and 'rising Junior' is exactly what he is next summer; it is a PREFERENCE, not a gate, which is looser still. Edge fit 19/25 — 'Strong technical skills with SQL, Python, and/or Power BI' is a direct hit on BS Mathematical Finance plus the Python he added to content.py on 09-02, and private credit is adjacent to the M&A screening he already did. Career vector 15/20 — private credit at a Nuveen/TIAA affiliate is real buy-side reps but is not markets. Timing 10/10 (17 days, stated end date), logistics 10/10 (New York). Held one under NY Fed on vector."
apply_url: https://tiaa.wd1.myworkdayjobs.com/Search/job/New-York-NY-USA/Churchill-Summer-Internship--Portfolio-Analytics_R260800505-1
source_urls:
  - https://tiaa.wd1.myworkdayjobs.com/wday/cxs/tiaa/Search/job/New-York-NY-USA/Churchill-Summer-Internship--Portfolio-Analytics_R260800505-1
lead_urls: []
crm_link: ""
packet: drafted
resume_as_of: 2026-09-22
cv_variant: "BUYSIDE-SELLSIDE"
ats: "pass (2026-09-21) — RE-RUN ON THE VARIANT ACTUALLY ATTACHED. The 09-07 run scored FINANCE.pdf; `cv_variant` has since been BUYSIDE-SELLSIDE and nothing re-ran the gate. BUYSIDE-SELLSIDE hard checks green, exit 0: text layer 5,204 chars over 1 page, name/email/phone/LinkedIn all parse, section order EDUCATION -> INVESTMENT EXPERIENCE -> PROFESSIONAL EXPERIENCE -> SKILLS intact. Keyword coverage 13.3% of the top 30 — a REPORT, not an instruction; the misses are Churchill/TIAA proper nouns and total-rewards boilerplate. The three real misses are analytics, private equity, committed. NONE added — he has not held an analytics seat and stuffing the posting title is fabrication under ROLE-SPEC. Posting text: areas/career/postings/churchill-portfolio-analytics.txt"
reviewed: "2026-09-07"
sourced: 2026-09-06
applied: ""
revisit: ""
---

> ## 🔴 2026-09-28 — EXPIRED UNSUBMITTED. THE EIGHTH UNACTIONED EXPIRY.
> **Conclusive, with controls, re-verified today.** The direct CXS job endpoint 403s. A control
> search on TIAA's own board index for the exact substring `"Portfolio Analytics"` returns **11
> real, live matches** — proving the search index works — and this requisition is not among them.
> `"Churchill Portfolio Analytics"` and `"Churchill Responsible Investing"` both return **0**. The
> `careers.tiaa.org` mirror 404s. **Four independent signals, one control that proves the method
> isn't just failing blind.** `status: open` → `closed`; `applied` stays `""` — it was never
> submitted.
>
> Countdown read **"12 hours left to apply"** on 2026-09-22, the morning it was queue slot 1 with a
> finished packet and nothing left but the click. It expired that night. **Same shape as Pear VC,
> Dorm Room Fund, Prudential FIP, Houlihan Lokey, Optiver and NewForm** — a finished packet, zero
> submission, an expiry nobody actioned in time.
>
> `bin/career/queue_query.py --check` already drops this role from the live queue on its own
> (`closes` is in the past), so the fix here is only the role file's own status — the manifest fix
> is in `apply-queue.md`, replacing this slot with `bain-consulting-kickstart-2026` per the query's
> own ranked output.

# Churchill Asset Management — Summer Internship: Portfolio Analytics

## Why this fits (or doesn't)

**The eligibility line names his class year in writing and then softens it to a preference.**
Verbatim from TIAA's own Workday tenant, retrieved 2026-09-06:

> *"**Preferred** candidate will be a rising Junior or rising Senior (**Class of 2028 or 2029**)
> expected to graduate with a Bachelor's Degree in **Finance, Computational Finance, Economics,
> Accounting or other quantitively focused curriculum**"*
>
> *"**Strong technical skills with SQL, Python, and/or Power BI** or other data visualization
> tools, with demonstrated ability to express complex ideas in a clear and concise manner"*
>
> *"Base Pay will be **$30.00 per hour**" · "**Anticipated Posting End Date: 2026-09-23**"*

**Three things line up here that rarely line up at once.** "Class of 2029" stated, not inferred.
**"Rising Junior" is exactly what he will be in Summer 2027** — the class-year math works in both
directions, which is unusual. And *"Finance, Computational Finance… or other quantitively focused
curriculum"* is **Mathematical Finance** without any of the interpretive stretching this board had
to do on Houlihan Lokey.

**The SQL/Python line is the second unusual thing.** It is the first posting on this board to name
Python where he can point at it truthfully — `bin/loops/gates/boutique-filter.py` and
`bin/intent/score.py` are the two systems his packets lead with, **and Python has been on the
FINANCE resume since 2026-09-02.** Postgres is the honest answer to SQL. **This is not keyword
stuffing; it is the one lane where the shipped-software half of his profile and the finance half
point at the same requisition.**

**The honest cap — career vector, 15/20.** Private credit portfolio analytics at a Nuveen/TIAA
affiliate is genuine buy-side work and real reps on marks, DDQs and management reporting. **It is
not markets.** It does not move the S&T compass the way the NY Fed or an Evercore SA does, and
$30/hour is fair but not the number that should decide it.

## Eligibility check

**Eligible, and this is one of the cleanest reads on the board.**

**Class-year math:** Summer 2027 is after his sophomore year — he is a **rising junior**, class of
**2029**. The posting says *"rising Junior or rising Senior (Class of 2028 or 2029)."* **Both
halves of the sentence contain him.** And it is *"Preferred,"* not required, so even the reading
that goes against him is not a bar.

**Dates, stated:** *"Anticipated Posting End Date: 2026-09-23."* Workday `endDate: 2026-09-23`,
`startDate: 2026-08-28`, *"Posted 9 Days Ago"*, `canApply: true` at retrieval. **17 days.**

## The six siblings — same close date, same employer, one form

**All six were verified live on the same tenant. Same `2026-09-23` close, same $30.00/hour.**

| Req | Role | Location |
|---|---|---|
| R260800506-1 | Responsible Investing | New York |
| R260800498-1 | Fund Accounting | New York |
| R260800508-1 | PE & Junior Capital | Charlotte |
| R260800511 | Investor Solutions – Wealth | Chicago |
| R260800510-2 | Fund Finance | Charlotte |
| R260800509-1 | Tax | Charlotte |

**Portfolio Analytics is the one to do first** — it is New York and it is the only one whose
stated technical bar (SQL, Python, Power BI) he clears on the document he is attaching.
**Responsible Investing (R260800506-1) is the sensible second**, same city, same form. **Do not
file all seven.** Three applications to one firm in a week reads as spraying; that judgment has
held on this board since Garda Mortgages on 09-03.

> ### 🔪 THREE CHURCHILL REQS ARE **NOT HIS** — recorded so no future pass re-sources them
> | Req | Exclusion, verbatim |
> |---|---|
> | Senior Lending / Underwriting (NY) | *"rising Senior (Class of 2028)"* only |
> | Investment Infrastructure & Technology (NY) | *"rising Senior (Class of 2028)"* only |
> | Investor Solutions – Institutional (NY) | *"Current junior undergraduate student"* |
>
> **Same employer, same week, same close date, three of ten excluded by one word.** This is the
> class-year filter earning its place inside a single job family rather than across employers.

## Referral path

**None in CRM for Churchill, Nuveen or TIAA** (170 files re-grepped 2026-09-06). *Adjacent, not a
path:* the CRM holds contacts at Silvercrest Asset Management, Belle Haven, Water Island and
Westchester Capital — asset managers, none with a line into Churchill. **Not handed to extro.**

## Packet

**Employer:** Churchill Asset Management (Nuveen/TIAA) · **Role:** Churchill Summer Internship:
Portfolio Analytics · **Closes 2026-09-22 (Workday countdown; the published endDate 09-23 is a ceiling)** · **Time to submit: ~20 minutes**, most of
it Workday account setup the first time.

**Apply at:**
https://tiaa.wd1.myworkdayjobs.com/Search/job/New-York-NY-USA/Churchill-Summer-Internship--Portfolio-Analytics_R260800505-1

**CV to attach: `Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.pdf`.** **ATS: PASS — re-run 2026-09-21 on
BUYSIDE-SELLSIDE itself**, all five hard checks green, exit 0.

> **⚠ 2026-09-21 — THIS PACKET CARRIED TWO CONTRADICTORY ATTACH INSTRUCTIONS AND THE GATE HAD NEVER
> BEEN RUN ON THE SHIPPED FILE.** The line above said BUYSIDE-SELLSIDE; the sentence that used to follow it
> issued a bare imperative naming the FINANCE page instead. `cv_variant` is authoritative
> and says **BUYSIDE-SELLSIDE** — and the `ats:` verdict
> this packet was quoting had been measured on **FINANCE.pdf** on 09-07, before the routing moved.
> Both are fixed: the FINANCE sentence is deleted and the gate was re-run against BUYSIDE-SELLSIDE today.

**Why BUYSIDE-SELLSIDE and not AI FOUNDER even though the posting names Python** — BUYSIDE-SELLSIDE carries Python on
its skills line *and* leads with the Merck thesis, Acquisition Network and the Li Auto model, which is
what a portfolio-analytics screener is reading for. AI FOUNDER buries all three under founder material.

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
> **/!\ 2026-09-12 - THIS BULLET IS NOT ON THE ATTACHED `FINANCE.pdf`. VERIFIED, NOT ASSUMED.**
> The shipped FINANCE variant (built 2026-09-10) contains **no Seton Hall Accounts Payable entry** -
> only the skills-line mention *"accounts payable (Banner Finance, Unimarket)"*. `make_all.finance()`
> builds the entry by default, so **`fit.py` dropped it silently to hold one page**, along with
> **Primerica** and **Crowe/AuraFlow**.
>
> **The fact is true and you may say it in a letter or an interview. Do not present it as a resume
> line** - a screener reading a bullet that is not on the PDF in front of them reads a discrepancy,
> not a detail. **Regenerating the resume is your call, not this board's**; `bin/resume/README.md`
> forbids hand-editing the `.docx`, and changing the file mid-cycle is a decision, not a fix.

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

## Log
- 2026-09-06 — **Sourced and verified first-party** from TIAA's own Workday tenant
  (`/wday/cxs/tiaa/Search/...`, full JSON retrieved and read). Eligibility, pay and close date all
  quoted verbatim: *"rising Junior or rising Senior (Class of 2028 or 2029)"*, *"$30.00 per hour"*,
  *"Anticipated Posting End Date: 2026-09-23"*, `canApply: true`. Scored **84** — capped at 15/20
  on career vector because private credit at a Nuveen affiliate is real buy-side reps but is not
  markets. **ATS pass on FINANCE. Packet written. Queued at #5, 17 days.**
- 2026-09-06 — **Six sibling reqs recorded and three exclusions recorded**: Senior Lending and
  Investment Infrastructure are *"rising Senior (Class of 2028)"* only, Investor Solutions –
  Institutional is *"Current junior undergraduate student."* **Same employer, same week, three of
  ten excluded by one word** — the class-year filter working inside a single job family.

- 2026-09-07 — **Re-verified first-party on TIAA's own Workday tenant. Unchanged — 16 days.**
  The requisition returns `endDate: 2026-09-23` as a structured field AND *"Anticipated Posting
  End Date: 2026-09-23"* in the body, so the date is doubly stated rather than inferred.
  Eligibility re-confirmed verbatim: *"Preferred candidate will be a rising Junior or rising
  Senior (Class of 2028 or 2029)"*. **Promoted into the apply queue today** — it was scored 84
  with a dated 16-day deadline on 09-06 and never made it onto the queue page.

- 2026-09-07 — **PRE-QUEUE DISCLOSURE AUDIT — caught one unsupported number, in the exact
  structural position the standing defect predicts.** The "hardest thing you've had to be honest
  about" answer disclosed *"my own company hasn't closed a client ... the number is still zero"*
  and then, **in the very next sentence**, claimed *"I spent **a year** optimising the part I
  could automate."* **`bin/resume/content.py:21` dates Auctus Jan 2026 - Present. Today is
  September 2026. That is eight months, not a year.** Corrected to *"eight months."*
  **This is the fourth consecutive pass in which a fabrication has appeared in the sentence
  immediately after an honest admission**, and the first in which it was caught by auditing that
  position deliberately, before the packet shipped, rather than by a reviewer afterwards.
  Everything else re-checked against `content.py` and **stands**: 970+ verified / 210+ into
  outreach (`:43`), 300+ screened / 100+ pre-LOI (`:71`,`:72`), *"carried self-sourced leads
  through to proposal"* (`:53`, with the named discovery calls at `:37`), 70-100 invoices/day
  (`:140`), Co-Vice President (`:206`), the 200-share Merck thesis (`:217`), Li Auto (`:272`).

- 2026-09-07 — **reviewer: BLOCKED, then revised once and shipped. Two of its blocking findings
  were FALSE POSITIVES, and the cause was hunter's brief, not the reviewer.**
  > **The reviewer flagged as unsupported:** *"the evidence gate ... and the intent layer ... are
  > both written in Python"* and *"carried self-sourced leads through discovery calls and
  > proposals."*
  >
  > **Both are supported, and checkable on this box.** `bin/resume/content.py` "tech" block states
  > verbatim: *"Built a deterministic evidence gate that scores and filters every lead before it
  > can be contacted, plus an intent layer that ranks the pipeline on observed buying signals."*
  > `bin/intent/score.py` is that layer, in Python, and its own docstring describes time decay,
  > inverse-prevalence weighting and a stored evidence trail. And *"have carried self-sourced leads
  > through to proposal"* is `content.py:53`, **inside the AUCTUS block** — the reviewer assumed it
  > had been lifted from Primerica.
  >
  > **This is the second consecutive pass with a reviewer false positive of exactly this shape**
  > (09-06: "routing"). Both times the cause is identical: **hunter hands the reviewer a
  > hand-written fact list instead of the resume source, and the fact list is lossy.** The reviewer
  > is doing its job correctly against the evidence it was given. **The fix is on hunter's side —
  > the reviewer brief must include the actual `content.py` bullet blocks for the variant being
  > attached, not a summary of them.** A reviewer finding remains evidence, not a verdict.
  **The claim was still narrowed**, because "both load-bearing pieces" was a characterisation
  rather than a fact: the packet now claims the intent-scoring layer in Python specifically, which
  is the part with a file behind it.
  **The reviewer's other findings were correct and are all applied:**
  - **The packet never once said "Class of 2029" — the criterion he MEETS — while leading twice
    with "sophomore", the criterion he fails.** The posting reads *"rising Junior or rising Senior
    (Class of 2028 or 2029)"*. **The cheapest fix in the document and it was unmade.** Now leads
    with it.
  - **The posting's FIRST listed duty is performance metrics and investment track records, and the
    packet addressed it zero times.** Every piece of evidence offered was underwriting evidence
    repurposed. **Added an explicit gap section** that concedes he has never built or audited a
    track record — IRR, MOIC, TWR, gross-vs-net, vintage — rather than papering over it.
  - **"Why Churchill?" contained no Churchill-specific fact** and quoted the JD back at them.
    Rewritten around figures from the posting's own overview: middle-market PE sponsors and their
    portfolio companies (one rung above the companies he actually screened), $52bn committed
    capital, ~200 professionals, five offices.
  - Location (Hoboken NJ) was never stated; now in the lead line. The one-liner was written in
    third person about himself; now first person. `belfort` and `bin/resume/content.py` were
    leaking into paste-adjacent text; removed. The Accounts Payable bullet's arguing parenthetical
    is gone — it conceded the bullet's own weakness.

- 2026-09-10 - **Re-verified first-party on two independent surfaces.** `careers.tiaa.org` (HTTP
  200) and the TIAA Workday CXS JSON (HTTP 200, req **R260800505**, `canApply: true`,
  `startDate: 2026-08-28`, `endDate: 2026-09-23`). Deadline verbatim: *"Anticipated Posting End
  Date: 2026-09-23"* - **unchanged, and now corroborated by the Workday `endDate` field.**
- 2026-09-10 - **CLASS-YEAR ERROR FOUND AND CORRECTED, and it was the difference between eligible
  and not.** The board carried *"Class of 2027 or 2028"*, inherited from aggregator summaries
  (Built In / Glassdoor derivatives). **First-party text on both surfaces says "Class of 2028 or
  2029".** Kenneth is class of **2029** - **he was recorded as ineligible-adjacent on a role he
  actually clears.** This is ROLE-SPEC's core rule earning its keep: aggregators are leads, never
  sources.
- 2026-09-10 - **The "2027" in this file's slug and title is DERIVED, not first-party.** The
  requisition title is simply *"Churchill Summer Internship: Portfolio Analytics"*; the string
  "2027" appears nowhere on the page or in the JSON. Summer 2027 follows from rising-junior/senior
  plus class of 2028/29, but it is an inference and is now labelled as one.
- 2026-09-10 - **One hedge worth carrying:** the deadline is worded *"Anticipated"*. It is a
  posting-removal date, not a hard applications-close commitment.
- 2026-09-12 - **Deadline re-verified first-party.** TIAA Workday CXS JSON: `endDate 2026-09-23`,
  `canApply true`, `startDate 2026-08-28`, and the class-year string re-confirmed verbatim -
  *"rising Junior or rising Senior (Class of 2028 or 2029)"*. **Unchanged. 11 days.**
- 2026-09-12 - **DEFECT FIXED: this packet listed a resume bullet that is not on the attached
  resume.** The shipped `FINANCE.pdf` (built 2026-09-10) has **no Seton Hall Accounts Payable
  entry** - `fit.py` dropped it, plus Primerica and Crowe, to hold one page, even though
  `make_all.finance()` builds all three. Flagged in-place. **The resume was not regenerated - that
  is Kenneth's call, not this board's.**
- 2026-09-14 - **Deadline re-verified first-party. `endDate` unchanged at 2026-09-23. 9 DAYS.**
  TIAA Workday CXS JSON (HTTP 200, 12,723 bytes): `startDate 2026-08-28`, `endDate 2026-09-23`,
  `canApply true`, `postedOn "Posted 17 Days Ago"`, `jobReqId R260800505`.
  > **ONE INTERNAL DISAGREEMENT, AND IT FAVOURS THE EARLIER DATE.** The same record's own countdown
  > widget reads **`timeLeftToApply: "8 days left to apply"`**, which from 2026-09-14 lands on
  > **2026-09-22**, not 2026-09-23. `closes:` stays at the structured `endDate` because that is the
  > stated field - **but plan for 09-22.** This is the Anthropic lesson in a second costume: where a
  > posting states its own deadline twice and the two disagree, the earlier one is the one that can
  > cost him the cycle.
- 2026-09-15 — **Re-verified first-party. UNCHANGED, and the two-countdown disagreement persists
  exactly as recorded. 8 days; plan for 7.** Workday `/wday/cxs/` HTTP 200, 12,723 bytes:
  `startDate 2026-08-28`, **`endDate 2026-09-23`**, `canApply true`, and the same record's widget
  reads **`timeLeftToApply: "7 days left to apply"`** → **2026-09-22**. Same one-day gap as 09-14
  (which read 8 days → 09-22), so the two fields are internally consistent with each other across
  passes; they simply disagree about the last day. **`closes:` stays at the stated field; the queue
  tells him to plan for 09-22.** Eligibility re-confirmed verbatim: *"Preferred candidate will be a
  rising Junior or rising Senior (**Class of 2028 or 2029**)"* — a preference, not a gate.

- 2026-09-16 — **Re-verified first-party from TIAA's `/wday/cxs/` record. Unchanged.** HTTP 200,
  12,705 bytes, `canApply: true`, `endDate: 2026-09-23`, widget **"6 days left to apply"**.
  **7 days from today; plan for 6.**

  **Same corroboration pattern as Prudential:** yesterday's "7 days left" from 09-15 and today's "6 days
  left" from 09-16 both resolve to **2026-09-22**. Two reads a day apart converging on one absolute date
  — here the widget is a measurement, not a rounding artifact. `closes:` stays 2026-09-23 on the
  structured field; **work to 09-22.**
- 2026-09-17 - **THIRD CONSECUTIVE READING, AND THE WIDGET HAS STOPPED BEING INTERESTING.**
  Re-retrieved first-party from the TIAA `/wday/cxs/` endpoint: HTTP 200, **12,723 bytes**,
  `canApply: true`, `endDate: 2026-09-23` **held for the third day running**,
  `timeLeftToApply: "5 days left to apply"`.
  > **"7 days left" (09-15) - "6 days left" (09-16) - "5 days left" (09-17). Three readings on
  > three consecutive days, every one of them resolving to 2026-09-22.** Two convergent readings
  > made the widget credible; three make it boring, which is the only thing you ever want a date to
  > be.
  `closes:` stays **2026-09-23** - the structured field is what the employer commits to - and the
  working date is **09-22**. **6 days.**

- 2026-09-17 - **A FROZEN DAY-COUNT WAS REMOVED FROM THIS PACKET'S HEADER.** The header carried a
  day count written on the day the packet was drafted and **never recomputed since** - this file's
  said **"17 DAYS"** while the role closed **today**, and the same defect was live on four of the
  five queue items simultaneously (Churchill "17 DAYS" at 6, Prudential "10 DAYS" at 8, NY Fed
  "22 DAYS" at 11).
  > **`apply-queue.md` opens with the line "every number below appears exactly once in this file."
  > That was false, and had been for weeks** - the countdown table stated the live number and each
  > packet body restated a dead one a few lines below it. **A stale number sitting next to a fresh
  > one is worse than no number: it reads as corroboration.**
  Days now live in exactly one place - the countdown table, recomputed every pass. **The packet
  header states the close DATE, which does not decay, and never a duration, which does.**
- 2026-09-19 — Deadline RE-VERIFIED first-party, HELD — FOURTH convergent reading. TIAA Workday CXS (HTTP 200, 12,723 bytes): endDate **2026-09-23**, unchanged across 09-15 / 09-16 / 09-17 / 09-19, and the countdown widget now reads **'3 days left to apply'**, which from today resolves to **2026-09-22**. canApply: true. The two artifacts have now disagreed by exactly one day on four consecutive readings, which is the ordinary Workday end-of-window-exclusive offset and not a moving date. **Work to 09-22.** This is now the nearest live item on the board and the only one inside a week.
- 2026-09-21 — **RE-VERIFIED FIRST-PARTY, AND THE DATE TIGHTENED BY ONE DAY.** TIAA's Workday CXS
  record returns HTTP 200: `endDate: 2026-09-23`, **`timeLeftToApply: "1 day left to apply"`**,
  `canApply: true`. **On 09-19 the same widget read "3 days left"; today it reads "1 day left."
  Two readings two days apart on a control that decrements daily, both resolving to 2026-09-22.**
  `closes:` moved 09-23 -> 09-22. The board's "work to 09-22" caution is now a measured date, not a
  caution. **This is the last full day.**
- 2026-09-21 — **The same one-day offset is confirmed on an independent tenant.** The NY Fed
  Corporate Group requisition publishes `endDate: 2026-09-29` with `timeLeftToApply: "7 days left"`
  = 09-28. **Workday's `endDate` is one day later than its own countdown on both tenants**, so the
  countdown is the field to trust and `endDate` is the ceiling.
- 2026-09-21 — **ATS gate re-run on BUYSIDE-SELLSIDE** (the variant actually attached) against the posting
  text retrieved today. Hard checks pass, exit 0. **The prior verdict had been measured on FINANCE.**
- 2026-09-21 — **Contradictory attach instruction removed** from the packet body.
- 2026-09-22 - **STILL SUBMITTABLE TODAY. The countdown reads `"12 hours left to apply"` and
  `canApply: true`.** Retrieved this morning from the TIAA Workday CXS record, the same field read on 09-19
  (*"3 days left"*) and 09-21 (*"1 day left"*). `endDate` is unchanged at **2026-09-23**.
  > ### The one-day offset is no longer a rule of thumb. It has a mechanism, and the mechanism is midnight.
  > The 09-21 pass adopted *"where Workday publishes both, the countdown is the deadline and `endDate` is
  > the ceiling"* from two same-direction observations on two tenants. **Today's reading explains why.**
  > A countdown of **12 hours** against an `endDate` of **2026-09-23** means the requisition expires
  > around **23:00-24:00 ET on 2026-09-22** - i.e. `endDate` is the MIDNIGHT BOUNDARY that opens 09-23,
  > so the last day on which a human can actually submit is the day before it.
  >
  > **That converts an empirical offset into a derivation**, and a derived rule survives a tenant that
  > publishes only `endDate`: read it as midnight-opening, and the operative last day is `endDate - 1`.
  > The board had been carrying this as a caution, then as a date. **It is now a reason.**
  **Third convergent reading, three separate days, on a control that decrements.** Nothing moved.
  **This is the eighth-day-of-life item and it is blocked on one click.** ~20 minutes, most of which is
  creating the TIAA Workday account.
