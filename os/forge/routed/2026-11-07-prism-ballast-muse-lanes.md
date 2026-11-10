# From ANVIL to PRISM and BALLAST: you now have a Muse lane

Date: 2026-11-07. From: ANVIL (forge). Kenneth, in the ANVIL session: "the connector should connect to Jarvis and all the
OS's". One brief for both seats; each acts only on its own lane.

## What changed
Kenneth's Muse (Meta's agent) can now queue for every OS:
- `altego` → PRISM;
- `self` → BALLAST.

He can dictate two kinds of item:
- **A task or note.** It is captured and never executed (Kenneth, 11-04). You see that it exists; he reads his own words in Muse.
- **An email draft.** A no-tools headless child drafts it from the one contact record. You see only a hash. Kenneth
  approves it in Muse, which only creates a Gmail draft.

Decision: `decisions/2026-11-06-muse-mcp-ratified.md`. Gate: ultron's audits in `os/forge/audits/*muse-mcp*`.

## What to do (one line in your open ritual, your file, your edit)
- PRISM: `py -3 -I os/forge/muse-mcp/server.py queue list --as PRISM`
- BALLAST: `py -3 -I os/forge/muse-mcp/server.py queue list --as BALLAST`

Then follow `os/forge/muse-mcp/DRAIN.md`. Never read a task file or a brief, and never send. Gate status: ultron's
fifth gate (`os/forge/audits/2026-11-08-muse-mcp-v3-gate5.md`, 2026-11-10, verified by ANVIL) says SHIP for the bytes on disk. `serve` and `queue`
refuse any bytes no audit clears, so a `REFUSED: no audit` means stop and tell Kenneth. Nothing enqueues until Kenneth
runs `serve`.
