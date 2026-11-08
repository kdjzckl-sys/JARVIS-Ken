# Keel v1: deploy-ready sheet (ANVIL, updated 2026-11-07 by stark's deploy-prep pass; numbers re-proven by ANVIL 2026-11-07 03:38-05:20; steps 2, 8, 10 and sections 1, 3, 5 updated by stark's 2026-11-07 morning pass)

This sheet authorizes nothing. Nothing deploys and nothing is consented until ultron re-gates the 2026-11-06 deploy-prep pass
(listed under "Not green yet") and Kenneth says deploy. Evidence for every claim is in `BUILDLOG.md`.

## Kenneth's steps (in order; the rest of this file is reference)

1. **Neon project + deploy repo:** DONE (JARVIS, 2026-11-06, approved). Neon `keel` holds all 8 migrations; `kdjzckl-sys/keel-app` exists and is empty.
2. **ultron re-gate:** DONE 2026-11-07, SHIP-WITH-FIXES, 0 P0 / 0 P1 / 1 P2 / 4 P3 (`os/forge/audits/2026-11-07-keel-phone-deploy-gate.md`).
   The P2 and the four P3s are fixed in code by stark's 2026-11-07 morning pass (BUILDLOG).
   **Re-gate of that pass: DONE 2026-11-07, SHIP, 0 P0 / 0 P1 / 0 P2 / 1 P3** (`os/forge/audits/2026-11-07-keel-morning-pass-regate.md`).
   **Step 3 is cleared**, run exactly as written: default target (it must not exist yet), add origin with the printed
   command, `--apply` again. No hand commits inside keel-deploy, and no `--target=` until the new P3-1 is fixed.
3. **Publish the code: DONE** (JARVIS, 2026-11-07, Kenneth approved the push). `kdjzckl-sys/keel-app` main = `1cb399a` (JARVIS `e3af1932`): 186 files, private, secret scan clean, no agent briefs; working copy `C:/Users/lionelke/Downloads/keel-deploy`. For later publishes: in the keel folder, `node scripts/publish-repo.mjs --apply`. Then run `git -C C:/Users/lionelke/Downloads/keel-deploy remote add origin https://github.com/kdjzckl-sys/keel-app.git` once, and run `--apply` again to push.
4. **Make production secrets:** `node scripts/prod-env.mjs --contact=<your email>` writes `%USERPROFILE%\keel-prod.env`. Never put it in a repo or a sync folder.
5. **Neon string:** Neon console > keel > Connect > role `keel_owner`, **Pooled**. Paste it as `DATABASE_URL` after deleting `?sslmode=require&channel_binding=require`.
6. **Google OAuth client:** Web application, External, Testing, 4 scopes (section 4), test users = you plus testers. Put the ID and secret in the env file.
7. **Anthropic key:** a new key for Keel only, with a monthly spend limit set in the console. Put it in `ANTHROPIC_API_KEY`. Set `KEEL_ALLOWED_EMAILS` to your Gmail.
8. **Vercel (Hobby):** import `kdjzckl-sys/keel-app` with Root Directory = repo root. Paste the env file into Production only and
   **mark every variable Sensitive** (Vercel then never shows the value again, to anyone). Deploy. This is the last step that reads
   the file: **delete `keel-prod.env`.** Vercel holds every value now, and the file is a third copy of every production secret.
9. **Domain:** set `KEEL_APP_URL=https://<domain>` in Vercel (Sensitive too), add `https://<domain>/api/auth/google/callback` as the client's only redirect URI, then redeploy.
10. **Schedule:** confirm the schedule in the Vercel dashboard and one logged run. Nothing to install: `vercel.json` declares it
    (`schedules.keel-worker`, `*/15 * * * *`, `GET /api/cron/worker`) and Vercel creates it when the deployment goes live.
    - Project > **Schedules**: `keel-worker` is listed and **Active** on Production. Preview branches start Inactive, by design.
    - Click **Run Schedule** once. Its execution history shows a **200**. A 401 means `CRON_SECRET` is missing from the
      deployment: set it, redeploy. A 503 means the app is missing a key (the body purge still ran).
    - Wait for one scheduled run: it lands within the 15-minute jitter window and also shows 200.
    - Hobby allows 5,000 runs per billing period. `*/15` uses about 2,976 in a 31-day month, and manual runs count too.
    The Cloudflare Worker is a fallback only (Appendix A). Never run both: each pass would run twice.
11. **Live checks:** run section 5 in order and stop on the first red.
12. **On-device checks:** work the "On-device checks" list below on your iPhone and an Android phone. Record each result; none is passed until a real device shows it.

Vercel Hobby is for non-commercial use. **Move to Vercel Pro before the first paying user.**

## Not green yet (blocks deploy)

0. **(ANVIL, 2026-11-07 05:45)** Items 1 and 1b below were gated by ultron on 2026-11-07: SHIP-WITH-FIXES, 0 P0/P1. What still
   blocks step 3 is the gate's P2: publish-repo.mjs matches the remote as a substring and never reads the push URL, commits a
   pre-existing non-repo target unscanned, and its secret rules and `keel/v1/.gitignore` miss `keel-prod.env`, `.env.production`,
   `.dev.vars`, `.wrangler/`, `GOCSPX-`, postgres URLs with a password and `npg_`. The 4 P3s are before testers past Kenneth.
   Details and fixes are in the gate file.
   **(stark, 2026-11-07 morning pass)** All five are fixed in code and tested (BUILDLOG). The ignore lines are in and
   proven with `git check-ignore`. The trigger moved to Vercel Schedules (step 10). stark's full mutant run was killed by the
   low-memory reaper before any verdict (0/215).
   **(ultron, 2026-11-07 re-gate)** SHIP, 0 P0/P1/P2. Morning-pass mutant subset 33/33 caught, publish-repo pr7-pr17 11/11 RED,
   real-git pushurl/pushInsteadOf cases 6/6 refused. Step 3 is cleared. **Still owed:**
   - ~~the full 215-mutant run, green before step 8 (the first deploy).~~ **DONE (ANVIL, 2026-11-08 ~01:10): 215/215 caught,
     0 survived, 0 timeouts, 0 not applied.** The code was the same on every run, but it took three runs to finish, because memory
     ran out once and the drive filled once: `--baseline` 25/25 test files GREEN on the unmutated copy, then chunks 1-12 = 133
     (run 1), 17 (run 2), 65 (run 3). Between runs only `.md` files changed in v1, so the run 1 baseline still holds. Counted by
     ANVIL across the three logs, not taken from the driver's total: 215 unique ids, all RED, matching 215 declared in the harness
     files. Logs are in the ANVIL session scratchpad (`run.log`, `run2.log`, `run3.log`). Step 8 is no longer blocked by mutants.
     Also deleted: `v1/.next` (230 MB, gitignored build output, to free disk). Re-run `next build` before any local bundle scan;
     Vercel builds from source.
   - new P3-1: publish-repo's last belts are denylists (a renamed `keel-prod.env.txt` passes; a pre-existing target with
     foreign history passes). Fix before a second publish or any `--target=`. Fix code is in the re-gate file.
   Even with the ignore lines in, never run wrangler or drop an env file inside the JARVIS keel folder.
1. **ultron re-gate of the 2026-11-06 deploy-prep pass** (`/audit`). Surfaces: the Cloudflare Worker trigger (`deploy/cron-worker/`),
   `scripts/prod-env.mjs`, `scripts/publish-repo.mjs`, D-2 (subscription cap + push deadline), D-3 (stale-VAPID resubscribe),
   the Neon TLS path (`lib/db/client.ts`: ISRG Root X1 pin, channel binding, the `channel_binding` refusal, pooled endpoint) and
   the new privacy wording (Neon, Cloudflare).
1b. **ultron re-gate of the 2026-11-07 phone-first pass, round 1** (`/audit`; see `PHONE.md` and BUILDLOG). Surfaces:
   - `GET /api/queue/version` (the cross-device poll);
   - the decide route's 409 `already_decided` answer;
   - `GET /api/push/devices` and `DELETE /api/push/devices/[id]` (Settings > Devices);
   - the phone hand-off links (`mailto:` and the Android `intent:` with its `S.browser_fallback_url`), built in
     `lib/send/handoff.ts`;
   - the console's first view server-rendered into the page HTML (`app/page.tsx`);
   - the viewport's `interactive-widget`.
   The OAuth flow, the CSP and the session code are unchanged. **No migration was added.**
2. **G12 from the app's own connection** (section 3). The MCP path cannot prove it: Neon's HTTP proxy terminates TLS there.
3. **On-device:** iOS 16.4+ home-screen install, a real push through APNs/FCM, safe areas, and Google sign-in from the
   installed iOS app (whether the callback cookie lands in the standalone app's jar). None of these can be proven on this box.
   The full phone checklist is in `PHONE.md`. It adds:
   - the `mailto:` and Gmail-app hand-offs on a real iPhone and Android phone;
   - the action bar above the iOS keyboard;
   - Android back from the console.

Settled by this pass: the cron/plan choice (Hobby + a Cloudflare Worker, ultron D-4), D-1 (`.vercelignore`, plus deploying from
`keel-app` by Git integration), D-2 and D-3. **Superseded 2026-11-07 (morning pass, Kenneth's "yes"):** the trigger is Vercel
Schedules on Hobby (step 10); the Worker stays in `deploy/cron-worker/` as an undeployed fallback (Appendix A).

## Proven on this tree (local, ANVIL 2026-11-07 03:38-05:20, every check re-run by the verifier)

- `npx --no-install tsc --noEmit --incremental false` exit 0.
- vitest `--maxWorkers=1`, **all 26 files, 312/312 green** (4 chunks).
- `next build` green. **Bundle secret scan clean** (46 files in `.next/static`, 53 prerendered): 0 `.env.local` values, 0 of 12
  secret names, 0 sk-ant- / PEM private key / postgres-URL-with-password / GOCSPX-, and no `NEXT_PUBLIC_` anywhere.
- **Mutation harness, full: 186/186 caught.** Find strings checked first: 186 unique ids, every find matches once. The harness
  was fixed tonight: the temp copy lacked `../brand`, so ui1/ui2 had been caught for the wrong reason. `--baseline` now proves
  every mutant's test file is green unmutated (24/24).
- **Phone matrix, run of record `2026-11-07T10-06-03-905Z`: 142/142 scenarios, 0 defects** (P0-P3 all 0).
  - Covers iPhone 390x844, Android 360x800, 414x896 and desktop 1280x900, each dark and light, plus G3, reduced motion, perf
    and install. 254 states audited.
  - Every count is 0: console errors and warnings, page errors, failed requests outside the deliberate probes, horizontal
    overflow, clipped text, tap targets under 48 px, inputs under 16 px, unnamed controls, installability errors (all 4 devices).
  - G3: a kill on the computer showed on the phone in 28.8 s while visible, 5 ms on visibility, 266 ms on focus. The Approve
    race handed off once (phone 409). A lost answer retried to 409 `already_decided`.
  - Perf, iPhone at 4x CPU + slow 4G: LCP 1,484 ms cold, 284 ms second visit, 248 ms warm.
- **PWA on `next start`:** manifest and all 6 icons right, `sw.js` no-store, SW scope `/`. After a signed-in walk, Cache Storage
  holds 18 entries (manifest, icons, `/_next/static`): 0 HTML, 0 `/api`, 0 account data. Offline shell and the CDP push with the
  deep-link allowlist pass in the matrix.
- `prod-env.mjs` into a temp path: 16 names, stdout carries no value, no overwrite, an in-repo `--out` refused.
- `publish-repo.mjs` dry run: 180 tracked files, 1,451 KiB, scan clean, no write, no push. `kdjzckl-sys/keel` refused.

**Goals (2026-11-07 night):**
- **G1 met in emulation.** Chromium with iOS and Android UAs on all four viewports, both themes. WebKit itself is on-device only.
- **G2 met.** 0 on every count above.
- **G3 met in emulation** (28.8 s / 266 ms / one hand-off). The two-real-device check is on-device.
- **G4 not fully met on this box.** It cannot render four things with the fixture account: onboarding, the Permissions panel and
  Google card, "Send a test push" with a real subscription (only the route ran), and the real hand-off links. Everything else in
  G4 passed on every phone, profile edit and delete included.
- **G5 not met.** Everything mechanical is green. ultron's re-gate of the deploy-prep pass and phone r1+r2 is still owed.

Reported tonight, not changed: `publish-repo.mjs`'s content scan has no GOCSPX- or postgres-URL-with-password rule (fixed in the
2026-11-07 morning pass, with `npg_`); the client bundle carries the dev-login copy (dead text in production, P3; ultron ruled it
not a finding).

## On-device checks (Kenneth, real hardware; never reported as passed from this box)

1. iPhone, iOS 16.4+: Add to Home Screen, sign out, then sign in with Google from the home-screen icon. Does the app end signed
   in, or show "That sign-in link expired" (the state cookie in another jar)? Record whether Google opened in place or in a sheet.
2. Android Chrome: install, then sign in from the icon. Expected: signed in, sharing Chrome's session.
3. Approve on an iPhone (Safari and the installed app): does "Open in your mail app" (`mailto:`) open Mail or Gmail with To,
   Subject and paragraph breaks intact?
4. Approve on Android (Chrome and the installed app): does "Open in the Gmail app" (`intent:`) open Gmail's compose filled in?
   Uninstall or disable Gmail and confirm the fallback opens the web compose.
5. On a phone, does "Open Gmail in the browser" (the mail.google.com compose URL) keep the compose fields, or land in the
   mobile UI or app without them?
6. A real web push through APNs (installed iPhone) and FCM (Android), using Settings > Send a test push. Also the iOS
   permission prompt, from the tap.
7. Settings > Devices on two real devices: the labels, "This device", and Remove on the other device stops its pushes. Then
   **Sign out everywhere** from one: both land on sign-in at their next request, and the removed device can't turn pushes back on.
8. Editing a draft on an iPhone: the Kill / Hold / Approve bar stays above the keyboard. The same on Android with
   `resizes-content`.
9. Safe areas on a notched iPhone in portrait and landscape: the status band, the top bar, the action bar, the install card.
   Also Android WebView < 140.
10. Android back gesture from the console (expected: leaves the app, the root screen). On iOS standalone, every sub-screen's
    in-app way back. Also the iOS in-app sheet for Gmail and Calendar links from the installed app.
11. Phone and computer on one real account: a decision on one shows on the other within 35 s while visible, and immediately on
    focus.
12. WebKit layout in general: this box drives Chromium with an iOS user agent.
13. iOS: install to the home screen, and push through APNs.
14. The Gmail app hand-off from Approve, on iOS and Android.
15. Google sign-in inside the installed app (the OAuth hand-back; watch for `state_missing`).
16. A lost answer on a real phone with flaky signal (airplane mode mid-Approve): the phone stays parked on the tapped card, and
    a retry shows the existing result with no second hand-off.
17. Onboarding and the Permissions panel with a real Google account (the fixture account never renders them).

## 1. Vercel environment: Production only, names only

`scripts/prod-env.mjs` writes every name below. It generates the secrets fresh and leaves empty the six values only Kenneth
has. Never import `.env.local`: it carries `KEEL_DEV_LOGIN` and local secrets.

| Name | What it is |
|---|---|
| `DATABASE_URL` | Neon **pooled** string for `keel_owner` (host ends `-pooler`), server-side only. It must carry NO `ssl*` or `channel_binding` parameter: the app refuses one, then sets TLS and channel binding in code. |
| `KEEL_DB_CA_PEM` | ISRG Root X1 + X2 (Let's Encrypt's RSA and ECDSA roots). Neon chains to X1 today; X2 is there so a chain move is not an outage (ultron P3-4). PEM text with literal `\n`, written by prod-env.mjs after it checks both SHA-256 pins (`scripts/ca-bundle.mjs`). Without it, production refuses to open the pool. |
| `KEEL_APP_URL` | `https://<prod-domain>`, no trailing slash. Redirects and the same-origin check use it. |
| `KEEL_GOOGLE_OAUTH_ENABLED` | `true` |
| `GOOGLE_CLIENT_ID` | From the production OAuth client (section 4) |
| `GOOGLE_CLIENT_SECRET` | From the production OAuth client |
| `KEEL_ALLOWED_EMAILS` | Comma-separated: Kenneth plus the named testers. If it is empty, nobody can sign in. |
| `KEEL_TOKEN_KEYS` | `1:<base64 of 32 random bytes>`: AES-256-GCM for OAuth tokens at rest |
| `KEEL_COOKIE_SECRET` | 32 random bytes (hex): session cookie and token sealing |
| `KEEL_FINGERPRINT_SECRET` | Its own 32 random bytes. Production has no fallback. Never rotate it without re-keying `profile_suppressions`. |
| `CRON_SECRET` | 32 random bytes (hex). Vercel Schedules sends it as the Bearer token on every run of `keel-worker`. Vercel is its only holder (ultron D-4). |
| `VAPID_PUBLIC_KEY` | Web Push key pair, generated once by prod-env.mjs. Never rotate it without a re-subscribe (D-3 now detects a stale device). |
| `VAPID_PRIVATE_KEY` | Same pair |
| `VAPID_SUBJECT` | `mailto:<the --contact address>` |
| `KEEL_MODEL_PROVIDER` | `anthropic` (Class A: mail goes to Anthropic only) |
| `ANTHROPIC_API_KEY` | A key for Keel alone, with a spend limit set in the Anthropic console |

Optional: `KEEL_USER_MONTHLY_BUDGET_USD` (default 5) and `KEEL_MONTHLY_BUDGET_USD` (default 25). Leave both unset to keep the defaults.
Vercel sets `VERCEL`, `VERCEL_ENV` and `VERCEL_URL` itself. The app reads them to refuse dev tools and PGlite.

## 2. Must be ABSENT in Vercel (any environment, Preview included)

- `KEEL_DEV_LOGIN`: the fixture sign-in. The app also refuses it on Vercel, but it must not be there at all.
- `KEEL_SEND_ENABLED`: absent, or `false`. The phase-1 executor is a fake, and real sources only ever hand off to Gmail.
- `KEEL_PGLITE_DIR`, `KEEL_MIGRATIONS_DIR`: local database only.
- `KEEL_OLLAMA_BASE_URL`, `KEEL_OLLAMA_MODEL`, `KEEL_STUB_PRICE_PER_MTOK`: no other provider in production.
- `KEEL_GOOGLE_OAUTH_TESTING`: leave it unset while the OAuth client is in Testing. Keel then shows the 7-day expiry and nudges
  re-consent on days 5-6. Set it to `false` only after Google verifies the app.
- Any `NEXT_PUBLIC_*` variable. None is used, and anything with that prefix ships to the browser.
- Any value copied from `.env.local`.

prod-env.mjs refuses to write any of these names (tested, mutant pe3).

## 3. Neon database: applied 2026-11-06 (JARVIS)

**Project:** `keel`, id `little-night-77397512`, aws-us-east-1 (next to Vercel iad1), PG 17, branch `main`, database `keel`,
owner role `keel_owner`.

**Migrations: all 8 applied** by JARVIS through the Neon MCP as `keel_owner`, one transaction per file, in name order. Nothing in
the app applies migrations to a `DATABASE_URL` database.

1. `supabase/migrations/20261029000100_keel_core.sql`
2. `supabase/migrations/20261030000100_keel_gate_fixes.sql`
3. `supabase/migrations/20261101000100_keel_v11_personal.sql`
4. `supabase/migrations/20261102000100_keel_v11_gate_fixes.sql`
5. `supabase/migrations/20261106000100_keel_v11_drop_body_fingerprint.sql`
6. `supabase/migrations/20261106000200_keel_r1_skip_and_pass_cost.sql`
7. `supabase/migrations/20261107000100_keel_notifications_connections.sql`
8. `supabase/migrations/20261107000200_keel_weekly_receipts.sql`

The folder keeps its `supabase/` name because the local PGlite migrator reads it. Keel uses no Supabase service.
**This pass added no migration.** Nothing is waiting to be applied to Neon.

**Checks that passed on 2026-11-06** (JARVIS, through the MCP):
- 17 tables in `keel`, 0 without RLS, and `keel.users` has 0 rows.
- `keel_owner` can `SET ROLE keel_user`, so `grant keel_user to current_user` landed on the role `DATABASE_URL` uses.
- `keel_user` is NOLOGIN and NOBYPASSRLS. PUBLIC has no usage on schema `keel`.
- Smoke test: `set local role keel_user` sees 0 users and cannot insert into `keel.users`.
- `pg_stat_ssl` read **false** on the MCP's own path. Neon's HTTP proxy terminates TLS there, so this proves nothing about the app.

**Still owed, from the app's own connection** (live check G12, section 5):
- `select ssl from pg_stat_ssl where pid = pg_backend_pid();` returns `true`.
- `select count(*) from keel.users;` returns 0 before the first sign-in.
- Every `keel.*` table still has `relrowsecurity = true` in `pg_class`.

**TLS and CA (researched 2026-11-06):** Neon's docs (`neon.com/docs/connect/connect-securely`) say "Neon uses the public ISRG Root
X1 certificate issued by Let's Encrypt". They recommend `verify-full` and `channel_binding=require`. The PEM comes from
`https://letsencrypt.org/certs/isrgrootx1.pem`. Its SHA-256 is
`96:BC:EC:06:26:49:76:F3:74:60:77:9A:CF:28:C5:A7:CF:E8:A3:C0:AA:E1:1A:8F:FC:EE:05:C0:BD:DF:08:C6`, which matches crt.sh id
9314791. Since the 2026-11-07 morning pass (ultron P3-4) prod-env.mjs writes ISRG Root X1 + X2 and checks both SHA-256 pins
before it writes anything (`scripts/ca-bundle.mjs`; X2 is
`69:72:9B:8E:15:A8:6E:FC:17:7A:57:AF:B7:17:1D:FC:64:AD:D2:8C:2F:CA:8C:F1:50:7E:34:45:3C:CB:14:70`). The app verifies against it with
`rejectUnauthorized: true`. That is the `verify-full` equivalent: node checks the chain and the host name, and pg sends SNI. The app
also sets `enableChannelBinding: true`, so pg 8.23.1 uses SCRAM-SHA-256-PLUS whenever the server offers it.

**Pooled, not direct:** the `-pooler` endpoint (PgBouncer, transaction mode) suits serverless, where each instance opens its own
small pool. It is safe here for three reasons:
- Every session setting Keel makes is transaction-local (`set_config(..., true)`, `set local role keel_user`) inside `withUser`'s
  transaction.
- The only lock is `pg_advisory_xact_lock`, which is transaction-scoped.
- The `Db` interface takes `(sql, params)` only, so node-postgres never names a prepared statement.

`tests/boundary.test.ts` pins this: a session-level `set`, `set role`, session advisory lock, `listen` or `prepare` fails it.
Use the direct endpoint only for future migrations.

**Fallback** for any future migration: the Neon SQL editor, logged in as `keel_owner`, one file at a time, stopping on the first error.

## 4. Google OAuth client (production; separate from the localhost client)

- Google Cloud project: Kenneth's. OAuth consent screen: **External**, publishing status **Testing**.
- Scopes on the consent screen: `openid`, `email`, `https://www.googleapis.com/auth/gmail.readonly`,
  `https://www.googleapis.com/auth/calendar.readonly`. Nothing else. A token carrying any other scope is revoked and refused.
- Credentials: OAuth client ID, type **Web application**.
  - Authorized redirect URIs: exactly ONE, `https://<prod-domain>/api/auth/google/callback`.
  - Authorized JavaScript origins: none.
- Test users: Kenneth's Gmail, plus each named tester before they sign in. The cap is 100, and every address must also be in
  `KEEL_ALLOWED_EMAILS`.
- Testing refresh tokens die after 7 days. Re-consent on days 5-6; Keel nudges then.
- `gmail.readonly` is a restricted scope. Going past named testers needs Google verification plus a CASA assessment. That is a later decision.

## 5. Live checks after deploy (in this order; stop on any red)

0. **Source (D-1):** the Vercel project imports `kdjzckl-sys/keel-app`, never JARVIS-Ken. Open the deployment's Source tab:
   `.env.local`, `.keel-data`, `tests/` and `deploy/` must not be listed. If an env file is, delete the deployment and rotate every
   key in it.
1. **G11:** `POST https://<prod-domain>/api/auth/dev-login` and `POST /api/dev/run-pass` both return 404.
2. **G12:** the section 3 checks from the app's connection, with `KEEL_DB_CA_PEM` pinned. On a Preview copy, never on Production,
   also confirm that a `DATABASE_URL` with `?sslmode=disable` or `?channel_binding=disable` added is refused.
3. **Headers:**
   - `/` returns `Cache-Control: private, no-store` and a nonce CSP.
   - `/sw.js` returns `no-store` and `application/javascript`.
   - `/manifest.webmanifest` parses, and `/brand-icon/any-512.png` returns 200.
4. **Schedule:**
   - `GET /api/cron/worker` without the Bearer returns 401.
   - Vercel > Schedules > `keel-worker`: the execution history shows a 200 about every 15 minutes (each inside its 15-minute
     jitter window). A gap longer than about 30 minutes means a run was skipped: check the Hobby run count first.
   - The project has no Cron Jobs (the legacy `crons`): a second trigger would run each pass twice.
5. **Sign in as Kenneth.**
   - The consent screen lists read-only Gmail and Calendar only.
   - The Permissions panel shows the granted scopes and "cannot send".
   - Run one pass. Drafts appear, and Approve opens a Gmail compose window. Nothing is sent by Keel.
6. **Install on the phone.**
   - iPhone: Safari > Share > Add to Home Screen (iOS 16.4+). Android: Chrome install.
   - Turn push on in /settings and send a test push. It must arrive on the device; this is the real FCM/APNs path, never proven locally.
   - Check the safe areas and the status band in standalone mode.
   - Sign out and sign in again from the installed app. On iOS, this decides whether Google sign-in works from the home screen.
   - Check the queue tabs at the phone's width: every tab and its count must be visible, or the strip must fade at the edge.
7. **Delete everything once.** Google shows Keel's access revoked, and the queue and profile are empty. Then sign in again.
8. **Only then add testers.** Each one goes in the Google test users list and in `KEEL_ALLOWED_EMAILS`.

**Runbook: a TLS error on connect = check Neon's chain first.** Errors like `self-signed certificate in certificate chain` or
`unable to get local issuer certificate` mean the server's chain no longer ends at a root in `KEEL_DB_CA_PEM`. Never fix it by
turning off verification or dropping the pin.
1. See which root Neon chains to now: `openssl s_client -starttls postgres -connect <host>:5432 -showcerts` (OpenSSL 1.1.1 or
   newer; Git Bash ships one). The last certificate's issuer should be ISRG Root X1 or ISRG Root X2. Check Neon's
   connect-securely docs and status page too.
2. If it chains to a root outside the bundle, add that root to `scripts/ca-bundle.mjs` with its published SHA-256 (ultron gates
   the change). Then replace `KEEL_DB_CA_PEM` alone in Vercel and redeploy. Never re-run prod-env.mjs for this: it makes fresh
   secrets for everything.

## Appendix A: the Cloudflare Worker (FALLBACK only, undeployed)

Use this only if Vercel Schedules stops working: the beta ends, the Hobby limits change, or runs stop appearing in the execution
history. Full instructions are in `deploy/cron-worker/README.md`. In short:

1. Remove the `schedules` block from `vercel.json` and redeploy first, or each pass runs twice.
2. In the **keel-app** working copy (never in JARVIS: wrangler writes `.wrangler/` state), from `deploy/cron-worker`, run
   `npx wrangler@4.152.0 login`, then `deploy`, then `secret put CRON_SECRET` and `secret put KEEL_WORKER_URL`.
   `keel-prod.env` is deleted by then and Vercel's copy is Sensitive, so make a fresh `CRON_SECRET`, set it in Vercel, redeploy,
   then `secret put` the same value.
3. Put the Cloudflare line back in `content/privacy.md`: "runs the 15-minute timer that starts each read. It sees a status
   code, never mail, names or addresses."
4. Live checks: Cloudflare > keel-cron > Cron Events shows a success every 15 minutes, the Logs tab reads
   `keel-cron: status 200`, and the Worker has no `workers.dev` URL.

## Not changed by this

The Pitch Council KILL 0-7 is held. The founder test stands at 0/10, with its kill check on 2026-11-28. A hosted build is not demand.
