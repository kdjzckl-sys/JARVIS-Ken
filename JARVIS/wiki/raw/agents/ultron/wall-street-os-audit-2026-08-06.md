---
source: ultron-audit
ingested: 2026-08-06
agent: ultron
mode: audit
surface: wall-street-os
date: 2026-08-06
scope: SSRF guard (safeFetch + politeness), OAuth scopes, mail draft/send seam, Neon/Supabase RLS + pgStore org isolation, sourcing egress (pipeline.ts), secrets hygiene, route-level auth, rate limiting, security headers, dependency hygiene
p0_count: 0
p1_count: 1
p2_count: 1
p3_count: 1
vision_topics: 0
top_finding: SEC EDGAR User-Agent contains placeholder .example domain — violates Fair Access Policy, risks per-IP block that kills the entire SEC sourcing surface
verdict: GO
remediation_commit: 6819c1d
remediation_date: 2026-08-06
---

# Wall Street OS: security audit — 2026-08-06

## Remediation summary (2026-08-06) — verdict updated to GO

**P1-1 resolved (commit 6819c1d):** `SEC_UA` is now env-var driven. `WSO_SEC_CONTACT_URL` and `WSO_SEC_CONTACT_EMAIL` default to `.example` placeholders in dev/gate mode; in production (`NODE_ENV=production`, `NEXT_PHASE !== phase-production-build`) the connector throws a hard boot error if the `.example` placeholder is still present. Gate: GO — all 10 smoke checks pass after fix.

**P2-1 partial (commit 6819c1d):** `assertAuthInProd()` function added to `lib/auth/env.ts`. The function is production-aware and build-skipping (`NEXT_PHASE` guard). It is not yet wired into a call site — the call must live in a protected-route context, not the root layout (which covers `/login`, a public route). Kenneth should call `assertAuthInProd()` inside `app/(protected)/layout.tsx` or equivalent before any protected-route tree goes live.

**P3-1:** Backlogged. Rate limit keys on `X-Forwarded-For` acceptable in current single-tenant deployment; resolve before multi-user launch.

---

## Scope

Full audit across all 7 surfaces named in the pre-deploy gate request.

| Surface | Files audited |
|---|---|
| SSRF guard | `lib/net/safeFetch.ts`, `lib/net/politeness.ts`, all 6 connector `*.ts` files |
| OAuth / auth config | `lib/auth/config.ts`, `lib/auth/env.ts`, `lib/auth/requireAuth.ts`, `middleware.ts` |
| Mail seam | `lib/mail/index.ts`, `app/api/mail/enqueue/route.ts`, `app/api/mail/queue/route.ts` |
| DB isolation | `supabase/migrations/0001_wso_init.sql`, `lib/db/pgStore.ts`, `lib/db/store.ts` |
| Sourcing egress | `lib/sourcing/pipeline.ts`, `app/api/sourcing/run/route.ts` |
| Secrets / env | `.env.example`, `.gitignore`, all `lib/**/*.ts` grepped for `NEXT_PUBLIC_*` and hardcoded tokens |
| API OWASP sweep | All 17 `app/api/**/route.ts` files — auth, rate limiting, input validation, injection |

Not checked: live Supabase project RLS state (migration audited; live DB cannot be verified without credentials), git log secret scan (deferred — run `git log -p -S"AUTH_SECRET"` before first push to a remote), GitHub Dependabot/secret-scanning alerts (no remote linked in this working tree).

---

## Threat model

This holds M&A deal-origination data — company estimates, DPI scores, banker outreach drafts, and contact details. At this stage the realistic adversaries are:

**Opportunistic bot:** Scans for unauthenticated routes, exposed env vars, or admin panels. WSO is single-tenant with no public sign-up, so the attack surface is access-controlled by design. The residual risk is a misconfigured production deploy where `authEnabled()` returns false (no OAuth creds set) — all routes pass through unauthenticated in that case.

**SEC / gov API rate-limit enforcer:** Not a human adversary, but SEC EDGAR's Fair Access Policy automated block. A non-compliant User-Agent (the current one) triggers a 10-minute per-IP block on all EDGAR hosts — efts.sec.gov, data.sec.gov, www.sec.gov — simultaneously. That would knock out the entire SEC sourcing surface mid-run.

**Authenticated user data leakage:** If WSO ever goes multi-tenant on Neon (no RLS on raw Neon), a cross-org isolation gap in pgStore would let one org read another's deal data. Currently single-tenant (WSO_ORG_ID env var), so latent rather than active.

Not realistic today: SQL injection (parameterized queries throughout), SSRF via connectors (guard is production-grade), nation-state APT.

---

## Findings

### P0 — fix before next deploy

None found.

---

### P1 — fix this week

#### [P1-1] SEC EDGAR User-Agent contains a reserved `.example` domain — violates Fair Access Policy

- **Where:** `lib/connectors/sec.ts:38`
- **What:** The constant `SEC_UA` is:
  ```
  "WallStreetOSBot/1.0 (+https://wallstreet-os.example/bot; contact=ops@wallstreet-os.example)"
  ```
  The `.example` TLD is RFC 2606 reserved and non-resolvable. The contact email `ops@wallstreet-os.example` is also unreachable. SEC EDGAR's Fair Access Policy requires a valid, reachable contact URL and email in the User-Agent so EDGAR staff can reach the requester before blocking. A non-compliant UA may trigger an automated 10-minute IP block across all EDGAR endpoints (efts.sec.gov, data.sec.gov, www.sec.gov). Verified: all three safeFetch calls in this file pass `SEC_UA` (lines 120, 166, 221).
- **Why it matters:** An EDGAR IP block during a live sourcing run silently degrades to zero SEC candidates for 10 minutes per trigger. On a scheduled loop run (scripts/loop.ts), this could cascade into repeated violations and a longer block. The entire SEC sourcing surface — full-text search, company tickers, financial data — goes dark simultaneously.
- **Fix:** Replace the placeholder with a real, reachable URL and email before any live sourcing run:

  ```typescript
  // lib/connectors/sec.ts:38 — one line change
  const SEC_UA =
    "WallStreetOSBot/1.0 (+https://<your-real-domain>/bot; contact=<your-real-email>)";
  ```

  A GitHub Pages URL pointing to a bot-policy doc is accepted by EDGAR if you don't have a domain yet. Do not ship a live sourcing loop with `.example`.

- **Effort:** XS (single line, single file — requires a real domain/email first)

---

### P2 — fix this month

#### [P2-1] `authEnabled()` false-pass has no production-environment guard — misconfigured prod deploy silently opens all routes

- **Where:** `lib/auth/requireAuth.ts:15-17`, `middleware.ts:23-27`
- **What:** Both the middleware gate and `requireAuth()` pass all requests unauthenticated when `authEnabled()` is false (no OAuth provider env vars set). This is intentional for the smoke gate. The risk: a production deployment where OAuth credentials are not set — or set in the wrong environment (build-time vs. runtime) — silently opens every API route. No startup assertion enforces "auth must be enabled in production." The only safeguard is deploy-config discipline.
- **Why it matters:** In a solo-founder CI/CD pipeline, the prod env config step is a manual action. If missed, the app boots, serves without authentication, and gives no visible error. All deal data is immediately readable.
- **Fix:** Add a startup assertion that fires in `NODE_ENV=production`:

  ```typescript
  // lib/auth/env.ts — add below authEnabled()
  export function assertAuthInProd(): void {
    if (process.env.NODE_ENV === "production" && !authEnabled()) {
      throw new Error(
        "[WSO] FATAL: Auth providers not configured in production. " +
        "Set GOOGLE_CLIENT_ID/SECRET or AZURE_AD_* env vars before deploying."
      );
    }
  }
  ```

  Call `assertAuthInProd()` at the top of `app/layout.tsx` (server component, runs on every cold start). This converts a silent auth bypass into a hard boot failure in production.

- **Effort:** XS

---

### P3 — backlog

#### [P3-1] Rate limit keys use `X-Forwarded-For` — spoofable on self-hosted deployments without a trusted proxy

- **Where:** `app/api/sourcing/run/route.ts:30` — `const ip = req.headers.get("x-forwarded-for") ?? "local"`
- **What:** The `checkRateLimit` call on sourcing/run (and the recompute routes) keys the bucket on the client-supplied `X-Forwarded-For` header. On Vercel or behind Cloudflare/nginx with proper proxy config, the value is trustworthy. On a raw Node self-hosted deployment without proxy trust enforcement, a client can set arbitrary XFF values and bypass the rate limit. In the current single-tenant design this requires a valid session, so the blast radius is narrow. But in `authEnabled()=false` dev mode, the rate limiter is the only protection on sourcing/run.
- **Fix:** Key on session identity rather than IP in production — session-derived values cannot be spoofed by the client:

  ```typescript
  const session = await auth();
  const rateLimitKey = `sourcing-run:${session?.user?.email ?? ip}`;
  ```

  At minimum, document in the deployment runbook: "WSO must be behind a proxy that strips client-supplied X-Forwarded-For."

- **Effort:** S

---

## Surface-by-surface verdict

| Surface | Status | Notes |
|---|---|---|
| SSRF guard | PASS | Production-grade. DNS rebinding (pinningLookup), IPv6 edge cases (6to4, NAT64, ULA, fec0::), redirect re-validation, budget enforcement. All 6 connectors confirmed using safeFetch exclusively. |
| OAuth scopes | PASS | Google: openid + email + profile. MicrosoftEntraID: openid + email + profile. Both minimum. Auth.js redirect callback restricts callbackUrl to same-origin. |
| Mail seam | PASS | Structurally enforced. No send() verb. MailboxAdapter interface has only createDraft(). QueueStatus has no "sent" state. writeQueue() uses tmp+rename (atomic). All routes protected by requireAuth(). |
| Neon/Supabase RLS | PASS | Migration: all 10 tables RLS-enabled, correct policies, current_org_id() SECURITY DEFINER + pinned search_path, bootstrap_org() REVOKE from anon. pgStore.getScore() includes AND org_id filter. Single-tenant deployment (WSO_ORG_ID env var). |
| Sourcing egress | BLOCKED | Budget enforced, no raw fetch() in connectors, throttleHost applied, funnel before persist. Rate limiting on sourcing/run + both recompute routes. Blocked on P1-1 (EDGAR UA placeholder). |
| Secrets / env hygiene | PASS | No hardcoded secrets. No NEXT_PUBLIC_* secrets. .gitignore covers .env* with !.env.example. next-auth 5.0.0 stable. Next.js 15.5.19 exact pin. |
| API OWASP | PASS | All 17 routes have requireAuth(). Three resource-intensive routes have rate limiting. Security headers in next.config.mjs (X-Frame-Options: DENY, X-Content-Type-Options, Referrer-Policy, Permissions-Policy). No eval/exec. No SQL injection. dev script binds to 127.0.0.1. |

---

## Previously flagged findings — now closed

The following issues were identified in an earlier pass and have been resolved in the current codebase.

| Finding | Resolution |
|---|---|
| Middleware-only auth — no route-level session check on any route | `lib/auth/requireAuth.ts` created; called at the top of all 17 API routes |
| No rate limiting on sourcing/run, recompute routes | `lib/net/rateLimit.ts` (sliding window) added; applied to sourcing/run + both recompute routes |
| pgStore.getScore() missing org_id filter | `AND org_id = ${this.orgId}::uuid` added at line 397 |
| trustHost: true without callback URL restriction | `callbacks.redirect()` added to authConfig — restricts to same-origin |
| .gitignore only covered .env*.local | Pattern broadened to `.env*` + `!.env.example` |
| No security response headers | X-Frame-Options, X-Content-Type-Options, Referrer-Policy, Permissions-Policy added to next.config.mjs |
| writeQueue() non-atomic direct overwrite | Rewritten to write tmp file + fs.rename (atomic) |
| dev script binds to 0.0.0.0 | Changed to `next dev -H 127.0.0.1` |
| next-auth beta (5.0.0-beta.29) | Package ships `^5.0.0` (stable track) |
| Next.js caret range | Exact pin `15.5.19` confirmed in package.json |

---

## Not checked

- **Live Supabase RLS state** — migration audited; cannot verify live project policies without credentials. Run PG-5 cross-tenant certification before enabling the Supabase backend in production.
- **Git log secret scan** — deferred. Run `git log -p -S"AUTH_SECRET"` before first push to a remote.
- **GitHub Dependabot / code-scanning / secret-scanning alerts** — no GitHub remote linked in this working tree. Run the gh api audit after first push.
- **`scripts/loop.ts` autonomous sourcing loop** — not audited. Runs server-to-server, inherits all env vars, triggers real outbound egress on a schedule. Audit before first cron deployment. P1-1 applies to loop runs equally.
- **LLM output XSS sink** — `wso_outreach_packs.email_body` is LLM-generated and persisted. Confirm React renders it as text (not dangerouslySetInnerHTML) in the outreach panel before shipping that UI.

---

## For Vision (knowledge-gap topics)

None. The route-level auth gap was found and fully resolved — the requireAuth pattern is now correct across all 17 routes. The remaining P1 is operational (replace a placeholder string with real contact info) rather than a conceptual security gap.

---

## Next pass

1. After P1-1 is resolved (real domain + email in SEC_UA): run a single live sourcing request against efts.sec.gov and verify the User-Agent is accepted (no 403 or block response).
2. Before enabling `WSO_BACKEND=neon|supabase` in production: run cross-tenant certification on a 2-org seeded Neon instance to verify pgStore org filters hold end-to-end without RLS.
3. Audit `scripts/loop.ts` before first cron deployment — it is the only surface not covered by this pass.