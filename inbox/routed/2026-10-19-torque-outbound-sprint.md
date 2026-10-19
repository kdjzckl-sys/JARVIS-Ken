# Routed to TORQUE: 1-hour outbound sprint (2026-10-19, ~07:40 ET)

**Kenneth said (voice, verbatim):** "send out 10 emails ... under the Kenneth at Octus Systems Ops dot com, you're gonna send 20 high quality emails, and on top of that, you're gonna do more sourcing them so you can get better leads, and I'm gonna start calling them at nine ... you need to have scripts ready for Octus. That means I can record them ... let's target real estate and high finance to start with. Then we'll produce more reels next week on two different other industries."

Read: he said 10 then 20. **Target 20.** "Octus" = Auctus.

## Deliverables (timebox 60 min, in this order)
1. **Call list for 09:00 ET, ready by 08:50.** 20-30 dialable leads in real estate + high finance (boutique IB / PE / wealth / family office / CRE), ranked, each with a name, direct phone and a one-line reason to call. Pull from the existing pipeline first (deals.json, the Pipeline V2 ranked CSV, /dial), then source net-new through bmw → bosch → dyno gates. No unverified lead ships.
2. **Call scripts:** one per vertical (RE, high finance). Opener, gatekeeper line, 3 discovery questions, the diagnostic ask ($2,499) with a named day and time, top 3 objections. Plain, spoken, under 45 seconds to the ask. Ground them in maverick's tape (55% of connects died at the gatekeeper; 0/53 booked).
3. **20 cold emails from kenneth@auctussystemsops.com** to the best email-verified leads in those two verticals. Each is 60-90 words, one specific line about them, one ask with a day named (memory: feedback_cold_outreach_plain_copy). All 20 must pass `bin/outbound/human_voice.py` as one batch.
4. **Reel scripts Kenneth records:** 2 per vertical (RE, high finance). 20-35 s each: hook, problem, one concrete AI-ops example, CTA. Founder-on-camera, no hype words.

Write everything to `os/auctus/sprints/2026-10-19/` with a README (call-list.csv, scripts, emails, reels) and end with a one-paragraph status.

## Constraints (verbatim; do not compress)
- **Sending:** auto-send is ratified (decisions/2026-09-28-auctus-email-auto-send.md), but `bin/outbound/gate.config.json` has `physical_address: null`, so `auctus_autosend.py` REFUSES. Never set `physical_address` yourself and never route around the gate. Stage all 20 send-ready and tell Kenneth that one value is what stands between them and sending. If he sets it, send through the gate, ≥4 min apart, stop on any bounce.
- **Call days:** memory says Auctus calls are Fri+Sat only. Kenneth explicitly asked for calls today at 09:00, so his instruction wins; note the override in the README. Dialer clock is ET-only (TCPA).
- Real estate: an earlier session (10-17) said to drop real estate. Today's instruction is to target it, and today wins.
- No fabrication. A lead without a verified phone isn't on the call list.
- Nothing posts. Reels are scripts only; Kenneth records and posts.
