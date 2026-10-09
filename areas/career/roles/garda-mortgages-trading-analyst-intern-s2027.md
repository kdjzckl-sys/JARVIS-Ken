---
employer: Garda Capital Partners
role: Trading Analyst Intern, Mortgages
lane: s-and-t
status: watch
term: Summer 2027
class_years: "stated: none (same Greenhouse board and academic bar as the Rates and Credit seats)"
eligible: yes
location: New York (on-site)
opens: 2026-09-02
closes: rolling
date_confidence: stated
score: 78
score_note: Eligible and on-lane, held at watch by choice rather than by gate — a third application to the same firm inside one week reads as spraying, and the Rates and Credit seats are the stronger hooks. Not surfaced by the LinkedIn alert; found on the Greenhouse board while verifying the other two.
apply_url: https://job-boards.greenhouse.io/gardacp/jobs/6179468004
source_urls:
  - https://job-boards.greenhouse.io/gardacp/jobs/6179468004
lead_urls: []
crm_link: ""
packet: none
cv_variant: "BUYSIDE-SELLSIDE"
sourced: 2026-09-03
applied: ""
revisit: 2026-10-17
---

# Garda Capital Partners — Trading Analyst Intern, Mortgages (Summer 2027)

## Why this fits (or doesn't)

Third seat on the same `gardacp` Greenhouse board, first published 2026-09-02, same form and
same academic bar as Rates and Credit. It is eligible and on-lane. **It is held, not killed:**
Greenhouse keys candidates on email, so three applications in a week to one fund show up as
one candidate applying to everything. Rates (macro-writing hook) and Credit (statement-reading
hook) each have a specific argument; a mortgages letter would be the weakest of the three.

## Eligibility check

As Rates: degree yes · class year not gated · work auth yes.

## Referral path

CRM grep 2026-09-03: none.

## Log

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
