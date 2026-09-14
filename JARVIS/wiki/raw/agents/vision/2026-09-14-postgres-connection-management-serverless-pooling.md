---
agent: vision
query: Postgres connection management under serverless/edge — PgBouncer transaction vs session pooling, prepared-statement incompatibility, and connection exhaustion in Next.js route handlers
date: 2026-09-14
mode: concept
domain: system-design
top_finding: PgBouncer's own compatibility table bans exactly "Session-level advisory locks" in transaction mode and says nothing against the transaction-scoped variant — because `pg_advisory_xact_lock` releases at COMMIT, which is bit-for-bit the pooler's own release boundary. auctus-portal's `withStoreLock` is therefore structurally correct under Neon's pooler; the session variant would have leaked a held lock onto a server connection handed to the next client, with `server_reset_query`/`DISCARD ALL` (the only thing that calls `pg_advisory_unlock_all()`) deliberately not running in transaction mode.
applies_to: [auctus, alt-ego, jarvis, general]
connects_to: [2026-08-24-postgres-data-modifying-ctes-and-atomic-upserts, 2026-08-23-rate-limiter-retention-horizon-shared-state, 2026-08-27-schema-code-drift-startup-assertions, 2026-08-12-distributed-rate-limiting-instance-multiplication, 2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution, 2026-09-08-fail-closed-configuration-design, supabase, supabase-rls, alt-ego, auctus-systems-and-ops, propsignal-ai, jarvis]
---

VERIFY: three load-bearing claims before Kenneth changes code on them.
1. **`pg_advisory_xact_lock` is safe under transaction pooling; `pg_advisory_lock` is not.** PgBouncer's feature matrix bans only "Session-level advisory locks" [2]; the xact variant's release point *is* COMMIT, which is the pooler's release point. I could not find PgBouncer stating the xact variant is safe *in so many words* — the safety is derived from the release-boundary coincidence plus the matrix's deliberate qualifier "Session-level". Treat as **confirmed-by-construction, not confirmed-by-quote**.
2. **The comment in `auctus-portal/lib/db.ts` is now wrong for Neon and still right for Supabase.** Neon publishes `max_prepared_statements=1000` [5]; Supabase's docs still say flatly "Transaction mode does not support prepared statements" [7]. Same sentence, two vendors, opposite truth. Confirmed from both vendors' current docs.
3. **`rateLimit()` is the first DB round-trip on every unauthenticated request to `/api/auth/request`, and it fires twice** (`lib/deliver.ts` → `lib/store-pg.ts:170`, called at `app/api/auth/request/route.ts:30-31`). That means the control designed to absorb a flood *consumes the connection resource the flood is trying to exhaust*, two checkouts deep, before any cheap rejection happens. Confirmed by reading the call sites.

---

# Postgres connection management under serverless: pooling modes, prepared statements, and exhaustion

## Mode

**concept** — this is a technique Kenneth is actively running in production on four Neon surfaces and will keep running, so it's shaped for retention: mechanics, the exact compatibility matrix, the failure signatures, the code to lift. It carries dossier density on the pooling-mode section because that's where the vendor docs disagree with each other and with the comments already in his repo.

## Answer

A Postgres connection is an **operating-system process**, not a socket — "PostgreSQL implements a 'process per user' client/server model... the postmaster... spawns a new backend process" for every connection [1]. That is why `max_connections` "can only be set at server start", why "PostgreSQL sizes certain resources based directly on the value of `max_connections`" including shared memory [3], and why raising it is the wrong lever: past saturation you are adding contenders for fixed CPU/IO/RAM, and the PG wiki's own formulation is blunt — "Once all of the resources are in use, you won't push any more work through by having more connections competing for the resources" [10].

A **pooler** is the correct lever, and its mode is a semantics decision, not a performance knob. **Session pooling** holds a backend for the client's whole connection and "supports all PostgreSQL features." **Transaction pooling** hands a backend to a client only for the duration of a transaction, and PgBouncer's docs say the quiet part out loud: it "breaks client expectations of the server **by design** and can be used only if the application cooperates by not using non-working features" [2]. Neon runs `pool_mode=transaction` [5]; Supabase's 6543 lane runs transaction mode [7]. Both of Kenneth's poolers are the mode that breaks things.

The features it breaks are enumerable and short — `SET`/`RESET`, `LISTEN`, `WITH HOLD CURSOR`, SQL-level `PREPARE`/`DEALLOCATE`, `PRESERVE/DELETE ROWS` temp tables, `LOAD`, and **session-level advisory locks** [2]. Protocol-level prepared statements are the one line in that table marked "Yes" with a footnote, and since PgBouncer 1.24.0 (2025-01-10) they're on by default at `max_prepared_statements=200` [4]. Neon overrides to 1000 [5]. **Supabase does not support them in transaction mode at all** [7].

And the whole thing is an availability *and* confidentiality surface, not a perf topic: on a Neon-backed app with no RLS, the connection string is the entire tenant boundary, so "pool misconfigured" and "pointed at the wrong database" are the same class of bug as "authorization missing" — which is exactly what the 2026-08-23 `portal_events` P0 already was.

## How it works

### 1. What a backend actually costs

Three multipliers stack, and only the first is obvious.

- **A process.** Fork + private memory + a `PGPROC` slot. `max_connections` sizes shared memory and semaphores at startup [3].
- **`work_mem`, times N-ish.** Default 4MB, but "a complex query might perform several sort and hash operations at the same time, with each operation generally being allowed to use as much memory as this value specifies... Also, several running sessions could be doing such operations concurrently. Therefore, the total memory used could be many times the value of `work_mem`" [11]. Hash nodes get `work_mem × hash_mem_multiplier`, default 2.0 [11]. So the worst case per connection is not 4MB, it's 8MB × (number of hash/sort nodes in the plan). `temp_buffers` adds another 8MB default, per session, on first temp-table touch [11].
- **Shared-state contention.** The PG wiki attributes the post-knee collapse to disk seeking, RAM exhaustion from work_mem across many connections, and "lock contention consuming CPU time across spinlocks and heavyweight locks" [10].

The wiki's starting formula is `((core_count × 2) + effective_spindle_count)` for *actively working* connections [10]. On a 1 CU Neon compute that's single-digit-to-low-double-digit useful concurrency against a `max_connections` of 419 [5]. **The gap between "connections allowed" and "connections useful" is the whole reason a pooler exists.**

Neon's numbers, verbatim: 0.25 CU → 104, 1 CU → 419, 9 CU+ → capped at 4000; "Seven connections are reserved for the Neon superuser account" [5]. Postgres reserves 3 more by default via `superuser_reserved_connections` [3].

### 2. The three limits, and which error each one produces

Neon publishes the mapping, which is worth memorizing because the three errors look alike and mean completely different things [5]:

| Limit | Neon value | Failure signature |
|---|---|---|
| `max_client_conn` | 10,000 | `no more connections allowed (max_client_conn)` |
| `default_pool_size` | 0.9 × `max_connections`, **per user per database** | queue, then `query_wait_timeout` after 120s |
| `max_connections` | varies by compute | `FATAL: remaining connection slots are reserved` / `sorry, too many clients already` |

`sorry, too many clients already` is `ERRCODE_TOO_MANY_CONNECTIONS` (SQLSTATE 53300), raised at two sites in the backend — `backend_startup.c:343` on `CAC_TOOMANY`, and `proc.c:457` where the source comment notes this is one of several "possible places to detect 'too many backends'" [12]. If you see it, you reached actual Postgres, meaning you were on a **direct** connection string.

The per-user-per-database detail is the trap: "User `user1` can have up to 377 active transactions to `database1`... User `user2` can simultaneously have up to 377 active transactions to the same `database1`... All of these pools share the underlying `max_connections` limit" [5]. So adding a second role does *not* buy isolation. It buys a second queue in front of the same ceiling. One noisy role can starve another's pool through the shared floor beneath both.

### 3. Pooling modes and exactly what breaks — including the advisory-lock question

PgBouncer's table, quoted in full because Kenneth's code depends on one row of it [2]:

| Feature | Session | Transaction |
|---|---|---|
| Startup parameters | Yes | Yes |
| SET/RESET | Yes | **Never** |
| LISTEN | Yes | **Never** |
| NOTIFY | Yes | Yes |
| WITHOUT HOLD CURSOR | Yes | Yes |
| WITH HOLD CURSOR | Yes | **Never** |
| Protocol-level prepared plans | Yes | Yes (needs `max_prepared_statements` ≠ 0) |
| PREPARE / DEALLOCATE | Yes | **Never** |
| ON COMMIT DROP temp tables | Yes | Yes |
| PRESERVE/DELETE ROWS temp tables | Yes | **Never** |
| Cached plan reset | Yes | Yes |
| LOAD statement | Yes | **Never** |
| **Session-level advisory locks** | Yes | **Never** |

Note PgBouncer says `NOTIFY` is **Yes** while Neon's list flatly says "`LISTEN` / `NOTIFY`" unsupported [5]. PgBouncer is right on the mechanics — `NOTIFY` is just a statement inside a transaction; it's `LISTEN` that needs a session to deliver to. Neon's doc is a safe simplification, and you'd be wrong to build on `NOTIFY` through a pooler anyway since nobody can `LISTEN`.

**Now the advisory-lock question, which is the load-bearing one for auctus-portal.**

The table bans "**Session**-level advisory locks." That qualifier is doing real work. Session advisory locks (`pg_advisory_lock`) persist until explicitly unlocked or the *session* ends. Under transaction pooling, the sequence is:

1. Your client's transaction acquires the lock on server connection S.
2. `COMMIT`. PgBouncer's release boundary fires; S goes back to the pool **still holding the lock**.
3. You now have no addressable path back to S. Your `pg_advisory_unlock` on a *different* server connection is a no-op.
4. The next client — possibly a different tenant — is handed S, and *inherits* a held lock it never took.
5. The only thing that would clean this up is `DISCARD ALL`, which includes `SELECT pg_advisory_unlock_all()` [13] — and PgBouncer's config docs say `server_reset_query` "doesn't apply" in transaction pooling mode because "clients must not use any session-based features" [4]. **The cleanup is deliberately disabled in exactly the mode that needs it.**

So it's not a performance bug. It's a *cross-client state bleed*, and the leaked resource is a mutex.

`pg_advisory_xact_lock` has no such path: its release point is COMMIT/ROLLBACK, which is identical to the pooler's release point. The lock cannot outlive the transaction, therefore cannot ride a server connection into the pool. **`withStoreLock` in `auctus-portal/lib/db.ts:85` is correct, and its inline comment gives the right reason** ("a session lock leaked by a crashed lambda would wedge the whole portal"). The comment understates it — a leaked session lock doesn't just wedge, it wedges *someone else's* connection.

### 4. Protocol-level prepared statements — what each driver actually sends

This is where "prepared statements break under PgBouncer" becomes folklore if you don't say *which kind*.

There are three distinct things people call "prepared statements":

- **SQL-level** — `PREPARE foo AS ...; EXECUTE foo(...)`. `Never` under transaction pooling, in all versions, at both vendors. PgBouncer forwards `PREPARE`/`EXECUTE`/`DEALLOCATE` "straight to Postgres" without rewriting, with `DEALLOCATE ALL`/`DISCARD ALL` as the only exceptions [4].
- **Protocol-level, unnamed** — Parse with an empty statement name, then Bind/Describe/Execute/Sync. "An unnamed prepared statement lasts only until the next Parse statement specifying the unnamed statement as destination is issued" [14]. There is no cross-transaction state, so nothing to break.
- **Protocol-level, named** — Parse with a name. "If successfully created, a named prepared-statement object lasts till the end of the current session, unless explicitly destroyed" [14]. *Session* state → the thing transaction pooling breaks, until PgBouncer 1.21.0 (2023-10-16) added tracking and 1.24.0 (2025-01-10) turned it on by default at 200 [4].

**What PgBouncer 1.21+ actually does** is worth knowing precisely, because it explains the caveats: it gives each unique query string an internal name `PGBOUNCER_{unique_id}`, prepares it on the server under *that* name, keeps a client-name→internal-name map, and rewrites every Bind/Describe/Close before forwarding. If the statement isn't yet prepared on the newly-assigned server, "PgBouncer transparently prepares the statement before executing it." The active set per server connection is an **LRU cache** sized by `max_prepared_statements` [4]. Caveats that follow directly: it costs PgBouncer CPU (inspect + rewrite every packet), it costs Postgres memory on every pooled server connection, it does not cover SQL-level `PREPARE`, and an application with more hot statements than the LRU size silently degrades to re-preparing on every rotation.

Now the three drivers Kenneth could use:

**`pg` (node-postgres) 8.13.1 — what's installed in auctus-portal.** I read the source. `Query.requiresPreparation()` returns true if `queryMode === 'extended'`, or `name` is set, or `rows` is set, or `values.length > 0`; otherwise it calls `connection.query(text)` — the *simple* Query protocol [`node_modules/pg/lib/query.js:34-56,152-168`]. When it does prepare, it sends `connection.parse({ text, name: this.name, types })`, and the serializer does `const name = query.name || ''` [`node_modules/pg-protocol/dist/serializer.js:39-45`]. **So every parameterized `pool.query(text, values)` uses the extended protocol with an unnamed statement** — real server-side parameter binding (so injection-safe), zero session state (so pooler-safe). `pg` only emits a *named* statement when you hand it `{ name: 'fetch-user', text, values }`. The comment in `lib/db.ts` — "node-postgres only uses them when a query carries a `name`. Nothing here does" — is **correct as a description of `pg`**. Its *conclusion* is now stale on Neon (see §5).

**`postgres.js` (porsager).** Opposite default: `prepare: true` — "Prepared statements will automatically be created for any queries where it can be inferred that the query is static. This can be disabled by using the `prepare: false` option... useful when using PGBouncer in `transaction mode`" [8]. It also carries `max_lifetime` between 30 and 60 minutes specifically "to optimize for the benefits of prepared statements" [8]. **If Kenneth ever swaps `pg` for `postgres.js` on a Supabase 6543 string without setting `prepare: false`, it breaks on the first repeated query.** The README has since been updated to note PgBouncer supports protocol-level named prepared statements "when configured properly" [8] — which is true for Neon and false for Supabase.

**`@neondatabase/serverless`.** Two entirely different transports [6]:
- `neon(connectionString)` → **HTTP one-shot**. Each query is its own `fetch` to `https://<host>/sql` (that's the literal default `fetchEndpoint`, `host => 'https://' + host + '/sql'` [9]). "You can only send one query at a time this way: sessions and transactions are not supported" [9]. `sql.transaction([...])` batches multiple queries into one *non-interactive* transaction — you cannot branch on a result mid-transaction. Max request/response 64 MB [6]. **There is no connection to exhaust on this path**, which is the whole point; the tradeoff is that `pg_advisory_xact_lock`-style read-modify-write patterns only work inside a `transaction()` array, not across an `await`.
- `Pool`/`Client` → **WebSocket**, node-postgres drop-in. Use "if you require session or interactive transaction support or compatibility with node-postgres" [6]. This path *does* consume pool slots exactly like `pg`.

Because `fetchEndpoint` is derived from the hostname, **the `-pooler` suffix in the connection string decides pooled-vs-direct on the HTTP path too** (inference, but directly derivable from the documented default).

### 5. Neon: pooled vs direct, and when each is mandatory

`-pooler` in the endpoint hostname is the entire switch [5]. Neon's own use-case table:

- **Pooled**: serverless functions, web apps, connection-per-request frameworks.
- **Direct**: schema migrations ("tools may not support transaction pooling"), long-running analytics, `pg_dump`/`pg_restore` ("uses `SET` statements"), logical replication, admin tasks [5].

Neon's full published PgBouncer config, which is not user-configurable [5]:

```ini
pool_mode=transaction
max_client_conn=10000
default_pool_size=0.9 * max_connections
max_prepared_statements=1000
query_wait_timeout=120
```

`max_prepared_statements=1000` is the line that matters. **On Neon, named protocol-level prepared statements work.** The `prepared statement "s1" already exists` error class is a Supabase-lane problem, not a Neon one.

The canonical Neon `SET` failure is worth memorizing verbatim because it looks like a *schema* bug, not a *connection* bug [5]:

```sql
SET search_path TO myschema;
SELECT * FROM mytable;  -- works
-- transaction ends, connection returns to pool
SELECT * FROM mytable;  -- ERROR: relation "mytable" does not exist
```

The fixes, in order of preference: qualify the schema explicitly, or `ALTER ROLE user1 SET search_path TO ...` (persists across transactions), or use a direct connection [5].

**Autosuspend.** Neon scales a compute to zero after 5 minutes of inactivity; reactivation "typically takes a few hundred milliseconds" [15][16]. Free plan cannot disable it. Practical consequence for a low-traffic production surface like the portal: the **first** request after a quiet period pays the cold start on top of TLS + pool acquisition, and `connectionTimeoutMillis` has to cover it. `lib/db.ts` sets 10s — generous, correct. Neon's own mitigation guidance is retry with exponential backoff [16], and it notes `sslnegotiation=direct` (PG17+) shaves handshake steps [16].

### 6. Connection exhaustion in Next.js App Router route handlers

Four distinct mechanisms, often conflated:

**(a) Per-request `new Pool()` — the classic.** A pool constructed inside the handler is constructed per invocation. Each one opens up to `max` sockets (`pg` default 10 [17]) and, because `allowExitOnIdle` defaults to false, "the pool maintains socket references and keeps the event loop alive" [17]. Under Fluid compute, where "multiple invocations can share the same physical instance" [18], that's N pools × 10 in one process. This is CWE-770, *Allocation of Resources Without Limits or Throttling* — "the product allocates a reusable resource... without imposing any intended restrictions on the size or number of resources that can be allocated" [19].

**(b) Dev-mode HMR module reload.** Next's dev server re-evaluates modules on edit. A pool held in module scope is re-created each reload while the old one's sockets stay open — a slow leak that only manifests locally, and only after ~20 edits, at which point you hit the *production* database's limit from your laptop. The `globalThis` singleton is the fix, and it's already in `lib/db.ts:43`.

**(c) Pool-size × instance-count multiplication.** This is the same arithmetic as `[[2026-08-12-distributed-rate-limiting-instance-multiplication]]`, applied to sockets instead of counters. `max` is per *instance*, and instance count is set by traffic, not by you.

**(d) Checkout leaks.** `pool.connect()` without a `finally { client.release() }` — "Failing to do so exhausts available connections, causing subsequent `pool.connect()` calls to timeout or hang" [17]. `withStoreLock` does this correctly.

**Node vs Edge.** `runtime` defaults to `'nodejs'` and `'edge'` is **deprecated** as of the current Next.js docs (v16.3.5, lastUpdated 2026-04-30) [20]. Edge has no TCP sockets, so `pg` cannot run there at all — Edge is the only place the Neon HTTP driver is *mandatory* rather than merely convenient. Given Edge's deprecation, the honest recommendation for Kenneth is: **stay on the Node runtime, and choose the Neon HTTP driver for read paths on latency grounds, not runtime grounds.**

**`maxDuration` and pool sizing.** Default `maxDuration` under Fluid is 300s on all plans [18]. A slot is held for the duration of a checkout, and under a global advisory lock a queued mutation holds its slot while waiting. Sizing rule: `max × concurrent_instances ≤ default_pool_size`. On a 0.25 CU Neon compute, `max_connections` = 104, minus 7 Neon-reserved = 97, `default_pool_size` ≈ 93 [5]. At `max: 3`, that's **~31 concurrent Vercel instances before the portal starts queueing at the pooler and timing out at 120s** (arithmetic from documented numbers, not a measurement).

## How this applies to Kenneth's stack

### auctus-portal (Neon, production, Vercel) — LIVE

`lib/db.ts` is close to right. Four specific notes, in priority order.

**1. The prepared-statement comment is now stale for the database you're actually on.** Lines 52-54 say named statements are avoided because "pgbouncer in transaction-pooling mode (Supabase's 6543) rejects them." Neon publishes `max_prepared_statements=1000` [5]. Don't rush to add `name:` to queries — the current behavior is fine and unnamed extended-protocol is already parameterized — but **rewrite the comment**, because a stale "never do X" comment is how a future decision gets made on folklore. This is the same class of rot as `[[2026-08-27-schema-code-drift-startup-assertions]]`: a claim that was true against a system you no longer run. The correct comment is: *"Unnamed protocol-level statements only. Neon's pooler supports named ones (`max_prepared_statements=1000`); Supabase's transaction mode does not. Don't name statements unless you've re-verified the pooler you're deployed against."*

**2. `withStoreLock` is correct, and now you know why.** Keep `pg_advisory_xact_lock`. Never swap in `pg_advisory_lock` "to hold it across the request" — that would leak a held mutex onto a pooled server connection with no cleanup path, because `DISCARD ALL` doesn't run in transaction mode [4][13]. Worth a one-line code comment naming the PgBouncer matrix row, so nobody "optimizes" it later.

But the *design* deserves a harder look than the *mechanics*: `LOCK_KEY = 4172026001n` is a **single global mutex for every mutation in the portal**. Under transaction pooling, every waiter holds (a) a node-postgres slot out of `max: 3`, (b) a PgBouncer server connection, (c) a Postgres backend process — for the full wait. Serialization time converts directly into connection-hold time, and with only 3 slots per instance the fourth concurrent mutation on that instance waits up to `connectionTimeoutMillis: 10_000` and then throws. **Sharding the lock by client id (`pg_advisory_xact_lock(NAMESPACE, client_id)`) is the highest-value change available here** and it's the same recommendation `[[2026-08-24-postgres-data-modifying-ctes-and-atomic-upserts]]` made from a different angle.

**3. The rate limiter is on the wrong side of the resource it protects.** `app/api/auth/request/route.ts:30-31` calls `rateLimit()` twice before anything else — one `email:` bucket, one `ip:` bucket. Each is a `query()` → a pool checkout → a Neon pooler transaction → an `INSERT` [`lib/store-pg.ts:170-192`]. So an unauthenticated flood buys **two DB round-trips and two connection checkouts per request, including the requests the limiter is about to reject.** The limiter cannot protect the connection pool, because it spends the connection pool to make its decision. This is the resource-exhaustion mirror of the `portal_rate_events` finding (2026-08-17): unbounded distinct `bucket` rows at request rate. The 2026-08-23 remediation fixed the *retention horizon* (fixed 1-day sweep, caller can no longer choose it — `[[2026-08-23-rate-limiter-retention-horizon-shared-state]]`), and it did **not** fix, and was never meant to fix, the write-per-request or the checkout-per-request.

Two mitigations, both cheap:
- **Merge the two calls into one statement.** Both buckets, one round-trip, one checkout. Halves the cost of the hottest anonymous path.
- **Put a free in-memory pre-filter in front of the DB limiter.** Per-instance, so it's leaky by the multiplication argument in `[[2026-08-12-distributed-rate-limiting-instance-multiplication]]` — but a leaky free filter that sheds 90% of a flood before the DB checkout is strictly better than a perfect filter that costs a connection to consult. The DB limiter stays as the correctness layer; the memory filter is the availability layer.

**4. `PORTAL_DB_URL` is the boundary, and you already have the scar.** There's no RLS in the portal's trust model — `db/schema.sql:126-137` enables RLS and revokes from `anon`/`authenticated` as a belt-and-braces lockdown, but the app connects as an owner role and authorizes in application code. So the connection string decides *which database's tenants you serve*. The 2026-08-23 P0 was precisely this: the deployed code and the database its connection string pointed at had diverged, and the admin console read green. The durable rule Kenneth already extracted from `npm run seed` — **gate on where it writes (the connection target), not on what `NODE_ENV` claims** — extends verbatim to the pooler: `NODE_ENV=production` tells you nothing about whether `PORTAL_DB_URL` has `-pooler` in it, which database it names, or which Neon *project* it belongs to. A startup assertion should log the parsed host and database name (never the password) and fail closed if the host lacks `-pooler` while `VERCEL=1`. That's `[[2026-09-08-fail-closed-configuration-design]]` applied to a connection string.

### Alt. Ego (Neon + self-hosted auth) — the sharpest case

Since the 2026-08-17 migration off Supabase there is **no RLS and no PostgREST**. The connection string is not *a* boundary, it is *the* boundary. Three consequences:

- **A pool/env misconfiguration is a confidentiality incident, not an outage.** On the old Supabase stack, a wrong key still hit RLS. On Neon with app-level authz, a connection string pointed at the wrong branch serves the wrong tenant's rows with a 200. Neon branches make this *easier* to do wrong, because a dev branch's string differs from production's by a few characters in the endpoint id.
- **Don't reach for `SET` to carry identity.** The tempting pattern — `SET LOCAL app.user_id = ...` then read it in a policy — is exactly the pattern transaction pooling breaks, and `SET` (without `LOCAL`) is `Never` [2]. If Alt. Ego ever re-introduces RLS, the JWT-claims-inside-`transaction()` pattern in Neon's docs [6] is the pooler-safe shape, because everything lives inside one transaction. Note the difference: `SET LOCAL` inside an explicit transaction *is* safe under transaction pooling (it dies at COMMIT, same argument as the advisory lock); bare `SET` is not. Neon's doc doesn't draw that distinction and reads as if all `SET` is banned.
- **This is the same failure as `resolveOrgId(null)` failing open to `DEFAULT_ORG_ID`** on leadsignal/Rev Engine (2026-07-11). Both are "the tenant boundary is a value in application config, and the failure direction is open." `[[2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution]]` is the page that owns this; connection-string-as-boundary is a new instance of it, not a new idea.

### leadsignal / Rev Engine, Wall Street OS (Neon pgStore)

Both are long-running loop workloads, not request/response. Different pool math: **one process, long-lived, so `max` is a real steady-state number and the multiplication problem doesn't apply.** What *does* apply is scale-to-zero — a loop that runs hourly will pay a cold start every time [15], so retry-with-backoff around connect is not optional. And any migration step in these repos must use the **direct**, non-`-pooler` string [5]. If a migration runner is reading the same `DATABASE_URL` as the app, it's running migrations through a transaction pooler, which is exactly the case Neon lists as direct-only.

### PropSignal (still Supabase/PostgREST)

This is the one surface where the **old folklore is still true**: "Transaction mode does not support prepared statements. To avoid errors, turn them off in your connection library" [7]. If PropSignal's Python side ever moves to psycopg3 (which prepares automatically after 5 executions) against port 6543, it will break. Also worth noting for routing: Supabase's shared pooler "is IPv4-only on every plan," while direct connections are "IPv6 by default or IPv4 with the add-on" [7] — a connectivity failure that looks like a firewall bug.

### JARVIS

Nothing here changes JARVIS today. What it unlocks: a specific, correct mental model for the next time an agent proposes "just bump the pool size" or "add `SET search_path` to the connection." Both are now answerable from a table rather than from vibes.

### Code to lift

```ts
// lib/db.ts — Next.js App Router + Neon, Node runtime.
import { Pool, type PoolClient } from "pg";

const g = globalThis as unknown as { __pool?: Pool };

function assertPooled(url: string) {
  // Gate on WHERE IT WRITES, not on NODE_ENV. A serverless deploy against a
  // direct Neon host burns one backend process per instance and dies at
  // max_connections, not at a limit you set.
  const host = new URL(url).hostname;
  if (process.env.VERCEL && !host.includes("-pooler")) {
    throw new Error(`refusing to start: serverless deploy against direct host ${host}`);
  }
  return url;
}

export function pool(): Pool {
  if (!g.__pool) {
    g.__pool = new Pool({
      connectionString: assertPooled(process.env.PORTAL_DB_URL!),
      ssl: { rejectUnauthorized: true },
      // max × concurrent instances must stay under Neon's default_pool_size
      // (0.9 × max_connections, per user per database).
      max: Number(process.env.PORTAL_DB_MAX_CLIENTS || 3),
      idleTimeoutMillis: 10_000,
      // Must cover Neon scale-to-zero cold start (~hundreds of ms) + TLS.
      connectionTimeoutMillis: 10_000,
      // No `name:` on any query. Unnamed extended-protocol statements are
      // fully parameterized (Parse/Bind), carry zero session state, and are
      // safe under ANY pooler. Neon's pooler DOES support named statements
      // (max_prepared_statements=1000); Supabase's transaction mode does not.
      // Re-verify the pooler before naming anything.
    });
    // An idle client dying against a pooler is normal. Crashing on it is not.
    g.__pool.on("error", (e) => console.error("[db] idle client error:", e.message));
  }
  return g.__pool;
}

export async function withXactLock<T>(
  ns: number, id: number, fn: (c: PoolClient) => Promise<T>,
): Promise<T> {
  const c = await pool().connect();
  try {
    await c.query("begin");
    // XACT variant, not the session variant. Releases at COMMIT — which is
    // exactly PgBouncer's release boundary in transaction mode. A session
    // lock (pg_advisory_lock) would ride the server connection back into the
    // pool still held, and DISCARD ALL (the only thing that calls
    // pg_advisory_unlock_all) is deliberately not run in transaction mode.
    // Sharded by id so one hot tenant can't serialize the whole app.
    await c.query("select pg_advisory_xact_lock($1, $2)", [ns, id]);
    const r = await fn(c);
    await c.query("commit");
    return r;
  } catch (e) {
    await c.query("rollback").catch(() => undefined);
    throw e;
  } finally {
    c.release(); // non-negotiable: the finally is the whole safety story
  }
}
```

### Failure signatures — what each one tells you

| Message | What it means | Where to look |
|---|---|---|
| `sorry, too many clients already` (53300) | You reached **real Postgres**, at `max_connections` | You're on a direct, non-`-pooler` string [5][12] |
| `remaining connection slots are reserved...` | Same, but the last slots are superuser-reserved | `superuser_reserved_connections`, 3 by default [3] |
| `no more connections allowed (max_client_conn)` | 10,000 client conns to the pooler | Connection leak — a pool per request [5] |
| `query_wait_timeout` after ~120s | `default_pool_size` saturated, you queued | Long transactions, or a global advisory lock [5] |
| `prepared statement "s1" already exists` | Named statement reused on a rotated server conn | Supabase 6543, or PgBouncer <1.24 with `max_prepared_statements=0` [4][7] |
| `relation "mytable" does not exist` after it worked once | `SET search_path` evaporated at COMMIT | Transaction pooling, `SET` is `Never` [2][5] |
| `Connection terminated due to connection timeout` | `connectionTimeoutMillis` expired | Neon cold start, or pool exhausted locally [16][17] |
| **No error — wrong tenant's rows** | Connection string points at the wrong DB/branch | The 2026-08-23 P0. No RLS = no second gate |

That last row is the one with no log line. It is also the only one that costs a client.

## How this connects to the wiki

- **Strengthens:** `[[2026-08-24-postgres-data-modifying-ctes-and-atomic-upserts]]` — that brief said `withStoreLock` is a global mutex that should be narrowed; this one supplies the *connection-cost* argument for why (a waiter pins a slot, a server conn, and a backend simultaneously).
- **Strengthens:** `[[2026-08-23-rate-limiter-retention-horizon-shared-state]]` — the retention fix landed; this adds that the limiter still spends a connection checkout per request, so it can't defend the pool.
- **Strengthens:** `[[2026-08-27-schema-code-drift-startup-assertions]]` — connection-target assertion is the same mechanism as schema assertion, one layer lower. Assert the *host*, not just the tables.
- **Strengthens:** `[[2026-09-08-fail-closed-configuration-design]]` and `[[2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution]]` — connection-string-as-tenant-boundary is a new instance of both.
- **Strengthens:** `[[2026-08-12-distributed-rate-limiting-instance-multiplication]]` — same arithmetic, applied to sockets.
- **Complicates:** `[[supabase-rls]]` and `[[supabase]]` — those pages assume RLS as a backstop. Post-migration, Alt. Ego and the portal have no such backstop; the pages should carry a "this does not apply to the Neon surfaces" note rather than be silently inherited.
- **New page worth writing:** `[[postgres-connection-pooling-modes]]` — the compatibility matrix, the three-limit table, and the xact-vs-session advisory lock rule, as a reference concept Ultron can cite in a pre-deploy audit.
- **New page worth writing:** `[[connection-string-as-trust-boundary]]` — what changes when you leave a BaaS with RLS for raw Postgres, and why env/pool misconfiguration becomes a confidentiality class.

## Where we're uncertain

- **PgBouncer never states in prose that `pg_advisory_xact_lock` is safe.** The matrix's "Session-level" qualifier plus the release-boundary identity is a strong derivation, but it is a derivation. If Kenneth wants it nailed: acquire an xact lock on Neon, commit, then check `pg_locks` for `locktype='advisory'` from a second connection. Five minutes, settles it empirically.
- **Neon says protocol-level prepared statements landed in "PgBouncer 1.22.0"; PgBouncer's changelog says 1.21.0 (2023-10-16).** Neon is off by one minor, or is citing a version they consider stable. Doesn't change any decision — Neon's own `max_prepared_statements=1000` is the operative fact — but note the vendor doc is loose here.
- **PgBouncer's matrix says `NOTIFY` is Yes; Neon's list says LISTEN/NOTIFY unsupported.** PgBouncer is mechanically right. Neon's is a safe simplification. Don't build on either.
- **Neon's `default_pool_size` is documented as a formula, not an observable.** I did not verify it against a live `SHOW` on Kenneth's project. The ~31-instance number is arithmetic from published values, not a measurement.
- **Supabase's Supavisor vs PgBouncer split is version-sensitive.** The current doc describes both ("port 6543 reaches PgBouncer for the dedicated pooler and Supavisor for shared transaction mode" [7]). Which one PropSignal is actually on depends on the project's plan and age. Unverified for Kenneth's project specifically.
- **`fetchEndpoint` → `-pooler` routing on the HTTP path is an inference** from the default `host => 'https://' + host + '/sql'` [9]. Neon does not state it explicitly.
- **Fluid compute's in-function concurrency is documented qualitatively, not numerically.** Vercel says invocations share an instance [18] but publishes no concurrency figure, so "how many concurrent requests share one `max: 3` pool" is not derivable from docs. That's the missing number for exact pool sizing.

## If Kenneth wants to push further

1. **Measure before sizing.** Run `select usename, count(*) from pg_stat_activity where datname = '<db>' group by usename` [5] against the portal's Neon project during a normal day, and read the Pooler client/server connection graphs in the Neon console. If server connections never approach `default_pool_size`, `max: 3` is already generous and the next lever is sharding the advisory lock, not touching the pool.
2. **Dispatch Ultron at the portal's anonymous request path** specifically for resource exhaustion: two rate-limit checkouts per unauthenticated request, the unbounded `bucket` cardinality, the single global mutex, and whether a startup assertion on the connection target would have caught the 2026-08-23 `portal_events` divergence. That's a bounded audit with a concrete remediation list, and it closes the loop between this brief and the finding that motivated it.

## Sources

Accessed 2026-09-14. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **PostgreSQL 18 Documentation — How Connections Are Established.** https://www.postgresql.org/docs/18/connect-estab.html — "process per user" model; postmaster forks a backend per connection. Tier: primary.
2. **PgBouncer — Features.** https://www.pgbouncer.org/features.html — pooling-mode definitions and the full SQL-feature compatibility matrix; "Session-level advisory locks: Never". Retrieved raw and parsed, not summarized. Tier: primary.
3. **PostgreSQL 18 Documentation — Connections and Authentication (runtime config).** https://www.postgresql.org/docs/18/runtime-config-connection.html — `max_connections` default 100, set-at-server-start, sizes shared memory; `superuser_reserved_connections` default 3. Tier: primary.
4. **PgBouncer — Configuration + Changelog.** https://www.pgbouncer.org/config.html, https://www.pgbouncer.org/changelog.html — `max_prepared_statements` mechanics (`PGBOUNCER_{id}` rewriting, LRU), `server_reset_query` not applying in transaction mode; 1.21.0 (2023-10-16) added support, 1.24.0 (2025-01-10) defaulted it to 200. Tier: primary.
5. **Neon Docs — Connection pooling.** https://neon.com/docs/connect/connection-pooling — `pool_mode=transaction`, published PgBouncer config incl. `max_prepared_statements=1000`, `max_connections` by compute size, per-user-per-database pools, three-limit table, unsupported-feature list, `SET search_path` failure example. Tier: primary.
6. **Neon Docs — Neon serverless driver.** https://neon.com/docs/serverless/serverless-driver — HTTP `neon()` one-shot vs WebSocket `Pool`/`Client`; `transaction()` semantics; 64 MB limit; JWT-claims-in-transaction RLS pattern. Tier: primary.
7. **Supabase Docs — Connecting to your database.** https://supabase.com/docs/guides/database/connecting-to-postgres — port 5432 vs 6543, Supavisor/PgBouncer split, "Transaction mode does not support prepared statements", IPv4-only shared pooler, direct-connection use cases. Tier: primary.
8. **postgres.js README (porsager/postgres, main).** https://raw.githubusercontent.com/porsager/postgres/master/README.md — `prepare: true` default, `prepare: false` for PgBouncer transaction mode, `max_lifetime` rationale. Tier: primary (source repo).
9. **@neondatabase/serverless — CONFIG.md and README.md (main).** https://github.com/neondatabase/serverless — `fetchEndpoint` default `host => 'https://' + host + '/sql'`; "you can only send one query at a time this way: sessions and transactions are not supported". Tier: primary (source repo).
10. **PostgreSQL Wiki — Number Of Database Connections.** https://wiki.postgresql.org/wiki/Number_Of_Database_Connections — why more connections stop helping; `((core_count × 2) + effective_spindle_count)`; thrashing mechanics; active-connections caveat. Tier: primary (project wiki).
11. **PostgreSQL 18 Documentation — Resource Consumption.** https://www.postgresql.org/docs/18/runtime-config-resource.html — `work_mem` 4MB default and the "many times" multiplication warning; `hash_mem_multiplier` 2.0; `temp_buffers` 8MB per session. Tier: primary.
12. **PostgreSQL source, REL_18_STABLE.** `src/backend/tcop/backend_startup.c:343`, `src/backend/storage/lmgr/proc.c:445-457`, `src/backend/commands/prepare.c:410-415` — `sorry, too many clients already` (ERRCODE_TOO_MANY_CONNECTIONS) at two sites; `prepared statement "%s" already exists` (ERRCODE_DUPLICATE_PSTATEMENT). Read directly. Tier: primary.
13. **PostgreSQL 18 Documentation — DISCARD.** https://www.postgresql.org/docs/18/sql-discard.html — `DISCARD ALL` expands to include `SELECT pg_advisory_unlock_all()`; cannot run inside a transaction block. Tier: primary.
14. **PostgreSQL 18 Documentation — Frontend/Backend Protocol, Message Flow.** https://www.postgresql.org/docs/18/protocol-flow.html — unnamed statement destroyed at next Parse; named statement "lasts till the end of the current session"; Sync closes an implicit transaction. Tier: primary.
15. **Neon Docs — Scale to Zero.** https://neon.com/docs/introduction/scale-to-zero — 5-minute suspend, reactivation in "a few hundred milliseconds", fixed on Free plan. Tier: primary.
16. **Neon Docs — Connection latency and timeouts.** https://neon.com/docs/connect/connection-latency — cold-start cost, `suspend_timeout_seconds`, retry-with-backoff guidance, `sslnegotiation=direct` (PG17+). Tier: primary.
17. **node-postgres — Pool API.** https://node-postgres.com/apis/pool — `max` default 10, `idleTimeoutMillis` 10000, `connectionTimeoutMillis` 0, `allowExitOnIdle` false; `client.release()` required or connections exhaust. Tier: primary.
18. **Vercel Docs — Fluid compute.** https://vercel.com/docs/fluid-compute (last_updated 2026-08-24) — multiple invocations share one instance; default for new projects since 2025-04-23; 300s default `maxDuration`. Tier: primary.
19. **CWE-770: Allocation of Resources Without Limits or Throttling (4.20).** https://cwe.mitre.org/data/definitions/770.html — the weakness class under which per-request pool creation and unbounded rate-event rows both fall. Tier: primary.
20. **Next.js Docs — Route Segment Config** (v16.3.5, lastUpdated 2026-04-30). https://nextjs.org/docs/app/api-reference/file-conventions/route-segment-config — `runtime` defaults to `'nodejs'`, `'edge'` marked deprecated; `maxDuration` "Set by deployment platform". Tier: primary.
21. **Kenneth's own source, read directly.** `C:\Users\lionelke\Downloads\auctus-portal\lib\db.ts`, `lib\store-pg.ts:160-205`, `db\schema.sql:40-46,126-138`, `app\api\auth\request\route.ts:30-31`, `node_modules\pg\lib\query.js`, `node_modules\pg-protocol\dist\serializer.js:39-45` (pg 8.13.1). Tier: primary.

### Triangulation notes

- **"Named prepared statements break under transaction pooling"**: triangulated across [2], [4], [5], [7], [8]. They **diverge by vendor, not by fact** — PgBouncer 1.24+ supports them by default [4], Neon enables them at 1000 [5], Supabase still says no [7], and postgres.js's README documents both eras [8]. The claim is only meaningful with a vendor and a version attached; unqualified, it's folklore. This is why `lib/db.ts`'s comment is stale rather than wrong.
- **"Session advisory locks are unsafe under transaction pooling"**: triangulated across [2] (matrix: Never), [4] (`server_reset_query` doesn't apply in transaction mode), [13] (`DISCARD ALL` is what would have unlocked them), [5] (Neon repeats the ban). Four independent points converge on the same mechanism; the *inverse* claim — that the xact variant is safe — rests on the release-boundary identity and is flagged in VERIFY and in Uncertainty.
- **"Raising `max_connections` is the wrong lever"**: triangulated across [3] (sizes shared memory, restart-only), [10] (contention + thrashing past the knee), [11] (work_mem multiplies per operation per session), [5] (Neon's own pool sizing explicitly targets a *smaller* active set than `max_connections`). No source dissents.

Save to: JARVIS/wiki/raw/agents/vision/2026-09-14-postgres-connection-management-serverless-pooling.md — ready to /ingest after save.
