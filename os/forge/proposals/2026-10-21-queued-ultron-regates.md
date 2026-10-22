# Queued: ultron short re-gates (held for RAM, 2026-10-21)

## QUEUE ORDER, 2026-10-22 ~12:20 ET (after the reboot; nothing in flight; free RAM 160-550 MB)
Dispatch ONE seat at a time, only at ≥1.8 GB free (`python bin/agents/fleet.py`). Each run is narrow, and it writes its ruling before any extras.
1. **P0: ultron gate on the Alt. Ego guest run** (os/altego/routed/2026-10-22-guest-run-gate.md; commit da79cf2 on feat/funnel-friction-2026-10-21, worktree C:/Users/lionelke/Downloads/altego-wt/funnel). It is P0 because the live Google-only gate blocks all Instagram in-app traffic, and Kenneth's first founder reel posts 10-22. Run browser tests ONE AT A TIME. The verdict goes to PRISM. Kenneth deploys.
2. **ultron: Teams TotpGate lock only** (717b5071). It has never written a ruling, and the Teams install waits on it.
3. **VC council seats, one at a time:** andreessen, graham, hoffman, chen, gurley (r1-thiel exists). Then tally with `--council <run>/council.json`, then the verdict.
4. **ultron:** command-channel Phase A fix pass (538f3dc8); TORQUE RG2-1..6; probe_live RV-7 (89e7aaec). Each a separate small run.
5. **FRIDAY:** stark scopes the recap.json seam first (os/auctus/routed/2026-10-21-friday-web-vercel.md).

## Status 2026-10-22 ~14:00 ET
- DONE: (1) guest-run gate (SHIP-WITH-FIXES), then the e34f287 fix-verify (SHIP for web). (2) Teams lock (SHIP; installed by JARVIS, probe_live PASS). (3) VC council (CHANGE 6-0). (4a) Phase A re-gate (SHIP-WITH-FIXES; NEW-1/NEW-2 before Phase B).
- RUNNING: (4b) TORQUE RG2-1..6 re-gate.
- NEXT: **(6) diff-only ultron look at PRISM 15f17b1** (fix/native-guest-guard-2026-10-22, on top of e34f287). N-1: startGuest refuses on Capacitor and #auth-guest-btn is hidden when originIsNative(). N-2: /via takes `c` only from the 12 ids via $4. It ships with the next push. The appUrlOpen #access_token removal stays the native blocker.
- THEN: (5) FRIDAY recap.json scope (stark); Phase A NEW-1..3 (stark).

Free RAM was 648 MB when these came due. A seat stalls under ~1.5 GB (MEMORY 10-12), so ANVIL holds dispatch until free RAM is ≥ 1.5 GB. One ultron run covers all three; each is a short diff read.

1. **remote-floor/probe_live.py re-pin** (ultron RV-1..RV-4 landed). New sha256 534fd87184acce07eb04181103ec319b292f2fc8662798bc0d334eaaadede7f2. Tests 38 OK, mutants 42/42. MANIFEST/apply unchanged. See os/forge/remote-floor/REPORT.md "Re-verify follow-up". This is Kenneth's gate before Funnel, so the go-live checklist waits on this re-pin.
2. **browser-use-agent/run.py profile gate (send_cdp audit P1-1)**, fixed by JARVIS. resolve_profile is now canonicalize-then-authorize, default-deny. profiles.json lists shu and reserves kenneth-linkedin. JARVIS's probe: 13/13 (scratchpad probe_profile_gate.py in JARVIS's session). JARVIS asked for this re-gate before the ledger marks P1-1 fixed. The file is outside the repo: C:\Users\lionelke\browser-use-agent\run.py.
3. **send_cdp P1-2 reply guard**, built by TORQUE. Brief: os/auctus/routed/2026-10-21-send-cdp-p1-2-done.md (effect-point Gmail search per message, hold on hit or inconclusive; P3-7 pytest crash fixed, 109 passed). The SEARCH_STATE DOM read is not live-verified, but it fails toward holding.

After the re-gates: stark's Phase A fix pass (command-channel PLAN.md row A2), then ultron's re-gate of that.

## Round 1 result (2026-10-21): items 1-3 ruled, all no P0/P1. See the audit briefs.

## Round 2 (queued, fires when stark's Phase A finish run ends)
- **Command-channel Phase A fix pass re-gate.** See os/forge/command-channel/REPORT.md "Fix pass" and the brief os/forge/audits/2026-10-21-command-channel-phase-a.md.
- **TORQUE RG2-1..6.** See the "Re-gate fixes" section of os/auctus/routed/2026-10-21-send-cdp-p1-2-done.md: per-batch positive control, a 3-business-day window plus a callback risk line, `to`→slug ownership via deals ∪ bosch sidecar, quoted query, two empty reads, N business days. 126 passed. send_cdp.py, test_reply_guard.py and README.md hashes have changed since ultron's pins.
- **remote-floor RV-7 (P3): LANDED by ANVIL.** _denied_read now requires the path to be the canary (`/.cache/remote-floor-probe/.env`, absolute or relative) AND "denied" in the tool_result. RV-8: CANNOT RUN now exits 3 (INCONCLUSIVE stays 2). probe_live.py **89e7aaec20db8193140939864fd91f286729bc0012606d719e2859b353021f1e**, tests 1b020c984071cc2ebf44b8b5e1d4df9a7b53cdca8b77f00c61200421689de549, 38 OK. Needs a re-pin; until then 534fd871 stays the SHIP pin.
