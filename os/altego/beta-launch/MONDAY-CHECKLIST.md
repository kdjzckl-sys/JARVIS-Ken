# Alt. Ego friends beta: Monday checklist (your hands only)

> **Status 2026-10-04 (PRISM): LIVE** at https://altego-backend.onrender.com. Steps 1–5 DONE: push, prod migrate+seed, Google OAuth (identity scopes), Render blueprint, live verify: config ready (google on, email off), smoke:auth 18/18 + smoke:browser 14/14 against prod, admin funnel 200. **LEFT: 6 be user #1 on your phone, 7 send the link, 8 metrics role after launch.**

Branch `beta/friends-2026-10-05` in `Downloads\Alt.-Ego-` (pushed to GitHub at `00d813c`). Gates on 2026-10-03 against Neon branch `smoke-signup-2026-09-05`: smoke:auth 18/18, smoke:browser 14/14, feedback writes + rate-limits (429 on 11th in 10 min). **About 60–75 min total.**

1. **Push (2 min).** `cd Downloads\Alt.-Ego-` then `git push -u origin beta/friends-2026-10-05`.
2. **Migrate prod DB (3 min).** Neon → Alt-Ego → `main` → pooled connection string. In `server/`: set `DATABASE_URL=<that>` for the shell and run `npm run db:push`. It should print 12 tables, including `events` and `feedback`. The `main` branch is archived and wakes up on connect. Then, in the same shell, run `npm run db:seed`. It upserts the course catalog as published (6 → 12 courses; the 6 new ones cover explorer, rebel, caregiver, hero, innocent and jester) and is safe to re-run.
3. **Sign-in method (15–25 min). Pick ONE, Google is fastest.**
   - **Google (recommended):** console.cloud.google.com → APIs & Services → OAuth consent screen: External, app name "Alt. Ego", scopes openid/email/profile ONLY, then **Publish app** (identity-only scopes need no Google review). Credentials → Create OAuth client ID → Web → Authorized redirect URI **exactly** `https://altego-backend.onrender.com/api/auth/google/callback`. Copy the ID and secret.
   - **Email magic link:** resend.com → API key, then **verify a domain you own** (DNS: DKIM + SPF + MX, can take up to an hour). ⚠️ The Resend sandbox sender `onboarding@resend.dev` only delivers to the Resend account owner's own inbox, so friends get nothing and the app still says "check your inbox".
4. **Render (15 min).** dashboard.render.com → New → Blueprint → pick the repo, branch `beta/friends-2026-10-05`. Starter plan is about $7/mo; Free spins down. **Delete the `altego-course-agent` cron block or skip it** (it needs paid, and you don't need it for beta). Paste these when prompted:

| Var | Value / source |
|---|---|
| DATABASE_URL | Neon `main` pooled string (step 2) |
| AUTH_SESSION_SECRET | `node -e "console.log(crypto.randomBytes(48).toString('base64url'))"` |
| APP_BASE_URL | `https://altego-backend.onrender.com` (no trailing slash) |
| GOOGLE_CLIENT_ID / _SECRET | step 3, or leave blank if you went email-only |
| RESEND_API_KEY / AUTH_MAIL_FROM | step 3 email path, `Alt. Ego <hello@yourdomain>`. Leave blank if Google-only |
| GOOGLE_CALENDAR_SCOPE | already `0` in the blueprint. Leave it (1 = "unverified app" wall) |
| CREDENTIAL_SIGNING_SECRET, ADMIN_TOKEN | `node -e "console.log(crypto.randomBytes(32).toString('hex'))"` each |
| ANTHROPIC_API_KEY | console.anthropic.com. Without it the Mentor falls back to the scripted responder |
| CORS_ORIGIN | `http://localhost,capacitor://localhost` (the web app is same-origin) |

5. **Verify (5 min).** `https://altego-backend.onrender.com/api/auth/config` must say `"ready":true`. Then, from `server/` with the prod DATABASE_URL + AUTH_SESSION_SECRET in the shell: `npm run smoke:auth -- --base https://altego-backend.onrender.com` (expect 18/18) and `npm run smoke:browser -- --base https://altego-backend.onrender.com`.
6. **Be user #1 (10 min).** Open the URL on your phone, sign in, finish the intake, and send one Feedback note. Read it at `GET /api/events/funnel?days=7` with header `x-admin-token: <ADMIN_TOKEN>`.
7. **Send the link to friends** (by hand). Feedback lands in `public.feedback`. The funnel shows exactly which intake prompt people quit on.

8. **Daily, after launch (1 min).** One-time first: in the Neon SQL editor on `main`, create a read-only role (pick a password):
   `create role altego_metrics login password '<pw>'; grant usage on schema public to altego_metrics; grant select on public.events, public.feedback, public.users, public.profiles to altego_metrics; alter role altego_metrics set default_transaction_read_only = on;`
   Then daily, from `server/` with `METRICS_DATABASE_URL=<connection string for altego_metrics>` in the shell (the script refuses the owner `DATABASE_URL`): `npm run metrics:beta -- --exclude <your-email>`. Add `--json` for a copy you can paste into the investor update. It is read-only (runs inside a read-only transaction) and prints only counts: signups, the funnel by prompt and by dilemma, reveal, test finished, Higher-Self opened, feedback notes, and D1/D7 retention by signup cohort. D1/D7 show `pending` until the day has come, which is different from 0. Exact definitions are in the script header. Log the totals in `areas/alt-ego/beta-launch/tracker.md`. The Oct 12 investor number is D7 for the Oct 5 cohort.

Logo: drop `assets/brand/logo.svg` + `logo-mark.svg` in, commit, and Render redeploys. The pages show the old symbol until those files exist.
