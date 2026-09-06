---
agent: hunter
date: 2026-09-03
mode: packet
slug: tier1-gap-close
sourced: 7
packets: 7
reviewed: 7
submitted: 0
queue_live: 5
---

# Hunter — 2026-09-03 — Tier-1 gap close

`[packet mode]` — the seven LinkedIn saves the 09-01 triage flagged as **"NO — gap"** now each
have a role file, a first-party source, a scored eligibility line quoted verbatim, an ATS-checked
CV variant, a cold-reviewed packet, and a referral line. **Zero submitted. Zero queue slots taken.**

## The finding: the headline save is not his, and the two that are his were not the headline

The triage called Citi Markets S&T *"the single most on-target role on the board."* It is — and the
posting reads **"graduating in Fall 2027 or Spring 2028."** Class of 2028. Kenneth is May 2029.
His Citi door this cycle is Early Identification, which opens in November and already has a
79-scored file. An override application to the SA posting is a lottery ticket, and the packet says
so in its own first line.

The two that are genuinely open to him are the ones the triage listed third and fifth:

| | Eligibility, verbatim | Comp, stated | Score |
|---|---|---|---|
| **Verition** — 2027 Investment Internship (US) | *"Pursuing a Bachelor's degree, Master's degree, or PhD in finance, economics, applied mathematics …"* — no class-year line at all | $140,000–160,000 prorated | **82** |
| **Flow Traders** — Quantitative Trading Intern Summer 2027 | *"Class of 2028, preferred"* — preferred, not required | $150,000 prorated | **75** |

Both are New York, both are Greenhouse forms read field-by-field from the boards API, both have
no deadline. Verition is 17 short fields and no essay (~12 min). Flow Traders has a required
100–250-word essay that the employer says it **screens for AI use** — the packet gives a 248-word
spine and says, in bold, rewrite it by hand.

## All seven, one line each

| # | Employer · role | First-party source | Eligible (verbatim) | Score | Closes | Queue |
|---|---|---|---|---|---|---|
| 1 | **Citi** · Markets - Sales and Trading, Summer Analyst, NYC 2027 | jobs.citi.com + Workday cxs JSON (`canApply: true`) | **no** — *"graduating in Fall 2027 or Spring 2028"* | 46 | none (page's "Dec 31, 2025" close is an artifact) | override table |
| 2 | **Verition** · 2027 Investment Internship (US) | Greenhouse `veritiongroupllc` 5214825007 | **yes** — no class-year gate | **82** | none stated | promotion candidate #1 |
| 3 | **Tower Research** · Quantitative Trader/Researcher Intern - Summer 2027 | Greenhouse `towerresearchcapital` 8024128 | **yes** — *"Bachelor's, Master's, or PhD student"*; C++/Linux preferred | 68 | none stated | watch, packet drafted |
| 4 | **Flow Traders** · Quantitative Trading Intern Summer 2027 | Greenhouse `flowtraders` 8047166 | **yes** — *"Class of 2028, preferred"* | **75** | rolling until filled | promotion candidate #2 |
| 5 | **Anthelion Capital** · Quant Developer / Quant Research Intern - 2026/2027 | Ashby posting API `anthelioncap` | **no** — *"graduating December 2026 through Summer 2028"* | 48 | none stated | override table |
| 6 | **Verisk** · AI Intern \| 2027 Summer Internship Program | Oracle Recruiting REST, req 300000504538548 | **no** — *"Must be graduating in December 2027 or May/June 2028"* | 52 | **2026-10-02** (29 days) | override table, top |
| 7 | **Munich Re** · Summer Leadership Development Re/Insurance Internship - Underwriting | careers.munichre.com req 13954 | **no** — *"only open to students who are in their junior year"* | 28 | none stated | override table, last |

LinkedIn was the lead on all seven and the source on none. Every apply URL returned HTTP 200 on
2026-09-03. Three ATSs needed the API rather than the page (Greenhouse ×3 with `questions=true`,
Ashby, Oracle) — the form fields are in the role files because of that.

## The reviewer blocked two of seven — same defect as 08-31

Every packet went to a fresh-context reviewer that saw only the posting, the verified facts sheet,
the packet and the ATS output. Two were blocked on unsupported claims:

- **Anthelion** — the "tell us what went wrong" answer narrated a first version that *"trusted the
  agents' own confidence scores … bounce rate followed it down."* No record supports a before/after.
  Rewritten to the design and its reason, with an explicit *"I can't hand you a clean metric and
  I'd rather say that than invent one."*
- **Verisk** — opened with *"I sell AI implementation to operators for a living."* No client has
  ever signed. Rewritten to *"I founded … the business I'm building."*

Both are the trade the 08-31 pass named: a sharper false sentence swapped for a quieter true one.
It has now recurred across two passes and the fix is the same — write the quiet version first.

The other five cleared on facts and were tightened once each: Verition's letter never said
"Verition"; Tower's Linux gap was undisclosed next to the disclosed C++ gap; Citi hedged on Early
ID three times; Munich Re's "why insurance" admitted the interest was a month old; Flow Traders
pasted the same market-making sentence into the essay and a short answer.

## CV variants and ATS

FINANCE PDF: hard checks PASS against all seven postings; keyword coverage 15–50%, misses are
employer nouns. **AI FOUNDER attached for Verisk and Anthelion** instead of the FINANCE default —
both postings gate on the tech stack and the evidence-gate work, which only that variant names.
Reason logged in each file. Nothing was added to any resume to chase coverage.

## Referral paths

- **Citi** — `dirk-willer.md` (MD, macro strategy; `blocked_by: kenneth-confirmation`, medium).
  Recorded, **not handed to extro**: the queue is 23+ unsent and this is an override ticket; if a
  Willer touch happens it should be spent on Early ID.
- **Tower** — `phil-mackintosh.md` gave a Tower seminar; a guest, not a path.
- **Verition, Flow Traders, Anthelion, Verisk, Munich Re** — no hits in contacts or alumni.
  Munich Re's programme mailbox (Sarah Austin) handed to extro as a **name only**, no draft.

## Queue

Cap held at 5. None of the seven is both eligible and inside 45 days. Verisk (Oct 2) sits at the
top of the override-lane table with its letter finished in the role file. **Verition and Flow
Traders are the first two promotion candidates when DRF frees a slot on 09-17.**

## Open threads

1. **Verisk's stage two is a ZIP of AI project work.** Assemble it now — README per project,
   screenshots, redacted excerpts of `boutique-filter.py` and `score.py`. No client PII, no keys.
   This is the sixth role file to record the no-public-work gap.
2. **Flow Traders' real gate is mental math**, not writing. Hand to `belfort` if it converts.
3. **Verition asks for a high-school graduation date** — not in the repo.
4. **Citi override decision** — whether an SA application could shadow the Early ID application.
   Hunter cannot verify Citi's policy; Kenneth decides.
5. `bin/loops/lessons/hunter*.md` does not exist; `career-pipeline.md` les-00001..3 were applied.

## Files

- `areas/career/roles/citi-markets-sales-trading-summer-analyst-2027.md`
- `areas/career/roles/verition-investment-internship-2027.md`
- `areas/career/roles/tower-research-quant-trader-researcher-intern-s2027.md`
- `areas/career/roles/flow-traders-quantitative-trading-intern-s2027.md`
- `areas/career/roles/anthelion-capital-quant-dev-research-intern-2026-2027.md`
- `areas/career/roles/verisk-ai-intern-summer-2027.md`
- `areas/career/roles/munich-re-sldp-underwriting-intern-2027.md`
- `areas/career/linkedin-saved-triage.md` · `areas/career/apply-queue.md` · `areas/career/state.md` · `areas/career/hunter/state.md`
