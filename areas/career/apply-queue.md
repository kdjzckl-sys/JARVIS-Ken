---
area: career
owner: hunter
generated: 2026-09-22
method: packets extracted VERBATIM from areas/career/roles/ - order and cap produced by bin/career/queue_query.py; the undated section below is produced by bin/career/undated.py. Neither is hand-assembled.
cap: 5
---

# Apply queue

**Five live items. Packets inline and complete. Ordered by close date, soonest first.**
Kenneth submits every one of these himself. Nothing here has been or will be auto-submitted.

```queue-manifest
churchill-portfolio-analytics-intern-2027
ny-fed-sophomore-career-exploration
amex-sophomore-finance-nyc-2027
point72-national-case-competition
goldman-sachs-emerging-leaders-series
```

---

# THE COUNTDOWN - COMPUTED ONCE, TODAY, 2026-09-22

**Every number below appears exactly once in this file.** A packet header states the close **date**,
which does not decay. The duration lives here and only here (`les-00007`, enforced by
`queue_query.py --check`).

| # | Item | Closes | Days | Score | Time to submit |
|---|---|---|---|---|---|
| **1** | **Churchill Asset Management - Portfolio Analytics** | **2026-09-22 — TODAY** | **0** | 84 | ~20 min |
| **2** | **Federal Reserve Bank of New York - Sophomore Career Exploration** | 2026-09-28 | **6** | 86 | ~25 min + ~8 min |
| **3** | **American Express - 2027 Sophomore Finance, New York** | 2026-09-30 11:55PM ET | **8** | 81 | ~20 min |
| **4** | **Point72 - Academy National Case Competition** | 2026-10-01 | **9** | 84 | ~10 min form |
| **5** | **Goldman Sachs - 2026 Emerging Leaders Series** | 2026-10-04 11:59pm ET | **12** | 87 | ~25 min |

**All five re-verified first-party this morning.** Nothing moved.

---

# 🔴 ITEM 1 IS STILL SUBMITTABLE. IT CLOSES TONIGHT.

**Churchill's Workday countdown reads `"12 hours left to apply"` and `canApply: true`**, retrieved
this morning. It is open. It closes at end of day.

> ### The one-day offset is no longer a rule of thumb. It has a mechanism, and the mechanism is midnight.
> The board adopted *"where Workday publishes both, the countdown is the deadline and `endDate` is
> the ceiling"* on 09-21, from two same-direction observations on two tenants. **Today's reading
> explains why it is true.** A countdown of **12 hours** against a published `endDate` of
> **2026-09-23** means the requisition expires around **23:00-24:00 ET tonight** — so `endDate` is
> the **midnight boundary that opens 09-23**, and the last day a human can actually submit is the
> day before it.
>
> **That turns an empirical offset into a derivation**, which matters because a derivation survives
> a tenant that publishes only `endDate`: read it as midnight-opening and the operative last day is
> `endDate - 1`. Three readings on three separate days (09-19 *"3 days left"*, 09-21 *"1 day left"*,
> 09-22 *"12 hours left"*) all resolve to **2026-09-22**.

**~20 minutes, and most of it is creating the TIAA Workday account.** The writing below is done.

---

# 🟡 ONE MORE ROLE DIED, AND THE NEW SURFACE IS WHAT FOUND IT

**NewForm - Business Development Intern (score 70) is gone from NewForm's own Ashby board.**
Posting ID `c3902487-...` is absent from a board endpoint that returned **HTTP 200 with 22 live
jobs** on the same request, while **five sibling boards queried in the same run each resolved their
exact target ID with `isListed: true`**. Nothing 403'd; the endpoint answered, and the answer was
that the requisition no longer exists.

> ### That is the SIXTH role to die on this board carrying a finished packet and zero submissions
> — after Pear VC, Dorm Room Fund, Prudential FIP, Houlihan Lokey and Optiver. **Three of the six
> died in the last eight days, and all three were undated.**
>
> **It is also the first one that was caught rather than discovered.** NewForm was checked *because*
> the undated-qualifier surface shipped today flagged it at **16 days without a touch**, on the
> surface's first run. The three before it were found by accident, weeks late.

**Also killed today, before any of it cost him an application:**

| Killed | Why, in the employer's own words |
|---|---|
| **IMC Trading - 2026 Chess Academy ANZ** (the sweep's only net-new row) | *"Currently enrolled as a full-time undergraduate or postgraduate student at an **Australian or New Zealand** college or university"* |
| **PGIM / Prudential - FIVE 2027 Internship Program requisitions**, four posted in the last 48h, two of them **sales** seats | *"Candidates must be enrolled in an accredited bachelor's program graduating between **December 2027 and May 2028**"* — the class of 2028, not his |

> **The PGIM five are the dangerous kind.** PGIM runs two parallel 2027 tracks whose titles differ
> by **one word** — *"Sophomore **Externship** Program"* (Dec 2028–May 2029, **his**, and already on
> this board at 87 and 83) versus *"**Internship** Program"* (Dec 2027–May 2028, not his). Same
> `PGIM: 2027` prefix, same Newark location, same Workday tenant, graduation windows a year apart.
> **Scoring by employer and programme name would have put a class-of-2028 seat in this queue.**

---

# 🟢 AND ONE FALSE ALARM, CAUGHT BY A CONTROL

**Verition - 2027 Investment Internship (82) is alive.** A probe returned
`{"status":404,"error":"Job not found"}` — the Optiver shape exactly — and it was wrong. Verition's
real Greenhouse token is `veritiongroupllc`; on that board the index returns **HTTP 200 with 29
jobs** and the requisition resolves.

**The defect was hunter's, and it is worth stating because the fix is free:** the token was guessed
from the employer name after reading `apply_url`, **while `source_urls` on that same role file
already carried the correct one.** A pass that reads `apply_url` and not `source_urls` re-derives
what the gate already verified.

The control is what stopped a false death: **all four guessed tokens 404'd on the BOARD INDEX, not
just on the job.** A 404 under a token whose index also 404s proves nothing. Same discipline that
cleared Amex, applied one level up.

---

# DEFERRED ABOVE THE CAP - AND ONE OF THEM STILL NEEDS TO START

**Five** roles qualify (open, dated, score >= 70) and sit above the 5-item cap. Named, with the reason:

| Role | Closes | Score | Why deferred |
|---|---|---|---|
| **🆕 Bain & Company - Consulting Kickstart** | **2026-10-05** | **79** | **Sixth by close date TODAY and FIFTH tomorrow** — it is behind the cap only because Churchill occupies slot 1 and closes tonight. **Do not wait for the queue to catch up: it is ~10 minutes and it closes in 13 days.** Packet inline at `areas/career/roles/bain-consulting-kickstart-2026.md`. |
| **Deutsche Bank - Early Careers Info Session** | 2026-10-07 | 74 | Lowest score of the seven, and it is a **registration for an info session, not an application**. The series recurs - **2026-11-10** and **2026-12-10**. Missing October costs one month, not one cycle. |
| **Blackstone - US Future Leaders** | 2026-10-09 | 86 | Sixth by close date. **See below - deferring this one by date is the wrong instinct.** |
| **Evercore ISI - Equities S&T Summer 2028** | 2026-11-15 | 90 | Highest score on the board; enters the queue as the September items clear. |
| **Evercore - M&A Summer Analyst 2028** | 2026-11-15 | 88 | Same. |

> ### BLACKSTONE IS DEFERRED BY DATE AND ITS WORK IS NOT DEFERRABLE
> Blackstone requires **Pymetrics Games and a Digital Interview COMPLETE by the deadline** -
> *"your application is not considered complete until all steps above have been actioned."* That is
> ~45 minutes of timed assessment that cannot be done on the final evening. **A date-ordered queue
> will never surface it in time.** Its packet is finished and reviewed at
> `areas/career/roles/blackstone-future-leaders.md`. **Start the written half this week.** This is
> the one place where the cap and the work genuinely disagree, and the cap is not the thing to trust.

---

# 🆕 THE REVISIT MECHANISM CAUGHT A SOPHOMORE-ONLY PROGRAMME ON ITS OPENING DAY

**Bain Consulting Kickstart was parked at `watch` on 09-08** with one line — *"the highest-urgency
watch on the board: a sophomore programme that RUNS IN OCTOBER and whose cycle is pending in
September"* — and `revisit: 2026-09-22`. **The date came due today. The cycle is open.**

> *"We welcome **second-year (sophomore) undergraduate students attending a four-year university in
> the United States or Canada**."* · *"Submit your application by **Monday, October 5th at 11:59pm
> PST**."*

**Promoted `watch` → `open`, rescored 64 → 79, packet written.** It is one of very few items on this
board that names his **class standing** and attaches nothing else — no GPA gate, no major gate, no
graduation window to interpret.

**And the source URL on file was a 404, which nearly buried it.**
`bain.com/careers/find-a-role/campus-programs/` returns **HTTP 404** against **controls at
`/careers/find-a-role/` and `/careers/` returning 200** — a real 404, not a bot wall. Bain moved
campus programmes to a new path; the live page was found through Bain's own `sitemap.xml`.
**`les-00001` exactly: a wrong apply link fails silent**, and a pass that read the 404 as "not open
yet" would have re-dated the revisit and missed a 13-day sophomore window.

**Two other `watch` revisits fell due today and were actioned:** Morgan Stanley Early Insights →
**closed** (*"This program is no longer active"* — and it was an **EMEA / United Kingdom** requisition
all along, carried at 74 for eleven passes without that ever being recorded). Contrary Venture
Partner → **promoted to `open` at a reduced 75**, see below.

---

# 🟠 CONTRARY: TWO OF THEIR OWN SURFACES DISAGREE, AND NEITHER IS DISMISSABLE

The published deadline **passed nine days ago** (*"We have a final deadline of Sunday, September 13th
at 11:59pm PT"*). **The application is still live** — `applications.contrary.com` shows a status
badge reading **"Open"**, and the Typeform serves a working "Begin Application" screen, not
Typeform's closed screen.

> **The correct response to two contradictory first-party surfaces is not to pick one.** Killing it
> ignores a live form their own dashboard calls Open; queueing it with a 09-13 date puts an expired
> deadline on this page. **So: `status: open`, `closes: ""`, score 80 → 75 (only the timing dimension
> moved), and it lands in the undated block below** — which is the exact case that surface was built
> for, shipped this morning. **This is its first live use.**

**Packet written, and the form resolved an eligibility question the prose could not:** *"What year do
you graduate?"* offers **2027 | 2028 | 2029 | 2030+**. **2029 is a selectable option.**

**~20 minutes. This is the one lane where being a sophomore founder is an advantage rather than
something to apologise for.**

---

# ⚫ THE ONLY NUMBER THAT MATTERS: **0 SUBMITTED**

**35 packets live · 35 pending review · 0 approved · 0 submitted · 13 passes.**

> **That 35 is a different 35 than yesterday's, and yesterday's was wrong.** `drafts.py` counted a
> packet by the presence of a `## Packet` heading — so two role files whose entire packet body was a
> paragraph *explaining why no packet had been written* were exported as finished drafts and counted.
> **The real figure yesterday was 33.** One of the two phantoms, **Cursor Ambassadors, scores above
> the ≥70 packet gate and had been counted as done for fifteen days.** Fixed: `drafts.py` now trusts
> the frontmatter `packet:` field. **Today's 35 is 33 real ones plus two written this pass** (Cursor,
> Contrary).

**Nothing in this queue is blocked on hunter.** Every item below has a first-party verified
deadline, a finished packet, a named resume whose ATS gate was run against *that* resume, and
pre-written short answers. **All five are blocked on one click each.**

**Churchill is open for another twelve hours.** If it closes unsubmitted it is the eighth
unactioned expiry.

---

# 1. Churchill Asset Management (Nuveen / TIAA) - Portfolio Analytics

*Packet reproduced verbatim from `areas/career/roles/churchill-portfolio-analytics-intern-2027.md`. The close date and days-remaining for this item are in the countdown table above and nowhere else.*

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

---

# 2. Federal Reserve Bank of New York - Sophomore Career Exploration

*Packet reproduced verbatim from `areas/career/roles/ny-fed-sophomore-career-exploration.md`. The close date and days-remaining for this item are in the countdown table above and nowhere else.*

**Employer:** Federal Reserve Bank of New York · **Role:** 2027 Summer Intern — Sophomore ·
**Closes 2026-09-28, 11:59 PM EST** · **Time to submit: ~25 minutes for the first
desk, ~8 for the second.**

**Apply at (desk 1 — Executive Office, PSA):**
https://rb.wd5.myworkdayjobs.com/FRS/job/New-York-NY/XMLNAME-2027-Summer-Intern---Executive-Office----Process-Simplification---Automation---Sophomore_R-0000033100

**Apply at (desk 2 — Corporate Group):**
https://rb.wd5.myworkdayjobs.com/FRS/job/New-York-NY/XMLNAME-2027-Summer-Intern---Corporate-Group---Sophomore_R-0000033121

**CV to attach: `Lionel, Kenneth Resume - S&T.pdf`.** **ATS: PASS.**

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

### The one-liner to lead with — Executive Office / PSA

> Math Finance sophomore who builds process automation commercially — I run an AI implementation
> consultancy whose entire product is taking a manual business process apart and shipping the
> version that runs without a person in it.

### Resume bullets — Executive Office / PSA desk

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
> **/!\ 2026-09-18 — THE WOW BRAND BULLET IS NOT ON THE ATTACHED PAGE, AND NEVER WAS.**
> This packet was written against `FINANCE.pdf`, which dropped WOW Brand for fit on
> 2026-09-01; it now attaches `S&T.pdf`, which has never carried it either — podcast guest
> acquisition is the weakest signal on a page read by a markets desk, and it leads the SALES
> variant instead, where outbound is the point.
>
> Found by `python bin/career/cv_route.py claims`, not by hand. This one is **pre-existing**:
> it predates the 2026-09-18 variant split and had been sitting here unflagged.
>
> **The fact is true — say it in the letter or the interview, not as a resume line.**
- **Investment Banking Intern — Deal Sourcing, Acquisition Network** — screened **300+** lower
  middle-market targets via CIMs, P&Ls and full financial statements; advanced **100+** to pre-LOI.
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
  day** in Unimarket and Banner Finance and ran the document control behind each payment.
  *(Deliberate: this is the manual, high-volume, error-prone process type the PSA team exists to
  automate, and he has done it by hand.)*
- **BS Mathematical Finance, Seton Hall University**, **GPA 3.9/4.0**, expected **May 2029.**

### Cover letter — Executive Office / PSA — paste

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

### Cover letter — Corporate Group — paste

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

### Short-answer bank — the questions this application and its screen will ask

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

### What's missing — you must supply

1. **A Workday account on `rb.wd5.myworkdayjobs.com`.** Hunter never creates accounts.
2. **How many desks to apply to.** Twelve are open. **Two is the recommendation** — Executive
   Office first, Corporate Group second. Twelve is spraying and the same recruiting team sees all
   of them.
3. **The "automation that was wrong" story.** Yours, and it is the strongest thing you have for
   the PSA desk.
4. **Your transcript**, if the portal asks. **Fifth item on this board threatened by it.**
5. **A ten-week full-time summer decision.** Cheap to apply, not cheap to accept.

---

# 3. American Express - 2027 Sophomore Finance, New York

*Packet reproduced verbatim from `areas/career/roles/amex-sophomore-finance-nyc-2027.md`. The close date and days-remaining for this item are in the countdown table above and nowhere else.*

**Employer:** American Express · **Role:** Campus Undergraduate Summer Internship Program - 2027
Sophomore Finance, Finance - New York, NY · **Closes 2026-09-30, 11:55PM ET** ·
**Time to submit: ~20 minutes** — account creation on the Amex careers portal (~5 min), resume
upload, the standard profile fields, and the answers below, which are already written.

**Apply at:** https://aexp.eightfold.ai/careers/job?domain=aexp.com&pid=26011904

**Requisition 26011904** — confirm the title reads **"2027 Sophomore Finance"** before submitting.
**If it reads "2027 Finance" without the word Sophomore, it is the sibling requisition, it closes
the same night, and he is not eligible for it.**

**CV to attach: `Lionel, Kenneth Resume - FINANCE.pdf`** from
`C:\Users\lionelke\Downloads\resume-2026-08\`.
**ATS: PASS 2026-09-19, exit 0** — all five hard checks green (text layer 5,019 chars over 1 page;
name, email, phone and LinkedIn all parser-readable; section structure intact). **Keyword coverage
40.0% of the top-30 posting terms**, covering `finance`, `services finance`, `business`, `global`,
`data`, `financial`, `analysis`, `skills`. **No keyword was added.** Coverage is a report, not an
instruction.

**This is a cold application.** No American Express contact exists in `areas/network/contacts/`.
There is no referral to chase and no warm path to wait for — it stands on the resume and the
answers.

### Two form fields worth pre-answering, because they are quick and the posting flags them

- **Work authorization.** The posting states: *"Employment eligibility to work with American
  Express in the United States is required as the company will not pursue visa sponsorship for
  these positions."* He is a **US citizen or permanent resident and requires no sponsorship, now or
  in the future** (`profile.yml`). Answer both parts of the standard question accordingly.
- **Location.** The role is **onsite in New York, NY**. He is in **Hoboken, NJ** — one PATH stop.
  If the form asks about relocation or commute, there is nothing to negotiate.

### Tailored resume bullets

Drawn only from `bin/resume/content.py`. Every number traces to that file.

- **Screened 300+ lower middle-market targets** across manufacturing, automotive, transportation
  and legacy industrials as an Investment Banking Intern at Acquisition Network — working through
  CIMs, P&Ls and full financial statements to assess business quality, earnings durability,
  customer concentration and acquisition fit; **advanced 100+ to the pre-LOI stage** by
  synthesizing diligence findings and prioritizing the pipeline against mandate criteria.
- **Co-Vice President, Hall Street Fund** (student-managed investment fund) — **oversee the fund's
  pitch process and general-meeting programming, interview incoming analysts alongside the
  Presidents, and run its speaker events, office visits and networking nights**; produce
  healthcare-sector equity research and **authored the thesis behind a 200-share allocation to
  Merck & Co.**
- **Staff Writer, Stillman Exchange** — publish weekly equity and macro research on rate decisions,
  earnings and policy, written for a general student readership rather than for specialists.
- **Point72 Case Study (Oct 2025)** — built a three-statement model, DCF and comparable company
  analysis on Li Auto Inc. in a **four-person team** and delivered a Buy-rated pitch.
- **Founder, Auctus Systems & Ops** — architected and shipped the outbound system on **Next.js,
  Node and Postgres**, a multi-agent sourcing, verification and routing pipeline that has produced
  **970+ verified NJ/NY targets**; **built a deterministic evidence gate that scores and filters
  every lead before it can be contacted.**
- **BS Mathematical Finance, Seton Hall University** (Stillman School of Business), GPA
  **3.9/4.0**, expected **May 2029**. **Technical: Excel, Python, financial statement analysis,
  valuation (DCF, comps, precedent transactions), three-statement modeling.**

### Statement of interest / "Why American Express Finance?" (~205 words — ready to paste)

> American Express is one of the few large financial institutions that is simultaneously the
> issuer, the network and the acquirer. That closed-loop structure is the reason a line item like
> Global Merchant and Network Finance exists on this posting and has no clean equivalent at a bank
> that only issues cards — and it is why the Finance organization here has to understand both sides
> of every transaction it reports on. That is a more interesting problem than the one I expected to
> find when I started reading.
>
> My own work has been the small version of it. As an investment banking intern at Acquisition
> Network I screened over 300 lower middle-market companies through CIMs, P&Ls and full financial
> statements and moved more than 100 to pre-LOI — deciding on incomplete information whether a
> business's earnings would hold. At the Hall Street Fund I am Co-Vice President: I run the pitch
> process, produce healthcare-sector equity research, and wrote the thesis behind our 200-share
> Merck position, then defended it to the investment committee. I write a weekly markets column for
> the Stillman Exchange, which is where I learned to make a number mean something to someone who
> does not already care.
>
> What I have not had is a finance function at this scale to be measured against.

### Short-answer bank

**"Which functional area interests you most, and why?"**
> **Corporate Planning & Analysis first, Global Merchant and Network Finance second.** CP&A is the
> closest thing in the organization to the work I already do badly and want to do well: take an
> uncertain forward picture, put a number on it, and be accountable when the number moves. My deal
> screening at Acquisition Network was that question asked about someone else's company — will this
> earn what it says it will earn — and my equity work at the Hall Street Fund is the same question
> asked about a public one. Global Merchant and Network Finance interests me for the opposite
> reason: the merchant side of a closed-loop network is the part of Amex I understand least, and I
> would rather spend a summer somewhere I have no existing opinions to defend.

**"Tell us about a time you analyzed data and drove a recommendation."**
> The Merck thesis at the Hall Street Fund. I cover healthcare, and the work was to decide whether
> the earnings base was durable enough to own through a patent cliff that everyone already knew
> about — which meant the public argument was priced and the question was whether the pipeline and
> the balance sheet covered the gap. I built the view from company filings, sell-side estimates and
> macro data, wrote it up, and recommended the position. Then I had to defend it to the investment
> committee, which is the part that actually teaches you something: the first two objections were
> ones I had considered, and the third was not. The fund took a 200-share allocation. I still track
> what would make me wrong on it.

**"Tell us about something you built."**
> The outbound engine behind my consultancy, Auctus Systems & Ops — a multi-agent sourcing,
> verification and routing pipeline on Next.js, Node and Postgres. It has produced over 970
> verified NJ/NY targets. The part I am proud of is a deterministic evidence gate that scores and
> filters every lead before it can be contacted, because my early lists were full of records that
> looked right and were not. I would rather have a smaller set I trust than a large one I do not.
> **Worth being straight about if you ask the obvious follow-up: I built the pipeline well ahead of
> working it, so the contact volume behind those 970 is small.** Building the controls first was
> the deliberate choice and I would make it again — but the number is a pipeline number, not a
> sales number.

**"Tell us about working on a team."**
> The Point72 case study last October — four of us, a three-statement model, a DCF, comps and a
> Buy-rated pitch on Li Auto. Four people modeling one company generates more version conflicts
> than insight unless somebody owns the assumptions, so we fixed the driver set first and argued
> about it once rather than continuously. At the Hall Street Fund the team problem is different and
> harder: as Co-Vice President I run the pitch process and interview incoming analysts alongside
> the Presidents, and the job is making sure an idea has been tested before it reaches the
> committee — which usually means telling someone their thesis is not ready yet, without costing
> them the willingness to bring the next one.

**"What is a weakness?"**
> I default to building a system when the problem only needed a decision. With the Auctus pipeline
> that instinct was right; I have also spent a weekend automating something I was going to do four
> times. What I have learned to ask is whether the thing will recur — if it will not, I should just
> do it and move on. I am better at this than I was six months ago and it is still the first place
> my attention goes.

### What's missing — Kenneth must supply

1. **An American Express candidate account.** Hunter does not create accounts, ever. **He creates
   it; he submits.**
2. **Confirm the requisition reads 26011904 / "2027 Sophomore Finance"** at the moment of
   submission.
3. **Whether the form asks for a transcript.** Not visible in the requisition record. Have the
   Seton Hall unofficial PDF (3.9) ready before starting — it is three minutes and it unblocks
   three other items on this board too.
4. **Any self-identification / EEO fields.** `profile.yml` marks these `kenneth_only`. Automation
   never answers them and neither does this packet.

---

# 4. Point72 - Academy National Case Competition

*Packet reproduced verbatim from `areas/career/roles/point72-national-case-competition.md`. The close date and days-remaining for this item are in the countdown table above and nowhere else.*

**Employer:** Point72 Asset Management, L.P. · **Role:** 2026 Point72 Academy National Case
Competition - US · **Registration closes 2026-10-01** ·
**Time to submit: ~10 minutes for the form. The teammates are the real work and they are not a
ten-minute task.**

**Register at:** https://job-boards.greenhouse.io/point72/jobs/8726366002

**CV to attach: `Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.pdf`.** **ATS: PASS 2026-09-19, exit 0** — all
five hard checks green (text layer 5,204 chars/1 page; name, email, phone, LinkedIn
parser-readable). Keyword coverage 16.7%; the misses are a mix of HTML artifacts (`nbsp`), dates,
proper nouns, and **generic competition vocabulary (`case competition`, `presentation`, `submit`,
`teams`) that is genuinely absent from the resume.** **No keyword added** — this is a registration
form for a team event, not an ATS-screened job application, so coverage carries little weight here.

**Eligibility, verbatim from the posting retrieved 2026-09-19:** *"All team members must be in
their first or second year of university (no third-year or higher students are eligible)"* and
*"Students graduating outside the December 2028–July 2030 eligibility window are not eligible."*
**He is a second-year graduating May 2029. Both gates clear.**

> ### 🔴 THE ONE RULE THAT CAN DISQUALIFY THE WORK ITSELF, AND IT IS STATED TWICE
> Verbatim: *"develop an investment thesis using **publicly available sources only**"* — and again
> in the prep section, *"develop your investment thesis using publicly available sources only."*
>
> **Tell all three teammates this before anyone opens a terminal.** No paid data vendors, no
> licensed screens, no scraped private sources, nothing from an employer's internal systems.
> Filings, transcripts, press, and public market data.
>
> **This is not in tension with the AI permission.** The posting separately says *"You're
> encouraged to use AI thoughtfully to support your research and analysis"* — AI applied to public
> sources is explicitly invited. **AI is a tool here; the sources are the rule.**

### ⭐ STEP ONE, AND IT IS THE ONLY STEP WITH A LEAD TIME: FIND 1–3 TEAMMATES

**Requirement, verbatim: *"Form a team of two to four students from the same U.S. university. All
team members must be in their first or second year."*** They must also *"remain enrolled there
throughout the competition"* — that obligation runs through **November 13**, not just to
registration.

The obvious pool is the **Hall Street Fund**, where he is **Co-Vice President** — he interviews
incoming analysts alongside the Presidents, so he already knows the underclassmen and has a
standing reason to ask them. **This is not networking; it is asking three people he sees weekly.**

**The ask, if you want it written:** hunter does not draft messages to humans — that is extro's
lane. But this is three sentences to people you already know, so just say it: *Point72 is running a
case competition for first- and second-years, registration closes October 1, the case is assigned
October 2 and due October 12, finals are in New York with travel covered, and the prizes are
scholarships plus an accelerated interview process. Want in?*

### ⚠ DECIDE THE CAPTAIN BEFORE YOU OPEN THE FORM — IT IS A SINGLE POINT OF FAILURE

Verbatim: *"Choose a team captain and a team name. The team captain will be responsible for
submitting one application on behalf of the team and upload a resume for each member."* And:
*"On October 2, 2026, team captains will receive the case assignment and submission instructions."*

**One person registers for everyone, and the case assignment arrives in that one person's inbox on
October 2.** Decide who it is, and **decide which address he monitors daily** — a case assignment
sitting unread in a school inbox over a weekend costs the team two of its ten days.

### Registration form — what it will ask

Team name · the captain · each member's name, school and year · **a resume for each member.**
**Have all three teammates' graduation dates before you open the form** — every one must sit inside
December 2028–July 2030 or the team is disqualified, and finding that out on October 1 is the
failure mode.

> **The posting does not ask for a transcript.** Earlier board notes flagged one as a captain
> requirement; the text retrieved 2026-09-19 asks only for resumes. **Do not let the transcript gap
> block this registration.**

### What he actually brings to the team — and what the competition does NOT let him choose

**The company is assigned, not chosen.** Verbatim: *"Research a company selected by Point72"*, and
the case arrives October 2. **Any plan that depends on picking a name he already follows is void** —
he will get ten days on a company he may never have read about.

That makes the transferable advantage process, not coverage:

- **He has built this exact deliverable before.** The Li Auto case study (October 2025) was a
  three-statement model, a DCF, comps and a Buy-rated pitch in a four-person team. **He knows the
  shape of the artifact and how four people divide it** — which is worth more than sector knowledge
  when the sector is assigned.
- **He writes to a weekly deadline** at the Stillman Exchange and defends views against committee
  challenge at the Hall Street Fund. **A ten-day turnaround is a scheduling problem and he has the
  reps.**
- **Lead the thesis with what would make you wrong.** On an assigned company every team will have
  the same public filings and a similar model. **A named kill condition is the cheapest available
  differentiator**, and it is the one thing a room of investors will actually engage with.

### The commitment, stated honestly before he registers

This is a six-week obligation for four people: case assigned **Oct 2**, presentation due **Oct 12**,
finalists announced **Oct 26**, final deck due **Nov 9**, finals in New York **Nov 12–13** — with
*"each team member must have a speaking role in the final presentation"* and *"teams with absent
members may be disqualified."* Point72 *"will cover travel and accommodation expenses **within
reason**."*

### Referral path — none, and the CRM entry is not one

**`areas/network/contacts/reha-tutuncu.md`** (Head of Portfolio Research, Point72) exists in the
CRM, but it is `status: cold`, `entry: sourced`, with no recorded contact and an email the file
itself flags as an unverified hypothesis. **That is a sourced name, not a relationship, and there
is nothing to refer into anyway** — this is an open registration, not a screened application.

### Open question worth one email, not a blocker

The competition posting states the eligibility window as **December 2028 – July 2030**; the sibling
Coffee Chats posting states **December 2028 – July 2029**. Kenneth (May 2029) clears both, so this
does not affect him — but if a prospective teammate graduates in late 2029 or 2030, **ask
`AcademyRecruiting@point72.com`**, the address the posting provides, rather than guessing.

### What's missing — you must supply

1. **Two or three Seton Hall teammates, first- or second-year.** Nothing else in this packet
   matters until this exists. **Start today, not in late September.**
2. **Their graduation dates**, confirmed against the Dec 2028–Jul 2030 window.
3. **The captain decision and the inbox that gets monitored on October 2.**
4. **October 2–12 capacity, and November 12–13 availability.** The case turnaround is ten days and
   lands mid-semester; the finals are two weekdays in New York. This is a real commitment for four
   people, not just for him.

### Also worth ten minutes, same firm, no queue slot

**Point72 Academy Coffee Chats — Class of 2029.** Registration:
https://job-boards.greenhouse.io/point72/jobs/8730093002 — no deadline, concluding by year end.
**Point72 says explicitly it is not a job application and not an interview.** Register anyway; it
is a form and a conversation.

---

# 5. Goldman Sachs - 2026 Emerging Leaders Series

*Packet reproduced verbatim from `areas/career/roles/goldman-sachs-emerging-leaders-series.md`. The close date and days-remaining for this item are in the countdown table above and nowhere else.*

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

---

<!-- UNDATED-SURFACE:START -->

# THE UNDATED QUALIFIERS — 18 roles the deadline sort CANNOT see

*Generated by `bin/career/undated.py` (Class C, deterministic, $0) — 2026-09-22.*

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
| 1 | **91** | 0d | Quadrillion Labs — Software Engineering Intern (Summer 2027) | `ai` | (empty) | ✅ ready | AI FOUNDER |
| 2 | **87** | 0d | PGIM (the asset management business of Prudential Financial, Inc.) — PGIM: 20… | `s-and-t` | rolling | ✅ ready | BUYSIDE-SELLSIDE |
| 3 | **85** | 6d | Point72 Asset Management, L.P. — Point72 Academy Coffee Chats — Class of 2029… | `s-and-t` | (empty) | ✅ ready | BUYSIDE-SELLSIDE |
| 4 | **84** | 0d | Garda Capital Partners — Trading Analyst Intern, Rates | `s-and-t` | rolling | ✅ ready | BUYSIDE-SELLSIDE |
| 5 | **83** | 0d | PGIM Real Estate (a business of PGIM / Prudential Financial, Inc.) — PGIM: 20… | `pe-vc` | rolling | ✅ ready | BUYSIDE-SELLSIDE |
| 6 | **83** | 0d | Susquehanna International Group (SIG) — Discovery Program: Capital Markets (O… | `s-and-t` | (empty) | ✅ ready | S&T |
| 7 | **82** | 0d | Garda Capital Partners — Trading Analyst Intern, Credit | `s-and-t` | rolling | ✅ ready | BUYSIDE-SELLSIDE |
| 8 | **82** | 0d | T. Rowe Price — Equity Research Internship Opportunity - Summer 2027 | `s-and-t` | (empty) | ✅ ready | BUYSIDE-SELLSIDE |
| 9 | **82** | 0d | Verition Fund Management LLC — 2027 Investment Internship (US) | `s-and-t` | (empty) | ✅ ready | BUYSIDE-SELLSIDE |
| 10 | **81** | 0d | Mercatus Center at George Mason University — Emergent Ventures | `founder-edge` | (empty) | ✅ ready | AI FOUNDER |
| 11 | **80** | 0d | HOF Capital — Venture Capital Investment Intern Fall 2026 | `pe-vc` | rolling | ✅ ready | AI FOUNDER |
| 12 | **78** | 0d | Simular — GTM Intern, Growth Operations | `sales` | (empty) | ✅ ready | SALES |
| 13 | **75** | 0d | Contrary (Contrary Capital) — Venture Partner | `pe-vc` | (empty) | ✅ ready | AI FOUNDER |
| 14 | **74** | 0d | Revise Robotics — Business Development Intern – Summer/Fall 2026 | `sales` | (empty) | ✅ ready | SALES |
| 15 | **72** | 0d | Auctor — Software Engineering Intern | `ai` | (empty) | ✅ ready | AI FOUNDER |
| 16 | **71** | 0d | Anysphere, Inc. (Cursor) — Cursor Ambassadors | `founder-edge` | rolling | ✅ ready | AI FOUNDER |
| 17 | **71** | 0d | KPMG LLP (US) — KPMG Advisory Talent Program — 2027 cycle interest form | `corp-dev` | rolling | ✅ ready | FINANCE |
| 18 | **70** | 0d | Junior (Junior AI) — Software Engineering Intern — Fall 2026 | `ai` | (empty) | ✅ ready | AI FOUNDER |

**How to use this block.** Work the five dated items first — they expire. When a slot clears,
pull the top row here whose packet reads `✅ ready`; its full packet is in its role file and
its review draft is at `areas/career/drafts/<slug>.md`. **Nothing here is inlined on purpose:**
the five dated packets stay inline because they are today's work, and reproducing eighteen more
would turn the action file back into the wall of text that produced 0 sent from 23 drafted.

<!-- UNDATED-SURFACE:END -->
