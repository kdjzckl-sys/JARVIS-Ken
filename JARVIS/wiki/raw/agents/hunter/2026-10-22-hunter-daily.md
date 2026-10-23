---
agent: hunter
date: 2026-10-22
slug: hunter-daily
mode: scan
sourced: 1
packets: 0
submitted: 0
---

# Hunter daily, 2026-10-22

[scan mode] The queue holds, and all four dated deadlines were re-read first-party. Evercore's 11-15 close is confirmed again after three days behind a bot wall. TD is the only item inside 14 days, at **6 days** (closes Wed 10-28 11:59 PM ET; safe evening 10-27; ~15 min; the essay is already built).

## Deadlines (days from 10-22)

| Role | Close, first-party | Days | Read |
|---|---|---|---|
| TD Securities 2027 Invest in Success (Markets) | 2026-10-28 11:59 PM ET | **6** | Workday CXS R_1515362, canApply true |
| Evercore ISI 2028 Equities S&T, NY | 2026-11-15 | **24** | Oleeo opp 3260, clean render |
| Evercore 2028 M&A SA, NY Generalist | 2026-11-15 | **24** | Oleeo opp 3220, clean render |
| Standard Chartered Spring Insight 2027 US | 15/11/2026 | **24** | req 63952 |
| Fox Ad Sales Intern S2027 | 2027-01-10 | 80 | role file, not re-read |

Off the queue but closing soon: **Citi Career Insights: Meet the Business (Markets)** closes 10-24 (2 days). It's a watch item scoring 58 and a virtual info session, so no packet is owed. Register directly if wanted.

## Sweep and sourcing

- Net-new (sweep): Affirm "Analyst, Early Career (Full Stack)". **KILLED**: full-time, degree completion required by Aug 2027.
- Drift: 11 of 13 lines are MOVED-200 redirects on live pages (benign). Future Founders (403) and Valiant (401) are bot walls on `watch` rows, so not demoted. The Old Mission board was unreachable.
- Web: **Mizuho "2027 Sophomore Global Markets Summer Analyst Program – New York"** (lead only, on a uConnect demo domain: Dec 2028-Jun 2029 grad window, $100k annualized). Mizuho's Americas Workday board has no matching posting, so it's recorded `unverified` with no packet. It's worth a real-browser look at Mizuho's US campus page: if it verifies, it's a paid, real-cycle sophomore S&T seat that names his class. CRM: Chris Droussiotis is ex-Mizuho, a weak informational path only. HSBC: nothing current for US sophomores.

## Why the queue is five and not more

Every open role scoring ≥70 already has a packet (34 drafts pending review, 0 approved). The other 11 live roles without packets all score under 70 or are unverified. The split is 0 remote / 0 hybrid / 5 in-person against 50/25/25. The remote and hybrid qualifiers (Kalshi GTM, Gemini ×2) are undated and sit in the undated block with reviewed packets.

## Not done this pass

- 4 revisits due today weren't re-read: Thrive (84, watch, closes 12-01), Jefferies (unverified), Maxim, and Citi Career Insights. Each was pushed with a log line.
- `cv_route.py claims` failed for the 2nd day ("could not load bin/resume"), so packet claims weren't re-checked against the resume. `prose` showed 0 disagreements. `check` showed 0 MISSING. `queue_query --check` and `track_gate` passed.
