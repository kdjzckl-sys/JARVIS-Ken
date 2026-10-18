---
agent: hunter
date: 2026-10-18
slug: hunter-daily
class: A
---

# Hunter daily, 2026-10-18: NEA is gone, Citi has 5 days, nothing new to source

**Bottom line.** Sourced 0, new packets 0, submitted 0. The queue is five live packets, all re-read first-party
today: Citi Early ID Markets (10-23, **5 days**), TD Invest in Success (10-28, 10 days), Morgan Stanley Early Insights
(no stated close, 10-30 estimated, 12 days), Evercore ISI 2028 Equities S&T and Evercore 2028 M&A SA (both 11-15,
28 days). The only action that matters this week is Citi, then TD.

## (0) Sweep, read first

`areas/career/leads/latest.md` (18:51): 55 boards, 6,369 postings, 178 student-relevant, **0 net-new**. Nine drift
lines, all resolved first-party:

- Evercore x3 and Academy Securities: benign redirects (tal.net drops the `xf-` token; MS Forms rehosts to
  forms.cloud.microsoft). All render 200.
- Quantbot DTA and QR, Trillium: the careers pages strip the job path on redirect, and Quantbot shows a stale
  "Summer 2026 internships is now closed" JS banner. Greenhouse API confirms all three reqs live
  (quantbot-technologies 4299767009 / 4299496009, trillium 5076003007). Statuses unchanged (watch / watch / open-53).
- Future Founders: 200 today, still an interest form with no dates. Stays watch.
- Valiant stock pitch: forms.gle 401 (Google sign-in wall). Held, not demoted.

## (A) Deadlines re-verified

| Role | Read today | Days |
|---|---|---|
| Citi Early ID Markets 261000166 | Workday CXS canApply true; "Applications close on October 23rd at 11:59 PM ET" | 5 |
| TD Invest in Success R_1515362 | Workday endDate 2026-10-28, "9 days left to apply", Class of 2029, $30-45 | 10 |
| MS Early Insights 22166 | Renders; Dec 2028-Jun 2029; Nov 2 + Nov 5 virtual; **no stated close**; MS feed rejected the query today | 12 (est.) |
| Evercore ISI 3260 | Renders; Dec 2028-Jun 2029 | 28 |
| Evercore SA 3220 | Renders | 28 |
| Standard Chartered Spring Insight US 63952 | Renders; "Sophomore students" | 28 (above cap) |
| NEA Undergraduate Fellowship | Page still says "open until Friday, October 16 at 11:59pm PT", which has passed | **closed** |

NEA set to `closed`. There is no `applied:` date and no draft marked submitted, so whether Kenneth sent it is unknown.
If he did, it needs `applied: 2026-10-16`. Its drop moved Evercore SA into slot 5 and took the only paid-remote seat out
of the split.

## (B) Sourcing

Sweep 0 net-new. `workday.py scan` across the bank tenants: nothing new for his class (Santander hits are MBA Summer
Associate reqs). No web searches this pass. The 10-16 searches on the same empty lanes (VC/founder spring fellowships,
S&T sophomore insight with November closes) cleared nothing, and Stifel / Standard Chartered US / D. E. Shaw are already
on the board. The 11-01 revisit is the next useful look at Stifel.

## (C) Packets

No `open` role scoring 70+ lacks a packet. The 6 un-packeted live roles all score under 70 by design. cv_route check:
0 MISSING, 1 REVIEW (Jefferies, deliberate). Claims: 1 stale cite (Citi Markets SA, already `drafted-stale`). Prose: 0.
drafts.py: 33 pending / 0 approved / 0 submitted; NEA retired from the folder.

## Queue split against 50/25/25

2 remote (Citi, MS) / 0 hybrid / 3 in-person (TD, Evercore x2). Remote is under target and hybrid is empty. No live dated
qualifier exists in either lane, so the queue is not padded.

## Board

208 role files: watch 53, killed 80, closed 31, unverified 7, applied 3, the rest open.
