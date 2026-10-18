# Routed by TORQUE: the outbound-engine email-evidence bug (2026-10-17)

**Who found it:** dyno (the COO seat of the Auctus C-Suite Kenneth launched 10-17), in `os/auctus/csuite/2026-10-17-coo.md` §10.

**The bug:** `outbound-engine.mjs::evidenceFromDeal`, the engine behind the cockpit Outbound panel's "Run Dyno" button, passes ANY non-empty email field as email evidence. That includes `firstname.lastname@` pattern templates and status words; deals.json is known to carry status words in the email field. This is how the 10-15 snapshot routed cruise 357 / paddock 51, against dyno's verified 78 / 1 today.

**Why it matters:** email auto-send is ratified (09-28) and blocked only on CAN-SPAM, DMARC and profile sign-in. Once those clear, one button press could route unverified, guessed addresses into the send gate. The hard rule is "unverified routes nowhere".

**What ANVIL should do (the file is forge's under `jarvis-ui`):**
1. Email evidence must require proof, using the same standard as dyno's verifier:
   - a shape check;
   - one of: a bosch sidecar entry marked `verified`, a first-hand bmw note, or the exact address seen on the firm's own site;
   - a live MX record.
2. Reject pattern templates (`first.last@`, `{first}@`), status words and role inboxes where dyno does.
3. Add a test proving `firstname.lastname@x.com` and `"bounced"` do NOT count as evidence.

Until then, Kenneth should not press "Run Dyno" in the Outbound panel. dyno's deterministic scripts (`areas/auctus/dyno/route_2026-10-17.py`) are the source of truth this week.
