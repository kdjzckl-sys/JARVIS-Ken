---
agent: ultron
mode: audit
surface: other
date: 2026-07-09
scope: wow-cockpit feat/multi-tenant-leads @35c44e1 (delta over clean single-tenant baseline @bb440a2/f3f1d63) — per-user private lead pools + invite-only allowlist. Pre-merge gate to main/production. Live DB verified against code (Supabase ref chjcmezyezlwuoteaicx).
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 2
vision_topics: 0
top_finding: Cross-tenant isolation PROVEN at runtime — impersonated user A (allowlisted) sees 1 own row, 0 of B's, 0 master pool, 0 allowlist, 0 worklog. Multi-tenant model holds. GO.
---

# wow-cockpit multi-tenant upgrade: security audit — 2026-07-09

## Scope

Pre-merge gate on `feat/multi-tenant-leads` @`35c44e1` (16 files, +959/-99), the delta over the already-clean single-tenant Vercel rebuild (@`bb440a2`/`f3f1d63`, GO 2026-07-08). The upgrade converts a single-user cockpit into hard per-tenant isolation: `wow_leads.user_id` (NULL = service-role master pool, non-NULL = one user's private copies), `allowed_emails` invite gate, `lead_requests` queue. Branch is NOT pushed, NOT on main.

Verified **against the live DB** (`mcp__claude_ai_Supabase__*`, ref `chjcmezyezlwuoteaicx`), not the migration files — migrations 0002/0003/0004 confirmed applied. Access: authed Supabase MCP (read + a rolled-back impersonation transaction) + repo static read. Did not exercise a real Google OAuth login end-to-end (not yet wired — that's the merge precondition).

## Threat model

At this stage the realistic adversaries: (1) **an invited beta user probing their own account boundary** — the core P0: can user A read/patch user B's leads, or the master template pool, via the app or raw PostgREST + their own JWT? (2) **a non-invited person with a valid Google account** trying to walk past the invite gate (session established but not allowlisted). (3) **a curious user enumerating who else is invited** (allowlist read). (4) opportunistic direct-PostgREST abuse of the lead-request queue to burn the off-box fulfiller's budget. Not in scope for a pre-beta D2D tool: APTs, DDoS.

## Findings

Zero P0. Zero P1. Zero P2. The multi-tenant model is correctly and completely implemented. Verifications below.

### Cross-tenant isolation (the P0) — VERIFIED CLEAN

- **RLS enabled live on all 4 tables** (`wow_leads`, `lead_requests`, `wow_worklog`, `allowed_emails`) — confirmed via `pg_class.relrowsecurity=true`, not the migration comment.
- **Zero leftover permissive policies.** `pg_policies` shows ONLY the tenant-scoped `_own` policies. The legacy `USING(true)` single-user policies (`wow_leads_read/update`, `wow_worklog_read/insert`) are GONE — migration 0003 applied. This was the whole point: one OR-permissive `USING(true)` silently defeats tenant RLS. It's gone.
- **Policy shape is correct per table:** `wow_leads` SELECT+UPDATE only (no INSERT/DELETE for authenticated → only service-role fulfiller creates/removes; master pool untouchable). `lead_requests` SELECT + INSERT-with-check(`status='pending' and delivered_count=0`) only (no UPDATE/DELETE → a user cannot mark their own request fulfilled). `wow_worklog` SELECT+INSERT only. Every policy predicate: `user_id = (select auth.uid()) AND (select email_is_allowed())`, UPDATE carries the matching WITH CHECK (can't move a row to another user).
- **Runtime proof (rolled-back transaction):** seeded two fake auth users + one private lead each, impersonated A via `set local role authenticated` + `request.jwt.claims`. Result: `a_visible_total=1` (own only), `a_sees_B=0`, `a_sees_master=0`, `a_sees_allowlist=0`, `a_sees_worklog=0`, `a_allowed=true`. A cannot SELECT B's rows, the NULL master pool, or the allowlist. Forging a request/worklog as B is blocked by the INSERT WITH CHECK (`user_id=auth.uid()`).

### Allowlist server-enforcement (P0) — VERIFIED CLEAN

- `/auth/callback/route.ts` (server route): after `exchangeCodeForSession`/`verifyOtp`, calls `getUser()` (validated against the auth server), then `isAllowed(email)`. Not allowlisted → `supabase.auth.signOut()` + redirect `/login?error=forbidden`. **Session is destroyed, not merely UI-hidden.** Fail-closed: a thrown service-role error sets `allowed=false`.
- `requireUser()` (the per-request gate on every route handler + the protected page) independently re-checks session + allowlist; fail-closed to `misconfigured/500` if service-role env is absent, `forbidden/403` if not listed. Defense-in-depth, not single-point.
- **Allowlist is not user-enumerable:** `allowed_emails` has RLS on with NO anon/authenticated policy → runtime test confirmed `a_sees_allowlist=0`. Read only via the service-role `isAllowed()` and the SECURITY DEFINER helper.

### Service-role key handling (P0) — VERIFIED CLEAN

- `SUPABASE_SERVICE_ROLE_KEY` read only in `src/lib/supabase/admin.ts` (no `NEXT_PUBLIC_` prefix). `createAdminClient` imported by exactly two server-only libs: `auth.ts` and `provision.ts`. `provision.ts` is imported by `page.tsx` (a Server Component — no `"use client"`). The `"use client"` files (`Cockpit.tsx`, `login/page.tsx`) import neither admin, provision, nor auth. Only client-side Supabase touch is `browser.ts` (anon key). **Bundle boundary clean — service-role never crosses to the browser.**

### SECURITY DEFINER functions — VERIFIED CLEAN

- `provision_user_starter(uuid,int)`: `prosecdef=true`, `search_path=public` pinned, ACL live = `postgres | service_role` ONLY. Revoked from anon + authenticated (migration 0004, confirmed on live `proacl`). A signed-in user cannot call `/rest/v1/rpc/provision_user_starter` to stuff another user's pool.
- `email_is_allowed()`: `prosecdef=true`, `search_path=public` pinned, ACL `authenticated | service_role` (anon revoked). Must stay authenticated-executable because the RLS policies invoke it (revoking would break RLS — the leadsignal 2026-07-01 lesson).
- Trigger fns `enforce_lead_request_limits`, `wow_lower_email` both carry pinned `search_path`.

### Rate-limit backstop — VERIFIED CLEAN

- `lead_requests` rate limits are DB-enforced, so they hold on ANY path incl. raw PostgREST: `requested_count between 1 and 25` is a column CHECK constraint (unbypassable); max-3-pending / max-10-per-hour is a `BEFORE INSERT` trigger (`enforce_lead_request_limits`) raising `check_violation`. A user cannot bypass by hitting PostgREST directly.

### `get_advisors` (security) — nothing actionable

Two lints, both expected/benign:
- `rls_enabled_no_policy` on `allowed_emails` (INFO) — **intentional** deny-all so it isn't enumerable. Not a finding.
- `authenticated_security_definer_function_executable` on `email_is_allowed()` (WARN) — see P3-1.

### P3 — backlog

#### [P3-1] `email_is_allowed()` executable by `authenticated` via `/rest/v1/rpc`
- **Where:** live `proacl`, advisor lint 0029.
- **What:** A SECURITY DEFINER function callable by any authenticated token.
- **Why it matters:** Minimal. It returns only the CALLER's own allow-status (reads `auth.jwt()->>'email'`) — zero enumeration of other emails. It MUST stay authenticated-executable because the RLS policies call it; revoking breaks RLS (exact precedent: leadsignal `current_org_id` 2026-07-01 ruled-out false-positive). Accepted pattern.
- **Fix:** none required. Documented as accepted hygiene.
- **Effort:** XS (no-op).

#### [P3-2] Confirm Supabase Auth Redirect-URL allowlist + bootstrap allowlist email
- **Where:** Supabase dashboard (not verifiable from MCP) + `0002` seed / live `allowed_emails`.
- **What:** (a) The dashboard Auth "Redirect URLs" allowlist must contain NO wildcard — a wildcard widens the blast radius of any residual redirect issue from the Supabase side (the in-code open-redirect guard is already fixed and confirmed). (b) The only allowlist row live is `astanwa@gmail.com`, seeded as "CONFIRM or REPLACE with the real Google login email." Kenneth must confirm this is his real Google login (or add it) BEFORE OAuth goes live, or he locks himself out / lets an unintended account in.
- **Fix:** Verify no wildcard redirect URL; confirm/replace the bootstrap email. Operational, pre-OAuth.
- **Effort:** XS.

## Not checked

- Real Google OAuth end-to-end (not wired yet — the merge precondition). The callback code path is verified statically + the allowlist gate is proven; the OAuth exchange itself is standard Supabase and unchanged.
- Dependency CVE sweep / `next` version — unchanged from the 2026-07-08 baseline (next@15.5.20, CVE-2025-29927 patched; postcss<8.5.10 = build-tooling false-positive, do NOT `audit fix --force`).
- Supabase dashboard-only config (redirect-URL allowlist wildcard) — flagged as P3-2 for Kenneth to eyeball.
- The off-box fulfiller (`bin/wow-lead-fulfiller.js` in the JARVIS repo) — out of this branch's scope; it runs service-role and must never share a process with untrusted-web-content ingestion (trifecta). Recommend a dedicated pass on the fulfiller before it runs on a cron.

## For Vision (knowledge-gap topics)

None. The implementation is correct on every axis; findings are accepted-hygiene/operational, not conceptual gaps. Stark applied the prior audit's lessons (legacy-policy drop, service-role-only DEFINER, fail-closed allowlist) — the mental model is present.

## Next pass

Audit the off-box fulfiller (`bin/wow-lead-fulfiller.js` + `wow-fulfiller.ps1`) before its cron lands: verify it uses service-role only for the queue drain, never ingests untrusted web content in the same process that holds the service key, and validates `requested_count`/`criteria` as data. That's the one remaining unaudited surface in the WOW multi-tenant system.
