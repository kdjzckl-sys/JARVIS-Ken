# ANVIL resume pointer (2026-11-09)

Written for the next keeper revive. The revive prompt points at `inbox/routed/2026-10-28-anvil-keeper-install.md`.
That brief is DONE (installed 10-29; see `2026-10-29-keeper-install-status.md`). Don't redo it.

## Where the main ANVIL thread stands

- **Muse bridge v3 gate 5: NOT dispatched, and held.** It needs Kenneth to say "gate 5", plus RAM >= 1500 MB on two reads.
  The brief is `os/forge/muse-mcp/REGATE-4-BRIEF.md` and the audit goes to `os/forge/audits/2026-11-08-muse-mcp-v3-gate5.md` (absent at 14:31).
  server.py sha256 starts `8a11a104`, which matches the brief, so nothing has drifted. `serve`/`queue` refuse until gate 5 says SHIP.
- **Undelivered briefs (waiting on Kenneth to paste them into the right seat):** `os/forge/routed/2026-11-08-prism-altego-backend-binds-all-interfaces.md`
  (PRISM was released by hand at 12:23 and is not open) and `os/forge/routed/2026-11-07-ballast-ultron-muse-ledger-lines.md` (no BALLAST seat).
- **General MCP connector:** gate = SHIP-WITH-FIXES, so wire nothing. The P2-1 lock and P2-2 install path are Kenneth's steps.

## Not this seat's thread

- **ANVIL-keel** (session df4e0a6e) runs the Keel council round 2. It is a separate kept seat in RAM-WAIT. The keeper reopens it at >= 1500 MB free.
  Don't pick up its work from here (one window per thread).

## 14:15 death, verified from the logs

The battery died: the AWAKE hold let go under 20% at 13:44, and the box booted again at 14:18:50.
Between 14:21 and 14:29 the keeper reboot-revived OUTCRY, ANVIL and tab 15781c99. ANVIL-KEEL and tab 1c77601b are in RAM-WAIT (277-791 MB free).
The keeper task is healthy: LastTaskResult 0, ticking every 2 min, on AC at 13%.
