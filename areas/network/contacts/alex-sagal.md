---
name: Alex Sagal
network: s-and-t
entry: sourced
tier: analyst
role: Global Equity Analyst, Wells Fargo Investment Institute
firm: Wells Fargo Investment Institute
how_met: cold
how_kenneth_knows: ""
status: cold
sourced: 2026-10-11
first_touch: ""
planned_first_touch: 2026-10-19
last_touch: ""
next_touch: 2026-10-19
blocked_by: kenneth-door-call  # sending the 10-19 note IS the call; see Draft
priority: medium
pirate_overlap: false
email: ""
linkedin: ""
channel: linkedin
channel_verified: none
channel_source: "No profile URL retrieved. Kenneth finds him by name on LinkedIn and sends by hand. Never construct a URL or an address."
source_urls:
  - https://www.wellsfargoadvisors.com/images2/mvp/our-insights/chart-of-week/chart-of-the-week-100626.gif
  - https://www.wellsfargoadvisors.com/research-analysis/strategy/chart-of-week.htm
---

# Alex Sagal

## Gate fields

| Field | Value | Source |
|---|---|---|
| Full name | Alex Sagal | Chart of the Week byline |
| Current firm | Wells Fargo Investment Institute | Chart of the Week page; WFII 2026 Midyear Outlook contributor list (June 2026) |
| Current seat | "Alex Sagal, Global Equity Analyst". Verbatim byline. | chart-of-week.htm, 2026-10-06 issue |
| Why-them | **Down Sameer Samana's desk.** `sameer-samana.md` holds WFII's head of global equity strategy, MD tier, never touched and blocked on a channel. Sagal wrote the 2026-10-06 Chart of the Week "Rising rates pressure real estate", tying the Real Estate sector's lag behind the S&P 500 to rates after WFII downgraded the sector. He is an analyst on the same equity strategy team. | chart-of-week.htm |
| Source URL | https://www.wellsfargoadvisors.com/research-analysis/strategy/chart-of-week.htm | retrieved 2026-10-10 by the sourcing sub-pass. **This page rotates weekly.** The 10-06 issue will drop off it, and the Midyear Outlook contributor list is the durable backup. |

**Hook (rung 4, his published work):** byline on WFII's 2026-10-06 Chart of the Week, "Rising rates pressure real estate".
**Hook source:** https://www.wellsfargoadvisors.com/research-analysis/strategy/chart-of-week.htm

## House rule: needs Kenneth's call before sending

`sameer-samana.md` says "One door per house" and holds the WFII door, blocked on `retrieved-channel` with a review date of 2026-12-10. **Recommendation: flip the door to Sagal.** Samana is MD tier and has had no channel for weeks. Sagal is an analyst on the same team, and the README says the junior seat outranks the senior one. This file does not edit Samana's. Kenneth decides. If he keeps Samana as the door, this draft waits until Samana's touch resolves.
**Title drift noted in passing:** the June 2026 Midyear Outlook prints Samana as "Head of Global Equity and Real Asset Strategy", not the CRM's "Head of Global Equities and Real Assets". Flagged here, not fixed in his file.

## Draft: LinkedIn connection note. Send Mon 2026-10-19. Sending it is the door call.

**Rewritten 2026-10-12 from the chart's own text** (re-read 10-12; the page still carries the 10-06 issue). Every fact used is printed on the page. The Real Estate sector "underperformed the S&P 500 Index by 6.5% from June 15" through 2026-09-22; June 15 is when WFII downgraded it to unfavorable. "Underlying fundamentals remain more resilient than recent sector performance suggests": FFO and NOI are still growing and occupancy is healthy. And: "we maintain our unfavorable view on Real Estate". The chart is excerpted from WFII's 2026-09-28 Investment Strategy Report. **No standalone permalink exists** because the page links none. The durable artifact on file is the dated chart image (`chart-of-the-week-100626.gif`), resolved from the page's own src.

> Hey Alex, your Oct 6 Chart of the Week showed Real Estate trailing the S&P 500 by 6.5% since the June downgrade, while FFO and occupancy held up. Seton Hall Math Finance sophomore here. What would move Wells Fargo Investment Institute off unfavorable first: the 10-year or the fundamentals?

- 290 characters, 49 words (`len()` on the literal string). Under the 300 limit with 10 to spare. Re-count after any edit.
- Hook expiry: SOFT 2026-11-06. After that, re-hook on his newest byline.
- **Door:** Samana (MD) has no retrieved channel and a 12-10 review date. Sagal is the only WFII door that can open before December. Sending this note makes Sagal the door. Samana stays parked to 12-10 and is reached later through Sagal, never in parallel.
- Find him: LinkedIn search "Alex Sagal Wells Fargo". Send only if the profile shows Wells Fargo Investment Institute. No profile URL is on file, and none is constructed.
- Follow-up trigger: if he accepts and doesn't reply in 10 business days, send one followup-t1 citing his newest Chart of the Week. Then stop.
- **Gate (file mode, `cli.py score --level analyst alex-sagal.txt`, 2026-10-12): MASS 0 / SIGNAL 84, SEND.** The anchor hit is "Wells Fargo Investment Institute". The 10-11 REWRITE happened because the old text said "WFII", which matches no anchor. `source_urls` was not the cause: anchors come from `role`/`firm` and from any `## Why them` section.

## Touchpoints
- 2026-10-11: Sourced by extro (daily pass, down-the-desk from Samana). Draft above, gated on the door call. Nothing sent.
- 2026-10-12: Draft rewritten on the 10-06 chart's own figures (6.5% lag; FFO and occupancy resilient). Re-gated: SEND 84. Send Mon 10-19. Nothing sent.
