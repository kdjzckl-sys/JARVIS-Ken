---
agent: vision
query: App-level multi-tenancy on raw Postgres (no RLS) — why the null-tenant path must fail closed rather than fall back to a shared DEFAULT_ORG_ID, and the honest design space (app scoping vs schema-per-tenant vs db-per-tenant vs RLS+session GUC) on Neon-hosted Postgres
date: 2026-08-06
mode: concept
domain: secure-coding
top_finding: The DEFAULT_ORG_ID fallback is dangerous specifically because the sentinel lives in the same value space as real tenants — a resolution failure becomes indistinguishable from a successful resolution one stack frame later, which is why no downstream check can catch it. And the "Neon has no RLS" premise the Rev Engine architecture rests on is false: Neon runs stock Postgres RLS, and the Neon-official `sql.transaction([set_config('request.jwt.claims', c, true), ...])` pattern gives a per-request GUC over the same HTTP driver Kenneth already ships. The real Neon trap is different and unmentioned in the audit — `neondb_owner` OWNS the tables, and Postgres table owners bypass RLS unless `FORCE ROW LEVEL SECURITY` is set, so a naive RLS rollout on the existing DATABASE_URL would be a silent no-op.
applies_to: [auctus, alt-ego, jarvis, general]
connects_to: [supabase-rls, supabase-auth-model, propsignal-ai, alt-ego, auctus-systems-and-ops, supabase, jarvis]
---

VERIFY: (1) **Neon supports stock Postgres RLS with a per-transaction GUC over the HTTP serverless driver** — this contradicts the architectural premise in Ultron's 2026-07-11 brief ("Neon has no RLS") and changes the P3 recommendation from "accept no backstop" to "you can have the backstop." (2) **`neondb_owner` owns the tables it creates, and Postgres table owners bypass RLS unless `ALTER TABLE ... FORCE ROW LEVEL SECURITY`** — so enabling RLS on the existing `DATABASE_URL` without either FORCE or a separate non-owner app role is a no-op that *looks* like a control. (3) Whether `neondb_owner` additionally carries the `BYPASSRLS` attribute directly (vs. only inheriting membership in `neon_superuser`, which holds it) is **unresolved** — see Where we're uncertain for the one-line query that settles it.

---

# App-level multi-tenancy on raw Postgres: fail-closed tenant resolution

## Mode

**concept** — this is craft Kenneth is learning from a real finding (Ultron P2/P3, leadsignal Neon backend, 2026-07-11) that he will hit again on every non-Supabase Postgres surface. Concept mode fits: the principle, the mechanics, the honest design space, the canonical references, and how it lands on code he ships. It carries dossier density on Neon's actual capabilities, because the whole architectural decision turns on a capability claim I could not accept second-hand.

## Answer

`resolveOrgId(null) → DEFAULT_ORG_ID` is a textbook **fail-open** (CWE-636) built on an **insecure default** (CWE-1188), and Saltzer & Schroeder named the class in 1975: base access decisions on permission rather than exclusion, because permission-based mistakes *"fail by refusing permission, a safe situation, since it will be quickly detected,"* while the alternative *"fail[s] by allowing access, a failure which may go unnoticed in normal use"* [1]. Ultron's proposed fix — throw when `authRequired()`, keep `DEFAULT_ORG_ID` only behind an explicit single-tenant flag — is correct and should land verbatim.

But the *reason* it's correct is sharper than "defaults are bad," and worth internalizing: **the sentinel occupies the same value space as legitimate tenants.** `'00000000-…-0001'` is a well-formed UUID that a valid org could hold. The instant `resolveOrgId` returns it, the information "authentication failed to produce a tenant" is destroyed — every downstream layer sees a perfectly ordinary org id and correctly scopes to it. No later check can recover the distinction, because there is nothing left to check. That's why this can't be patched at the query layer, the route layer, or with a test on the SQL text. It has to be fixed at the resolution boundary or not at all.

And the second thing: **the premise that Neon can't give you a database-level backstop is wrong.** Neon is stock Postgres; RLS works. Neon's own serverless-driver docs show the exact per-request pattern — `sql.transaction([sql\`SELECT set_config('request.jwt.claims', ${claims}, true)\`, sql\`SELECT * FROM my_table\`])` [9][10] — over the same HTTP driver Rev Engine already uses. The genuine Neon obstacle is one nobody named: `neondb_owner` **owns** the tables, and *"Table owners normally bypass row security"* [2][12] unless you set `FORCE ROW LEVEL SECURITY`. So the correct Neon posture is a separate non-owner `app_user` role plus FORCE — not "accept that there's no net."

## How it works

### 1. The fail-open shape, stated precisely

Every tenant resolution is a total or partial function. The choice of which determines the failure direction:

| Signature | Null session org | Consequence |
|---|---|---|
| `(string \| null) => string` | must fabricate a value | **fails open** — silent shared-tenant merge |
| `(string \| null) => never \| string` (throws) | request aborts | fails closed |
| `(string \| null) => Result<OrgId, AuthError>` | caller forced to handle | fails closed, statically |

TypeScript reported nothing wrong with the first row. **The type signature was the bug.** Declaring the return as `string` obligates the function to be total, and the only way to be total over a nullable input is to invent a value. The type system did exactly what it was told — it just wasn't told the right thing. This is the general lesson: a total function over a partial domain launders a failure into a value, and no amount of downstream type safety recovers it.

The same logic explains why the sentinel choice matters. If the fallback were a value **outside** the tenant value space — say a UUID guaranteed never to be assigned, enforced by a DB `CHECK (org_id <> '000…001')` — the fail-open would at least be *detectable* (every read returns zero rows, every write violates the constraint). It would degrade into a noisy denial rather than a silent merge. That's not the recommended fix; it's the illustration of why "in-band sentinel" is the load-bearing defect, not "default exists."

### 2. Where the fail-closed check has to live

Two rules, both from OWASP's Authorization Cheat Sheet [4]:

- *"The application must always make a decision, whether implicitly or explicitly, to either deny or permit the requested access"* — there is no neutral state. `resolveOrgId` returning a value **is** a permit decision, made by a function that has no authorization context and doesn't know it's making one.
- *"Exit Safely when Authorization Checks Fail"* — centralize the failure logic. In the Rev Engine shape, that means the throw belongs in `resolveOrgId` itself (one place, reached by all five `neonStore` methods), not replicated as `if (!org) return` at each call site. Ultron's fix is already in the right place.

The guard predicate matters too. `if (!v) { if (authRequired()) throw ...; return DEFAULT_ORG_ID; }` is right, but note the polarity: it permits the default when `authRequired()` is *false*. If `authRequired()` ever throws, returns `undefined`, or reads a missing env var and coerces falsy, the fallback re-opens. The stricter form inverts it to a positive assertion — `if (!v) { if (process.env.SINGLE_TENANT === "1") return DEFAULT_ORG_ID; throw new Error("no org in session"); }` — so the default requires an explicit, exact-match opt-in and every other state, including a misconfigured one, denies. Same pattern as the 2026-07-31 brief on positive-assertion gating: require affirmative clearance in a closed vocabulary.

### 3. The design space, honestly

Four ways to isolate tenants on Postgres. They differ in *where the boundary is enforced*, which is the only axis that matters for blast radius.

**(a) App-level scoping — every query carries `WHERE org_id = $1`.** What Rev Engine does. Cheapest, fastest, one schema, trivial cross-tenant analytics, no per-tenant migration fan-out. Cost: **the boundary is the correctness of every SQL string in the codebase.** Microsoft's guidance on the shared-table pattern is that it gives the highest tenant density and lowest cost, at the price of scale ceilings, noisy neighbours, and no per-tenant customization [5]. What it does *not* say — and what Ultron's P3 says correctly — is that a single dropped predicate is an immediate leak with no net. Ultron's mitigation (centralized pure builders, one module, `buildWhere` seeding `clauses = ["org_id = $1"]`) is the strongest version of this design. It is still a design where the boundary is a convention.

**(b) RLS on a shared table with a per-request session GUC.** The predicate moves into the planner, so it applies whether or not the app remembered. Postgres: *"If no policy exists for the table, a default-deny policy is used, meaning that no rows are visible or can be modified"* [2] — RLS's baseline is fail-closed, which is precisely the property the app-level path lost. Mechanics: set a transaction-local GUC, read it in the policy.

```sql
ALTER TABLE leads ENABLE ROW LEVEL SECURITY;
ALTER TABLE leads FORCE ROW LEVEL SECURITY;          -- else the owner bypasses [2][12]
CREATE POLICY leads_tenant ON leads
  USING      (org_id = current_setting('app.org_id', true)::uuid)
  WITH CHECK (org_id = current_setting('app.org_id', true)::uuid);
```

`current_setting(name, true)` returns NULL when unset rather than erroring [6]; the comparison then yields NULL, which is not `true`, and *"Rows for which the expression does not return true will not be processed"* [2]. **Unset GUC → zero rows, zero writes.** Fail-closed by construction. (Dropping the `true` makes it throw instead — also fail-closed, and arguably louder. Both are acceptable; `coalesce(current_setting(...), org_id::text)` is the fail-open trap to never write.)

Cost, stated fairly: (i) an extra round trip or a batched transaction per request; (ii) planner overhead — Microsoft flags that RLS *"might affect performance"* and may need additional indexes [11], and Kenneth's own [[supabase-rls]] brief already covers the `auth.uid()`-wrapping fix for the same class of issue; (iii) Microsoft's blunt observation that *"many multitenant solutions don't use row-level security because of those complexities"* [5]. It is more machinery. It is also the only option on this list that survives a bug in the app.

Scope limit worth being clear about: the GUC defends against **your own code**, not against an adversary with SQL execution as the app role. Postgres *"will accept a setting for any two-part parameter name"* [7], so anyone who can run arbitrary SQL as that role can just `SET app.org_id`. That's fine here — tenants never touch SQL — but it means this is a correctness backstop, not a containment boundary against a compromised app process. The JWT-verified variant (`pg_session_jwt`'s `auth.user_id()`, which validates against a JWK [8]) closes that gap; the raw-GUC variant does not.

**(c) Schema-per-tenant.** One schema per tenant, `search_path` switched per request. Real isolation without RLS complexity; Microsoft calls schema-based sharding *"ideal for ISVs deploying applications that can't undergo query modifications"* and sizes it at *"between 1 and 10,000 tenants"* [11]. Cost: migrations fan out across N schemas, cross-tenant reporting becomes a UNION problem, connection pooling gets awkward (`search_path` is session state, and Neon's pooler doesn't support session-level `SET` [3] — you'd need `SET LOCAL` inside a transaction, same as the GUC). Also carries a subtler injection surface: `search_path` manipulation is the mechanism behind the `SECURITY DEFINER` class Kenneth covered on 2026-06-20.

**(d) Database-per-tenant.** Maximum isolation, per-tenant encryption keys and backup policies possible, cleanest compliance story [5]. Cost: highest, and the operational load is the real killer — *"It's important to use automated deployment approaches when you provision databases for each tenant. Otherwise, the complexity of manually deploying and managing the databases becomes overwhelming"* [5]. For Rev Engine's tenant count this is over-engineering.

**Verdict for Kenneth's actual scale:** (a) + (b) together. Keep the centralized `org_id = $1` builders — they're already clean and they're the fast path — and add RLS underneath as the backstop. That's exactly the posture the certified Supabase path had ([[supabase-rls]] policy + the `.eq("org_id")` belt), and it's the posture the Neon migration silently dropped. Do not choose one; the whole point of the Supabase cert on 2026-07-01 was that two independent layers held.

### 4. What Neon actually supports — verified, not assumed

| Capability | Status on Neon | Source |
|---|---|---|
| Stock Postgres RLS (`ENABLE`/`FORCE ROW LEVEL SECURITY`, policies) | Yes — it's Postgres | [12][13] |
| Custom GUCs (`app.org_id`) | Yes — Postgres accepts any two-part name | [7] |
| Session-level `SET` on the **pooled** endpoint | **No** — PgBouncer `pool_mode=transaction`; `SET`/`RESET` listed unsupported | [3][14] |
| `SET LOCAL` / `set_config(..., is_local=true)` inside a transaction | Yes — transaction-scoped [6], and Neon documents the pattern itself | [9][10] |
| Per-request claims over the **HTTP** serverless driver | Yes — `sql.transaction([set_config(...), query])` | [9][10] |
| Interactive transactions / real session state | WebSocket `Pool`/`Client` only, not HTTP `neon()` | [9] |
| JWT-verified session identity in-database | Yes — `pg_session_jwt` exposes `auth.user_id()`/`auth.session()` | [8] |
| Non-owner application roles | Yes — Neon explicitly recommends least-privilege roles over `neon_superuser` | [16] |

Two operational consequences fall straight out of that table:

**The pooler forces `SET LOCAL`, and that's a gift.** Session-level `SET` is unsupported in transaction pooling [3][14], so the only workable pattern is transaction-scoped. Which is the pattern you'd want anyway — a session-level tenant GUC on a pooled connection is a cross-tenant leak waiting to happen, because the connection returns to the pool still carrying the last tenant's identity. Neon's pooler makes the dangerous version impossible. *(Nuance: the PgBouncer feature matrix marks `SET`/`RESET` as "Never" but doesn't mention `SET LOCAL` at all [14]; that `SET LOCAL` is safe under transaction pooling follows from its transaction-scoped semantics [15] and is corroborated by Neon shipping `set_config(..., true)` as their documented pattern [9][10] — it is not a direct quote from PgBouncer's docs. Flagged.)*

**The owner-bypass is the trap.** `neondb_owner` created the `leads` table, so it owns it, and *"Table owners normally bypass row security as well, though a table owner can choose to be subject to row security with `ALTER TABLE ... FORCE ROW LEVEL SECURITY`"* [2] — Neon's own docs repeat this [12]. If Kenneth enables RLS and keeps connecting as `neondb_owner` without FORCE, **every policy is silently inert.** He would have a control that reads correctly in the schema file, passes review, and enforces nothing. This is structurally identical to the 2026-06-30 P0 where the routing app read through the service-role client and bypassed every RLS policy — same failure class, second surface: *the boundary you think you have isn't the one enforcing.* The correct build is both belts: a dedicated non-owner `app_user` with `GRANT SELECT, INSERT, UPDATE, DELETE` and no ownership, **and** `FORCE ROW LEVEL SECURITY` on every tenant table.

### 5. Enforcing an invariant types can't express

The invariant is *"every SQL string this module emits contains an `org_id` predicate."* That's a property of a runtime string, not of a type. A branded `type OrgId = string & {__brand:'OrgId'}` forces every builder to *accept* an org id — genuinely useful, it makes "forgot to pass org" a compile error — but nothing in the type system forces the accepted value into the `WHERE` clause. A builder can take `OrgId` and ignore it. Three enforcement layers, weakest to strongest:

1. **Structural CI assertion** (Ultron's P3-1). For every exported read builder, assert `.text` contains `org_id = $`; for every write mapper, assert the row object has an `org_id` key. **Critical implementation detail: enumerate the builders by iterating the module's exports** (`Object.entries(await import('./neon-sql'))`, filter to functions), not from a hand-maintained array. A hand-listed array is itself a denylist — the next builder someone adds isn't on it, and the test passes green over an unscoped query. Iterating exports makes the *default* for a new builder "covered."
2. **Runtime chokepoint guard.** In `neonStore`'s single `db().query(text, params)` call, assert before execution: if `text` references a tenant table and lacks `org_id`, throw. This is the app-level reimplementation of what RLS does in the planner — one place, fails closed, and it catches the regression in production, not just in CI. Cheap (a regex per query, negligible against a network round trip). Given that Rev Engine already funnels 100% of SQL through one executor, this is the highest value-per-line item on the list.
3. **Live 2-tenant round-trip cert.** Seed two orgs, run the full read/write/export/dedupe/stats matrix as each, assert zero cross-visibility. This is the only layer that tests the boundary *as executed against a real database* rather than as inspected. Ultron correctly flagged that the Neon path has never met this bar while the Supabase path did (PG-5, 2026-07-01, where a forged `org_id` JWT claim was ignored because `current_org_id()` reads `profiles` by `auth.uid()`). Until this runs, the Neon isolation claim is code-inspection-grade, not cert-grade.

Note what tier 3 buys that 1 and 2 cannot: both structural checks verify that a predicate is *present*. Only the live test verifies it's *correct*. A builder emitting `WHERE org_id = $1` where `$1` is bound to the wrong variable passes the CI assertion and the runtime guard cleanly.

## How this applies to Kenneth's stack

**Rev Engine / leadsignal (Neon) — the live surface.** Ordered, with the gate:

1. **Land the `resolveOrgId` fail-closed guard now**, in the positive-assertion form (`SINGLE_TENANT === "1"` opt-in, throw otherwise). XS effort, zero SQL change, and it costs nothing today because the throw is unreachable while `authRequired()` is false. Doing it now means the multi-tenant switch-flip isn't also a security change.
2. **Add the runtime chokepoint guard in `neonStore`** (§5.2). Highest value per line given the existing single-executor architecture.
3. **Revisit the no-RLS decision before multi-tenant.** The audit accepted "no database-level backstop" as inherent to Neon. It isn't. Add `ENABLE` + **`FORCE ROW LEVEL SECURITY`** + a `current_setting('app.org_id', true)` policy on `leads`, `enrichment_jobs`, `lead_events`, wrap each `neonStore` call in `sql.transaction([set_config('app.org_id', org, true), ...])`, and connect as a **non-owner `app_user`**, not `neondb_owner`. That restores the exact two-layer posture the Supabase path was certified on. Budget it as S–M, not XS — the transaction wrapping touches all five store methods and RLS wants index review [11].
4. **Before flipping multi-tenant on: run the live 2-tenant cert.** Same bar as PG-5 on 2026-07-01. Code inspection is not a cert.
5. **Standing:** `DATABASE_URL` is a full-privilege credential and — if it's the default `neondb_owner` — it also **owns the tables**, which is a second privilege beyond "can read everything." Rotating to a least-privilege `app_user` for the application, reserving `neondb_owner` for migrations only, shrinks the leak blast radius and is what Neon themselves recommend [16].

**Alt. Ego (Supabase).** The transferable lesson is inverted: Alt. Ego's boundary is currently *only* RLS, and the 2026-06-29 prep found three tables with no migration and therefore no RLS at all. This brief's §5 argues the belt should exist on both sides — Alt. Ego wants the app-level `.eq("user_id"/"org_id")` belt **plus** the policy, so that a migration that fails to apply (the exact 2026-06-29 finding) doesn't leave the boundary at zero layers. Also directly applicable: the day Alt. Ego adds Brotherhood cohorts or any org/group scoping, `resolveOrgId`-equivalent code appears, and it must be born fail-closed.

**Auctus deliverables.** Any client system Kenneth builds on raw Postgres (Neon, RDS, self-hosted) inherits this exact question, and it's a credibility item — "which layer enforces tenant isolation, and what happens when tenant resolution returns null" is the question that separates a consultant from a vendor. The four-option table in §3 is directly reusable as a client-facing architecture doc.

**JARVIS.** Weaker but real: the same shape recurs wherever a resolver returns a fallback identity — the flag-answer relay, the agent bus, anything that resolves an agent/area from a request and has a "default" branch. The general rule to carry: **a resolver whose failure value is indistinguishable from a success value has no failure mode.**

## How this connects to the wiki

- **Strengthens:** `[[supabase-rls]]` — RLS's default-deny-with-no-policy [2] is precisely the property lost when the tenant boundary moved to app code; this brief supplies the "what it was protecting you from" half.
- **Strengthens:** `[[supabase-auth-model]]` — extends the session-org-provenance chain (`current_org_id()` reading `profiles` by `auth.uid()`, forged JWT claim ignored) to a non-Supabase Postgres, and shows what breaks when you drop the DB half.
- **Strengthens:** `[[propsignal-ai]]` — the 2026-05-22 finding that PropSignal was "functionally single-tenant because service_role bypasses RLS" and the 2026-06-30 P0 (service-role client bypassing every policy) are the same failure class as Neon's owner-bypass. Three instances now; this is a pattern, not three bugs.
- **Strengthens:** `[[alt-ego]]` — the two-layer posture argument applies directly to the pre-beta RLS migration gate.
- **Contradicts:** Ultron brief `2026-07-11-rev-engine-neon-backend` P3-1, which states Neon has "no RLS" as an inherent property and recommends accepting the no-backstop posture. Neon runs stock Postgres RLS [12][13] with a documented per-request GUC path over the driver already in use [9][10]. The backstop is available; the real obstacle is the owner-bypass, which the audit didn't surface. This should be reflected back into the Ultron brief's Next pass.
- **New page worth writing:** `[[fail-closed-tenant-resolution]]` — the resolver-returns-in-band-sentinel antipattern, the type-signature root cause, and the three enforcement tiers. Referenced by name (`[[fail-open-vs-fail-closed-auth]]`) in the 2026-06-30 channel-aware-authorization brief and still unwritten; this is the second brief that wants it.
- **New page worth writing:** `[[multi-tenant-isolation-postgres]]` — the four-option design-space table with the enforcement-locus axis, reusable for Auctus client architecture docs.
- **New entity stub worth writing:** `[[neon-postgres]]` — Neon capability/constraint sheet (pooler transaction mode, HTTP vs WebSocket driver, `neon_superuser`/`neondb_owner` privilege model, `pg_session_jwt`). Kenneth now runs three Postgres hosts and only Supabase has a page.

## Where we're uncertain

- **Does `neondb_owner` itself carry `BYPASSRLS`, or only membership in `neon_superuser`?** Neon documents `BYPASSRLS` as an attribute of `neon_superuser` (projects created after 2023-08-15) [16], and documents that project roles are granted membership in it [16][17]. But Postgres role *attributes* are not ordinary inheritable privileges — `BYPASSRLS` is described as something a role must be *"explicitly given"* [18], and (inference, from Postgres's `has_bypassrls_privilege()` reading `rolbypassrls` off the role's own catalog entry rather than walking membership) membership alone should not confer it without `SET ROLE`. **I could not settle this from docs.** One query settles it: `SELECT rolname, rolbypassrls, rolsuper FROM pg_authid WHERE rolname = current_user;` on the live Neon instance. **This does not change the recommendation** — the owner-bypass [2][12] makes `FORCE ROW LEVEL SECURITY` plus a non-owner app role mandatory regardless of how the BYPASSRLS question resolves.
- **`SET LOCAL` under PgBouncer transaction pooling** is not explicitly addressed in PgBouncer's feature matrix [14]; the safety argument is transaction-scope semantics [15] plus Neon shipping `set_config(..., true)` as their own documented pattern [9][10]. Strong but not a direct quote. Verify empirically before relying on it in production: two interleaved transactions on the pooled endpoint, assert no GUC bleed.
- **RLS performance cost on Rev Engine's actual query shapes is unmeasured.** Microsoft flags the general risk and the possible need for extra indexes [11]; the leads table already carries five composite `org_id`-leading indexes plus GIN trigram, which is favorable, but "favorable" is not a benchmark. Measure with `EXPLAIN (ANALYZE, BUFFERS)` before and after on the search + stats paths.
- **`@neondatabase/serverless` version drift.** Everything above is against Neon's current published docs (accessed 2026-08-06) and the pinned `1.0.2` driver. The `sql.transaction()` API surface is stable in 1.x but re-check on any major bump.
- **Neon RLS / "Neon Authorize" product status.** I found no deprecation notice on either the `pg_session_jwt` or RLS guide pages [8][12], and the tutorial content is current. But this is a fast-moving vendor surface; the *product wrapper* could change independently of the *Postgres capability*, which cannot. Depend on stock Postgres RLS + a raw GUC; treat `pg_session_jwt` as an optional upgrade rather than a foundation.
- **The claim that no downstream check can recover a fabricated tenant id** is an argument from the information available at each layer, not a formal result. It holds for the current code shape. It would not hold if the resolution carried a provenance tag alongside the value — which is itself an argument for the `Result<OrgId, AuthError>` signature.

## If Kenneth wants to push further

1. **Run the two verifications and settle the architecture in one sitting.** `SELECT rolname, rolbypassrls FROM pg_authid WHERE rolname = current_user;` plus a scratch-branch RLS spike: create a non-owner `app_user`, `ENABLE` + `FORCE` on a copy of `leads`, wrap one `neonStore.query` call in `sql.transaction([set_config('app.org_id', org, true), ...])`, and confirm (a) the policy fires, (b) an unset GUC returns zero rows, (c) the pooled endpoint doesn't bleed the GUC across transactions. Neon's branching makes this genuinely cheap — a throwaway branch, an hour, and the "no backstop on Neon" question is closed with measurement instead of inference. This is the single highest-value follow-up.
2. **A `[[fail-closed-tenant-resolution]]` audit sweep across all three backends.** Grep every resolver in leadsignal, PropSignal, WOW cockpit, and Alt. Ego for the shape `(X | null) => X` where X is an identity — org, user, tenant, agent, area. The Neon instance is the one Ultron found; the interesting question is how many others exist. That's a Vision-scopes-it, Ultron-executes-it handoff, and it's exactly the kind of pattern-to-sweep conversion the two agents are supposed to do together.

## Sources

Accessed 2026-08-06. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Saltzer & Schroeder, "The Protection of Information in Computer Systems" (1975), Basic Principles — Fail-safe defaults.** https://web.mit.edu/Saltzer/www/publications/protection/Basic.html — the canonical statement of permission-over-exclusion and the asymmetry of failure directions. Tier: **primary**.
2. **PostgreSQL Documentation — Row Security Policies (`ddl-rowsecurity`).** https://www.postgresql.org/docs/current/ddl-rowsecurity.html — default-deny with no policy; superuser/BYPASSRLS/table-owner bypass; `FORCE ROW LEVEL SECURITY`; permissive-OR vs restrictive-AND composition; "rows for which the expression does not return true will not be processed." Tier: **primary**.
3. **Neon Docs — Connection pooling.** https://neon.com/docs/connect/connection-pooling — PgBouncer `pool_mode=transaction`; explicit unsupported list including `SET`/`RESET`, `LISTEN`/`NOTIFY`, SQL-level `PREPARE`, session-level advisory locks; `max_client_conn=10000`. Tier: **primary**.
4. **OWASP Authorization Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html — "deny by default"; "Exit Safely when Authorization Checks Fail"; lookup-ID guessing; RBAC's poor fit for cross-organization access control. Tier: **primary**.
5. **Microsoft Azure Architecture Center — Architectural approaches for storage and data in multitenant solutions** (updated 2026-06-15). https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/approaches/storage-data — shared-database vs sharding vs database-per-tenant tradeoffs; RLS complexity caveat ("many multitenant solutions don't use row-level security because of those complexities"); table-based-isolation antipattern; automation requirement for per-tenant databases. Tier: **primary**.
6. **PostgreSQL Documentation — System Administration Functions.** https://www.postgresql.org/docs/current/functions-admin.html — `current_setting(name, missing_ok)` returns NULL rather than erroring when `missing_ok=true`; `set_config(name, value, is_local)` where `is_local=true` scopes to the current transaction. The mechanical basis of the fail-closed GUC policy. Tier: **primary**.
7. **PostgreSQL Documentation — Customized Options.** https://www.postgresql.org/docs/current/runtime-config-custom.html — "PostgreSQL will accept a setting for any two-part parameter name"; placeholder semantics. Establishes both that `app.org_id` works and that it is not an access-control boundary against SQL execution. Tier: **primary**.
8. **Neon Docs — The `pg_session_jwt` extension.** https://neon.com/docs/extensions/pg_session_jwt — JWK-validated JWTs exposing `auth.user_id()`, `auth.session()`, `auth.uid()` for RLS; explicit warning that in JWK-less fallback mode `request.jwt.claims` "is a regular Postgres parameter that can be modified by any database user." Tier: **primary**.
9. **Neon Docs — Neon serverless driver.** https://neon.com/docs/serverless/serverless-driver — HTTP one-shot vs WebSocket `Pool`/`Client`; `transaction()` for non-interactive multi-statement transactions; the `set_config('request.jwt.claims', ..., true)` example inside `sql.transaction([...])`. Tier: **primary**.
10. **Neon Docs — Run RLS queries.** https://neon.com/docs/guides/rls-query-execution — the per-request claims-injection pattern for driver and ORM paths. Tier: **primary**.
11. **Microsoft Azure Architecture Center — Guidance for using Azure Database for PostgreSQL in a multitenant solution** (updated 2026-07-07). https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/service/postgresql — RLS for shared-table tenant isolation plus its performance/index caveat; schema-based sharding sized at 1–10,000 tenants; tenant-context extensions. Tier: **primary**.
12. **Neon Docs — PostgreSQL Row-Level Security.** https://neon.com/postgresql/administration/row-level-security — Neon's own statement that superusers, `BYPASSRLS` roles, **and table owners** bypass RLS, and that `FORCE ROW LEVEL SECURITY` is the fix. Tier: **primary**.
13. **Neon Docs — Row-Level Security with Neon.** https://neon.com/docs/guides/row-level-security — RLS presented as an active, required feature for Data-API-exposed tables; no deprecation notice found. Tier: **primary**.
14. **PgBouncer — Feature matrix for pooling modes.** https://www.pgbouncer.org/features.html — `SET`/`RESET`, `LISTEN`, `PREPARE`/`DEALLOCATE`, session-level advisory locks marked "Never" under transaction pooling. Note: `SET LOCAL` is not addressed. Tier: **primary**.
15. **PostgreSQL Documentation — SET.** https://www.postgresql.org/docs/current/sql-set.html — "The effects of `SET LOCAL` last only till the end of the current transaction, whether committed or not"; outside a transaction block it "emits a warning and otherwise has no effect." Tier: **primary**.
16. **Neon Docs — Manage roles.** https://neon.com/docs/manage/roles — `neon_superuser` attributes: `CREATEDB`, `CREATEROLE`, `BYPASSRLS` (projects after 2023-08-15), `NOLOGIN`, `REPLICATION`; membership grants for console/API/CLI-created roles; recommendation to create least-privilege application roles. Tier: **primary**.
17. **Neon Docs — Manage database access.** https://neon.com/docs/manage/database-access — `neondb_owner` is assigned `neon_superuser`; "reserve neon_superuser roles for database administration tasks." Tier: **primary**.
18. **PostgreSQL Documentation — Role Attributes.** https://www.postgresql.org/docs/current/role-attributes.html — "A role must be explicitly given permission to bypass every row-level security (RLS) policy (except for superusers…)". Tier: **primary**.
19. **CWE-636: Not Failing Securely ('Failing Open').** https://cwe.mitre.org/data/definitions/636.html — "its design requires it to fall back to a state that is less secure than other options that are available"; "Intended access restrictions can be bypassed, which is often contradictory to what the product's administrator expects." Tier: **primary**.
20. **CWE-1188: Initialization of a Resource with an Insecure Default.** https://cwe.mitre.org/data/definitions/1188.html — the default-intended-to-be-changed-but-isn't shape. Tier: **primary**.
21. **Ultron audit brief — Rev Engine Neon backend, 2026-07-11** (leadsignal / saas-lead-gen-enterprise, master @937dd27). `JARVIS/wiki/raw/agents/ultron/2026-07-11-rev-engine-neon-backend.md` — the P2 (`resolveOrgId(null)` → `DEFAULT_ORG_ID` at `lib/leads/neon-sql.ts:22-28`), the P3 (no database-level backstop), and the clean-baseline evidence this brief builds on. Tier: **primary** (first-party source-code audit).
22. **Ultron audit brief — leadsignal PG-5 live RLS isolation cert, 2026-07-01.** `JARVIS/wiki/raw/agents/ultron/2026-07-01-leadgen-enterprise-pg5.md` — the two-seeded-tenant live cert with the forged-`org_id`-claim test; the bar the Neon path does not currently meet. Tier: **primary** (first-party).
23. **Vision brief — Designing fail-closed authorization gates over LLM-written data, 2026-07-31.** `JARVIS/wiki/raw/agents/vision/2026-07-31-fail-closed-gates-over-llm-written-data.md` — the positive-assertion-over-denylist polarity argument reused in §2. Tier: **primary** (first-party).

### Triangulation notes

- **"Neon supports stock Postgres RLS with per-request session context"**: triangulated across [12] (Neon's own RLS reference), [13] (Neon RLS guide, no deprecation), [9]+[10] (Neon-documented `set_config(..., true)` inside `sql.transaction()` over the HTTP driver), and [2]+[6]+[7] (the underlying Postgres mechanics that make it work independently of any Neon product wrapper). Four independent points, and the last one is the important one — even if Neon retired every branded RLS product tomorrow, the capability is Postgres's, not Neon's. **Directly contradicts** the "Neon has no RLS" premise in [21].
- **"Table owners bypass RLS unless FORCE"**: converges exactly across [2] (PostgreSQL upstream) and [12] (Neon restating it). No disagreement. Combined with [17] (`neondb_owner` owns the database and, by creation, its tables), this is the load-bearing operational trap and it is confirmed, not inferred.
- **"`neondb_owner` effectively has BYPASSRLS"**: **does not triangulate.** [16] and [17] establish membership in a role that holds the attribute; [18] and Postgres's attribute-vs-privilege distinction suggest membership alone doesn't confer it. Sources point in opposite directions and I could not resolve it from documentation. Left explicitly unresolved with the settling query given — and deliberately made non-load-bearing, since the owner-bypass forces the same fix either way.
- **"`SET LOCAL` is safe under transaction pooling"**: [15] (transaction scope) + [9]/[10] (Neon ships it as the documented pattern) converge; [14] (PgBouncer) is silent rather than confirming. Two-of-three with no contradiction — treated as confirmed-but-worth-an-empirical-check rather than as settled.
- **"Shared-table multi-tenancy trades cost for blast radius, and RLS is the standard mitigation people skip"**: converges across [5], [11], and [21]'s P3. Microsoft is notably candid that the complexity causes teams to skip RLS — which is the honest counterweight to this brief's recommendation, and the reason §3 prices it as S–M rather than XS.

---

Save to: JARVIS/wiki/raw/agents/vision/2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution.md — ready to /ingest after save.
