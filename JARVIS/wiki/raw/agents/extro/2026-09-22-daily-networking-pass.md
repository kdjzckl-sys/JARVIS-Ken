---
agent: extro
mode: weekly
date: 2026-09-25
network: mixed
people_count: 70
top_priority: Christopher Bracco — MD, Head of Institutional FX Sales, Santander (warm, spoke 2026-01-06; Santander sophomore window closes end of October)
---

# Daily networking pass — 2026-09-25

**Gone-quiet audit: 69 named · rewritten 3 · re-dated 7 · sourced 1 · drafted 4 · sent nothing.**

Private to Kenneth. Do not surface any name below outside this brief.

This pass overwrites the 2026-09-22 brief. That brief reported "55 overdue, all drafted" as one
count. This one names every overdue contact and says which touchpoint failed, taken from each
contact's own file.

---

## 1. Gone quiet — named, per contact

**Scope.** Every file in `areas/network/contacts/` with `next_touch` before 2026-09-25, parsed
from frontmatter on disk at the start of the pass (284 files). **69 contacts qualify, not the 55
carried in `state.md` on 09-22**, which is 14 more. **None of the 69 has a logged send after its
due date.** `first_touch` is empty on 65 of them. On the other 4 (Bracco, Rizzo, R. McNeilly,
Savastano) `last_touch` falls before `next_touch`. The outbox receipt log
(`outbox/st-emails.receipt.jsonl`) shows Gmail *drafts* saved for Clancy and J. Bracco on
2026-09-15. It shows no sends. Nothing was treated as sent unless a file or receipt says so.

### Failure-class breakdown

| Class | Definition | Count | Share | Who (short) |
|---|---|---|---|---|
| **1** | Drafted, never sent. Kenneth-side send gap: draft on file, `first_touch: ""` | **42** | 61% | Traub, Gildea, Russo, Kirkos, Ndoro … (table rows 1–42) |
| **2** | Sent, no reply past cadence | **2** | 3% | Rizzo, R. McNeilly. Both unanswered 2026-02-28 check-ins, **209 days** |
| **3** | Blocked by unmet prerequisite | **21** | 30% | 7 `routed`, 4 `pattern`, 5 `none`, plus 5 named prerequisites (Figueroa, Sirotkin, Dyer, Chen, D. Lee) |
| **4** | Hook expired | **2** | 3% | Liberatore (FIASI "Sept 25" panel), Droussiotis (email hook died 09-08) |
| **5** | Cadence/data error | **2** | 3% | Brescia (`channel: phone` vs LinkedIn draft), Freeman (`tier: faculty` in `s-and-t`) |

### The pattern, in numbers

- **42 of 69 (61%) are one missing action: the send.** Their median lateness is 11 days. The
  oldest is **Leah Traub** (Lord Abbett, `next_touch: 2026-08-10`, **46 days**), then **Will
  Gildea** (CJS Securities, 44) and **Anthony Russo** (CIANJ, 36). Only 3 of the 69 are more than
  30 days late. 21 are 7 days or less. This queue fills up in weeks. It did not pile up over months.
- **Median days overdue across all 69: 11. Mean 13.2. 29 are past 14 days.**
- **By lane:** `s-and-t` 35 (22 class 1 · 8 class 3 · 2 class 2 · 2 class 5 · 1 class 4) ·
  `auctus` 16 (11 · 5 class 3) · `college` 8 (**5 of 8 are class 3**, the worst-blocked lane) ·
  `alt-ego` 6 · `faculty` 4.
- **By tier (`s-and-t` 35):** md 12 · vp 9 · analyst 9 · associate 4 · faculty 1. **The junior
  band makes up 22 of 35 overdue S&T touches.** These are the high-reply seats, and they are
  sitting unsent.
- **By channel:** email 29 · LinkedIn 21 · `unspecified` 11 · inbox 4 · phone 2 · blank 2. **Every
  one of the 13 `unspecified` or blank files is class 3.** A missing channel means a missing
  person to send to, not a missing draft.
- **Firm clusters:** Santander 437 Madison (Bracco, R. McNeilly, plus Bradley due today, so three
  doors at one house). J.P. Morgan (Rizzo warm, plus Clancy and J. Bracco on *constructed*
  addresses). NY Fed Markets/Research (Engbretson, Garofano). NJ chambers/SBDC (Russo, Kirkos,
  Saul, Ndoro, Rosario: 5 of the 16 overdue `auctus`, all class 1). Seton Hall faculty (D. Lee,
  Zanzalari, Milano, Droussiotis).
- **The outbox did not unstick anything.** 9 of the 69 carry `queued_at: 2026-09-22`
  (Saluzzi, Makino, Burns, Russell, Engbretson, Unger, Freeman, Clancy, J. Bracco). Being queued
  did not change their state. They are still class 1 or 3.
- **Warm relationships are the smallest group and the most valuable.** 4 of the 69 involve a person
  who has replied to Kenneth. Kenneth let all four lapse himself: a cancelled call with Rizzo, an
  unanswered check-in with McNeilly, his own self-deferral with Bracco, and a six-month silence
  after the meeting with Savastano.

### The 5 highest-value gone-quiet contacts for Summer 2028 advocacy — and the move

**1 · Christopher Bracco — MD, Head of Institutional FX Sales, Santander US Capital Markets · class 1 · REWRITE (done) · send 2026-09-28.**
He replied to a cold note, then took Kenneth's call on 2026-01-06. Of the 69 he is the one most
likely to speak up inside a firm: an MD who has already spent 30 minutes on Kenneth, at a house
whose **CIB sophomore window runs September–October 2026** (Santander Future Talents hub,
verbatim *"Application date: September 2026 – October 2026"*). **Two defects in the 09-18 draft:**
*"opens its window this month"* dies on 09-30, and *"Wells Fargo when we talked in January"* is
wrong. His file records Wells Fargo ending 2025-09-24 and Santander starting 2026-02-17, so he was
between firms on the call. Both are fixed below.

**2 · Ryan McNeilly — Sub-IG Coverage, Santander (tier `analyst`), ex-SHU SMIF · class 2 · REWRITE (done) · send 2026-10-05.**
He is the junior seat at the house where Kenneth has the most warmth, and he rescheduled three
times for Kenneth in 2025, which shows good will. Kenneth's 2026-02-28 check-in went unanswered.
**Defects in the 09-18 draft:** the same dying *"this month"* clause, and *"Last time we spoke"*,
a call his file says is **unverifiable** (*"Do not assert in a message that they spoke"*). The
rewrite fixes both and **shares zero four-word sequences with Bracco's** (the first version
shared 16). Both notes land at 437 Madison seven days apart.

**3 · Anthony Rizzo — Cross Asset Derivatives Trader, J.P. Morgan (tier `vp`) · class 2 · RESEND AS-IS · send 2026-09-28.**
He answered Kenneth's cold note **in 11 minutes** and cleared a Friday morning. Kenneth cancelled,
promised times, never sent them, and his 02-28 templated check-in went unanswered. The 09-23 draft
opens by naming the no-show (*"I cancelled two days before, said I would send times, and then
never did. That was on me."*). It has no dated clause. 426 characters, in-thread. **No rewrite
needed.** The only failure is the send. **There is no follow-up after this one. If he stays silent,
mark him dormant.**

**4 · Albert Savastano — Director, Financials Research, Lazard Asset Management (tier `vp`) · class 1 · RESEND AS-IS · send 2026-09-30.**
He is **the only person in the CRM Kenneth has met in person** (30 Rockefeller Center,
2026-03-19). There have been 190 days of silence since. Draft B (2026-09-18, 603 ch, in-thread)
admits the silence and asks one buy-side question. It needs nothing filled in. **Corrected this
pass:** frontmatter said `channel: phone` while Draft B says *"Channel: LinkedIn. Not the
mobile."* The field is now `linkedin`. Do **not** send Draft A. It is a template with an unfilled
slot.

**5 · Vina Reddy — Associate, BlackRock (US Wealth Advisory COO team), SHU '17, SHU Alumni Board · class 1 · RESEND AS-IS · send 2026-10-07.**
She is the SHU alum on this list most clearly willing to talk to Seton Hall students: she came
back to speak at the 2026-02-11 Capital Markets Colloquium. Variant B is live (297 ch, **3
characters of margin**, *"in the next two weeks"* is relative). It is 22 days overdue for no
reason in the file. `pirate`'s speaker ask stays blocked at her (resolved 2026-08-04). **Do not
edit the note without re-counting it.**

**Considered and not in the five:** Will Gildea (CJS, associate, 44 days) is sendable and should
go next week, but no path to an advocate at CJS is visible. Ivan Sirotkin (BNP S&T analyst) is
exactly the right seat but class 3. His BNP seat rests on a search summary, and **the move is to
verify his LinkedIn before anything else.** Stephen Liberatore (Nuveen) was rewritten this pass
because his hook died, but he is `md`, public finance/ESG, and his title is contested.

### Full table — all 69, sorted by class then days overdue

"Days over" is counted from the original `next_touch` to 2026-09-25. Evidence quotes the file.
Rows marked † were rewritten or re-dated this pass. Their new dates are in §2.

| # | Name | Firm | Seat | Tier | Lane | Due | Days over | Channel | Class | Evidence (quoted from file) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Leah G. Traub | Lord Abbett | Partner and Portfolio Manager — heads the global rates and l | md | s-and-t | 2026-08-10 | 46 | linkedin | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — oldest in set; seat re-verified 2026-08-25 |
| 2 | William Joseph Gildea IV | CJS Securities, Inc. | Equity Research Associate, CJS Securities, Inc. — FINRA CRD  | associate | s-and-t | 2026-08-12 | 44 | linkedin | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — seat re-verified 2026-08-25 (FINRA CRD 7803912) |
| 3 | Anthony Russo | Commerce and Industry Association of New | President, Commerce and Industry Association of New Jersey ( | — | auctus | 2026-08-20 | 36 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 4 | Jim Kirkos | Meadowlands Chamber | President / CEO, Meadowlands Chamber | — | auctus | 2026-08-27 | 29 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — hook "is running ThoughtLeaders Conference 2026" — re-checked meadowlands.org 2026-09-25: still promoted, undated |
| 5 | Tendai Ndoro, PhD | NJSBDC at Rutgers University–Newark | Regional Director, America's SBDC at Rutgers Newark (New Jer | — | auctus | 2026-09-02 | 23 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — orig hook expired 2026-08-28; 08-27 durable rewrite is live |
| 6 | Carlos Merino | New Jersey Innovation and Technology All | Founder & Executive Director, New Jersey Innovation and Tech | — | auctus | 2026-09-03 | 22 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 7 | Michael Chizmar | Palisade Capital Management | Vice President, Convertible Strategies, Palisade Capital Man | vp | s-and-t | 2026-09-03 | 22 | linkedin | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 8 | Vina (Tailor) Reddy † | BlackRock | Associate, COO team — US Wealth Advisory, BlackRock | associate | s-and-t | 2026-09-03 | 22 | linkedin | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — Variant A expired 08-21; Variant B live, 297 ch |
| 9 | Andres Falcon Gimenez | Belle Haven Investments, L.P. | Associate Analyst, Credit Research — Belle Haven Investments | associate | s-and-t | 2026-09-04 | 21 | linkedin | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — blocks `kevin-beneventine` (one door, Belle Haven) |
| 10 | Christopher L. Stout | Rosenberg Rich Baker Berman, P.A. | Partner, CPA, MSA — Audit + Assurance Services; SEC + Public | — | auctus | 2026-09-04 | 21 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 11 | Jonathan Berg | CrossingBridge Advisors, LLC | Head Trader and Senior Analyst, CrossingBridge Advisors, LLC | analyst | s-and-t | 2026-09-08 | 17 | linkedin | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 12 | Joseph Saluzzi | Themis Trading LLC | Partner & Co-Founder; head of Equity Market Structure Resear | md | s-and-t | 2026-09-08 | 17 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — `queued_at: 2026-09-22` |
| 13 | Phil Mackintosh | Nasdaq, Inc. | Chief Economist and Senior Vice President — Nasdaq, Inc. | md | s-and-t | 2026-09-08 | 17 | linkedin | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 14 | Daniel Reid Cahn | Slingshot AI | Co-Founder & CEO, Slingshot AI (maker of Ash) | — | alt-ego | 2026-09-09 | 16 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 15 | Laurence Saul | Princeton Mercer Regional Chamber of Com | President & CEO, Princeton Mercer Regional Chamber of Commer | — | auctus | 2026-09-09 | 16 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — `Hook expiry: SOFT` — cut "ninety seconds" framing if unsent by 2026-11-15 |
| 16 | Ryuta Makino | Gabelli Funds / GAMCO Investors, Inc. | Research Analyst — Gabelli Funds / GAMCO Investors (technolo | analyst | s-and-t | 2026-09-09 | 16 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — `queued_at: 2026-09-22`; blocks `michael-burgio` (one door) |
| 17 | Matthew Burns, CFA | Hamlin Capital Management, LLC | Fixed Income Analyst — Hamlin Capital Management (high-yield | analyst | s-and-t | 2026-09-10 | 15 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — `queued_at: 2026-09-22` |
| 18 | Gabe Russell | Roberts & Ryan, Inc. | Analyst (Research) — Roberts & Ryan, Inc. | analyst | s-and-t | 2026-09-11 | 14 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — `queued_at: 2026-09-22`; blocks `christopher-hannon` (one door) |
| 19 | Owen Engbretson | Federal Reserve Bank of New York | Research Analyst, Research and Statistics Group | analyst | s-and-t | 2026-09-11 | 14 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — `queued_at: 2026-09-22` |
| 20 | Alison Kruse | Bank of America | Director, Sustainable Banking Solutions Group — Bank of Amer | vp | s-and-t | 2026-09-14 | 11 | linkedin | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 21 | Aubrey Amatelli | PayRio, Inc. | Founder and CEO, PayRio, Inc. | — | college | 2026-09-14 | 11 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — Variant A retired 08-27; durable version live |
| 22 | Kimberly Unger | Security Traders Association of New York | Chief Executive Officer and Executive Director, Security Tra | md | s-and-t | 2026-09-14 | 11 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — `queued_at: 2026-09-22`; rewritten durable |
| 23 | Katie Kolchin, CFA | SIFMA | Managing Director, Equity and Options Market Structure — SIF | md | s-and-t | 2026-09-15 | 10 | inbox | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — `Hook expiry: ~2026-10-15` (SIFMA 2Q26 data) — send by ~10-10 or rewrite off 3Q26 |
| 24 | Saeid Fard | Dimensional | Co-Founder & CEO — Dimensional (personality-science app) | — | alt-ego | 2026-09-15 | 10 | linkedin | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 25 | Eric H. Waser | Peapack Private Bank & Trust | EVP / Head of Peapack Private Investment Banking | — | auctus | 2026-09-16 | 9 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 26 | J. Michael Fischer Jr. | DBD Investment Bank | Managing Director, DBD Investment Bank — concurrently an off | — | college | 2026-09-16 | 9 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 27 | Kevin Flanagan | WisdomTree Asset Management | Head of Fixed Income Strategy | md | s-and-t | 2026-09-17 | 8 | linkedin | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 28 | Kristina Ruggeri | Argus Research | Analyst — Industrial sector coverage | analyst | s-and-t | 2026-09-17 | 8 | linkedin | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 29 | Christopher T. Bracco † | Santander US Capital Markets LLC | Head of Institutional FX Sales · Managing Director, Corporat | md | s-and-t | 2026-09-18 | 7 | linkedin | 1 | `first_touch: ""`, `last_touch: "2026-01-06"`, draft on file — `status: spoke`, `last_touch: 2026-01-06`; draft had a dying "this month" clause — REWRITTEN |
| 30 | Danielle Zanzalari, Ph.D. | Seton Hall University | Assistant Professor of Economics — Department of Economics a | faculty | faculty | 2026-09-18 | 7 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 31 | Michael Perilli | MacKay Shields LLC | Managing Director; portfolio manager and trader, municipal b | md | s-and-t | 2026-09-18 | 7 | linkedin | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 32 | Christine Milano | Seton Hall University | Assistant Director, The Career Center, Seton Hall University | career_services | faculty | 2026-09-21 | 4 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — `tier: career_services` on a faculty file (cosmetic) |
| 33 | Michael Radin | Montclair State University | Professor Michael Radin – Faculty director" (Red Hawk Studen | — | college | 2026-09-21 | 4 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 34 | Andy Matuschak | Independent | Applied researcher (self-described: \"I'm an applied researc | — | alt-ego | 2026-09-22 | 3 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 35 | Kenneth D. McPherson III | McCarter & English, LLP | Special Counsel — Land Use/Zoning and Real Estate Redevelopm | — | auctus | 2026-09-22 | 3 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 36 | Melissa Rosario | NJSBDC at William Paterson University | Regional Director, New Jersey Small Business Development Cen | — | auctus | 2026-09-22 | 3 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 37 | Chrys Bader | Rosebud | Co-founder & CEO, Rosebud — "a therapist-backed interactive  | — | alt-ego | 2026-09-23 | 2 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 38 | Matt Kirnan | Bolivar HR Consulting LLC | Managing Member | — | auctus | 2026-09-23 | 2 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 39 | Michael Distenfeld | Odeon Capital Group LLC | Senior Vice-President, RMBS Sales & Trading — Odeon Capital  | vp | s-and-t | 2026-09-23 | 2 | inbox | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — `channel: inbox`, `channel_verified: verified` |
| 40 | Albert Savastano, CFA, CPA † | Lazard Asset Management | Director — Financials Research, Lazard Asset Management | vp | s-and-t | 2026-09-24 | 1 | phone → linkedin (corrected 09-25) | 1 | `first_touch: ""`, `last_touch: "2026-03-19"`, draft on file — `status: met-in-person`, `last_touch: 2026-03-19`; Draft B send-ready since 09-18 |
| 41 | Jason Philosophos | Sidoti & Company, LLC | Director of Sales and Marketing — Sidoti & Company, LLC | vp | s-and-t | 2026-09-24 | 1 | linkedin | 1 | `first_touch: ""`, `last_touch: ""`, draft on file |
| 42 | Peter T. Wakiyama | Flaster Greenberg PC | Shareholder; Leader, AI Privacy and Cybersecurity Practice G | — | auctus | 2026-09-24 | 1 | email | 1 | `first_touch: ""`, `last_touch: ""`, draft on file — Variant A hook died 2026-08-19; the bottom REWRITE is live and durable |
| 43 | Ryan Nuno McNeilly † | Santander US Capital Markets LLC | Corporate & Investment Banking — Sub-Investment Grade Covera | analyst | s-and-t | 2026-09-22 | 3 | linkedin | 2 | `last_touch: 2026-02-28` — Kenneth's check-in unanswered (209 d); 09-22 re-engage unsent |
| 44 | Anthony Rizzo † | J.P. Morgan | Cross Asset Derivatives Trader — J.P. Morgan | vp | s-and-t | 2026-09-23 | 2 | linkedin | 2 | `last_touch: 2026-02-28` — Kenneth's templated check-in, no reply (209 d); 09-23 re-engage draft also unsent |
| 45 | Hannah Figueroa | MidCap Advisors | Originations Associate, MidCap Advisors | — | college | 2026-08-26 | 30 | email | 3 | `blocked_by: insufficient-public-record` |
| 46 | Emily L. Wood | Trivium Real Estate Advisors | Chief Operating Officer, Trivium Real Estate Advisors | — | auctus | 2026-09-01 | 24 | unspecified | 3 | `channel_verified: routed` (file: "Prerequisites NONE" — conflicts with the field) |
| 47 | Dorothy Lee | Seton Hall University | Director of Volunteer and Strategic Engagement — Seton Hall  | — | faculty | 2026-09-02 | 23 | email | 3 | "Prerequisites to send: the application, and nothing else" — Kenneth has not applied; `Hook expiry: UNBOUNDED-UNKNOWN` |
| 48 | Gabino Roche Jr. | Saphyre | CEO and Founder, Saphyre (co-founded 2017 with twin brother  | — | college | 2026-09-02 | 23 | unspecified | 3 | `channel_verified: pattern` — `email_pattern_basis: "HYPOTHESIS, never observed"` |
| 49 | Kris Laskarzewski | Integris | Chief Transformation Officer — Integris (Cranbury, NJ) | — | auctus | 2026-09-02 | 23 | unspecified | 3 | `channel_verified: routed` |
| 50 | Fai Nur | Status AI | Chief Executive Officer and co-founder, Status AI | — | alt-ego | 2026-09-03 | 22 | unspecified | 3 | `channel_verified: routed`, `channel: unspecified` |
| 51 | Michael Gormally | PGIM | Credit Executive Director, Portfolio Manager and Trader — PG | vp | s-and-t | 2026-09-05 | 20 | unspecified | 3 | `channel_verified: none`, `channel: unspecified` |
| 52 | Matt Schlindwein | Greek Real Estate Partners | President of Development and Construction, Greek Real Estate | — | auctus | 2026-09-08 | 17 | unspecified | 3 | `channel_verified: none`, `channel: unspecified` |
| 53 | Madison Ryder | Fairfield University | Leadership, Fairfield University Student Managed Investment  | — | college | 2026-09-09 | 16 | unspecified | 3 | `channel_verified: routed`; fairfield.edu verification failed at sourcing |
| 54 | Christopher John Oelz | The GMS Group, L.L.C. | VP, The GMS Group — municipal bond dealer, East Hanover, NJ. | — | college | 2026-09-10 | 15 | unspecified | 3 | `channel_verified: none`; draft also asserts "I'm applying this fall" (Kenneth-side fact) |
| 55 | Katherine Lombardi | Rutgers Business School | Past Co-President (2023–2024), Little Investment Bankers of  | — | college | 2026-09-14 | 11 | unspecified | 3 | `channel_verified: none`; seat is "Past Co-President (2023–2024)" |
| 56 | Reid Noch | TD Securities | Vice President, Sales & Trading — TD Securities | vp | s-and-t | 2026-09-14 | 11 | unspecified | 3 | `channel_verified: pattern`, `channel: unspecified` |
| 57 | Abe Kasbo | Verasoni | Founder and CEO, Verasoni; Board of Advisors member (and imm | — | auctus | 2026-09-16 | 9 | unspecified | 3 | `channel_verified: none`, `channel: unspecified` |
| 58 | Cate Clancy | JPMC | MD | md | s-and-t | 2026-09-16 | 9 | blank | 3 | `channel_verified: pattern`; "ADDRESS IS CONSTRUCTED, NOT VERIFIED"; `gmail_draft_at: 2026-09-15` |
| 59 | Daniel W. Chen | Life Note | Founder — Life Note (mylifenote.ai) | — | alt-ego | 2026-09-16 | 9 | email | 3 | "Channel — UNRESOLVED, and resolvable in one click" (field says `channel_verified: verified` — conflict) |
| 60 | Jeff Garofano | Federal Reserve Bank of New York | Capital markets trading associate, Markets Group | associate | s-and-t | 2026-09-16 | 9 | inbox | 3 | `channel_verified: routed`, `channel: inbox` (NY Fed) |
| 61 | Joseph Bracco | JPMC | ED | vp | s-and-t | 2026-09-17 | 8 | blank | 3 | `channel_verified: pattern`; "ADDRESS IS CONSTRUCTED, NOT VERIFIED"; `gmail_draft_at: 2026-09-15` |
| 62 | Joti Balani | Freshriver.ai | Founder & CEO — Freshriver.ai (agentic-AI platform / service | — | auctus | 2026-09-21 | 4 | linkedin | 3 | `channel_verified: routed`, `email: ""`, `linkedin: ""` |
| 63 | Juan Sebastian Agudelo | Core Spaces | Managing Director, Institutional Capital Raising — Core Spac | md | s-and-t | 2026-09-21 | 4 | inbox | 3 | `channel_verified: routed` + "Prerequisites to send: ONE — Kenneth confirms extro leads before pirate" |
| 64 | Henry Dyer | MIT Sloan School of Management | Master's in Finance candidate, MIT Sloan School of Managemen | analyst | s-and-t | 2026-09-22 | 3 | linkedin | 3 | "PREREQUISITE TO SEND — one, and it is binding: the LinkedIn profile must show" the matching paper |
| 65 | Ivan Sirotkin | BNP Paribas | Sales and Trading Analyst, BNP Paribas (BBA Baruch College ' | analyst | s-and-t | 2026-09-23 | 2 | linkedin | 3 | "Prerequisites to send: Verify current role on LinkedIn" — BNP seat rests on a search-summary |
| 66 | Stephen M. Liberatore, CFA † | Nuveen | TITLE CONTESTED — see gate table. FIASI prints: Senior Manag | md | s-and-t | 2026-09-08 | 17 | linkedin | 4 | draft hook "Saw you're on the ESG panel at FIASI's nuclear financing session Sept 25" — `Hook expiry: 2026-09-25 — HARD`, send-by 09-19 |
| 67 | Christakis "Chris" Droussiotis | Seton Hall University / Kinisis Ventures | Instructor of Finance, Seton Hall University (Dept. of Finan | — | faculty | 2026-09-23 | 2 | email | 4 | `planned_first_touch: 2026-09-23  # ... Email draft RETIRED 2026-09-14 — hook expired 09-08`; in-person replacement on 09-23 has no logged outcome |
| 68 | Nicolle Brescia | Municipal Bond Club of New York / Trumid | Chairman of Education and Networking Programs, Municipal Bon | md | s-and-t | 2026-09-02 | 23 | phone | 5 | `channel: phone` while the live draft is a LinkedIn note (`linkedin:` set) — phone is not a first-touch channel |
| 69 | Ken Freeman | Rutgers Business School / The Road to Wa | Assistant Professor of Professional Practice, Finance & Econ | faculty | s-and-t | 2026-09-15 | 10 | linkedin | 5 | `tier: faculty` in an `s-and-t` file — not in the tier enum (Rutgers professor) |

### Class 3 detail: what unblocks each

- **`routed` (7). No personal channel, only an org inbox or name search:** Emily Wood (Trivium),
  Kris Laskarzewski (Integris), Fai Nur (Status AI), Madison Ryder (Fairfield SMIF), Jeff Garofano
  (NY Fed), Joti Balani (Freshriver.ai), Juan Sebastian Agudelo (Core Spaces). Agudelo also needs
  **Kenneth's call on extro vs `pirate`**. His pirate overlap is marked *"OPEN, not resolved."*
- **`pattern` (4). Only an address hypothesis:** Gabino Roche (Saphyre), Reid Noch (TD
  Securities), Cate Clancy and Joseph Bracco (JPMC). The Clancy and J. Bracco files both say
  *"ADDRESS IS CONSTRUCTED, NOT VERIFIED"*, and both already have Gmail drafts saved (2026-09-15).
  **Do not send those Gmail drafts.**
- **`none` (5):** Michael Gormally (PGIM), Matt Schlindwein (Greek RE), Christopher Oelz (GMS
  Group), Katherine Lombardi (Rutgers LIBOR, seat "Past Co-President (2023–2024)"), Abe Kasbo
  (Verasoni).
- **Named prerequisite (5):** Hannah Figueroa (`blocked_by: insufficient-public-record`). Ivan
  Sirotkin (verify BNP role on LinkedIn). Henry Dyer (LinkedIn profile must match the paper).
  Daniel W. Chen (one-click channel check on mylifenote.ai/creator; his file contradicts itself
  with `channel_verified: verified`). Dorothy Lee (Kenneth must submit the Stillman mentorship
  application first; page re-checked 09-08, still *"currently open"*, no deadline).

**Two field conflicts to fix by hand:** Emily Wood (`routed` while her draft says
"Prerequisites NONE") and Daniel W. Chen (`verified` while his draft says "UNRESOLVED"). The CRM
disagrees with itself on these two.

### Class 1 caveats: the draft is fine, but check the clock

- **Katie Kolchin (SIFMA):** the hook cites SIFMA's 2Q26 quarterly. Send by ~2026-10-10 or rewrite
  it off 3Q26.
- **Jim Kirkos (Meadowlands Chamber):** the hook says the chamber *"is running"* ThoughtLeaders
  Conference 2026. **Re-checked meadowlands.org today: the conference is still promoted and still
  undated.** It is not expired, but it is present tense with no date. Send soon.
- **Laurence Saul (Princeton Mercer):** soft hook, "new in the seat". Cut that framing if unsent
  by 2026-11-15.
- **Peter Wakiyama, Tendai Ndoro, Vina Reddy, Aubrey Amatelli:** each file still contains a
  dead variant marked do-not-send. Send only the durable rewrite named in each file.

---

## 2. The sends, in send order, with full draft text

Kenneth sends every message by hand. Every count was taken with `len()` on the literal string
**read back from the file after its final edit**. Nothing was carried over from an earlier count.
**Collision sweep:** every date was checked against `next_touch` across all 285 files, by date and
by week. Every week in October already holds 3–6 `s-and-t` touches. Each date below has at most
one other `s-and-t` touch that day, and none at the same house. **Phrase check (`les-00022`):**
pairwise four-word overlap across the four new texts. Bracco vs McNeilly **0** after the rewrite
(16 before). Liberatore vs Hance **6**, all from the standard opener *"cold note, no mutual.
Seton Hall sophomore, math finance"*. That overlap was accepted because the recipients are at
unrelated houses (Nuveen, Ladenburg) 17 days apart. Every other pair: 0.

⚠ **Two of the new texts say "sophomore."** SHU classes began 2026-08-31 and Kenneth is class of
2029. `CLAUDE.md` still says freshman. Kenneth: confirm the word.

### 09-28 · Christopher Bracco — REWRITE — `s-and-t` / `md` — LinkedIn, reply in the existing thread

**478 characters, 76 words.** `/pitch --level md`: MASS 10 · SIGNAL 74 · **SEND**. Hook expiry
**2026-10-31**. File: `areas/network/contacts/chris-bracco.md`.

```
Chris — Kenneth Lionel. I said I'd circle back in January. I'm early, so I'll say why.

You've landed at Santander since we spoke in January — institutional FX sales. Congratulations.

Santander's CIB sophomore summer analyst program takes applications September through October, and I'm the class it targets, so I'm applying through the portal regardless.

One question you can answer in a line: is that sophomore class IB-coverage only, or does Markets ever take one?

Kenneth
```

**Follow-up: none.** One question is all an MD gets. If he answers, the next move is his.

### 09-28 · Anthony Rizzo — RESEND AS-IS — `s-and-t` / `vp` — LinkedIn, existing thread

426 characters (in-thread, from the file). The draft is in `anthony-rizzo.md` §Draft, unchanged.
It opens with the November cancellation. **Follow-up: none.** Silence means dormant. Different
house from Bracco, so no correlation between the two same-day sends.

### 09-30 · Albert Savastano — RESEND AS-IS (Draft B) — `s-and-t` / `vp` — LinkedIn, existing thread

603 characters, 117 words (a post-meeting follow-up, allowed up to 200 words). File:
`albert-savastano.md` §Draft B. **Follow-up: none written in the file. Let him answer.**

### 10-02 · Stephen Liberatore — POST-EVENT REWRITE — `s-and-t` / `md` — LinkedIn connection note

**289 characters, 49 words** (11 under the ceiling). `/pitch --level md`: MASS 10 · SIGNAL 84 ·
**SEND**. Hook expiry: **none**. A past agenda does not expire. Profile URL in frontmatter
(`channel_verified: verified`, 2026-09-10). His title is contested, so the note deliberately
carries none. File: `stephen-liberatore.md`.

```
Stephen - cold note, no mutual. Seton Hall sophomore, math finance. I read the agenda for FIASI's Sept 25 nuclear financing session. What I can't resolve: can a 15-year construction program be underwritten in a tenor that prices today, or is the market pricing the sponsor? No meeting ask.
```

**Follow-up:** only if he accepts and doesn't reply. Send it **28 days after the actual send,
capped at 2026-11-30**:

```
Stephen — thanks for connecting. If the construction-tenor question has a one-line answer I'd take it; if not, no reply needed.
```

### 10-05 · Ryan McNeilly — REWRITE — `s-and-t` / `analyst` — LinkedIn, existing thread

**409 characters, 72 words.** `/pitch --level analyst`: MASS 8 · SIGNAL 74 · **SEND**. Hook
expiry **2026-10-31**. File: `ryan-mcneilly.md`. Seven days behind Bracco at the same house.

```
Ryan — Kenneth. When I first wrote you I was asking about Truist, which by then was already the wrong firm. Congrats on the Santander move.

I'm applying to the sophomore analyst program before its window closes in October. Not asking you to put my name anywhere.

One question instead: what does sub-investment grade coverage actually do day to day? The group wasn't on my map until I looked you up.

Kenneth
```

**Follow-up: none.** This is Kenneth's third consecutive message into the thread. After it,
Ryan is dormant until 2027-01, and that re-approach goes through `pirate`.

### 10-07 · Vina Reddy — RESEND AS-IS (Variant B) — `s-and-t` / `associate` — LinkedIn connection note

297 characters (from the file; 3 of margin). File: `vina-reddy.md` Variant B. **Do not edit it
without re-running `len()`.**

### 10-12 · David Bradley — RE-SEQUENCED, draft unchanged — `s-and-t` / `md` — LinkedIn, existing thread

Not overdue, but due today. He was queued as the third Santander door behind Bracco (09-18) and
McNeilly (09-22), neither of which went out. He moves to 10-12 to keep the seven-day gap. His
draft says *"this fall"*, which holds through October.

### 10-19 · Destiny Hance — NET-NEW COLD — `s-and-t` / `vp` — LinkedIn connection note

**288 characters, 48 words.** `/pitch --level vp`: MASS 0 · SIGNAL 84 · **SEND**. Hook expiry:
none. File: `destiny-hance.md`.

```
Destiny - cold note, no mutual. Seton Hall sophomore, math finance. Your Ladenburg bio reads intern in 2017, then associate, senior associate, VP, and now Associate Director running medtech research. One question: what did the intern do that made the firm keep her? Two years out, no ask.
```

**Follow-up:** only if she accepts and doesn't reply. Send it **21 days after the actual send,
capped at 2026-11-20**:

```
Destiny — thanks for connecting. If the intern question has a one-line answer, I'd take it. If not, no reply needed.
```

---

## 3. Sourced and rejected

**Sourced: 1 net-new, against a 5–10 target. That is the real number.**

| Name | Firm | Seat (verbatim) | Tier | Why her | Source | Channel |
|---|---|---|---|---|---|---|
| **Destiny Hance** | Ladenburg Thalmann & Co. Inc., 640 5th Ave, NYC | "Associate Director of Equity Research" | `vp` | Joined *"as an intern in 2017"*, then *"promoted multiple times: first to Associate … then to Senior Associate, and then Vice President"*. The full intern-to-director ladder at one house. | https://www.ladenburg.com/destiny-hance (fetched and raw-curled 2026-09-25) | LinkedIn `linkedin.com/in/destinyahance`, **linked in the raw HTML of her firm bio** |

**Quota check:** 1 of 1 new `s-and-t` is junior-band (`vp`). **Zero `md` added.** No Seton Hall
tie was found on any surface. `grep -ril ladenburg` over `contacts/` and `alumni/` returned 0, so
this is a new house. **Honest limit:** she is equity research, not a trading desk.

**Why only one.** A single sweep of about 40 web calls across research and trading boutiques not
yet mined produced one person who clears the gate. Most boutiques no longer publish analyst bios.
The rest print only role inboxes.

**Rejected, with the field that failed:**

- **Theodore R. O'Neill** (Litchfield Hills Research). His seat is verified: *"Analyst"* on the
  15 Sept. 2026 Lesaka note (hillsresearch.com PDF). **Rejected on channel.** The only address,
  `theodore.oneill@gmail.com`, is attached to the site's section header and is not printed as his
  contact. The page is Cloudflare-walled to a raw fetch, so the bytes could not be checked
  (`les-00019`). Office city was also unconfirmed.
- **Daniel Munro** (Ladenburg, "Vice President, Trading"). This is the better S&T seat at that
  house, but it rests on an **undated** press release, and `/daniel-munro` resolves to the
  homepage. **Rejected on currency.** He is named in Hance's file as the next door once she
  resolves.
- **Christopher Nolan, CFA** (Ladenburg, "Managing Director, Equity Research"): `md`, second door.
- **Mickey Legg** (StoneX, ex-Benchmark): no channel on his bio, and StoneX already holds
  `aisling-ryan.md`. **Benchmark now redirects to StoneX. Treat it as a closed door.**
- **Barry M. Sine, CFA, CMT** (Litchfield Hills): no channel in his 2026-08-13 Usio note; same
  house as O'Neill.
- **Freedom Capital Markets** (Maguire, Collier, Silver, McKay, Mannheimer, Hinton, Clarke): roster
  with no emails or LinkedIn links.
- **Brownstone Investment Group** (Lowey, McDevitt, Stevens, Sablowsky): no channel, all senior.
- **Siebert Williams Shank · Compass Point · Tigress (Nina Caldarone) · A.G.P. · Taglich
  Brothers:** no named individual with a first-party channel. Taglich's analyst pages return 404.

---

## 4. What Kenneth should decide

1. **Send the two Santander rewrites before October ends.** Bracco on 09-28. The hook expires
   2026-10-31.
2. **Clear 42 class-1 sends, oldest first:** Traub, Gildea, Russo. Each needs no research, only
   the send.
3. **Settle three questions only Kenneth can answer:** "sophomore" vs "freshman"; extro vs
   `pirate` on Agudelo; whether he is applying to the Stillman mentorship program (this unblocks
   Dorothy Lee and conditions Oelz).
4. **Delete or ignore the Clancy and J. Bracco Gmail drafts.** Both addresses are constructed.
5. **`work` and `personal` still hold zero files.** Adding them needs three fields and five
   minutes of Kenneth's time.
