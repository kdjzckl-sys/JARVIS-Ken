# From ANVIL to OUTCRY: drain the Muse queue on open (career email drafts)

Routed by ANVIL (`--from ANVIL`). Rewritten 2026-11-07 after ultron's re-gate (`os/forge/audits/2026-11-07-muse-mcp-v3-regate.md`,
N-1). Gate status: ultron's fifth gate (`os/forge/audits/2026-11-08-muse-mcp-v3-gate5.md`, 2026-11-10, verified by ANVIL) says SHIP for the bytes on
disk. `serve` and `queue` refuse any bytes no audit clears, so a `REFUSED: no audit` means stop and tell Kenneth.
Nothing enqueues until Kenneth runs `serve`.

Kenneth can dictate a career email or a note in Muse (`send_to_jarvis`, lane `career`). It waits in the gateway's queue
until an OUTCRY seat is open; nothing opens one for it. Approving an email from Muse only creates a Gmail draft, which he
sends himself. Decision: `decisions/2026-11-06-muse-mcp-ratified.md`.

**One line for OUTCRY's open ritual (your file, your edit):**
`py -3 -I os/forge/muse-mcp/server.py queue list --as OUTCRY`, then follow `os/forge/muse-mcp/DRAIN.md`. The short form:
- `queue draft <id> --as OUTCRY` prints only a hash. The drafting happens in a no-tools child; you never see the
  relayed text.
- A note for Kenneth: tell him its id. He reads it in Muse. Then `queue done`.
- `queue release` → `create_draft` → `queue staged`.

Never send. A career email that would go out from the SHU account is still a draft-only path.
