---
generated: 2026-10-27 06:31
tool: bin/career/sweep.py
class: C
---

# Career sweep - 2026-10-27

Deterministic, $0. **Hunter: read this before searching anything.** The web search is for what this sweep cannot see (own-portal employers: Citi, Two Sigma, Bridgewater, SIG, Optiver, Verition-style Greenhouse boards not yet in boards.json).

| boards | postings | student-relevant | not on board | **net-new today** | URL drift | CV missing | drafts pending | submitted |
|---|---|---|---|---|---|---|---|---|
| 55 | 6272 | 170 | 132 | **2** | 17 | 0 | 37 | 0 |


## 1. Net-new postings since the previous sweep (2026-10-26-boards.json)

**2 new** first-party posting(s). These are LEADS - the five-field gate still applies; read the posting for class year before scoring.

| Employer | Title | Location | URL |
|---|---|---|---|
| Aquatic Capital Management | Software Engineer, Early Career | Chicago; New York | https://job-boards.greenhouse.io/aquaticcapitalmanagement/jobs/8489226002 |
| Jump Trading | Campus Quantitative Researcher | Trading Team PhD/Postdoc (Full-Time) | New York | https://www.jumptrading.com/hr/job?gh_jid=8209424 |

**Boards unreachable this run** (reported, not dropped):

```
  Old Mission                  greenhouse/oldmissioncapital  HTTPError
```

## 2. Apply-URL drift (17 need attention)

```
[MOVED] academy-securities-internship-interest-form. 200
[MOVED] barclays-fall-insights-day-2026.md           200
[MOVED] evercore-isi-equities-sales-trading-2028.md  200
[MOVED] evercore-summer-analyst-2028.md              200
[MOVED] evercore-wealth-management-summer-analyst-20 200
[MOVED] garda-credit-trading-analyst-intern-s2027.md 200
[MOVED] garda-mortgages-trading-analyst-intern-s2027 200
[MOVED] garda-rates-trading-analyst-intern-s2027.md  200
[MOVED] gemini-prediction-markets-operations-intern- 200
[MOVED] gemini-product-management-intern-winter-2027 200
[MOVED] geneva-trading-quant-trading-internship-s202 200
[FAIL ] melius-swe-intern-fall-winter-2026.md        404
[MOVED] point72-quantitative-developer-intern-s2027. 200
[MOVED] quantbot-data-trading-analyst-summer-intern- 200
[MOVED] quantbot-quant-researcher-intern-2027-ny.md  200
[MOVED] trillium-summer-2027-equity-trader-internshi 200
[FAIL ] valiant-big-undergraduate-stock-pitch-2027.m 401
```

A 403 is usually a bot wall. Open it in a real browser before demoting - the drop-dead date for 'does this exist' is short, the one for a deadline is not (les-00003).

## 3. Resume routing (ok 49 / missing 0 / review 3 / PDFs missing: none)

```
[REVIEW ] gemini-prediction-markets-operations-intern-winter-2 lane=s-and-t      has=AI FOUNDER expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] jefferies-global-markets-insight-day-sophomore.md    lane=s-and-t      has=FINANCE    expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] jpmorganchase-ib-markets-insights-markets-nyc-2026-1 lane=s-and-t      has=S&T        expect=IB          (niche=ib (bin/resume/learn.py))
```

## 4. Review drafts (`areas/career/drafts/README.md`)

- 37 live roles have a packet -> 37 draft files (0 changed this run)
- review: 37 pending / 0 approved; submitted: 0
- 11 live roles have NO packet yet - listed at the bottom of the index; hunter owes them
