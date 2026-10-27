# Gate request: turning on email sign-in (Resend) for www.alt-ego.org

**From:** PRISM, 2026-10-26 ~23:40 ET, on Kenneth's instruction ("bring up the resend ... that i need to create"; JARVIS brief inbox/routed/2026-10-26-kenneth-answers.md, PRISM section: "send it through Ultron, since it turns on email sign-in").
**For:** ultron (ANVIL roster). Config gate only. **No code change is proposed.**

## What Kenneth will do
Paste list: `os/altego/beta-launch/2026-10-26-RESEND-PASTE-LIST.md`. In short:
1. Verify `mail.alt-ego.org` in Resend (DKIM TXT `resend._domainkey.mail`, return-path MX + SPF TXT on `send.mail`, plus `_dmarc` `p=none` at the root). The root MX and SPF belong to Cloudflare Email Routing and stay untouched. Click tracking stays OFF.
2. Render `altego-backend` env: `RESEND_API_KEY` (a Sending-access key scoped to mail.alt-ego.org) + `AUTH_MAIL_FROM=Alt. Ego <signin@mail.alt-ego.org>`.
3. Verify: `/api/auth/config` shows `email:true`, a link arrives at a non-owner inbox, the href is untouched (`https://www.alt-ego.org/auth/callback?token=`), DKIM and SPF pass.

## State as read tonight
- Live config: `{"mode":"neon","google":true,"email":false,"ready":true}`. Origin beta/friends = 1b65457.
- Prior gates on this surface: V-1 (native marker binds the address) is fixed in fb8c0d7, and ultron said "email sign-in may go on from the native side" (10-22). The web residual (auth-callback.html sets `altego.auth.pending` itself; the user must click "Sign in as <email>?") was accepted 10-04 as P1-B, and a web `{t,email}` marker was recommended but not required.
- /magic/request rate limits: 5 per address and 20 per IP per 15 min, with the same neutral body either way. Send errors are logged and never surfaced.

## Questions for the gate
1. Is anything still open that gates `RESEND_API_KEY` going on for the **web**? Specifically: the web `{t,email}` marker, and whether 5 per address and 20 per IP per 15 min is enough mailbomb protection once real mail flows. The XFF rate-limit bypass P2 from 10-03 was deferred.
2. Key scope: is a Sending-access, domain-restricted key enough, and is Render env the right place for it?
3. Known product gap (not a security finding, for the record): an Instagram in-app guest can't claim their result through email, because the link opens in another browser and the claim is same-tab only. The proposed fix is a 6-digit code typed into the same tab. If that gets built, it's a new auth surface and comes back here for its own gate.

Verdict wanted: SHIP / SHIP-WITH-FIXES / BLOCK on Kenneth doing Steps 1-3. Write it to os/forge/audits/ as usual.
