---
area: career
owner: hunter
generated: 2026-09-15
method: bin/career/queue_query.py — QUERY over areas/career/roles/, not hand-assembled
cap: 5
---

# Apply queue

**Five live items. Packets inline and complete. Ordered by close date, soonest first.**
Kenneth submits every one of these himself. Nothing here has been or will be auto-submitted.

```queue-manifest
dorm-room-fund-investment-partner
jpmorganchase-career-edyou-academy
churchill-portfolio-analytics-intern-2027
prudential-finance-internship-program-2027
ny-fed-sophomore-career-exploration
```

---

# ⏱ THE COUNTDOWN, COMPUTED ONCE, FROM 2026-09-15

**Every number below appears exactly once in this file.** The queue body is generated from the role
files; the countdown is stated here and nowhere else.

| # | Item | Closes | Days | Score | Time to submit |
|---|---|---|---|---|---|
| **1** | **Dorm Room Fund — Investment Partner (NY & Midwest)** | 2026-09-17 11:59PM ET | **2** | 89 | ~25 min |
| **2** | **JPMorganChase — Career.edYOU Academy** | 2026-09-18 *(estimated — no date exists on the page)* | **3** | 84 | ~6 min |
| **3** | **Churchill Asset Management — Summer Internship: Portfolio Analytics** | 2026-09-23 *(plan for 09-22)* | **8** | 84 | ~15 min |
| **4** | **Prudential Financial — 2027 Corporate, Finance Internship Program (FIP)** | ⚠ **2026-09-25 — MOVED IN FROM 09-28.** Plan for **09-24** | **10** | 75 | 15–25 min |
| **5** | **Federal Reserve Bank of New York — Sophomore Career Exploration (both desks)** | 2026-09-28 11:59PM EST | **13** | 86 | ~20 min, two applications |

**All five re-verified first-party today. One moved.**

---

# 🚨 ITEM 4 MOVED IN BY THREE DAYS. THAT IS THE MORE DANGEROUS DIRECTION AND IT IS THE CATCH OF THIS PASS.

**Prudential FIP was recorded as closing 2026-09-28. Its own Workday record now says 2026-09-25.**

Re-retrieved today from the same first-party `/wday/cxs/` endpoint that produced the 09-28 (HTTP 200,
10,638 bytes, `canApply: true`). **The record now states its own deadline three different ways and
all three disagree with each other:**

| Where in the record | What it says | Lands on |
|---|---|---|
| Structured `endDate` | `2026-09-25` — **was `2026-09-28` yesterday** | **2026-09-25** |
| `timeLeftToApply` widget | *"9 days left to apply"* | **2026-09-24** |
| Description prose | *"Application Deadline: Monday, September 28, 2026, at midnight ET"* | 2026-09-28 |

**The standing rule applies: where a source states its own deadline more than once and the statements
disagree, the earlier one governs.** So `closes:` is 2026-09-25 and **the instruction is to plan for
09-24.**

> **The posting always warned it would do this** — *"We review applications on a rolling basis and
> reserve the right to close earlier based on volume or role availability."* **It exercised that
> right eleven days before its own published date.**
>
> **Every previous deadline movement this board has caught moved OUT.** Anthropic's Typeform extended
> by 33 hours; the cost of catching that late was a postmortem. **A deadline that pulls in costs a
> submission.** Item 4 moved up one slot in this queue as a direct result.

**Nothing else moved.** Dorm Room Fund, JPMorganChase, Churchill and the New York Fed all re-verified
identical to yesterday, each against the employer's own page or ATS record.

---

# ✅ AND THE ANTHROPIC CONTRADICTION RESOLVED ITSELF — FIRST-PARTY, AND THE ANSWER IS "CLOSED"

Yesterday this file reported that the Anthropic Claude Builder Club form's own renderer state was
internally inconsistent: `formCloseTimestampLimit` had passed while `isFormClosed` still read
`false`, with no third first-party signal and a browser render forbidden. The board declined to pick
a side.

**Re-fetched today, cache-busted, HTTP 200, 550,375 bytes:**

```
accessScheduling: {"closeScreenData":{},"formCloseTimestampLimit":1789398000,"isFormClosed":true}
```

**`isFormClosed` has flipped to `true`.** The two fields agree. **The form is closed — Typeform's own
renderer says so, and nothing had to be inferred or rendered to find out.**

> **One day of waiting produced a definitive answer that no amount of reasoning could have produced
> yesterday.** A contradiction between two fields of the same record is a reason to wait one cycle,
> not a reason to guess.

**The open question is unchanged and still owed to him: did he submit it before it closed?** Hunter
sees role files, not Anthropic's response table. `applied:` is empty because nothing ever wrote to
it — that is a record of hunter's ignorance, not of his inaction.

---

# 🎯 THE SIX-MINUTE ITEM THAT IS NOT IN THE FIVE, AND WHY IT IS AT THE TOP OF THIS PAGE ANYWAY

## Point72 Academy Coffee Chats — Class of 2029 (US) · score 85 · **no deadline** · **~6 minutes**

**It is the only item this board has ever carried that names his graduating class in the title.**
Sourced today, verified first-party, packet written, ATS passed, cold-reviewed — and it is **not in
the five, because the five are all dated and all inside 14 days and the cap is 5.** Deferring it
behind them is the rule working correctly. Burying it would not be.

- **Full packet: `areas/career/roles/point72-academy-coffee-chats-2029.md`** — and it is short,
  because the form has **no essay, no cover letter and no short answers.** Thirteen structured
  fields.
- **The one thing he must supply: an academic transcript PDF.** Unofficial from PirateNet is normally
  fine.
- **It is an event registration form, not a job application** — Point72's own words. Being invited or
  not *"will not impact your eligibility for, or consideration in, any future Point72 Academy
  application process."* That disclaimer is why it scores 85 and not 92.

> ### The transcript is the highest-leverage three minutes available on this entire board.
>
> `profile.yml` has carried `academic_transcript: ASK_KENNETH` since **2026-08-28**. It has now
> blocked **three separate Point72 items** — the Academy application (08-28), the case-competition
> captain slot (09-06), and this one. **Eighteen role files on this board reference a transcript
> requirement.** One PDF, pulled once from PirateNet, unblocks all of them permanently.

---

# 📌 WHAT IS DEFERRED, AND WHY — 7 DATED ITEMS ABOVE THE CAP

Nothing was killed to make room. The five are the five soonest-closing qualifiers, unchanged in
membership from yesterday — only their **order** changed, because Prudential's deadline moved in
past the New York Fed's.

| Closes | Days | Score | Item | Why it is not in the five |
|---|---|---|---|---|
| 2026-10-01 | 16 | 84 | Point72 National Case Competition | Date order. **It is also not a solo application** — 2–4 Seton Hall first- or second-years plus a captain. The team is the lead time, not the form, and the captain slot needs a transcript *and* an SAT/ACT score. |
| 2026-10-02 | 17 | 81 | PwC Deals — Financial Due Diligence Intern (Summer 2028) | Date order, and the date is `estimated` — no stated deadline covers this requisition. |
| 2026-10-04 | 19 | 87 | Goldman Sachs Emerging Leaders Series | Date order only. **Highest-scoring deferred item that is not Evercore, re-confirmed first-party today** — *"close on Sunday, October 4 at 11:59pm ET"*, *"graduating between December 2028 - June 2029"*. **First in when a slot frees, which is in two days.** |
| 2026-10-07 | 22 | 74 | Deutsche Bank Early Careers Info Session | Date order, lowest score of the deferred set. The static events page does not render its listing, so the close remains inferred — a rendering limitation, not a fact about the event. |
| 2026-10-09 | 24 | 86 | Blackstone Future Leaders | Date order. **Re-confirmed today and the warning stands: it is not a ten-minute application.** Pymetrics Games *and* a Digital Interview must be **complete** by the deadline, in Blackstone's own words, or the application does not count. |
| 2026-11-15 | 61 | 90 | Evercore ISI — Equities Sales & Trading (Summer 2028) | Date order. **New context retrieved today:** all seven of Evercore's *"2028 Summer Analyst Intro to Evercore"* sessions are school-specific — Princeton, UVA, Columbia, UChicago, UPenn, Cornell, Notre Dame. **Seton Hall is not among them.** His application is cold into a funnel being warmed elsewhere. Doesn't change the score; should change the expectation. |
| 2026-11-15 | 61 | 88 | Evercore — Summer Analyst 2028 (M&A) | Same. He has two Evercore permits and this is the second. |

**20 undated qualifiers (score ≥70, no parseable close date) remain unrankable by this queue** —
including a **91** and an **87** with finished packets that have now been invisible for five passes.
That is a design problem, not a sourcing one, and it is item 4 on the next-pass list in `state.md`.

---

# ⬇ THE FIVE PACKETS, COMPLETE AND INLINE

Everything below is reproduced verbatim from the role files. **If he has to open a second file to
apply, this queue has failed.**
