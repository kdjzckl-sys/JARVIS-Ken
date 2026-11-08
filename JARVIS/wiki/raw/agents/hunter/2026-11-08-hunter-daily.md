---
agent: hunter
date: 2026-11-08
mode: scan
slug: hunter-daily
sourced: 0
packets: 2
submitted: 0
queue_live: 5
nearest_deadline: 2026-11-08 (JPM Markets SA Research, midnight ET, outside the cap) / 2026-11-13 (Dow Jones, in the queue)
---

# Hunter daily, 2026-11-08 (Sunday)

[scan mode]

**Two class-year-miss seats close before anything in the queue, and both now have packets.** JPMorgan Chase's 2027 Markets Summer Analyst Program, Research (req 210690282), closes at **midnight ET tonight**: the firm's own requisition API states `ExternalPostedEndDate 2026-11-09T05:00Z`. Citi Markets S&T Summer Analyst 2027 states *"Anticipated Posting Close Date: Nov 13, 2026"* (5 days). Both want 2028 graduates, and Kenneth is May 2029. They're filed `open` with packets under the class-year rule, scored 44 and 46, and kept outside the 5-item cap. The countdown in `areas/career/apply-queue.md` puts them at the top so the clock is visible. Skipping them is a legitimate call.

## Countdown (from Sunday 11-08)

| Role | Close | Days | Source |
|---|---|---|---|
| JPM Markets SA Research (outside cap, 44) | 2026-11-09 00:00 ET | **0, tonight** | Oracle CE requisition API |
| Dow Jones B2B Sales Intern (queue 1, 82) | 2026-11-13 | **5** | Workday CXS, "Application Deadline: November 13, 2026" |
| Citi Markets S&T SA 2027 (outside cap, 46) | 2026-11-13 est | **5** | Workday CXS, "Anticipated Posting Close Date: Nov 13, 2026" |
| Evercore ISI 2028 S&T (queue 2, 90) | 2026-11-15 | **7** | tal.net opp 3260, read ~05:00 today |
| Evercore ISI 2028 ER (queue 3, 85) | 2026-11-15 | **7** | tal.net opp 3262, read ~05:00 today |
| Standard Chartered Spring Insight (queue 4, 82) | 2026-11-15 | **7** | "Posting End Date: 15/11/2026" |
| SIG Discovery Capital Markets (queue 5, 83) | 2026-11-16 ESTIMATE | **8** | 11259 states none; siblings 11148/11491 state 11-16 |

## What happened

- **An unlogged session ran first.** Roughly 56 role files carry 2026-11-08 edits from about 03:00 to 05:35. That session verified BNP Paribas Open Sophomore Summit and filed at least 8 net-new roles (JPM Research, Bridgewater 2028 IA, Tudor 2027, Traders at Berkeley, DTCC x4). It left no packet, queue, state or run marker. This pass picked that up.
- **Sweep:** 0 net-new across 55 boards and 6,337 postings. 14 drift lines; the two new ones are login-walled competition forms.
- **Packets (2):** JPM built from scratch. Citi rebuilt: 3 Stillman Exchange claims cut, 2 claims the PDF doesn't print fixed, 1 false timeline fixed. Both ATS PASS on the S&T PDF. **Neither has had the fresh-context reviewer.** The box is at 2.5 GB free and 90% commit, so no subagents ran.
- **No open-web sourcing,** on purpose. 33 live packets, 0 submitted.

## Under-delivered

Five open roles scoring 70+ have no current packet: **BNP Paribas Open Sophomore Opportunity Summit (83, a markets-scoped sophomore insight programme, first next pass per les-00002)**, Tudor Summer Internship 2027 (82), Bridgewater 2028 Investment Associate Intern (78), Traders at Berkeley Trading Competition (76, closes 12-06), and Brownstone (70, stale). The DTCC class-year-rule rows (close 12-04) are owed too. Blocker: the turn budget went to the two earliest closes, and the RAM floor ruled out subagents.

## Lanes

S&T is the only lane with dated work this month: the queue's Evercore ISI x2, SC and SIG, plus the two out-of-window SA seats. AI and founder-edge stay rolling. pe-vc's dated item is Thrive (12-11). Sales is Dow Jones (11-13) and Fox (01-10). Remote-paid still has no dated packet. Bulge-bracket SA seats stay class-year blocked until the Summer 2028 cycle opens (~early to mid 2027).

Links: [[hunter]] · `areas/career/apply-queue.md` · `areas/career/state.md` · `areas/career/roles/jpmorganchase-markets-summer-analyst-research-2027.md` · `areas/career/roles/citi-markets-sales-trading-summer-analyst-2027.md`
