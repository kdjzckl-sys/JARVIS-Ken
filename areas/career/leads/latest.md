---
generated: 2026-10-23 11:53
tool: bin/career/sweep.py
class: C
---

# Career sweep - 2026-10-23

Deterministic, $0. **Hunter: read this before searching anything.** The web search is for what this sweep cannot see (own-portal employers: Citi, Two Sigma, Bridgewater, SIG, Optiver, Verition-style Greenhouse boards not yet in boards.json).

| boards | postings | student-relevant | not on board | **net-new today** | URL drift | CV missing | drafts pending | submitted |
|---|---|---|---|---|---|---|---|---|
| 55 | 6307 | 173 | 135 | **3** | 14 | 0 | 34 | 0 |


## 1. Net-new postings since the previous sweep (2026-10-22-boards.json)

**3 new** first-party posting(s). These are LEADS - the five-field gate still applies; read the posting for class year before scoring.

| Employer | Title | Location | URL |
|---|---|---|---|
| Databricks | Data Science Intern (2027 Start) | Mountain View, California; San Francisco | https://databricks.com/company/careers/open-positions/job?gh_jid=6866538002 |
| OpenAI | Academy Partnerships, Global Affairs | San Francisco | https://jobs.ashbyhq.com/openai/04bdc05a-de4b-4fc3-9520-714018f25c76 |
| Stripe | Software Engineer, New Grad | Taiwan | https://stripe.com/jobs/search?gh_jid=8202299 |

**Boards unreachable this run** (reported, not dropped):

```
  Old Mission                  greenhouse/oldmissioncapital  HTTPError
```

## 2. Apply-URL drift (14 need attention)

```
[MOVED] academy-securities-internship-interest-form. 200
[MOVED] barclays-fall-insights-day-2026.md           200
[MOVED] evercore-isi-equities-sales-trading-2028.md  200
[MOVED] evercore-summer-analyst-2028.md              200
[MOVED] evercore-wealth-management-summer-analyst-20 200
[FAIL ] future-founders-fellowship.md                403
[MOVED] gemini-prediction-markets-operations-intern- 200
[MOVED] gemini-product-management-intern-winter-2027 200
[MOVED] geneva-trading-quant-trading-internship-s202 200
[MOVED] point72-quantitative-developer-intern-s2027. 200
[MOVED] quantbot-data-trading-analyst-summer-intern- 200
[MOVED] quantbot-quant-researcher-intern-2027-ny.md  200
[MOVED] trillium-summer-2027-equity-trader-internshi 200
[FAIL ] valiant-big-undergraduate-stock-pitch-2027.m 401
```

A 403 is usually a bot wall. Open it in a real browser before demoting - the drop-dead date for 'does this exist' is short, the one for a deadline is not (les-00003).

## 3. Resume routing (ok 45 / missing 0 / review 3 / PDFs missing: none)

```
[REVIEW ] gemini-prediction-markets-operations-intern-winter-2 lane=s-and-t      has=AI FOUNDER expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] jefferies-global-markets-insight-day-sophomore.md    lane=s-and-t      has=FINANCE    expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] jpmorganchase-ib-markets-insights-markets-nyc-2026-1 lane=s-and-t      has=S&T        expect=IB          (niche=ib (bin/resume/learn.py))
```

## 4. Review drafts (`areas/career/drafts/README.md`)

- 34 live roles have a packet -> 34 draft files (34 changed this run)
- review: 34 pending / 0 approved; submitted: 0
- 11 live roles have NO packet yet - listed at the bottom of the index; hunter owes them
