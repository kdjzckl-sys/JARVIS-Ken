---
name: Aurelien Kamata
network: college
entry: sourced
role: Sales support officer, Payment Cash Management — Societe Generale Corporate and Investment Banking (SGCIB)
firm: Societe Generale Corporate and Investment Banking (SGCIB)
how_kenneth_knows: "LinkedIn 1st-degree connection since 2026-05-14 (Kenneth's own export). No message ever sent either direction (linkedin_graph.py thread: 0 messages, NEVER-MESSAGED)."
how_met: cold
status: cold
sourced: 2026-10-26
first_touch: ""
planned_first_touch: "2026-11-07"
last_touch: ""
next_touch: 2026-11-07
priority: medium
pirate_overlap: false
linkedin: "https://www.linkedin.com/in/aurelien-kamata-986bb218b"
channel: linkedin
channel_source: "Kenneth's LinkedIn export (linkedin_graph.py firm/gap, 09-06-2026 export)"
channel_verified: verified
channel_checked: 2026-10-26
source_urls:
  - https://www.linkedin.com/in/aurelien-kamata-986bb218b
---

# Aurelien Kamata

## Gate fields: all five from Kenneth's own LinkedIn export (connect queue `li:aurelien-kamata`)

| Field | Value |
|---|---|
| Full name | Aurelien Kamata |
| Current firm | Societe Generale Corporate and Investment Banking (SGCIB) |
| Current seat | "Sales support officer Payment Cash Management" (Position column, export dated 09-06-2026) |
| Why-them | A real, accepted 1st-degree connection sitting unmessaged for over five months — never reached out to, never declined. |
| Source | https://www.linkedin.com/in/aurelien-kamata-986bb218b (1st-degree, connected 14 May 2026) |

**Lane:** filed as `college` (not `s-and-t`) — the export tags him `markets: False`, and "Sales support officer, Payment Cash Management" is an operations/support seat, not a trading or markets desk (same call as `gilbert-rodriguez.md`/`jacob-hummel.md`).

**One-door check:** Societe Generale already has one CRM contact, `mayank-saxena.md` — VP, Hybrid Derivatives Trader (QIS) on the actual Global Markets desk, `network: s-and-t`. Kamata is a different lane (college, ops seat) and a different ask (a first touch with no desk framing), not a second door into the same seat — consistent with the JPM/Citi/Santander/Prudential pattern of one s-and-t desk contact plus a separate college-lane contact at the same large employer.

**Cadence check:** first-ever touch, no prior message either direction — not a re-touch, no cadence ceiling to clear.

## Draft

**Channel:** LinkedIn, in-thread message (already 1st-degree since 2026-05-14; not a connection-request note, so the 300-character new-connection ceiling does not apply — same exception used on `jacob-hummel.md`/`gilbert-rodriguez.md`). 275 characters, 44 words (`len()`-derived against the literal string below — under the move's own 60-word cap).
**Send:** Sat 2026-11-07 (CRM-wide `next_touch` sweep across every lane: `2026-11-07` returns zero hits anywhere — fully clean; nearest neighbors `matthew-kiselica.md` et al. on 11-06, none shared firm or recipient, per `les-00007`). **Follow-up trigger:** no reply 10 business days after send -> stop, no second chase (one unanswered first touch does not earn automatic escalation).

> Hi Aurelien, we connected a while back but never actually said hello. Saw you are in payment and cash management support at SGCIB, curious what that seat actually covers day to day: more operational infrastructure, or client-facing problem solving? No need for anything long.

**Honesty check.** Only name, firm, title, and the connection date come from Kenneth's own export. No hook was available in `connect/queue.json` (`hooks: []`, `gives: []`) and no first-party bio page exists to source a specific fact from, so the note asks directly about the seat itself rather than fabricating a hook — per `les-00040`'s discipline, a quoted/sourced fact is used when one exists; none existed here, so none is invented. Nothing about his school, background, or how Kenneth knows him beyond the LinkedIn connection is asserted.

## Touchpoints

- 2026-10-26: Entered from `connect/queue.json` (2026-10-24T16:36:17 generation, `li:aurelien-kamata`, `in_crm: false`). Verified the real row via `bin/network/linkedin_graph.py firm "Societe Generale"` + `gap --csv` rather than trusting the queue's name-derived slug (`les-00019`/`les-00030`) — confirmed firm, role, connection date, and profile URL exactly match the queue's evidence line. First touch drafted above. Nothing sent.

## Notes

- Private to Kenneth.
- Sibling queue entries left undrafted this pass, per the one-verified-increment discipline: `li:alexander-duerr` (Guggenheim Securities, `ask_for_intro` via `andrew-youngberg.md`) — held, not just deferred: `andrew-youngberg.md` carries an open, unresolved `report_back` (did the 2026-04-17 call happen, what did he say) that Kenneth has not closed out. Asking Youngberg for an intro favor before that open thread is resolved would sequence a favor ahead of an unanswered question, the same class of collision already named for `li:thomas-dillmann`/`albert-savastano.md` on 2026-10-21. `li:talynn-diaz` (PGIM, `linkedin_note`, `gives: auctus_build`) — left for a future pass; its hook explicitly leads with "the Auctus AI-ops build (a working automation, not a deck)," which needs a check against what Auctus can currently show before it ships, not a rushed inclusion just to fill the floor.
