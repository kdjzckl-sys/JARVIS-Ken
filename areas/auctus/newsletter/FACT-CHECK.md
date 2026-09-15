# The Bottleneck — source audit

**Run 2026-08-27, against primary sources.** Every load-bearing figure in Issues
01–10 traced to the document it came from, not to the coverage of it. Where a
primary PDF existed it was downloaded and read.

**Verdict: 3 issues clear, 5 corrected, 2 rebuilt from scratch.**

> **Resolved 2026-08-27.** Both P0 failures were rebuilt the same day and their
> holds cleared. Issue 02 is now **The 179**, built on NAR's own numbered task list
> counted directly from the PDF. Issue 08 is now **The 12%**, built on the correct
> denominator and the current July 2026 reading. The P0 sections below are kept as
> the record of what failed and why — do not read them as open items.

| Issue | Verdict |
|---|---|
| 01 The 46% | **EDIT** — one fabricated-by-mutation stat, one misattribution, weak proof section |
| 02 The 179 | **REBUILT** — was "The 45 Hours"; headline number had no primary source |
| 03 The Filing Clock | CLEAR, pending two link checks |
| 04 The FARE Act Year | **EDIT** — figures approximately right, one wrong to the dollar, one unconfirmed |
| 05 Shadow AI | **EDIT** — core stat verifies; the buy-vs-build figure is wrong |
| 06 Nineteen Days | **CLEAR** — verified against the court record, status current |
| 07 The $275 Million | **CLEAR** — every figure verified against the FBI's own PDF |
| 08 The 12% | **REBUILT** — was "The 13%"; central arithmetic misread NAR's denominator |
| 09 The 71% | CLEAR, single-source |
| 10 The 5% | **EDIT** — the report explicitly disclaims the causal claim this issue makes |

---

## P0 — the two that cannot send

### Issue 02: "45 hours, 30 of them paperwork" has no source

**Claimed:** "NAR puts a residential transaction at 45 hours of work — 30 of them
paperwork alone. The average file runs past 180 individual tasks."

**Found:**

- NAR's actual published artifact is *"179 Ways Agents Who Are REALTORS® Are Worth
  Every Penny"* — **179 tasks, not "180+"** — and that page **contains no hours
  figure at all**. Checked directly.
- The figure circulating in the industry is **40 working hours, 30 of them
  administrative** — not 45/30. It appears only in transaction-coordinator vendor
  blogs, always as "per NAR", never with a citation.
- A search restricted to `nar.realtor` returns **no NAR publication of any
  per-transaction hours figure.**

**Why this is fatal rather than a correction.** The entire issue is the
multiplication: 9 sides × 45 hours = 405 hours. Subject line, LinkedIn hook, and
the self-test are all that number. It is wrong (should be 40 if anything), the
task count is wrong (179), and the source it is attributed to does not publish it.
A broker who checks — and this list is explicitly aimed at people who check — finds
nothing at NAR and a vendor blog saying 40.

This is the exact failure the proof posture exists to prevent, in the issue that
sends second.

**Options, in order of my preference:**

1. **Rebuild the issue on the sourced half.** "Nine sides, down from ten" is real
   (2026 Member Profile). The transaction-coordinator pricing is real and cited.
   The argument "sides fall, admin per file doesn't" survives without a fabricated
   hours figure — run it on *files* and *TC cost per file*, which are both sourced.
2. **Drop Issue 02 and promote 03–10.** The run becomes nine issues. Costs nothing
   but a week.
3. Cite it honestly as an industry rule-of-thumb with no primary source. **I'd
   advise against this** — it puts an unverifiable number in the issue that follows
   the one promising every number is verifiable.

### Issue 08: the appraisal figure is a share of delayed contracts, not of all contracts

**Claimed:** "Around 13% of contracts settle late. NAR breaks out one cause —
appraisal issues, roughly 7% — which leaves about half the delays with no published
cause at all."

**Found, from the December 2025 RCI PDF, read directly.** NAR's own table row:

> **"Percent of contracts with a delayed settlement that had appraisal issues — 6%"**

The denominator is **contracts that were already delayed**. NAR's prose is sloppy
("6% of contracts were delayed due to appraisal issues"), but the table label is
unambiguous, and the table is what a reader will check.

**So the arithmetic in the issue is wrong twice.** Appraisals do not explain 7 of
13 points. They explain about **6% of the delays**. The unexplained share is not
"about half" — it is roughly **94%**.

Also wrong: the issue says 13% delayed with "12% one year earlier." Primary says
**14% (Dec 2025), 15% one month earlier, 16% one year earlier** — the trend is
*down*, not flat, and 12% appears nowhere. The 13%/7%/12% figures came from a
search summary of an unverified June 2026 reading.

**The good news: the correct reading makes the thesis stronger.** "One file in
eight settles late and NAR can only account for 6% of it" is a better sentence than
the one currently in the issue. The issue needs its numbers and its central
paragraph rewritten, not its argument.

**Correct figures to rebuild on** (NAR RCI, December 2025 — sent to a random sample
of 50,000 REALTORS® plus 4,335 prior respondents; 1,434 responses, fielded
1–15 January 2026, 669 with a client in the last month):

| Measure | Dec '25 | Nov '25 | Dec '24 |
|---|---|---|---|
| Contracts terminated (last 3 mo) | 5% | 6% | 5% |
| Contracts with delayed settlement | **14%** | 15% | 16% |
| Of delayed contracts, appraisal issues | **6%** | 5% | 5% |
| Median days to close | 30 | 30 | 30 |

**Re-pull the current month before sending** — this is a monthly series.

---

## P1 — fabrications and misattributions to fix

### Issue 01: the "68%" claim exists in neither source

**Claimed:** "usage is not shallow: 68% of agents report using AI daily or several
times a week."

**Found — three different 68%s, and the issue's version is none of them:**

- **NAR 2025 Technology Survey:** 68% = the share who have tried AI *at all*
  (100 − the 32% who "have not actively tried AI for my business").
- **RPR, Feb 2026:** 68% = the share who **save at least one hour per week** using
  AI.
- **The issue's claim** — 68% using it daily or several times weekly — **appears in
  neither.**

**The real frequency distribution** (NAR, read from the PDF): Daily **20%**, Weekly
**22%**, A few times a month **27%**, Have not actively tried **32%**.

So daily-or-weekly is **42%**, and a third of agents have never tried it. The
sentence is load-bearing — it is the evidence for "this is not a training gap" — and
it needs rewriting to 42%, which still supports the point.

**Verified correct in Issue 01** (NAR 2025 Technology Survey, primary PDF): 46%
neutral/no noticeable impact, 33% moderately positive, 17% significantly positive,
2% moderately negative, 2% significant negative. Methodology: July 2025, random
sample of **49,233** active REALTORS®, **1,241** usable responses, 2.5% response
rate, margin of error ±2.78%. All exactly as stated. ✓

**Verified correct** (RPR, released 2026-02-12, n=225 NAR members): 82% currently
use AI; 92% use or plan to; concerns — accuracy **63%**, compliance/legal **49%**,
market-data misinterpretation **47%**, learning curve 30%, Fair Housing **28%**. ✓

### Issue 01: the 97% / 2% / use-case figures are Delta Media Group, not RPR

The issue attributes them to "RPR via HousingWire." They are from the **2026 Delta
Real Estate AI & Leadership Survey** (Delta Media Group, released 2026-01-29):
97% of leaders say their agents use AI (80% in 2024), 4% have yet to adopt, 2% have
no plans, listing descriptions **82%** (up from 58% in 2024), marketing content
**74%**.

Two things follow:

1. **Fix the attribution.** Naming the wrong survey in a list whose promise is
   traceability is worse than not citing it.
2. **State the sample.** It is **~100 brokerage leaders**, self-selected, run by a
   real-estate software vendor. That is a far weaker instrument than NAR's 49,233,
   and the issue currently presents both with equal weight.

**Also note the collision.** RPR's *overall adoption* is 82% and Delta's
*listing-description use* is also 82%. The issue puts both on the page without
distinguishing them, which reads as circular.

**Unverified:** "social media planning 49%" and "chatbots ~47%." The 47% has thin
secondary support; the 49% I could not source at all — and note that RPR's
*concern* percentages are 49% and 47%. **Do not publish these two rows** until
someone finds them in a named survey.

### Issues 01 / 05 / 10: the MIT methodology is overstated ~3×

**Claimed in all three:** "150 executive interviews, 350 employee surveys, 300
public deployments."

**The report says** (primary PDF, page 1): "a systematic review of over 300
publicly disclosed AI initiatives, structured interviews with representatives from
**52 organizations**, and survey responses from **153 senior leaders** collected
across four major industry conferences." Research period January–June 2025.

52 and 153 — not 150 and 350. The inflated version makes the study sound three
times more robust than it is, and it is repeated in three issues and in
`areas/learning/re-ai/`. Fix everywhere.

### Issue 05: the buy-vs-build figure is 66%, and "two to three times" is wrong

**Claimed:** "purchased from a vendor with a real implementation partnership
succeeded about **67%** of the time — roughly **two to three times** the rate of
internally built tools."

**The report's exhibit:** Strategic Partnerships (Buy) **66%**, Internal
Development (Build) **33%**. Its takeaway sentence: "Strategic partnerships are
**twice** as likely to succeed as internal builds."

66, not 67. Exactly twice, not two-to-three times. Both are small; both are the
kind of thing this list cannot afford to get wrong.

**Verified correct in Issue 05** (primary): "only 40% of companies say they
purchased an official LLM subscription, workers from over 90% of the companies we
surveyed reported regular use of personal AI tools for work tasks." The shadow-AI
core of the issue is sound. ✓

### Issue 10: the report explicitly disclaims the causal claim the issue makes

Issue 10's spine is that the surviving 5% "did three things," presented as the
cause: *"None of them is a technology decision... That is the whole difference
between the 5% and the 95%."*

The report says, verbatim, under the very exhibit that produces the buy-vs-build
number:

> **"The correlation between external partnerships and success does not necessarily
> prove causation."** Organizations choosing external partnerships "may have
> different risk tolerance, procurement sophistication, or internal technical
> capacity than those building internally."

And: "These percentages reflect our interview sample of 52 organizations and may
not represent broader market patterns."

The issue must carry that caveat. It costs two sentences and it is the difference
between an argument and an overclaim — and Issue 09 already does exactly this well
("part of that gap is selection, not causation, and anyone who quotes it at you
without saying so is selling something"). Apply the same honesty here.

---

## P2 — standing weaknesses worth a decision

### The MIT report is not peer-reviewed and is actively contested

It anchors Issues 01, 05 and 10. It is an MIT Media Lab initiative's industry
report, explicitly preliminary, its dataset unpublished, and it has drawn
substantive public criticism — including that "no measurable P&L impact" is largely
an artifact of pilots lacking pre-deployment baselines, which is a different finding
from "the pilot failed."

I am not saying drop it. I am saying a reader who checks the 95% finds the
criticism, not confirmation — so the newsletter should reach that ground first.
One clause ("preliminary, not peer-reviewed, and disputed — here is what it
measured") converts the biggest exposure in the run into a credibility gain.

### Issue 01's proof section runs on vendor-sponsored research

The "control group is one industry over" section — the part that carries the whole
thesis — cites EliseAI, AppFolio and Buildium. **All three sell property-management
software with AI features.** Their surveys find that AI works.

In a newsletter whose stated differentiator is *"the competitor's newsletter is full
of unverifiable client wins; this one is full of numbers the reader can check"*,
building the proof on three vendors' own marketing research is the structural
weakness of the run.

Mitigations, cheapest first:

- **Name them as vendor research in the text.** One clause. Costs nothing, and this
  audience already discounts vendor stats — being the person who says so first is
  worth more than the stat.
- **Lead with Buildium.** It is much the strongest of the three: n=**3,200+**
  property-management professionals, fielded with NARPM. The 20%→58% jump ✓
  verifies.
- **Demote EliseAI.** n=280 executives, and it is the most directly interested
  party.

### The EliseAI figures are superseded

Issue 01 cites *State of AI in Multifamily 2025* (77% reduced opex, 85%
lead-to-lease). A **second annual report was published 2026-07-29** — n=350 US
multifamily decision-makers plus 500 residents — headlined **"85% See Reduced
Operating Expenses."**

The issue sends in September 2026 citing the 2025 edition while a 2026 edition with
different numbers is public. Update or drop.

### AppFolio measures expectations, not outcomes

31% vs 12% is *projected* portfolio growth — firms' own forecasts, n=1,617,
February 2026. The copy does say "project," which is correct and should stay. Do not
let it drift into "adopters grew 31%."

---

## Verified clean

**Issue 06 — Nineteen Days.** Rule effective 2026-03-01; *Flowers Title Companies
LLC v. Bessent* (E.D. Tex.) vacated it nationwide 2026-03-19; FinCEN appealed to the
Fifth Circuit 2026-05-11; **still vacated and pending as of August 2026**; FinCEN
issued updated FAQs after the vacatur confirming no filing requirement and no
liability. *Fidelity National Financial* (M.D. Fla., 02-19) and *Corley* (N.D. Tex.,
02-25) upheld it; the Puerto Rico case is paused. ATTOM Q1 2026 cash share 41.7%. ✓
Re-check the Fifth Circuit docket the morning it sends — a ruling rewrites the issue
and promotes the held-back penalty figures to the lede.

**Issue 07 — The $275 Million.** Every figure verified against the FBI's own PDF:
1,008,597 complaints; **$20.877B** total losses, +26% YoY; real estate **12,368**
complaints / **$275,110,419**; BEC **$3,046,598,558** across 24,768 complaints (#2
by loss, behind investment fraud at $8.65B); AI-related **$893,346,472** across
"more than 22,000 complaints."

The **86%** needed a rendered page to settle — the text layer was ambiguous and the
legend order suggested it might be cryptocurrency. It is not: the BEC pie is
orange-dominant and orange is **Wire Transfer/ACH**. Confirmed by the Investment
pie, blue-dominant at 72% = Cryptocurrency. ✓

One precision fix: the chart is "top reported transaction types" — the **most
frequently reported way money moved**, not a share of dollars. Change "86% of BEC
losses moved by wire" to "86% of reported BEC transactions."

Bonus figure, unused and strong: real estate complaint losses ran **$145.2M (2023)
→ $173.6M (2024) → $275.1M (2025)** — a 58% jump in one year.

**Issue 09 — The 71%.** Inman Intel Index, fielded 22 April–5 May 2026, n=435: 71%
prefer own tools, 10% brokerage, 19% equal; 33% vs 17% significant gains; 28%
overall (11% Dec 2024, 15% Aug 2025). Zylo 2026 SaaS Management Index, published
2026-01-29: 36% of licences unused, from 40M+ licences and $75B spend under
management plus 218 IT leaders. ✓

Single-sourced on Inman and not independently corroborated — acceptable, because the
issue already states the selection-effect caveat in the body. This is the model the
other issues should follow.

**Issue 03 — The Filing Clock.** Hoboken June 30 and New Brunswick April 1 both cite
primary municipal sources. New Jersey has **564 municipalities** ✓. The county counts
(Bergen 70, Essex 22, Morris 39) are stable public facts but were not confirmed
against a primary this run — verify against the [NJ State Library list](https://www.njstatelib.org/research_library/new_jersey_resources/highlights/municipalities_by_county/)
and add the link before sending.

**Issue 04 — The FARE Act Year.** Mostly holds, two problems. StreetEasy's own
figure for average upfront cost is **$12,951 → $7,537 (−41.8%)**; the issue says
**$12,942**, which is wrong to the dollar in a sentence whose whole job is being
checkable. (A third figure, $13,076, covers a different date range — make sure the
right one is being quoted.) The monthly lease-volume series (+10% Sept, +9% Oct,
**+22% Nov**) could not be re-confirmed this run — StreetEasy's blog returns 403 to
automated fetches; corroborating coverage says only "eight consecutive months of
annual gains, six of them double-digit." **Open the page by hand and confirm the
three monthly figures and the $5,454 saving before sending.**

---

## How to re-run this

Primary sources beat coverage, and several of these errors entered precisely by
trusting a search summary. Two practical notes for next time:

- **PDFs are readable.** `py -m pip install pypdf`, then extract text and grep. The
  NAR, FBI and MIT reports all gave up their real numbers this way, and three of the
  findings above are invisible in the coverage.
- **When a chart's text layer is ambiguous, render it.** The 86% question was only
  settled by screenshotting the page — pie-slice values extract in visual order, not
  legend order, so a text-layer reading can invert a claim.
- **Watch for colliding percentages.** This run had three different 68%s, two 49%s
  and two 82%s across four surveys. Every mutation found here came from a number
  travelling away from its label.


---

## Resolution — 2026-08-27

Both P0 issues were rebuilt rather than patched, because in each case the defect was
the spine of the issue rather than a figure inside it.

### Issue 02 → **The 179**

Rebuilt on **NAR's own numbered list**, downloaded and counted from the PDF rather
than described from a summary. Item 120 is the accepted offer; item 121 is depositing
the earnest money; item 179 is the last post-closing follow-up. **Items 121–179 is
fifty-nine tasks**, grouped under NAR's own headings (Contracts, Inspections, Home
Inspections, The Appraisal, Processing for Closing, Follow-Up After Closing).

Paired with the verified **2026 Member Profile** figure — nine sides, down from ten,
published 2026-06-25 — the original argument survives intact and is now checkable:
the task count per file is fixed while sides per agent fall.

The issue states the list's limitation in its own body: NAR's framing is what an
agent **may** do, a maximal list rather than a per-file average, and the PDF is dated
2023. Saying so before the reader finds it is what makes the rest credible — and the
self-test improved as a result. "Multiply your files by 45" asked the reader to trust
a number; "open the list and count items 121–179 against your own operation" hands
them the instrument.

### Issue 08 → **The 12%**

Rebuilt on the correct denominator and refreshed to the current reading — the **July
2026 RCI, published 2026-08-11** (75,000 sampled plus 3,612 prior respondents; 2,019
responses fielded 1–5 August 2026; 930 with a client; MoE 3%).

| Measure | Jul '26 | Jun '26 | Jul '25 |
|---|---|---|---|
| Contracts terminated (past 3 months) | 6% | 6% | 6% |
| Contracts with delayed settlement | **12%** | 13% | 13% |
| Of **delayed** contracts, appraisal issues | **6%** | 7% | 7% |
| Median days to close | 30 | 30 | 30 |

**The denominator finding was confirmed across two editions** — December 2025 and
July 2026 carry the identical table label, so it is the series convention and not a
one-month artifact. The issue now makes that misreading its hook rather than its
error: appraisals explain six delays in every hundred, and NAR publishes no cause for
the other ninety-four.

That is a materially stronger argument than the original, which is the usual outcome
when a number gets corrected rather than defended.

### Retired

`the-45-hours` and `the-13-percent` are gone — files deleted, bodies deleted, pages
removed from the site tree, and Issue 10's recap table relinked. Both slugs now 404
locally. Nothing was ever published under them, so no redirects are needed.

---

## Follow-up: 2026-09-15 — Issue 03's open item closed

The 2026-08-27 pass left Issue 03 "CLEAR, pending two link checks" and flagged one
unverified claim: the county counts (Bergen 70, Essex 22, Morris 39) were "stable
public facts but were not confirmed against a primary this run."

**Now confirmed, on send day:**

- **Bergen 70** — [Bergen County municipal directory](https://www.bergencountynj.gov/our-community/municipalities), counted from the county's own list (the page lists all 70; it does not print a total).
- **Morris 39** — [Morris County, Cities and Towns](https://www.morriscountynj.gov/Residents/Community-Information/Cities-and-Towns).
- **Essex 22** — [NJ Department of Health, Essex County report](https://www.nj.gov/health/hcpnj/county-reports/essex-county.shtml), corroborated by the county municipal list.
- **564 statewide** — [NJ Division of Taxation county/municipality codes](https://www.nj.gov/treasury/taxation/pdf/lpt/cntycode.pdf), as already ✓ in the August pass.

All four links are now cited in the issue's Sources block.

**One consequence.** The body's table read "100+ separate rulebooks" while the
counts summed to exactly 131. An approximate total sitting directly beneath three
exact numbers invites the reader to check the arithmetic and find you rounded for
effect. Changed to **131**, and the LinkedIn post uses 131 as well.

## Follow-up: 2026-09-15 — a unit error in Issue 06's figure

Not caught by any previous pass because the fact-check reads the prose, not the
generated SVG.

`_hbars()` labelled every bar with `f"{pct}%"`, hard-coded. Issue 06 plots **days**
(19 in force, 30 to file), so the rendered chart carried "19%" and "30%" beside its
own correct "19 days" and "30 days" captions. A percent sign on a day count, in a
newsletter whose entire claim is that its numbers are checkable.

Fixed at the source: `_hbars()` now takes `fmt`, Issue 06 passes `"{} days"`, and
the duplicated manual labels are gone. Issue 06 sends 2026-10-06 and had not been
published, so this never reached a reader.

**Standing note for the next pass: fact-check the figures, not only the prose.**
The charts state numbers, and they are generated by code that can be wrong in ways
the body copy is not.
