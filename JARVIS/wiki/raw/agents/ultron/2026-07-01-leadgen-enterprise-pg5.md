---
agent: ultron
mode: audit
surface: other
date: 2026-07-01
scope: PG-5 live RLS/tenant-isolation certification of LeadSignal (saas-lead-gen-enterprise) against the REAL Supabase project ixjjtdpfktrqjckmyptw — impersonated cross-tenant read/export/write tests + adjudication of 3 security WARN lints. Closes the loop the 2026-06-30 brief said SQL-inspection alone could not.
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 3
vision_topics: 1
top_finding: RLS tenant isolation PROVEN LIVE — user A sees only Org A's 50k, user B only Org B's 2k, cross-tenant read/export/insert/update/delete all blocked, anon blind, client-supplied org_id claim ignored (org derives from profiles row via auth.uid()). No 0003 migration: the suggested "revoke EXECUTE on current_org_id" is proven to BREAK RLS.
---

# LeadSignal (saas-lead-gen-enterprise) — PG-5 live isolation certification — 2026-07-01

## Verdict: GO

**GO to pitch this as a real, RLS-isolated, multi-tenant database.** The isolation is not asserted from migration SQL this time — it is proven against the live project with two seeded tenants, impersonating each as the non-privileged `authenticated` role. Every cross-tenant vector I tried was blocked at the Postgres layer, independent of the app. The three security WARN lints are all benign or intended; none warranted a hardening migration (and the one the task floated — revoking `current_org_id` EXECUTE — is provably wrong; it breaks RLS, see below).

This is the strongest form of the guarantee: even if the app had a bug, the database refuses cross-tenant access to any `authenticated` session. The only way to defeat it is to query with the service-role key (BYPASSRLS) — and I re-verified the app no longer does that on any user path (the prior P0-1 is fixed).

## Scope

- **Live DB certified:** project `ixjjtdpfktrqjckmyptw` (leadgen-enterprise, us-east-1). All queries via the Supabase MCP `execute_sql`/`get_advisors` against the real Postgres. Tables: `leads`, `lead_events`, `enrichment_jobs`, `orgs`, `profiles`.
- **Method:** created two temp `auth.users` + `profiles` rows (uidA→Org A, uidB→Org B — profiles.id is FK→auth.users, so the auth rows were required), then impersonated each tenant with `set local role authenticated; set local request.jwt.claims=…` inside transactions. Read tests, then offensive tests (cross-tenant insert/update/delete, claim spoofing, forged sub). Test fixtures deleted at the end — **profiles back to 0, seeded leads (52,000) and orgs (2) untouched.**
- **App re-verified (on-disk, `prod-gate` HEAD):** `lib/supabase/server.ts`, `lib/leads/supabaseStore.ts`, dependency resolution — to confirm the DB guarantee is actually reached in production (i.e. the app uses the RLS client, not service-role).
- **Not in scope:** the Next.js auth/magic-link UX end-to-end (verified it exists — `app/auth/callback`, `signout`, `middleware.ts` — not exercised through a browser); rate-limiting on AI/enrich calls; the Auth dashboard config beyond what `get_advisors` surfaces; front-end XSS.

`execute_sql` runs as `postgres` (BYPASSRLS=true), so RLS only engages under an explicit `set local role authenticated`. Confirmed `anon`/`authenticated` have `rolbypassrls=false`; `service_role`/`postgres` have it true. Every isolation result below was produced under the `authenticated` role — RLS genuinely active, not a postgres artifact.

## Threat model

Real product now (paying B2B tenants, leads = the asset). Adversaries: (1) a live tenant who logs in and tries to read/export another client's leads — the unrecoverable breach class for a lead-gen product; (2) a tenant crafting a forged JWT claim (`org_id`) to widen scope; (3) anon / unauthenticated PostgREST hits scanning the REST API. Not modeled: a leaked service-role key (that's a secrets-hygiene problem, out of this pass — but noted: service-role bypasses everything below, guard it).

## Findings

No P0 / P1 / P2. The database enforces tenant isolation correctly. Three P3 hygiene items below; all optional, none block the pitch.

### Live isolation test results (the certification)

| Test | Acting as | Result | Pass |
|---|---|---|---|
| `count(*) leads` | user A (Org A) | 50,000 | ✅ only Org A |
| filtered read of Org B ids | user A | 0 | ✅ |
| `count(*) leads` | user B (Org B) | 2,000 | ✅ only Org B |
| filtered read of Org A ids | user B | 0 | ✅ |
| `orgs` / `profiles` visible | user A / B | 1 / 1 each | ✅ own row only |
| `count(*) leads` | **anon** | 0 (`current_org_id()`=NULL) | ✅ blind |
| INSERT lead tagged Org B | user A | `ERROR 42501 new row violates RLS` | ✅ WITH CHECK blocks |
| UPDATE own lead → re-tag Org B (exfil-by-move) | user A | `ERROR 42501 new row violates RLS` | ✅ blocked |
| UPDATE / DELETE Org B rows | user A | 0 rows / 0 rows | ✅ USING blocks (silent no-op) |
| **Forged `org_id` claim** for Org B in JWT | user A | `current_org_id()` still = Org A, Org B leaked = 0 | ✅ claim ignored |
| Forged `sub` (no profile) | fake uid | `current_org_id()`=NULL, sees nothing | ✅ |

The forged-claim test is the one that matters most: `current_org_id()` is `select org_id from public.profiles where id = auth.uid()` — it reads the **profiles row keyed to the JWT `sub`**, never a client-supplied `org_id` claim. I injected `"org_id":"<Org B>"` into the claims as user A; it was ignored entirely. Combined with `profiles` having **no INSERT policy** (only `bootstrap_org`, a SECURITY DEFINER keyed to the caller's own `auth.uid()`, can create a profile), a tenant cannot self-map to another org. Export uses the exact same `serverClient()` + filter path as read, so the export result is identical to the read result above — no separate export leak.

### WARN lint adjudication — 0 fixed, 3 justified. No `0003_harden_definer` applied.

**[Lint 2+3a] `current_org_id()` EXECUTE-able by anon/authenticated — JUSTIFIED (benign, and revoking is HARMFUL).**
I tested the task's proposed fix live: `revoke execute on function current_org_id() from anon, authenticated, public` inside a rolled-back transaction, then queried `leads` as `authenticated`. Result: **`ERROR 42501 permission denied for function current_org_id`** — the query failed. RLS policy expressions are evaluated as the *querying* role, and every policy on every table calls `current_org_id()`; strip that role's EXECUTE and RLS stops evaluating (fails closed to an error, not a leak, but the app is fully broken). So the "safe one-liner revoke" is not safe — it disables the product. Kept as-is. The exposure is nil regardless: calling `current_org_id()` directly via `/rest/v1/rpc/current_org_id` returns only the caller's *own* org_id (NULL for anon) — a value they already possess. It also *must* stay SECURITY DEFINER (it reads `profiles`, which is itself RLS-gated by `current_org_id()` — INVOKER would recurse/deadlock). Verdict: correct as built.

**[Lint 3b] `bootstrap_org(text)` EXECUTE-able by authenticated — JUSTIFIED (intended, not abusable).** This is the first-login bootstrap RPC. Verified from the live function body: requires `auth.uid()` (raises if anon — and the grant is `authenticated` + `service_role` only, correctly **not** anon/PUBLIC); **idempotent** (returns the existing org if a profile already exists — a tenant cannot re-bootstrap to switch orgs); creates exactly one org + one profile for the caller keyed to their own uid; reads email from `auth.users`, not client input; `org_name` is only the cosmetic display name of the *new* org. Cannot be used to join or read an existing org. Correct as built.

**[Lint 1] `pg_trgm` in `public` schema — JUSTIFIED / defer (P3-1 below).** Confirmed live. Benign: trgm functions operate on caller-supplied text, read no app data, bypass no RLS. Best-practice is a dedicated `extensions` schema, but `alter extension pg_trgm set schema extensions` relocates the operator classes that the GIN indexes on `leads(company/dm_name)` depend on — a real rebuild/search-path risk on a 50k table for zero security gain. Do it as scheduled hygiene, not under a pitch deadline.

**[Bonus lint, out of DB-isolation scope] `auth_leaked_password_protection` disabled.** `get_advisors` also flagged HIBP leaked-password checking is off. Moot if the app is magic-link-only (the code path suggests it is — `app/auth/callback`). If password login is ever enabled, turn this on in the Auth dashboard. Noted, not a blocker.

### P3 — backlog (hygiene, none block the pitch)

#### [P3-1] `pg_trgm` in `public` schema
- **Fix:** when there's time to rebuild indexes: create an `extensions` schema, `alter extension pg_trgm set schema extensions`, ensure `authenticated`/`anon` have `USAGE`, verify the `%`/ilike trigram path + GIN indexes still resolve. **Effort:** S (but needs an index-rebuild verification window).

#### [P3-2] Policies target role `public`, not `authenticated`
- **Where:** all 11 policies use `TO public` (via `{public}` in `pg_policies`).
- **What:** harmless today because `current_org_id()` returns NULL for anon so anon matches zero rows (proven above). Scoping policies `TO authenticated` is a cleaner posture (anon never even evaluates them) and documents intent. **Effort:** XS. Optional.

#### [P3-3] Enable leaked-password protection if password auth is used
- Auth dashboard toggle (HIBP). No-op if magic-link-only. **Effort:** XS.

## What's clean (verified live / on-disk, not assumed)

- **DB isolation proven** for read, export, insert, update, delete, and claim-spoofing across two real tenants (table above). All 5 tables `relrowsecurity=true`.
- **Policy shape correct per table:** `leads` full CRUD org-scoped (USING + WITH CHECK); `lead_events` SELECT+INSERT only (append-only, no update/delete — correct); `enrichment_jobs` SELECT/INSERT/UPDATE org-scoped; `orgs` SELECT `id=current_org_id()`; `profiles` SELECT org-scoped + UPDATE-self `id=auth.uid()`, **no INSERT policy** (self-mapping blocked).
- **`current_org_id()`** = profiles lookup by `auth.uid()`, STABLE SECURITY DEFINER, `search_path=public` pinned. **`bootstrap_org()`** idempotent, auth-gated, caller-scoped, `search_path=public` pinned.
- **App reaches the DB guarantee (prior P0-1 fixed):** `supabaseStore.ts` uses `serverClient()` (anon key `NEXT_PUBLIC_SUPABASE_ANON_KEY` + cookie JWT via `@supabase/ssr` → `authenticated` role) on every method; `serviceClient()` (service-role, BYPASSRLS) is imported only in `scripts/seed.ts`. Explicit `.eq("org_id")` belt present in `applyFilters`/`getById`/`stats` as defense-in-depth over the now-proven RLS.
- **Prior P2-1 fixed:** `sanitizeNeedle()` strips PostgREST grammar chars (`,.():*"\`) and escapes LIKE wildcards before the `.or()` interpolation.
- **Prior P1-2 fixed:** `@supabase/auth-js` resolves to **2.72.0** (> 2.69.1) via `supabase-js@2.58.0` — GHSA-8r88-6cj9-9fh5 patched. Now that auth is live, this path is safe.

## Not checked / still required before Kenneth fully relies on it

1. **Service-role key custody.** Everything above is defeated by anyone holding `SUPABASE_SERVICE_ROLE_KEY` (BYPASSRLS). Confirm it lives only in the server env of the deploy host (never `NEXT_PUBLIC_*`, never in the client bundle, never in git) and is scoped to seed/admin. Prior brief verified the *code* keeps it server-only; verify the *deploy env* the same way, and that seed is not run against prod with a shared key.
2. **End-to-end auth UX** (magic-link login → first-login `bootstrap_org` → session cookie → RLS) was not click-tested in a browser; I certified the DB layer and the client wiring statically. Worth one real login smoke test before the pitch demo runs on live data.
3. **`profiles` has no INSERT policy — confirm no code path other than `bootstrap_org` inserts profiles** (a future admin/invite flow using `serverClient` would silently fail; using `serviceClient` would bypass the org check — keep profile creation inside the SECURITY DEFINER RPC).
4. **Rate-limiting** on `/api/enrich` (partner-API budget + abuse) — per-user, not per-IP — is not part of this isolation pass; flagged for a separate look before scale.
5. P3-1/P3-2/P3-3 are optional and can trail the pitch.

## For Vision (knowledge-gap topic)

One genuine, non-obvious model gap surfaced by the live test — it directly contradicts the naive lint remediation, so Stark/Kenneth would otherwise "fix" it and break production:

- Why RLS policy expressions require the *querying* role to hold EXECUTE on any function they reference (policies evaluate as the caller, not the definer), so revoking EXECUTE on a SECURITY-DEFINER RLS-helper like `current_org_id()` fails the whole query closed rather than hardening it — and why such helpers must be DEFINER + retain caller EXECUTE to work at all  [ultron other 2026-07-01 P3]

## Next pass

- One browser-level login smoke test on the live project (magic-link → bootstrap → scoped dashboard) to certify the auth UX end-to-end, closing item #2.
- Verify service-role key custody in the actual deploy environment (item #1) — the single remaining way to defeat the proven isolation.
