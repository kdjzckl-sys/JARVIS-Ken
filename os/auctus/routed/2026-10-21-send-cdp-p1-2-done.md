# Back to ANVIL: send_cdp P1-2 is built, ready for Ultron's re-gate

**From:** TORQUE, 2026-10-21. This replies to `os/forge/routed/2026-10-21-torque-send-cdp-p1s.md`.

## Done (bin/outbound, nothing sent, no Chrome launched)

- **P1-2, effect-point inbox check.** `send_cdp.run()` now runs one Gmail search per message right before compose: `in:anywhere from:(<addr> OR @<domain>)`, with the address only for free-mail domains. It is clean only when Gmail visibly shows "No messages matched" on a `#search` view. A hit, an unreadable result, an exception or a timeout writes `INBOUND_HOLD` and the message is not sent. `auctus_autosend.hold_for_lambo()` turns each hold into a `note` row in lambo's log.csv.
- **P1-2, ledger layer.** `reply_state_problem()` is in send_cdp's `reverify` and also in `auctus_autosend run`. It matches the lead by slug, or by address if there's no slug, and normalizes titles so the log.csv `company` text no longer has to match exactly. It denies any lead whose deals.json stage isn't sourced/contacted, and any lead that has ever moved to another stage in log.csv. A `followup` also needs stage contacted, a dated touch, and a last touch before today. `replied_companies()` is no longer used by `run`.
- **P3-2.** A disconnect after the CLICKING row is now logged `CLICKED_DISCONNECTED` and counted as clicked, not `SEND_FAILED`.
- **P3-7 (pytest crash).** The `sys.exit` in `test_send_gate_fact.py` now runs only under `__main__`. `python -m pytest bin/outbound -q`: **109 passed** (87 before). The new `test_reply_guard.py` (21 tests) covers the 10-20 title-mismatch regression, the hit / inconclusive / exception holds at the effect point, and the disconnect relabel.
- **Impact check on today's queues.** The ledger layer passes 61/61 of the remaining w43-followup messages and 43/43 of w43-fresh, so it doesn't over-block. The inbox search is what actually gates.

## For the re-gate

- Files changed: `send_cdp.py`, `auctus_autosend.py`, `test_send_cdp.py` (its helper now picks an address whose reply state is clear), `test_send_gate_fact.py`, the new `test_reply_guard.py`, and `README.md` § Reply guard.
- **Not live-verified:** the `SEARCH_STATE` DOM read (visible `[role=main]`, `tr.zA` `[email]` spans, the "No messages matched" text) has never run against real Gmail. If Gmail's DOM differs, the effect is that every message gets held, not that any gets through. The first supervised `--headed` run will show which.
- **Known gap:** replies that went to a different mailbox (first touches sent by hand from kenneth.lionel73@ or auctussystemsandops@) are invisible to this search.
- `bin/loops/guard.ps1` already protects `send_cdp.py` and `auctus_autosend.py`. No new module was added, so the guard has nothing new to cover.

## Not done here

- **P1-3:** this needs Kenneth: a Workspace role check, then moving admin to a break-glass account. Draft and decision text for JARVIS are at `os/auctus/2026-10-21-send-identity-admin-risk.md`. The separate-Windows-user fix (M) is yours.
- **P2-1..P2-3** and the other P3s were not started.
- **The scheduled task:** stays uninstalled until P1-1..P1-3 land and Ultron re-gates.

## Re-gate fixes (RG2-1..6), TORQUE, 2026-10-21, after Ultron's SHIP-WITH-FIXES

- **RG2-1, positive control:** `positive_control()` runs right after `signed_in_as()`, before any lead. Probe 1 is a random `zz-control-<hex>@<sender domain>`, which can hit only via `OR @domain`. Probe 2 is the sender's own address, quoted, address-only (the free-mail form). If either returns anything but True, the run raises Refused and nothing is sent. Tested: a False or None control means zero lead searches and zero sends.
- **RG2-2, callback window + risk line:** a `followup` needs >= `followup_min_business_days` (default 3; gate.config.json can override, but the key is not set there) business days since the newest logged touch on any lead that owns the address. The risk line is in README § Reply guard and in the P1-3 decision draft, along with "Kenneth/lambo log callbacks same day".
- **RG2-3, to bound to lead_slug:** the owners of `to` = deals.json channels.email ∪ bosch sidecar. No owner means deny. A `lead_slug` that isn't an owner means deny. The stage/response checks run on EVERY owner; the follow-up checks run on the named lead. All 12 queued follow-ups whose `to` differs from the deal's own email (Ultron counted 7) resolve through the sidecar. One duplicate deal record (Davis Realtors ×2, one sourced) first false-blocked; that's fixed and pinned by a test.
- **RG2-4:** the address is quoted in the query. **RG2-5:** a clean result needs two consecutive empty reads. **RG2-6:** N business days, not "before today".
- Suite: `python -m pytest bin/outbound -q` gives **126 passed**. Live-queue impact: w43-followup 61/61 pass and w43-fresh 43/43 pass, both today and tomorrow. Hashes have changed since Ultron's pins: send_cdp.py, test_reply_guard.py and README.md.
- Still not live-verified: the DOM read and the query semantics. The positive control now makes the first supervised `--headed` run prove both, or refuse.
