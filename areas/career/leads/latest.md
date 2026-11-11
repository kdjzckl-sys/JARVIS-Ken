---
generated: 2026-11-11 18:05
tool: bin/career/sweep.py
class: C
---

# Career sweep - 2026-11-11

Deterministic, $0. **Hunter: read this before searching anything.** The web search is for what this sweep cannot see (own-portal employers: Citi, Two Sigma, Bridgewater, SIG, Optiver, Verition-style Greenhouse boards not yet in boards.json).

| boards | postings | student-relevant | not on board | **net-new today** | URL drift | CV missing | drafts pending | submitted |
|---|---|---|---|---|---|---|---|---|
| 55 | 6309 | 178 | 127 | **3** | 15 | 0 | 34 | 0 |


## 1. Net-new postings since the previous sweep (2026-11-10-boards.json)

**3 new** first-party posting(s). These are LEADS - the five-field gate still applies; read the posting for class year before scoring.

| Employer | Title | Location | URL |
|---|---|---|---|
| Brex | Software Engineer, Intern  (Summer 2027) | San Francisco, California, United States | https://www.brex.com/careers/8936403002?gh_jid=8936403002 |
| Notion | Product Design Intern (Summer 2027) | New York, New York | https://jobs.ashbyhq.com/notion/ea6f01b1-dda2-4b0f-b351-d3e7c5e9c9e9 |
| Robinhood | People Partner Intern (Summer 2027) | New York, NY | https://boards.greenhouse.io/robinhood/jobs/8197614?t=gh_src=&gh_jid=8197614 |

**Boards unreachable this run** (reported, not dropped):

```
  Old Mission                  greenhouse/oldmissioncapital  HTTPError
```

## 2. Apply-URL drift (15 need attention)

```
[MOVED] academy-securities-internship-interest-form. 200
[MOVED] barclays-fall-insights-day-2026.md           200
[MOVED] bridgewater-investment-associate-intern-2027 200
[FAIL ] citadel-securities-discover-us-2027.md       403
[MOVED] evercore-isi-equities-sales-trading-2028.md  200
[MOVED] evercore-wealth-management-summer-analyst-20 200
[FAIL ] future-founders-fellowship.md                202
[MOVED] gemini-prediction-markets-operations-intern- 200
[MOVED] gemini-product-management-intern-winter-2027 200
[FAIL ] melius-swe-intern-fall-winter-2026.md        404
[MOVED] point72-quantitative-developer-intern-s2027. 200
[FAIL ] traders-at-berkeley-berkeley-trading-competi 401
[FAIL ] traders-at-mit-intercollegiate-trading-compe 401
[MOVED] trillium-summer-2027-equity-trader-internshi 200
[FAIL ] valiant-big-undergraduate-stock-pitch-2027.m 401
```

A 403 is usually a bot wall. Open it in a real browser before demoting - the drop-dead date for 'does this exist' is short, the one for a deadline is not (les-00003).

## 3. Resume routing (ok 56 / missing 0 / review 9 / PDFs missing: none)

```
[REVIEW ] bbva-2027-corporate-credit-risk-summer-internship-ny lane=fit-other    has=FINANCE    expect=MASTER      (profile.yml resume.variants[default])
[REVIEW ] blackrock-2027-summer-internship-program-amers.md    lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (profile.yml resume.variants[s-and-t])
[REVIEW ] bnp-paribas-2028-summer-analyst-global-markets-equit lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] de-shaw-fundamental-research-analyst-intern-2027.md  lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (profile.yml resume.variants[s-and-t])
[REVIEW ] evercore-isi-equity-research-2028.md                 lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] gemini-prediction-markets-operations-intern-winter-2 lane=s-and-t      has=AI FOUNDER expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] invesco-investments-intern-ifi-emerging-markets-s202 lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] pimco-private-strategies-analyst-special-situations- lane=fit-other    has=BUYSIDE-SELLSIDE expect=FINANCE     (fit-other finance-titled override (resume README: FINANCE for banking/analyst seats))
[REVIEW ] tudor-summer-internship-2027-revenue-infrastructure. lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (profile.yml resume.variants[s-and-t])
```

## 4. Review drafts (`areas/career/drafts/README.md`)

- 34 live roles have a packet -> 34 draft files (34 changed this run)
- review: 34 pending / 0 approved; submitted: 0
- 24 live roles have NO packet yet - listed at the bottom of the index; hunter owes them
