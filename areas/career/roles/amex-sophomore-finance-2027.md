---
employer: American Express
role: "Campus Undergraduate Summer Internship Program - 2027 Finance, Finance - New York, NY (requisition 26011907)"
lane: fit-other
status: closed
term: Summer 2027
class_years: "Students must have a graduation date between December 2027 and June 2028"
eligible: no
location: New York, NY — on-site
seat: nyc
seat_note: "New York, NY on-site"
opens: 2026-08-03
closes: 2026-09-30
date_confidence: stated
score: 30
score_note: VERIFIED AND ELIGIBILITY-KILLED. 66 -> 30. The requisition is real and now first-party confirmed, but the board had the TITLE WRONG - the word "Sophomore" is not in it - and stated eligibility is graduation Dec 2027-Jun 2028, i.e. class of 2028. Kenneth is 2029. Hard close 2026-09-30. Held as a calendar entry for the Summer 2028 edition, which posts ~Aug 2027 and IS his.
apply_url: https://careers.americanexpress.com/en/sites/CX_1/job/26011907/
source_urls: []
lead_urls:
  - https://interninsider.me/internships/american-express/campus-undergraduate-summer-internship-program-2027-sophomore-finance-a0f28af9-2bbb-4425-82eb-5336dd6c107a
  - https://careers.americanexpress.com/en/sites/CX_1/job/26011907/
crm_link: ""
packet: none
cv_variant: "FINANCE"
sourced: 2026-08-08
applied: ""
revisit: 2027-08-01
---

# American Express — Campus Undergraduate Summer Internship Program - 2027 Sophomore Finance

## Why this fits (or doesn't)

Interesting for one reason and one reason only: **it is class-designated for sophomores.** A
"2027 Sophomore Finance" track recruiting now should target students who are sophomores in the
2026-27 academic year — **class of 2029, which is his class exactly.** That is rare. Almost
everything else labelled "Summer 2027" on this board is class of 2028 and closed to him.

It is corporate finance, not corporate development — reported functional areas are Corporate
Planning & Analysis, Global Commercial Services Finance, Controllership and Global Treasury.
That is why the lane is `fit-other` rather than `corp-dev`: forcing it into corp-dev would
mislabel it. It is off the S&T compass and his founder/AI edge buys him little here, but a paid,
NYC, class-matched Summer 2027 seat at a major financial institution is a legitimate item for a
rising sophomore, and it is the only live-cycle candidate the empty corp-dev-adjacent space
produced this pass.

## Eligibility check

**Unresolved, and deliberately so.**

Everything above about the class year is **read off the job title and a roll-forward inference**,
not off Amex's stated eligibility text. The related non-sophomore Amex 2027 track states a
graduation window of December 2027 – June 2028 (class of 2028) — which is exactly why the
sophomore-designated variant needs its *own* eligibility text read before anyone believes it
differs.

**`careers.americanexpress.com` renders blank.** It is an Oracle HCM portal that returns the
string "American Express" and nothing else to fetchers — verified this pass on the specific job
URL, and independently on the careers portal during the lane sweep. **No first-party page was
retrieved, so `source_urls` is empty and this cannot enter the apply queue at any score.** That
is the five-field gate working, not a failure.

## Referral path

**None in CRM.** Grepped all 66 files in `areas/network/contacts/` for "American Express" and
"Amex" — zero matches.

## Packet

None, and none is permitted. `status: unverified` bars a packet regardless of score.

## Log
- 2026-08-31 - **VERIFIED AFTER FOUR FAILED PASSES - AND THE VERIFICATION KILLED THE FIT.**
  The Oracle HCM portal renders fine in a real browser; every prior blank was a **fetcher
  artifact.**
  > **How the artifact lied, because this will recur:** the branded `hcmRestApi` endpoint
  > returned an identical **302 -> 404 for both this job ID and for a generic keyword search**,
  > with an Akamai bot-challenge script in the body. **That 404 was bot mitigation, not
  > absence.** A pass reading it as "job gone" would have recorded a false negative with total
  > confidence. An identical response to a specific query and to a nonsense query is the tell.
  **Two corrections, and the second one ends it.**
  1. **The title was wrong on this board.** Verbatim: *"Campus Undergraduate Summer Internship
     Program - 2027 Finance, Finance - New York, NY"*. **The word "Sophomore" is not in the
     title.** This board carried "2027 Sophomore Finance" for 23 days and **scored it 66
     because of that word** - the `score_note` read "A sophomore-designated Summer 2027 track
     should target class of 2029 exactly." The designation came from the aggregator, not Amex.
  2. **Eligibility, verbatim:** *"Students must have a graduation date between December 2027
     and June 2028."* That is **class of 2028.** Kenneth graduates **May 2029. Ineligible.**
  Also captured: *"Currently enrolled in a full-time bachelor's degree program"*; no visa
  sponsorship; **Posting Date 08/03/2026, Apply Before 09/30/2026 11:55 PM** - a hard close,
  not rolling; salary *"$24.05 - $63 hourly + sign-on bonus"*. The portal's "Degree Level:
  High School Graduate" field is an Oracle default that contradicts the stated qualifications -
  do not propagate it.
  **Score 66 -> 30. `unverified` -> `watch`, `revisit: 2027-08-01`** - the Summer 2028 edition
  will want graduation Dec 2028-Jun 2029, and **that one is his.**
  > **The lesson this board keeps paying for: the aggregator did not merely surface this role,
  > it supplied a word that was not in the title, and the board scored the word.** ROLE-SPEC
  > says aggregators are leads, never sources. This is what it costs when a lead's *paraphrase*
  > leaks into the record - not a wrong URL, a wrong premise.


- 2026-08-08 — Surfaced during the corp-dev lane sweep as a flagged lead, not a find. Attempted
  first-party verification at `careers.americanexpress.com` — **portal renders blank (Oracle
  HCM)**. Recorded `unverified` with empty `source_urls` and the aggregator in `lead_urls`.
  Score 66 is provisional and explicitly cannot promote it. **Next-pass P1: this is the only
  sophomore-designated Summer 2027 seat found, and if the class window is confirmed as December
  2028 – June 2029 it belongs in the queue.** Needs a browser session or an ATS route.
- 2026-08-09 — **P1 attempted as promised. Three further routes tried, all three failed. Still
  `unverified`.** (1) `aexp.eightfold.ai/careers?query=2027 Sophomore Finance` — **307-redirects
  off-host** to `americanexpress.com/en-us/careers/`, so the Eightfold instance is not
  independently addressable. (2) `americanexpress.com/en-us/careers/students-and-graduates/` —
  **HTTP 404**. (3) The Oracle HCM careers portal still renders blank to fetchers, as on 08-08.
  **That is four distinct first-party routes exhausted across two passes.** Aggregator evidence
  (Intern Insider, Prosple) consistently states a graduation window of **December 2028 – June
  2029**, which would map to class of 2029 *exactly* and would make this the single best-fitting
  Summer 2027 seat on the board — **but it remains aggregator evidence and cannot promote the
  role at any score.** Held at 66 provisional, `source_urls` still empty. **Escalated from
  "next-pass P1" to a Kenneth browser check**, because the pattern is now established: no
  agent-reachable route to this posting exists, and re-attempting it every pass spends tokens on
  a known-closed door. **Deliberately did NOT drive a headless browser at the careers portal** —
  portal automation is barred by this board's hard rules, and the fact that it would have been
  convenient here is exactly when the rule matters.
- 2026-09-19 — MIS-TRACKED, NOW SPLIT. This file's filename says 'sophomore' but its `role` held requisition **26011907**, whose stated window is 'December 2027 and June 2028' - class of 2028, correctly scored `eligible: no`. The class-year check was right; it was run against the wrong requisition. American Express runs BOTH tracks: **26011904 '2027 Sophomore Finance'** carries 'December 2028 and June 2029' = HIS class, same office, same 2026-09-30 11:55PM ET close. The eligible twin has never been on this board. It now is, at `amex-sophomore-finance-nyc-2027.md`, score 81, in the apply queue. THIS file is retained as the class-of-2028 record and re-titled with its requisition ID so the two can never be collapsed again. Close date re-verified first-party today (Oracle Recruiting, HTTP 200): ExternalPostedEndDate 2026-10-01T03:55:00Z = 2026-09-30 11:55PM ET. Oracle stores UTC - do NOT 'correct' this to 10-01.
- 2026-10-16 - seat gate (Kenneth 10-16, NY only): seat=nyc (New York, NY on-site).
- 2026-10-19 hunter-daily: stated close 2026-09-30 passed (19 days). Was `watch`, score 30, no packet. Closed; not re-sourced.
