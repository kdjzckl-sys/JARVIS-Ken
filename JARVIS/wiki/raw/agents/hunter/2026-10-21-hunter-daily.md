---
agent: hunter
date: 2026-10-21
slug: hunter-daily
type: daily opportunity pass
sourced: 1
packets: 0
submitted: 0
---

# Hunter daily, 2026-10-21

**Bottom line:** Three applications went in on 10-20 (Citi Early ID Markets, MS Early Insights, Barclays Fall Insights). The queue is now TD / Evercore ISI / Evercore SA / Standard Chartered / Fox. TD closes in 7 days and is the only item inside 14.

## Deadlines (re-verified first)

| Role | Close | Days | Read |
|---|---|---|---|
| TD Securities 2027 Invest in Success (NY) | 2026-10-28 11:59 PM ET | 7 | Workday CXS 10-21, canApply true |
| Evercore ISI 2028 Equities S&T (NY) | 2026-11-15 | 25 | bot wall 10-19/20/21; last clean read 10-19 |
| Evercore 2028 M&A SA (NY) | 2026-11-15 | 25 | same bot wall |
| Standard Chartered Spring Insight 2027 US | 2026-11-15 | 25 | first-party 10-21, "Posting End Date: 15/11/2026" |
| Fox Ad Sales Intern S2027 | 2027-01-10 | 81 | role file, not re-read |

JPM IB & Markets Insights (Markets, NYC Dec 4) is still `unverified`. Yello serves an empty JS shell, so the revisit moves to 10-24. Kenneth has to open it in a browser.

## Sweep

There was one net-new posting: Headlands Tech, "On Campus Event Application". It's a bare form with no event, date, school or eligibility, so it was killed with a role file recording the reason. There were 14 URL-drift lines. The three hard failures (Group One 403, Future Founders 403, Valiant 401) are all `watch` rows behind bot walls and none were demoted. The Old Mission board was unreachable.

## Packets

None were owed. Every `open` role scoring ≥70 already has a packet, and the 10 live roles without one all score below 70 by design. drafts.py: 34 pending, 0 approved.

## Gaps, stated plainly

- **Split:** 0 remote, 0 hybrid, 5 in-person. Both remote items were just submitted, and no dated, paid remote or hybrid role exists. The undated qualifiers (Kalshi GTM remote, Gemini x2 hybrid) are in the undated block with reviewed packets.
- **Claim check didn't run:** `cv_route.py claims` printed "could not load bin/resume" and checked nothing, so packet-vs-resume drift wasn't re-verified this pass. `prose` passed (0 disagreements) and `check` shows 0 missing.
- **drafts.py reports submitted=0** even though three role files carry `applied: 2026-10-20`. That submitted counter doesn't read `applied:`.
