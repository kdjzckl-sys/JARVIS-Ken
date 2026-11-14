---
name: "Curtis O. Langdon, Jr."
network: s-and-t
crm: st
tier: recruiter
tier_basis: "Export title 'Global Markets Recruiting Lead' at RBC Capital Markets (Connections.csv). Campus/markets recruiting maps to the recruiter row."
entry: sourced
role: "Global Markets Recruiting Lead, RBC Capital Markets"
firm: RBC Capital Markets
how_met: cold
how_kenneth_knows: ""
status: sent-no-reply
sourced: 2026-11-02
first_touch: 2026-03-17
planned_first_touch: ""
last_touch: 2026-03-17
next_touch: 2026-11-19
priority: high
pirate_overlap: false
blocked_by: ""
email: ""
linkedin: "https://www.linkedin.com/in/curtisolangdonjr33"
channel: linkedin
channel_verified: verified
channel_source: "Kenneth's LinkedIn data export (Complete_LinkedInDataExport_09-06-2026), Connections.csv + messages.csv; thread read 2026-11-02 via bin/network/linkedin_graph.py thread 'Curtis O. Langdon' (1 message)"
channel_checked: 2026-11-02
source_urls:
  - https://www.linkedin.com/in/curtisolangdonjr33
---

# Curtis O. Langdon, Jr.

## Gate fields

| Field | Value | Source |
|---|---|---|
| Full name | Curtis O. Langdon, Jr. | Connections.csv |
| Current firm | RBC Capital Markets | Connections.csv (seat as of the 09-06 export) |
| Current seat | Global Markets Recruiting Lead | Connections.csv |
| Why-them | He runs recruiting for the exact division Kenneth is applying to, and the lane holds almost no named recruiter-tier contacts. He's 1st-degree already. | export |
| Source URL | https://www.linkedin.com/in/curtisolangdonjr33 | export |

## Why this person matters
He controls the RBC Global Markets funnel directly. One recruiter who recognizes Kenneth's name when the Summer 2028 pile opens is worth more than a cold desk note. The trade: a short, specific question about how his side weighs sophomores, not a request for a favor.

## Touchpoints
- 2026-03-16 — Connected (export date).
- 2026-03-17 — Kenneth's only message: the old formal template ("Mr. Langdon... coffee near your headquarters"). No reply.
- 2026-11-02 — Entered by extro (Part A). Re-open drafted in `connect/drafts/2026-11-02.md`, send Thu 11-12 (after ken-maruri's RBC touch on 11-04). Nothing sent.
- 2026-11-14 — **Two findings, goal-run.** (1) Today's `connect/queue.json` (generated 2026-11-14T11:00:14) flags `li:curtis-o-langdon` as `in_crm: false` — stale, same class of generated-flag bug as `john-novak`/`grayson-stier`/`ryan-mcneilly` above: this file already exists, the slug (`curtis-o-langdon`) just doesn't match the filename (`curtis-langdon.md`), so the move-generator's name match missed it. Not fixed in `queue.json` (generated, not hand-maintained); flagged here so a future pass doesn't re-source this person as new. (2) The 11-02 re-open draft's `next_touch: 2026-11-12` is now **2 days overdue to send** — Kenneth's action, not a file fix. Re-ran the draft through `score.py --stdin --level recruiter`: verdict REWRITE, MASS 5 / SIGNAL 59, flag `ANCHOR (cannot judge: no facts on file for this recipient)`. Confirmed this is the known `--stdin`-mode limitation already resolved on `allan-garcia.md`/`christopher-topczewski.md` (the mode has no contact file to check a fact against) — the message does carry a real, person-specific, retrieved fact ("You lead Global Markets recruiting at RBC," from the LinkedIn export), so REWRITE is a mode artifact, not a real defect. Draft stands as-is, ready to send; no rewrite performed.
- 2026-11-14 — follow-up drafted 2026-11-14, NOT sent. Text: `outbox/2026-11-14-li-followups/FOLLOWUPS.md`, send Thu 2026-11-19.

## Notes
- The export lists a personal email address for him. It isn't recorded here and isn't a channel: the `s-and-t` lane runs on LinkedIn, and a personal address isn't a cold-email target.
