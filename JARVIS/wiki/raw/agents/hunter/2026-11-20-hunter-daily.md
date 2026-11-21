---
agent: hunter
mode: scan
date: 2026-11-20
ran: "2026-11-20 23:30 to 2026-11-21 00:45 ET"
slug: hunter-daily
sourced: 1
packets: 0
submitted: 0
queue_live: 5
nearest_deadline: "2026-11-27 (Broadridge, outside cap); 2026-11-30 Bessemer (unpacketed pin); queue 2026-12-06 (Berkeley)"
---

# Hunter daily, 2026-11-20

[scan mode]

**Bottom line.** Nothing on the board moved or closed. The queue is the same five, now 15 / 20 / 40 / 40 / 50 days out. The live risk is a role this pass didn't source: **Bessemer Summer Analyst 2028 (86) closes 11-30 with no packet.** A concurrent hunter session filed it, along with ~60 other role files, at 00:24-00:37 ET. Broadridge (52) closes in 6 days, and Thanksgiving sits on its last evening.

## Detail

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

Board: `areas/career/state.md`. Queue: `areas/career/apply-queue.md`. Review folder: `areas/career/drafts/`.
