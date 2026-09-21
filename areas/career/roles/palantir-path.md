---
employer: Palantir Technologies
role: Palantir Path
lane: ai
status: killed
term: "reported Aug–Oct 2026 window — NOT confirmed first-party"
class_years: "UNCONFIRMED — aggregators report sophomore eligibility; NOT retrieved first-party"
eligible: no
location: "reported New York, NY / Washington, DC — not confirmed"
opens: ""
closes: ""
date_confidence: estimated
score: 0
score_note: "KILLED 2026-08-31 - the program does not exist. Regex-checked the fully rendered DOM across all three of Palantir's student program tabs: zero matches for \"Path\". Same failure class as citadel-launch. Palantir's real internship is class-of-2028-only AND final-internship-only, so class of 2029 is barred twice over."
apply_url: ""
source_urls: []
lead_urls:
  - https://www.palantir.com/careers/students/
crm_link: ""
packet: none
cv_variant: "AI FOUNDER"
sourced: 2026-08-11
applied: ""
revisit: ""
---

# Palantir Technologies — Palantir Path (and Palantir Accelerate)

> ## ⚠ UNVERIFIED — and it carries a DROP-DEAD DATE of 2026-09-15.
>
> **`source_urls` is empty by design. This cannot enter the apply queue.**
>
> **The drop-dead date is new, and it exists because of what happened this week.** OpenAI
> Campus Leads sat at `unverified` for four passes behind a 60-second browser check that was
> escalated more loudly each time and never answered — then expired. **Repeating a banner is
> not a process.** So this item gets one consolidated escalation and a date: **if it is not
> verified by 2026-09-15, it is written off for this cycle and moved to `watch` with a 2027
> revisit, without further escalation.**

## What is reported, and from where

Both `palantir.com/careers/students/path/` and the Accelerate equivalent are **fully JS-gated** —
raw HTML returns only a sitemap stub to every fetch method tried. This is the "page is
client-rendered" case, not the "no page exists" case, so per this board's standing rule it is
**not evidence of absence** and Palantir Path is **not killed**.

**Aggregator-reported only, and treated as false until retrieved:**
- **Palantir Path** — reported open to **sophomores**
- **Palantir Accelerate** — reported open to **sophomores and juniors**
- Reported locations New York, NY and Washington, DC
- Reported application window **August – October 2026** — i.e. **open right now**

**None of it is recorded as fact.** The score field is deliberately `0` and `score_note` says
why: American Express carried a "provisional 66" for four passes, and a provisional score on an
unverified role is a number that starts getting quoted as though it were real.

## Why this is worth one check

If the reported eligibility holds, this is a **sophomore-eligible, NYC-based programme at
Palantir with a window that is open today** — and the `ai` lane's own sweep this pass found
exactly **one** other live posting, which requires taking a year out of school. That makes this
the highest-expected-value unresolved thread on the board.

**Note the distinction from the sibling programme already boarded:** *"Year at Palantir"*
(see `palantir-year-swe-intern.md`) is a **year-long, leave-of-absence** commitment. Path and
Accelerate are reported to be short programmes, which is a completely different proposition
against a full sophomore courseload. **Do not conflate them.**

## What CANNOT be done, and why

**A headless browser must not be driven at Palantir's careers site.** That is barred by this
board's hard rules and by `CLAUDE.md` §6 — no portal automation, no account creation, no
headless browser against a careers surface. The fact that playwright MCP exists and would be
convenient here is precisely when the rule matters, and it is the same call held on American
Express on 08-09.

**This requires Kenneth's own browser. There is no agent-reachable path.**

## Referral path

**None in CRM.** 85 files grepped for "Palantir" — zero matches.

## Log
- 2026-08-31 - **KILLED. THE PROGRAM DOES NOT EXIST.** Palantir's student page was rendered
  first-party and the DOM regex-checked across **all three** program tabs: **zero matches for
  "Path."** `palantir.com/careers/students/` also **301s to
  `palantir.com/careers/students-and-early-talent`**.
  > **A retrieval trap worth carrying forward:** the page is a **tabbed SPA, and only two of
  > the three programs exist in the DOM before a click.** A fetch that "succeeds" here still
  > under-reports. Success is not the same as completeness.
  The three real programs, verbatim: **New Grads + Early Talent** - *"graduate from their
  program in Fall 2026 and Spring 2027"*; **Internships** - *"This must be your final
  internship before graduation. Palantir internships are open to students who will graduate
  with a Bachelor's or Master's degree in 2028."*; **Meritocracy Fellowship** - *"open to
  exceptional graduating high school seniors."*
  **Class of 2029 is barred from all three, by graduation year and by the final-internship
  rule independently. Killed with reason recorded.**

- 2026-08-11 — **Surfaced by the `ai`-lane literal-word sweep and held at `unverified` per the
  gate.** `palantir.com/careers/students/path/` returns a **sitemap stub only** — fully
  client-rendered, no body content to any fetcher. `source_urls` left **empty**; the students
  landing page recorded in `lead_urls`. **Deliberately NOT scored** — see `score_note`; the
  Amex precedent shows a provisional number on an unverified role hardens into a fact over
  successive passes. Reported (aggregator-only, not believed) sophomore eligibility for Path,
  sophomore+junior for Accelerate, NYC/DC, and an **August–October 2026 window that would be
  open now.** **Escalated as ONE consolidated browser check with a DROP-DEAD DATE of
  2026-09-15** — a direct process fix carried out of the OpenAI Campus Leads post-mortem written
  the same day, where four escalating banners across four passes produced no answer and the role
  expired unverified. **If unverified by 09-15 this moves to `watch` with a 2027 revisit and
  hunter stops raising it.** Headless browser explicitly **not** used and will not be — barred by
  `CLAUDE.md` §6 and by this board's hard rules, same call as American Express. No CRM path.
- 2026-08-12 — **One fetch attempted at `palantir.com/careers/students/`. Returned the same
  JS-gated sitemap stub with no program content. Restated ONCE, with the number, and not
  escalated.** **DROP-DEAD 2026-09-15 — 34 DAYS REMAINING.** Status stays `unverified`,
  `source_urls` stays empty, **score stays deliberately absent** (the Amex "provisional 66"
  lesson). No headless browser driven. Nothing further will be said about this role until the
  drop-dead date, then it moves to `watch` with a 2027 revisit and hunter drops it.
  **Note the asymmetry worth remembering: Palantir's Lever-hosted "Year at Palantir" requisition
  rendered in full on 08-11 while `palantir.com/careers/students/` has never rendered once.**
  The ATS is reachable and the marketing site is not — the same split that solved Morgan Stanley
  on 08-05. **If Path or Accelerate is ever posted as a Lever requisition it becomes verifiable
  immediately**, so a Lever-board sweep is the cheaper route than retrying the careers page.

- 2026-08-17 - Browser check attempted **once** and failed again: `palantir.com/careers/students/`
  returned no body content (client-render wall, same as every prior attempt). The 08-12 method
  note - "when the marketing site never renders but the ATS does, sweep the ATS" - was tried and
  **is now exhausted as a route**: the Lever requisition 403s and the Lever public API returns a
  truncated alphabetical slice with no Path/Accelerate requisition visible. That truncation is a
  fetch artifact and is **not** first-party evidence either way.
  **Still `unverified`, still NO score, still not promotable. DROP-DEAD 2026-09-15 - 29 DAYS.**
  Restated once with a number and not escalated. **No headless browser was driven at this site.**
  This now needs Kenneth's own browser; there is no remaining agent-side route.
- 2026-08-24 - Re-attempted first-party at `palantir.com/careers/students/`. **The page returned a sitemap shell with no programme content - a client-render wall, not a negative.** Per the standing board rule this is a fetch artifact and the role is **HELD at `unverified`, not demoted.** **No headless browser was driven at the site.** The Lever ATS workaround remains exhausted from 08-17 (the requisition 403s and the public API returns a truncated alphabetical slice). **DROP-DEAD 2026-09-15 - 22 DAYS.** There is no agent-side route left; this needs Kenneth's browser or it dies unverified.
