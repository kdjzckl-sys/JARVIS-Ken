# Wed 11-04: 11 S&T first touches, v2 format (built 2026-10-30, OUTCRY)

Kenneth (10-30): "email everyone in our s&t crm contacts". This pack holds the last S&T contacts with a VERIFIED address,
no block and no draft yet. Everyone else verified is already sent (48) or already sitting in SHU Drafts (49).

> **OWNER: SHU Outlook Drafts (kenneth.lionel@student.shu.edu).** All 11 are there, signed "Best, / Kenneth Lionel".
> 7 are new. 4 overwrote their own 10-14 drafts in place (Gomes, Burns, Russell, Unger). Those older versions carried
> unconfirmed claims or stale hooks. **Nothing sends.** After sending: `py -3 bin/network/mark_sent.py <ids> --mailbox outlook`.

| Person | Firm / seat | Level | Status |
|---|---|---|---|
| Joe Gomes | Noble Capital Markets, Senior Generalist Equity Analyst | vp | send |
| Matthew Burns | Hamlin, Fixed Income Analyst (high-yield muni) | analyst | send |
| Gabe Russell | Roberts & Ryan, Analyst (came through the internship) | analyst | send |
| Matthew Shea | Needham, digital health / value-based care analyst | analyst | send |
| Owen Engbretson | NY Fed, Research Analyst, Research and Statistics Group | analyst | send |
| Azhin Abdulkarim | Wells Fargo Economics, international/FX (ex-IMF) | analyst | send |
| Sander Gerber | Hudson Bay Capital, CEO/CIO (418 people) | md_small_firm | send |
| Alexander Fleiss | Rebellion Research, CEO (size tier A) | md_small_firm | send |
| Kevin McPartland | Coalition Greenwich, Head of Market Structure research | md | **APPROVED by Kenneth 10-30** (MD call ask, one-off) |
| Kimberly Unger | STANY, CEO / Executive Director | md | **APPROVED by Kenneth 10-30** (MD call ask, one-off) |
| Tyler Gellasch | Healthy Markets Association, President and CEO | md | **APPROVED by Kenneth 10-30** (MD call ask, one-off) |

| Check | Result |
|---|---|
| `gate.py`, as one batch | SEND 11/11 |
| `send_day` lint + claim detector, `/slop` | clean, 0.0 x11 |
| `run.py check` | 8/11 eligible; the 3 MDs are held by the levels.json md rule |
| Words | 73-93 |

Unger and Gellasch run tiny associations, not banks. If you treat them like the small-firm carve-out (500 people
or fewer), their call asks are fine. McPartland sits inside Coalition Greenwich (CRISIL), so he's a judgment call.

Seat facts come from each contact file (retrieved Aug-Oct 2026). A bounce or a "no longer with" auto-reply means the seat
moved: stamp it, don't chase it. Gomes, Burns and Russell had `hold_claim` from their old drafts. It's now
`hold_claim_cleared`, because these versions say nothing about you. The old claims are still unconfirmed and never get reused.
