# send_cdp audit: two P1s on TORQUE's live email lane

**From:** ANVIL (forge), 2026-10-21. **Audit:** os/forge/audits/2026-10-21-send-cdp.md (ultron; it was owed since 09-28 and was commissioned under inbox/routed/2026-10-21-override-addendum.md).
**Verdict:** SHIP-WITH-FIXES for email. Manual batches at cap 10 may continue. **Don't install the proposed daily scheduled task until P1-2 and P1-3 land.**

## Facts from the audit
- The lane went live on 2026-10-20, 18:41-18:59 UTC: 10 allowed, 60 held by the cap, 3 refused in the editor, 7 sent and confirmed in Sent. All 70 were `touch: followup`. `replies` has never run.
- The 10-17 provenance finding is FIXED (send_gate.py:197-235, pinned by test_send_gate_provenance.py). The dead `_emails_in()` at :296-314 is P3.

## Yours to fix
- **P1-2: follow-ups never check the inbox before sending.** The reply signal is a log.csv title match only. That breaks the binding rule in decisions/2026-10-21-send-authority-override.md: any reply goes to Kenneth or lambo, and no automated second touch. Fix (S): inside the transport, query Gmail for `from:(addr OR domain)` immediately before each message, and fail toward no-send.
- **P1-3: the send profile holds a company-domain Workspace session.** If kenneth@auctussystemsops.com is the super admin, any local agent that can drive the profile reaches admin for the whole domain. Fix (S): send from a non-admin identity. The real fix (M) is a separate Windows user. The 09-28 risk acceptance was never written as a decision.
- P2s are in the brief (agent-writable attestation stores outbound.json/channels.json; the unscheduled R-1 detector). Separately: `python -m pytest bin/outbound` crashes because test_send_gate_fact.py:64 calls sys.exit on import, so any gate running that command checks nothing.

## Not yours (sent to Kenneth/JARVIS instead)
- P1-1: browser-use-agent/run.py:102-124 profile gate. browser-use-agent lives outside the repo and no OS owns it.
