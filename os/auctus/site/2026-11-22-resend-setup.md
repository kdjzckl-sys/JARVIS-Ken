# Turn on the contact form, newsletter signup and issue emails (Resend), 2026-11-22

**LIVE 2026-11-22 ~00:45 ET.** TORQUE set it up in Kenneth's Chrome on his "do the contact form and etc for me".
- **Domain:** auctussystemsops.com was ALREADY verified in Resend (3 months), so no DNS work was needed.
- **Segment:** "The Bottleneck", id dfd2beeb-88d5-4cc1-87d6-a5aa5ddb420a.
- **Key:** "Auctus Website v2" (Full access).
- **Vercel Production (sensitive):** RESEND_API_KEY, CONTACT_TO=kdjzck.l@gmail.com, RESEND_SEGMENT_ID, MAIL_FROM="Auctus Systems & Ops <hello@auctussystemsops.com>", CONFIRM_SUBSCRIBERS=1. Redeployed as b9b03e5.
- **This laptop's User env:** RESEND_API_KEY, RESEND_SEGMENT_ID, NEWSLETTER_FROM="Kenneth Lionel <kenneth@auctussystemsops.com>".
- **Live test:** /api/contact and /api/subscribe both returned ok, and Resend's log shows all 3 emails Delivered to kdjzck.l@gmail.com. Kenneth is subscriber #1 (test), so he gets issue 13 on Tuesday.
- **OWED by Kenneth:** delete the API key named "Auctus Website (contact + newsletter)" (prefix re_QQPHDLai). TORQUE's DOM check printed its full value into the session transcript; it was never saved or used. The deletion was refused to the agent.
- **Ultron's review** (step 1 below) was skipped on Kenneth's go and is still worth running.

The original plan follows.

**What's built**
- **Site** (commit c0ff56a):
  - `/contact` and `/subscribe` pages;
  - `api/contact.js` (message -> your inbox, reply-to = visitor);
  - `api/subscribe.js` (joins the newsletter segment, notifies you, and confirms to the subscriber once the domain is verified);
  - `api/_mail.js`: an origin check, a honeypot and a per-instance throttle;
  - 16 offline tests, green.
- **JARVIS:** `bin/newsletter/send_issue.py`, called by `ship-tuesday.ps1` after each publish. It emails only an issue dated in the last 3 days, once, to the segment. Dry run: Tue 11-24 would send issue 13.

## Steps (yours, in order)

1. **Ultron review first.** It's a public endpoint holding a mail key, so CLAUDE.md section 6 applies. Brief: `os/auctus/routed/2026-11-22-ultron-resend-forms.md`. Steps 3-6 wait for its PASS.
2. **Resend dashboard:**
   - **API Keys:** create `auctus-site` with Full access. Contacts and broadcasts need more than send-only.
   - **Segments:** create "The Bottleneck" and copy its id.
3. **Vercel (the website project) -> Settings -> Environment Variables**, Production:
   - `RESEND_API_KEY` = the new key;
   - `CONTACT_TO` = the inbox you want messages in;
   - `RESEND_SEGMENT_ID` = the segment id.

   Then redeploy. **The contact form works from here.** Until the domain is verified, Resend delivers only to your own account address, so `CONTACT_TO` must be that address.
4. **Resend -> Domains:** add `auctussystemsops.com` and put its DNS records in Cloudflare. When it shows Verified, add these on Vercel and redeploy:
   - `MAIL_FROM` = `Auctus Systems & Ops <hello@auctussystemsops.com>`;
   - `CONFIRM_SUBSCRIBERS` = `1`.

   Subscribers now get a confirmation email.
5. **This laptop** (for the Tuesday ship), in PowerShell:
   `setx RESEND_API_KEY "<key>"`; `setx RESEND_SEGMENT_ID "<segment id>"`; `setx NEWSLETTER_FROM "Kenneth Lionel <newsletter@auctussystemsops.com>"`
6. **Test:** send yourself a message from /contact; subscribe your own address from /subscribe; then
   `py -3 -I bin/newsletter/send_issue.py --date 2026-11-24 --dry-run`.

## Rules that hold

- Only people who subscribed on the site go in the segment. The 176-address prospect list is NOT a subscriber list and is never imported.
- Every issue email carries an unsubscribe link and the postal address (from `bin/outbound/gate.config.json`).
- This is a standing exception to "nothing auto-sends", for consented newsletter subscribers only. JARVIS should file it as a decision (`os/auctus/2026-11-21-asks-for-jarvis.md`, item 4).
