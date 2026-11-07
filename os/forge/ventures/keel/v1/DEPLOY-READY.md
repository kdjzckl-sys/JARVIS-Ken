# Keel v1: deploy-ready sheet (ANVIL, 2026-11-06)

This sheet records what the tree proved on 2026-11-06 and what Kenneth sets up by hand. It authorizes nothing: no deploy, no
account, no consent until the gates under "Not green yet" pass and Kenneth says deploy. The source of truth for the order
of steps is still `DEPLOY-PLAN.md`. This sheet is the checklist that goes with it. Evidence: the 2026-11-06 ANVIL entry in `BUILDLOG.md`.

## Proven on this tree (local, 2026-11-06)

- `tsc --noEmit --incremental false` exit 0. vitest: 22 files, 259/259 green. `next build` green.
- The bundle secret scan is clean. No secret name or value appears in `.next/static` or the prerendered pages, and no `NEXT_PUBLIC_` variable exists.
- Mutation harness: 134/134 caught. Two survivors were repaired, both in the harness or tests, not in the product.
- PWA on `next start` checks out:
  - The manifest is valid and every icon resolves at its declared size.
  - The service worker registers and controls the page.
  - Signed-in pages and `/api` are never cached (Cache Storage holds only the manifest, icons and `/_next/static`).
  - The offline shell carries no account data.
  - A local test push (CDP) is delivered, and its deep link is allowlisted.

## Not green yet (blocks deploy)

1. **Vercel plan vs cron.** `vercel.json` runs `/api/cron/worker` every 15 minutes (`*/15 * * * *`). Vercel Hobby allows only
   once-a-day cron jobs, so on Hobby this deploy is refused. Kenneth picks one:
   - (a) Vercel Pro. Nothing changes.
   - (b) Hobby with a daily schedule. Keel then reads mail once a day, which breaks "does the work while you're away" every 15 min.
   - (c) Hobby with a daily schedule plus an external 15-minute trigger that calls `GET /api/cron/worker` with `Authorization: Bearer <CRON_SECRET>`.
     This is one more holder of that secret.

   Not changed here; it is a cost and product call.
2. **ultron `/audit`: DONE 2026-11-06, SHIP-WITH-FIXES, no P0/P1** (`os/forge/audits/2026-11-06-keel-deploy-gate.md`).
   - D-1 (P2): `.vercelignore` added 2026-11-06 (JARVIS). Deploy by Git integration with Root Directory `os/forge/ventures/keel/v1`, not the CLI.
   - D-2, D-3 (P3, XS): push subscription cap + `notifyUser` deadline; stale-VAPID resubscribe. Next stark pass, before any tester past Kenneth.
   - D-4 (P3): input to the cron/plan choice in item 1. Option (b) stretches the 24 h body purge to ~48 h, against privacy.md.
3. **R-3 belt check: DONE 2026-11-06 (JARVIS).** `git check-ignore -v` ignores `.keel-data/x`, `.keel-data.lock` and `.env.local`.
   Git reports the nearer v1 `.gitignore` lines (18, 20, 14); the root belt (`.gitignore:247-248`, `**/.keel-data*/`) is also present.

## 1. Vercel environment: Production only, names only

Never import `.env.local`. It carries `KEEL_DEV_LOGIN` and local secrets. Every secret below is generated fresh for production.

| Name | What it is |
|---|---|
| `DATABASE_URL` | Supabase Postgres connection string, server-side only. It must carry NO `ssl*` query parameter (the app refuses it and sets TLS in code). |
| `KEEL_DB_CA_PEM` | The Supabase project's CA certificate, PEM text (literal `\n` accepted). Without it, production refuses to open the pool. |
| `KEEL_APP_URL` | `https://<prod-domain>`, no trailing slash. Redirects and the same-origin check use it. |
| `KEEL_GOOGLE_OAUTH_ENABLED` | `true` |
| `GOOGLE_CLIENT_ID` | From the production OAuth client (section 3) |
| `GOOGLE_CLIENT_SECRET` | From the production OAuth client |
| `KEEL_ALLOWED_EMAILS` | Comma-separated: Kenneth plus the named testers. If it is empty, nobody can sign in. |
| `KEEL_TOKEN_KEYS` | `1:<base64 of 32 random bytes>`: AES-256-GCM for OAuth tokens at rest |
| `KEEL_COOKIE_SECRET` | 32+ random bytes: session cookie and token sealing |
| `KEEL_FINGERPRINT_SECRET` | Its own 32+ random bytes. Production has no fallback. Never rotate it without re-keying `profile_suppressions`. |
| `CRON_SECRET` | 32+ characters. Vercel Cron sends it as the Bearer token. |
| `VAPID_PUBLIC_KEY` | Web Push key pair (`npx web-push generate-vapid-keys`, run once, offline) |
| `VAPID_PRIVATE_KEY` | Same pair |
| `VAPID_SUBJECT` | `mailto:<Kenneth's contact address>` |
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

## 3. Supabase migrations: apply by hand, in this order

Nothing applies them in production: the app never migrates a `DATABASE_URL` database. Paste each file into the SQL editor,
in name order, one at a time, and stop on the first error.

1. `supabase/migrations/20261029000100_keel_core.sql`
2. `supabase/migrations/20261030000100_keel_gate_fixes.sql`
3. `supabase/migrations/20261101000100_keel_v11_personal.sql`
4. `supabase/migrations/20261102000100_keel_v11_gate_fixes.sql`
5. `supabase/migrations/20261106000100_keel_v11_drop_body_fingerprint.sql`
6. `supabase/migrations/20261106000200_keel_r1_skip_and_pass_cost.sql`
7. `supabase/migrations/20261107000100_keel_notifications_connections.sql`
8. `supabase/migrations/20261107000200_keel_weekly_receipts.sql`

Two notes:
- **The role matters.** The core migration runs `grant keel_user to current_user`. Apply the migrations as the same role that
  `DATABASE_URL` connects as, or run `grant keel_user to <that role>` yourself. Without that grant, every per-user query fails on
  `set local role keel_user`.
- **Everything lives in schema `keel`**, which the Supabase API does not expose. Do not add `keel` to the exposed schemas. The
  anon and service keys are not used by Keel.

After step 8, checks:
- `select count(*) from keel.users;` returns 0.
- Every `keel.*` table has `relrowsecurity = true` in `pg_class`.
- `select * from pg_stat_ssl where pid = pg_backend_pid();` from the app's connection shows `ssl = t` (this is G12).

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

0. **Source tab (D-1):** open the deployment's Source tab in Vercel. Neither `.env.local` nor `.keel-data` may be listed. If either is, delete the deployment and rotate every key in `.env.local`.
1. **G11:** `POST https://<prod-domain>/api/auth/dev-login` and `POST /api/dev/run-pass` both return 404.
2. **G12:** the `pg_stat_ssl` check above from the app's connection, with `KEEL_DB_CA_PEM` pinned. Also confirm a `DATABASE_URL`
   with `?sslmode=disable` added is refused. Test that on a Preview copy, never on Production.
3. **Headers:**
   - `/` returns `Cache-Control: private, no-store` and a nonce CSP.
   - `/sw.js` returns `no-store` and `application/javascript`.
   - `/manifest.webmanifest` parses, and `/brand-icon/any-512.png` returns 200.
4. **Cron:** `GET /api/cron/worker` without the Bearer returns 401. The Vercel Cron log shows a 200 run on schedule (this depends on the plan choice above).
5. **Sign in as Kenneth.**
   - The consent screen lists read-only Gmail and Calendar only.
   - The Permissions panel shows the granted scopes and "cannot send".
   - Run one pass. Drafts appear, and Approve opens a Gmail compose window. Nothing is sent by Keel.
6. **Install on the phone.**
   - iPhone: Safari > Share > Add to Home Screen (iOS 16.4+). Android: Chrome install.
   - Turn push on in /settings and send a test push. It must arrive on the device; this is the real FCM/APNs path, never proven locally.
   - Check the safe areas and the status band in standalone mode.
7. **Delete everything once.** Google shows Keel's access revoked, and the queue and profile are empty. Then sign in again.
8. **Only then add testers.** Each one goes in the Google test users list and in `KEEL_ALLOWED_EMAILS`.

## Not changed by this

The Pitch Council KILL 0-7 is held. The founder test stands at 0/10, with its kill check on 2026-11-28. A hosted build is not demand.
