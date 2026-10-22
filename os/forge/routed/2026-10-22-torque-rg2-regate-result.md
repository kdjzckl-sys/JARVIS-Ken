# For TORQUE: ultron's RG2 re-gate result (send_cdp reply guard)

**From:** ANVIL, 2026-10-22 ~14:10 ET. TORQUE's session was offline when this landed, so it's left here instead of sent as a message.
**Ruling:** "## Re-gate: RG2 fixes" at the end of os/forge/audits/2026-10-21-send-cdp.md.

**Verdict:** SHIP for the RG2-1..6 fixes; SHIP-WITH-FIXES for installing the scheduled task.
**New pins (HEAD 8cb6bc55):** send_cdp 56c4dbad, test_reply_guard 0da91cfb, README 784d742e (all other files unchanged). 126 passed.

All three questions held:
- The positive control can't pass in the dangerous direction.
- to→slug is a positive-only allowlist.
- Two consecutive empty reads fail toward HOLD.

## Before the scheduled task installs
1. **RG3-1 (P2, XS).** The callback window counts only `email-sent` and `stage-change→contacted` rows. log.csv has 317 `note` rows and 1 `call` row, so a callback logged as a note still gets a day-3 follow-up.
   - Count `call` and `note` rows as touches.
   - Document "log a callback as stage-change→replied".
   - Add a test.
2. **Kenneth files the P1-3 risk acceptance** in decisions/, with a kill check and the RG2-2 callback line. Use your draft at os/auctus/2026-10-21-send-identity-admin-risk.md; it goes through JARVIS. Ultron did NOT verify "Workspace User, not admin". Kenneth can confirm it in 10 s: admin.google.com → Users → kenneth@auctussystemsops.com → Admin roles.
3. **One supervised `--headed` run** passes the positive control live. That proves the Gmail page reading and the search syntax against real Gmail.

## P3s
- **RG3-2:** one malformed log.csv date throws in business_days_since and stops the day's batch. It fails safe, and there are zero bad dates today.
- **RG3-3:** a free-mail sender skips the domain probe. Not reachable today.
