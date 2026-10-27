# Resend: turning on email sign-in for www.alt-ego.org (paste list, 2026-10-26)

**Status: HOLD until ultron clears it** (gate brief: `os/altego/routed/2026-10-26-resend-email-signin-gate.md`). Setting `RESEND_API_KEY` is the switch that turns email sign-in on in production. Nothing else in the code has to change.

Facts checked tonight (10-26, 23:3x ET):
- Live `GET https://www.alt-ego.org/api/auth/config` returns `{"mode":"neon","google":true,"email":false,"ready":true}`. Email is off.
- The server reads exactly two variables: `RESEND_API_KEY` (on/off) and `AUTH_MAIL_FROM` (sender). See `server/routes/_mail.js`.
- **alt-ego.org already receives mail through Cloudflare Email Routing.** The root has MX `route1/2/3.mx.cloudflare.net` and SPF `v=spf1 include:_spf.mx.cloudflare.net ~all`. Don't touch either one. That's why we send from a subdomain, `mail.alt-ego.org`: Resend's records all land under it and can't collide with the root. Resend also recommends a subdomain so sending reputation stays separate.
- No `_dmarc.alt-ego.org` record exists yet.

The order differs from the first draft: **verify the domain first, then set the key.** If the key goes on before the domain is verified, the email form appears, Resend rejects every send with a 403, and users get "check your inbox" with nothing ever arriving. The server hides send failures on purpose.

---

## Step 1: Resend + Cloudflare DNS (about 10 min, then wait for verification)

1. resend.com → **Domains → Add Domain** → type `mail.alt-ego.org` (not the root). Pick any region.
2. Resend's **Records** tab shows 3 records. The DKIM value is unique to your account, so copy each value from Resend. Don't type them. In Cloudflare (dash.cloudflare.com → alt-ego.org → DNS → Records → Add record), the **Name** field is relative to alt-ego.org, so enter it as shown here:

| Type | Name (in Cloudflare) | Value | Priority | Proxy |
|---|---|---|---|---|
| TXT | `resend._domainkey.mail` | `p=MIGf...` (copy from Resend) | n/a | n/a |
| MX | `send.mail` | `feedback-smtp.<region>.amazonses.com` (copy from Resend) | `10` (as Resend shows) | n/a |
| TXT | `send.mail` | `v=spf1 include:amazonses.com ~all` (copy from Resend) | n/a | n/a |

   If Resend shows any record as a **CNAME**, set it to **DNS only** (grey cloud). Proxying blocks verification.
   If Resend's names already end in `.alt-ego.org`, Cloudflare strips that part when you paste. Either form is fine, but **don't** end up with `send.mail.alt-ego.org.alt-ego.org`.

3. Add one more record (not from Resend). It's optional but helps Gmail/Yahoo inbox placement:

| Type | Name | Value |
|---|---|---|
| TXT | `_dmarc` | `v=DMARC1; p=none;` |

   `p=none` only monitors and blocks nothing, and it doesn't affect Cloudflare Email Routing on the root.

4. Back in Resend, click **Verify DNS Records**. It's usually green within 15 minutes; worst case up to 72 h, then use "Restart verification". **Don't start Step 2 until the domain says Verified.**
5. In the domain's **Configuration**, confirm **Click Tracking is OFF** (open tracking off too). This matters: a tracking redirect rewrites the sign-in link and can pre-open it, which burns the one-time token before the person taps it (comment in `_mail.js`).
6. **API Keys → Create API Key**: name `altego-render-signin`, permission **Sending access**, domain **mail.alt-ego.org** only (not full access). Copy it once. Don't paste it into chat. All three chat-exposed secrets had to be rotated on 10-04.

## Step 2: Render env (about 3 min + a redeploy)

dashboard.render.com → `altego-backend` → **Environment** → Add:

| Key | Value |
|---|---|
| `RESEND_API_KEY` | the key from Step 1.6 |
| `AUTH_MAIL_FROM` | `Alt. Ego <signin@mail.alt-ego.org>` |

Then **Save, rebuild, and deploy**. Leave `FEEDBACK_RESEND_KEY` alone. Feedback mail has its own switch on purpose, and this list doesn't turn it on.

## Step 3: Verify (about 5 min)

1. `https://www.alt-ego.org/api/auth/config` must now say `"email":true`. If it still says `false`, the deploy hasn't finished or the key wasn't saved.
2. In a **normal browser** (not Instagram's built-in one), go to www.alt-ego.org → sign in → **Send magic link** to an address that is **not** the Resend account's own email (your SHU address works). Mail reaching any other inbox proves the domain is verified and the sandbox is off.
3. In that email, long-press or hover the button: the link must start `https://www.alt-ego.org/auth/callback?token=`. Anything else (a resend/click-tracking domain) means click tracking is on, so go back to Step 1.5.
4. Tap it → "Sign in as ...?" → confirm → you're in. In Gmail → ⋮ → **Show original**, look for `DKIM: PASS` and `SPF: PASS`.
5. If nothing arrives within 2 min: Resend dashboard → **Emails/Logs** shows the attempt and why it failed. The app will never tell you.

**Rollback:** delete `RESEND_API_KEY` on Render and redeploy. Config goes back to `email:false` and Google stays the only sign-in.

---

## What this does NOT fix yet (read before expecting IG saves)

Turning on email sign-in **doesn't let an Instagram in-app guest save their result.** The guest's answers and the save-intent marker live in the IG tab's sessionStorage. The app's own comment at `_markSaveIntent` says "only helps if the link is opened in THIS tab". A magic link tapped in Gmail or Mail opens in Safari or Chrome, which is a different browser with no guest data. That person gets a real account, but it's an empty one, and the IG tab keeps an unclaimed result.

What it does fix: anyone in a normal browser can sign in without Google, and a person can come back on a second device.

The fix for IG saves is a **6-digit code in the same email, typed back into the tab that asked for it** (the same tab keeps the guest data and the intent marker).

**UPDATE 2026-10-27: BUILT** = Alt.-Ego- `feat/email-code-2026-10-27` @ 97fa102 (local, unpushed; it fast-forwards the live tip). It was tested end to end on Chromium and WebKit: an Instagram guest types the code and their result lands in their new account. It's in the same ultron gate brief. **Order once ultron clears both:**
1. Push 97fa102 to beta/friends-2026-10-05. It touches server/, so Render auto-deploys.
2. Do Steps 1-3 above.

If the key goes on first, IG users who use email still lose their answers.

Push command (Kenneth's):
`git -C C:/Users/lionelke/Downloads/altego-wt/otp push origin feat/email-code-2026-10-27:beta/friends-2026-10-05`

Extra check after Step 3: on your phone, open www.alt-ego.org from an Instagram DM link (in-app browser) → take the test → "Enter Your Worlds" → email → type the code from the email → you land in your worlds with your result.
