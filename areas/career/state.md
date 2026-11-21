---
area: career
owner: hunter
last_pass: 2026-11-20
last_verified: 2026-11-21
next_pass: 2026-11-21
board_status: live
roles_total: 386
queue_live: 5
queue_method: "2026-11-20 daily (ran past midnight): same five, closes unchanged, days from 11-21: Berkeley 12-06 (15d), Thrive 12-11 (20d), RBC 2028 12-31 (40d, 429, 11-18 read stands), NYL 12-31 (40d), Fox 01-10 (50d). Outside the cap: Broadridge 11-27 (6d, 52); DTCC MRM/FRG 12-04 (13d). UNPACKETED PIN: Bessemer SA 2028 (86) 11-30 (9d), sourced by a concurrent session."
sweep_status: "2026-11-20 20:11: 55 boards, 6245 postings, 1 net-new (Databricks PhD GenAI RS intern, killed). Drift 10: Akuna 404 real (EOI req replaced by 8011500/8011610); rest are known 429/403/401/redirect/transient patterns. Old Mission unreachable."
---

# Career - opportunity board

## Pass 2026-11-21 (hunter daily, ~16:00-16:40 ET)

**(0) Sweep (15:20).** 55 boards, 6,243 postings, **0 net-new**. Drift 19: Workday 429s, the Citadel 403 bot wall, login-wall 401s and benign redirects. Broadridge went through on retry; RBC x2 stayed 429. Old Mission was unreachable again. CV routing: 0 MISSING.

**(A) Deadlines, re-read first-party. Nothing moved.**
- Bessemer *"APPLICATION DEADLINE Monday, November 30th, 2026"*: **9d**.
- Broadridge endDate 2026-11-27, `canApply: true`: **6d**. Wed 11-25 is the real last evening.
- DTCC MRM/FRG ExternalPostedEndDate 2026-12-04 4:08 and 4:07 PM ET: **13d**.
- Berkeley 12-06 (15d), Thrive 12-11 (20d), Fox 01-10 (50d).
- RBC 2028 S&T SA and SA-ER 12-31 (40d) were not re-read (Workday 429).

Six overdue revisits were re-read and re-dated:
- Coinbase BD Ops, GitLab BDR, Jump QT and IMC RA are live on Greenhouse. Revisit 12-01.
- TD First Look got a 429. Revisit 12-01.
- **NBCU's program article now 404s.** It stays unverified. Revisit 11-28.

`queue_query --check`: PASS.

**(B) Sourced: 0.** No web sourcing, on purpose: 48 drafts are pending, 0 approved.

**(C) Packets: 1.** Cboe Enterprise Strategy & Corp Dev Intern (86), S&T, ATS pass. The reviewer was NOT run (RAM floor), so the review is still owed.

**Queue.** RBC 2028 Global Markets Summer Associate ER (82, reviewed 11-21) took slot 5. New York Life (70) and Fox (73) are deferred above the cap. A decaying "40 days out" was cut from the RBC ER packet.

**UNDER-DELIVERED.** 8 rolling open roles scoring 70+ have no packet: Coinbase FDE 76, Decagon SDR 76, LangChain SDR 73, Coinbase Inst Ops 72, Magic 71, Dust 70, Fireworks 70, Rilla SDR 70. Six of them are full-time on-site jobs that collide with the courseload logistics line; that's flagged to Kenneth, not rescored. The blocker is the turn budget plus the RAM floor.

Gates: 0 MISSING / 0 claims / 2 prose (BBVA).

Brief: `JARVIS/wiki/raw/agents/hunter/2026-11-21-hunter-daily.md`.

## Pass 2026-11-20 (hunter daily, ran 11-20 ~23:30 to 11-21 ~00:45 ET)

Days are counted from **Saturday 11-21**, because the pass crossed midnight.

**(0) Sweep (20:11).** 55 boards, 6,245 postings, **1 net-new**: Databricks "PhD GenAI Research Scientist Intern", San Francisco. Read first-party on the Greenhouse API: *"Pursuing a PhD in computer science or related fields"*. **Killed** on the PhD bar and the SF seat gate. The role file `databricks-phd-genai-research-scientist-intern.md` is written so no pass re-sources it. Drift 10:
- Broadridge, Blackstone BXPE, RBC 2027 and State Street 429s are Workday rate limits. Broadridge went through on a single CXS GET.
- **Akuna Sneak Peek 404 is new, and it's real.** The expression-of-interest req 7986086 was replaced by formal postings first published 11-19: January 2027 (req 8011500) and August 2027 (req 8011610). A concurrent pass already re-pointed the role file tonight (open 47, packet none).
- Citadel 403 is the bot wall. Future Founders RemoteDisconnected was transient (the page reads 200). Robinhood MOVED is the host redirect. Berkeley, MIT and Valiant 401 are login walls.

The Old Mission board was unreachable again. CV routing: 0 MISSING.

**(A) Deadlines, re-read first-party 11-20 ~23:50 to 11-21 ~00:10 ET. Nothing moved, nothing closed.**
- Queue: Berkeley 12-06 (**15d**, page 200). Thrive 12-11 (**20d**, 200). RBC 2028 12-31 (**40d**, not re-read: Workday CXS returned 429 three times, so the 11-18 read stands). NYL 12-31 (**40d**: the page reads 200, but the deadline line wasn't in the static HTML, so the 11-18 read stands). Fox 01-10 (**50d**, 200).
- **Broadridge 11-27: 6 days**, `canApply: true`. 11-26 is Thanksgiving, so the real last evening is Wed 11-25.
- **DTCC x4: 12-04, 13 days.** Oracle REST times: MRM 4:08 PM ET, FRG 4:07, CCR 4:06, App Dev 3:59. MRM and FRG are packeted. App Dev (42) and CCR (40) stay watch on their gate-ask notes (not class year), revisit 12-01.
- Rotman RITC 12-04 (13d), MIT 12-06 (15d) and Future Founders early decision 12-06 (15d) were all re-read 200. Dates unchanged; all stay watch.

**Revisits actioned: 18.**
- Re-dated to 12-01: Thrive, Future Founders, MIT, Stifel (no first-party date; the newsletter page returns 406), SEO (rolling), Tower Ventures (live, no deadline), Owner AE and Sardine BDR (both still on Ashby), Barclays Discovery (a register-interest form, no dates), DTCC App Dev and CCR, and State Street (applied; 429).
- Cleared: Morgan Stanley Early Insights ("no longer active", applied), Deutsche Bank Develop and Citi Markets (both closed).

**Not re-read, still overdue (6):** Coinbase BD Ops (45), GitLab BDR (61), Jump Campus QT (62), IMC RA (49), Maxim (64), NBCU (0). The re-read script crashed on a Unicode character in Coinbase's page. TD First Look (applied) was due today and wasn't read either. The next pass owes all seven.

**(B) Sourced by this pass: 1 (Databricks, killed).** No own-portal web pass: the review folder has held 33 drafts pending and 0 approved since 11-11, so more inventory moves nothing. **But a concurrent hunter session sourced heavily tonight.** Between 00:24 and 00:37 ET it wrote or touched ~60 role files (roles scanned 320 -> 386). Among them: Bessemer, Cboe, Dalio Family Office, Capstone, RBC 2028 Summer Associate ER, S&P Global x3, StepStone, Rogo x3, Ramp x2, Rilla, NY Fed, Nomura and Optiver. This pass hasn't verified any of them and doesn't count them.

**(C) Packets: 0. UNDER-DELIVERED, named.** After this pass's writes, queue_query lists open >=70 roles with `packet: none`, all from the concurrent session's sourcing:
- **Bessemer Summer Analyst 2028 (86) closes 2026-11-30: 9 days. PINNED.**
- Cboe Enterprise Strategy Corp Dev Intern 2027 (86), Dalio Family Office Summer 2027 (83) and Capstone Investment Internship (81) are undated.

The blocker: they landed mid-pass from a parallel session, and this pass's 20-turn budget went to the deadline re-reads. Bessemer's packet is the first thing owed by the next pass (or the concurrent one). At 9 days and an 86 on an SA-2028 seat, it outranks everything in the queue except RBC.

Gates:
- `cv_route check`: 0 MISSING (ok 82, review 10).
- `claims`: 0.
- `prose`: 2 (the same BBVA pair, left for a human).

**Queue.** Membership unchanged this pass; days recomputed from 11-21. queue_query now ranks RBC 2028 Global Markets Summer Associate ER (82, 12-31) into slot 5, which would defer NYL (70) and Fox (73). This pass didn't swap it in. Another session drafted that packet tonight, this pass hasn't read it, and no reviewer record was checked. The next rebuild decides.

Split (paid, counted): 0 remote / 1 hybrid (NYL $27/hr) / 1 in-person (RBC). Berkeley is a competition; Thrive and Fox carry no `pay:` field. Remote is still empty.

## Pass 2026-11-18 (hunter daily)

**(0) Sweep.** 55 boards, 6,258 postings, **0 net-new**. Drift 11, read line by line, nothing new:
- Workday 429s are rate limits. Single CXS GETs went through for RBC 2028 and Broadridge, both `canApply: true`. Blackstone BXPE, Houlihan Lokey corp-dev, RBC 2027 Delaware and State Street were not re-read.
- Citadel Securities 403 is the bot wall.
- Future Founders failed again on retry (HTTP 000, transient). It stays watch, and the 12-06 ED date is not re-read.
- Robinhood MOVED is the host redirect. The Greenhouse API returns 200 for 8357464, updated 2026-11-13, so the role is live.
- Berkeley, MIT and Valiant 401 are login walls on the forms. The Berkeley and MIT pages themselves read 200.

The Old Mission board was unreachable again. CV routing: 0 MISSING.

**(A) Deadlines, re-read first-party. Nothing moved, nothing closed.**
- Queue: Berkeley 12-06 (18d), Thrive 12-11 (23d), RBC 2028 12-31 (43d), NYL 12-31 (43d), Fox 01-10 (53d).
- Broadridge 11-27: **9 days**, `canApply: true`.
- DTCC x4 (FRG, MRM, App Dev, CCR): Oracle REST ExternalPostedEndDate 2026-12-04 ~4:00-4:08 PM ET, **16 days**. Each one asks for a Spring 2028 or May 2028 graduation date.
- Rotman RITC 12-04 (16d): *"Registration deadline: December 4, 2026, 11:59PM EST"*. It stays watch (55).
- MIT 12-06 (18d): *"Application deadline: Sunday, December 6, 2026 at 11:59 PM ET"*. It stays watch (65).

No promotions, no demotions.

**(B) Sourced: 0. No web pass, on purpose.** The sweep found 0 net-new. The review folder holds 31 drafts pending and 0 approved, and the last five dated queue items closed unsubmitted. More inventory moves nothing. Kills: 0.

**(C) Packets: 2 new, closing the 11-17 under-delivery.**
- **DTCC Model Risk Management (46)**, cv_variant FINANCE. This deliberately diverges from the fit-other MASTER default: the MASTER PDF no longer prints the FOMC engine, which is the only model-validation evidence for the seat. The reason is recorded as `cv_note`.
- **DTCC Financial Risk & Governance (44)**, FINANCE.

Both packets were built from the FINANCE text layer, `resume_as_of: 2026-11-12`. Referral search: two cold CRM files mention DTCC in a bio line (elisabeth-kirby, shelly-brown). Neither is a path in. FRG's stale eligibility line "Expected 3.8" now reads the resume's 3.9 / 4.0.

Gates:
- `cv_route check`: 0 MISSING (review 9; MRM is the new deliberate one).
- `claims`: 0.
- `prose`: 2 (the same BBVA pair, left for a human).

**Queue.** Unchanged membership. Both DTCC packets sort behind the five on score and land in `drafts/` only. Nothing in the queue closes inside 14 days.

**Overdue revisits (queue_query --check).** Point72 Academy IA Summer 2028 (watch 80, GenAI-banned application, so no hunter packet) was re-read and logged in its role file. Owner AE (46), Sardine BDR (44) and Stifel Sophomore Explorers (52) are 1 day overdue and were NOT re-read this pass. The next pass owes them.

**Open >=70 with no packet: none.** queue_query lists 5 dated plus 21 undated qualifiers, all `packet: drafted`.

## Pass 2026-11-17 (hunter daily, ~17:00 ET)

No marker was logged for the 11-15 queue rebuild (it wrote apply-queue.md at ~19:40 ET but left nothing in hunter/state.md) or for 11-16. This pass picks up from the 11-15 queue.

**(0) Sweep (16:10).** 55 boards, 6,302 postings, **1 net-new**: Brex "Software Engineer, Intern  (Summer 2027)". Drift 12, read line by line:
- **HOF Capital 410 is real.** The direct re-read returns HTTP 410 *"no longer available"*. The role is now closed.
- 5 Workday 429s are rate limits, not closures: Blackstone BXPE, Broadridge, RBC 2027 Delaware, RBC 2028, State Street. Single CXS GETs went through for Broadridge and RBC 2028 (both `canApply: true`). `workday.py scan` was 429 on every tenant.
- Citadel Securities 403 is the known bot wall.
- Future Founders RemoteDisconnected is the known transient.
- Robinhood MOVED is the known Greenhouse host redirect.
- Berkeley, MIT and Valiant 401 are login walls. The Berkeley competition page itself re-read 200.

The Old Mission board was unreachable again. CV routing: 0 MISSING.

**(A) Deadlines, re-read first-party.**
- **Evercore ISI 3260 (S&T, 90) + 3262 (ER, 85): CLOSED, not submitted.** Oleeo reads *"close November 15, 2026"* and *"closed to applications."*
- **SIG 11259 Capital Markets (83): CLOSED, not submitted.** Its close was ESTIMATED at 11-16 from its siblings. 11259, 11148 and 11491 are all gone from careers.sig.com/api/jobs; the live Discovery reqs are Hong Kong April 2027 only.
- **Citi Markets S&T SA (46): CLOSED.** jobs.citi.com reads *"no longer open"*.
- **Broadridge (52, outside the cap):** `canApply: true`, *"Application Deadline: November 27th."* **10 days.**
- **Berkeley 12-06 (19d), Thrive 12-11 (24d), RBC 2028 12-31 (44d), NYL 12-31 (44d), Fox 01-10 (54d):** all re-read first-party, all unchanged.

Not re-read: DTCC x4 (12-04, Oracle Cloud), Rotman (12-04), MIT (12-06, login wall), Future Founders (12-06), NBCU (unverified).

**Status sync.** Four roles moved open -> applied: Graham Capital (89), Gemini Prediction Markets Ops (81), Kalshi GTM-AI (78) and Gemini PM (75). Kenneth marked each draft `approved` + `submitted: yes` on 11-11, but the role files never moved, so `queue_query` kept counting submitted roles as open qualifiers. Applied total: 15.

**(B) Sourced: 1.** Brex, "Software Engineer, Intern  (Summer 2027)", San Francisco hybrid (3 office days a week), June-Sept 2027, $55/hr, class year stated none. Scored 66 on fit, then **KILLED by the NY-only seat gate** (San Francisco, `drop_reason` recorded; `queue_query --check` caught hunter filing it as watch first). No own-portal web sourcing this pass: five packets sit pending review, and the last five queue items drained unsubmitted. More inventory moves nothing. Kills: 1 (Brex).

**(C) Packets: 0 new, 1 revised.** New York Life (70) got its first fresh-context reviewer pass; it had been owed since 11-12.
- The reviewer's unsupported-claim flags were artifacts of the bundle: it saw only the ATS summary, not the page. Every flagged number prints on the MASTER text layer.
- Real fixes, one round: "rebuilt" was cut to "systematized", a placeholder was removed from the process answer, P3 was re-anchored on the posting's customer-experience pilots, and the teamwork and data answers were tightened.

Gates:
- `cv_route check`: 0 MISSING.
- `claims`: 0.
- `prose`: 2 (the same two BBVA files as 11-14, left for a human).

**Under-delivered, named.** DTCC Financial Risk & Governance (44) and Model Risk Management (46) are `open`, eligible no (Spring 2028), close 12-04, with no packet. The class-year rule says route open *with* a packet, but drafts/README files them as "no packet by design (<70)". Not built this pass. They'd sit behind five higher-scoring dated items and couldn't enter the cap anyway.

**Queue.** Berkeley 19d, Thrive 24d, RBC 2028 44d, NYL 44d, Fox 54d. All packets were extracted verbatim from the role files by script. Nothing on the board closes inside 14 days except Broadridge (10d, 52, outside the cap).

**Throughput, measured.** Five queue items closed unsubmitted in five days (DJ, SC, EVR x2, SIG). All four drafts marked approved on 11-11 were submitted the same day. Review approval is the conversion step, and all five live queue items read `review: pending`.


## Pass 2026-11-14 (hunter daily, ~13:30 ET)

**(0) Sweep (12:45).** 55 boards, 6,331 postings, **0 net-new**. Drift 7, none of it a closure:
- Belvedere 502 was transient: the Lever API returned 200.
- Citadel Securities 403 is the known bot wall.
- Future Founders RemoteDisconnected was transient: the page returned 200 and is now dated (see A).
- Robinhood MOVED is the Greenhouse host redirect: API 200, updated 11-13.
- Berkeley, MIT and Valiant 401 are login walls (known).

The Old Mission board was unreachable again. CV routing: 0 MISSING.

**(A) Deadlines.** Re-read the queue first-party at ~13:10 ET:
- **Dow Jones B2B Sales (82): CLOSED, not submitted.** The stated close 11-13 has passed. Req 55863 is gone from the live Workday list (4 postings under "Summer 2027 Internship", no B2B Sales req), and the job endpoint now returns 403. Status open -> closed.
- **Evercore ISI 3260 + 3262 (Oleeo, HTTP 200):** *"close November 15, 2026"*. **1 day.**
- **Standard Chartered 63952 (back from maintenance):** *"Posting End Date: 15/11/2026"*. **1 day.**
- **SIG 11259:** still no stated close. Siblings 11148 and 11491 still *"Applications will close November 16, 2026"*. **2 days, ESTIMATED.**
- **Citi Markets S&T SA (46, outside the cap):** still `canApply: true` a day past its *"Anticipated Posting Close Date: Nov 13, 2026"*. Revisit moved to 11-16.
- **Broadridge Business Internship (52, outside the cap):** *"Application Deadline: November 27th"*, rolling review. **13 days.**
- **Future Founders Fellowship (63, watch):** now dated first-party: *"Apply by December 6 for early decision or January 10 for regular decision."* closes = 12-06 (22 days). Still below 70 on the Chicago-retreat logistics, so no packet.

Not re-read: Berkeley 12-06 (22d, Google Form), Thrive 12-11 (27d), RBC 2028 12-31 (47d).

**(B) Sourced: 0.** Own-portal web pass across three lanes, every strong lead already on the board:
- S&T sophomore insight: HSBC, TD Cowen, Wells Fargo, Daiwa, Natixis, Credit Agricole.
- VC and founder fellowships with Dec-Feb deadlines.
- AI-startup Summer 2027 ops/GTM seats.

**Seen, not boarded (do not re-source):**
- **Eulerity** (NYC AI marketing): "AI Intern - Office of CEO & Head of Product" and "Product Marketing Intern - AI & Automation". First-party on Greenhouse (4722871006, 4722805006). $18-20/hr, 15-30 hrs/wk in person, "Start Date: Immediate". Not a Summer 2027 seat, and the work (recruiting and sourcing, video content) uses none of his edge.
- **2048 VC fellowship:** restricted to Boston schools, and the post is from the prior cycle.
- **Georgetown Venture Fellows, Vanderbilt Summer Venture Immersion, Penn State Propel:** each limited to its own students.
- **Honors Fund Venture Scout:** Oct 31 deadline has passed, no year stated.

Unverified aggregator leads, not boarded: Pace FDE Intern (engineering seat) and Etched GTM Intern (no date or location shown).

Kills: 0 role files. Dow Jones is an expiry, not a kill.

**(C) Packets: 0 new.** No open 70+ role is without a packet. queue_query finds 9 dated qualifiers and 26 undated ones, all `packet: drafted`.

Gates:
- `cv_route check`: 0 MISSING.
- `claims`: 0 packets cite a bullet the attached page lacks. It ran on the pinned interpreter; bare `python` prints "could not load bin/resume".
- `prose`: flags 2 BBVA files. The GTB prose names "BBVA GTB" against frontmatter AI FOUNDER, and the STF prose names IB against frontmatter FINANCE. These were left for a human, because `--write` would rewrite packet prose, and both are undated and outside the queue.

Reviewer still owed on Ramp, Robinhood and New York Life, all behind the cap.

**Queue.** Evercore ISI S&T, Evercore ISI ER, Standard Chartered, SIG, and Traders at Berkeley (moved into slot 5 by close date). `queue_query --check` PASS. Deferred above the cap, all packeted: Thrive (12-11), RBC 2028 (12-31), NYL (12-31), Fox (01-10).

**Throughput, said plainly.** 41 live packets: 37 pending review, 4 approved, 4 submitted. That is extro's drafts-not-sent shape. Another packet this weekend would add inventory, not applications. The only thing that moves the metric is the next 36 hours: Evercore x2 and Standard Chartered by tonight, SIG by Sunday night.

## Pass 2026-11-13 (hunter daily, 21:45 ET)

**(0) Sweep.** 55 boards, 6,330 postings, **3 net-new**:
- Ramp Risk Strategy Intern: boarded.
- Robinhood Corporate Finance Intern (Summer 2027): boarded.
- Point72 Quantitative Developer Intern: gh_jid 7609197002 is already on the board (watch 46). The sweep saw it on the other Greenhouse host. Not new; logged.

Drift 12, none of it a closure:
- 6 are Workday tenants returning HTTP 521, Workday's own maintenance page, platform-wide at 21:35 ET: Dow Jones, Citi, Blackstone BXPE, Broadridge, State Street, Houlihan.
- Standard Chartered 404 is the whole jobs.standardchartered.com site in "Site Maintenance" (root, sitemap and RSS all down).
- Citadel Securities 403 is a bot wall.
- Berkeley, MIT and Valiant 401 are login walls.
- Future Founders is transient.
- Old Mission board unreachable.

**(A) Deadlines.** Queue first:
- **Dow Jones closes TONIGHT (0 days).** It couldn't be re-read because Workday is down. Stated close 11-13 per the 11-12 read.
- Evercore ISI 3260 and 3262 re-read on Oleeo: "close November 15, 2026" (**2 days**).
- Standard Chartered: "Posting End Date: 15/11/2026" per the 11-12 read (**2 days**). Its site is in maintenance tonight. If the req 404s after the site returns, it was pulled.
- SIG 11259: still no stated close; siblings still "November 16, 2026" (**3 days, ESTIMATED**).
- Outside the cap, Citi Markets S&T SA's anticipated close is tonight. Workday is down.

Nothing else on the board is within 14 days: Berkeley 12-06 (23d), Thrive 12-11 (28d). Not re-read tonight.

**(B) Sourced: 2.** Both came from the sweep. No own-portal web search this pass: it was a late Friday run on a box under its RAM floor.
- Ramp, "Risk Strategy Intern", NYC HQ, "$8K per month", "graduating December 2027 or later" (eligible). Scored **78**, lane ai.
- Robinhood, "Corporate Finance Intern (Summer 2027)", NYC, $33/hr, no class year stated (eligible: unclear, since the sibling seats screen for 2028). Scored **71**, lane corp-dev.

Kills: 0 new.

**(C) Packets: 2.** Ramp is on AI FOUNDER and Robinhood on FINANCE. ATS hard checks pass on both (exit 0). Both use only bullets printed verbatim on the attached page. Both carry a PLAYBOOK §8 checklist, and the swap test passes. The Robinhood form has a broker-dealer outside-activity disclosure: hunter drafted the answer (Auctus and Alt. Ego), and Kenneth must confirm it. The **reviewer was NOT run** on either, because the box is under its RAM floor. Ramp, Robinhood and New York Life all owe a reviewer pass before they're queue-eligible. All three sit behind the cap anyway.

**No open role scoring 70+ is without a packet.** All three that a first scan flagged (Baird 76, Dow Jones 82, RBC 2028 88) read `packet: drafted` when grepped directly. The scan was splitting frontmatter on a `---` inside a field value.

**Queue.** The same five, with the countdown restated for Friday. Packets are untouched and verbatim. Once these five close (all by 11-16), RBC 2028 GM S&T (88) takes slot 1.

## Pass 2026-11-12 (hunter daily)

**(0) Sweep.** 0 net-new across 55 boards and 6,315 postings. All 16 drift lines are resolved:
- 8 were URL moves to the same posting, Evercore ISI S&T opp 3260 among them.
- 2 closed: Bridgewater IA 2027 (Greenhouse 404) and Melius. Melius was already closed, but its quoted status kept it in the sweep.
- 3 are login or bot walls, not evidence of closure: Citadel Securities, MIT and Valiant.
- 2 were transient: Future Founders and Palantir.

**(A) Deadlines, re-read first-party.** Nothing moved:
- Dow Jones: "Application Deadline: November 13, 2026" (**1 day**; last safe evening is today).
- Citi Markets S&T SA: "Anticipated Posting Close Date: Nov 13, 2026" (1 day, outside the cap).
- Evercore ISI 3260/3262: "close November 15, 2026" (**3 days**).
- Standard Chartered: "Posting End Date: 15/11/2026" (**3 days**).
- SIG 11259: no date stated; siblings 11148 and 11491 say "close November 16, 2026" (**4 days, ESTIMATED**).
- Thrive: "December 11, 2026" (29 days). Its revisit is re-dated to 11-19.
- Traders at Berkeley: "December 6, 2026 at 11:59 PM PST" (24 days).
- Fox: "January 10, 2027" (59 days).
- Deutsche Bank Develop has passed its 11-04 close and is now **closed**.

Nine overdue revisits were actioned:
- New York Life BS&O went from unverified to **open 70** ("accepted through December 31st, 2026").
- RBC Sophomore Insights **killed**: no window after October.
- Nasdaq IA **closed**: the req was pulled.
- UChicago, Point72 Academy, SEO, Tower Ventures, Maxim and Tulane were re-dated.

**(B) Sourced: 1.** RBC Capital Markets, "2028 Capital Markets, Global Markets Sales & Trading Summer Analyst", New York, R-0000191757, read via Workday CXS. Eligibility, verbatim: "entering the final year upon completion of the program". That is class of 2029, **his own flagship cycle**. "Application Deadline: 2027-01-01", $110,000. Scored 88.

**(C) Packets: 7.** All 7 are ATS pass. The reviewer ran on 6 and each was revised once; none of them found an invented number.
- RBC 2028 GM S&T (88)
- BBVA GTB Advisory Data & AI (82)
- Bridgewater IA Intern 2028 (78)
- Traders at Berkeley (76)
- BBVA Structured Trade Finance (70). BBVA states no limit on applications.
- Brownstone (70), rebuilt from scratch
- New York Life BS&O (70). Reviewer **not run**, so it is not queue-eligible until reviewed.

**No open role scoring 70+ is left without a packet.**

**Resume drift, fixed.** At 11:10 today Kenneth set content.py to "GPA: 3.9 / 4.0" on every variant and dropped "Expected May 2029" from the page. Only MASTER had been rebuilt. Hunter ran `bin/resume/fit.py`, and all seven base PDFs now print 3.9 on one page. 24 open packets were aligned 3.8 -> 3.9 inside `## Packet` only; logs are untouched. 11 tailored PDFs still print 3.8 (S&T Evercore ISI, S&T RBC GM 2028, BBVA GTB x2, and others). The queue says to attach the base variant until those are regenerated.

**Track gate.** The two Bridgewater Macro Immersions are killed (S&T-only rule, no `track_call_by`), and both files are kept. The track gate now shows 0 violations.

**Queue.** It holds the same five, rebuilt verbatim from the role files. queue_query --check: PASS. The "tonight" decay strings are gone.

Deferred above the cap, all packeted:

| Role | Close | Days |
|---|---|---|
| Berkeley | 12-06 | 24 |
| Thrive | 12-11 | 29 |
| NYL | 12-31 | 49 |
| RBC 2028 | 2027-01-01 | 50 |
| Fox | 2027-01-10 | 59 |

RBC 2028 takes slot 1 when the current five clear on 11-16.

**Gates.**
- cv_route check: missing 0, review 15.
- prose: 2 deliberate flags, the BBVA packets naming the wrong-PDF swap on the 11-11 Review page.
- claims: the loader is still broken ("could not load bin/resume"), so hunter's pdftotext GPA scan stands in.
- track_gate: 0.
- drafts.py: 40 live with packet, 36 pending review, 4 submitted.

Brief: JARVIS/wiki/raw/agents/hunter/2026-11-12-hunter-daily.md

## Pass 2026-11-08 ~09:05 (hunter re-fire, packet mode)

**What this pass did:** it cleared two of the five under-delivered packets the 07:18 pass named. **BNP Paribas Open Sophomore Opportunity Summit** (83, Global Markets, virtual Jan 13-14 2027, no deadline printed) and **Tudor Summer Internship 2027** (82, Revenue, NYC, $35-55/hr, no deadline printed). Both postings were re-read first-party (usa.bnpparibas HTTP 200; Greenhouse board API HTTP 200, updated 2026-10-27). Tudor's form questions came from the public `?questions=true` API: no essays, an optional cover letter, a GPA bucket and a hard 3.5 floor. ATS on both: exit 0, hard checks PASS (S&T 30.0%, BUYSIDE-SELLSIDE 43.3%). Tudor deliberately diverges from the profile.yml S&T default (`cv_variant_note`). cv_route check: missing 0, review 8. claims: 0. prose: 0. drafts.py: 35 live packets, 2 written. Reviewer NOT run on either (box under its RAM floor, no subagents).

**Queue:** unchanged at five (DJ 5d / Evercore ISI S&T 7d / Evercore ISI ER 7d / SC 7d / SIG 8d est). BNP and Tudor are undated, so they sit above the cap behind Graham. JPM Markets SA Research still closes tonight (outside the cap, packeted). Closes not re-read again this pass (last first-party reads 05:00-07:15 today).

**Sourced 0.** Sweep 06:40 showed 0 net-new. No web sourcing was done this pass.

**Still owed (UNDER-DELIVERED):** Bridgewater IA Intern 2028 (78, heavy form: test score and transcript), Traders at Berkeley Trading Competition (76, closes 2026-12-06, 28 days) and Brownstone (70, drafted-stale) have no current packet. The blocker is the 20-turn budget, plus the RAM floor ruling out parallel packet subagents. The 14 sweep URL-drift lines (6 MOVED/200, 5 FAIL 401/403/404, Melius 404) were not worked this pass either. Melius SWE 404 is the one most likely to be a real close.

## Pass 2026-11-08 ~07:15 (hunter daily)

**(0) Sweep.** 0 net-new across 55 boards and 6,337 postings. Drift is 14 lines, up from 12. The two new ones are 401s on the Traders at Berkeley and Traders at MIT competition apply links, both on rows filed this morning. Berkeley's is a Google Form behind a login wall, not a dead page. The other 12 are the known redirects plus Melius (already `closed`), the Citadel Securities 403 (stays `unverified`) and Valiant.

**An unlogged session ran before this pass.** About 56 role files carry 2026-11-08 edits from roughly 03:00 to 05:35. That session re-read Evercore ISI x2, SIG and Graham first-party, verified BNP Paribas Open Sophomore Summit (unverified -> open, 83), reposted Citi's close, and filed at least 8 net-new roles: JPM Markets SA Research, Bridgewater 2028 IA Intern (78), Tudor Summer 2027 (82), Traders at Berkeley competition (76), and DTCC x4. **It wrote no packet, no queue, no state and no run marker.** This pass picks up from there.

**(A) Deadlines, re-read first-party.** Dow Jones: "Application Deadline: November 13, 2026", canApply true (**5 days**). Standard Chartered: "Posting End Date: 15/11/2026" (**7 days**). Evercore ISI 3260 and 3262: "close November 15, 2026", read ~05:00 today (**7 days**). SIG 11259: no stated date, so 11-16 stays an ESTIMATE (**8 days**). **JPM 2027 Markets SA Research:** ExternalPostedEndDate `2026-11-09T05:00:00+00:00`, which is **midnight ET tonight (0 days)**. **Citi Markets S&T SA 2027:** "Anticipated Posting Close Date: Nov 13, 2026" (**5 days**, estimated). Nothing on the board moved against its recorded date.

**(B) Sourcing.** None from this pass, on purpose. The earlier session already filed 8+ roles today, 33 live packets sit at 0 submitted, and 5 open 70+ roles are still unpacketed. More inventory is exactly the extro failure.

**(C) Packets: 2.** (1) **JPM Markets SA Research** (44, class-year rule): built from scratch. Form answers, a statement, five short answers and math-test prep, all from lines the S&T PDF prints. The Merck thesis content is left to Kenneth on purpose. ATS PASS. (2) **Citi Markets S&T SA** (46): drafted-stale -> drafted. Cut 3 Stillman Exchange claims. Fixed "Node, Python and Postgres" -> "Node and Postgres" and "970+ verified targets" -> "970+ target outbound pipeline", as printed. Fixed a false timeline ("a year ago none of the three existed"; HSF started Aug 2025). ATS PASS. **The reviewer did not run on either** (box at 2.5 GB free, commit 90%). Both sit outside the 5-item cap (scores 44 and 46) and are surfaced in the countdown because they close first. `cv_route.py check`: missing 0, review 15. `prose`: 0 disagree. `claims`: the loader is still broken, so both packets were checked by hand against S&T PDF pdftotext. `drafts.py`: 33 live with packet, 2 written, 0 approved, 0 submitted.

**UNDER-DELIVERED: 5 open roles scoring 70+ have no current packet.** BNP Paribas Open Sophomore Opportunity Summit (83, a markets-scoped sophomore insight programme, undated, January 13-14 event; les-00002 says same-day packet, so it's **first next pass**). Tudor Summer Internship 2027 (82, rolling). Bridgewater 2028 Investment Associate Intern (78, rolling). Traders at Berkeley competition (76, closes 12-06). Brownstone (70, drafted-stale on the WOW Brand opener). Also owed under the class-year rule: DTCC Model Risk (46), Financial Risk Governance (44) and the open DTCC rows (close 12-04). Blocker: the turn budget went to the two closes that land first (JPM tonight, Citi in 5 days), and the box can't run subagents.

**Queue split (paid, counted):** 0 remote / 1 hybrid (Dow Jones $28.00) / 2 in-person (Evercore ISI x2, $115,000 base). SC (unpaid, insight exemption) and SIG (insight) sit outside the split. Remote is still empty. CRM: no contact at Dow Jones, Evercore, SC, SIG or JPM Research. Citi's `dirk-willer.md` stays parked for Early ID.

## Pass 2026-11-07 15:46 (hunter re-fire)

**(A) Deadlines.** The 07:09 pass re-read all five queue closes first-party, and nothing on the board has a close inside 24 hours, so no re-read this time. Countdown from Saturday 11-07: DJ 6d / Evercore ISI S&T + ER 8d / SC 8d / SIG 9d (ESTIMATE). Loop Capital Municipal (Paycor Job Id 417) re-read first-party: HTTP 200, 1 opening, $22-30/hr, June 7 - August 13, 2027, rising junior/senior, no close stated. Sweep drift (12): Melius was already `closed`. The MOVED lines are Greenhouse/Oleeo redirects on roles verified 11-04 or later, and the Citadel Securities 403 stays `unverified`.

**(B) Sourcing.** Sweep: 0 net-new. No open-web sourcing: 33 drafted / 0 submitted, so supply is not the constraint.

**(C) Packets.** The `cv_route.py claims` loader is still broken, so hunter ran its own scan: pdftotext on every PDF a live `drafted` packet attaches, then a check of the Packet section for claim tokens the page doesn't print. **Queue item 2 (Evercore ISI S&T, closes in 8 days) still carried five Stillman Exchange / weekly-column claims** after this morning's one-line cut. All five are cut in the role file and the queue copy, and nothing was added. **Loop Capital Municipal rebuilt.** It had two defects: the Stillman Exchange line, and a WOW Brand 1,100+ opener that the S&T PDF also doesn't print. The packet went drafted-stale -> drafted, resume_as_of 2026-11-07. Its referral path was corrected: `loop-capital-recruiting.md` and `kevin-di-russa.md` both exist. The reviewer was NOT run on the rebuild. **Brownstone Investment Group** (70, undated) goes drafted -> drafted-stale: its coverage half opens on WOW Brand, and the S&T page doesn't print it. Rebuild owed. Loop Taxable's letter carries one profile-sourced claim the resume doesn't print, "carried a quota in door-to-door field sales". It was already flagged for Kenneth in that packet's What's-missing list, and Rilla's file records that neither the SALES PDF nor content.py supports it, so confirm it before pasting. `cv_route.py check`: missing 0, review 8.

## Pass 2026-11-07 07:09 (hunter daily)

**(A) Deadlines, re-read first-party before anything else.** Dow Jones B2B Sales: "Application Deadline: November 13, 2026", canApply true (**6 days**, Friday). Evercore ISI S&T (3260) and Equity Research (3262): "Applications open September 9, 2026, and close November 15, 2026", and both Oleeo pages rendered on the first try (**8 days**, Sunday). Standard Chartered: "Posting End Date: 15/11/2026" (**8 days**). SIG: 11148 Quant Trading and 11491 Trading System Engineer both state "Applications will close November 16, 2026". 11259 Capital Markets still states no date, so its 11-16 stays a labelled ESTIMATE (**9 days**). Thrive: "Application Deadline December 11, 2026" (34 days). Sweep drift: 12 lines, all previously known. Nothing on the board moved.

**(B) Sourcing.** Sweep: 0 net-new across 55 boards and 6,346 postings. **No open-web sourcing, on purpose.** 33 packets are drafted and 0 are submitted, and all five queue slots close inside 9 days. More inventory would repeat extro's failure. Empty lanes are unchanged: remote-paid has no dated packet, and bulge-bracket SA seats stay class-year blocked until the Summer 2028 cycle opens (~early-mid 2027).

**(C) Packets.** **Dow Jones finally got its reviewer pass** (RAM 1,934 MB free, above the hook floor). Verdict: NOT READY, with two blocking defects. "Nobody asked me to rebuild WOW Brand's prospecting" isn't on the page. The rejection answer had Primerica (Aug) teaching the lesson behind WOW (May-Aug), which runs the dates backwards. It was revised once, and the role file and queue carry the new text verbatim. Two gaps only Kenneth can close are flagged in the packet: Word/PowerPoint (the PDF prints Excel only) and no closed sale on the page. Claims sweep (`cv_route.py claims` still can't load bin/resume, so hunter scanned the Packet sections directly): Rilla had 2 leftover "3.9" lines from the 11-05 rebuild, now fixed to "3.8 expected GPA". **Evercore ISI S&T** carried one short-answer sentence citing the Stillman Exchange, which the S&T PDF doesn't print. It's cut, nothing added. **Loop Capital Municipal S&T** (74, undated) cites Stillman Exchange too, so it goes `drafted-stale` and a rebuild is owed. **Under-delivered:** Loop Muni is now an open score-70+ role without a current packet.

**Queue split (paid, counted):** 0 remote / 1 hybrid (Dow Jones $28.00) / 2 in-person (Evercore ISI x2, $115,000 base). SC (unpaid, insight exemption) and SIG (insight programme) sit outside the split. Remote stays empty. CRM: no contact at Dow Jones, Evercore, Standard Chartered or SIG. Cold applications.

## Pass 2026-11-06 17:40 (hunter daily)

**(A) Deadlines, re-read first-party before anything else.** Dow Jones B2B Sales "Application Deadline: November 13, 2026" (7 days). Evercore ISI S&T and Equity Research, "close November 15, 2026": the Oleeo pages rendered on the first try today (9 days). Standard Chartered "Posting End Date: 15/11/2026" (9 days). SIG 11148 "Applications will close November 16, 2026"; 11259 Capital Markets still states no date, so its close is set to 11-16 as a labelled ESTIMATE (10 days). Thrive "Application Deadline December 11, 2026" (35 days). Graham live on Greenhouse, rolling. Lazard AM Quant Research revisit actioned: live, eligible ("graduating in 2029"), stays watch 64 on edge, next revisit 12-04. Sweep drift: 12 lines, all previously known (Melius already closed; Citadel Securities Discover still unverified behind a 403).

**(B) Sourcing.** 13 sweep net-new read first-party, 13 killed. 6 new kill files: IMC Quant Performance Engineer (Chicago, perf-eng), Notion SWE Frontend and iOS ("Must graduate before Summer 2028", CS track), Perplexity Research Fellowship (needs a 1-year leave of absence), Stripe Controllership (master's only), Stripe Product Design (design degree and portfolio). 7 were re-posts of roles already killed (Keyrock x4, Perplexity MTS x2, Ramp CX, a full-time $65-70k new-grad job). **No open-web sourcing this pass, on purpose:** 33 packets are drafted, 0 are submitted, the queue is full with five closes inside 10 days, and 19 more 70+ roles with packets sit above the cap. More inventory would repeat extro's failure.

**(C) Packets.** 0 new. 4 queue packets (Evercore ISI S&T, Evercore ISI ER, SC, SIG) had their GPA aligned to the PDF wording ("Expected GPA: 3.8 / 4.0"). apply-queue.md rebuilt from the role files verbatim, countdown recomputed from Friday 11-06. No open role scoring 70+ is missing a packet. The reviewer pass did not run (box below its RAM floor); Dow Jones has never had one. CRM: no contact at Dow Jones, Evercore, Standard Chartered or SIG.

## Pass 2026-11-05 09:15 (hunter re-fire)

1 sourced with a packet (Dow Jones B2B Sales Intern, 82, closes 11-13, paid $28.00, hybrid NYC). 2 stale packets rebuilt: Flow Traders (75) and SIG Discovery Capital Markets (83). Both are back to `drafted`, and **no open score>=70 role is left without a current packet.** 0 submitted. Queue: all five slots close inside 11 days (DJ 8d, Evercore ISI x2 10d, SC 10d, SIG 11d). Thrive, Fox and Graham are deferred. Sourcing subagent: 0 verified net-new in S&T insight (the board already holds nearly every live markets programme; the next wave is Feb-Mar 2027), 0 in VC, 8 killed with role files (PEAK6 Bootcamp, Optiver FutureFocus, Jane Street INSIGHT, Jane Street FTTP, HRT WiTTI, Virtu Winternship, Lincoln shadow, Cantor Haverford), 2 Jane Street watch rows (Preview, SEE: no dates), 1 unverified (New York Life BS&O). Flow Traders reviewer finding that applies board-wide: packets saying "3.8" or "3.8 GPA" should say "3.8 expected GPA", the PDF’s wording. Only Flow Traders is fixed so far.

## Pass 2026-11-05 (hunter daily)

0 sourced, 21 packets rebuilt, 0 submitted. GPA 3.9 -> 3.8 across every open packet that cited it, to match the 11-04 PDFs. Broadridge close moved 11-13 -> 11-27. Standard Chartered 11-15, Thrive 12-11, Fox 01-10 and Graham (rolling) were re-read first-party. Evercore is bot-walled; the 11-04 23:45 read stands. Lanes: S&T insight is the only lane with dated work this month (Evercore ISI, SC). AI and founder-edge are rolling (Quadrillion 91, xAI 81, Emergent Ventures 81). pe-vc is Thrive 12-11. Sales is Fox 01-10. No new remote seat cleared.

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

# STANDING RULE, 2026-10-11: INSIGHT PROGRAMS ARE S&T-ONLY. READ BEFORE SOURCING.

Kenneth: *"I only want S&T related tracks for insight programs no IB unless the S&T track is through that."*
Keep S&T / markets / prop / market-making programs. A bank-wide program counts **only through its Markets track**
(`markets-scoped`, `st_track:` names it, every answer written for Markets). IB-only and no-markets programs are
`killed`. Buy-side investing programs need an explicit `track_call`; Kenneth's call wins over OUTCRY's.
Schema and classes: `ROLE-SPEC.md` "Track gate". Enforced by `bin/career/track_gate.py` **before score**, inside
`queue_query.py --check`, `undated.py` and `drafts.py`. **A fit score never overrides it. Do not source IB-only insight days.**

OUTCRY's 2026-10-11 pass classified the 43 live insight programs. 14 dropped to `killed`: William Blair, Houlihan
Lokey IB Insight Day, Moelis LDP, Moelis Discovery, Centerview, KeyBanc, Scotiabank Houston IB, Guggenheim FOCUS, BNY
Summit, Wells Fargo Discovery, Evercore WM panel, BCG Launch, KPMG Advisory, Bain BEL. Two more are buy-side drops:
PGIM Real Estate and Point72 Coffee Chats. 7 are held `unconfirmed`: JPM Fellowship, Barclays Discovery, RBC,
Raymond James, Stifel, Macquarie, SEO. Run `py bin/career/track_gate.py` for the live list.

---

# STANDING RULE, 2026-10-13: PAID ROLES ONLY, SPLIT 50% REMOTE / 25% HYBRID / 25% IN-PERSON. VOLUME FIRST.

Kenneth: *"do remote and that are paid as a primary, then hybrid paid as second option and in person paid as a
third option. 50%, 25%, 25% applications split for focus on volume sent."*
Unpaid = excluded from sourcing and packets. Unstated pay = `pay: unverified`: keep the row, don't count it toward the
split. Rank inside each bucket as before. More submittable packets over polish; the five-field gate, ATS gate and
reviewer pass all still apply. Never fabricate, never submit. Schema (`work_mode:`, `pay:`, `pay_note:`) and the open
conflicts: `ROLE-SPEC.md` "Pay + work-mode split". **Every pass reports the queue's split against 50/25/25.**

**Queue split, 2026-10-13 (after the status-pass rebuild):** by work mode, 3 remote (NEA, Citi EI, MS EI) / 0 hybrid /
2 in-person (TD, Evercore ISI). **Paid and counted: 1 remote (NEA, "NEA will provide each Fellow with a stipend") /
0 hybrid / 1 in-person (Evercore ISI, "$115,000" base).** Citi, TD and MS state no pay, so they are `unverified` and
sit outside the split. Whether insight programs are exempt from the paid rule is Kenneth's call (ROLE-SPEC open
conflict 1). Hybrid is empty. His own fall LinkedIn sends split 3 remote / 11 hybrid / 12 in-person / 19 unstated.

---

# 0. HUNTER DAILY, 2026-11-04 (23:45 ET, late re-fire): EVERCORE 11-15 CONFIRMED FIRST-PARTY. IMC RA INTERN PACKET ABOVE THE CAP. FIGMA PHD KILLED

**Queue (5, unchanged):** Evercore ISI (90, 11-15, **11d**) / Standard Chartered (82, 11-15, **11d**) / Thrive (84, 12-11, 37d) / Fox (73, 01-10, 67d) / Graham Capital (89, undated).

**(A) Re-verified first-party tonight:** Evercore ISI Oleeo page rendered on the 7th automated try, "close November 15, 2026" (first fresh read since 10-22). SC "Posting End Date: 15/11/2026". Thrive "Application Deadline December 11, 2026". Fox "General Application Deadline: Sunday, January 10, 2027". Graham Greenhouse API 200. Drift (12) is all lines the 07:32 pass already actioned: Melius 404 closed, Citadel Securities 403 and Valiant 401 still need a real browser, the MOVED rows are benign redirects.

**(B) Sourced:** 2 sweep net-new, both decided first-party. IMC Research Analyst Intern Summer 2027 (Chicago, "accommodations included", "Base Salary: $165,000"): grads Sept 2027-July 2028, class-year miss, so `open` with a packet under the class-year rule, eligibility 0, score 49, `seat: away` + `housing: provided`. Figma PhD Intern SWE Interaction Design: killed (senior PhD only). No web sourcing: both empty-lane gaps (remote, ai dated) are unchanged since 07:32 and the box ran one pass already today.

**(C) Packets:** 1 (IMC; form answers for all 21 fields, no essay; HS year and SAT/ACT are Kenneth's to supply). Above the cap, not queued. Still owed: Flow Traders (75) `drafted-stale` on the Stillman Exchange line.

**Claims sweep (23:50):** every resume variant now prints "Expected GPA: 3.8 / 4.0" (Kenneth 11-04 via OUTCRY; `bin/resume/content.py` line 20). `cv_route.py claims` still can't load `bin/resume`, so hunter grepped the packets directly: 23 live packets cite 3.9 -> `drafted-stale` (anthelion-capital-quant-dev-research-intern-2026-2027, auctor-swe-intern, brownstone-investment-group-internship-2027, capula-2027-trading-and-research-summer-internship, deutsche-bank-develop-sophomore-2026, evercore-isi-equities-sales-trading-2028, fox-ad-sales-intern-s2027, gelber-group-discretionary-trading-internship-s2027, graham-capital-summer-internship-2027, group-one-trading-analyst-intern-s2027, hof-capital-vc-investment-intern, loop-capital-municipal-sales-trading-intern-2027, loop-capital-taxable-sales-trading-intern-2027, quadrillion-labs-swe-intern-s2027, rilla-generalist-intern-2027, seo-career-financial-services, sig-discovery-event-virtual-2026, sig-discovery-program, standard-chartered-insight-program, tower-research-quant-trader-researcher-intern-s2027, trillium-summer-2027-equity-trader-internship-nyc, tulane-imo-summer-investment-analyst-2027, xai-business-operations-intern-s2027). **UNDER-DELIVERED:** Evercore ISI 2028 Equity Research (open 85, 11-15, 11d) has no packet; it became queue-eligible when the 07:32 pass fixed its seat tag, and queue_query now ranks it into the five ahead of Graham. It's first thing on the next pass, together with the GPA rebuilds and Flow Traders.

---

# 0. HUNTER DAILY, 2026-11-04 (07:32 ET): NCRAM CLOSED, GRAHAM TO SLOT 5. FOUR SWEEP LEADS KILLED, EIGHT DRIFTED ROWS CLOSED

**Queue (5):** Evercore ISI 2028 Equities S&T (90, 11-15, **11d**, bot wall 6th miss) / Standard Chartered Spring Insight (82, 11-15, **11d**) / Thrive Fellowship (84, 12-11, 37d) / Fox Ad Sales (73, 01-10, 67d) / Graham Capital 2027 Summer Internship (89, no close date). Two items within 14 days: both close 11-15, 11 days out.

**(A) Re-verified first-party:** SC "Posting End Date: 15/11/2026"; Thrive "Application Deadline December 11, 2026"; Fox "General Application Deadline: Sunday, January 10, 2027"; Graham, Flow Traders, Gemini x2, Point72 QD, Point72 Academy, Trillium, GitLab and Jump all live on their APIs. **Closed:** NCRAM (1 Nov passed, no submission on record), Quantbot x2, Geneva Quant Trading, Maven, Virtu QR, Coinbase Strategic Finance, Ramp CX. 10 overdue revisits plus 1 due today, all actioned or re-dated.

**(B) Sourced:** 4 sweep net-new, all killed with role files (Anthropic Frontier Academy Marketing Lead, Geneva C++ Dev Intern, Vatic AI Research, Voleon Research). No web sourcing this pass. The box was under memory pressure, so no subagents ran, and the four dated lanes were already covered.

**(C) Packets:** 0 new. No `open` score>=70 role is missing a packet. Under-delivered: Flow Traders (75) is still `drafted-stale` (the Stillman Exchange line isn't placed on any variant in content.py). Point72 Academy 2028 (watch 80) is Kenneth-written by rule (GenAI ban) and flagged in the countdown.

**Lanes this month:** S&T is the only lane with dated work (2 insight/SA seats inside 14 days). `ai` and `founder-edge` have no dated items. Their qualifiers are undated (Quadrillion 91, Kalshi 78, Simular 78, Emergent Ventures 81). `pe-vc` is Thrive alone. `sales` is Fox alone. Remote is empty.

---

# 0. HUNTER DAILY, 2026-11-01 (20:55 ET): GUIDEPOINT 404 ON ITS CLOSE DAY. THRIVE PACKET RESTORED TO THE QUEUE. ONE SWEEP LEAD KILLED

- **Deadlines first.** First-party re-reads tonight: NCRAM opp page still renders (no closed banner, no date on the page; "1 Nov 2026" rests on the 10-29 list), **0 days**. State Street Workday endDate 2026-11-06, canApply true, **5 days**. Standard Chartered "Posting End Date: 15/11/2026", **14 days**. Thrive "Application Deadline December 11, 2026", **40 days**. SIG Predictions Cup ends 12:00pm ET Wed 11-04, held out by the unpaid rule. **Evercore ISI hit the Oleeo bot wall for the fifth automated read**, so 11-15 (**14 days**) still rests on 10-22. Kenneth opens it in a real browser before the sitting.
- **Guidepoint BD Intern: Greenhouse API 404 at 20:51 on its stated close day.** Status `closed`. `applied` stays empty because no submission is on record. If he submitted during today's sprint, OUTCRY flips it from his word.
- **Queue defect fixed.** Since 10-30 the manifest listed Thrive at #5 but `apply-queue.md` carried no Thrive packet. The 11-01 rebuild re-extracts all five packets verbatim from the role files. Manifest unchanged: NCRAM / State Street / Evercore ISI / SC / Thrive. **Fox Ad Sales (73, 2027-01-10) takes slot 5 when NCRAM drops tomorrow**, and it's the only qualifier above the cap.
- **7 due revisits read, none promoted.** Point72 Investment Services (watch 67: live, $90k prorated, still no class line, corporate functions), Virtu QR (60), Tower QT/QR (68), Two Sigma New Seekers (80, 2027 not posted), JPMC Fellowship (78; the page moved to `/jpmcfellowship`, no dates), 8VC (50; static markup carries both Open/Closed toggles, unreadable without a browser), Santander (closed, revisit cleared). All live ones now revisit 11-15.
- **Sweep 11-01 20:40: 1 net-new, killed.** Garda Infrastructure Engineer Intern: Wayzata, MN office IT seat, $40/hr, fails the NY seat gate. Role file written so no pass re-sources it. Old Mission board unreachable for a fourth run. The Future Founders drift FAIL cleared (200).
- **Under-delivered: Flow Traders QT Intern (open 75, rolling) has no live packet.** It has been `drafted-stale` since 10-30 on the "Staff Writer, Stillman Exchange" claim the S&T page doesn't carry. The rebuild is deferred to a pass where the reviewer can run: the box is under the RAM floor (2045 MB at session start) and the seat isn't dated.
- **Lanes.** S&T/markets: 4 of 5 in the queue. VC/founder-edge: Thrive. Sales: Fox, deferred. Remote and hybrid have **no dated paid packet** now that Guidepoint is gone, so the 50/25/25 split stays unmet on the remote side. Bulge-bracket SA seats remain class-year blocked until the Summer 2028 cycle opens (~early-mid 2027).
- **Checks.** cv_route check: ok 45 / MISSING 0 / review 1 (Gemini prediction-markets ops, AI FOUNDER on purpose). claims: 2 stale (Citi, Flow Traders), both already `drafted-stale`. prose: 0. track_gate: 0 violations. undated block PASS (22). drafts.py: 31 pending / 0 approved / 0 submitted.

---

# 0. HUNTER DAILY, 2026-10-30: GUIDEPOINT PACKETED ABOVE THE CAP (CLOSES SUN 11-01). FOUR SWEEP LEADS KILLED

- **The 08:00 scheduled pass failed on 10-29** (JARVIS-Agent-Hunter, error 0x800710E0, 09:31). This is its catch-up, started 17:19 on 10-29.
- **Deadlines re-read first-party 10-29.** NCRAM ("New York 1 Nov 2026" on Nomura's own job-board list; the opp page itself carries no date). State Street (Workday endDate 2026-11-06, canApply true). SC ("Posting End Date: 15/11/2026"). Thrive ("December 11, 2026"). SIG Predictions Cup ("Ends in 5 d 19 h", ~11-04). Guidepoint ("November 1, 2026"). **Evercore is not re-read:** the Oleeo "Quick Check Needed" wall is up for a third day, so 11-15 still rests on the 10-22 read.
- **Days from 10-30:** Guidepoint **2**, NCRAM **2**, SIG Cup ~**5**, DB Develop **5** (watch), State Street **7**, Evercore 16, SC 16, Thrive 42. Weekday fix: 10-31 is a Saturday, not a Friday.
- **Packet (1): Guidepoint Business Development Intern (Class of 2028).** NYC hybrid, paid "$25 — $25 USD", closes 11-01. It had sat at `watch` since 08-31, and Kenneth's 09-03 class-year override was never applied to it. Now `open`: lane corp-dev → sales, SALES resume, ATS pass, score 49 (eligibility 0/35). It goes **above the cap** because the ≥70 query can't see a class-year-override role. **Reviewer not run: RAM floor, 898 MB free.**
- **Sweep net-new (4), all killed, role files written.** Figma PhD Security Engineer Intern (PhD-only). Garda SWE Intern C# (Wayzata MN, seat gate). Keyrock DeFi Quant Trader (Credit) and Innovation Quant Dev (DeFi/Corp Dev) (six months in Brussels from 2027-03-01). The 10-30 12:40 sweep added Stripe Master's + PhD ML Engineer Intern; both killed (degree-level bar).
- **Stale packets (cv_route claims):** Citi Markets S&T SA 2027 and Flow Traders QT Intern cite "Stillman Exchange", which the attached S&T page doesn't carry. Set `drafted-stale`.
- **Overdue revisits actioned (4 + 1 due):** Contrary cleared (closed). Maxim and Tulane re-read, held, revisit 11-12. Lazard AM QR re-dated 11-06 without a re-read. SIG Cup revisit set to 11-03; its seat-gate FAIL is Kenneth's call.
- **Cap:** Fox Ad Sales Intern S2027 (73, closes 2027-01-10) is the sixth qualifier, deferred as the latest close.
- **Drift:** 14 lines, nothing new (3 FAIL explained, 11 MOVED benign). Old Mission's board unreachable for a second day.
- **No web sourcing beyond the sweep.** 32 drafted packets / 0 approved / 0 submitted is still the constraint, and two of them close Sunday.
- **Split:** the queue's five are 0 / 0 / 4 + SC (exempt). With Guidepoint, 0 / 1 / 4.
- **Rule back-sweep owed.** A rule change only reaches roles sourced after it unless a pass sweeps it back over the board. Guidepoint sat 58 days on the wrong side of 09-03. **16 other `watch` rows carry `eligible: no` with a live or undated close.** Each needs re-reading against the 09-03 rule; the list is in the 10-30 brief.

# 0. HUNTER DAILY, 2026-10-28: QUEUE REBUILT AROUND STATE STREET. SIX SWEEP LEADS KILLED. NO NEW PACKETS

- **Queue manifest rebuilt:** NCRAM (11-01, **4 days**) / State Street Markets Rising Junior 2027 (11-06, **9**) /
  Evercore ISI 2028 (11-15, 18) / Standard Chartered (15/11, 18) / Thrive (12-11, 44). DB Develop is out: JARVIS found
  no public application (the IB form is a post-selection RSVP), so it's `watch` with a revisit on 11-17. State Street is in
  on Kenneth's Boston yes. Thrive's packet is now inline. queue_query `--check` clears both manifest flags.
- **Deadlines re-read first-party today:** NCRAM (Nomura job board "Application Deadline: 1 Nov 2026"), State Street
  (Workday endDate 2026-11-06, canApply true), SC ("Posting End Date: 15/11/2026", Apply live), Thrive ("December 11,
  2026"). **Evercore is NOT re-read.** The Oleeo bot wall is up for the second day, so 11-15 still rests on the 10-22 read.
- **Sweep net-new (6), all killed, role files written:** Databricks SWE New Grad 2027 x2 (full-time, 2026-27 grads),
  Engineers Gate QR Intern (Master's/PhD, Singapore), Keyrock DeFi Quant Research and Quant Analyst HFT (six months in
  Brussels from 1 March 2027), Point72 Quantitative Software Developer Intern (systems programming, CS/eng; score 36).
- **Drift:** Melius SWE Intern → `closed` (off the Ashby board). Fresh Prints apply link 404s but Greenhouse is live, so
  apply_url is repointed (stays watch 66). Citadel Securities Discover 403 and Valiant 401 are walls. 15 MOVED are benign.
- **No sourcing beyond the sweep.** The own-portal S&T sweeps ran last evening, and 37 packets pending / 0 approved / 0
  submitted is the constraint. No open ≥70 role lacks a packet; the 12 un-packeted live roles are all under 70.
- **Split:** 0 remote / 0 hybrid / 4 paid in-person + SC (unpaid insight, exempt). Every dated ≥70 seat is in-person.
  Gemini PM Winter 2027 (75) is the one confirmed paid hybrid. Kalshi GTM AI (78) is remote with pay unstated.
  **Owed:** Simular, Contrary, Rilla, Revise Robotics and Auctor carry no `work_mode`.
- **Standing defects:** `cv_route claims` still can't load bin/resume (unchecked since ≥10-18). The SIG Predictions Cup
  FAIL is Kenneth's call. A decaying "45 days out" line in Thrive was caught by the check and removed.
- Brief: `JARVIS/wiki/raw/agents/hunter/2026-10-28-hunter-daily.md`.

# 0-prev. HUNTER DAILY, 2026-10-27 (late re-fire): THE FIVE OWED REVISITS READ. TWO LEADS KILLED. NO NEW PACKETS

- **Deadlines first.** Queue unchanged and still correct: NCRAM 11-01 (**5 days**), Deutsche Bank Develop 11-04 (**8**),
  Evercore ISI 11-15 (**19**), Evercore SA 11-15 (**19**), Standard Chartered 15/11 (**19**). State Street Markets Rising
  Junior (watch 81) ends 11-06 (**10 days**), still Kenneth's housing call. Thrive 12-11 (45) is first above the cap.
  NCRAM, DB, SC and Thrive were all read first-party earlier today; Evercore still rests on the 10-22 read behind the
  Oleeo bot wall.
- **Sweep net-new (2), both killed, read first-party on Greenhouse:** Aquatic Capital "Software Engineer, Early
  Career" (Chicago/NY) is a full-time rotational engineering hire, not an internship; he's enrolled through May 2029.
  Jump Trading "Campus Quantitative Researcher | Trading Team PhD/Postdoc (Full-Time)" requires "a strong academic
  background to a PhD level". Both are low-regret per les-00003.
- **Drift FAILs (2):** Melius SWE Intern Fall/Winter 2026 → `closed` (URL 404, absent from the Ashby board API). Valiant
  x BIG stock pitch: the 401 is the Google Form sign-in wall; the competition page renders, so it stays watch 67 until
  2027-01-02. The 15 MOVED rows are 200-redirects, same as the last four sweeps.
- **The five revisits the 01:25 re-fire owed, all read:** Point72 Academy IA 2028 (watch 80) still has no city, still
  has "no set application deadline ... until the program is at capacity", and still bans GenAI on the application, so
  hunter won't draft it. Revisit pulled to 11-03 because capacity closes it, not a date. **If you want it, you write it
  yourself.** Tower Research Ventures VC Intern (watch 72): part-time 20 hrs/wk, $500-1,000/wk, NYC, work mode still not
  stated, held on the 10-20 hybrid/remote rule, revisit 11-10. Ramp Applied Scientist (62) and Ramp SWE Frontend (55)
  are still live, unchanged, revisit 11-24. RBC sophomore insights (40): still no first-party 2026-27 posting, revisit
  11-10.
- **No open ≥70 role is missing a packet.** The 11 no-packet live roles are all under 70 by design. 37 packets wait in
  `drafts/`, 0 approved, 0 submitted through the folder. Sourcing more than this would repeat extro's 23-drafts-0-sent
  failure; the constraint is submissions, not inventory.
- **Standing defects:** `cv_route claims` still prints "could not load bin/resume -- nothing checked" (since ≥10-18), so
  packet resume claims go unchecked. `queue_query --check`'s one FAIL is still the SIG Predictions Cup paid-rule conflict
  (Kenneth's 10-26 revival). cv_route check: 0 MISSING, 14 REVIEW; prose: 0 disagreements; track gate 0.
- Brief: `JARVIS/wiki/raw/agents/hunter/2026-10-27-hunter-daily-late.md`.

# 0-prev-2. HUNTER DAILY, 2026-10-27: TWO PASSES RAN, FOUR NEW PACKETS, NEITHER WROTE THIS FILE

- **Two real passes ran today and neither touched this file — the actual bug this entry fixes.** An OUTCRY-dispatched S&T
  insight sweep and a 01:25 ET hunter-daily re-fire both ran, both logged to `areas/career/hunter/state.md` (the run-log)
  and to wiki briefs, but the frontmatter/freshness file this gate reads sat untouched since 10-22, tripping
  `career-pipeline.ps1`'s staleness check (`staleDays=4/3`, gate FAIL) even though the board was actively worked both
  passes. This entry is the missed write, not new sourcing — every fact below already happened and is cross-checked
  against `apply-queue.md`, `areas/career/hunter/state.md`'s 10-27 log line, the two wiki briefs, and role-file mtimes
  (15 role files touched today).
- **St-insight sweep (OUTCRY, on Kenneth's 10-26 "add more insight programs for S&T"):** three parallel first-party
  sweeps (40+ banks, 45 prop/HF firms, 25 AMs + access orgs). New roles: SIG Discovery Event (virtual, open 80),
  Deutsche Bank Develop (Class of 2029, closes 11-04, markets-scoped via FIC, open 71), State Street Markets Rising
  Junior SI 2027 (Boston, paid, 11-06, **watch 81** — held on housing not being stated), Nomura NCRAM SA 2027 (HY
  credit, NYC, 11-01, open 74, explicitly **not** an insight program), MetLife Future Leaders Externship (watch 62,
  last cycle only). Four packets drafted and reviewed, three blocking overstatements caught and fixed. Queue rebuilt:
  NCRAM / Deutsche Bank Develop / Evercore ISI / Evercore SA / Standard Chartered, plus a 32-row insight-program block
  computed above the cap (every live S&T insight program the track gate allows). Brief:
  `JARVIS/wiki/raw/agents/hunter/2026-10-27-st-insight-sweep.md`.
- **Hunter-daily re-fire, 01:25 ET:** one packet built — Thrive Capital Summer Fellowship 2027 (score 84, closes 12-11
  stated, 45 days), the only open 70+ role with no packet. Reviewed, two overstatements fixed. Thrive re-read
  first-party: eligibility widened to "Current college student" (was freshman/sophomore/junior), location widened to
  NY or SF (was NY only). Standard Chartered re-confirmed (15/11, Apply live). NCRAM and Deutsche Bank Develop carried
  from the earlier sweep's first-party read, not re-fetched a second time same day. **Owed and not done:** 5 revisits
  due today (Point72 Academy IA 2028, Tower Research Ventures, RBC sophomore insights, Ramp applied scientist, Ramp
  SWE frontend) were not re-read — the turn budget went to the Thrive packet. Brief:
  `JARVIS/wiki/raw/agents/hunter/2026-10-27-hunter-daily.md`.
- **Open finding, Kenneth's call, not gate-blocking:** `queue_query --check`'s only FAIL is `sig-predictions-cup-2026` —
  Kenneth's 10-26 "I need to do SIG" revival conflicts with the 10-13 paid-rule kill still recorded on the role file.
  Unresolved; not a submission or packet gap.
- **cv_route claims still can't load `bin/resume`** — same standing defect running since at least 10-18. Packet
  resume-claims are going unchecked pass to pass. Route to ANVIL if it persists past this week.
- **Split:** unchanged at 0 remote / 0 hybrid / 5 in-person against the 50/25/25 rule (full breakdown in
  `apply-queue.md`).
- Board: 239 roles tracked (per `career-pipeline.ps1`), 40 open, 39 carrying a drafted packet on an open role, queue
  at cap (5/5).

# 0-prev. HUNTER DAILY, 2026-10-22: EVERCORE 11-15 CONFIRMED. TD HAS 6 DAYS. ONE KILL, ONE UNVERIFIED LEAD

- **Re-verified first-party:** TD (Workday CXS, closes 10-28 11:59 PM ET, **6d**). Evercore ISI + SA (Oleeo rendered clean,
  with no bot wall for the first time since 10-18: "close November 15, 2026", **24d**). Standard Chartered (15/11/2026, **24d**).
- **Sweep:** 1 net-new: Affirm "Analyst, Early Career (Full Stack)". Read via the Greenhouse API and **KILLED**: full-time, degree
  completion by Aug 2027. 13 drift lines: 11 MOVED-200 redirects (benign, all live); 2 FAILs (Future Founders 403, Valiant 401)
  are `watch` bot walls and were not demoted. The Old Mission board was unreachable.
- **Sourced:** Mizuho "2027 Sophomore Global Markets Summer Analyst Program – New York", from a uConnect demo-domain lead.
  Mizuho's Americas Workday board has no matching posting, so it's **unverified** with no packet. Re-check 10-23. If it verifies,
  it's a paid, real-cycle sophomore S&T seat that names his graduation window.
- **No open role scoring >=70 lacks a packet.** The queue is unchanged: TD / Evercore ISI / Evercore SA / SC / Fox.
- **Owed and not done:** 4 revisits due today (Thrive 84 watch, Jefferies, Maxim, Citi Career Insights) weren't re-read.
  Each was pushed with a log line. `cv_route claims` still can't load bin/resume (2nd day), so packet claims are unchecked.

# 0. HUNTER DAILY, 2026-10-21: THREE SENT. TD HAS 7 DAYS. QUEUE REFILLED WITH SC AND FOX

- **Submitted 10-20 (role files say `applied: 2026-10-20`):** Citi Early ID Markets, MS 2026 Early Insights, Barclays Fall
  Insights Day. These are the first three submissions through the review folder. Applied count on the board: 1 -> 6 files carry `status: applied`.
- **Re-verified first-party:** TD (Workday CXS, `canApply: true`, closes 10-28 11:59 PM ET, **7d**), Standard Chartered
  (Posting End Date 15/11/2026, **25d**). Evercore ISI + SA: Oleeo bot wall for the third day running, so 11-15 is held
  from the 10-19 read. Kenneth should confirm it in a real browser. JPM Markets Insights: still unverified (Yello needs a browser), revisit 10-24.
- **Sourced 1, killed 1:** Headlands Tech on-campus event form (no event, date or eligibility).
- **Queue:** TD / Evercore ISI / Evercore SA / Standard Chartered / Fox Ad Sales. Split is 0 remote / 0 hybrid / 5 in-person.
  The remote and hybrid qualifiers that exist are undated and sit in the undated block.
- **Open blocker:** `cv_route.py claims` printed "could not load bin/resume" and checked nothing. Packet-vs-resume claim
  drift went unverified this pass and needs a forge look (route to ANVIL if it persists).

# 0. HUNTER DAILY, 2026-10-19: CITI HAS 4 DAYS. THREE DEAD ROWS CLOSED. THE SCHEDULED SWEEP FAILED

- **The 06:30 sweep did not run.** Task Scheduler shows JARVIS-Career-Sweep last result -2147020576 (0x80070420) at 06:51.
  Re-run by hand at 08:26: 0 net-new, 9 drift, all benign. **If it fails again tomorrow, that is a forge (ANVIL) fix.**
- **Re-verified first-party today:** Citi EI 261000166 canApply true, closes 10-23 (**4d**) · TD R_1515362 endDate 10-28
  (**9d**) · MS EI 22166 renders, no stated close, 10-30 est (**11d**) · Evercore ISI 3260 now **states 11-15 on the
  posting** (**27d**) · Evercore SA 3220 bot wall (ISI on the same system live; held, 27d) · Std Chartered 63952 renders,
  unpaid stated (27d) · RBC GM SA Origination DE canApply true, 11-13 (25d).
- **Closed (date passed, no packet):** Amex Sophomore Finance (09-30), Piper Sandler Fixed Income Services (10-06), Santander
  CIB Sophomore SA (10-09, never verified).
- **Due-today rows:** RBC Sophomore Insights: RBC's early-talent Workday searched, no insight program posted, held at `watch`
  40. Nomura Explore: London-only per 10-16, held `unverified` at 0. Both revisit 10-26.
- **Sourced 0.** Two web searches (sophomore S&T insight with Nov deadlines; paid remote AI internships) returned aggregator
  leads only, nothing first-party and new. Jane Street INSIGHT (10-25) is an identity-scoped program and was not sourced.
  Barclays Discovery US is still unposted.
- **Packets 0 new.** No open role at 70 or above is missing a packet. cv_route 0 MISSING (11 REVIEW: the new S&T / IB /
  BUYSIDE-SELLSIDE variants differ from the profile table; a human call, not an error). Claims: 1 stale (Citi Markets SA, score
  46, already off the review queue). Note: `python` could not load bin/resume for `claims`; `py` ran it.
- **Split:** 2 remote / 0 hybrid / 3 in-person against 50/25/25. Unchanged.
- Brief: `JARVIS/wiki/raw/agents/hunter/2026-10-19-hunter-daily.md`

# 0-prev. HUNTER DAILY, 2026-10-18: NEA CLOSED. CITI HAS 5 DAYS. EVERCORE SA TAKES SLOT 5

- **Re-verified first-party today:** Citi Early ID Markets 261000166 canApply true, "close on October 23rd at 11:59 PM ET"
  (**5d**) · TD R_1515362 endDate 10-28, "9 days left to apply" (**10d**) · MS EI 22166 renders, still no stated close,
  10-30 estimate (**12d**) · Evercore ISI 3260 and SA 3220 render (**28d**, 11-15 from the students page) · Standard
  Chartered 63952 renders (**28d**, first above the cap).
- **NEA -> `closed`** (10-16 11:59pm PT passed). No `applied:` date, 0 drafts submitted: submission UNKNOWN, Kenneth to confirm.
- **Sweep drift 9, all benign.** Quantbot DTA/QR and Trillium confirmed live on the Greenhouse API (careers-page redirect
  strips the path). Valiant 401 held.
- **Sourced 0.** Sweep 0 net-new; workday.py scan nothing for his class; no web search (the 10-16 searches on the same
  lanes cleared nothing).
- **Packets 0 new.** No open >=70 role without one. cv_route 0 MISSING; claims 1 stale (Citi Markets SA, already
  drafted-stale); prose 0. drafts.py 33 pending / 0 approved / 0 submitted.
- **Split:** 2 remote / 0 hybrid / 3 in-person against 50/25/25. Remote and hybrid have no live dated qualifier.
- Brief: `JARVIS/wiki/raw/agents/hunter/2026-10-18-hunter-daily.md`

# 0a-bis. OUTCRY APPLY-BOARD PASS, 2026-10-16 17:30: RBC TAKES SLOT 5; 4 NEW PACKETS; NO 2028 S&T LIVE ANYWHERE

- Brief: `os/career/2026-10-16-apply-board.md` (supersedes 10-15). 21 submit-ready packets, all re-verified first-party today.
- New packets (ATS pass, fresh reviewer, one revision each): **RBC 2027 Global Markets SA, Origination, Wilmington DE** ("Sophomore status or rising Junior", salaried, closes 11-13, accepted to 11-12 23:59; score 77) takes queue slot 5, and Evercore ISI moves first above the cap. **Voloridge QT Intern** (77, Jupiter FL). **Trillium Equity Trader NYC** (53, Spring-2028 window, class-year rule). **Capula 2027 T&R** (43, 2027/28 window, borderline size).
- Watch: Quantbot Data Trading Analyst (64), Quantbot QR (46), Akuna QD&S (40), Standard Chartered Spring Insight US (posted today, closes 11-15, STATED UNPAID, held on Kenneth's insight-exemption call). Killed: Walleye vol QR, Quantbot MLRE, Five Rings TOE, Jain x2, Voloridge Ascend (buy-side track gate; Kenneth can override; closes 10-31; needs a professor letter).
- MS EI: the MS careers feed has eventEndDate = Fri Oct 30 2026 for opp 22166 (matched the stated deadline on 10/10 events). Still estimated on the posting itself; submit by 10-29.
- 2028 S&T: JPM Oracle API plus 28 other banks/AMs, none live. Piper posted a 2028 IB SA req (not filed), so the cycle is starting at the mid-market.
- Board: 208 files. Open 46 / watch 63 / killed 59 / closed 30 / unverified 7 / applied 3.

# 0a. HUNTER DAILY, 2026-10-16: NEA CLOSES TONIGHT. MS AND EVERCORE ISI READ LIVE FOR THE FIRST TIME IN DAYS

- **Re-verified first-party today (~12:00 ET):** NEA "open until Friday, October 16 at 11:59pm PT" (**0d**) · Citi Early ID
  Markets 261000166 "close on October 23rd at 11:59 PM ET", canApply true (**7d**) · TD R_1515362 endDate 10-28, "$30.00 -
  $45.00 USD" (**12d**, safe 10-27) · **Morgan Stanley EI rendered on tal.net, no bot check:** "graduating between December
  2028 and June 2029", sessions Nov 2 + Nov 5 virtual, still no stated close (10-30 stays an estimate, **<=14d**) ·
  **Evercore ISI 3260 rendered:** "graduation date between December 2028 and June 2029", body states no close; 11-15 from
  Evercore's students page (**30d**). Evercore SA 3220 hit the bot check; carries its last read.
- **Overdue revisits cleared (9 + 2 due today):** Bridgewater IA ($71,000 / 8 weeks), Tower ($3,500-5,700/wk), Virtu
  ($5,000-5,800/wk) all still posted on Greenhouse -> re-dated 11-01, statuses unchanged (class/eligibility still the
  blocker). Stryker Finance NJ live, **pay now stated $20-35/hr** (score 65, stays un-packeted). Richmond Fed, Santander
  re-dated 11-01. Citi Spring Insight (killed) and DB Virtual Insight (closed) revisits cleared.
- **Killed / closed (2):** Point72 Cubist micro-intern -> `killed` (CS/engineering developer seat, "significant experience in
  Python and/or C++", January IAP term). Underscore VC Venture Fellow -> `closed` (page still reads 2025-2026 cohort,
  "Apply by 9/25").
- **Sourcing:** 2 web searches on the empty lanes (VC/founder-edge spring fellowships; S&T sophomore insight with Nov
  closes). **0 sourced.** Nothing cleared the five-field gate. Leads only, none first-party: Stifel Sophomore Explorers and
  Standard Chartered Sophomore Insight (both already on the board; aggregator says mid/late-Nov *expected*), D. E. Shaw
  fellowships (mid-Nov expected), Hustle Fund Venture Fellowship (opportunitydesk 09-22). Re-check Stifel/SC first-party
  on the 11-01 revisit.
- **Packets:** 0 new. Every `open` score >=70 role already carries a `drafted` packet (8 dated + 25 undated). cv_route:
  0 MISSING; 1 REVIEW (Jefferies, unverified, no packet, harmless); claims: 1 stale cite = Citi Markets SA, already
  `drafted-stale`. drafts.py: 36 pending / 0 approved / 0 submitted.
- **Queue:** NEA (0d) · Citi EI (7d) · TD (12d) · MS EI (<=14d) · Evercore ISI (30d). Above the cap: Evercore SA 11-15,
  Fox 01-10, KP 01-31. Split, paid and counted: 1 remote / 0 hybrid / 2 in-person (TD was mislabelled unpaid in the 10-15
  header; fixed). **After tonight the paid-remote bucket is empty.**
- **Board:** 195 role files · open 42 · watch 60 · killed 53 · closed 30 · unverified 7 · applied 3.

# 0a. STATUS PASS, 2026-10-13: WHAT HE ACTUALLY SENT. THE BOARD MISSED TWO OF ITS OWN ROLES

Kenneth asked what happened to his LinkedIn applications. Full answer and the 220-row table:
`JARVIS/wiki/raw/agents/hunter/2026-10-13-linkedin-applications-status.md`. Source: his SHU Outlook (the Gmail
connector is bound to stan34657@, not his inbox). LinkedIn's Applied list itself was not read.

- **LinkedIn: 220 applications in email, 2025-09-28 to 2026-10-09.** 1 converted (Acquisition Network, the seat he
  holds), 1 live interview (**Innovent Capital**: COO's intro call 09-26, Kenneth replied, "We'll be in touch shortly"
  10-02, no booking evidence), 38 rejected, 61 viewed, 117 no response. Fall 2026: 45 sent, 1 interview, 5 rejected,
  5 viewed, 34 silent. These stay off the role board (no gate, no files). The brief is their record.
- **Board corrections.** He applied **directly through Workday on 09-21** to **PGIM Credit Sophomore Externship** (queue
  #2 this morning) and **Blackstone BXPE**. Both are now `applied: 2026-09-21`. PGIM's HireVue (invite 09-30, 7-day window)
  lapsed ~10-07 with no completion email, and BXPE's pymetrics lapsed ~09-24. Also found off-board: Ares 2027 Summer
  Intern (09-21, rejected 09-24), Vcheck (09-03, rejected 09-08), Moment Agent Engineer (10-03, acknowledged).
- **Queue rebuilt by query:** NEA (3d) · Citi EI (10d) · TD (14d) · MS EI (<=17d) · **Evercore ISI 2028 Equities S&T (33d,
  in at #5)**. SIG Predictions Cup, next in line, was **killed as unpaid** (prizes only) under the 10-13 rule.
  `queue_query --check` PASS, `undated --check` PASS, drafts regenerated (PGIM and SIG drafts retired).
- **The "0 submitted" line is a drafts-folder count, not what he has sent.** Hunter never reads his inbox, which is how
  two board roles sat as unsent packets for 22 days after he applied. Until the inbox is part of re-verification, every
  `applied: ""` on the board is a claim nobody checked.
- **Prudential's own 10-07 email says the externship window "closes on 10/19/26"**, two days before the Workday endDate
  the board carried. PGIM is applied, so it no longer moves the queue; it's recorded for the Real Estate twin.

---

# 0a. HUNTER DAILY, 2026-10-13: BRACEBRIDGE OUT, MS EARLY INSIGHTS IN; THREE STALE PACKETS REBUILT

- **Re-verified first-party today:** NEA 10-16 11:59pm PT (3d) · PGIM CXS endDate 10-21, canApply true (safe 10-20, 7d) ·
  Citi Early ID Markets "close on October 23rd at 11:59 PM ET", canApply true (10d) · TD "Wednesday, October 28, 2026
  11:59 PM ET" (endDate 10-28, safe 10-27) · Verition Greenhouse live (updated 09-24, no close) · T. Rowe gr8people live
  (no close; grad window Dec 2027 - May/Jun 2029) · Fox "General Application Deadline: Sunday, January 10, 2027".
  **Morgan Stanley EI: tal.net bot check, not re-read; 10-30 stays a labelled estimate.**
- **Bracebridge:** you killed it 10-12 ("no bracebridge"). The queue still listed it. Removed; MS Early Insights (87)
  takes slot 5 by the query.
- **Sweep, 3 net-new, 3 killed (no role files):** Point72 "Data Research Fellowship" (requires "Undergraduate degree
  conferred in 2025 or 2026", a post-grad seat); DV Trading "Data Center Engineer Intern - Summer 2027" (CS/IT degree,
  "graduate by Summer 2028", Chicago on-site 5 days); Databricks "Software Engineering Intern (2027)" ("graduate in fall
  2027 or spring 2028", CS degree, West Coast).
- **Packets (3), each through ATS then a fresh-context reviewer:** Fox Ad Sales (73, new, SALES) · T. Rowe Equity Research
  (82) and Verition 2027 Investment Internship (82), both rebuilt off `drafted-stale` against the current BUYSIDE-SELLSIDE
  page. **The reviewers found no unsupported claim this time.** Every packet was blocked on fit instead: none of the
  three letters named the firm. Revised once. Hunter cut two phrases of its own that went further than the page ("roll-up",
  "normal week") before shipping.
- **New referral path:** `mehmet-kinak.md` (T. Rowe, Global Head of Equity Trading) is in the CRM. The T. Rowe file said
  "none in CRM". Handed to extro as the single ask. Extro sits at 0 sends from its drafts after 55 passes, so nothing new
  was drafted.
- **Queue:** NEA (3d) · PGIM (7d) · Citi Early ID Markets (10d) · TD (14d to the safe evening) · MS EI (<=17d, estimated).
  Above the cap: SIG Predictions Cup 11-04, Evercore x2 11-15, Fox 01-10, KP 01-31.
- **Under-delivered:** no `open` score >=70 role is left without a valid packet. Still weak: Rilla and SIG Discovery carry
  hunter self-reviews, not fresh-context ones. Citi Markets SA (46, class-blocked) still cites Stillman and stays
  `drafted-stale`. **No web sourcing this pass.** The sales, corp-dev and founder-edge lanes got nothing new. The turn
  budget went to deadlines and the three packets.
- **Board:** 190 role files · open 42 · watch 61 · killed 50 · closed 29 · unverified 7 · applied 1. Drafts: 35 pending,
  0 approved, 0 submitted.

# 0a. HUNTER DAILY, 2026-10-12: CITI MARKETS EARLY ID WAS LIVE ON THE WRONG SITE. NOW PACKETED, QUEUE #4

- **Sweep:** 0 net-new across 55 boards. 1 drift: Future Founders 403 (bot wall, held at watch).
- **Re-verified first-party today:** NEA 10-16 11:59pm PT · Bracebridge 10-16 12PM EST · PGIM endDate 10-21 (safe 10-20) · TD stated 10-28 (endDate 10-28, safe 10-27) · KP 01-31 · Garda Rates/Credit, T. Rowe, Verition still posted, no close stated. **Morgan Stanley EI:** live, no stated deadline (10-30 stays a labelled estimate). **Evercore x2 and Nomura:** tal.net bot check, could not verify.
- **The catch:** Citi "Early ID Program – Markets (Sales & Trading), Fall 2026 – New York City" (req 261000166) went live **10-09** on Workday site `Citi_Early_Careers_Events_Site`. Every pass since 10-07 searched site `2`. It closes **10-23 11:59 PM ET**. unverified -> open, 88, full packet, reviewed. Max two Early ID applications; the other seven reqs are Banking track and fail the S&T-only rule. **Use one slot.**
- **Packets (4):** Citi Early ID Markets (new), Garda Rates (84) and Garda Credit (82) rebuilt off `drafted-stale`, SpaceXAI Business Ops (81, new). Every one went through ATS then a fresh-context reviewer, and **the reviewer blocked three: Citi Q3 (causal claim), Garda Credit opener (relative value on untraded private companies), and the xAI letter ("the models I build on")**. Garda Credit also shared 51-58% of its text with the Rates letter on one candidate record. All revised once. Third pass running where the reviewer finds an unsupported claim: hunter drafts past the page.
- **Sourced 3 (sales / ai lanes):** SpaceXAI Business Ops Intern S2027 NYC (open 81, packet), Fox Ad Sales Intern S2027 NYC (open 73, closes 2027-01-10, **packet owed**), Uline Outside Sales Intern S2027 Paramus (watch 69: own-car territory + no S&T vector). Corp-dev and founder-edge: nothing passed the gate in NJ/NY/remote.
- **Queue:** NEA (4d) · Bracebridge (3d to the last safe evening) · PGIM (8d) · **Citi Early ID Markets (11d)** · TD (15d). Morgan Stanley EI is displaced to #6 and takes the first slot that clears on 10-16.
- **Under-delivered, by name:** open >=70 with no valid packet = **T. Rowe (82) and Verition (82)**, stale since 09-29. T. Rowe also cites two S&T-page lines that are not on its BUYSIDE-SELLSIDE attach ("sector view from filings, sell-side estimates and macro data", "defend ... against committee challenge"). **Fox (73)**: new, packet owed by 01-10. Blocker: turn budget, spent on the 11-day Citi item first. Class-blocked opens (Belvedere, Maven, TransMarket, Geneva) score <40 and are below the packet gate.
- **Board:** 187 role files · watch 61 · killed 48 · open 42 · closed 28 · unverified 7 · applied 1.

# 0. THE ONLY NUMBER THAT MATTERS: **1 SUBMISSION ON RECORD, 0 THROUGH THE REVIEW FOLDER**

**Blackstone Future Leaders closes TONIGHT, 10-09 11:59PM EST (0 days).** It was re-verified live at ~10:30 ET
(Workday CXS, canApply true). The Pymetrics games and the digital interview must be finished by the deadline.
Piper Sandler Equity S&T, the other 10-09 close, was already off Piper's board at 01:07 ET. A Workday endDate is
when the posting disappears, not the last evening.

Next: NEA 10-16 (7), Bracebridge 10-16 **noon** (7), William Blair 10-18 (9), Houlihan Lokey 10-19 (10; Workday
drop, so treat 10-18 as the last evening).

`applied:` is set on two files: Goldman Emerging Leaders (2026-10-04, entered by a one-line edit and never confirmed)
and the Jane Street Bridge notification signup. `drafts/README.md` shows **35 packets pending review, 0 approved, 0
submitted**. Closed this week with `applied:` empty: Piper (10-09), Deutsche Bank (10-07), Bain (10-05).

---


# 0a. HUNTER DAILY, 2026-10-11 (afternoon): RE-VERIFIED, TWO PACKETS, THREE STALE CLAIMS CAUGHT

- **All five queue deadlines re-read first-party today and live:** Bracebridge 10-16 12PM EST (5d, safe 10-15), NEA 10-16
  11:59pm PT (5d), PGIM endDate 10-21 (10d, safe 10-20), TD **stated** 10-28 11:59 PM ET (17d), MS Early Insights live, no
  date stated. Citi Early ID: Workday search still shows no Early ID req of any kind; the stored IB req URL now 403s. Stays
  `unverified`.
- **Packets built:** DV Trading F&O Trading Analyst Intern (78) and Group One Trading Analyst Intern (72). These were the two
  open >=70 roles with no packet that the 10-09 pass named. The fresh-context reviewer **blocked both first drafts on
  unsupported claims** ("real ITCH data", "rates is where I've spent my research time", "managing what that leaves you
  holding"). All were cut before shipping. That is a drafting defect: the order-book project reads as more than the
  page says.
- **Stale claims:** PGIM (queue #3) carried two bullets the attached page no longer has; they were cut in place so it stays in
  review. Garda Rates (84) and Garda Credit (82) cover letters cite the Stillman Exchange column on a BUYSIDE-SELLSIDE
  attach, so both were set to `drafted-stale`. **`cv_route.py claims` missed both Garda letters**; it flags only Citi, T. Rowe
  and Verition. That checker blind spot is ANVIL's to fix.
- **Under-delivered:** open >=70 with no *valid* packet = Garda Rates 84, Garda Credit 82, T. Rowe 82, Verition 82 (all
  `drafted-stale`, rebuild against the current page). Class-blocked opens with no packet (Belvedere, Maven, TransMarket,
  Geneva) are still owed under the 09-03 rule.
- **Lanes:** sales / corp-dev / ai produced nothing net-new; the one lead (Figma) was a full-time job. No web sourcing this
  pass. The budget went to deadlines and the two packets.

# 1. BOARD

| Status | Count | Change today |
|---|---|---|
| Live queue (dated, <=5) | **5** | **10-11 rebuild (OUTCRY, S&T-only gate): NEA, Bracebridge, PGIM Credit, TD (Markets), MS Early Insights (S&T). William Blair + HL killed (IB-only).** Was: Blackstone, NEA, Bracebridge, William Blair, HL |
| `open` | **48** | +MS Early Insights (watch -> open); the 01:05 OUTCRY small-firm pass added 10 |
| Deferred, dated, above cap | **3** | **10-11:** Evercore ISI S&T 11-15, Evercore SA (M&A) 11-15, KP 2027-01-31. Citi Early ID (Markets) 10-23 est is `unverified`. Moelis killed (IB-only). PGIM, TD, MS EI moved into the queue |
| `watch` | **66** | +Bracebridge Investment Operations (61); -MS Early Insights |
| `killed` | **31** | none new as files; 46 sweep kills recorded below |
| `closed` | **27** | +Piper Eq S&T |
| `unverified` | 10 | - |
| `applied` | 1 | (Jane Street Bridge, a notification signup; Goldman's `applied:` sits on a `closed` file) |

**183 role files. Live with a drafted packet: 35 (drafts.py). Live with no packet: 23.**

> **Class-year rule, two instructions in tension, stated rather than resolved silently.** The 10-09 dispatch says a
> class-blocked seat is `watch`, never `apply`. Kenneth's own 2026-09-03 instruction says to apply regardless of the
> stated window ("if I can do the work that's all that matters"). The 01:05 OUTCRY pass followed the override, which
> is why Geneva, Belvedere, Maven, TransMarket and Blackstone BXPE sit at `open` with `eligible: no` and scores under
> 40. **This pass left those files as they are** and did not create files for the new class-blocked sweep leads. Their
> verbatim windows are recorded below, so an apply-anyway decision is one look away. Kenneth decides which rule stands.

## By lane, net of this pass (2026-10-09)
- **s-and-t:** **Morgan Stanley 2026 Early Insights Program is posted first-party** (US, "second-year undergraduate
  students graduating between December 2028 and June 2029", Sales & Trading named, virtual 11-02 + 11-05). Score 87,
  promoted to `open`. The page states no registration deadline, so 10-30 is an aggregator estimate, and MS closed its UK
  edition early. It is the cheapest compass-line action on the board. Piper is gone. **Citi Early ID:** today's
  Workday search could not re-find any Early ID req, including yesterday's Corporate Banking NY. The Markets req is
  still not posted. TD (88, 10-28) and Evercore ISI S&T (90, 11-15) are drafted and re-verified.
- **ai:** nothing new. Every AI or engineering seat in the sweep is class of 2028 (DV AI Engineer Intern: "graduate by
  Summer 2028"), PhD-only, or a CS/IT-degree engineering seat.
- **pe-vc / founder-edge:** NEA (82, 10-16) re-verified first-party today. Thrive was not re-checked this pass. KP
  01-31.
- **sales / corp-dev:** empty. No web search this pass; the budget went to deadlines.

## Sweep kill list, 2026-10-27 (no role files; recorded so no pass re-sources them)
- Aquatic Capital Management, "Software Engineer, Early Career" (Greenhouse 8489226002, Chicago/NY): a full-time
  rotational engineering hire, not an internship. He's enrolled through May 2029.
- Jump Trading, "Campus Quantitative Researcher | Trading Team PhD/Postdoc (Full-Time)" (Greenhouse 8209424, NY): PhD-level
  requirement, full-time.

## Sweep kill list, 2026-10-09 (no role files; recorded so no pass re-sources them)
All read first-party by plain HTTP (Greenhouse / Lever public APIs), except Voleon (Ashby, title-only).
- **Class-year window excludes 2029 (13).** Apply-anyway candidates only under the 09-03 override. Aquatic SWE Intern
  S27 ("Fall 2027 and Summer 2028"); Belvedere Quantitative Trading Intern - Winter Quarter 2027 and SWE Intern S27
  ("December 2027/Spring 2028"); DV AI Engineer, Client Platforms Engineer x2, DevOps ("graduate by Summer 2028"); DV
  Quantitative Risk and DV SWE (Commodities) ("Winter 2027 and Summer 2028"); **DV Quantitative Trading Intern (DV
  Equities, NY)** ("by Summer 2027 or Summer 2028"); **DV Quantitative Research Intern (DV Equities, NY)** ("2027 or
  2028"); **DV Trading Intern (DV Commodities, NY)** (class of 2028 per the 01:05 OUTCRY read); Old Mission Legal Intern
  (law, "Class of 2028").
- **Full-time / graduate programme (12).** Aquatic Quantitative Researcher, Early Career; Five Rings Campus Full Time
  2027 x3 (QT, SWE, Trading Ops Eng; QT says "Graduating in winter of 2026 or spring/summer of 2027"); Old Mission 2027
  Graduate Program x6 (QT Aug, QT Feb, Floor Trader, Fundamental Research Analyst, QR PhD, SWE Aug); Voleon Operations
  Associate (University Hire) and SWE University Hire 2027.
- **PhD / graduate-degree only (6).** Engineers Gate QR Intern; Five Rings QR Intern (PhD); PDT QR Intern
  PhD/Postdoc, SWE Intern and Systems Engineering Intern ("PhD students"); Geneva PMO Data Engineering Intern
  (Master's/PhD).
- **Not a student posting / restricted (3).** Belvedere Early Career Talent Partner x2 (recruiting staff roles);
  Bracebridge Northeastern University Tax Co-op.
- **Engineering seat, CS/IT degree, no edge, mostly Chicago (12).** DV Database Engineer Intern; DV Software Developer
  Intern (Equities); Five Rings Summer 2027 Software Developer and Trading Operations Engineer Intern; Geneva C++
  Developer, Python Developer, Systems Support Analyst, Trade Support Engineer; Old Mission SWE 2027 Internship
  Program; Radix Quantitative Technologist (C++ Intern); TransMarket DevOps/SRE; Voleon SWE Intern (Berkeley).
- **Already on board (2):** TransMarket Algorithmic Trader Intern + Quantitative Trader Intern
  (`transmarket-group-trader-interns-2027.md`).
- **Entered (1):** Bracebridge Summer 2027 Investment Operations Intern, `watch` 61. Eligible as written; an operations
  seat in Boston.
- **Lead, not entered:** Parametric (Morgan Stanley) "2027 Investment Strategy Insights Internship - New York" (tal.net
  opp 22212). It is listed on MS's board, but the candidate page 404'd by plain HTTP. Re-try next pass.

## Earlier kill list, 2026-10-08 (kept)
- Class of 2028: IMC QT + QR Intern (BS/MS) S27; DRW Quant Research; Databricks PM Intern S27. Experienced: Point72
  Fundamental Research Fellow, AI Instructor, Academy Experienced. PhD/eng: Databricks PhD GenAI; IMC DL/HW/ML/QPE/SWE/
  PhD QR; Jump AI/Data/PhD/Systems/SWE/UI; Point72 ML/QR x5; HRT FPGA; Stripe SWE x6; Scale SWE x5; Databricks SWE
  Winter. Jump Campus QT / QR UG/MS (Intern): no class year, edge low, not tracked. IMC 2027 US Chess Academy interest
  form: not tracked.

---

# 2. What this pass did (2026-10-09 ~10:30 ET)

- Read `leads/latest.md` first. Batch-read the 49 net-new postings' eligibility lines through the Greenhouse and Lever
  public APIs. 1 entered, 2 already tracked, 46 killed (above).
- **Re-verified first-party:** Blackstone (CXS, canApply true, no endDate), Piper (absent from index = closed),
  Bracebridge (Greenhouse, 10-16 noon), William Blair (Greenhouse, 10-18), HL (CXS endDate 10-19), NEA (static page
  read: 10-16 11:59pm PT), PGIM Credit (CXS endDate 10-21), Moelis (tal.net, 10-22 11:55pm), TD (CXS endDate 10-28),
  Evercore ISI S&T (tal.net, 11-15), Graham + Akuna (drift = host redirects, URLs updated). Citi: unresolved.
  Future Founders: 403 again.
- **Morgan Stanley Early Insights:** the revisit was due 10-10. MS's tal.net board pages 1-3 were scanned, and page 2
  carries the US 2026 programme. Promoted watch -> open, 87.
- **Packets: none built, by design (les-00015).** Blackstone closes tonight unsubmitted.
- `cv_route.py check`: ok 56 / **0 MISSING** / 2 REVIEW (both deliberate). `claims`: 3 (Citi Markets SA, T. Rowe,
  Verition: Stillman citation), all already `drafted-stale`. `prose`: 0 disagree. `drafts.py`: 35 live with packet, 1
  written, 34 unchanged, 23 with no packet, 26 retired; review 35 pending / 0 approved / 0 submitted.
- `queue_query --check` PASS, `undated --check` PASS (24). les-00016 encoding scan of the queue and drafts: 0 hits.
- Note: `cv_route.py claims` returns "could not load bin/resume" under the hermes venv `python`. Run it with
  `C:/Users/lionelke/AppData/Local/Python/bin/python.exe`.

---

# Next pass, in priority order

1. **Did Blackstone get submitted on 10-09?** Set `applied:` or close it on 10-10. PGIM Credit takes the slot, and its
   real last evening is 10-20.
2. **Morgan Stanley Early Insights:** read the registration's fields (Kenneth opens it) and build the short packet
   once the queue clears its 24-hour item. Re-check the opp page for a stated deadline. The early-close risk is real.
3. **Citi Early ID:** re-find the Corporate Banking NY req and look for the Markets req (Workday site `2`). The ~10-16
   decision point stands. If search keeps failing, Kenneth checks jobs.citi.com in a browser.
4. Packets owed when no item is inside 24 hours: DV Trading F&O Analyst (78) and Group One (72), both undated. Rebuild
   T. Rowe, Verition and Citi Markets SA without the Stillman citation once something is submitted.
5. Parametric "2027 Investment Strategy Insights Internship - NY" (MS opp 22212): re-try the page.

---

# Pass 2026-11-12 (hunter daily, gate FAIL -> staleness fix)

Gate ran stale: `staleDays=4/3` (last write 11-08, 4 days old). roles=310, livePackets=31, openRoles=43,
nearestClose=2026-11-13. Checklist in `goals/career-pipeline.md` is fully checked — nothing unchecked to
advance there — so this pass's one verified increment is closing the staleness gap itself, prioritized on
the two items that close **tomorrow, 2026-11-13**: Dow Jones B2B Sales Intern (req 55863, item 1 in the
live queue) and Citi Markets S&T Summer Analyst (score 46, outside the cap, class-year override).

**Re-verified first-party (direct curl to each employer's own Workday CXS JSON, not an aggregator):**
- Dow Jones (`dowjones.wd1.myworkdayjobs.com`, req 55863): `canApply: true`, "Application Deadline:
  November 13, 2026" verbatim, unchanged since 11-05/11-08. Still "Posted 10 Days Ago" — same posting, not
  reposted.
- Citi (`citi.wd5.myworkdayjobs.com`, site `2`, req 25928736): `canApply: true`, "Anticipated Posting Close
  Date:</b></h2>Nov 13, 2026" verbatim, unchanged since the 11-08 repost (`startDate: 2026-11-06`).

Both confirmed live and unchanged. **Today, 11-12, is the last safe evening for both** — this matches the
queue's own "Last safe evening Thu 11-12" column for item 1 and is now stated explicitly for the Citi
override too. Logged in both role files (`dow-jones-b2b-sales-intern-s2027.md`,
`citi-markets-sales-trading-summer-analyst-2027.md`) with `revisit: 2026-11-13` set on each (did it get
submitted, or did the req disappear). `apply-queue.md` carries a matching re-verify note above the
countdown table. No packet content changed — neither needed a rebuild, only a freshness check.

No new sourcing this pass (scope was the staleness fix + the two imminent closes, not a full sweep). The
five-item queue, the two boxed outside-cap items, and the deferred/undated sections are otherwise as the
hunter left them on 11-08 and have NOT been independently re-read today — treat anything beyond Dow Jones
and Citi (items 2-5, SIG, Standard Chartered, Evercore x2, Thrive, Berkeley, Fox, Graham, BNP, Tudor) as
last confirmed 11-07/11-08, not today.

## Next pass, in priority order

1. **Did Dow Jones (req 55863) and/or Citi Markets S&T SA get submitted on 11-12?** Set `applied:` on
   whichever role file(s) Kenneth confirms, or note the skip. Both close 11-13.
2. Re-read items 2-5 (Evercore ISI x2, Standard Chartered, SIG) first-party — none were touched this pass,
   and Evercore/SC close 11-15 (3 days after Citi/DJ).
3. Run a real sweep for net-new postings — this pass spent its whole budget on the staleness fix, so
   `roles_total` is unchanged at 310 and nothing new entered the board.
4. `queue_method` / `sweep_status` fields above in frontmatter are still dated 11-08 — refresh them on the
   next full daily pass, not just the three date fields this pass touched.
