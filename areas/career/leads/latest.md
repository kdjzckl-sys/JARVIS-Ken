---
generated: 2026-09-30 11:20
tool: bin/career/sweep.py
class: C
---

# Career sweep - 2026-09-30

Deterministic, $0. **Hunter: read this before searching anything.** The web search is for what this sweep cannot see (own-portal employers: Citi, Two Sigma, Bridgewater, SIG, Optiver, Verition-style Greenhouse boards not yet in boards.json).

| boards | postings | student-relevant | not on board | **net-new today** | URL drift | CV missing | drafts pending | submitted |
|---|---|---|---|---|---|---|---|---|
| 25 | 5860 | 123 | 108 | **2** | 6 | 0 | 29 | 0 |


## 1. Net-new postings since the previous sweep (2026-09-29-boards.json)

**2 new** first-party posting(s). These are LEADS - the five-field gate still applies; read the posting for class year before scoring.

| Employer | Title | Location | URL |
|---|---|---|---|
| Garda Capital Partners | Trading Assistant Intern | Wayzata, Minnesota, United States | https://job-boards.greenhouse.io/gardacp/jobs/4308947004 |
| Robinhood | Data Science Intern (Summer 2027) | Menlo Park, CA | https://boards.greenhouse.io/robinhood/jobs/8241738?t=gh_src=&gh_jid=8241738 |

## 2. Apply-URL drift (6 need attention)

```
[FAIL ] amex-sophomore-finance-nyc-2027.md           404
[FAIL ] future-founders-fellowship.md                403
[FAIL ] guidepoint-bd-intern-class-2028.md           TimeoutError
[FAIL ] point72-academy-coffee-chats-2029.md         TimeoutError
[FAIL ] point72-investment-services-internship-2027. TimeoutError
[FAIL ] point72-national-case-competition.md         TimeoutError
```

A 403 is usually a bot wall. Open it in a real browser before demoting - the drop-dead date for 'does this exist' is short, the one for a deadline is not (les-00003).

## 3. Resume routing (ok 40 / missing 0 / review 1 / PDFs missing: none)

```
[REVIEW ] bain-consulting-kickstart-2026.md                    lane=corp-dev     has=MASTER     expect=FINANCE     (profile.yml resume.variants[corp-dev])
```

## 4. Review drafts (`areas/career/drafts/README.md`)

- 29 live roles have a packet -> 29 draft files (29 changed this run)
- review: 29 pending / 0 approved; submitted: 0
- 12 live roles have NO packet yet - listed at the bottom of the index; hunter owes them
