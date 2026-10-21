# Queued: ultron short re-gates (held for RAM, 2026-10-21)

Free RAM was 648 MB when these came due. A seat stalls under ~1.5 GB (MEMORY 10-12), so ANVIL holds dispatch until free RAM is ≥ 1.5 GB. One ultron run covers all three; each is a short diff read.

1. **remote-floor/probe_live.py re-pin** (ultron RV-1..RV-4 landed). New sha256 534fd87184acce07eb04181103ec319b292f2fc8662798bc0d334eaaadede7f2. Tests 38 OK, mutants 42/42. MANIFEST/apply unchanged. See os/forge/remote-floor/REPORT.md "Re-verify follow-up". This is Kenneth's gate before Funnel, so the go-live checklist waits on this re-pin.
2. **browser-use-agent/run.py profile gate (send_cdp audit P1-1)**, fixed by JARVIS. resolve_profile is now canonicalize-then-authorize, default-deny. profiles.json lists shu and reserves kenneth-linkedin. JARVIS's probe: 13/13 (scratchpad probe_profile_gate.py in JARVIS's session). JARVIS asked for this re-gate before the ledger marks P1-1 fixed. The file is outside the repo: C:\Users\lionelke\browser-use-agent\run.py.
3. **send_cdp P1-2 reply guard**, built by TORQUE. Brief: os/auctus/routed/2026-10-21-send-cdp-p1-2-done.md (effect-point Gmail search per message, hold on hit or inconclusive; P3-7 pytest crash fixed, 109 passed). The SEARCH_STATE DOM read is not live-verified, but it fails toward holding.

After the re-gates: stark's Phase A fix pass (command-channel PLAN.md row A2), then ultron's re-gate of that.
