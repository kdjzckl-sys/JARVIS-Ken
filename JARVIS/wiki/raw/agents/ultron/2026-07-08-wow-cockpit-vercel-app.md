---
agent: ultron
mode: audit
surface: other
date: 2026-07-08
scope: wow-cockpit standalone Next.js 15 + Supabase app (commit bb440a2), pre-deploy gate for public Vercel launch — auth flow, allowlist gate, service-role boundary, RLS, write scoping, secrets, deps
p0_count: 0
p1_count: 0
p2_count: 1
p3_count: 3
vision_topics: 1
top_finding: Open-redirect primitive on /auth/callback?next= (new URL(next, origin) honors absolute/protocol-relative) — bounded, non-blocking; everything else clean
---

# WOW Brand cockpit (Vercel rebuild): security audit — 2026-07-08

## VERDICT: GO

Safe to point a domain at it. Zero P0, zero P1. The intended security model holds end-to-end: every API route and the page independently gate on `requireUser()` (session + allowlist) BEFORE any DB work, the service-role key never crosses the bundle boundary, RLS is deny-all on both tables, and secrets are clean with no git-history leak. Ship it.

Two hardening items follow you into production — one P2 (open-redirect, 2-line fix) and three P3s. None blocks the deploy. Land the P2 fix in the same push if it's cheap; it is.

This rebuild also **closes both open risks the ledger tracked against the localhost build** (2026-07-08 wow-brand): the anon key can no longer read call notes (RLS deny-all + all access server-side via service role), and the `ig_handle` stored-XSS is gone (React text render + `encodeURIComponent`). Real improvement, not a lateral move.

## Scope

Full static review of the 27-file repo at `C:\Users\lionelke\Downloads\wow-cockpit\` (HEAD bb440a2, single commit, no git remote). Read every source file, the migration, the seed, config, and `.env.example`. Ran `npm audit`, a git-history secret scan, and verified the resolved dependency tree. No credentials used — could not exercise the live auth flow against a real Supabase project (static + dependency verification only; see Not checked).

## Threat model

Public URL, single-operator internal tool holding a curated lead list (61 NY business owners: names, direct phones, some personal emails, call notes). Realistic adversaries at this stage:

1. **Opportunistic bot / scanner** — hits the Vercel URL, probes `/api/leads`, `/api/work`, `/api/outreach` for an unauthenticated response. Payoff if it works: the entire lead list + Kenneth's call notes, and the ability to corrupt work-status. This is the primary threat and the one the architecture is built to defeat.
2. **Competitor / scraper** — wants the sourced-and-verified guest list (real commercial value — it's a hand-built target list). Same entry point as (1).
3. **Phisher** — abuses any redirect/auth quirk to bounce a victim to a lookalike carrying the real domain's trust. This is where the one P2 lives.

Not in the threat model at this stage: nation-state, insider (single operator), sophisticated timing/side-channel.

## Findings

### P0 — fix before next deploy

None.

Positively verified (the things that would have been P0 if wrong):
- **Auth on every route, first-statement, defense-in-depth.** `leads` GET, `outreach` GET, and `work` POST each call `requireUser()` as the first line and return the guard's status on error, before constructing the admin client. `src/app/page.tsx` (server component) gates identically. Middleware is *only* the redirect convenience layer — it explicitly does not carry the authz decision, and the comments say so. No handler is reachable without session + allowlist. Bypassing middleware (e.g. the CVE-2025-29927 class) gains an attacker nothing.
- **Service-role key is server-only.** `SUPABASE_SERVICE_ROLE_KEY` has no `NEXT_PUBLIC_` prefix; `src/lib/supabase/admin.ts` is imported by exactly the three route handlers and nothing else (grep-verified). No client component touches it. It cannot be in the browser bundle.
- **RLS deny-all.** `0001_init.sql` enables RLS on `wow_leads` and `wow_worklog` with zero policies — `anon`/`authenticated` (PostgREST via the public anon key) get nothing; only `service_role` bypasses. Since the browser never holds anything but the anon key and never calls PostgREST directly, the anon key is pure inert surface.

### P1 — fix this week

None.

Positively verified:
- **`WOW_ALLOWED_EMAILS` is the real gate and it holds.** `requireUser()` calls `supabase.auth.getUser()` (which validates the session against the Supabase auth server, not a local cookie decode) then `isAllowed(user.email)`. `allowedEmails()` splits on comma, trims, lowercases, drops empties; `isAllowed()` lowercases the candidate — case/whitespace safe. A logged-in Supabase user whose email is not listed gets a hard 403 at both the page and every route. `shouldCreateUser:false` blocks self-registration, and magic-link means an attacker also needs inbox access to the allow-listed address — but even if Supabase let anyone mint a session, the allowlist (which only Kenneth controls) is the binding gate. For OTP/magic-link, `user.email` is inherently verified, so trusting it is sound.
- **Write scoping is tight and injection-free.** `/api/work` updates only `{ work, note }`, keyed by `.eq("outreach_slug", slug)`. `slug` is regex-gated `^[a-z0-9-]+$`, `work` is enum-validated against `WORK_VALUES`, `note` capped at 5000, `phone` capped at 40. All values pass through supabase-js as parameters (no string interpolation into PostgREST filters), so no filter-injection. Contacts/hook/outreach columns are physically unreachable from this endpoint. Single-tenant tool, so there is no cross-tenant row to coerce — "update any slug" is the intended behavior.
- **XSS sinks are safe.** The two `dangerouslySetInnerHTML` uses in `Cockpit.tsx` are fed `fmtInvite()` and `esc()`, and `esc()` HTML-escapes `& < >` *before* any formatting is applied, in an element-content (not attribute) context — no tag can be injected from the DB-sourced `outreach_md`. Every other field renders as React text (auto-escaped), and `ig_handle` goes through `encodeURIComponent` in the href + text render. The prior build's `ig_handle` stored-XSS is closed.
- **Next.js is patched.** Resolves to `next@15.5.20` (> 15.2.3), so CVE-2025-29927 middleware auth-bypass is not present. (And defense-in-depth would cover it anyway.)

### P2 — fix this month (land it in the deploy push — it's 2 lines)

#### [P2-1] Open-redirect primitive on the magic-link callback
- **Where:** `src/app/auth/callback/route.ts:15,21,24`
- **What:** `const next = url.searchParams.get("next") ?? "/";` is fed to `new URL(next, url.origin)` for the post-auth redirect. `new URL()` ignores the base when the first argument is absolute or protocol-relative, so `?next=//evil.com` or `?next=https://evil.com` redirects the user off-domain after a successful code/OTP exchange.
- **Why it matters:** Exploitability is **bounded** — the redirect only fires after a valid `exchangeCodeForSession`/`verifyOtp`, and the legit magic link never carries a `next` param (the login page hardcodes `emailRedirectTo` with no `next`). The realistic abuse is a login-CSRF-plus-redirect: an attacker crafts `/auth/callback?token_hash=<their own valid token>&type=magiclink&next=//evil.com`, a victim clicks it, lands logged-in-as-attacker, then bounces to a phishing page wearing your real domain as referrer. Low payoff, but it's a genuine defect on a public auth surface and the fix is trivial — worth closing before a domain is pointed at it.
- **Fix:** constrain `next` to a same-origin relative path.
  ```ts
  const raw = url.searchParams.get("next") ?? "/";
  // only allow a site-relative path: starts with a single "/", not "//" or "/\"
  const next = /^\/(?!\/)/.test(raw) && !raw.startsWith("/\\") ? raw : "/";
  ```
  (Then `new URL(next, url.origin)` can only ever resolve on-origin.)
- **Effort:** XS

### P3 — backlog

#### [P3-1] No security response headers (CSP / HSTS / X-Frame-Options)
- **Where:** `next.config.ts` (empty `headers()`)
- **What:** The app ships no `Content-Security-Policy`, `Strict-Transport-Security`, or `X-Frame-Options`/`frame-ancestors`. Public app, so clickjacking (frame the cockpit) and no HSTS pinning are live-but-low gaps behind the auth wall.
- **Fix:** add a `headers()` block in `next.config.ts` — `X-Frame-Options: DENY` (or CSP `frame-ancestors 'none'`), `Strict-Transport-Security: max-age=63072000; includeSubDomains`, `X-Content-Type-Options: nosniff`, and a starter CSP (`default-src 'self'` + the Supabase origin for `connect-src`). Vercel serves HSTS by default for `.vercel.app`, so this matters most once a custom domain lands.
- **Effort:** S

#### [P3-2] `postcss <8.5.10` moderate advisory — build-tooling only, not reachable
- **Where:** transitive under `next` (Tailwind v4 `@tailwindcss/postcss`)
- **What:** `npm audit` reports 2 moderate, both the same GHSA-qx2v-qp2m-jg93 (PostCSS XSS via unescaped `</style>` in stringify output). PostCSS runs at **build time** over the app's own static `globals.css`; there is no runtime path that feeds untrusted CSS through PostCSS. Not reachable against the deployed app.
- **Fix:** none required. Do **NOT** run `npm audit fix --force` — its "fix" downgrades `next` to 9.3.3 and breaks the app (same false-fix trap logged for propsignal/leadsignal). Let it clear on the next natural `next` bump.
- **Effort:** XS (accept + document)

#### [P3-3] Real lead PII committed in `supabase/seed.sql`
- **Where:** `supabase/seed.sql` (61 rows: owner names, direct phones, some personal emails)
- **What:** The seed carries a hand-built, commercially-valuable contact list. Harmless today — the repo has **no git remote**, so nothing is published. Becomes a real exposure the moment this is pushed to a public GitHub.
- **Fix:** keep the repo private if it's ever pushed, or move the seed out of version control (git-ignored data file / generated at deploy). Decide before `git remote add`.
- **Effort:** S

## Not checked

- **Live auth flow against a real Supabase project.** No creds — could not confirm the magic-link round-trip, cookie flags set by `@supabase/ssr` at runtime, or the Supabase Auth "Redirect URLs" allowlist (the README step 5 sets Site URL + `/auth/callback` — confirm no wildcard is added there, since a permissive Supabase redirect-allowlist would widen the P2-1 blast radius from the Supabase side).
- **Runtime bundle inspection.** Verified the import graph statically (admin client server-only); did not build and grep the actual `.next` client chunks. Static evidence is strong but a post-build `grep -r SERVICE_ROLE .next/static` is the belt-and-suspenders confirmation.
- **Supabase project advisors / live RLS test.** Did not run `get_advisors` or an impersonated-role read against the live DB — the deny-all posture is inspection-correct in the migration; confirm `rowsecurity=true` on both tables post-migration.
- **Rate limiting on `signInWithOtp`.** Client calls Supabase directly; relies on Supabase's built-in OTP rate limits (email-bomb protection). Not independently verified, low stakes with `shouldCreateUser:false`.

## For Vision (knowledge-gap topics)

- Safe post-auth redirect validation in Next.js: why `new URL(userInput, origin)` is not an origin constraint (absolute + protocol-relative `//host` bypass), and the relative-path allowlist pattern for `next`/`returnTo` params  [ultron other 2026-07-08 P2]

## Next pass

- Re-audit against the **live** Supabase project once provisioned: run `get_advisors`, confirm `rowsecurity=true` + zero policies on both tables, verify the Auth Redirect-URL allowlist has no wildcard, and do the post-build `.next` bundle grep for the service key. ~20 minutes with dashboard access.
- If the guest queue ever gains a second operator or a public-facing guest-submission form, re-threat-model — the single-tenant "any authed user can write any slug" posture stops being acceptable and RLS policies (not just deny-all) become the model.
