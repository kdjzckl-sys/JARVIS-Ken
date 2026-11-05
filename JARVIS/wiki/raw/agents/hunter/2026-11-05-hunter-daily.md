---
agent: hunter
date: 2026-11-05
mode: scan
slug: hunter-daily
sourced: 0
packets: 21
submitted: 0
---

# Hunter daily pass, 2026-11-05

[scan mode]

**Bottom line:** No new roles today. The work was repair. On 11-04 every resume PDF was regenerated to "Expected GPA: 3.8 / 4.0", but 24 open packets still said 3.9. That would have put a number on an application that doesn't match the attached resume. I rebuilt 21 of them and they're back to `drafted`. Three stay stale for other reasons, listed below.

## Deadlines (re-verified before sourcing)

| Role | Close | Days | Evidence |
|---|---|---|---|
| Evercore ISI 2028 Equities S&T | 2026-11-15 | 10 | Oleeo bot wall again today. The 11-04 23:45 first-party read stands |
| Evercore ISI 2028 Equity Research | 2026-11-15 | 10 | Same bot wall |
| Standard Chartered Spring Insight 2027 US | 2026-11-15 | 10 | req 63952 live; Posting End Date 15/11/2026 |
| Broadridge Summer 2027 Business Internship | **2026-11-27** (was 11-13) | 22 | Workday CXS record: "Deadline: November 27th", endDate 2026-11-27 |
| Thrive Capital Summer Fellowship | 2026-12-11 | 36 | fellows.thrivecap.com |
| Fox Ad Sales Intern 2027 | 2027-01-10 | 66 | foxcareers R50034000 |
| Graham Capital Summer Internship 2027 | rolling | - | Greenhouse 4721074005 live, deadline null |

**Broadridge was the drift.** The board said 11-13 and the posting now says 11-27. The date moved later, so nothing was lost, but no pass had caught it.

## Queue (5, unchanged manifest)

Evercore ISI (11-15) · Standard Chartered (11-15) · Thrive (12-11) · Fox (01-10) · Graham (rolling). All five packets now match the current PDFs.

## Still owed

- **Flow Traders QT Intern (75)** and **Citi Markets S&T SA 2027 (46)** cite "Staff Writer, Stillman Exchange". The entry is defined in `bin/resume/content.py`, but no variant prints it. Kenneth decides: put it on the S&T page, or cut it from both packets.
- **SIG Discovery Program (83)** stays `drafted-stale` for a non-GPA reason that is recorded in its log.

## Sourcing

The 06:30 sweep covered 55 boards and 6,349 postings and found 0 net-new. Old Mission's board was unreachable. A web pass for own-portal sophomore S&T insight programmes turned up nothing new and dated: the November results were SC, which is already queued, and prior-cycle pages. Google Forward (Cloud FDE, "Nov 20" per an aggregator only) is a lead for the next pass, not a source.

## Tooling fix (for ANVIL to review)

`cv_route.py claims` was crashing. The 11-03 `make_all.master(lean=True)` change calls `r.doc.sections[0]` and `entry_split`, and `learn.TextResume` mirrored neither. I added a page sink plus a generic string-capturing `__getattr__` in `bin/resume/learn.py`. The claims check runs again. The GPA drift wasn't caught by that tool at all: `claims` checks bullets, not the education line. That gap is worth a check of its own.

## Lanes

S&T insight is the only lane with dated work this month. AI and founder-edge are rolling (Quadrillion 91, xAI 81, Emergent Ventures 81). pe-vc is Thrive. Sales is Fox. Remote is still empty in the queue.
