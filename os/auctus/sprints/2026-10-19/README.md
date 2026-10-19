# Outbound sprint, Mon 10-19 (real estate + high finance)

Routed by JARVIS at about 07:40 ET (`inbox/routed/2026-10-19-torque-outbound-sprint.md`). TORQUE worked it from 08:02 to about 08:25. The call list was on disk at 08:07 (real estate only) and final at 08:19, with finance added.

| File | What it is |
|---|---|
| `call-list.csv` | **30 leads to dial from 09:00 ET**, ranked: 18 high finance and 12 real estate. Every phone is verified (see below). |
| `call-scripts.md` | Two scripts, real estate and high finance. Each has the gatekeeper line, the open, 3 discovery questions, the ask with named Fri/Sat slots, and the top 3 objections. Plus a voicemail and the $2,499 Diagnostic close. |
| `outbox.json` | **20 cold emails from kenneth@auctussystemsops.com, 6 finance and 14 real estate. 20/20 pass `human_voice.py` as one batch.** Staged, not sent. |
| `reels.md` | 4 founder-on-camera reel scripts, 2 brokerage and 2 boutique IB/PE, 65-81 words each. Slop 0.0, no stats, no client claims (by aston). |
| `build_call_list.py`, `build_emails.py` | Deterministic rebuilds. `build_emails.py` aborts if any recipient isn't in the send gate's verified set. |
| `verify/` | dyno's 10-19 phone checks on 24 finance leads, with the source URL for each one. |

## The call list: what "verified" means here

- **Real estate (12).** `channels.phone_verified = true` in deals.json, which is dyno's earlier check, or bosch sidecar `verified`. Dropped: Hudson Digs (its deals.json number conflicts with the dyno-verified one), 3 rows with no full DM name, and one duplicate DM.
- **High finance (18).** No finance lead in the pipeline had a dyno-verified phone this morning. dyno re-checked 24 of them today against the firm's own site, SEC ADV, FINRA BrokerCheck or NCUA, and confirmed every contact in role. TORQUE spot-checked 4 by hand (MidCap, CSG, OceanSound, Blue Wolf) and all 4 matched. **2 are direct lines (MidCap, CSG). The other 16 are firm main lines**, so ask for the DM by name and use the gatekeeper script. Dropped: LMC (couldn't verify) and 5 firms that verified but aren't high finance (Alma Bank, MCU, Botwinick, RRBB, Smolin Lupin).
- **Clarion:** Haas's own bio lists a direct line, (212) 821-0174 (dyno's read, not spot-checked). Try it if the main line stalls. Siebert Williams Shank: Suzanne Shank is CEO, and she gave up the President title in Sept 2025.
- The first 9 rows are the warm ones: asked for a call back, or a hand-off that never closed. The rest alternate finance and RE by rank.
- 15 S&T and hedge-fund leads stay held for OUTCRY and aren't on this list.
- TCPA: all 30 numbers have Tri-State area codes (ET), and all are business lines, so 09:00 ET is inside the calling hours.

## Overrides noted

- **Call days.** Memory says Auctus calls are Fri and Sat only, and Mon-Thu is marketing. Kenneth asked for dials today at 09:00, so his instruction wins. The *booked* calls still land Fri 10-23 and Sat 10-24, which is what every script and email asks for.
- **Real estate.** On 10-17 RE was taken off the standing priority. Today's instruction targets it, and today wins.
- **The ask.** The brief asked for "the diagnostic ask ($2,499) with a named day and time." The ratified funnel (10-07) makes the free 20-minute call the front door, with the Diagnostic sold on that call, so the scripts ask for the free call. The $2,499 close is in section 4 of the scripts for a DM who wants to skip ahead. First-three offer: $1,250.

## Email: what stands between these 20 and sending

1. **`physical_address` in `bin/outbound/gate.config.json` is null.** The gate refuses every message until Kenneth sets a postal address (CAN-SPAM; a PO box is fine). TORQUE didn't set it and won't.
2. **`daily_cap` is 10** (Kenneth's warm-up cap from 10-15). 20 emails means 10 today and 10 tomorrow, or Kenneth raises the cap.
3. **Still open from 10-17:** DMARC for auctussystemsops.com, and the `kenneth-auctus` sending profile signed in (`python run.py --login kenneth-auctus`).
4. **Then:** `python bin/outbound/auctus_autosend.py run --outbox os/auctus/sprints/2026-10-19/outbox.json` as a dry run, then `--live` on Kenneth's call, at least 4 minutes apart, stopping on any bounce.

**Run THIS outbox, not the 10-17 one, for these 6 leads:** MidCap, CSG, AEC, CFO Consulting, Corporate Fuel and HarborView. The runner's already-emailed check drops whichever batch goes second.

**The 10-17 cruise outbox (37 drafts) has a false offer line.** 35 of 37 say Auctus is "paid on results", "our fee follows the hours removed" or similar. That isn't the offer: it's a free call, then a $2,499 Diagnostic, then a scoped build. Today's 20 drop that line. The other 31 should be rewritten before anyone sends them.

**Where the specific lines come from:** each lead's bmw signal in deals.json (with its source), or cruise's 10-17 research for the 6 finance leads. No fact was re-read on its source today. If one is wrong, cut the sentence; the rest of the email still stands.

## Fixed during the sprint (TORQUE-owned bin)

`bin/outbound/send_gate.py` provenance treated run-together placeholders like `firstinitiallastname@...` and `first_last@...` as verified recipients. The `\b` word-boundary regex never matched inside them, so the gate's verified set fell from 241 to 214 once fixed. The new cases are pinned in `test_send_gate_provenance.py`, and all three send-gate test suites are green. None of the 20 emails was affected.

## Status

All four deliverables are on disk. The call list (30 verified phones, 18 finance, 12 RE) and both scripts were final at 08:19 ET, ahead of the 08:50 deadline. The 20 emails are staged and pass the voice gate as one batch. They can't send until Kenneth sets `physical_address` (and clears DMARC, the profile sign-in and the 10/day cap). The 4 reel scripts are ready to record. Nothing was sent, posted or written to deals.json. After the dials, disposition every call in `/dial` with the `gk=` key, or Friday's read is a guess.

## Address verification (JARVIS, 2026-10-19, after the sprint)

Kenneth: "make sure the addresses are verified". Every recipient was re-checked against a live first-party page (firm site / own profile), plus MX (20/20 pass).

- **outbox.json now holds only the 10 VERIFIED** recipients (10/10 human_voice pass, 10/10 in the gate's verified set). That equals today's daily_cap of 10. The original 20 are in outbox.all-20.json.
- **Jill Biggs** was swapped to her published jill.biggs@coldwellbankermoves.com (cbrealty.com isn't published). It's recorded in areas/auctus/enrich/channels.json as verified, with the source.
- **10 held** in held.json with reasons: 1 STALE (natalie@jcityrealty.com, now at Corcoran Sawyer Smith; call-list row 21 flagged), 2 PATTERN-ONLY (pfallon@csgpartners.com, jill's old address), 7 UNVERIFIED, and dk@hvp.com (published, but nothing ties it to 'Dale').
- Evidence: verify/address-check-a.json, verify/address-check-b.json.
- Root cause (dyno's email 'pass' carries no evidence) routed to ANVIL: inbox/routed/2026-10-19-anvil-send-gate-email-evidence.md.
