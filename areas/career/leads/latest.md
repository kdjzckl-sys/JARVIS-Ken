---
generated: 2026-11-20 20:11
tool: bin/career/sweep.py
class: C
---

# Career sweep - 2026-11-20

Deterministic, $0. **Hunter: read this before searching anything.** The web search is for what this sweep cannot see (own-portal employers: Citi, Two Sigma, Bridgewater, SIG, Optiver, Verition-style Greenhouse boards not yet in boards.json).

| boards | postings | student-relevant | not on board | **net-new today** | URL drift | CV missing | drafts pending | submitted |
|---|---|---|---|---|---|---|---|---|
| 55 | 6245 | 164 | 117 | **1** | 10 | 0 | 33 | 0 |


## 1. Net-new postings since the previous sweep (2026-11-18-boards.json)

**1 new** first-party posting(s). These are LEADS - the five-field gate still applies; read the posting for class year before scoring.

| Employer | Title | Location | URL |
|---|---|---|---|
| Databricks | PhD GenAI Research Scientist Intern | San Francisco, California | https://databricks.com/company/careers/open-positions/job?gh_jid=7011263002 |

**Boards unreachable this run** (reported, not dropped):

```
  Old Mission                  greenhouse/oldmissioncapital  HTTPError
```

## 2. Apply-URL drift (10 need attention)

```
[FAIL ] akuna-capital-trading-sneak-peek-weeks-2027. 404
[FAIL ] blackstone-bxpe-summer-analyst-2027.md       429
[FAIL ] citadel-securities-discover-us-2027.md       403
[FAIL ] future-founders-fellowship.md                RemoteDisconnected
[FAIL ] rbc-2027-global-markets-summer-analyst-origi 429
[MOVED] robinhood-corporate-finance-intern-s2027.md  200
[FAIL ] state-street-markets-rising-junior-summer-20 429
[FAIL ] traders-at-berkeley-berkeley-trading-competi 401
[FAIL ] traders-at-mit-intercollegiate-trading-compe 401
[FAIL ] valiant-big-undergraduate-stock-pitch-2027.m 401
```

A 403 is usually a bot wall. Open it in a real browser before demoting - the drop-dead date for 'does this exist' is short, the one for a deadline is not (les-00003).

## 3. Resume routing (ok 45 / missing 0 / review 9 / PDFs missing: none)

```
[REVIEW ] bbva-2027-corporate-credit-risk-summer-internship-ny lane=fit-other    has=FINANCE    expect=MASTER      (profile.yml resume.variants[default])
[REVIEW ] blackrock-2027-summer-internship-program-amers.md    lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (profile.yml resume.variants[s-and-t])
[REVIEW ] bnp-paribas-2028-summer-analyst-global-markets-equit lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] de-shaw-fundamental-research-analyst-intern-2027.md  lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (profile.yml resume.variants[s-and-t])
[REVIEW ] dtcc-model-risk-management-intern-2027.md            lane=fit-other    has=FINANCE    expect=MASTER      (profile.yml resume.variants[default])
[REVIEW ] invesco-investments-intern-ifi-emerging-markets-s202 lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] pimco-private-strategies-analyst-special-situations- lane=fit-other    has=BUYSIDE-SELLSIDE expect=FINANCE     (fit-other finance-titled override (resume README: FINANCE for banking/analyst seats))
[REVIEW ] robinhood-corporate-finance-intern-s2027.md          lane=corp-dev     has=FINANCE    expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] tudor-summer-internship-2027-revenue-infrastructure. lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (profile.yml resume.variants[s-and-t])
```

## 4. Review drafts (`areas/career/drafts/README.md`)

- 33 live roles have a packet -> 33 draft files (33 changed this run)
- review: 33 pending / 0 approved; submitted: 0
- 13 live roles have NO packet yet - listed at the bottom of the index; hunter owes them
