---
generated: 2026-11-04 03:25
tool: bin/career/sweep.py
class: C
---

# Career sweep - 2026-11-04

Deterministic, $0. **Hunter: read this before searching anything.** The web search is for what this sweep cannot see (own-portal employers: Citi, Two Sigma, Bridgewater, SIG, Optiver, Verition-style Greenhouse boards not yet in boards.json).

| boards | postings | student-relevant | not on board | **net-new today** | URL drift | CV missing | drafts pending | submitted |
|---|---|---|---|---|---|---|---|---|
| 55 | 6336 | 174 | 127 | **4** | 17 | 0 | 30 | 0 |


## 1. Net-new postings since the previous sweep (2026-11-01-boards.json)

**4 new** first-party posting(s). These are LEADS - the five-field gate still applies; read the posting for class year before scoring.

| Employer | Title | Location | URL |
|---|---|---|---|
| Anthropic | Marketing Lead, Claude Frontier Academy | San Francisco, CA | New York City, NY | https://job-boards.greenhouse.io/anthropic/jobs/5467561008 |
| Geneva Trading | C++ Developer (Intern)  | Chicago Office | https://job-boards.greenhouse.io/genevatrading/jobs/5242063007 |
| Vatic Labs | AI Research Internship (Summer 2027) | New York | https://job-boards.greenhouse.io/vaticlabs/jobs/7205954 |
| Voleon | Research Intern | Berkeley, CA | https://jobs.ashbyhq.com/voleon/e182a100-56cb-4949-9f33-3c26786b41d9 |

**Boards unreachable this run** (reported, not dropped):

```
  Old Mission                  greenhouse/oldmissioncapital  HTTPError
```

## 2. Apply-URL drift (17 need attention)

```
[MOVED] academy-securities-internship-interest-form. 200
[MOVED] barclays-fall-insights-day-2026.md           200
[FAIL ] citadel-securities-discover-us-2027.md       403
[MOVED] evercore-isi-equities-sales-trading-2028.md  200
[MOVED] evercore-wealth-management-summer-analyst-20 200
[FAIL ] future-founders-fellowship.md                RemoteDisconnected
[MOVED] gemini-prediction-markets-operations-intern- 200
[MOVED] gemini-product-management-intern-winter-2027 200
[MOVED] geneva-trading-quant-trading-internship-s202 200
[MOVED] maven-securities-trader-summer-internship-ch 200
[FAIL ] melius-swe-intern-fall-winter-2026.md        404
[MOVED] point72-quantitative-developer-intern-s2027. 200
[MOVED] quantbot-data-trading-analyst-summer-intern- 200
[MOVED] quantbot-quant-researcher-intern-2027-ny.md  200
[MOVED] trillium-summer-2027-equity-trader-internshi 200
[FAIL ] valiant-big-undergraduate-stock-pitch-2027.m 401
[MOVED] virtu-quantitative-researcher-intern-2027.md 200
```

A 403 is usually a bot wall. Open it in a real browser before demoting - the drop-dead date for 'does this exist' is short, the one for a deadline is not (les-00003).

## 3. Resume routing (ok 43 / missing 0 / review 2 / PDFs missing: none)

```
[REVIEW ] evercore-isi-equity-research-2028.md                 lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] gemini-prediction-markets-operations-intern-winter-2 lane=s-and-t      has=AI FOUNDER expect=S&T         (niche=st (bin/resume/learn.py))
```

## 4. Review drafts (`areas/career/drafts/README.md`)

- 30 live roles have a packet -> 30 draft files (30 changed this run)
- review: 30 pending / 0 approved; submitted: 0
- 13 live roles have NO packet yet - listed at the bottom of the index; hunter owes them
