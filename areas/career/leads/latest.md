---
generated: 2026-11-06 17:10
tool: bin/career/sweep.py
class: C
---

# Career sweep - 2026-11-06

Deterministic, $0. **Hunter: read this before searching anything.** The web search is for what this sweep cannot see (own-portal employers: Citi, Two Sigma, Bridgewater, SIG, Optiver, Verition-style Greenhouse boards not yet in boards.json).

| boards | postings | student-relevant | not on board | **net-new today** | URL drift | CV missing | drafts pending | submitted |
|---|---|---|---|---|---|---|---|---|
| 55 | 6344 | 181 | 134 | **13** | 12 | 0 | 33 | 0 |


## 1. Net-new postings since the previous sweep (2026-11-05-boards.json)

**13 new** first-party posting(s). These are LEADS - the five-field gate still applies; read the posting for class year before scoring.

| Employer | Title | Location | URL |
|---|---|---|---|
| IMC Trading | Quant Performance Engineer Intern - Summer 2027 | Chicago, United States | https://job-boards.eu.greenhouse.io/imc/jobs/4842595101 |
| Keyrock | DeFi Quant Research Intern (Digital Assets Market Making) - Brussels   | Brussels | https://jobs.ashbyhq.com/Keyrock/4cae20e0-f315-4ccb-aa8e-df0e87969313 |
| Keyrock | DeFi Quant Trader Intern (Credit) - Brussels | Brussels | https://jobs.ashbyhq.com/Keyrock/6b46ce15-7e6b-4213-9eb4-41cc64577e24 |
| Keyrock | Innovation Quant Developer Intern (DeFi/Corporate Development) - Brussels | Brussels | https://jobs.ashbyhq.com/Keyrock/d2d0a311-b102-4fda-b537-1a8e926b55c7 |
| Keyrock | Quantitative Analyst Intern (Digital Assets Market Making - HFT) - Brussels | Brussels | https://jobs.ashbyhq.com/Keyrock/2665c2ed-9131-46d9-9a05-564e7a719d33 |
| Notion | Software Engineering Intern, Frontend (Summer 2027) | New York, New York | https://jobs.ashbyhq.com/notion/43ffba97-b64a-4c6a-ac13-c803253c9413 |
| Notion | Software Engineering Intern, iOS (Summer 2027) | New York, New York | https://jobs.ashbyhq.com/notion/27090d0f-07d3-419b-adaa-837b5e22f947 |
| Perplexity | Member of Technical Staff (New Grad) | San Francisco | https://jobs.ashbyhq.com/Perplexity/5a4cec8b-5688-497c-a5ec-884f75d09511 |
| Perplexity | Member of Technical Staff, AI Products (Early Career - Industry) | San Francisco | https://jobs.ashbyhq.com/Perplexity/daa9120e-94ff-46e0-b4bd-4d2d290cb409 |
| Perplexity | Perplexity Research Fellowship | San Francisco | https://jobs.ashbyhq.com/Perplexity/ab076e26-adf1-414f-a006-7b1bdc9247c8 |
| Ramp | University Grad | Customer Experience Associate | New York, NY (HQ) | https://jobs.ashbyhq.com/ramp/fc971889-db1d-4a20-a25e-f282f9296936 |
| Stripe | Controllership Intern | Seattle, WA | https://stripe.com/jobs/search?gh_jid=8357739 |
| Stripe | Product Design Intern | San Francisco, Seattle, New York City | https://stripe.com/jobs/search?gh_jid=8332681 |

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

## 3. Resume routing (ok 45 / missing 0 / review 2 / PDFs missing: none)

```
[REVIEW ] evercore-isi-equity-research-2028.md                 lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] gemini-prediction-markets-operations-intern-winter-2 lane=s-and-t      has=AI FOUNDER expect=S&T         (niche=st (bin/resume/learn.py))
```

## 4. Review drafts (`areas/career/drafts/README.md`)

- 33 live roles have a packet -> 33 draft files (33 changed this run)
- review: 33 pending / 0 approved; submitted: 0
- 13 live roles have NO packet yet - listed at the bottom of the index; hunter owes them
