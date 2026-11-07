# Keel v1: hosted web app plan (ANVIL, 2026-11-02)

**Kenneth, 2026-11-02 (AskUserQuestion):** Keel is a hosted web app: a real URL (laptop and phone), his real Gmail, Google sign-in
for him plus named test users. Stack per his 10-29 picks: **Vercel + Supabase**. Drafts-only stays: Approve opens Gmail, he sends.
Model on the hosted instance: Anthropic (Class A stays on Anthropic; his 10-29 "fine use claude for this").

**Superseded on 2026-11-06 (JARVIS, on Kenneth's "do this for me"; `STARK-DEPLOY-PREP-BRIEF.md`):** the database is **Neon**, not
Supabase, because both free Supabase slots are taken. The 15-minute trigger is a **Cloudflare Worker cron**, because Vercel Hobby
refuses `*/15`. Keel deploys from its own private repo **`kdjzckl-sys/keel-app`**, never from JARVIS-Ken. Kenneth's current step list is the top of
`DEPLOY-READY.md`; the steps below are kept as the record.

**Superseded on 2026-11-07 (Kenneth's "yes", `STARK-MORNING-PASS-BRIEF.md` item 4):** the 15-minute trigger is **Vercel
Schedules** (public beta; Hobby allows `*/15` with a 15-minute jitter window), declared in `vercel.json`. The Cloudflare
Worker in `deploy/cron-worker/` stays in the repo as an undeployed fallback.

Nothing deploys until every gate below is green. The order matters: each step's output is the next step's input.

## 1. Verify what is written (ANVIL, needs AC + commit < 90%)
- RUN 2: typecheck, all 15 test files, all 89 mutants on the 11-02 fix passes (ultron V11-1..V11-13 minus V11-6/9/10).
  Foreground, in chunks of 10 minutes or less (the idle reaper kills background shells under memory pressure).
- `next build` + bundle secret scan.

## 2. Close the deploy items ultron named (stark build, ANVIL verify)
- **V11-6** inbox pagination (follow `nextPageToken` to a bound, oldest-first, the cursor never passes an unlisted id) + T8.
- **V11-9** HMAC-SHA256 fingerprints under a server key (HKDF from `KEEL_COOKIE_SECRET`, own label); drop `body_sha256` if unread.
- **V11-10** onboarding claim-first (`insert ... on conflict ... where onboarded_at is null returning`) + T9 (409 on a second POST).
- **N-2** a deadline on every trigger, the CLI included.

## 3. ultron re-gate (deploy gate)
Diff since `6ffb8c16` (stark v1.1) covering both ANVIL fix passes and step 2. Live checks owed at deploy: **G11** (dev login 404s on
the deployed URL) and **G12** (`pg_stat_ssl` shows TLS on the real project, `KEEL_DB_CA_PEM` pinned). S1: no consent on the deployed
instance before this gate passes.

## 4. Kenneth creates (accounts are his; ANVIL hands him click paths)
- **Neon project** `keel` (free tier; created 2026-11-06, all 8 migrations applied as `keel_owner`). Gives `DATABASE_URL` (pooled,
  ssl/channel_binding parameters removed). `KEEL_DB_CA_PEM` is ISRG Root X1, written by `scripts/prod-env.mjs`. Migrations in
  `supabase/migrations/` (folder name kept for the PGlite migrator) apply in name order; nothing applies them automatically.
- **Production Google OAuth client** (Web application, External, Testing; separate from the localhost client, S3/V11-11): exactly ONE
  redirect URI `https://<prod-domain>/api/auth/google/callback`, no JS origins. Test users = Kenneth + each named tester (max 100 in
  Testing). Testing refresh tokens die after 7 days: plan the re-consent on days 5-6. gmail.readonly is RESTRICTED: going past
  named testers needs Google verification + a CASA assessment (weeks, and money). That is a later decision, not this deploy.
- **Vercel project** (Hobby for the closed beta, Pro before the first paying user) imported from `kdjzckl-sys/keel-app` by Git
  integration, Root Directory = repo root. `scripts/publish-repo.mjs` fills that repo from this folder's tracked files.
- **Cloudflare Worker** `keel-cron` (`deploy/cron-worker/`): calls `/api/cron/worker` every 15 minutes with the Bearer `CRON_SECRET`.

## 5. Vercel environment (production only; never import `.env.local`, which carries KEEL_DEV_LOGIN)
`DATABASE_URL`, `KEEL_DB_CA_PEM`, `KEEL_APP_URL=https://<prod-domain>`, `KEEL_GOOGLE_OAUTH_ENABLED=true`, `GOOGLE_CLIENT_ID`,
`GOOGLE_CLIENT_SECRET`, `KEEL_ALLOWED_EMAILS` (Kenneth + named testers only), `KEEL_TOKEN_KEYS`, `KEEL_COOKIE_SECRET`,
`KEEL_FINGERPRINT_SECRET` (its own 32+ byte value, R-2: production has no fallback to the cookie secret; never rotate it without
re-keying `profile_suppressions`), `CRON_SECRET`,
`VAPID_PUBLIC_KEY`, `VAPID_PRIVATE_KEY`, `VAPID_SUBJECT`, `KEEL_MODEL_PROVIDER=anthropic`, `ANTHROPIC_API_KEY`.
Leave `KEEL_GOOGLE_OAUTH_TESTING` unset while the OAuth client is in Testing (Keel then shows the 7-day expiry and nudges re-consent on
days 5-6); set it to `false` only after Google verifies the app. The v1.2 migration `20261107000100` must be applied with the rest.
Must be ABSENT: `KEEL_DEV_LOGIN`, `KEEL_SEND_ENABLED` (or false), `KEEL_PGLITE_DIR`. Fresh secrets for production, never the local ones.

## 6. Deploy, then the live checks
G11 + G12 on the real URL, sign in as Kenneth, one pass, Delete everything once, then sign in again. Only then add testers.

## Not changed by this
The Pitch Council verdict (KILL 0-7, held). The founder test is still the kill check: 3 of 10 named no-EA founders by 2026-11-28.
A hosted build is not demand.
