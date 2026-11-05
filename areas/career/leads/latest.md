---
generated: 2026-11-04 23:25
tool: bin/career/sweep.py
class: C
---

# Career sweep - 2026-11-04

Deterministic, $0. **Hunter: read this before searching anything.** The web search is for what this sweep cannot see (own-portal employers: Citi, Two Sigma, Bridgewater, SIG, Optiver, Verition-style Greenhouse boards not yet in boards.json).

| boards | postings | student-relevant | not on board | **net-new today** | URL drift | CV missing | drafts pending | submitted |
|---|---|---|---|---|---|---|---|---|
| 55 | 6351 | 175 | 124 | **2** | 12 | 0 | 29 | 0 |


## 1. Net-new postings since the previous sweep (2026-11-01-boards.json)

**2 new** first-party posting(s). These are LEADS - the five-field gate still applies; read the posting for class year before scoring.

| Employer | Title | Location | URL |
|---|---|---|---|
| Figma | PhD Intern, Software Engineer - Interaction Design (2027) | San Francisco, CA • New York, NY | https://boards.greenhouse.io/figma/jobs/6241542004?gh_jid=6241542004 |
| IMC Trading | Research Analyst Intern - Summer 2027 | Chicago, United States | https://job-boards.eu.greenhouse.io/imc/jobs/4823946101 |

**Boards unreachable this run** (reported, not dropped):

```
  Old Mission                  greenhouse/oldmissioncapital  HTTPError
```

## 2. Apply-URL drift (12 need attention)

```
[MOVED] academy-securities-internship-interest-form. 200
[MOVED] barclays-fall-insights-day-2026.md           200
[FAIL ] citadel-securities-discover-us-2027.md       403
[MOVED] evercore-isi-equities-sales-trading-2028.md  200
[MOVED] evercore-wealth-management-summer-analyst-20 200
[FAIL ] future-founders-fellowship.md                RemoteDisconnected
[MOVED] gemini-prediction-markets-operations-intern- 200
[MOVED] gemini-product-management-intern-winter-2027 200
[FAIL ] melius-swe-intern-fall-winter-2026.md        404
[MOVED] point72-quantitative-developer-intern-s2027. 200
[MOVED] trillium-summer-2027-equity-trader-internshi 200
[FAIL ] valiant-big-undergraduate-stock-pitch-2027.m 401
```

A 403 is usually a bot wall. Open it in a real browser before demoting - the drop-dead date for 'does this exist' is short, the one for a deadline is not (les-00003).

## 3. Resume routing (ok 42 / missing 0 / review 2 / PDFs missing: none)

```
[REVIEW ] evercore-isi-equity-research-2028.md                 lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] gemini-prediction-markets-operations-intern-winter-2 lane=s-and-t      has=AI FOUNDER expect=S&T         (niche=st (bin/resume/learn.py))
```

## 4. Review drafts (`areas/career/drafts/README.md`)

- 29 live roles have a packet -> 29 draft files (0 changed this run)
- review: 29 pending / 0 approved; submitted: 0
- 14 live roles have NO packet yet - listed at the bottom of the index; hunter owes them
