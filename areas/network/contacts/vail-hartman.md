---
name: Vail Hartman
network: s-and-t
tier: analyst
tier_basis: "Retrieved title 'US rates strategist at BMO Capital Markets' (CNN via Yahoo Finance, 2026-09-15) maps to no rung. Derived DOWNWARD. Search snippets of his BMO bio say 'analyst on the U.S. Rates Strategy team' in one place and 'associate' in another; the BMO page itself returned HTTP 403 and was not read, so neither is used."
entry: sourced
role: US Rates Strategist, BMO Capital Markets
firm: BMO Capital Markets
how_met: cold
how_kenneth_knows: ""
status: cold
sourced: 2026-10-02
first_touch: ""
planned_first_touch: 2026-10-19
last_touch: ""
next_touch: 2026-10-19
crm: st
priority: high
pirate_overlap: false
email: ""
linkedin: ""
phone: ""
channel: linkedin
channel_verified: unverified
channel_source: "No profile URL retrieved. Kenneth finds it by name + BMO Capital Markets before sending."
source_urls:
  - https://finance.yahoo.com/economy/policy/articles/fed-meeting-pivotal-moment-bond-165426497.html
---

# Vail Hartman

## Gate fields

| Field | Value | Source |
|---|---|---|
| Full name | Vail Hartman | CNN (John Towfighi), syndicated on Yahoo Finance, 2026-09-15 |
| Current firm | BMO Capital Markets | same |
| Current seat | "US rates strategist at BMO Capital Markets" (verbatim) | same |
| Why-them | His published work is Fed policy and Treasuries, the exact subject of Kenneth's FOMC engine (`profile.json` gives.fomc). A junior strategist quoted in the national press on the September Fed decision, at a house with no door in the CRM. His 2026-09-15 note, verbatim: "At this stage, it would be very difficult for the Fed to leave rates unchanged this week without eroding its inflation-fighting credibility." | Yahoo Finance URL, retrieved 2026-10-02 |
| Source URL | https://finance.yahoo.com/economy/policy/articles/fed-meeting-pivotal-moment-bond-165426497.html (retrieved 2026-10-02). His BMO bio (capitalmarkets.bmo.com/en/our-bankers/vail-hartman/) returned HTTP 403 and was not read. | — |

## Why this person matters
A junior rates strategist answers students, and his seat is the one place on a sell-side floor where Kenneth's FOMC model is a real conversation rather than a hobby. The trade: Kenneth brings a model worth arguing with and asks one question a strategist can answer in a line.

## Touchpoints
- 2026-10-02 — Sourced by extro (daily pass, part B). All five gate fields from a retrieved CNN/Yahoo article. Draft staged 2026-10-12. Nothing sent.
- 2026-10-15 — Call-push rewrite (OUTCRY dispatch): first touch now ends in a 10-minute call ask (Thu 10/22 or Tue 10/27). Old drafts retired, not deleted. Send 2026-10-12 -> 2026-10-19. Gate: SEND (analyst). Nothing sent.

## Draft (retired 2026-10-04, superseded) — LinkedIn connection note (send 2026-10-12)

> Hey Vail, your Sept 15 note said the Fed couldn't easily hold rates without eroding its inflation-fighting credibility. As a Seton Hall sophomore I built an ordered-logit model of 36 years of FOMC decisions. Where would it break? 10 min by phone Tue-Thu, or no worries if not.
>
> Kenneth Lionel

- **292 characters** (len() on the literal string; limit 300). Gate analyst: MASS 30 / SIGNAL 74, SEND.
- Hook: rung 3, real recent news. His own note, paraphrased faithfully ("very difficult ... to leave rates unchanged ... without eroding its inflation-fighting credibility"). Hook expiry: soft. If this isn't sent by 2026-10-30, the "Sept 15 note" line is stale: swap in his latest quoted note, verified first.
- Prerequisite: find the profile by name + BMO Capital Markets. If the profile doesn't show BMO, do not send.
- Follow-up: if he accepts and is silent 21 days after the send, one followup-t1 carrying the engine's call for the next FOMC meeting; then stop.

## Notes
- Unverified, from search snippets only (BMO page 403): a rotational programme before strategy, University of Michigan economics, varsity track and field. **None of it may be used** until a page is actually read. The track line would be Kenneth's sprint affinity if it verifies.
- One door per house: BMO had zero contacts before this file. Teammates named in the same snippets are not entered.

## 2026-10-04 — VOICE REWRITE (retired 2026-10-15, superseded by the call-ask draft below). Was the live send. Supersedes every earlier draft in this file and in connect/drafts/2026-10-01.md / 2026-10-02.md.

Why rewritten: the 10-02 send sheet scored 17/20 and lost on voice: every message ended on a soft escape hatch plus "Best regards, Kenneth Lionel", and "10 minutes by phone, Tuesday through Thursday" repeated across the batch. This version drops the escape hatch, signs by channel (chat-register "Kenneth" or nothing in threads Kenneth has already had; no sign-off on connection notes; "Best regards, Kenneth Lionel" only on cold first-touch email), and asks for one specific thing.

LinkedIn connection request with note, no sign-off. **Send Mon 2026-10-12.** Expiry: if unsent by 2026-10-30 the Sept 15 reference is stale; swap in his latest quoted note after reading it. Check: profile shows BMO Capital Markets.

> Hey Vail, your Sept 15 note argued the Fed couldn't easily hold rates without eroding its inflation-fighting credibility. I'm a Seton Hall sophomore, and I built an ordered-logit model of 36 years of FOMC decisions. Which input would you trust least in it?

- Gate `--level analyst`: MASS 5.0 / SIGNAL 68.8, SEND (2026-10-04). 43 words, 256 characters.

- 2026-10-04 — Voice rewrite written (extro). Nothing sent. After sending: `py -3 bin/network/mark_sent.py vail-hartman`.

## Draft - call ask, LinkedIn connection note, 2026-10-15 (send 2026-10-19)

THIS IS THE LIVE SEND. Same hook as the 10-04 voice rewrite (his Sept 15 quote, CNN via Yahoo Finance) and the same no-sign-off connection-note register; the "which input would you trust least" question becomes the topic of a 10-minute call. "ordered-logit" cut for length.

```
Hey Vail, your Sept 15 note argued the Fed couldn't easily hold rates without eroding its inflation-fighting credibility. I'm a Seton Hall sophomore with a model of 36 years of FOMC decisions. Do you have 10 minutes on a call Thu 10/22 or Tue 10/27 to tell me which input you'd trust least?
```

*Length (len(), 2026-10-15):* 290 characters, 53 words.

*Gate (score.py --level analyst, 2026-10-15):* MASS 29 / SIGNAL 84 / boilerplate 0% (batch of 24 in this pass: 18%) / SEND.

Call days are tied to send date 2026-10-19. If it goes out later, swap in the next Tue/Wed/Thu pair at least 4 days out before sending. Hook expiry unchanged: if unsent by 2026-10-30, the Sept 15 reference is stale. Check: profile shows BMO Capital Markets. Follow-up: if he accepts and is silent 21 days after the send, one followup-t1 carrying the engine's call for the next FOMC meeting (no re-ask of the call); then stop.

- 2026-10-15 — Call-push rewrite (OUTCRY dispatch): first touch now ends in a 10-minute call ask (Thu 10/22 or Tue 10/27). Old drafts retired, not deleted. Send 2026-10-12 -> 2026-10-19. Gate: SEND (analyst). Nothing sent.
