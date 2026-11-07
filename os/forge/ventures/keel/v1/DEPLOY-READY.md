# Keel v1: deploy-ready sheet (ANVIL, updated 2026-11-07 by stark's deploy-prep pass)

This sheet authorizes nothing. Nothing deploys and nothing is consented until ultron re-gates the 2026-11-06 deploy-prep pass
(listed under "Not green yet") and Kenneth says deploy. Evidence for every claim is in `BUILDLOG.md`.

## Kenneth's steps (in order; the rest of this file is reference)

1. **Neon project + deploy repo:** DONE (JARVIS, 2026-11-06, approved). Neon `keel` holds all 8 migrations; `kdjzckl-sys/keel-app` exists and is empty.
2. **Wait for ultron's re-gate** of this pass (the Worker trigger, prod-env.mjs, D-2/D-3, the Neon TLS path). Push nothing before it.
3. **Publish the code:** in the keel folder, `node scripts/publish-repo.mjs --apply`. Then run `git -C C:/Users/lionelke/Downloads/keel-deploy remote add origin https://github.com/kdjzckl-sys/keel-app.git` once, and run `--apply` again to push.
4. **Make production secrets:** `node scripts/prod-env.mjs --contact=<your email>` writes `%USERPROFILE%\keel-prod.env`. Never put it in a repo or a sync folder.
5. **Neon string:** Neon console > keel > Connect > role `keel_owner`, **Pooled**. Paste it as `DATABASE_URL` after deleting `?sslmode=require&channel_binding=require`.
6. **Google OAuth client:** Web application, External, Testing, 4 scopes (section 4), test users = you plus testers. Put the ID and secret in the env file.
7. **Anthropic key:** a new key for Keel only, with a monthly spend limit set in the console. Put it in `ANTHROPIC_API_KEY`. Set `KEEL_ALLOWED_EMAILS` to your Gmail.
8. **Vercel (Hobby):** import `kdjzckl-sys/keel-app` with Root Directory = repo root. Paste the env file into Production only, then deploy.
9. **Domain:** set `KEEL_APP_URL=https://<domain>` in Vercel, add `https://<domain>/api/auth/google/callback` as the client's only redirect URI, then redeploy.
10. **Cron:** in `deploy/cron-worker` run `npx wrangler@4.152.0 login`, then `deploy`, then `secret put CRON_SECRET` (the same value) and `secret put KEEL_WORKER_URL`.
11. **Live checks:** run section 5 in order and stop on the first red.

Vercel Hobby is for non-commercial use. **Move to Vercel Pro before the first paying user.**

## Not green yet (blocks deploy)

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
`keel-app` by Git integration), D-2 and D-3.

## Proven on this tree (local, 2026-11-06/07)

- `tsc --noEmit --incremental false` exit 0. vitest: 25 files, 283/283 green. `next build` green.
- The client bundle scan is clean. `.next/static` holds no secret name and no `.env.local` value, and no `NEXT_PUBLIC_` variable exists.
- Mutation harness: the 28 new mutants plus the retargeted pw10 are 29/29 caught. All 162 find strings match once. The earlier 133
  were 134/134 on 2026-11-06 and were not re-run.
- `publish-repo.mjs` dry run: 160 tracked files, 1,168 KiB, secret scan clean, 7 agent briefs left out, no origin so no push.
- PWA on `next start` (2026-11-06 ANVIL): manifest, icons, service worker, no cached account data, local CDP push.
- Phone width 390x844 (Playwright, light and dark): all three queue tabs fit with their counts, every tab is 48 px tall, and
  the page has no horizontal overflow. More tabs scroll, with a fade on the edge that has more.

## 1. Vercel environment: Production only, names only

`scripts/prod-env.mjs` writes every name below. It generates the secrets fresh and leaves empty the six values only Kenneth
has. Never import `.env.local`: it carries `KEEL_DEV_LOGIN` and local secrets.

| Name | What it is |
|---|---|
| `DATABASE_URL` | Neon **pooled** string for `keel_owner` (host ends `-pooler`), server-side only. It must carry NO `ssl*` or `channel_binding` parameter: the app refuses one, then sets TLS and channel binding in code. |
| `KEEL_DB_CA_PEM` | ISRG Root X1, the root Neon's certificates chain to. PEM text with literal `\n`, written by prod-env.mjs. Without it, production refuses to open the pool. |
| `KEEL_APP_URL` | `https://<prod-domain>`, no trailing slash. Redirects and the same-origin check use it. |
| `KEEL_GOOGLE_OAUTH_ENABLED` | `true` |
| `GOOGLE_CLIENT_ID` | From the production OAuth client (section 4) |
| `GOOGLE_CLIENT_SECRET` | From the production OAuth client |
| `KEEL_ALLOWED_EMAILS` | Comma-separated: Kenneth plus the named testers. If it is empty, nobody can sign in. |
| `KEEL_TOKEN_KEYS` | `1:<base64 of 32 random bytes>`: AES-256-GCM for OAuth tokens at rest |
| `KEEL_COOKIE_SECRET` | 32 random bytes (hex): session cookie and token sealing |
| `KEEL_FINGERPRINT_SECRET` | Its own 32 random bytes. Production has no fallback. Never rotate it without re-keying `profile_suppressions`. |
| `CRON_SECRET` | 32 random bytes (hex). The `keel-cron` Cloudflare Worker sends it as the Bearer token and is its only other holder (ultron D-4). |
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
9314791. prod-env.mjs re-checks that fingerprint before it writes the PEM. The app verifies against it with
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
4. **Cron:**
   - `GET /api/cron/worker` without the Bearer returns 401.
   - Cloudflare > keel-cron > Cron Events shows a success every 15 minutes, and the Logs tab reads `keel-cron: status 200`.
   - The Worker has no `workers.dev` URL.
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

## Not changed by this

The Pitch Council KILL 0-7 is held. The founder test stands at 0/10, with its kill check on 2026-11-28. A hosted build is not demand.
