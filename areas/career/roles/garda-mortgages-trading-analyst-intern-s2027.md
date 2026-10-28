---
employer: Garda Capital Partners
role: Trading Analyst Intern, Mortgages
lane: s-and-t
status: closed
program: not-insight
term: Summer 2027
class_years: "stated: none (this req lists skills only; no degree or class year; re-read 2026-10-15)"
eligible: yes
location: New York (on-site)
seat: nyc
seat_note: "posting: 'Mortgage Trading Desk in New York' (Greenhouse 6179468004, read 10-16)"
work_mode: in-person
pay: "$55/hr (stated: 'Hourly Compensation for this role is expected to be between: $55—$55 USD')"
opens: 2026-09-02
closes: rolling
date_confidence: stated
score: 78
score_note: "Eligibility 30/35 (no class year stated). Edge 13/25: the desk asks for Python and SQL back testing; he has Python and an honest walk-forward back test, no SQL on the page, no mortgage work. Vector 18/20: NY rates-adjacent trading desk at a 224-person RV fund. Timing 9/10: rolling. Logistics 8/10: NYC on-site, $55/hr. Was held at watch so Rates and Credit went first; opened 2026-10-15 for volume (Kenneth 2026-10-13). Submit it in the same sitting as Rates and Credit or after them, never before."
apply_url: https://job-boards.greenhouse.io/gardacp/jobs/6179468004
source_urls:
  - https://job-boards.greenhouse.io/gardacp/jobs/6179468004
lead_urls: []
crm_link: ""
packet: drafted
cv_variant: "BUYSIDE-SELLSIDE"
ats: "pass (2026-10-15) - BUYSIDE-SELLSIDE page, 5,490 chars, all contact fields parse; 46.7% coverage, misses are Garda and location nouns plus analytics, back testing"
reviewed: "2026-10-15"
sourced: 2026-09-03
applied: ""
revisit: ""
---

# Garda Capital Partners — Trading Analyst Intern, Mortgages (Summer 2027)

## Why this fits (or doesn't)

Third seat on the same `gardacp` Greenhouse board, first published 2026-09-02, same form and
same academic bar as Rates and Credit. It is eligible and on-lane. **It was held, not killed (opened 2026-10-15; see Log):**
Greenhouse keys candidates on email, so three applications in a week to one fund show up as
one candidate applying to everything. Rates (macro-writing hook) and Credit (statement-reading
hook) each have a specific argument; a mortgages letter would be the weakest of the three.

## Eligibility check

As Rates: degree yes · class year not gated · work auth yes.

## Referral path

CRM re-read 2026-10-15: two Garda decision-makers are on file, and **no message has been sent to either**.
`areas/network/contacts/gary-cameron.md` (Deputy CIO, head of the New York office) has a drafted note dated 10-13;
`areas/network/contacts/tim-magnusson.md` (CIO) is drafted for 11-03. Neither is a referral until one replies. extro owns both.

## Packet

### Availability line (Kenneth 2026-10-20 rule: every in-person packet states it)
Paste as the last line of the cover letter or the "anything else" box. Summer seat: *"The summer is full time and in person; during the academic semester I can work hybrid or remote only."* In-semester seat: *"During the academic semester I can work hybrid or remote only."* Insight day or one-week program: skip it unless the form asks about availability.

**Garda Capital Partners - Trading Analyst Intern, Mortgages (New York) · rolling, no close stated · ~10 minutes once the letter PDF exists: 10 fields, all answered below.**

**Apply here:** https://job-boards.greenhouse.io/gardacp/jobs/6179468004 (Greenhouse, no account).

**Sequencing:** Garda has three seats on one Greenhouse board, and all three applications land under one candidate
email. Submit Rates and Credit first (packets drafted in their own files) and this one in the same sitting or after.
Three tailored letters to three desks read as interest; three copies of one letter read as spray. This letter is
written for the mortgage desk.

**CV to attach:** `Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.pdf` from `C:\Users\lionelke\Downloads\resume-2026-08\` (the `cv_route` pick).

### Form answers (10 fields, read from the Greenhouse boards API 2026-10-15)

| Field | Answer |
|---|---|
| First / Last name | Kenneth / Lionel |
| Email / Phone | lionelke@shu.edu / 917-703-1115 |
| Resume/CV (required) | BUYSIDE-SELLSIDE PDF above |
| **Cover Letter (required)** | The letter below, saved as a PDF |
| LinkedIn Profile | https://linkedin.com/in/kenneth-lionel73 |
| Website | leave blank |
| Are you authorized to work in the United States? (text) | **Yes** (`profile.yml`) |
| Require sponsorship now or in the future? (text) | **No** (`profile.yml`) |
| Location questions | **New York, NY** |

### Cover letter (required; save as PDF) (~215 words)

> Dear Garda Recruiting Team,
>
> The back test I trust most is the one my model lost. This fall I built a model of the Federal Reserve's reaction function in dependency-free Python: an ordered logit fitted on 36 years of FOMC decisions and scored walk-forward across 233 scheduled meetings, on point-in-time ALFRED vintages so it only sees data as it was released. It reached 84.6% directional accuracy against a 68.7% always-hold baseline. Against the fed funds futures strip, at the same false-alarm rate, the market caught 18.5 percentage points more of the Fed's actual moves. I published that.
>
> The mortgage desk is where that work stops. A Fed model calls the front end. A mortgage position also turns on longer rates, volatility and how fast borrowers prepay, and I haven't modeled any of it. I'd like to learn it from your desk, doing the data collection, back testing and performance monitoring your posting describes, in Python.
>
> I've also had to present a view, not just compute one. I pitch investment ideas to the Hall Street Fund's investment committee, and as a Stillman Exchange staff writer I publish macro analysis that carries an explicit view. At Acquisition Network I screened 300+ lower middle-market targets, working through CIMs and full financial statements, and advanced 100+ to the pre-LOI stage.
>
> I'm a Mathematical Finance sophomore at Seton Hall with a 3.9, graduating in May 2029.
>
> Kenneth Lionel

### Short-answer bank (phone screen)

**Why mortgages, not just rates?**
> My model forecasts the front end, a Fed decision. In a mortgage, the rate path also changes when the cash flows arrive, because borrowers prepay when rates fall. That makes the product a rates view, a volatility view and a borrower-behavior view at once, and the third one is where I'd learn the most.

**Walk me through your back test.**
> To predict meeting *i*, the model sees only meetings before *i* and refits at every step. The inputs come from ALFRED vintages filtered by publication date, so nothing reaches the model before it was actually released. I fixed the baselines before I saw the result. That got 84.6% directional accuracy on 233 meetings against 68.7% for always-hold. Then I compared it to the futures strip, which caught 18.5 percentage points more of the actual moves at the same false-alarm rate. (Source for refitting and fixed baselines: `bin/resume/content.py` FOMC bullet "walk-forward refitting at every step, and baselines fixed before the result". It isn't on the BUYSIDE-SELLSIDE page, so say it on the call, don't write it.)

**SQL?** ⚠ **Answer honestly.** The posting asks for Python and SQL. The resume lists Python and Node/Postgres backends, not SQL. If you write SQL against Postgres yourself, say so on the call. Otherwise say you've used Python and are learning SQL.

### What's missing (you must supply)

1. **The cover letter as a PDF** (required file).
2. **SQL:** answer from what you have actually written. The letter claims Python only.
3. **Order:** Rates and Credit first, or all three in one sitting.

## Log
- 2026-10-15 - reviewer (fresh context, parent pass): BLOCKED, fixed in one revision. "worked through CIMs and full financials on 300+" restored to the resume's own "screened 300+ targets, working through CIMs and full financial statements"; "and defend them" cut; the wrong-product line ("Mortgages are priced off the same rate path that model tries to call") replaced with an honest boundary (front end vs longer rates, volatility, prepayment); trade-idea presentation now addressed via HSF committee + Stillman Exchange; opening no longer restates the posting. Reviewer also flagged "refits at every step" and "fixed the baselines before the result": both are in bin/resume/content.py line 425 (not on the attached page), so kept for the call only and sourced inline. SQL still his to answer.

- 2026-09-03 — Sourced from the Greenhouse board while verifying the alert's two Garda jobs.
  Held at watch, revisit 2026-09-17: if neither Rates nor Credit has moved by then, this is the
  next Garda application, not before.

- 2026-09-17 - **REVISIT DUE TODAY. ACTIONED - THE ANSWER IS STILL NO, BUT THE TRIGGER WAS WRONG
  AND HAS BEEN REPLACED.** Garda's own Greenhouse board API re-read first-party
  (`boards-api.greenhouse.io/v1/boards/gardacp/jobs`, HTTP 200, 10,032 bytes): **all three New York
  trading analyst intern seats are live** - Rates `4934006004`, Credit `6163540004`, Mortgages
  `6179468004`, every one carrying `updated_at` 2026-09-14. Nothing closed, nothing moved.

  The 09-03 condition read: *"if neither Rates nor Credit has moved by then, this is the next Garda
  application, not before."* Read literally, neither has moved, so this would promote today.
  **It does not promote, because the condition was measuring the wrong thing.**

  > **"Rates and Credit have not moved" was standing in for "Rates and Credit were applied to and
  > did not land." They were never applied to at all** - `applied:` is empty on both, and it is
  > empty on all 110 files on this board. **A date-based trigger cannot distinguish "the first two
  > applications failed" from "the first two applications were never sent", and those two states
  > call for opposite moves.** Promoting a *third* application to one fund while the first two sit
  > unsent would put three submissions from one candidate into one Greenhouse account inside a
  > fortnight - the precise failure this file was created to avoid.

  **Replaced with an outcome trigger:** this promotes when `applied:` is set on
  `garda-rates-trading-analyst-intern-s2027.md` **or** `garda-credit-trading-analyst-intern-s2027.md`
  and nothing has come back. `revisit: 2026-10-17` is now a rot-guard, not the condition.

  > **Generalisable, and it is the same defect class as `packet: drafted` being hand-written instead
  > of derived from the body:** a `revisit:` that encodes a *sequencing* decision must key off the
  > predecessor's `applied:` field, not off a calendar date. A date is a proxy for the thing you
  > actually care about, and on a board with zero submissions every such proxy reads green.
- 2026-10-09 — Re-verified first-party in the OUTCRY small-firm-2027 sweep: Greenhouse board `gardacp` lists this requisition (14 jobs on the board; Rates/Credit/Mortgages updated_at 2026-09-14, Trading Assistant 2026-09-29). Still live, still no close date. Firm size from Form ADV Part 1A Item 5.A: **224 employees** (CRD 282439, annual amendment 2026-03-27) = Tier B in `os/career/small-firm-2027/firms.md`.
- 2026-10-15 — Lane A packet pass. **LIVE, first-party:** Greenhouse boards API 6179468004?questions=true HTTP 200, first_published 2026-09-02, updated 2026-09-14, no close stated. Pay now stated: $55/hr. 10-field form read from the API (cover letter required). Watch -> open for volume (Kenneth 2026-10-13 paid + volume rule); sequencing kept as an instruction, not a hold: submit with or after Rates/Credit. Packet drafted. CRM: gary-cameron, tim-magnusson, nothing sent.
- 2026-10-15 — ATS run on the attached variant (hard checks PASS, exit 0). **reviewer: run 2026-10-15, see the line above.** This pass ran in a worker fork that cannot spawn the fresh-context reviewer; the input bundle (posting + profile + packet + ATS) is at `C:/Users/lionelke/AppData/Local/Temp/claude/C--Users-lionelke-Downloads-JARVIS/70c7671d-b7a7-4d65-affe-722c67e34bed/scratchpad/laneA/review_garda_mtg.md`. `reviewed:` stays blank, so this file is NOT queue-eligible until the reviewer runs and one revision lands.
- 2026-10-16 - hunter (OUTCRY apply-board dispatch, 15:30 ET re-verify): Greenhouse API 6179468004 HTTP 200: live, Summer 2027 Mortgage desk NY, "$55 - $55 USD" hourly. Rolling.
- 2026-10-16 - seat gate (Kenneth 10-16, NY only): seat=nyc (posting: 'Mortgage Trading Desk in New York' (Greenhouse 6179468004, read 10-16)).
- 2026-10-28 (hunter via JARVIS): REMOVED. boards-api.greenhouse.io/v1/boards/gardacp/jobs/6179468004 returns 404, and the gardacp board list (boards-api.greenhouse.io/v1/boards/gardacp/jobs, 10 jobs) no longer carries any Mortgages Trading Analyst posting. status open -> closed. The same board still lists 'Trading Assistant Intern' (id 4308947004, updated 2026-09-29) as a lead for a separate pass; not sourced here.
