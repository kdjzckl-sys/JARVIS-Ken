---
agent: hunter
date: 2026-10-04
mode: scan
tags: [career, hunter, daily-pass]
---

# Hunter daily pass, 2026-10-04 (afternoon)

**Goldman Sachs Emerging Leaders Series closes TONIGHT, 2026-10-04 at 11:59pm ET (0 days). The packet is complete and takes about 25 min.** The scoreboard is unchanged: 31 packets in review, 0 approved, 0 submitted.

## Deadlines (re-verified first-party this afternoon, all unchanged)
| Item | Closes | Days | Evidence |
|---|---|---|---|
| Goldman Emerging Leaders | 2026-10-04 11:59pm ET | 0 | goldmansachs.com raw HTML, HTTP 200 |
| Bain Consulting Kickstart | 2026-10-05 11:59pm PST | 1 | bain.com |
| Deutsche Bank info session (10-08) | 2026-10-07 | 3 | DB events feed |
| Blackstone Future Leaders | 2026-10-09 | 5 | Workday CXS, canApply true |
| NEA Undergraduate Fellowship | 2026-10-16 11:59pm PT | 12 | neafellowship.com/faq |
| PGIM Credit Sophomore Externship (6th, above cap) | 2026-10-19 | 15 | Workday CXS endDate |

## Sweep (latest.md, generated 15:55 today, fresh)
- 1 net-new posting: Stripe Data Analyst Intern (gh 8194291). It was **already on the board** as watch, class-blocked to Dec 2027 / 2028 grads. No change.
- Drift: Goldman's Avature link returned 404. That is the status code a logged-out visitor gets: the portal shell still renders, and the program page still says the same deadline with the same Apply Now link, so **Goldman was not demoted**. Future Founders returned 403, which is a bot wall (200 with a browser UA). It stays on watch.
- Resume routing: Bain stays at REVIEW (MASTER kept on purpose, reason in its file).

## Sourcing (the sophomore S&T wave)
- **BofA Campus Insight Forum, "The Power to Lead" (Fall 2026).** First BofA item on the board. The page on BofA's own domain will not render to an agent. A search snippet says it closed 08-21. Filed `unverified`, score 0, revisit 10-11: open it in a browser to confirm, then close it.
- **Macquarie 2026 Insight Days NY.** The requisition 404s. Filed `unverified`, score 0, revisit 11-01.
- **Jefferies Class of 2029 Global Markets Insight Day.** No first-party posting yet. Last year's class-of-2028 edition closed 2025-11-30, so watch November. Not filed: nothing has passed the gate.
- Nothing new is packet-eligible. **0 packets built.** Building more while Goldman sits unsubmitted is the failure mode.

## Gates
cv_route check: 0 MISSING, 14 REVIEW (all deliberate). claims: 3 stale (Citi, T. Rowe, Verition cite Stillman Exchange), all already `drafted-stale`. Note: with the default `python`, claims prints "could not load bin/resume", so run it with the full `AppData/Local/Python` interpreter. prose: 0. queue_query --check PASS. undated --check PASS. drafts.py: 31 pending, 0 approved, 0 submitted.

## The one move
Submit Goldman tonight (25 min) and Bain tomorrow (10 min). Together that is 35 minutes. Nothing else on the board is worth more.
