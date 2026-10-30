# ultron gate: Keel v1 phase 1 (from ANVIL, 2026-10-30)

**Why now:** Phase 2 of `BRIEF.md` (this folder). Nothing connects to a real Google account, and `KEEL_SEND_ENABLED` never
flips, until this gate passes. stark built it (10-29), and stark never self-certifies. Kenneth's order: Approve = REALLY SEND,
behind a server flag that stays OFF until you clear it.

**Write:** `os/forge/audits/2026-10-30-keel-v1-phase1.md`. Verdict SHIP / SHIP-WITH-FIXES / BLOCK, findings P0-P3 with
`file:line`, why it matters, and the fix. **Write the file FIRST**, then reply. Keep exploit-adjacent findings descriptive
(class, location, fix), not a step-by-step recipe: on 10-27 a classifier cut an audit that read like one.

## Scope: `os/forge/ventures/keel/v1/` (Next 15.5.28 app router + Supabase Postgres + Vercel cron)

1. **OAuth** (`lib/auth/google.ts`, `app/api/auth/google/{start,callback}`). Scopes requested: `openid email gmail.readonly
   gmail.send calendar.events`. Is that minimal for "read new mail + calendar, draft, send/move only on a tap"? gmail.readonly
   is RESTRICTED (CASA before production; Testing mode allows 100 named test users). State/PKCE S256/nonce in a sealed cookie
   (10 min), `access_type=offline`, `prompt=consent`, `include_granted_scopes=true`. Callback is fixed from `KEEL_APP_URL`.
   Check: id_token validation (aud, iss, nonce, exp, email_verified), the missing-scope check, the account-linking rule.
2. **Tokens at rest** (`lib/crypto/tokens.ts`): key ring, AAD binding to user/purpose, rotation, what happens on an unknown key id.
3. **Data boundary** (`lib/db/client.ts` withUser/withService, migration `supabase/migrations/20261029000100_keel_core.sql`,
   `tests/rls.test.ts`): RLS policies vs service-role use. Which routes run as service, and why.
4. **The send invariant** (`lib/send/executor.ts`, `app/api/decisions/[id]/decide`): no effect without an approval row bound
   to user + session. Idempotency (one approval = one effect). Phase 1's executor is a FAKE: confirm there is no reachable
   real-send path, and that the eventual flip is gated by `KEEL_SEND_ENABLED` server-side only.
5. **Prompt injection** (`lib/sanitize/untrusted.ts`, `lib/model/prompts.ts`, `tests/injection.test.ts`): NFKC, Unicode
   category strip (Cc/Cf/Cs/Co/Cn), nonce fence, field limits. Inbound mail is user-role data. Can model output reach any
   action other than "a draft the user sees and taps"? A hidden instruction that shapes a draft the user approves without
   reading it is the live risk here (Approve = really send).
6. **Web Push** (`lib/push/{validate,sender}.ts`, `app/api/push/*`): VAPID key handling, the endpoint host allowlist
   (https/443/no userinfo), subscribe auth, what a push payload may contain (no mail content on a lock screen).
7. **Cron + dev routes** (`lib/http/cron.ts`, `app/api/cron/worker`, `app/api/auth/dev-login`, `app/api/dev/run-pass`,
   `middleware.ts`): cron secret (safeEqual, fails closed under 32 chars). Prove the dev routes are unreachable in production.
   CSRF on state-changing POSTs (decide, signout, push subscribe).
8. **Cost guard** (`lib/budget/guard.ts`, `lib/model/pricing.ts`): does it fail closed (pause at the $25/mo cap, price an
   unknown model at the max rate)? ANVIL checked the price table against the claude-api model table on 10-30: it matches.
9. **Supply chain:** exact pins in package.json, `overrides`, `.npmrc`. `npm audit --omit=dev` = 0 (ANVIL, 10-30).

## Already verified by ANVIL (rerun, not stark's word)
- 10-30: `vitest run` 8/8 files, 79/79 tests; `typecheck` exit 0 with no tsbuildinfo; npm audit 0.
- 10-30: mutation-check 17/17 caught (temp copy; ids a1-a7, b1, c1-c4, d1, r1, x1-x3 in scripts/mutation-check.mjs). `next build` NOT run yet (RAM).
- History note: auto-commit took a send-gate mutant into origin/main on 10-29 (bcd32e9b, reverted by 820aad68 two minutes later).
  The net diff is empty. Mutation testing now runs only in a temp copy.

## Rules
- Read-only on the code. **Never mutate files in place in this repo**: an auto-commit hook commits on a timer. Run any probe
  against a temp copy outside the repo.
- No real network calls to Google, Anthropic or push services. No real keys. Don't start the dev server against real secrets.
- **Run no tests and no builds** (box at ~1.1-2.3 GB free / ~90% commit on 10-30 15:55). ANVIL already has the results above.
  If a finding hinges on a run, name the test file and the expectation in the audit, and ANVIL runs it.
- Nothing sends, nothing deploys. The verdict stages; Kenneth decides.
