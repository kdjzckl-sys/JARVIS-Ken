# Muse bridge v3: Phase 2 (implement), status

Started 2026-11-06 ~15:05 ET on Kenneth's choices, relayed by JARVIS (peer jarvis-95):
1. **Pickup = (b), open seats only.** No scheduled headless drafter. A Muse item waits in the gateway's queue, and
   `task_status` says "waiting for <SEAT> seat" until Kenneth opens that seat and it drains the queue. Corroborated on disk:
   `inbox/routed/2026-11-06-torque-proposal-store.md` §Pickup.
2. **Item binding = (B).** Approving from Muse only stages a Gmail draft. The step-up spend is bound to the draft's sha256 on
   the server, and the Gmail draft is the trusted display. (A), an item-bound code on the cockpit, is required before any
   send-capable lane is exposed to Muse.
3. **Proposals go through TORQUE's store** (spec §7 of the brief above), not a folder path. The gateway only calls
   `get(proposal_id, version)` and re-hashes what it gets back. `create`/`revise`/`stage` are the TORQUE seat's calls.

Rule: each step lands with its tests green before the next one starts. Phase 3 (the full mutant pass, the fake Muse client
end to end, the adversarial suite) starts only when every step below is DONE.

| # | Step | Status |
|---|---|---|
| 1 | Fix 3, approval core: the spent step file holds `id:sha256`; claim refuses a step bound to other bytes; `decide_by_prefix` refuses surface `muse` outright | DONE 11-06: 87/87 `test_approvals`, mutants M43, M43b, M43c, M43d, M51 killed |
| 2 | Gateway: total per-connection deadline (reaper, `CONN_DEADLINE_S = 30`) on top of the per-op timeout | DONE: trickler cut under 4 s at a 1.5 s test deadline; normal requests untouched |
| 3 | `send_to_jarvis` v3: fixed fields (kind, lane, to, about, tone, client_ref, offer), sanitizer (NFKC, controls, zero-width/bidi, fence forgery), queue in the state dir, a cap of 50 open items | DONE |
| 4 | `task_status` with a read-only seat probe (fleet.py's `open_sessions` rule, re-implemented in-file so the audited surface stays one file; cached 30 s), never opening a seat | DONE |
| 5 | Seat CLI `server.py queue ...`: list / claim (rules + nonce-fenced FIELDS + fenced, datamarked TEXT) / submit-email / submit-proposal / release / staged / done / fail, each `--as <SEAT>` | DONE |
| 6 | `list_pending`, `get_draft` (re-hash on every read; shows only the up-to-3 names Kenneth named in `to`/`about` and the recipient address; other clients' names, emails and phones redacted; a credential blocks) | DONE |
| 7 | `decide`: step-up via command-channel `stepup.py` (same spent-step counter as Teams/cockpit), step file `draft:<sha256>` single use, decision marker MAC'd under the gateway key (`approval.key`), approve = stage request; `release`/`staged` re-verify marker, MAC, step binding and bytes | DONE |
| 8 | Proposal-store adapter (`MUSE_MCP_PROPOSAL_STORE`, a `.py` inside `os/auctus/`, `get` only, text re-hashed by the gateway) | DONE; inert until TORQUE builds the store |
| - | `get_brief` (v2 table) | DEFERRED: not on the round trip Kenneth defined as done; needs the A5 brief as a file. Named here so it isn't lost. |

**Phase 2 deliverable: on disk 2026-11-06.** Gateway suite 71/71 (`py -3 -I os/forge/muse-mcp/test_server.py`), command-channel
`test_approvals` 87/87 plus the full suite as the mutant baseline. `server.py check` runs clean (3,089 identity terms; token
missing; no store; no seed, so serve and approve both refuse, as they should today).

## What Phase 2 settled that the next phases, or other seats, need to know
- **Who drains.** An open seat runs `py -3 -I os/forge/muse-mcp/server.py queue list --as <SEAT>` on open, then claim -> draft ->
  submit. TORQUE (auctus) and OUTCRY (career) need that line in their open ritual. JARVIS drains `kernel`/`personal`. Those are
  their files, not ANVIL's: briefs go out after Phase 3.
- **Who stages.** The gateway is a Python process and can't call Gmail. After an approval, the owning seat runs `queue release`
  (prints the exact verified fields), creates the Gmail draft with the connector's `create_draft` (no send verb exists on it), then
  `queue staged <hash16> --gmail-draft-id <id>`. For a proposal, it passes release's (proposal_id, version, sha256) to TORQUE's
  `store.stage()`.
- **The step-up seed.** `serve` needs `JARVIS_TEAMS_TOTP_SEED` in its environment or every approve fails closed. That ties go-live
  to the command channel's open items (NEW-1 verify-only key; the seed move to DPAPI). A Phase 4 step for Kenneth and ultron.
- **The core never sees Muse.** `decide_by_prefix(surface="muse")` refuses, and `muse` is not in the core's SURFACES.
- **The interface TORQUE builds to:** `get(proposal_id, version) -> {"text": str, "sha256": sha256(text.encode("utf-8"))}`. Its
  module is loaded by path under `-I` (no sibling imports unless it adds its own dir to `sys.path`). A store that returns a
  sha256 it didn't compute over exactly those bytes is refused.

Where state lives: `%LOCALAPPDATA%\jarvis\muse-mcp\` (tasks/, drafts/, steps/, decisions.jsonl, approval.key). Never the repo:
the auto-commit hook would push Class A text to GitHub.
