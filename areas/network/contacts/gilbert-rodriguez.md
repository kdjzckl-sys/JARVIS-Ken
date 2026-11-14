---
name: Gilbert Rodriguez
network: college
entry: sourced
role: Associate — JPMorganChase
firm: JPMorganChase
how_kenneth_knows: "LinkedIn 1st-degree connection since 2026-02-26 (Kenneth's own export). Kenneth sent one cold message that day (consulting-firm pitch, asked for a call); no reply on record (linkedin_graph.py thread: 1 message, SENT-NO-REPLY)."
how_met: cold
status: sent-no-reply
sourced: 2026-10-21
first_touch: 2026-02-26
planned_first_touch: ""
last_touch: 2026-02-26
next_touch: 2026-11-18
priority: medium
pirate_overlap: false
linkedin: "https://www.linkedin.com/in/gilbert-rodriguez-698b221b4"
channel: linkedin
channel_source: "Kenneth's LinkedIn export (linkedin_graph.py firm/gap, 09-06-2026 export)"
channel_verified: verified
channel_checked: 2026-10-21
source_urls:
  - https://www.linkedin.com/in/gilbert-rodriguez-698b221b4
---

# Gilbert Rodriguez

## Gate fields: all five from Kenneth's own LinkedIn export (connect queue `li:gilbert-rodriguez`)

| Field | Value |
|---|---|
| Full name | Gilbert Rodriguez |
| Current firm | JPMorganChase |
| Current seat | "Associate" (Position column, export dated 09-06-2026) |
| Why-them | A finance-adjacent JPM seat Kenneth already opened a thread with, that went unanswered — and 8 months later Kenneth has real, verified context at the same firm to re-approach with, instead of repeating the same cold pitch. |
| Source | https://www.linkedin.com/in/gilbert-rodriguez-698b221b4 (1st-degree, connected 26 Feb 2026) |

**Lane:** filed as `college` (not `s-and-t`) — the export tags him `markets: False`, and "Associate" in the Consulting/Audit space at JPM is not a trading or markets desk. **Not re-asserted here:** Kenneth's original 2026-02-26 message claimed Gilbert went from Seton Hall into Consulting/Audit at JPM — that claim came from Kenneth, not from any source this file can verify, so it is not repeated as a new fact and is not used as a hook in the draft below.

**One-door check:** JPMorganChase already has three contacts in this CRM — `anthony-rizzo.md` (Cross Asset Derivatives Trader), `daniel-rossi.md` (Global Finance & Business Management Analyst), `nicholas-nelson.md` (Senior Associate) — same large-employer scale exception already applied to JPM/Citi/Santander/Prudential elsewhere in this CRM (`goals/network-outreach.md`, "Source down five desks" closure); not a small-firm one-door case. Those three names are used in the draft only as a true fact about Kenneth's own network, not as a request to be introduced to any of them.

**Cadence check:** last (and only) touch was 2026-02-26 — this is a follow-up roughly 8 months after a single unanswered message, well past the `college`-lane floor and nowhere near over-touching (`goals/network-outreach.md` "Cadence discipline" — a non-reply is not a decline, so a second touch is legitimate).

## Draft

**Channel:** LinkedIn, in-thread message (already 1st-degree since 2026-02-26; not a connection-request note, so the 300-character new-connection ceiling does not apply, same exception used on `jacob-hummel.md`/`matthew-gonzales.md`). 318 characters, 55 words (`len()`-derived against the literal string below — under the move's own 60-word cap).
**Send:** Sat 2026-10-31 (`college`-lane `next_touch` sweep: `2026-10-31` returns zero hits anywhere in the CRM, in any lane — clean; nearest neighbors `henry-demetrius.md` 10-30 and `janaki-haddad.md` 11-04, no shared firm or recipient, per `les-00007`). **Follow-up trigger:** no reply 10 business days after send -> stop, no second chase (one unanswered follow-up on top of one unanswered cold open is the ceiling).

> Hi Gilbert, reaching back after a while, no hard feelings if the timing's still off. Since I messaged in February I've connected with a few other folks at JPM and gotten more context on the different groups there. Curious how the Consulting/Audit seat intersects with markets, if at all, one line is plenty either way.

**Honesty check.** Only name, firm, title and the connection/send dates come from Kenneth's own export and message history. "Connected with a few other folks at JPM" is true and verified (`anthony-rizzo.md`, `daniel-rossi.md`, `nicholas-nelson.md` are all real, sourced CRM entries) but no name is used and no intro is requested — the question is about Gilbert's own seat, not a favor asked of him (`les-00052`: don't comment on seniority, ask what Kenneth doesn't know). Nothing about his school or how he connected is asserted, since the only source for that is Kenneth's own unverified 2026-02-26 claim.

## Touchpoints

- 2026-02-26: Kenneth's own cold open (consulting pitch, asked for a call). No reply on record.
- 2026-10-21: Entered from the `connect/queue.json` 2026-10-21 09:31 generation (`li:gilbert-rodriguez`, `in_crm: false`), hook "knows someone at JPMorganChase... a question to them, not an intro." Verified the real row via `bin/network/linkedin_graph.py firm "jpmorgan"`/`gap --csv` rather than trusting the queue's name-derived slug (`les-00019`/`les-00030`). Follow-up drafted above. Nothing sent.
- 2026-11-14 — follow-up drafted 2026-11-14, NOT sent. Text: `outbox/2026-11-14-li-followups/FOLLOWUPS.md`, send Wed 2026-11-18.

## Notes

- Private to Kenneth.
- Sibling queue entry `li:thomas-dillmann` (Lazard Asset Management, `ask_for_intro` via `albert-savastano.md`) was deliberately left undrafted this pass, not for the usual "keep the increment at one" reason alone: `albert-savastano.md` already carries an overdue (`next_touch: 2026-10-15`, 6 days overdue), unsent, SEND-READY Draft B that is itself a 6-months-overdue report-back Kenneth owes Savastano. Asking Savastano for a favor (an introduction to a colleague) before that report-back ever goes out would sequence the ask ahead of the debt — the exact kind of collision `les-00007`/`les-00042` class lessons guard against, just not a same-day one. The Dillmann intro-ask cannot be drafted cleanly until Draft B on `albert-savastano.md` is sent; that is Kenneth's action, not a file fix.
