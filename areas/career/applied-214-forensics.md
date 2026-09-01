---
owner: hunter
updated: 2026-09-01
question: Where did LinkedIn's "Applied · 214" come from, and why is Interview · 0?
method: Read LinkedIn Job Tracker Applied tab directly. Sampled 47 of 214 across pages 1,2,3,6,9.
---

# The 214 — forensics

## Answer

**They are Kenneth's own manual LinkedIn Easy Apply submissions, fired in one compressed burst
roughly 4 months ago (≈ May 2026, end of freshman year).** Not hunter. Not automation.

## The two books never disagreed — they were counting different things

`apply-queue.md` says "Submissions to date: 0." `areas/career/hunter/state.md` (12th pass,
2026-08-31) says "**0 submitted**." Both are **correct**. Hunter has never submitted an
application — by design, per CLAUDE.md. Hunter's counter has simply never known about the
LinkedIn 214, which predate the lane and were sent by hand.

Two books, neither wrong, never reconciled. There is no missing automation and nothing to fix
in the agent lane. **Do not "correct" apply-queue.md to 214** — it would be false. The right fix
is a line in hunter's state noting the 214 pre-lane manual submissions as prior history.

## The timeline: a burst, not a campaign

| Page | Position in set | Applied |
|---|---|---|
| 1 | 1–9 | 1–3 months ago |
| 2 | 10–19 | 4 months ago |
| 3 | 20–28 | 4 months ago |
| 6 | ~50–58 | 4 months ago |
| 9 | ~80–89 | 4 months ago |

Ninety items deep and still "4 months ago." The overwhelming majority of the 214 went out in a
single compressed push. Roughly 9 have been sent in the last three months. **This was one burst
at the end of freshman year, not a sustained campaign** — which is why volume is the wrong lever
to pull now.

## Why zero interviews — three structural causes, in order

**1. Eligibility. The biggest one.** A large share of the 214 are full-time, degree-required,
experienced-hire roles. Sampled examples: Investment Banking Analyst (Oaklins DeSilva+Phillips),
Asset Management Analyst (Alexander Chapman), Investment Analyst/Associate (Summit Financial),
Junior Sales Trader (OTC FLOW), Junior Hedge Fund Sales (Tradeweb), Business Development Analyst
(JCW, Forge52), Trader (Marathon). These require a completed bachelor's. He was a **freshman**.
Auto-filtered on the graduation-date field before a human ever read the resume.

**2. Listing quality.** The set is heavy with:
- **Staffing agencies** posting pipeline roles: The Green Recruitment Company, Alexander Chapman,
  JCW Group
- **Aggregator / resume-collection posts**: Wall Street Oasis appears **4×** in a 47-item sample
  (Quant Research, Strategy Consulting, Venture Capital, Equity Research) — these are lead
  capture, not jobs
- **Outright junk**: Atlas Capital Markets ("Stock Trader Opportunity We trade pre market 4am est
  … plus we are expanding and have other opportunities in sales and social media"); Caprae
  Capital's unpaid "Undergrad Buyside Analyst"; Crossing Hurdles "$60/hr remote"
- **Off-thesis**: Rappahannock Electric Cooperative (Virginia), Hadron Energy, Impiricus

**3. Duplicates.** In a 47-item sample: Cronus Capital Corporate Finance Intern applied **twice**
(1mo and 2mo ago); 1752vc VC Fellowship applied **twice**. Extrapolated, there is meaningful
double-submission across the 214.

## The finding that changes the diagnosis

**Engagement is not zero.** In the 47 sampled:

- **"Application viewed" — 9** (Bactria, GEM, Forge52, Arete, Atlas, Unlok, Lionchase, Pike
  Partners PE, Sage Rhino, Meridian)
- **"Resume downloaded" — 2** (Caprae Capital, Portal)

That is roughly a **1-in-4 view rate.** Employers are opening the application and two pulled the
resume down. **He is not invisible — he is being looked at and passed on.**

That reframes everything. This is not a visibility problem (fixed by more volume, better SEO
keywords, more applications). It is an **eligibility and targeting problem** — he was applying,
as a freshman, to roles that required a degree, at firms that were often not real employers.
Cheaper to fix and it does not require sending 45 more applications.

## What this means for the resume rebuild in flight

The resume was probably never the binding constraint on these 214. A perfect resume does not
pass a "graduation date between Dec 2027 and June 2028" filter when you graduate in 2029. Finish
the master + 3 variants — it is needed for the Tier 1 board in `linkedin-saved-triage.md`, which
is correctly targeted — but do not conclude the old resume caused 214→0. Targeting did.

Corollary already on the board: hunter's 08-31 pass caught the same class of error in reverse —
Amex scored 66 for 23 days on the word "Sophomore," which is not in the real title; real
eligibility is class of 2028. **Eligibility fields are where this pipeline keeps losing.**

## Recommended next moves

1. **Do not reconcile the counters to each other.** Note the 214 as pre-lane manual history in
   hunter's state and move on.
2. **Add an eligibility gate to hunter's scoring** that hard-fails any posting whose stated
   graduation window excludes 2029, before the role ever gets a packet. This is the single
   highest-leverage change and it is deterministic — no model needed.
3. **Blocklist the sources that produced the junk**: Wall Street Oasis aggregator posts, the
   three staffing agencies, and any listing whose title is a run-on sentence.
4. **De-dupe before submit** — check the applied set for the company + title first.
5. Answer the "Did you hear back? Yes/No" prompts on the ~9 recent ones so LinkedIn's own signal
   becomes usable instead of empty.
