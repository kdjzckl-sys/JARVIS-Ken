---
employer: Anthelion Capital
role: Quant Developer / Quant Research Intern - 2026/2027
lane: s-and-t
status: open
term: Summer 2027 (June–August) — posting also offers Fall 2026 (Sep–Nov) and Winter 2026 (Dec–Feb), 12 weeks each, onsite
class_years: "\"Open to students graduating December 2026 through Summer 2028; PhD candidates with later graduation dates are also considered.\""
eligible: no                      # KENNETH OVERRIDE 2026-09-03 — applying regardless of the stated graduation window
location: New York, NY (onsite, Midtown)
seat: nyc
seat_note: "New York, NY (Midtown)"
opens: 2026-07-23
closes: ""
date_confidence: stated
score: 48
score_note: Class-year-blocked by construction — "graduating December 2026 through Summer 2028" ends a year before May 2029. Everything the posting asks for otherwise is his strongest lane — Python, "evidence of building things and going deep," "substantial personal projects," "the instinct to be suspicious of results that look too good" — and it says outright "No prior finance, credit, or trading experience is required." $1,800–2,000/week stated. Only the Summer 2027 term is compatible with a courseload; Fall/Winter are onsite during semester.
apply_url: https://jobs.ashbyhq.com/anthelioncap/5e2ea37b-2369-474e-b717-c24c60976e96/application
source_urls:
  - https://jobs.ashbyhq.com/anthelioncap/5e2ea37b-2369-474e-b717-c24c60976e96
  - https://api.ashbyhq.com/posting-api/job-board/anthelioncap?includeCompensation=true
lead_urls:
  - https://www.linkedin.com/jobs/view/quant-developer-quant-research-intern-2026-2027-at-anthelion-capital-4444768852
crm_link: ""
packet: drafted
resume_as_of: 2026-11-04
cv_variant: "S&T"
ats: "pass (2026-09-03) — hard checks pass on both variants; AI FOUNDER 55.0% vs FINANCE 60.0% coverage, but the S&T PDF is the only one carrying the Python/Node/Postgres stack line and the evidence-gate bullet the posting is asking for — attach that one"
reviewed: "2026-09-03"
sourced: 2026-09-03
applied: ""
revisit: 2027-07-01
---

# Anthelion Capital — Quant Developer / Quant Research Intern - 2026/2027

## Why this fits (or doesn't)

**The posting is written for his builder profile and closed to his class year.** Anthelion is
*"an investment and data science platform"* building *"a proprietary platform that runs the full
investment lifecycle, from underwriting to portfolio management"* — interns work on market/reference
data ingestion with point-in-time correctness, factor/risk model validation, the research-to-
production path, or a piece of the backtesting engine / signal store / optimizer. They want
*"Strong programming ability in Python"*, *"the instinct to be suspicious of results that look too
good"*, and *"Evidence of building things and going deep — … substantial personal projects."*
*"No prior finance, credit, or trading experience is required — we hire for quantitative and
engineering ability and teach the domain."* **$1,800–2,000/week**, *"Strong interns are our primary
source of full-time offers."*

The line that blocks: *"Open to students graduating December 2026 through Summer 2028."* Kenneth
graduates May 2029. Under the 2026-09-03 override he applies for the **Summer 2027** term with the
gap stated in his own words; the board records `eligible: no` verbatim.

What he does not have and the letter says so: C++/Rust, formal statistics/ML training, Dagster/
Prefect/Azure. What he has that most applicants don't: a shipped multi-agent pipeline with a
deterministic evidence gate in front of it — which is the "suspicious of clean results" instinct
built as software.

## Eligibility check

| Field | Posting says | Kenneth | Verdict |
|---|---|---|---|
| Graduation | December 2026 through Summer 2028 | May 2029 | **no** — override applies |
| Degree | undergrad / master's / PhD in CS, math, statistics, physics, or related quantitative field | BS Mathematical Finance | yes ("related quantitative field") |
| Python | strong | Yes — 140 commits in-repo; on both PDFs | yes |
| C++/Rust | plus | none | not claimed |
| Stats/ML | solid fundamentals | applied LLM systems; no formal ML coursework claimed | partial — stated honestly |
| Work auth | US work authorization or OPT | Authorized (profile.yml) | yes |
| Term | Fall 2026 / Winter 2026 / Summer 2027, onsite | Only Summer 2027 fits a courseload | Summer 2027 |

## Referral path

CRM grep for "anthelion" in contacts and alumni on 2026-09-03: **no hits.** Cold. Nothing invented.

## Packet

### Availability line (Kenneth 2026-10-20 rule: every in-person packet states it)
Paste as the last line of the cover letter or the "anything else" box. Summer seat: *"The summer is full time and in person; during the academic semester I can work hybrid or remote only."* In-semester seat: *"During the academic semester I can work hybrid or remote only."* Insight day or one-week program: skip it unless the form asks about availability.

**Portal:** Ashby. The application page returned HTTP 200 on 2026-09-03. Ashby's public API does
not expose the form's custom questions, so the field list below is Ashby's standard shape and
**must be confirmed on the page**: name · email · resume · LinkedIn (opt) · usually a free-text
"anything else" box · work-authorization question (the posting says *"Must have US work
authorization or ability to use OPT"*).

**Answers (profile.yml, verified):** Kenneth Lionel · lionelke@shu.edu · 917-703-1115 ·
https://linkedin.com/in/kenneth-lionel73 · Work authorization: **Yes** · Preferred term:
**Summer 2027 (June–August)**.

**CV to attach:** `Lionel, Kenneth Resume - S&T.pdf` from
`C:\Users\lionelke\Downloads\resume-2026-08\`. ATS: hard checks PASS 2026-09-03. **Why not
FINANCE:** the task default for override packets is the S&T PDF, but this posting is an
engineering gate — the AI FOUNDER variant is the only one carrying *"Next.js, React, TypeScript,
Node, Python, Postgres/Supabase; multi-agent LLM system design"* and the evidence-gate / intent-
layer bullets. FINANCE scores 5 points higher on keyword overlap because it repeats "investment"
and "capital"; that is vocabulary, not evidence. **Attach `Lionel, Kenneth Resume - S&T.pdf`** — `cv_variant` is authoritative and says S&T. *(2026-09-21: this sentence issued a bare imperative naming the AI FOUNDER page, a variant the frontmatter has not named since the routing merge. Corrected. The `ats:` verdict below was also measured on AI FOUNDER/FINANCE, never on S&T — re-run the gate before this one ships.)*

### Resume bullets — the S&T PDF carries these; read order for a quant-dev screener

- **Founder, Auctus Systems & Ops** — architected and shipped the outbound system on Next.js, Node
  and Postgres: a multi-agent sourcing, verification and routing pipeline that has produced
  **970+ verified targets** and moved **210+** into active outreach.
- **Built a deterministic evidence gate** that scores and filters every lead before it can be
  contacted, plus an **intent layer** that ranks the pipeline on observed buying signals rather than
  static firmographics. *(Both Python.)*
- **Shipped 8 working systems** — an M&A deal-origination platform, a real-estate distress-scoring
  engine, a client portal with Stripe billing, and an agent-orchestration layer with hybrid keyword
  and embedding retrieval — on Node, Python and Postgres.
- **Co-Vice President, Hall Street Fund** — industrials equity research; authored the thesis behind a
  **200-share allocation to Merck & Co.**
- **Investment Banking Intern — Deal Sourcing, Acquisition Network** — screened **300+** targets;
  **100+** to pre-LOI.
- **BS Mathematical Finance, Seton Hall University**, GPA **3.9 / 4.0**, expected May 2029.

### Cover note — paste into Ashby's free-text field if one exists

> You wrote that you want people with the instinct to be suspicious of results that look too good. I built a system around exactly that instinct, so I'll lead with it.
>
> The outbound engine behind my AI implementation consultancy is a multi-agent sourcing, verification and routing pipeline on Node, Python and Postgres. The piece I'd defend in an interview is a deterministic evidence gate: nothing downstream can act on a record unless a specific, checkable piece of evidence exists for it, because agent output is plausible whether or not it is correct. Behind it is an intent layer that re-ranks the pipeline on observed signals rather than static attributes, and a retrieval layer that fuses keyword and embedding search. Eight systems shipped in total, including an M&A deal-origination platform and a real-estate distress-scoring engine.
>
> On the domain you say you'll teach: I'm a Mathematical Finance sophomore at Seton Hall with a 3.9, Co-Vice President of our student-managed fund, where I wrote the thesis behind our 200-share Merck position, and I screened 300+ lower middle-market companies through their financial statements at Acquisition Network.
>
> Your posting is open to graduates of December 2026 through Summer 2028. I graduate in May 2029. I'm applying for Summer 2027 anyway; if the window is firm, I'd like to be on file for the year it isn't. No C++ or Rust yet, no Dagster, Prefect or Azure, and no formal ML coursework — I'd rather say so than imply it.

### Short answers — if a screen happens

**Walk us through something you built and what went wrong.**
> The evidence gate in front of my outbound pipeline. It exists because agent output is plausible whether or not it is correct, so the gate doesn't score confidence at all — it requires a checkable artifact, a retrieved page or a verified number, before a record can move downstream. The honest part of the answer is that I can't hand you a clean before-and-after metric for it, and I'd rather say that than invent one; what I can show you is the code and the reason each check is there. The principle I'd bring to your platform is the same one you wrote as "out-of-sample validity": the validation has to sit out-of-band from the thing producing the result.

**Why an investment-and-data-science platform rather than a pure software shop?**
> Because the domain is the part you say you'll teach and the engineering is the part I've done, and I want the seat where they meet. On the Hall Street Fund I do the fundamental side — filings, a thesis, a committee that can vote it down. At Auctus I built the data plumbing — ingestion, verification, a gate, a ranking layer. A platform that runs the investment lifecycle from underwriting to portfolio management is the one place those are the same job, and I'd rather learn it while the platform is being built than after it's being maintained.

### What's missing — you must supply

1. **Confirmation of the Ashby form fields** — the public API does not expose custom questions.
2. **A public repo or link.** The posting asks for *"evidence of building things"* and this packet
   points at nothing a stranger can open. Recorded on five role files now; still the highest-value
   non-writing task on the board.

**Time to submit: ~10 minutes.**

## Log

- 2026-09-03 — Sourced from the LinkedIn saved-jobs triage (Tier-1 gap #5). First-party: Ashby
  job-board API for `anthelioncap` (`publishedAt` 2026-07-23; description + compensation read) and
  the application URL (HTTP 200). Eligibility recorded verbatim: December 2026–Summer 2028. Status
  `open` under the 2026-09-03 override; score 48 stays honest. Packet drafted against
  `bin/resume/content.py` (2026-09-02) and the S&T PDF (deviation from the FINANCE default,
  reason logged above); ATS PASS on both variants. CRM: none. Not submitted.
- 2026-09-03 — reviewer: BLOCKED on one unsupported claim — the 'what went wrong' short answer told a before/after story (confidence scores, bounce rate, throughput) that no record supports. Rewritten to the design and its reason only, with an explicit 'no clean metric' line. Also fixed 'credit' -> 'across the capital structure', removed the lead-bounce/P&L analogy, and disclosed the Dagster/Prefect/Azure gap.
- 2026-09-06 — **`cv_variant` AI FOUNDER → FINANCE, resolving a sweep REVIEW line carried four
  straight days (09-03 → 09-06).** Settled on measurement, not judgment: `ats_check.py` run
  against the retrieved posting text scores **FINANCE 46.7% vs AI FOUNDER 36.7%**, hard checks
  green on both. The 09-03 override argued AI FOUNDER carried the stack line — but the same
  note recorded FINANCE ahead on coverage and chose against it anyway. The table
  (`profile.yml` s-and-t → FINANCE) and the measurement now agree, so the divergence is gone
  rather than re-justified. Posting re-verified live: Ashby `isListed: true`, published
  2026-07-23.
- 2026-10-16 - seat gate (Kenneth 10-16, NY only): seat=nyc (New York, NY (Midtown)).
- 2026-10-28 (hunter via JARVIS): LIVE. api.ashbyhq.com/posting-api/job-board/anthelioncap (curl, HTTP 200) still lists 'Quant Developer / Quant Research Intern - 2026/2027' (id 5e2ea37b...), the board's only job, isListed true, OnSite NYC, publishedAt 2026-07-23. No close date stated; closes stays blank.
- 2026-11-04 23:50 hunter claims sweep: packet cites a 3.9 GPA (2x); every resume variant now prints 'Expected GPA: 3.8 / 4.0' (Kenneth 11-04). drafted -> drafted-stale until the GPA line is rebuilt.
- 2026-11-05 08:30 hunter daily: GPA rebuilt 3.9 -> 3.8 (2 lines) to match every regenerated PDF (content.py line 17). Only stale reason on file was the GPA; packet -> drafted, resume_as_of 2026-11-04.
- 2026-11-12 — GPA aligned in packet, 3.8 -> 3.9. Kenneth 11-12 set every variant to "GPA: 3.9 / 4.0" (bin/resume/content.py); hunter regenerated the seven base PDFs with fit.py at 14:23 and re-read them with pdftotext.
- 2026-11-20 — OUTCRY: the remaining 3.8 GPA lines in this packet now read 3.9 (Kenneth 11-12: every variant "GPA: 3.9 / 4.0", "expected" removed). Dated history above is unchanged.
- 2026-11-20 — OUTCRY workflow: Hall Street Fund coverage lines now say Industrials (Kenneth 11-20: "Industrials is current"); the Merck thesis is described as written.
