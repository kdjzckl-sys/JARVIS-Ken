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
blocked_by: kenneth-door-call  # one door per house at WFII; see "House rule" below
priority: medium
pirate_overlap: false
email: ""
linkedin: ""
channel: linkedin
channel_verified: none
channel_source: "No profile URL retrieved. Kenneth finds him by name on LinkedIn and sends by hand. Never construct a URL or an address."
source_urls:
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

## Draft: LinkedIn connection note. Send Mon 2026-10-19 if Kenneth flips the door.

> Hey Alex, your October 6 Chart of the Week, "Rising rates pressure real estate," set the sector's lag against the S&P 500. I'm a Seton Hall sophomore studying Math Finance. How does a Global Equity Analyst at WFII split time between sector calls and the weekly chart?

- 267 characters, 47 words (`len()` on the literal string). Under the 300 limit.
- Hook expiry: SOFT 2026-11-06. Past a month, a single weekly chart reads as dug up. After that date, re-hook on his newest byline.
- Follow-up trigger: if he accepts and doesn't reply within 10 business days, one followup-t1. Then stop.
- **Gate (file mode, `--level analyst`, 2026-10-11): MASS 5 / SIGNAL 59, REWRITE, ANCHOR hard fail. DO NOT SEND.** The gate builds its anchors from `source_urls`, and the only retrieved URL is the rotating `chart-of-week.htm`, which has no article words in it. Fix: retrieve the 10-06 chart's own permalink (or the Midyear Outlook PDF URL), add it to `source_urls`, and re-gate. Never construct the URL.

## Touchpoints
- 2026-10-11: Sourced by extro (daily pass, down-the-desk from Samana). Draft above, gated on the door call. Nothing sent.
