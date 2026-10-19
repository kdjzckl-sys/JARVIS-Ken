# C-Suite power hour: merged plan (Mon 2026-10-19, JARVIS)

Inputs: seat files `cro.md`, `cfo.md`, `cmo.md` and `coo.md`; Advisory `../advisory/2026-10-19-{operator,bear,buyer}.md`. JARVIS checked each claim below before it went into this file.

## What this week honestly looks like

**Bear forecast:** 2 booked (range 0-5), 1 held, 0 closed (range 0-1). It puts a paid Diagnostic at about 20%. The charter's target is 20 booked and 10 closed, and it won't hit either. Seat floors sum to 3, but they overlap: COO's new addresses feed the same email and call lanes the CRO already counts.

**The assumption that zeroes the week:** that Kenneth sends by Wednesday night. The log has 650 drafts and 0 sends. Every forecast above is 0 until something actually goes out.

**Delivery cap:** about 4 kickoff slots are open through 11/7 (cfo.md §Money math). Sell into that grid, not to the charter's 10.

## Kenneth's rulings (10-19, applied by JARVIS)

1. **B.** Cold `outbox.json` takes Monday's slot. Warm sends Tuesday, and the cold queues slide a day (see SEND.md). Zona's warm email is removed, since it gets the cold one Monday.
2. **B: 7 days.** It matches the SOW sheet and lambo's one-pager P (map by day 3, model by day 6, readout on day 7). The close kit (01, 02 §1.2-1.3, 03 grid, 04) and the Payment Link text in cfo.md step 3 are updated. A Friday kickoff reads out on day 8, because there are no Thursday calls.
3. **Yes:** credited against a build started within 30 days. **A $1,250 founding client gets $1,250 of credit**, the fee actually paid (agreement 4.1, offer one-pager).
5. **Agreement and link together** (the Buyer edit). On the call, one email goes out with `Auctus Diagnostic Agreement.pdf` attached and the Payment Link under it. The PDF comes from the new `close-kit/02a-agreement-on-call-DRAFT.txt`: same terms, no per-client fields, and the workflow and kickoff are fixed in the hour-1 email. That also makes 11.4's "payment after receiving the agreement counts as acceptance" true, where before they would have paid with no agreement in hand. The text is now only a nudge pointing at the email. New Kenneth step 5a in cfo.md: export the PDF and make the two Gmail drafts (10 min, Friday critical path, so Stripe is now ~38 min).
4. **Send gatekeeper-given addresses.** All Island is already gate-verified and goes by runner. ATL, Veno and The Agency Rutherford are not in the gate's verified store, so the runner refuses them. They're in `cro-warm-handsend.md` for Kenneth to send by hand. JARVIS did not mark them "verified" to slip them past the gate.

## Decisions as posed (kept for the record)

1. **Today's 10-send slot:** (A) the warm 10 in `cro-warm-outbox.json`, with cold moved back a day; or (B) the cold `outbox.json` as staged. **Recommend A.** Drop the cold Zona row either way.
2. **Diagnostic length:** (A) 5 working days, with the readout on the next Fri/Sat; or (B) 7 days. **Recommend A**, since the close kit is built for it. TORQUE then updates the SOW sheet and one-pager P.
3. **Credit window:** keep "credited against a build started within 30 days"? **Recommend yes**, since the live site already says it. Also decide whether a $1,250 founding client gets $1,250 or $2,499 of credit. The lean is $1,250.
4. **Gatekeeper-given addresses (All Island, ATL, Veno, The Agency Rutherford):** accept them as a named exception to "first-party only", or hold them back? (Bear §2.2.) A gatekeeper handing over an address on a recorded call is real consent to email, but it isn't first-party. JARVIS leans toward accepting, since the person asked for the email.

## Order of work (Operator; 396 min Mon-Thu, of which 205 are estimates)

**Mon:**
1. Rename the Calendly event (2).
2. Set up DMARC and sign in the send profile (10).
3. Make decision 1 (2).
4. Warm calls 1:30-2:45 (45).
5. Dry-run the warm batch, then send it `--live` (5).
6. Hreshko by hand (2).
7. Remaining dials until 4:00, then stop (75).
8. Evening: name and send the 24 network texts (50).
9. Evening: Stripe steps 1-5 (28).

**Tue:**
- Send the cold batch, then run replies (5).
- 9 CRO calls (58).
- Agreement to the attorney (15).
- Portal admin check, void Stanton's $3,000 invoice (5).
- Tell TORQUE 5 or 7 days (2).
- Tell extro who replied (5).

**Wed:** send `queue-tue` (5), then 7 calls (45). Hudson Heritage: send in the morning, call at 1:30.

**Thu:** send `queue-wed` (5), then 3 calls (19).

**Nightly:** check Calendly bookings by eye, because the API token is dead.

**Cut:** CRO rows 29-35 (Tier D). **Defer:** `queue-thu` (2 emails) and COO's 7 new addresses to next week's queue, since every slot Mon-Thu is full. The one exception: use the new address as the follow-up after a Clarion or CSG call.

## Buyer edits worth making before the warm send

- Close sequence: change "I'm sending you the payment link right now" to "I'm sending you the one-page agreement and the payment link together." The buyer won't pay before seeing terms.
- Network texts: don't frame the call as a favor and then charge $1,250 on it. Either the text names that there's a paid next step, or the call doesn't close on the spot for that lane.
- Of the warm emails, only Mission, Wardell and Gallery read as warm, because they quote the owner back. The 7 gatekeeper hand-offs read cold. Expect about 1 reply in 7 from those.

Full line edits: `../advisory/2026-10-19-buyer.md` §4.

## Already fixed by JARVIS today (no action)

- 32/32 staged times are real Calendly slots, the 25 dropped spaces ("12:30or") are restored, and 32/32 pass the voice gate.
- Hoboken CB now goes to `jill.biggs@coldwellbankermoves.com`. JARVIS confirmed the address on her Coldwell Banker profile, appearing 3 times, and corrected the provenance note.
- The false "paid on results" 10-17 outboxes are renamed `*.json.HELD-false-claim`, so no runner path can load them.

## Bear flags that were checked and closed

- `gate.config.json` `physical_address` was set from Kenneth's own message on 10-19, and its provenance line records that. It isn't a breach. Residential is legal; a PO box is safer.
- **Opt-out:** `auctus_autosend.py` appends the CAN-SPAM footer, and `send_gate.py:400` refuses any body without an opt-out line.

## Still open

- **Stripe:** the connector is down, so nobody has confirmed the account can take a live charge. The $1 test is the only proof.
- **Agreement:** it's unreviewed. Using it as drafted on Friday is Kenneth's risk call.
- **Calendly:** bookings can't be read until Kenneth re-authorizes the connector.
