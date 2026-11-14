---
generated: 2026-11-13 21:20
tool: bin/career/sweep.py
class: C
---

# Career sweep - 2026-11-13

Deterministic, $0. **Hunter: read this before searching anything.** The web search is for what this sweep cannot see (own-portal employers: Citi, Two Sigma, Bridgewater, SIG, Optiver, Verition-style Greenhouse boards not yet in boards.json).

| boards | postings | student-relevant | not on board | **net-new today** | URL drift | CV missing | drafts pending | submitted |
|---|---|---|---|---|---|---|---|---|
| 55 | 6330 | 175 | 126 | **3** | 12 | 0 | 36 | 4 |


## 1. Net-new postings since the previous sweep (2026-11-12-boards.json)

**3 new** first-party posting(s). These are LEADS - the five-field gate still applies; read the posting for class year before scoring.

| Employer | Title | Location | URL |
|---|---|---|---|
| Point72 | Quantitative Developer Intern | New York | https://boards.greenhouse.io/point72/jobs/7609197002?gh_jid=7609197002 |
| Ramp | Risk Strategy Intern | New York, NY (HQ) | https://jobs.ashbyhq.com/ramp/b87e898f-8d8b-447d-b3d5-9073ccf7d109 |
| Robinhood | Corporate Finance Intern (Summer 2027) | New York, NY | https://boards.greenhouse.io/robinhood/jobs/8357464?t=gh_src=&gh_jid=8357464 |

**Boards unreachable this run** (reported, not dropped):

```
  Old Mission                  greenhouse/oldmissioncapital  HTTPError
```

## 2. Apply-URL drift (12 need attention)

```
[FAIL ] blackstone-bxpe-summer-analyst-2027.md       521
[FAIL ] broadridge-business-internship-summer-2027.m 521
[FAIL ] citadel-securities-discover-us-2027.md       403
[FAIL ] citi-markets-sales-trading-summer-analyst-20 521
[FAIL ] dow-jones-b2b-sales-intern-s2027.md          521
[FAIL ] future-founders-fellowship.md                RemoteDisconnected
[FAIL ] houlihan-lokey-corp-dev.md                   521
[FAIL ] standard-chartered-insight-program.md        404
[FAIL ] state-street-markets-rising-junior-summer-20 521
[FAIL ] traders-at-berkeley-berkeley-trading-competi 401
[FAIL ] traders-at-mit-intercollegiate-trading-compe 401
[FAIL ] valiant-big-undergraduate-stock-pitch-2027.m 401
```

A 403 is usually a bot wall. Open it in a real browser before demoting - the drop-dead date for 'does this exist' is short, the one for a deadline is not (les-00003).

## 3. Resume routing (ok 55 / missing 0 / review 9 / PDFs missing: none)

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

- 40 live roles have a packet -> 40 draft files (40 changed this run)
- review: 36 pending / 4 approved; submitted: 4
- 17 live roles have NO packet yet - listed at the bottom of the index; hunter owes them
