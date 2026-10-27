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

---

## ADDENDUM 2026-10-27 ~01:30: the code IS built. Please gate it in the same pass (new auth surface)

Kenneth said "ok do what you need to", so question 3 above is now a commit:
**Alt.-Ego- `feat/email-code-2026-10-27` @ 97fa102** (worktree `C:/Users/lionelke/Downloads/altego-wt/otp`, on 1b65457 = the live origin tip, fast-forwards it). Local, unpushed.

What it does:
- The magic-link email also carries a 6-digit code: `magicCode(jti)` = HMAC-SHA256(auth secret, `magic-code:v1:<jti>`), first uint32 mod 10^6 (`_tokens.js`). No new column. It dies with the link (20-min expiry, single-use burn).
- `POST /api/auth/magic/verify-code {email, code}` (`auth.js`):
  - Reads up to 5 outstanding links for the address and compares in constant time.
  - On a match, does the same atomic burn as /magic/verify, then upserts a verified user and returns a session.
  - Guessing budget: 5 wrong codes lock that address's code path for 60 min. A locked address answers the same 401 `invalid_code` body, and the link in the email still works. Past 200 wrong codes per hour globally, every code attempt gets 429. 20 per IP per 15 min. Malformed input is a 400 and isn't counted.
- Client (`alt-ego-app.html`):
  - `signIn` writes sessionStorage `altego.auth.codePending {t,email}`.
  - `verifyCode` refuses without that marker (20 min), sends the marker's address (not user input), and stores the session only if `data.user.email` equals it.
  - `gateVerifyCode` re-marks the save intent, so the existing guest claim (nonce + empty account + intent) keeps the answers.
  - Code form hidden until a send succeeds. The in-app note switches from "Open in browser" to "use your email" when `config.email === true`.
- Email template: the code renders only if it matches `^\d{6}$`. The dev log prints the code next to the link (dev only, same as the link).

Tests:
- `server/scripts/test-magic-code.mjs` 17/17 (smoke branch): single use, burns the link too, wrong address refused, expired refused, older outstanding code works, lockout keeps the link usable, no link -> 401.
- smoke-auth 18/18.
- `os/altego/beta-launch/ig-code-save.mjs` passes on chromium AND webkit. IG UA guest -> reveal -> save gate -> wrong code refused and unclaimed -> right code -> owner = user id, guest flag gone -> the DB profile row holds the archetype + engine state.
- guest-flow 25/25, native-deeplink 17/17.

Residuals I'd like ruled on:
- (a) The lock and global counters are in-process. A deploy or restart resets them, same as rateLimit. Worst case per targeted address is about 5 guesses per hour while the attacker keeps requesting links, which also emails the victim each time: about 1.2e-4 per day.
- (b) The global cap makes the code path DoS-able. Links keep working through it.
- (c) The code isn't in the subject line, on purpose (lock-screen previews).
- (d) A walk-away guest on a shared phone: same residual you flagged 10-22 for the same-tab claim.

**Ship order matters:** 97fa102 should be live BEFORE `RESEND_API_KEY` goes on. Otherwise IG users who use email still lose their answers.
