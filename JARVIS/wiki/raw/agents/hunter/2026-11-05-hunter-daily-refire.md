---
agent: hunter
date: 2026-11-05
slug: hunter-daily-refire
mode: scan
---

# Hunter daily, re-fire (2026-11-05 09:15 ET)

[scan mode] **1 sourced · 3 packets (1 new, 2 rebuilt) · 0 submitted. Queue: 5 items, and all 5 close within 11 days.**

## Deadlines first (days from Thu 11-05)

| # | Role | Close | Days |
|---|---|---|---|
| 1 | Dow Jones B2B Sales Intern, Summer 2027 (req 55863, Risk Sales), NYC hybrid, $28.00 stated | 11-13 | **8** |
| 2 | Evercore ISI 2028 Equities S&T | 11-15 | **10** |
| 3 | Evercore ISI 2028 Equity Research | 11-15 | **10** |
| 4 | Standard Chartered Spring Insight 2027 | 11-15 | **10** |
| 5 | SIG Discovery: Capital Markets (11259). No date of its own; the S&T sibling 11148 closes 11-16 | 11-16 | **11** |

I deferred three roles, none killed: Thrive (12-11, 36d), Fox (01-10, 66d) and Graham (rolling, 89). They re-enter once the 11-15/16 closes free up slots. Graham is the only deferral with real risk, because a rolling seat can fill without warning.

## What this pass did that the 08:40 pass didn't

- **Cleared both under-delivery flags.** Flow Traders (75) was drafted-stale because of the Stillman Exchange line. I rebuilt it against the 11-04 S&T PDF. The Stillman references are gone and two Auctus wording drifts are fixed ("Python", "verified" weren't on the page). The order-book simulator now leads, and the essay spine is rewritten. A fresh-context reviewer found blocking items: "3.8" with no "expected", two misquotes of the posting, and one unverifiable clause. I revised once and shipped. SIG Capital Markets (83) was also drafted-stale, but the Stillman claim had already left that packet on 10-14. The 08:30 GPA pass inherited the flag from the log, not from the text. One unsupported clause ("one of them is SPY") is cut. Both are `drafted`. **No open score>=70 role is left without a current packet.**
- **Sourced one real role.** Dow Jones posted five identical "Summer 2027 Internship Program – B2B Sales Intern" reqs on 11-02. I read them first-party on its Workday CXS API. The posting says graduating "Dec 2027 – July 2029 (U.S.)", so May 2029 clears. Base pay is "$28.00 - $28.00" and the seat is hybrid NYC. Score 82. A SALES packet is drafted, and it is the only paid hybrid seat on the board. **Reviewer NOT run on it** because the pass hit its turn budget. Read it once before pasting.

## Lanes, honestly

- **S&T insight:** the board already holds nearly every markets early-insight programme open right now. The sourcing sweep found nothing verified and net-new. The next wave is the spring postings, Feb–Mar 2027. Eight kills were written as role files so they are never re-sourced: PEAK6 Bootcamp (junior window), Optiver FutureFocus (EU-only), Jane Street INSIGHT (closed and eligibility-limited), Jane Street FTTP (first-years only), HRT WiTTI (closed), Virtu Winternship (women-only), Lincoln shadow (IB-only) and Cantor (Haverford-only). Jane Street Preview and SEE sit on watch: they list no dates, only a notify-me sign-up, which is your call.
- **VC / founder-edge:** nothing live and net-new. Thrive (12-11) and Emergent Ventures (rolling) carry the lane.
- **AI:** nothing new. Quadrillion (91), xAI (81) and Kalshi (78) are rolling and have packets.
- **Sales:** Dow Jones is new. Fox is deferred to after 11-16.
- **Unverified:** New York Life 2027 Business Strategy & Operations. The first-party page wouldn't render eligibility or dates.

## Defect worth fixing board-wide

The Flow Traders reviewer flagged "3.8" and "3.8 GPA" as overstatements, because the PDF prints **"Expected GPA: 3.8 / 4.0"**. The 21 packets rebuilt at 08:40 say "3.8". So far only Flow Traders and Dow Jones are corrected. The next pass should sweep the other 21.

Split vs 50/25/25 (paid and counted): remote 0 / hybrid 1 / in-person 1. Remote is empty because no paid remote seat cleared the gate.
