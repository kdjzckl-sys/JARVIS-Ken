---
name: Matthew A. Johnson
network: s-and-t
crm: st
tier: analyst
entry: known
source: kenneth
how_kenneth_knows: "Kenneth cold-messaged him; they had a conversation on 2026-10-04. He told Kenneth he can reach out with any questions."
role: Convertible Bonds Trader — UBS
firm: UBS
how_met: cold-converted
status: spoke
sourced: 2026-10-04
first_touch: 2026-10-04
last_touch: 2026-10-04
next_touch: 2026-11-20
priority: high
pirate_overlap: false
email: ""
email_pattern: ""
email_pattern_basis: ""
linkedin: "https://www.linkedin.com/in/matthew-a-johnson-b47979215/"
phone: ""
inbox: ""
channel: linkedin
channel_source: "Kenneth: existing LinkedIn message thread, 2026-10-04"
channel_verified: verified
channel_checked: 2026-10-04
source_urls: ["https://www.linkedin.com/in/matthew-a-johnson-b47979215/"]
---

# Matthew A. Johnson

## Why he matters

A live conversation with a trader on a UBS desk. UBS is one of the 17 banks in the S&T sweep, and
someone Kenneth has actually spoken to is the advocacy the `s-and-t` lane exists to build.

## Gate fields

| Field | Value | Source |
|---|---|---|
| Full name | Matthew A. Johnson | Kenneth, 2026-10-04 |
| Current firm | UBS | Kenneth, 2026-10-04 |
| Current seat | Convertible Bonds Trader | Kenneth, 2026-10-04 |
| School | Williams College | Kenneth, 2026-10-04 |
| Why them | Kenneth spoke with him on 2026-10-04: a live relationship on a UBS trading desk | Kenneth |
| Source URL | Kenneth, in conversation (`entry: known`, no URL by design) | Kenneth |

## Standing offer

**He told Kenneth he can reach out to him with any questions.** That is an open door, and the
right way to use it is one specific question that only a convertibles trader at UBS can answer.
A "just checking in" message wastes it.

- `tier: analyst`: Kenneth says he's junior. "Junior trader" sits in the `analyst` row of the README.
- `how_met: cold-converted`: Kenneth cold-messaged him and the message became a conversation.
- `next_touch: 2026-11-01`: four weeks out, the floor of the S&T 4–8 week cadence. Go earlier only if
  a real question comes up.

## Known-contact rule

Recorded from Kenneth's words only: name, seat, firm, and that they spoke on 2026-10-04.
**Do not enrich from the web.** What was discussed is unknown until Kenneth says it.

## Touchpoints

- 2026-10-04 — Conversation with Kenneth. Added to the CRM on Kenneth's instruction.
- 2026-10-04 — Kenneth confirmed: junior, cold message converted, open offer to ask any questions. Next touch set 2026-11-01.
- 2026-10-04 — Channel confirmed by Kenneth: LinkedIn. The thread already exists; the next touch is a reply in that thread, not a new connection note. Profile URL not yet recorded.
- 2026-10-04 — Kenneth added: went to Williams College.
- 2026-10-05 — Kenneth supplied the LinkedIn profile URL; recorded in `linkedin`. Not visited or enriched (known-contact rule).
- 2026-10-05 — Open: what was discussed on 10-04 is still unknown. Kenneth will add it before the 11-01 touch (sticky in `inbox.md`).
- 2026-10-19 — Connect queue `report_back`: drafted (see Draft section, send Tue 11-03). Thread not in the 09-06 export; call content still not on file, so the draft does not claim to act on advice. next_touch 11-01 -> 11-03. Nothing sent.
- 2026-11-02 — Queue re-served `report_back`. The 10-19 draft offered Tue 11/3, its own send day, so it is superseded by the live text in `connect/drafts/2026-11-02.md` (call days Thu 11/5 or Tue 11/10, send Tue 11-03). What was discussed on 10-04 is still not on file, so the message claims no advice acted on. Nothing sent.

## Draft - 2026-10-19 (extro daily pass)

**Channel:** report_back, LinkedIn message in the existing thread
**Send:** Tue 2026-11-03

> Hey Matthew,
>
> Thanks for making time on the 4th. You said I could come back with questions, so here is one I couldn't answer from the outside: on a convertibles desk, how much of the day goes to running the delta hedge versus pricing new issues as they print?
>
> If a phone call is easier, Tue 11/3 or Thu 11/5 after the close works on my end.
>
> Kenneth

**Length:** 350 characters, 68 words

Thread not in the 09-06 export (the 10-04 exchange post-dates it; `linkedin_graph.py thread` returns 0 messages). What was discussed on 10-04 is still NOT on file, so this message does not claim to act on advice. It uses his standing offer ("reach out with any questions") with one question only a convertibles trader can answer. If Kenneth can add one line on what they talked about, swap it in for the first sentence before sending.

**Follow-up trigger:** No reply in 10 business days: one followup-t1 with something new, then stop. Next touch after that no sooner than 4 weeks (S&T cadence).
After sending: `py -3 bin/network/mark_sent.py matthew-a-johnson`. Nothing sent.

## Draft - report-back, LinkedIn existing thread (written 2026-11-17, send Fri 2026-11-20). Supersedes the 11-02 text.

> Hey Matthew,
>
> Back on October 4 you said I could come back with questions, so here's one. On the UBS convertibles desk, when a new issue prices, how much of the day goes to setting up the hedge versus quoting the paper that already trades?
>
> Happy to take it by phone instead, Monday 11/30 or Wednesday 12/9 after the close.
>
> Kenneth

- 332 characters. Gate --level analyst: only ANCHOR (stdin artifact). What was discussed 10-04 is still NOT on file: if Kenneth remembers it, swap it into sentence one.
- Follow-up trigger: no reply 7 business days after send, one note with new information, then stop.
- After sending: log the touchpoint here (first_touch already set 2026-10-04).
