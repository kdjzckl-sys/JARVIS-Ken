---
generated: 2026-11-21 15:20
tool: bin/career/sweep.py
class: C
---

# Career sweep - 2026-11-21

Deterministic, $0. **Hunter: read this before searching anything.** The web search is for what this sweep cannot see (own-portal employers: Citi, Two Sigma, Bridgewater, SIG, Optiver, Verition-style Greenhouse boards not yet in boards.json).

| boards | postings | student-relevant | not on board | **net-new today** | URL drift | CV missing | drafts pending | submitted |
|---|---|---|---|---|---|---|---|---|
| 55 | 6243 | 164 | 115 | **0** | 19 | 0 | 47 | 0 |


## 1. Net-new postings since the previous sweep (2026-11-20-boards.json)

None. 6243 postings seen across 55 boards; 164 student-relevant; 115 not yet on the board (all already seen yesterday).

**Boards unreachable this run** (reported, not dropped):

```
  Old Mission                  greenhouse/oldmissioncapital  HTTPError
```

## 2. Apply-URL drift (19 need attention)

```
[MOVED] akuna-capital-trading-sneak-peek-weeks-2027. 200
[FAIL ] alliancebernstein-private-wealth-summer-inte 429
[FAIL ] blackstone-bxpe-summer-analyst-2027.md       429
[FAIL ] citadel-securities-discover-us-2027.md       403
[FAIL ] citadel-securities-spark-us-2027.md          403
[FAIL ] citi-markets-quantitative-analysis-summer-an 429
[FAIL ] future-founders-fellowship.md                RemoteDisconnected
[MOVED] jane-street-fundamental-research-analyst-int 200
[MOVED] mongodb-ai-and-people-transformation-intern- 200
[FAIL ] rbc-2027-global-markets-summer-analyst-origi 429
[FAIL ] rbc-2028-capital-markets-global-markets-sale 429
[FAIL ] rbc-2028-global-markets-summer-associate-equ 429
[MOVED] robinhood-corporate-finance-intern-s2027.md  200
[FAIL ] state-street-markets-rising-junior-summer-20 429
[FAIL ] stevens-high-frequency-trading-competition-2 401
[MOVED] toast-business-development-representative-re 200
[FAIL ] traders-at-berkeley-berkeley-trading-competi 401
[FAIL ] traders-at-mit-intercollegiate-trading-compe 401
[FAIL ] valiant-big-undergraduate-stock-pitch-2027.m 401
```

A 403 is usually a bot wall. Open it in a real browser before demoting - the drop-dead date for 'does this exist' is short, the one for a deadline is not (les-00003).

## 3. Resume routing (ok 89 / missing 0 / review 10 / PDFs missing: none)

```
[REVIEW ] bbva-2027-corporate-credit-risk-summer-internship-ny lane=fit-other    has=FINANCE    expect=MASTER      (profile.yml resume.variants[default])
[REVIEW ] blackrock-2027-summer-internship-program-amers.md    lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (profile.yml resume.variants[s-and-t])
[REVIEW ] bnp-paribas-2028-summer-analyst-global-markets-equit lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] de-shaw-fundamental-research-analyst-intern-2027.md  lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (profile.yml resume.variants[s-and-t])
[REVIEW ] dtcc-model-risk-management-intern-2027.md            lane=fit-other    has=FINANCE    expect=MASTER      (profile.yml resume.variants[default])
[REVIEW ] invesco-investments-intern-ifi-emerging-markets-s202 lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] pimco-private-strategies-analyst-special-situations- lane=fit-other    has=BUYSIDE-SELLSIDE expect=FINANCE     (fit-other finance-titled override (resume README: FINANCE for banking/analyst seats))
[REVIEW ] rbc-2028-global-markets-summer-associate-equity-rese lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] robinhood-corporate-finance-intern-s2027.md          lane=corp-dev     has=FINANCE    expect=S&T         (niche=st (bin/resume/learn.py))
[REVIEW ] tudor-summer-internship-2027-revenue-infrastructure. lane=s-and-t      has=BUYSIDE-SELLSIDE expect=S&T         (profile.yml resume.variants[s-and-t])
```

## 4. Review drafts (`areas/career/drafts/README.md`)

- 47 live roles have a packet -> 47 draft files (0 changed this run)
- review: 47 pending / 0 approved; submitted: 0
- 42 live roles have NO packet yet - listed at the bottom of the index; hunter owes them
