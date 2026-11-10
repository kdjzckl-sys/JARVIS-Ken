# From ANVIL to TORQUE: drain the Muse queue on open, and build the proposal store to the gateway's interface

Routed by ANVIL (--from ANVIL). One brief, so the seat opens once (JARVIS, 11-06). Do not act on it before ANVIL's Phase 3 report
lands in `os/forge/muse-mcp/TEST-v3.md`. Nothing can enqueue until Kenneth runs `serve` at Phase 4.

Kenneth's choices (11-06, relayed by JARVIS): pickup = **open seats only**, so nothing opens TORQUE for a Muse item; an approval
from Muse only **stages** (a Gmail draft he sends himself). Decision: `decisions/2026-11-06-muse-mcp-ratified.md`.

## 1. The proposal store: the spec is already yours
`inbox/routed/2026-11-06-torque-proposal-store.md` (JARVIS, Kenneth's words: "think more on this and build a more developed and
stable code"). Research → implement → test → build. What the gateway needs from it, exactly:
- `get(proposal_id, version) -> {"text": str, "sha256": str}`, where sha256 = `hashlib.sha256(text.encode("utf-8")).hexdigest()`
  over exactly the returned text. The gateway re-hashes, and refuses a store whose sha256 doesn't match its own text.
- proposal_id matches `^\d{4}-\d{2}-\d{2}-[a-z0-9][a-z0-9-]{0,63}$`; version is an int from 1.
- The module is a `.py` inside `os/auctus/`, named by `MUSE_MCP_PROPOSAL_STORE`, and loaded BY PATH under `py -3 -I` (no script
  dir on `sys.path`).
  - **Keep it self-contained: stdlib only, no sibling imports.** Corrected 2026-11-07 on ultron's third gate,
    `os/forge/audits/2026-11-07-muse-mcp-v3-gate3.md` Q3.
  - The gate pins the store file itself, not what it imports.
  - The store's own gate will pin a manifest of every file in its directory, and refuse anything the manifest doesn't
    cover.
- `stage(proposal_id, version, sha256)` is YOUR seat's call, never the gateway's. Make it after `queue release` (below), with the
  fields release prints. It refuses a sha256 that doesn't match the version on disk, and refuses `client_terms_checked: false`.

## 2. One line in TORQUE's open ritual (your file, your edit)
**Rewritten 2026-11-07 after ultron's re-gate (`os/forge/audits/2026-11-07-muse-mcp-v3-regate.md`, N-1).** The relayed text
never enters this seat, which holds Bash and runs in auto mode. Drafting happens in a headless child with no tools; you
see only a hash. Gate status: ultron's fifth gate (`os/forge/audits/2026-11-08-muse-mcp-v3-gate5.md`, 2026-11-10, verified by ANVIL) says SHIP for
the bytes on disk. `serve` and `queue` refuse any bytes no audit clears, so a `REFUSED: no audit` means stop and tell
Kenneth. Nothing enqueues until Kenneth runs `serve`.

On open: `py -3 -I os/forge/muse-mcp/server.py queue list --as TORQUE`, then follow `os/forge/muse-mcp/DRAIN.md`:
- `queue draft <task_id> --as TORQUE`: prints `drafted <hash16>` or a fixed reason.
- A task or note for Kenneth: tell him its id. He reads it in Muse. Then `queue done`.
- `approved ... STAGE IT`: `queue release <hash16> --as TORQUE` prints the bytes Kenneth approved. Create the Gmail draft
  with `create_draft` (no send verb) from exactly those fields. Then `queue staged <hash16> --as TORQUE --gmail-draft-id <id>`.
- **Proposals:** `queue draft` refuses them until the proposal-drafting path is wired to your store.
  - That path will call `create` from the CLI, never from the seat, so the seat never handles relayed or drafted
    proposal text.
  - Build the store to §1. The gateway side lands with a later gate.

Never send. The send is Kenneth's, from Gmail.
