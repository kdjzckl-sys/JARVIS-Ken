---
agent: hunter
date: 2026-11-12
mode: scan + packet
slug: hunter-daily
---

# Hunter daily, 2026-11-12 (Thursday)

**Bottom line.** The queue holds the same five, now 1 to 4 days out: Dow Jones 1d (last safe evening is today), Evercore ISI S&T 3d, Evercore ISI ER 3d, Standard Chartered 3d, SIG 4d (estimated). The new item that matters is **RBC 2028 Global Markets S&T Summer Analyst, New York (88)**. It reads *"entering the final year upon completion of the program"*, which makes it his actual Summer 2028 cycle, not a rehearsal. It closes 2027-01-01 and is packeted and reviewed, so it takes slot 1 once these five clear on 11-16. This pass built 7 packets, and no open role scoring 70+ is left without one.

## (0) Sweep
0 net-new across 55 boards and 6,315 postings, with Old Mission unreachable. There were 16 drift lines, all resolved:
- 7 URL moves fixed to the same posting: Academy, Evercore WM, Gemini x2, Point72 QD, Trillium, Barclays (URL only, already applied).
- Evercore ISI S&T: apply_url updated to the same opp 3260; the old link carried a stale session token.
- 2 closed: Bridgewater IA 2027 (Greenhouse 404, sibling 404 too), and Melius, which was already closed but still swept because its status was quoted.
- 3 login/bot walls kept as is, not evidence of closure: Citadel Securities 403, MIT and Valiant Google Forms.
- 2 transient: Future Founders, Palantir (live on retry).

## (A) Deadlines, re-read first-party
- Dow Jones: "Application Deadline: November 13, 2026", canApply true.
- Citi Markets S&T SA: "Anticipated Posting Close Date: Nov 13, 2026" (outside the cap, 46).
- Evercore ISI 3260/3262: "close November 15, 2026".
- Standard Chartered: "Posting End Date: 15/11/2026".
- SIG 11259: still no date; siblings 11148 and 11491 say "Applications will close November 16, 2026".
- Thrive: "December 11, 2026".
- Fox: "January 10, 2027".
- Berkeley: "December 6, 2026 at 11:59 PM PST".

Nothing moved. Deutsche Bank Develop has passed its 11-04 close and is now closed.

Nine overdue revisits were actioned:
- Promoted: New York Life BS&O (unverified to open 70; closes 12-31).
- Killed: RBC Sophomore Insights (no window after October; RBC posted the 2028 seat instead).
- Closed: Nasdaq IA intern (req pulled from Nasdaq's own board).
- Re-dated: UChicago (rescored 66), Point72 Academy, SEO, Tower Ventures, Maxim, Tulane.

## (B) Sourced: 1
RBC 2028 Capital Markets, Global Markets S&T Summer Analyst, req R-0000191757, "$110,000", "Application Deadline: 2027-01-01". It was read via Workday CXS, so it's first-party.

## (C) Packets: 7
| Role | Score | Close | CV | ATS | Reviewer |
|---|---|---|---|---|---|
| RBC 2028 GM S&T SA | 88 | 2027-01-01 | S&T | pass | ran, revised once |
| BBVA GTB Advisory Data & AI | 82 | none stated | AI FOUNDER | pass | ran, revised once |
| Bridgewater IA Intern 2028 | 78 | none stated | BUYSIDE-SELLSIDE | pass | ran, revised once (one overreach cut) |
| Traders at Berkeley Competition | 76 | 2026-12-06 | S&T | pass | ran, revised once |
| BBVA Structured Trade Finance | 70 | none stated | FINANCE | pass | ran, revised once (M&A-as-credit framing cut) |
| Brownstone (rebuild) | 70 | rolling | S&T | pass | ran, revised once |
| New York Life BS&O | 70 | 2026-12-31 | MASTER | pass | **not run**, so not queue-eligible until reviewed |

None of the reviewer passes found an invented number. Each defect they did find was framing that stretched past the page, and each one was cut.

## Resume drift, found and fixed
Kenneth changed `bin/resume/content.py` at 11:10 today: every variant to "GPA: 3.9 / 4.0", with "Expected May 2029" off the page. Only MASTER had been rebuilt, so every other PDF and 23+ live packets still said 3.8. Hunter re-ran `fit.py`, and all seven base PDFs now print 3.9 on one page. The GPA lines in every open packet are aligned, and so is the queue. **Eleven tailored PDFs still print 3.8**, including S&T (Evercore ISI), S&T (RBC GM 2028), BBVA GTB and DATA & AI (BBVA GTB). Attach the base variant until they're regenerated.

## Kills and closures this pass (les-00007: reasons logged)
- RBC Sophomore Insights: killed, no window after October.
- Nasdaq IA: closed, req pulled.
- Deutsche Bank Develop: closed, past 11-04.
- Bridgewater IA 2027: closed, Greenhouse 404.
- Bridgewater Macro Investing Immersion and Macro Research in Markets Immersion: killed by the track gate (S&T-only rule, no `track_call_by`). Revivable by OUTCRY or Kenneth. The Immersion is reached through the IA 2028 application anyway.

## Lanes, honestly
S&T now has live, eligible work: RBC 2028 is his cycle. Remote-paid is still empty. The constraint is still submission, not supply: 40 live packets and 4 submitted (the drafts index count; the board has 11 marked applied overall).

## Gates
- cv_route check: missing 0, review 15 (deliberate).
- prose: 2 flags, both deliberate. The BBVA packets name the wrong-PDF swap on the 11-11 Review page.
- claims: the loader is still broken ("could not load bin/resume"). Hunter's own pdftotext GPA scan stands in for it.
- track_gate: 0.
- queue_query --check: PASS.
- drafts.py: 40 live with packet, 36 pending review.
