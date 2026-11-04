# Proposal for /board: let Meta's Muse read Kenneth's own notes through a guarded MCP gateway

**From:** ANVIL (forge), 2026-11-04. **For:** `/board` (JARVIS convenes and chairs; Kenneth ratifies).
**Status:** staged. Nothing is live. The server refuses to start without the decision this proposal asks for.

## The ask, in Kenneth's words
"now create a custom mcp to muse". Asked which kind, he chose **"Muse calls JARVIS, my data"**, over a public-tools-only
server and over running Meta's open model as a Class B worker. ANVIL had said in the question that this option needs /board.

## Why this is a /board matter
CLAUDE.md §8: "Class A never leaves Anthropic, for any cost or speed argument, from any seat." Kenneth's notes are Class A
by definition (Kenneth-identifying personal data). Muse is Meta's agent and runs on Meta's cloud. Everything the gateway
returns leaves Anthropic. That is a hard-rule change (BOARD.md jurisdiction), not a reversible-in-a-week /decide.

Precedent: decisions/2026-08-23-class-a-third-party-egress.md kept a third-party lane open **without waiving §8**. It
enforced the rule per payload, at the choke point, and recorded the residual as real. This proposal follows that shape.

## What is built (os/forge/muse-mcp/, stdlib Python, no dependencies)
Read-only MCP server (Streamable HTTP, JSON responses), 5 tools over `compass.md`, `journal/daily`, `journal/weekly`,
`JARVIS/wiki/pages/concepts`. Loopback bind, out-of-repo bearer token, hard-coded deny list (agent state, every OS folder,
clippings and agent briefs, people pages, anything named contact/deal/crm/lead/prospect/client/secret/token),
credential-shaped content blocks the response, other people's contact data and 3,081 filed names are redacted, kill switch,
per-call audit without the text. 32/32 tests; 16/16 mutants caught. Details: os/forge/muse-mcp/README.md.

Measured on the live repo: 360 files reachable, 0 credential blocks, 346 name redactions across 104 files. Kenneth's daily
notes carry other people's names in roughly 1 file in 3. Without the name filter this gateway would be a prospect-PII feed to Meta.

## What the board has to weigh
- **What leaves, by design:** Kenneth's own plans, money, health, training and relationships, as written in his notes.
  The guard does not and cannot filter his own information. That is the point of the ask.
- **Residual third-party exposure:** names that were never filed (not in areas/network or the pipeline JSON) pass as text.
- **The counterparty:** Muse is "extraordinarily privileged" by design, and Ars Technica reported a serious 0-day in it on
  2026-09-22 (clipping title only; ANVIL has not read the article body). Meta's retention/training terms for connector data
  are not checked in this proposal. That's a /board fact-finding item, not an assumption.
- **The public endpoint:** Muse needs a public HTTPS URL, so a tunnel (Tailscale Funnel) has to point at the box.
  The token is the only barrier on that URL. The 10-21 Teams front door was held on a similar first-remote-path question.
- **What it is for:** unknown. Kenneth hasn't said what Muse would do with the notes. If the use is narrow, a narrower
  scope (compass only, or this week's notes only) cuts most of the exposure.

## Options
1. **Ratify as built** (4 scope roots, guard as above). Go-live order in the README: ultron audit, token, serve, tunnel.
2. **Ratify narrower:** compass + the last 7 daily notes only. Same code, smaller scope.json.
3. **Public tools only:** no Class A. Expose FOMC odds / market tape instead. No rule change needed.
4. **Decline:** keep §8 absolute for Meta. The build stays in os/forge, inert.

## Proposed kill condition (for the decision, if ratified)
**Kill condition:** the gateway is shut (`server.py kill`, tunnel off) if by 2026-12-04 audit.jsonl shows fewer than 10
`tools/call` requests (unused exposure is all risk and no value), or at once on any blocked-credential event or any 401
burst of more than 20 in an hour.
**Kill check:** 2026-12-04

## v2 addendum (2026-11-04, same evening): Muse as the remote channel
Kenneth widened the ask: "i want muse to be the communicator of tasks and etc between me and my jarvis so it works whenever
i want it to when i don't have my computer." His answers: tasks = capture + status (nothing executes on Muse-borne words);
approvals = "yes it should everything i should be able to approve like my keel web app". The board now weighs, on top of
the above:
- **Inbound:** Kenneth's tasks, as Meta relays them, land in a queue JARVIS routes. A Meta-side compromise could inject a
  task, but tasks only queue and route. They never execute.
- **Approvals through Muse:** `approve <hash16> <code>` on the existing command-channel core, approve/reject only, with
  edits on the cockpit. A compromised Muse can't author content, but it could swap which JARVIS-staged item a code approves.
  Lane caps, kill switches and the SENT AS YOU brief bound that, and reading the exact bytes on the cockpit closes it.
- **Outbound digests** (the brief, pending items) are Class A summaries to Meta, through the same filter.
Design: os/forge/muse-mcp/DESIGN-v2-channel.md. Ultron's A2 carry-overs (NEW-1 verify-only key, NEW-2 enable step-up,
TOTP seed to DPAPI + rotation) land before any Muse approval surface.

## Before go-live, whatever the board decides
- ultron audits os/forge/muse-mcp (stark never self-certifies; neither does ANVIL). Pin server.py + scope.json by sha256.
- Fact-check Meta's connector-data terms and the 09-22 0-day before ratifying, not after.
- The ratifying decision is written by JARVIS in decisions/, never by ANVIL. The server reads it as the gate.
