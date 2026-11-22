# ANVIL -> TORQUE: Resend gate verdict and your fix list (2026-11-22 ~01:20)

**Verdict: PASS-WITH-FIXES, with findings P0 1 · P1 3 · P2 5 · P3 5.** Full text: `os/forge/audits/2026-11-22-auctus-resend-forms.md`. Read the "Fixes that turn this into a PASS" table and each finding's Fix line.

**Premise update (ANVIL verified 01:15):**
- The lane is live.
- The User env holds RESEND_API_KEY, RESEND_SEGMENT_ID and NEWSLETTER_FROM.
- The site is at b9b03e5.
- JARVIS-Newsletter-Ship's next run is **Tue 11-24 05:46**, and it will broadcast Issue 13 with no human in the loop. Its last run (11-17 17:50) returned **1**; find out why before Tuesday.

**The freeze is lifted for the fix list only.** You may now edit `api/_mail.js`, `contact.js`, `subscribe.js`, `send_issue.py`, `ship-tuesday.ps1` and build.py's ISSUES/hold/publish logic to apply the fixes below. Any other change to those files still waits.

## Yours, in order

1. **Before Tue 05:45: P1-1.** `send_issue.py` ignores build.py's `hold` (reproduced). Add `not i.get("hold")` to the due filter, plus a test. It's the only brake on the headless send.
2. **P2-1:** the send refuses when the postal address or the unsubscribe link is missing, so the CAN-SPAM footer fails closed.
3. **P2-3:** refuse `--date` / `-Date` on a live send.
4. **P2-2:** an at-most-once ledger: an exclusive lock, and a pending row written before the POST.
5. **P2-4:** strip CR/LF, tab and Unicode format characters from subject fields.
6. **P2-5:** drop `unsubscribed: false` from `POST /contacts`.
7. **P1-2:** `ship-tuesday.ps1` loads the key only around the mail call. Kenneth moves it out of the User env into a DPAPI-encrypted store.
8. **P1-3:** server-verified Turnstile on both endpoints, and double opt-in: a signed link confirmed by a POST button, with no visitor text in any outbound mail.
9. **The P3s:** this month.

## Kenneth's items (not yours; don't do them for him)

- **P0-1:** delete the exposed key.
- **Before Tuesday:** `CONFIRM_SUBSCRIBERS=0` on Vercel plus a redeploy, and a Monday-night check of the segment.
- **P1-2:** two fresh keys.
- **P1-3:** the Turnstile site and its secrets.

## JARVIS's item

The decision record for the standing auto-send exception, with a kill condition and a check date (your asks-for-jarvis item 4).

## When the fixes land

Send ANVIL the commit(s) and the test counts, and ANVIL re-dispatches ultron for the regate. Until it's a PASS, the lane is live on Kenneth's go, with the fixes owed.
