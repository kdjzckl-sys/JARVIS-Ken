# stark brief: Keel deploy prep (JARVIS, 2026-11-06)

Kenneth, on the three remaining deploy items (plan, accounts and keys, brand review): **"do this for me"**.
JARVIS made the calls below on his delegation. Your job: make the code and docs match them, fix D-2 and D-3, and leave Kenneth
the shortest possible list of steps that only he can do. Build mode, one pass, no placeholders.

## Decisions already made (do not reopen)

1. **Hosting: Vercel Hobby for the closed beta** (Kenneth plus named testers, no revenue). Hobby is for non-commercial use, so
   **Pro is required before the first paying user**. Say this in DEPLOY-READY.
2. **Database: Neon (free), not Supabase.** The Supabase org is on the free plan, and both active free slots are taken
   (Prop-Signal-AI, Jarvis). Keel uses plain Postgres in schema `keel`. It never uses Supabase Auth, the API or the anon or
   service keys, and the migrations guard their Supabase-role loops with `if exists`. So this is a provider swap, not a
   rewrite. Planned project: `keel`, region aws-us-east-1 (next to Vercel iad1), PG 17, database `keel`, owner role
   `keel_owner`. JARVIS creates it once Kenneth approves. Do NOT create it.
3. **The 15-minute trigger moves off Vercel.** Hobby refuses the `*/15` cron. Remove `crons` from `vercel.json` entirely. The
   trigger becomes a **Cloudflare Worker cron trigger** (free; Kenneth already has a Cloudflare account) that calls
   `GET /api/cron/worker` with `Authorization: Bearer <CRON_SECRET>`. The Worker is the only caller that holds the secret, which
   settles Ultron D-4 ("use a dedicated value"); no Vercel cron uses it any more. A daily Vercel schedule is rejected, because it
   stretches the 24 h body purge to about 48 h, against privacy.md.
4. **Deploy from Keel's own private repo, never from JARVIS-Ken.** JARVIS-Ken is private but holds everything: compass, CRM,
   client PII and deals. Importing it into Vercel would give Vercel's GitHub app read access to all of it and clone it into
   every build. Keel ships from its own private repo with Vercel Git integration (Root Directory = repo root).
5. **Brand: kept as proposed.** See `../brand/BRAND.md` "Decisions 2026-11-06". Fix the two UI defects listed there.

## Tasks

1. **`vercel.json`:** drop `crons`. Fix every test, comment and doc that says Vercel Cron schedules the worker (grep `*/15`,
   `Vercel Cron`, `vercel.json`).
2. **`deploy/cron-worker/`:**
   - `worker.js`: a `scheduled` handler that fetches `env.KEEL_WORKER_URL` with the Bearer header and a 55 s AbortSignal
     timeout. Log the status code only. Never log the secret, the URL or the response body.
   - `wrangler.toml`: name `keel-cron`, a `compatibility_date`, `[triggers] crons = ["*/15 * * * *"]`. No account id. No secrets
     and no URL in the file: both are Worker secrets.
   - `README.md`: the exact commands, with wrangler pinned to an EXACT version you have verified with `npm view wrangler time`
     was published at least 2 weeks ago: `npx wrangler@<ver> login` (Kenneth's OAuth), `deploy`,
     `secret put CRON_SECRET`, `secret put KEEL_WORKER_URL`, plus how to read the Worker's cron log.
   - Add a vitest that loads worker.js with a fake fetch and checks the header, the URL and that nothing secret is logged.
3. **`scripts/prod-env.mjs`:** generates FRESH production secrets: `KEEL_TOKEN_KEYS` (`1:` + base64 of 32 random bytes),
   `KEEL_COOKIE_SECRET`, `KEEL_FINGERPRINT_SECRET`, `CRON_SECRET` (all 32+ bytes from crypto), and a VAPID pair (web-push
   `generateVAPIDKeys`, the same format as `scripts/init-env.mjs`).
   - Writes them to a file OUTSIDE the repo (default `%USERPROFILE%/keel-prod.env`, mode 600) and refuses to overwrite it.
   - Also writes the fixed values (`KEEL_GOOGLE_OAUTH_ENABLED=true`, `KEEL_MODEL_PROVIDER=anthropic`,
     `VAPID_SUBJECT=mailto:<--contact arg>`) and empty lines for the values only Kenneth has (`DATABASE_URL`, `KEEL_APP_URL`,
     `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `KEEL_ALLOWED_EMAILS`, `ANTHROPIC_API_KEY`). Fill `KEEL_DB_CA_PEM` per task 4.
   - Prints NAMES only, never values. Never writes anything that DEPLOY-READY section 2 says must be absent.
   - Add a test that runs it into a temp path and checks the names, the formats, no overwrite, and that stdout carries no value.
4. **Neon compatibility:**
   - Verify from Neon's own docs (WebFetch) which CA signs Neon's server certificates. Expected: Let's Encrypt, ISRG Root X1.
     If so, `KEEL_DB_CA_PEM` is the ISRG Root X1 PEM from letsencrypt.org; check its SHA-256 fingerprint against Let's Encrypt's
     published value, and have prod-env.mjs write it.
   - Confirm `lib/db/client.ts` connects to Neon: strip `sslmode`/`channel_binding` from the URL as the "no ssl* params" rule
     needs. Decide pooled (`-pooler` host, PgBouncer transaction mode) or direct. Pooled is fine only if no session state is
     used outside a transaction and no named prepared statements are used; otherwise use direct. Say which, and why.
   - Replace user-facing Supabase mentions: content/privacy.md subprocessors, DEPLOY-PLAN, DEPLOY-READY, comments that state
     facts. Keep the `supabase/migrations` folder name; the PGlite migrator reads it.
   - DEPLOY-READY section 3: JARVIS applies the 8 migrations through the Neon MCP as `keel_owner`, which is also the
     `DATABASE_URL` role, so `grant keel_user to current_user` lands on the right role. The fallback is pasting them in the
     Neon SQL editor. Keep the post-checks.
5. **Ultron D-2 and D-3** from `os/forge/audits/2026-11-06-keel-deploy-gate.md` (XS each, with tests and mutants).
6. **The two UI defects** from BRAND.md: the clipped third tab at 390 px, and the dead space under "If you approve". Measure
   both before and after with Playwright at 390x844.
7. **`scripts/publish-repo.mjs`:**
   - Copies ONLY `git ls-files os/forge/ventures/keel/v1` (tracked files) into a sibling working copy outside JARVIS
     (default `C:/Users/lionelke/Downloads/keel-deploy`). On the first run it `git init`s there, then commits.
   - Pushes only if a remote named `origin` already exists. It never creates a remote or a repo.
   - Refuses if any copied file matches secret patterns (sk-ant-, PEM private keys, ghp_, AIza, `.env` other than
     `.env.example`, `.keel-data`).
   - Dry-run by default, `--apply` to write. Run the dry-run yourself only.
8. **DEPLOY-READY.md top:** a section "Kenneth's steps", numbered, in order, each under 2 lines, with the rest of the file as
   reference: approve Neon + repo creation (JARVIS does them), run prod-env.mjs, create the Google OAuth client, create the
   Anthropic key with a spend limit, import the repo in Vercel and paste the env file, set `KEEL_APP_URL` and the redirect URI
   once the domain exists, wrangler login + deploy, then the live checks.

## Proof
- `tsc --noEmit --incremental false`.
- The vitest files you touched, plus boundary, pwa, notifications, queue and brand-ui.
- Mutants for the new code.
- `next build` if RAM allows. If it doesn't, say so.
- Append to BUILDLOG.md.
- Return: files changed, numbers, what Ultron must re-gate (the Worker trigger, prod-env.mjs, D-2/D-3, the Neon TLS and CA
  path), and Kenneth's final step list.

## Box rules (hard)
- Before each heavy step (npm, tsc, vitest, next build/start, Playwright), run `py -3 -I os/forge/bench/preflight.py --json`
  from `C:/Users/lionelke/Downloads/JARVIS`; GO or DEGRADED only.
- Take the shared lock (`mkdir "$LOCALAPPDATA/jarvis/heavy.lock"`; if it fails, wait 30 s and retry), and remove it after.
- Create the render-queue PAUSE file around heavy steps and delete it at the end.
- Nothing in the foreground longer than about 8 minutes.
- No git in JARVIS. No npm install (web-push and pg are already deps; wrangler runs via npx at Kenneth's time).
- No deploys, no accounts, no network calls to Neon, Vercel, Cloudflare or Google. Never print a secret value.

## Addendum (JARVIS, 2026-11-06 ~23:10 ET): done since this brief was written, with Kenneth's approval

- **Neon project created:** `keel`, id `little-night-77397512`, aws-us-east-1, PG 17, branch `main`, database `keel`, owner role
  `keel_owner`. **All 8 migrations are applied** through the Neon MCP as `keel_owner`, one transaction per file.
  Checks passed: 17 tables in `keel`, 0 without RLS, 0 users. `keel_owner` can SET ROLE `keel_user`. `keel_user` is NOLOGIN
  and NOBYPASSRLS. PUBLIC has no usage on `keel`. A `set local role keel_user` smoke test sees 0 users and cannot insert into
  `keel.users`. `pg_stat_ssl` reads false on the MCP's own path (Neon's HTTP proxy terminates TLS); G12 still has to be
  checked from the app's connection. Task 4's "JARVIS applies the migrations" is DONE: document it, don't redo it.
- **Deploy repo created:** `kdjzckl-sys/keel-app`, private, EMPTY. `kdjzckl-sys/keel` already exists and is a DIFFERENT, older
  project (Aug 29 "read-only attention layer over the JARVIS repo"). Never push to it. Task 7's `publish-repo.mjs` targets
  `keel-app`. Nothing has been pushed yet: push only after Ultron gates this pass.
- **Shared heavy-step lock:** a JARVIS 3D-render agent is working in `jarvis-reels/` (not in keel/v1). It takes
  `mkdir "$LOCALAPPDATA/jarvis/heavy.lock"` before each heavy step and owns the render-queue PAUSE file it creates. Take the
  same lock before your heavy steps so the two runs never stack on RAM.
