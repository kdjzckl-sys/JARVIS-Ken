---
employer: "Schonfeld"
role: "2027 DMFI Intern"
lane: "s-and-t"
status: "open"
term: "Summer 2027, 10 weeks"
class_years: "stated: none. Eligibility text verbatim: 'Currently pursuing a highly quantitative disciplined degree.'"
eligible: "yes"
location: "New York, New York, United States (posting: 'in the New York office'; no remote or hybrid language)"
seat: "nyc"
seat_note: "Greenhouse 8324611 location 'New York, New York, United States'"
work_mode: "in-person"
opens: "2026-10-28"
closes: ""
date_confidence: "stated"
score: 80
score_note: "Eligibility 35/35: no class year, 'currently pursuing a highly quantitative disciplined degree' fits BS Math Finance. Edge 13/25: Python is his stack, but the ask is 'significant experience on data-driven projects (data manipulation, visualisation, statistical modelling)' plus linear algebra and numerical methods; average-to-good applicant, not top decile. Vector 18/20: discretionary macro and fixed-income RV, sitting next to a PM with live-trading exposure, is the closest buy-side seat to S&T on the board. Timing 7/10: no deadline stated, hedge-fund intern seats fill on a rolling basis. Logistics 7/10: NYC in-person summer, PATH-reachable; capped only because it is in person, not remote."
pay: "$50,000-$60,000 annual base, prorated to internship start and end date (stated first-party)"
apply_url: "https://job-boards.greenhouse.io/schonfeld/jobs/8324611"
source_urls:
  - https://boards-api.greenhouse.io/v1/boards/schonfeld/jobs/8324611
lead_urls: []
crm_link: "areas/network/contacts/dean-curnutt.md"
packet: "drafted"
cv_variant: "S&T"
ats: "pass (2026-11-21)"
reviewed: "2026-11-21"
sourced: "2026-11-21"
applied: ""
revisit: ""
program: "not-insight"
---

# Schonfeld — 2027 DMFI Intern

## Why this fits (or doesn't)
A 10-week summer seat on a small DMFI (Discretionary Macro and Fixed Income) team in New York:
"work directly alongside the Portfolio Manager and gain significant exposure to live trading,
macro analysis, and the end-to-end investment process." The work is building fixed-income
analytics, RV frameworks and backtesting/research tooling in Python. That's a markets seat that
pays for builder skills, which is the rare overlap between his compass and his edge. The cap is
depth: the posting wants statistics, linear algebra and numerical methods "you are comfortable
with", plus "genuine enthusiasm for financial markets, particularly fixed income and macro".
Packet claims must stay inside what content.py and the resume PDFs say.

## Eligibility check
The posting names no class year and no graduation window. The only bar is "Currently pursuing a
highly quantitative disciplined degree." BS Mathematical Finance, class of 2029, meets it as
written. Eligible: yes. Nothing inferred from the silence. Compare the sister posting
`schonfeld-systematic-coo-intern-2027.md`, which does carry a "≤ 1 year left" window. This one
does not.

Pay: "$50,000 and $60,000 which will be prorated based on internship start and end date." That
works out to roughly $24-29/hr on a 40-hour week, which clears the $20/hr floor.

## Referral path
Corrected 2026-11-21: nobody at Schonfeld is a CRM contact. `areas/network/contacts/dean-curnutt.md`
does **not** carry Colin Lancaster (Schonfeld) as a personal connection — re-reading that file's
own Notes shows Lancaster was named only as a fellow guest on the Alpha Exchange podcast directory
that Dean Curnutt hosts, "surfaced from the same directory listing and deliberately not entered."
Dean Curnutt himself is not at Schonfeld (Macro Risk Advisors LLC) and his own first touch (sent
2026-10-19, a LinkedIn connection + call ask) has no logged reply. **No actionable referral path
exists today.** Nothing handed to extro this pass — there is no real intro to draft.

## Packet
Score 80, status open: packet-eligible, built this run.

**Header.** Schonfeld — 2027 DMFI Intern. No close date stated (`application_deadline: null`,
re-confirmed 2026-11-21 via the Greenhouse API). Rolling, not urgent on the calendar, but a hedge
fund intern seat fills as good candidates apply — don't sit on it. Est. time to submit: ~12-15 min
(standard Greenhouse profile form, no essays, optional cover letter already written below).

**Where to apply.** Direct application page: https://job-boards.greenhouse.io/schonfeld/jobs/8324611
(this is the application itself, not a careers-homepage link).

**CV variant + ATS result.** Attach `Lionel, Kenneth Resume - S&T.pdf`
(`C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`). `cv_variant` is
computed, not hand-picked (`python bin/career/cv_route.py fix`, run 2026-11-21). ATS gate:
`bin/resume/ats_check.py` against the full posting text — **hard checks PASS** (text layer present,
5201 chars/1 page; name, email, phone, LinkedIn all read back from the text layer; contact block
and name read first; section order intact). Soft check: keyword coverage is low, 20% of the
posting's top 30 terms (`fixed income`, `macro`, `relative value`, `portfolio manager`, `dmfi` all
MISSING from the resume's literal text). This is a report, not an instruction — none of those
exact words appear in the S&T resume because its two strongest projects (the Fed reaction-function
model, the limit-order-book simulator) are genuinely adjacent to macro/fixed-income rather than
titled that way, and the resume is not hand-edited per application (`bin/resume/README.md`). The
bullets below carry the connection in prose instead of stuffing the resume with unsupported terms.

**Tailored resume bullets (reference — the attached PDF is not edited per application; these
re-angle what's already on it for this posting's language and for the cover letter's evidence
paragraphs).** Every fact below is in the S&T resume's text layer, verified by reading the PDF with
pypdf on 2026-11-21.

1. Built an ordered-logit model of the Federal Reserve's reaction function in dependency-free
   Python, fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings:
   84.6% directional accuracy against a 68.7% always-hold baseline. Benchmarked against the fed
   funds futures strip rather than a baseline it could beat, and published the loss: the market
   prices those moves 18.5 points better at equal false-alarm cost. *(Maps to "quantitative and statistical techniques" and
   "genuine enthusiasm for financial markets, particularly fixed income and macro" — this project
   is a macro-rates model, not an equities one.)*
2. Built a two-sided limit order book simulator in TypeScript (self-trade prevention,
   Hawkes-process arrivals, a NASDAQ-style closing auction), then calibrated it against 1.2 million
   real NASDAQ messages across three names instead of its own assumptions; the tape falsified 5
   parameters and 1 missing mechanism, and the corrected model passes 59 of 60 stylized-fact
   checks across six names. *(Maps to "research pipelines and production-quality tooling" and "a
   software engineering mindset... code quality, testing, and maintainability.")*
3. Founded Auctus Systems & Ops and shipped 8 working systems on Node and Postgres backends (deal
   origination, distress scoring, a client portal with Stripe billing), scoped from gap research
   across 10+ industries. *(Maps to the same software-engineering-mindset ask — sustained, not a
   one-off project.)*
4. Investment Banking Intern, Deal Sourcing at Acquisition Network: screened 300+ lower
   middle-market targets through CIMs, P&Ls and full financials, and advanced 100+ to the pre-LOI
   stage by synthesizing diligence findings against mandate criteria. *(Weakest fit of the four —
   it's credit/equity diligence rigor, not rates RV, and the posting never mentions M&A. Included
   because it's his only other quantitative-screening experience; don't lead with it.)*

**Cover letter.** The application carries an optional cover-letter upload (confirmed first-party,
2026-11-21 — no essay/short-answer questions exist on this posting, only the optional upload).
Built to `os/career/cover-letters/PLAYBOOK.md`: four paragraphs, ~310 words after the 2026-11-21
claims-review trims (under the 320 default cap), identity by sentence two, P3 passes the swap test (the small-DMFI-team-direct-PM structure is
this posting's own distinguishing language, not generic firm praise). `python bin/slop/score.py`:
0.0, clean, no tells. Reviewer pass below changed the opening (see Log). PDF not yet built —
run `python os/career/cover-letters/build_pdf.py schonfeld-dmfi-intern-2027` before attaching, then
look at the rendered preview per playbook §8.9.

> Dear Schonfeld Recruiting Team,
>
> In September I built an ordered-logit model of the Federal Reserve's reaction function and
> scored it walk-forward across 233 scheduled meetings: 84.6% directional accuracy against a
> 68.7% always-hold baseline. I'm Kenneth Lionel, a Mathematical Finance student at Seton Hall's
> Stillman School of Business, and the twist is the part that matters: I then benchmarked the
> model against the fed funds futures strip instead of a baseline it could beat, and published
> the loss — the market prices those moves 18.5 points better at equal false-alarm cost. That instinct, build the macro model and
> then go find the data that can break it, is what I'd bring to DMFI's research pipeline.
>
> The same discipline runs through a two-sided limit-order-book simulator I built in TypeScript,
> with Hawkes-process arrivals and a NASDAQ-style closing auction, then calibrated against 1.2
> million real NASDAQ messages across three names instead of my own assumptions. The tape
> falsified five parameters and one missing mechanism, and the corrected model passes 59 of 60
> stylized-fact checks across six names. Both projects taught me
> the same thing: a model only earns trust once you've gone looking for the data most likely to
> break it.
>
> What draws me to this seat specifically is the team structure: a small DMFI desk where an
> intern works directly alongside the Portfolio Manager and helps turn trading intuition into a
> repeatable quantitative model, rather than rotating through a large platform and maintaining
> pipes underneath a research team several layers removed from the trade. I'd rather spend ten
> weeks close enough to see how one PM reasons through a macro or relative-value call than spread
> that time across desks I'd never sit next to.
>
> I'd welcome the chance to talk about how DMFI turns trading intuition into a model that
> survives contact with new data. I'm reachable at lionelke@shu.edu or 917-703-1115. Thank you for your time.
>
> Sincerely,
> Kenneth Lionel

**Short-answer bank.** First-party confirmed 2026-11-21: this Greenhouse application has **no
essay or short-answer questions**, only standard profile fields. Pre-filled from
`areas/career/profile.yml` (verified 2026-08-28, not re-derived):

| Field | Answer |
|---|---|
| School | Seton Hall University |
| College | Stillman School of Business |
| Degree | Bachelor's Degree (Bachelor of Science) |
| Discipline/major | Mathematical Finance |
| Cumulative GPA | 3.9 / 4.0 |
| LinkedIn | linkedin.com/in/kenneth-lionel73 |
| Website | blank — no public portfolio/repo link exists (`profile.yml`: `ASK_KENNETH`) |
| "Will you graduate between January and Summer 2029?" | **Yes** — expected graduation **May 2029**, stated plainly, never shifted to "fit" a cycle |
| Legally authorized to work in the US? | **Yes** (`profile.yml`, confirmed by Kenneth 2026-08-28) |
| Require sponsorship now? | **No** |
| Require sponsorship in the future? | **No** |
| Education start/end dates on the form | End date: May 2029. **Start date: not in `profile.yml` — Kenneth to confirm his actual Seton Hall enrollment start date (Fall 2025 by inference, not verified; do not guess on the form).** |
| Demographic/EEO questions (gender, Hispanic/Latino, race) | Optional, `kenneth_only` — his call whether to answer |

**Availability line.** The posting states only "10 action-packed weeks" and that pay is "prorated
based on internship start and end date" — **no calendar dates are given anywhere on the posting**
(re-confirmed first-party 2026-11-21). Line to use if an availability field appears, or to state if
asked at interview: *"Available for the full 10-week Summer 2027 program; exact start/end dates to
confirm once Seton Hall's spring 2027 academic calendar is set."* Don't commit to specific calendar
dates the posting itself doesn't give.

**Referral angle.** None. See corrected "Referral path" above — the only CRM-adjacent name
(Colin Lancaster) was never an actual connection, and Dean Curnutt is not at this firm.

**What's missing (Kenneth must supply or decide):**
1. His exact Seton Hall enrollment start date, if the education-history start-date field is
   required (not in `profile.yml`).
2. Whether to attach the optional cover letter at all — it's optional on this form.
3. Whether to answer the optional EEO/demographic questions (`kenneth_only`).
4. Build the cover-letter PDF (`os/career/cover-letters/build_pdf.py`) and look at the rendered
   preview before attaching — this step was not run in this pass.
5. The submit click itself. Nothing here is submitted by an agent.

## Log
- 2026-11-21 — Sourced and verified first-party (hunter). Greenhouse API boards-api.../schonfeld/jobs/8324611 returned HTTP 200: title "2027 DMFI Intern", New York, first_published 2026-10-28, no deadline. Pay $50k-$60k annual prorated, stated. Eligibility "Currently pursuing a highly quantitative disciplined degree" (eligible yes). Scored 80. Gate pass. Packet owed same-run per les-00001 but not built here; flagged in the return.
- 2026-11-21 — Re-verified first-party before packet build (hunter). Fetched the Greenhouse board API JSON directly: `application_deadline: null`, `updated_at`/`first_published` both 2026-10-28, no change since sourcing. Fetched the public application page: confirmed no essay/short-answer questions, only standard profile fields plus an optional cover-letter upload; active Apply/Submit buttons, no closed/no-longer-accepting language. Status stays `open`. `cv_variant` computed via `python bin/career/cv_route.py fix` -> `S&T`; `cv_route.py prose --check` shows no disagreement for this role. Built the packet: header, apply URL, 4 tailored bullets (claims verified against the S&T PDF's text layer via pypdf), a 318-word cover letter per `os/career/cover-letters/PLAYBOOK.md`, the short-answer bank from `profile.yml`, and the availability line (no calendar dates exist on the posting to commit to). `bin/resume/ats_check.py` against the full posting text: hard checks PASS; keyword coverage 20% reported, not stuffed. Corrected the Referral path section — Colin Lancaster was never a real connection (re-read `dean-curnutt.md`'s own Notes); no actionable referral exists.
- 2026-11-21 — Reviewer pass (self-review in-agent; the task's "never spawn claude processes" instruction overrides the standing fresh-context-subagent step this run). Checked every claim in the letter and bullets against the profile table and the S&T PDF text layer: none unsupported. Opening line: the first sentence ran ~70 words and risked losing a skimmer reading in 10-30 seconds; rewritten into three shorter sentences with identity still landing by sentence two. Weakest evidence: bullet 4 (Acquisition Network) is credit/M&A diligence, not rates RV — flagged explicitly in the packet rather than oversold. Posting asks for "attention to detail, intellectual curiosity, strong communication" that the packet doesn't claim directly — left alone per playbook guidance against bare adjective claims. No generic swap-test failures found in P3. Re-ran `bin/slop/score.py` after the rewrite: 318 words, clean, no tells. `packet: drafted`, `ats: pass (2026-11-21)`, `reviewed: 2026-11-21` set above.
- 2026-11-21 — Adversarial claims review against the S&T PDF text layer (pypdf). Fixed 5: (1) letter "Federal Reserve's own macro rate-decision reaction function" -> "the Federal Reserve's reaction function" (PDF wording); (2) "Mathematical Finance sophomore at Seton Hall" -> "Mathematical Finance student at Seton Hall's Stillman School of Business" (PDF states no class year); (3) "the market priced those moves 18.5 points better" -> "prices those moves 18.5 points better at equal false-alarm cost" in letter and bullet 1 (PDF qualifier restored); (4) "one mechanism I'd left out entirely; only after fixing those did the corrected model pass" -> "one missing mechanism, and the corrected model passes" (PDF wording, no implied sequence); (5) cut "I'm available for the full 10-week program" (availability is not on the resume; see Availability line, Kenneth confirms). Bullets 2-4 and the profile fields trace literally. ATS not pending (pass 2026-11-21). reviewed: 2026-11-21.
