# OUTCRY session, 2026-10-16: main tasks, outcome and retro

**Raw transcript** (stays outside the repo because it holds Class A contact data):
`C:\Users\lionelke\.claude\projects\C--Users-lionelke-Downloads-JARVIS\f611dd68-1a3f-4714-bf80-d820e63262c4.jsonl`
Resume it with `claude --resume f611dd68-1a3f-4714-bf80-d820e63262c4`.

## What Kenneth asked (verbatim)
> "I want you to do the main tasks (Job applications, networking emails (all emails go through my shu.edu not my personal email, target recuriters as well, i want to connect with people that have common interests with me but also do something in S&T), Early insights program, update the playbook sheet for S&T) I want my jarvis on vercel so it can run faster"

## Rulings Kenneth made during the session (verbatim, now standing rules)
- "all emails go through my shu.edu not my personal email"
- "ok I'm only looking at NY, unpaid is fine for insights"
- Patrick Gordon (Piper MD): "I probably would skip him over"
- Database question: "how can i movethis to a database." Answered; the build belongs to ANVIL.

## Outcome

| Task | Result | Where |
|---|---|---|
| Job applications | 21 live packets found, then 21 roles killed by the NY-only rule. 17 now ready to submit (7 dated, 10 rolling). Nothing submitted; Kenneth submits. | `os/career/2026-10-16-apply-board.md`, `areas/career/apply-queue.md` |
| Insight programs | Sweep #3: TD (10-28), MS EI (submit by 10-29), Citi Early ID (10-23), Standard Chartered Spring Insight NY (11-15, opened after the unpaid ruling) | same board |
| Rules into code | `bin/career/seat_gate.py --check` (NY metro + paid-unless-insight), with tests, wired into queue_query/undated/drafts | `areas/career/ROLE-SPEC.md` "Seat gate" |
| SHU networking emails | 9 sendable drafts (7 recruiter inboxes: MS, BMO, SMBC, Loop, Ramirez, SWS, Stifel; 2 practitioners: Valentine, Casamassima). 1 held and then skipped (Gordon). LinkedIn-only list for JPM/GS/BofA/Citi and others. NOT in Outlook yet. | `areas/network/outbox/2026-10-16-shu/` |
| S&T playbook sheet | The Networking Playbook tab was out of date against the 10-10, 10-15 and 10-16 rules and was rewritten. The workbook was rebuilt twice (672 CRM rows). | `os/career/st-workbook/ST-Recruiting-Workbook.xlsx`, `build.py playbook()` |
| JARVIS on Vercel | Routed to ANVIL with pushback. Only the cockpit can move, and it needs a Neon mirror plus an ultron gate. A database migration plan was given. | `os/career/routed/2026-10-16-jarvis-on-vercel.md` |
| Found on the way | Extro's 14 max_turns errors ($35.89, no output). The C: drive hit 0 bytes and truncated apply-queue.md (it was rebuilt). | `os/career/proposals/2026-10-16-extro-max-turns.md` |

**North-star outcome: 0 new conversations.** Nothing was sent this session. Every deliverable is upstream of the metric. About 100 SHU drafts from 10-12 plus today's 9 are still unsent.

## Time spent
- hunter pass 1: ~65 min. extro batch: ~94 min. hunter pass 2 (rulings): ~39 min.
- Patrick Gordon: 3 turns on a contact Kenneth then skipped.

## How we could have reached the outcome faster

1. **Ask the binding filters before fanning out.** Hunter pass 1 built packets for RBC Wilmington, Voloridge FL and the Chicago shops, and the NY-only ruling killed 21 roles an hour later. That one question ("Location? Unpaid OK for insights?") would have saved most of pass 2 (~39 min) and the packet work on the killed roles. Rule: before any apply sweep, confirm location, pay and track, unless MEMORY already states them. They do now.
2. **Unblock the send path first, in parallel.** The SHU Outlook drafts could never land, because the connector is Mail.Read only (known since 10-05) and the shu Chrome profile needs Kenneth's login. Asking him to open it at minute 1 would have let the drafts load while the agents ran. Longer term: request Mail.ReadWrite admin consent for the M365 connector on lionelke@shu.edu so drafting needs no browser.
3. **Point the work at the real bottleneck.** The north star is gated by sending, not drafting (100+ unsent). The fastest route to a conversation was a send session on the existing backlog, then new drafts. The session produced more inventory.
4. **Preflight the box.** C: was at about 1.3 GB before the fan-out and hit 0 mid-run, which cost a truncated queue and lost countdown notes. Add disk-free and RAM checks to the `/outcry` readout, and don't fan out under 5 GB.
5. **Filter on path at sourcing, not at the gate.** Gordon (a bank MD on a private-markets desk, off the JPM path) should never have been drafted. Extro should drop off-path MDs at sourcing instead of drafting them and holding them for Kenneth. Hand held items over with a recommendation and a one-word choice.
6. **Make the playbook read its rules, not restate them.** The playbook tab drifted because build.py hardcodes strings. Generate the rule rows from levels.json, mailroute.py and the MEMORY standing rules so a ratified change shows up on the next rebuild.
7. **Set expectations on verified-only volume.** 9 of 20 was predictable: bulge brackets print no recruiter emails. Say up front that recruiters at JPM/GS/BofA go through LinkedIn and that one interactive LinkedIn session from Kenneth is the lever.

## Open when we come back
- [ ] Free C: (iCloud Photos about 93.6 GB, pagefile 21.5 GB versus a 5 GB peak)
- [ ] NEA (closed 10-16 11:59pm PT; confirm whether submitted)
- [ ] Open the shu Chrome profile, load the 9 + ~100 SHU drafts, then do a send session
- [ ] Pick an extro option (proposal 2026-10-16-extro-max-turns.md)
- [ ] ANVIL's Vercel/Neon recommendation
- [ ] Bridgewater (Westport CT) / Tulane IMO (White Plains): ASK
- [ ] Ratify the kernel memory update (proposals/2026-10-16-memory-ny-only-unpaid-insights.md)
- [ ] Add the /learned ledger entry (journal/ is kernel-owned, so the text is below)

## Proposed /learned ledger line (kernel's to append)
2026-10-16: Ask the binding filters (location, pay, track) before an apply sweep. One question would have saved a 39-minute re-pass and 21 wasted packets. And unblock the send path before generating drafts: the north star is gated by sending.
