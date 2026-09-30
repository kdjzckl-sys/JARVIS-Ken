---
area: career
owner: hunter
last_pass: 2026-09-30
last_verified: 2026-09-30
next_pass: 2026-10-01
board_status: live
roles_total: 128
queue_live: 5
queue_method: bin/career/queue_query.py --check PASS 2026-09-30; bin/career/undated.py --check PASS (20 roles).
sweep_status: 2026-09-30 - sweep.py read first (2 net-new, 6 URL drift all artifacts, 1 routing review held); all dated open roles re-verified first-party; 2 packets built + 1 drafted-and-parked; web sourcing subagent run for own-portal employers.
---

# Career - opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

# 0. THE ONLY NUMBER THAT MATTERS: **0 SUBMITTED**

**31 packets live - 31 pending review - 0 approved - 0 submitted - 16 passes.**

**Amex closes TONIGHT, 2026-09-30 11:55 PM ET** (0 days). Point72's case competition registration
closes tomorrow (1 day). The whole five-item queue is ~67 minutes of work.

> **Gate miss caught: Lazard AM AI & Data Transformation was class-year blocked all along.** The full
> posting reads *"For rising seniors (Class of 2028)"*; yesterday's pass recorded `stated: none`
> from a truncated read and scored it 80. Demoted to watch at 35. The reviewer pass surfaced it.
> Rule going forward: read the WHOLE posting text before writing `class_years`.

---

# 1. BOARD

| Status | Count | Change today |
|---|---|---|
| Live queue (dated, <=5) | **5** | unchanged: Amex, Point72, Goldman, Bain, Deutsche Bank |
| `open` | **37** | -1 (Lazard AI & Data demoted) |
| Deferred, dated, above cap | **4** | Blackstone 10-09, NEA 10-16 (packet now built), Evercore x2 11-15 |
| `watch` | **46** | +2 (Garda Trading Assistant 58, Lazard AI & Data 35) |
| `killed` | **22** | +1 (Robinhood Data Science - graduate students only) |
| `closed` | **19** | - |
| `unverified` | 3 | - |
| `applied` | 1 | (Jane Street Bridge - a notification signup, not an application) |

**128 role files.**

## By lane, net of this pass
- **ai / founder-edge / VC:** NEA (82, 10-16) now has a reviewed packet - the best edge seat on the
  board with a date. Lazard AI & Data fell out (class of 2028). Student VC scout programmes remain
  shut for the fall.
- **s-and-t:** Lazard AM Portfolio Manager (82, rolling, names class of 2029) has a reviewed packet
  and the board's only met-in-person referral path (Savastano). The bulge-bracket sophomore wave
  (Lazard/Nomura/Jefferies advisory) opens Jan-Feb. Garda Trading Assistant is ops in Minnesota - watch.
- **sales:** Rilla Generalist (74) - packet still owed.

---

# 2. What this pass verified

- Queue five re-verified first-party: Amex (Oracle REST, end unchanged tonight 11:55 PM ET), Point72
  (Greenhouse, "deadline for registration is October 1, 2026"), Goldman (own page, Oct 4), Bain
  (own page, Oct 5), Deutsche Bank (events feed, 10-08 session, link 200).
- Deferred: Blackstone (Workday canApply true), NEA (own page + FAQ, Oct 16), Verisk (Oracle, 10-02
  11:55 PM ET, still class-mismatched).
- All six sweep drift flags resolved as fetch artifacts: Point72 x3 and Guidepoint Greenhouse API 200;
  Future Founders 200 non-browser; Amex eightfold 404 is the known artifact.
- Sweep net-new: Garda Trading Assistant Intern (watch 58), Robinhood Data Science Intern (killed).
- `cv_route.py check`: 0 MISSING. `claims`: no new stale packets (the four known Stillman packets
  stay `drafted-stale`). `prose`: 0 disagreements. Bain held at MASTER deliberately (consulting
  program, not a finance seat) - reason in its Log.

---

# Next pass - in priority order

1. **Did Amex get submitted?** Closed tonight. Set `applied:` either way. Same question for NY Fed.
2. **NEA enters the queue** when Amex and Point72 clear - open its Airtable form once to read the questions.
3. **Blackstone Pymetrics + digital interview** - must be complete by 10-09.
4. **Lazard PM** - extro's Savastano touch should carry the requisition; then Kenneth submits.
5. Build the Rilla packet; rebuild the four `drafted-stale` packets without the Stillman citation.
6. Re-verify Evercore x2 with a browser pass before they enter the queue.
7. Ask Kenneth about Anthropic (Claude Builder Club, closed 09-15): did he submit? Eighth pass carried.
