---
agent: ultron
mode: audit
surface: other
date: 2026-07-11
scope: Rev Engine Neon Postgres backend (LEADS_BACKEND=neon) — app-level org-scoped tenant boundary replacing Supabase RLS. commit 937dd27 on master, saas-lead-gen-enterprise. Files: lib/leads/{neon-sql,neonStore,backend,persist-types}.ts, scripts/{neon-schema.sql,neon-migrate.ts}, refactor of store.ts/supabaseStore.ts/localStore.ts + enrich routes. Read-only audit; migration NOT run, live Neon DB untouched.
p0_count: 0
p1_count: 0
p2_count: 1
p3_count: 1
vision_topics: 1
top_finding: resolveOrgId(null) → DEFAULT_ORG_ID fails OPEN (silent shared-tenant fallback). Safe in today's single-tenant reality; becomes a P0-class silent cross-tenant merge the instant per-request org auth is wired to Neon. Must fail closed before multi-tenant.
---

# Rev Engine Neon backend: security audit — 2026-07-11

## Scope

The new third lead-store backend (`LEADS_BACKEND=neon`) on `@neondatabase/serverless@1.0.2`, which **replaces the database-enforced tenant boundary** (Supabase RLS + `current_org_id()`, certified clean 2026-07-01) with an **application-level SQL boundary**: every read and write must carry `org_id = $1`. Audited the security core (`neon-sql.ts` pure builders + mappers), the executor (`neonStore.ts`), dispatch (`backend.ts`), persist types, the ported schema (`neon-schema.sql`), the migration runner (`neon-migrate.ts`), the persist refactor of the Supabase/local stores, and the enrich-route rewiring. **Read-only: the migration was not run and the live Neon DB was not touched.**

Because Neon has **no RLS, no JWT `current_org_id()`, no Supabase auth**, a single read/write path missing its `org_id` predicate is an immediate cross-tenant leak with no database backstop. Audited as the crown jewel.

## Threat model

- **A tenant (or an attacker with a valid session) trying to read/write another org's leads** — the core risk now that the DB has no RLS net. Any un-scoped SQL path = breach.
- **An attacker probing the enrich/leads/export API** with crafted query params (search needle, sort, filters, or an injected `orgId`) — trying SQL injection or to pivot the org scope.
- **Accidental exposure** — `DATABASE_URL` (a full-privilege Postgres connection string, far more powerful than a scoped anon key) leaking into the client bundle or git.
- Not in scope: nation-state, Neon-platform compromise.

## Findings

Zero P0/P1. One P2 (latent, gates the multi-tenant transition), one P3 (posture + regression-guard). The four hardest asks — every path org-scoped, org_id provenance, SQL injection, DATABASE_URL handling — plus schema fidelity and no-regression, all came back clean. Evidence below.

### Verified — tenant isolation: every path org-scoped — CLEAN

Walked every builder in `neon-sql.ts`:

**Reads** — `org_id` is bound `$1` and present in the WHERE on every statement:
- `buildWhere` seeds `clauses = ["org_id = $1"]` (neon-sql.ts:54) before any optional filter → `buildQuerySql` rows/count both inherit it; `totalAll` is `WHERE org_id = $1` (line 94).
- `buildGetByIdSql` → `WHERE id = $1 AND org_id = $2` (line 100).
- `buildStatsSql` — all six statements (total/phone/email/month/each byStatus/recentJobs) carry `org_id = $1` (lines 117-125).
- `buildDedupeSelect` → `WHERE org_id = $1 AND domain = ANY($2)` (line 253).

**Writes** — `org_id` set from the resolved `org` arg, never inferred:
- `mapQualifiedRow`/`mapDisqualifiedRow` set `org_id: org` (lines 152, 193); the row is inserted via `buildBulkInsert` whose column list is the fixed `LEAD_INSERT_COLUMNS` constant (includes `org_id`).
- `buildJobInsert` binds `org` as `$2`; `buildJobUpdate` scopes the WHERE `id = $4 AND org_id = $5` (line 286) — the audit-row update can't touch another org's job.
- `buildEventsInsert` writes `org_id` as a per-row value, set by `neonStore` to the resolved `org` (neonStore.ts:195).

`neonStore.ts` confirms every public method resolves org first and threads it: `query` (63), `getById` (80), `exportCsv` (86), `stats` (99), `persistFunnelResults` (136). **No builder can emit SQL without an `org_id` predicate (reads) or an `org_id` column value (writes).** No escape path found.

### Verified — org_id provenance: session only, never client — CLEAN

`org_id` always derives from `resolveOrgId(sessionOrg)`:
- **Writes:** both enrich routes pass `orgId: auth.orgId` (route.ts:111, batch/route.ts:136) — `auth` is `requireApiAuth()`, session-derived; the request body is never read for org. The route gate `canPersist = backend==="supabase" ? !!auth.orgId : backend==="neon"` preserves the Supabase session-org requirement.
- **Reads:** the client-boundary parser `parseQuery(sp)` (store.ts:51-85) **does not read an `orgId` param at all** — a client cannot inject `?orgId=...`. The read Server Components set it from the server session: `getSessionOrgId()` → `store.query({..., orgId})` (leads/page.tsx:12-15), `store.getById(id, orgId)` (leads/[id]/page.tsx:14-15), `store.stats(orgId)` (page.tsx:17-18). Client-controlled org scoping is structurally impossible.

**[P2-1] `resolveOrgId(null)` fails OPEN to a shared `DEFAULT_ORG_ID`** — the one real finding, see below.

### [P2-1] DEFAULT_ORG_ID fail-open fallback (latent — gates multi-tenant)
- **Where:** `lib/leads/neon-sql.ts:22-28` (`resolveOrgId`), reached by every read + write in `neonStore.ts`.
- **What:** When the session org is null/empty, `resolveOrgId` returns a fixed server-side `DEFAULT_ORG_ID` (`00000000-…-0001`) rather than failing closed. Every statement then silently scopes to that one shared tenant.
- **Why it matters:** In **today's single-tenant Neon reality this is safe** — no per-request org auth is wired (`authRequired()` false → `getSessionOrgId()`/`auth.orgId` always null), so there is exactly one tenant and `DEFAULT_ORG_ID` *is* that tenant; no cross-tenant surface exists. **But this changes the failure mode from the certified Supabase path.** On Supabase a null org fails **closed** (`persistFunnelResults` returns `{0,0}` on `!orgId`, `requireApiAuth` 403s, RLS denies). On Neon a null org fails **open** into the shared default tenant. The moment per-request org auth is wired for multi-tenant Neon, any authenticated session whose org lookup returns null (un-provisioned user, misconfigured profile, lookup race, a bug) would **silently read from and write into the shared DEFAULT tenant** — a cross-tenant merge/leak, the exact breach class certified closed on Supabase. Not reachable with a real multi-tenant session today (none exists), so P2 now — but **P0-class the instant multi-tenant lands.**
- **Fix:** Before wiring per-request org auth to Neon, make `resolveOrgId` fail closed: `if (!v) { if (authRequired()) throw new Error("no org in session"); return DEFAULT_ORG_ID; }` — i.e. keep the `DEFAULT_ORG_ID` fallback reachable **only** behind an explicit single-tenant flag (`!authRequired()` / `SINGLE_TENANT=1`), and throw (or have the store refuse to execute) on a null org once auth is on. Zero SQL change; the `$1` binding is already there.
- **Effort:** XS. **Gate: this must land before any multi-tenant / per-request-org-auth enablement on Neon — not before the single-tenant ship.**

### Verified — SQL injection — CLEAN

No user/query input is ever string-interpolated into SQL text on any path:
- **All values are bound `$N`** — org, status, verified, industry, scoreMin/Max, search needle, limit/offset, every insert value, jsonb params. The `$N` indices are computed from `params.length` (integers), never from input.
- **Identifiers come only from fixed allowlists in-file:** `SORT_COLUMNS[q.sort] ?? "score"` (an out-of-allowlist sort falls back to `score`, never reaches text; and `parseQuery` already clamps `sort` to the 6 valid keys), `dir` is the literal `"ASC"`/`"DESC"`, the table is the typed literal `"leads"`, and `buildBulkInsert`/`buildEventsInsert` column identifiers are the fixed `LEAD_INSERT_COLUMNS` constant / hardcoded names — `neonStore` always passes the constant, never a dynamic list.
- **Search needle:** `escapeLike` neutralizes `\ % _` (neon-sql.ts:47-49) **and** the needle is bound as a `$N` parameter (line 70) — double-safe (escapeLike only fixes LIKE wildcard semantics; the value never touches SQL text).
- **The injection fixture** `ac'me%_ "; drop table leads; --` proves the property on the paths where input reaches SQL: as a search needle it is escaped + bound (never in text); as a `company`/`dm_name` row value it is a bound insert param. Those are the *only* paths user/query input can travel — sort/dir/columns/table are allowlisted, everything else is a bound value. So the fixture is representative, not merely local: **there is no string concatenation of user or query input into SQL text anywhere in `neon-sql.ts` / `neonStore.ts`.** The driver call is `db().query(text, params)` — parameterized (neonStore.ts:56).

### Verified — DATABASE_URL handling — CLEAN

`DATABASE_URL` is referenced only server-side: `backend.ts` (presence check for dispatch), `neonStore.ts:47` (`process.env.DATABASE_URL`, inside a `server-only` module), and `store.ts` comments. **Zero `NEXT_PUBLIC`, zero client/`.tsx` references** (grep-confirmed). Both `.env.local` and `.env` are gitignored (`git check-ignore` HIT). `neon-migrate.ts` loads it from `.env.local` locally only (a standalone tsx script, never bundled). The connection string never reaches the client bundle. Note for Kenneth: `DATABASE_URL` is a **full-privilege** Postgres credential (no RLS, no scoping) — strictly more dangerous than the Supabase anon key if ever leaked; the handling here is correct, keep it that way (never log it, never `NEXT_PUBLIC`).

### Verified — schema fidelity (`neon-schema.sql`) — CLEAN

Faithful plain-Postgres port of 0001+0003+0004 with the Supabase auth/RLS/`current_org_id` bits intentionally dropped (not a mistaken column drop):
- **`leads`:** all 30 `LEAD_INSERT_COLUMNS` present with correct types + the funnel columns (owner_*, firmographic_confidence, est_*, disqualified_*); CHECK constraints match (score 0-100, status enum, firmographic_confidence enum, disqualified_stage enum). `org_id uuid not null` + indexed (`leads_org_idx` + five composite `org_id`-leading indexes) + the unique dedupe index `(org_id, lower(company), domain)` from 0003. `pg_trgm` + gin trigram indexes for the search.
- **`enrichment_jobs`:** id/org_id/provider/status(enum)/requested/returned/verified/params jsonb/started_at/finished_at — matches what `buildJobInsert`/`buildJobUpdate` write; org-indexed.
- **`lead_events`:** id/lead_id (FK→leads ON DELETE CASCADE)/org_id/event/payload jsonb/created_at — matches `buildEventsInsert`; org-indexed.
- Nothing the app reads or writes is missing from the schema. No lead-UPDATE path exists in the store interface (query/getById/exportCsv/stats/persistFunnelResults are the only methods; persist is INSERT-only), so the absence of an `updated_at` auto-update trigger is not a dependency gap.

### Verified — no regression to Supabase/local backends — CLEAN

The persist refactor moved the route's inline persist logic into `supabaseStore.persistFunnelResults`, **behavior-identical**: it runs through `serverClient()` (anon + caller session — `serviceClient()` is explicitly NOT imported, header comment lines 6-10 + line 189), `org_id = input.orgId` is session-derived and guarded `if (!orgId) return {0,0}` (line 184), every insert carries `org_id: orgId` (199/252/289/317), and the RLS `WITH CHECK (org_id = current_org_id())` remains the primary boundary with the `.eq("org_id")` belt preserved on reads. This is the same construct certified clean 2026-07-03 — the certified RLS path is unchanged, just relocated. `chooseBackend` adds the neon dispatch without altering the supabase/local branches. `localStore` persist is a read-only no-op (interface-documented).

### [P3-1] No database-level tenant backstop (inherent to Neon) + add a "no builder emits un-scoped SQL" regression assertion
- **Where:** architectural — `lib/leads/neon-sql.ts` is now the sole tenant boundary.
- **What:** On Supabase, an app bug that dropped the `org_id` filter was still caught by RLS. On Neon there is no such net — the same bug is an immediate cross-tenant leak.
- **Why it matters:** Low today (the boundary is correctly implemented, pure, and offline-tested), but the blast radius of a future regression is maximal. The strong mitigation already in place is the centralization: every statement is built in one pure, tested module.
- **Fix:** Extend the test suite from "org-scoping on every read" to a **structural invariant assertion**: every exported read builder's `.text` must contain `org_id = $` and every write mapper must set an `org_id` key — a fast regression guard so a future un-scoped builder fails CI, not production. Consider a periodic 2-tenant live round-trip test once the schema exists (see Not checked). Accept the no-RLS posture as the deliberate Neon tradeoff.
- **Effort:** S.

## Not checked

- **Live-DB round-trip is unverified — the schema has not been created** (`neon-migrate.ts` is held for Kenneth; the audit did not run it or touch the live Neon DB). So org-isolation is proven **by code inspection of the pure builders + the offline tests**, NOT by an impersonated 2-tenant read/write/export test against a real Neon instance (the way the Supabase RLS cert was proven live on 2026-07-01). Before multi-tenant Neon ships, seed 2 orgs and run the cross-tenant read/write/export/dedupe matrix live — same bar as the Supabase PG-5 cert.
- **`@neondatabase/serverless@1.0.2` internals** — pin verified (exact, official `registry.npmjs.org` tarball, the legitimate Neon driver), but the driver's own parameterization was trusted, not source-audited; the `db().query(text, params)` contract is standard parameterized-query usage.
- **The leads-table UI render sink** for owner/evidence fields — carried over from the funnel brief (`2026-07-11-rev-engine-funnel.md`), unaffected by this backend and still worth the one-grep next pass.

## For Vision (knowledge-gap topics)

The root pattern — moving a tenant boundary from a **database-enforced** guarantee (RLS/`current_org_id`) to an **application-enforced** one — is a genuine mental-model area Kenneth will hit again (any non-Supabase Postgres, any raw-SQL service). The specific trap here (fail-**open** default-tenant fallback vs. the fail-**closed** RLS behavior it replaced) is exactly the kind of subtle regression worth internalizing:

- App-level multi-tenancy on raw Postgres (no RLS): why the null-tenant path must fail CLOSED, the "every query carries the tenant predicate" invariant and how to enforce it structurally (centralized parameterized builders + a CI assertion), and how this failure mode differs from RLS's database-level backstop.  [ultron rev-engine-neon 2026-07-11 P2]

## Next pass

Two, both pre-multi-tenant: (1) land the `resolveOrgId` fail-closed guard (P2-1) and the structural org-scoping CI assertion (P3-1); (2) once `neon-migrate.ts` is run, do a live 2-tenant isolation cert on the real Neon instance — the code is clean but the boundary has never executed against a database.
