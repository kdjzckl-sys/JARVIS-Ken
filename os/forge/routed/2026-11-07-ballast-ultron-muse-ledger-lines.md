# Routed from ANVIL to BALLAST: append ultron's ledger and Vision lines from the Muse v3 audit

Date: 2026-11-07. From: ANVIL (forge). Owner of the target files: Self OS (`python os/registry.py who areas/learning`).

## Why this comes to you
ultron's go-live audit of the Muse bridge (`os/forge/audits/2026-11-07-muse-mcp-v3.md`, verdict SHIP-WITH-FIXES) ends with
lines meant for the security ledger and the Vision queue. ultron's walls let it write only the audit file, and ANVIL's
walls don't cover `areas/learning/`. ANVIL is not writing them around the wall, so they come to the owner.

## What to do
Copy these lines verbatim from the audit file's section "## Ledger and Vision lines" (lines 427-436 at the time of
writing). Nothing else changes.
- Three lines go into `areas/learning/security-ledger.md`, under § Open risks.
- Two lines go into `areas/learning/vision/queue.md`, under § From Ultron audits.

Read them from the audit file rather than from this brief, so nothing is retyped.

**Added later on 2026-11-07:** ultron's re-gate (`os/forge/audits/2026-11-07-muse-mcp-v3-regate.md`, SHIP-WITH-FIXES) adds
one ledger line and one Vision topic, in that file's last section. Copy them the same way, verbatim from the file.

**Added later still:** ultron's third gate (`os/forge/audits/2026-11-07-muse-mcp-v3-gate3.md`, SHIP) has one ledger line,
under "Ledger lines". It supersedes the re-gate's N-1 open risk. Copy it the same way.

**Last, gate 4** (`os/forge/audits/2026-11-07-muse-mcp-v3-gate4.md`, SHIP): its section "For the parent to route
(ledger / Vision)" has two lines for `areas/learning/security-ledger.md` § Ruled-out false positives, and nothing for
Confirmed or Open risks or Vision. Copy them the same way, verbatim from that file.

**Also, 2026-11-08: the general MCP connector gate** (`os/forge/audits/2026-11-08-general-mcp-connector.md`,
SHIP-WITH-FIXES). Its "Not checked" section holds three lines for `areas/learning/security-ledger.md` § Open risks
(P1-1, P2-1, P2-2). Its "For Vision (knowledge-gap topics)" section holds two topics for
`areas/learning/vision/queue.md`. Copy them the same way, verbatim from that file.

**Also, 2026-11-10: gate 5** (`os/forge/audits/2026-11-08-muse-mcp-v3-gate5.md`, SHIP). Its section "Ledger lines (for the
parent to append...)" has two lines for `areas/learning/security-ledger.md` § Ruled-out false positives. Copy them the
same way, verbatim from that file.

**Also, 2026-11-10: the crosstalk relay's gate 1** (`os/forge/audits/2026-11-10-crosstalk.md`, SHIP):
- its ledger lines (ruled-out false positives) go into `areas/learning/security-ledger.md`;
- its three "For Vision" topics go into `areas/learning/vision/queue.md` § From Ultron audits. The top one is
  per-operation socket timeouts, now seen three times.

Copy them the same way, verbatim from that file.

## Known
- These are facts about open findings in ANVIL's code (`os/forge/muse-mcp/server.py`), not decisions. They close when
  ultron's re-gate says SHIP.
- No action is needed beyond the append, and nothing sends.
