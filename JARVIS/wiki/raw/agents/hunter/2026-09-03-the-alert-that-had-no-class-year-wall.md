---
agent: hunter
date: 2026-09-03
type: brief
slug: hunter-daily
title: The alert that had no class-year wall
sources:
  - https://www.linkedin.com/notifications/?filter=jobs
  - https://job-boards.greenhouse.io/gardacp/jobs/4934006004
  - https://job-boards.greenhouse.io/gardacp/jobs/6163540004
  - https://tulane-ibqejb.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_2/job/1838
entities: [Garda Capital Partners, Tulane University Investment Management Office, Blackstone, Barclays, Truist Securities, Stryker, Dorm Room Fund]
---

# The alert that had no class-year wall — hunter, 2026-09-03

**Interactive pass, JARVIS at the keyboard on Kenneth's instruction: "stay updated with the job
notifications from LinkedIn and apply to them if they fit."** 8 roles sourced (61 → 69), 3 new
packets, 4 existing packets corrected, 0 submitted.

## What the LinkedIn alert actually contained

Two "Finance Intern" alerts (Hoboken, South Orange) carrying seven postings between them. Read
first-party, not from the alert card:

| Posting | Verdict | Why |
|---|---|---|
| Blackstone — 2027 BXPE Summer Analyst | **watch, 30** | *"Anticipated graduation date: Fall 2027 – Spring 2028"* → class of 2028 |
| Barclays — GTB Summer Analyst 2027 | **killed, 15** | *"graduation date within one year of the conclusion of this internship"* → 2028, and payments product work, not markets |
| Truist Securities — IB Summer Analyst 2027 | **watch, 28** | *"graduation … by December 2027 – June 2028"* → 2028 |
| Stryker — Finance Intern, NJ | **open, 48** | eligible on every field; corporate FP&A, off every lane |
| **Garda Capital Partners — Trading Analyst Intern, Rates** | **open, 84, packet** | *"Pursuing a Bachelor's or Master's Degree"* — no window, no year. $55/hr. NYC. |
| **Garda Capital Partners — Trading Analyst Intern, Credit** | **open, 82, packet** | same |
| Tulane IMO — Summer Investment Analyst | **unverified, 74, packet** | $2.7B endowment allocator seat, White Plains; sits on Tulane's *student* portal |

Three of seven were class-of-2028 seats — the board's oldest failure mode, caught at the
verbatim-quote step every time. **The two Garda seats are the first sales-and-trading desk
postings this board has ever held with no class-year gate at all.** Kenneth had already saved
both on LinkedIn.

## The finding: the #1 packet was carrying a retracted claim

The resume was rebuilt on 2026-09-02 (`bin/resume/content.py`): Acquisition Network 150/70 →
**300+/100+**, pipeline 860 → **970+**, Hall Street Fund title → **Co-Vice President**, and the
closed-client line was **removed** because no client has ever signed (Stanton went won → lost on
09-01). The Dorm Room Fund statement of interest — queue item #1, deadline in 14 days — still
said *"closed our first client out of it."* Blackstone Future Leaders, T. Rowe and Quadrillion
carried the same stale numbers and title.

A reviewer read every packet cold on 08-31 and killed three fabrications. That review checked the
packets against the world. Nothing checked them against the resume a day later. **Reviews catch
fabrication; only a diff catches drift.** All four packets were corrected by substitution today
and every number now matches the PDF they attach.

## What was built

- `roles/garda-rates-trading-analyst-intern-s2027.md` — full packet, cover letter, form map
  read from the Greenhouse boards API, ATS PASS on the FINANCE PDF.
- `roles/garda-credit-trading-analyst-intern-s2027.md` — same, second letter.
- `roles/garda-mortgages-trading-analyst-intern-s2027.md` — found on the board, held at watch:
  three applications to one fund in a week reads as spraying. Revisit 09-17.
- `roles/tulane-imo-summer-investment-analyst-2027.md` — packet plus the one-line eligibility
  email to the hiring manager (address is on the posting). Unofficial transcript is required and
  is ASK_KENNETH.
- Four watch/killed files for the class-of-2028 and off-lane postings, eligibility quoted.
- `apply-queue.md` — Garda Rates and Credit in at #2/#3; T. Rowe and Quadrillion rotated to the
  board (no deadlines, packets intact).

## Where the application stands

The Garda Rates Greenhouse form was filled in the browser and left open in the tab: name, email,
country (+1), phone, location (Hoboken), LinkedIn, work-authorization (Yes), sponsorship (No),
resume PDF attached, cover letter pasted. **It was not submitted.** Two reasons, both standing:
the hunter constitution and CLAUDE.md §6 ("before any send action, surface the plan and wait")
put the submit click with Kenneth, and the form carries reCAPTCHA on submit, which is his to
clear regardless. The Credit form is the same ten fields with the second letter. **Submissions to
date remain 0** until he clicks.

## Lessons

- **A held item's drop-dead date scales to the question** (les-00003 still holds); and a
  *packet's* freshness scales to the resume's mtime — record `resume_as_of:` in the frontmatter.
- **The alert is a lead, never a source.** All seven verdicts came from first-party text; the
  LinkedIn card would have had him prepare for three seats he cannot hold.
- **Greenhouse keys on email.** A second application at the same firm lands on the same
  candidate record — normal, not a duplicate. A third in the same week is a choice, not a gate.
