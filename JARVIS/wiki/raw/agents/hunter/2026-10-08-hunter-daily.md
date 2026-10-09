---
agent: hunter
date: 2026-10-08
mode: scan
tags: [career, hunter, apply-queue]
---

# Hunter daily - 2026-10-08

[scan mode]

## Two close tomorrow
**Blackstone Future Leaders (86) and Piper Sandler Equity S&T (83) close 2026-10-09, 1 day left.** Both re-verified
first-party today. The earlier deadline-emergency pass couldn't render Workday, but the public CXS JSON endpoint
read cleanly. Blackstone: canApply true, "The deadline to apply is 11:59PM EST on Friday, October 9, 2026". Piper:
endDate 2026-10-09, canApply true. Piper takes ~20 min and Blackstone ~1h, most of it the Pymetrics games, which also
have to be done by the deadline. **Submitted count is 0.**

## Queue (5, all packets built and reviewed)
| # | Role | Closes | Days | Score |
|---|---|---|---|---|
| 1 | Blackstone - 2026 US Future Leaders Program | 2026-10-09 | 1 | 86 |
| 2 | Piper Sandler - 2027 Summer Internship, Equity S&T | 2026-10-09 | 1 | 83 |
| 3 | NEA - Undergraduate Fellowship | 2026-10-16 | 8 | 82 |
| 4 | William Blair - Fast Track to IB | 2026-10-18 | 10 | 77 |
| 5 | Houlihan Lokey - IB Insight Day | 2026-10-19 | 11 | 82 |

Above the cap: PGIM Credit (10-21, 87, packet), Moelis LDP (10-22, 82, packet), Citi Early ID (10-23, 79, **no packet**).

## What changed
- **Closed, not submitted:** Bain Kickstart (10-05) and Deutsche Bank info session (10-07). That makes 14 unactioned expiries.
- **Citi Early ID:** a Corporate Banking NY req went up today, and its body states "Applications close on October 23rd at
  11:59 PM ET". The Markets-track req still isn't posted. With a 2-application cap, don't spend a slot early. Fallback
  decision around 10-16.
- **Sweep:** 65 "net-new" turned into 0 entries. About 19 were already on the board. Every other plausible one failed the class-year
  read on the first-party text: IMC QT/QR "graduating between September 2027 and July 2028", DRW QR "December 2027 and
  August 2028", Databricks PM "Fall 2027 or Spring 2028", Point72 Canvas "degree conferred in 2025 or 2026". The rest were
  PhD, engineering or new-grad. The kill list is in `areas/career/state.md` so nobody re-sources them.
- **Sourcing:** one web search for the empty sales and corp-dev lanes turned up nothing dated or first-party. Those lanes stay
  empty, and that's an accurate reading of what's posted.

## Gates
`cv_route.py check`: 0 MISSING (ok 45, review 2 deliberate). `claims`: 3 stale packets cite the Stillman Exchange column,
which isn't on the attached page (Citi Markets SA, now `drafted-stale`; T. Rowe; Verition). None are in the queue. `prose`: 0.
`queue_query --check` and `undated --check` both PASS.

## The read
This board isn't short of postings. It's short of submit clicks. Tonight's best use of 80 minutes is Piper, then Blackstone.
Nothing else this pass adds is worth more than that.
