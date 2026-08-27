---
agent: vision
query: Making an app fail loudly when its DB schema is behind its deployed code — startup assertions, migration version tables, why "the migration ran somewhere" is not a deploy gate, and monitors that share a dependency with the fault they report
date: 2026-08-27
mode: concept
domain: system-design
top_finding: A migration version table answers "did someone record that migration N ran against THIS database" — not "are the objects migration N creates present." auctus-portal has neither: its entire schema is `create table if not exists`, which Postgres' own docs warn gives "no guarantee that the existing relation is anything like the one that would have been created," and its single schema assertion checks one hardcoded table for existence, on an admin page nobody polls.
applies_to: [auctus, alt-ego, jarvis, general]
connects_to: [spec-code-drift, supabase-rls, supabase, auctus-systems-and-ops, alt-ego, jarvis, 2026-06-29-altego-rls-prep, 2026-06-24-prop-signal-migration-017-gate, 2026-08-17-auctus-portal-auth-files]
---

VERIFY: three claims worth an adversarial pass before Kenneth writes code against them — (1) `db/schema.sql` cannot widen an existing table, because every statement is `create table if not exists` and the file contains zero `alter table … add column`; (2) the only schema assertion in the deployed app (`SystemStatus.tsx`) checks one hardcoded table for *existence* and cannot see a missing column, index, or revoked grant; (3) Supabase's `supabase_migrations.schema_migrations` has **no checksum column**, so `supabase db push` structurally cannot detect a migration file edited after it was applied.

---

# Making an app fail loudly when its database schema is behind its deployed code

## Mode

**concept** — this is a technique Kenneth is learning and will implement, so it's shaped for retention: mechanics, the canonical prior art, the failure modes, what to build. It carries dossier-grade sourcing (I read the actual migration-table DDL out of five tools' source trees rather than their docs), because the interesting differences between these tools are in the columns they chose, and the docs mostly don't list the columns.

## Answer

A schema-behind-code failure is silent by default because the two halves are versioned by different systems that never talk. The fix is three separate mechanisms, and conflating them is the usual mistake:

1. **A version table in the target database** — a per-database record of which migrations were applied there. Every serious tool has one (`flyway_schema_history`, `_prisma_migrations`, `schema_migrations`, `pgmigrations`, `supabase_migrations.schema_migrations`). It answers "what does this database think happened to it."
2. **A checksum per applied migration** — because a version row says a *name* ran, not that *this file* ran. Flyway (CRC32) and Prisma (SHA-256) store one. **golang-migrate, node-pg-migrate, and Supabase do not** — I read their table DDL; there is no checksum column. Those three cannot detect a migration edited after it was applied, by construction.
3. **A startup assertion in the app, against the database it will actually serve** — because everything upstream of the running process is evidence, not proof. Rails does this as Rack middleware (`ActiveRecord::Migration::CheckPending`, `config.active_record.migration_error = :page_load`) and it raises `PendingMigrationError` on request rather than serving a page against a stale schema.

"The migration ran somewhere" is not a deploy gate for a structural reason: **the version table lives inside the database, so applying a migration to staging writes the row in staging.** CI proving your SQL is applicable to an ephemeral database proves syntax, not deployment. Worse, every major tool ships a supported command that inserts a version row *without executing anything* — `supabase migration repair --status applied` runs `INSERT INTO supabase_migrations.schema_migrations(version, name, statements) … ON CONFLICT DO UPDATE`, and Prisma's `baseline_initialize` and Flyway's `baseline` do the same. So even "the row is present" is a claim by whoever last touched the table, not a fact about the DDL.

And the monitor trap is real and specific: **a health readout that reads the same signal as the fault it reports has a blind spot exactly the size of that signal.** AWS's Builders' Library names the version of this that bit them: a health check "deep enough to ensure that the rendering process was running and responding but not deep enough to ensure it was responding correctly."

## How it works

### The version table, tool by tool — what the columns actually are

I read these out of source, not docs. The column set *is* the design:

| Tool | Table | Columns | Checksum? | History or scalar? |
|---|---|---|---|---|
| Flyway | `flyway_schema_history` | version, description, type, script, **checksum (CRC32)**, installed_by, installed_on, execution_time, **success** | yes | full history |
| Prisma | `_prisma_migrations` | id, **checksum (SHA-256)**, migration_name, started_at, finished_at, applied_steps_count, rolled_back_at, logs | yes | full history |
| Rails | `schema_migrations` | version | no | full history (one row per version) |
| node-pg-migrate | `pgmigrations` | `id SERIAL PRIMARY KEY, name varchar(255) NOT NULL, run_on timestamp NOT NULL` | **no** | full history |
| Supabase CLI | `supabase_migrations.schema_migrations` | `version text NOT NULL PRIMARY KEY`, `statements text[]`, `name text` | **no** | full history |
| golang-migrate | `schema_migrations` | `version bigint not null primary key, dirty boolean not null` | **no** | **single row** (`TRUNCATE` + `INSERT`) |

Three things fall out of that table that are worth internalizing.

**(a) History-shaped beats scalar-shaped.** Rails computes pending work as a *set difference*: `pending_migration_versions = migrations.collect(&:version) - get_all_versions` [7]. Because `schema_migrations` holds one row per applied version, a migration merged from a branch with an older timestamp than the current head is still detected as pending. golang-migrate cannot do this — its table holds a single `version` scalar, written by `TRUNCATE` then `INSERT` [3]. A max-version comparison cannot see a gap below the max. This is the same state-shape-first reasoning as lesson `les-00008`: classify by the shape of the state before reading the logic.

**(b) The write-ahead intent marker is how you detect a half-applied migration.** golang-migrate calls `SetVersion(targetVersion, true)` — dirty **before** running the SQL, then `SetVersion(targetVersion, false)` after [3]. Every subsequent command reads `Version()` and refuses with `ErrDirty{version}` ("Dirty database version %v. Fix and force version.") if the flag is still set [3]. Prisma does the same thing at finer grain: `record_migration_started` inserts a row with the checksum and `started_at` and **no `finished_at`**, then increments `applied_steps_count` per step and writes `logs` on failure [2]. A row with `finished_at IS NULL AND rolled_back_at IS NULL` is a migration that was taken and never completed. Flyway's equivalent is `success = false`.

This only works because of transactional DDL. Postgres runs a multi-statement simple Query "in an *implicit transaction block* unless there is some explicit transaction block for them to run in," and that block "is closed automatically at the end of the Query message, either by an implicit commit if there was no error, or an implicit rollback if there was an error" [9]. Postgres is unusual in supporting DDL inside transactions — which is why on Postgres a failed migration usually leaves nothing behind, and why the dirty flag mostly matters for `CREATE INDEX CONCURRENTLY`-style statements that can't be transactional, and for the process dying between the DDL commit and the version-row write.

**(c) The lock is what makes concurrent deploys safe, and everyone uses advisory locks.** golang-migrate: `SELECT pg_advisory_lock($1)` with an id derived from database+schema+table names, waiting indefinitely [3]. node-pg-migrate: `PG_MIGRATE_LOCK_ID = 7_241_865_325_823_964`, and its **default mode is fail, not wait** — `pg_try_advisory_lock`, throwing `"Another migration is already running."` if not obtained [6]. Both use *session*-level locks, which per Postgres docs "do not honor transaction semantics: a lock acquired during a transaction that is later rolled back will still be held following the rollback" [8] — deliberate, because the lock has to outlive the migration's own transaction boundaries. Supabase's CLI takes a different route for its version table: `SET lock_timeout = '4s'` on the DDL batch, no advisory lock [4].

### Checksum drift — the case that isn't "missing migration"

Two different faults get lumped together:

- **Missing migration**: file exists locally, no row in the target DB. Every tool detects this. It's the easy one.
- **Checksum drift**: the row is there, the migration "ran," but the file on disk today is not the file that ran. Someone edited `007_add_column.sql` after it was applied — to fix a typo, to add a column they forgot, to satisfy a linter.

Checksum drift is the more dangerous one because **every version-based check reports green.** The version is present; the schema is wrong. Flyway is the canonical prior art here: it stores a CRC32 at execution time, and `validate` fails when "differences in migration names, types or checksums are found," when "versions have been resolved that haven't been applied yet," and when "versions have been applied that aren't resolved locally anymore" [1a]. That third condition is the one people forget — a migration deleted from the repo but still recorded in the DB means your local migration set no longer describes the database.

Now the sharp part for Kenneth: **Supabase's history table has no checksum column** [4]. It stores `statements text[]` — the literal statements applied — which is *more* information than a hash, but nothing in the push path compares local file to stored statements, and there is no hash to compare cheaply. The asymmetry is right there in the same source file: the sibling seed table is `CREATE TABLE IF NOT EXISTS supabase_migrations.seed_files (path text NOT NULL PRIMARY KEY, hash text NOT NULL)` [4]. Seeds get a hash. Migrations don't. So on Supabase, and on node-pg-migrate, checksum drift is undetectable by the tool and has to be caught by a separate mechanism.

### Why the version number is a proxy, and what the stronger assertion is

Even a perfect version-plus-checksum table only tells you what the migration runner recorded. It does not observe the schema. Three ways it lies:

- Someone ran DDL in the Supabase SQL editor or a psql session. Common, invisible, and the direct cause of two entries in Kenneth's own security ledger.
- The migration ran but a later statement in the same file was skipped or errored in a non-transactional context.
- The row was inserted by `migration repair` / `baseline` / `migrate resolve --applied`.

So the version check and the **shape assertion** are complementary, not redundant. The shape assertion queries the catalog for what the code actually needs — `information_schema.columns`, `pg_indexes`, `pg_policies` — and compares against a manifest. The version check is cheap and tells you *what to run*; the shape check is authoritative and tells you *whether you can serve*.

Note the precision hazard on the cheap version of a shape check: `to_regclass()` "will return `NULL` rather than throwing an error if the name is not found" [11]. That's convenient for a one-line existence probe and it's exactly why an existence probe is weak — it answers a yes/no about a *relation name*, which is the coarsest possible question about a schema.

### Where the assertion goes: startup vs. request vs. deploy

**Rails is the reference implementation.** `ActiveRecord::Migration::CheckPending` is Rack middleware. It calls `check_pending_migrations`, which raises `ActiveRecord::PendingMigrationError` with a message listing every pending file [7]. It's gated on `config.active_record.migration_error = :page_load`, and it uses an `ActiveSupport::FileUpdateChecker` so the check only re-runs when migration files change — cheap enough to sit on every request. `maintain_test_schema!` is the test-suite sibling: `load_schema_if_pending!` before the suite runs, so tests never pass against a stale schema.

The property that matters: **the check runs in the process that will serve the request, against the connection that request will use.** That's the only place the code half and the schema half are both concretely present. Everything else is inference.

**On serverless there is no "startup" in the Rails sense** — but Next.js gives you the closest equivalent. `instrumentation.ts` exports `register()`, which the docs state "will be called **once** when a new Next.js server instance is initiated, and must complete before the server is ready to handle requests" [12]. On Vercel that's once per lambda cold start, which is arguably better than once per deploy: it re-asserts continuously, and a schema that regresses mid-deployment gets caught on the next cold start rather than never.

*(inference)* The docs say `register()` must complete before the server serves, but they do **not** specify what happens if `register()` throws — whether that fails the instance or is logged and swallowed. I could not find a normative statement. Do not build the gate on throw semantics. Set a module-scoped `schemaFault` value from `register()` and have route handlers and the root layout read it; that behavior is yours and is testable.

### The monitor-shares-a-dependency trap

AWS's Builders' Library has the cleanest taxonomy: **liveness checks** (is a process listening), **local health checks** (resources not shared with peers — "therefore, they are unlikely to fail on many servers in the fleet simultaneously"), and **dependency health checks** ("a thorough inspection of the ability of an application to interact with its adjacent systems") [13].

Three passages from it are directly load-bearing here:

> "The difficulty with health checks is this tension between, on the one hand, the benefits of thorough health checks and quickly mitigating single-server failures and, on the other hand, the harm done by a false positive failure across the entire fleet." [13]

> "…the existing health check was deep enough to ensure that the rendering process was running and responding but not deep enough to ensure it was responding correctly." [13]

> "When teams do this, they are extra cautious about detecting a failure of the health check thread. If that background thread exits, the server does not detect a future server failure (or recovery!)." [13]

That last one is the "monitor the monitor" problem in one sentence: a health signal that stops updating looks identical to a health signal that's fine, unless something separately watches the updater. Google's Borgmon handles it by exporting internal rule-runtime metrics "for performance debugging and **for monitoring the monitoring**," and by running "two or more global replicas" to remove the single point of failure [14]. Kubernetes encodes the same caution structurally: the **startup probe** exists precisely so that liveness and readiness are not evaluated against a not-yet-initialized process — "Kubernetes does not execute liveness or readiness probes until the startup probe succeeds" — and the docs carry an explicit Caution that "incorrect implementation of liveness probes can lead to cascading failures" [10].

The generalization, stated as a rule you can apply mechanically:

> **A health readout is blind to any fault that also disables the readout, and misdiagnoses any fault it collapses into a different error.** So enumerate, for each signal on the panel, what the panel would show if that signal's own dependency were the thing that broke.

## How this applies to Kenneth's stack

### auctus-portal — this is not hypothetical, and it's still open

I read the repo today (2026-08-27, branch `master`). Findings, all verified against source:

**1. There is no migration versioning at all.** The entire schema is one file — `db/schema.sql`, 138 lines — applied by `scripts/db-push.mjs` as a single `await client.query(sql)`. There is no version table, no history, no checksums, no ordering. The app therefore cannot ask "is the DB current?" because nothing anywhere records what current means.

One thing that *is* right: because it's a single multi-statement simple query with no explicit `BEGIN`, Postgres wraps it in an implicit transaction and rolls the whole thing back on any error [9]. `db:push` is atomic. Keep that property in whatever replaces it.

**2. `create table if not exists` cannot widen an existing table, and there is nothing else in the file that can.** All five tables use `create table if not exists`. Grepping for `alter table` returns exactly five hits — all `enable row level security`. **Zero `add column`.** Postgres' own documentation is blunt about what this means:

> "Do not throw an error if a relation with the same name already exists. A notice is issued in this case. **Note that there is no guarantee that the existing relation is anything like the one that would have been created.**" [15]

So the moment Kenneth adds a column to, say, `portal_events`, `npm run db:push` will issue a notice, skip the statement, print `✓ schema applied`, and exit 0 — against a database that does not have the column. This is the highest-probability future instance of the exact P0 class, and it is currently a 100%-silent path.

**3. `db-push`'s own verification checks table names, which is the one granularity that can't catch (2).** After applying, it runs `select table_name from information_schema.tables where table_schema = 'public' and table_name like 'portal_%'` and prints the list. Table presence. Not columns, not indexes, not the RLS enablement, not the `revoke` block. The confirmation line is structurally incapable of detecting the failure the apply mechanism produces.

**4. The one schema assertion in the app is a canary, on a page nobody polls, that misdiagnoses connection failures.** `components/SystemStatus.tsx` runs:

```ts
const schemaOk = hasDb()
  ? (await query<{ t: string | null }>(
      `select to_regclass('public.portal_events')::text as t`,
    ).catch(() => [{ t: null }]))[0]?.t !== null
  : true;
```

Credit where due — the comment above it is exactly right about *why* it exists ("THE FOURTH SILENT-CONFIG FAULT… it hides from every other signal here"). But apply the ledger's own durable lesson — *a remediation is new code and deserves the same audit as the code it replaces* — and four things fall out:

- **One hardcoded table.** Add `portal_doc_blobs` in a future schema edit and this check stays green while that table is missing. It's a canary for one specific past incident, not an assertion about the schema.
- **Existence only.** By construction (`to_regclass` returns NULL only when the *name* isn't found [11]) it cannot see a missing column — which is precisely the drift mode finding (2) says `db:push` will produce.
- **`.catch(() => [{ t: null }])` collapses two faults into one diagnosis.** A dead connection string, an exhausted pooler, a `lock_timeout`, an SSL failure — all render the banner *"The database is behind this build. `portal_events` is missing… Run `npm run db:push`."* Loud-but-wrong sends you to run a migration when the fault is connectivity. Distinguish "the query failed" from "the query succeeded and returned NULL."
- **It renders only at `app/admin/page.tsx:28`.** It is a pull-mode dashboard, not a gate. Payments still process, links still issue, the client-facing `/portal` routes still serve. Nothing halts. In AWS's taxonomy this is a dependency health check with **no consumer** — it produces a signal and no automation reacts to it.

**5. The monitor genuinely shares a dependency with a fault class it reports — confirmed.** `SystemStatus` keys `serverless` off `process.env.VERCEL`, the same signal `lib/deliver.ts` leans on for its `TRUSTED_PROXY_HOPS` topology assumption (lesson `les-00007`, the `Math.max(0, parts.length - N)` clamp that resolves to the attacker-controlled leftmost entry). If the deployment topology changes — a CDN in front — both the forwarding-header derivation and the panel's "running serverless" line go wrong together, and the panel is the thing that would have told you.

There's a second, subtler instance in the same file: `strandedEvents()` is awaited **before** the schema check. It happens to swallow its own errors (`catch (e) { console.error(...); return []; }` at `lib/events.ts:221`), so it won't take the panel down — but that's a property of one `catch` block, not of the design. Any future panel read that throws pre-empts every check below it, including the schema banner. **A panel that renders its checks sequentially in one server component has an implicit dependency chain: check N is invisible whenever check N−1 throws.**

**6. "Which schema is behind which code" is genuinely driver-dependent here — three drivers, three different meanings.** From `lib/blob.ts`, the selection order is Supabase Storage → Postgres `portal_doc_blobs` → local disk, and `lib/store.ts` selects Postgres vs. file on `PORTAL_DB_URL`. So:

- **Postgres/Neon driver**: schema = the five `portal_*` tables. Version marker: none.
- **Supabase Storage driver**: the schema-equivalent is *bucket existence and bucket privacy*, provisioned by a completely separate path (`npm run storage:init`), which `db:push` does not touch and `SystemStatus` does not check beyond `blobDriver() !== "local"` — i.e. it checks that the *env vars are set*, not that the bucket exists. Two independent provisioning steps, zero version markers between them.
- **File driver**: the schema is the shape of the JSON document, and here's the twist — `SystemStatus` sets `schemaOk = true` unconditionally when `!hasDb()`. That's defensible in that `normalize()` in `lib/store-shape.ts` is a genuinely good pattern: read-time forward migration, so an old record can't throw on a field the code added later. But it's the *opposite* trade from failing loud. The file driver silently accepts stale data forever. And the version marker that would let you notice is dead twice over: `Store.version` is typed as the literal `1` in `lib/types.ts:359` (so the type system forbids ever advancing it), and `normalize()` writes `version: 1` unconditionally, discarding whatever the input carried. **The store has a version field that can never hold information.**

**7. The code half is not pinned either.** Memory confirms auctus-portal deploys ship the **working directory**, not a commit. As of this read the tree is dirty: `M package.json`, `M scripts/add-stanton-docs.mjs`, `M scripts/fill-client-docs.mjs`, and untracked `scripts/invoice-run.mjs`. So the code↔schema pair currently has *neither* side pinned to a reviewed artifact. Any schema gate you build compares "the schema" against "whatever was on disk at deploy time," which is not a reviewable thing. **Fixing the schema half without fixing the artifact half gives you a gate that's precise about one operand and vague about the other.**

Stakes, not abstract: Stripe is live (`acct_1SmGHEK8FMwX93hh`), Stanton is armed with three docs and a $3,000 invoice, and the failure the existing banner was written for is "money may have moved with nothing in the record pointing at it."

**What to build, in order:**

1. **A schema manifest + assertion, at the right granularity.** One SQL query against `information_schema.columns` (plus `pg_indexes` and `pg_policies` if you want the RLS lockdown covered) returning the set of `(table, column)` pairs the code requires, compared against a literal in the repo. Column-level, not table-level, because column-level is the drift `create table if not exists` produces. This is the load-bearing piece — do it before the version table.
2. **`instrumentation.ts` with `register()`** [12], running that assertion once per instance boot, writing the result to a module-scoped value. Do not depend on throw semantics; have the root layout and the API route handlers read the value and refuse. Refusing is the point — a banner is not a gate.
3. **Distinguish unreachable from behind.** Three states: `ok`, `drift(missing: [...])`, `unreachable(error)`. Three different banners. Never collapse.
4. **Add the assertion to `smoke:flows`.** Neither `scripts/smoke.mjs` nor `scripts/smoke-flows.mjs` checks the schema today — I grepped both. `smoke:flows --base <prod>` is already the ritual with a known-good baseline of exactly three environmental reds; a schema check that fails there is a real fourth, which is exactly the shape of gate that already works in this repo.
5. **Then add versioning.** Move to numbered files plus a `portal_migrations (version text primary key, name text, checksum text, applied_at timestamptz)` table. **Include the checksum column** — Supabase and node-pg-migrate both omit it, and that omission is the reason checksum drift is invisible to them. Take `pg_advisory_xact_lock` for the run; Kenneth already uses id `4172026001` in `lib/db.ts:85` and `scripts/lib.mjs:222`, so pick a *different* id for migrations — a migration holding the store-mutation lock would block every request for the duration.
6. **Audit the gate as new code.** It's a remediation, and the ledger's own lesson says remediations get the same audit. Specifically: what does the gate do when the manifest query itself fails? When the pool is exhausted? When `PORTAL_DB_URL` points at the wrong database entirely (the manifest would pass against any database that happens to have the same tables)?

### Alt. Ego

The 2026-06-29 finding — `credentials`, `course_completions`, `module_completions` have no migration and therefore no RLS, with a credential-forgery vector via direct PostgREST INSERT — is the *security* version of this exact class: the code assumes tables and policies the deployed DB doesn't have, and nothing failed. Alt. Ego has since moved **off Supabase to Neon** (2026-08-17), self-hosted magic-link + Google auth, **no RLS, connection string is the boundary**. That change makes this brief *more* urgent, not less, for two reasons:

- Removing RLS removes a second, database-enforced check that was catching some of what a missing migration would otherwise expose. When the connection string is the entire boundary, a table that exists with the wrong columns fails at the application layer or not at all.
- A backend migration is precisely when the version table gets lost. Supabase's history lived in `supabase_migrations.schema_migrations` in the Supabase project. Unless it was carried across, Neon starts at version zero with a schema that is not empty — which is the `baseline` case, and baselining is the operation that writes version rows *without* running DDL. **Check whether Neon has any migration history table at all.** If it doesn't, Alt. Ego is in the same state as auctus-portal and the beta launch will be gated on a schema nobody can name.

The pre-beta gate should be: an `instrumentation.ts` column-level manifest assertion, same design as the portal's, checked in before more feature surface lands on it. Strengthens `[[supabase-rls]]` by supplying the missing enforcement layer — *a policy that exists in a migration file is not a policy in the database* was ledgered twice (propsignal 006, 2026-06-24; alt-ego, 2026-06-29) and both times the resolution was "verify live," which is a human step. This makes it a machine step.

### PropSignal

The 2026-06-29 entry — migrations 018/019 unapplied while `invitations`, `org_billing`, `usage_events` shipped RLS "correct on inspection" — is the canonical form. PropSignal is on Supabase, so it *has* `supabase_migrations.schema_migrations`, and `supabase migration list` will show the local/remote gap. That's the cheapest available win in the whole stack: **`supabase migration list` against the production project, right now, is one command and answers a question that has been open in the ledger since June.** But note what it cannot tell you: no checksum column [4] means it cannot detect that 006's `dj_modify` policy file was edited after it ran, and `pg_policies` is the only thing that can. The RentCast learning-layer pattern repeats here — a guard that was fail-open on CI, whose 16-suite test "ran nowhere."

### JARVIS

Same class, different medium. The loop configs (`bin/loops/configs/*.loop.json`) are written by `routing/apply.ps1` from `routing/policy.json`. That's a code↔config pair with the same drift property: `apply.ps1` writing successfully is not evidence that the running loop is on the intended route. `routing/resolve.ps1 -Workload <id>` is the version-table analogue; an assertion that the live config's model id matches what resolve returns is the startup check. Given §8's rule that pinned full model ids matter because "an alias that shifts under a Class A workload is a silent re-route," this is the same argument with the same shape: **a silent re-route and a silent schema gap are both "the artifact you reviewed is not the artifact running."**

Also: `bin/loops/lessons/` and `curate.ps1`. The lesson ledger is a database the loops read. If a loop reads a lesson field that curate stopped writing, nothing fails — same class, and it's exactly why `[GT] seam never fired` sat at 0 bytes for months.

## How this connects to the wiki

- **Strengthens:** `[[spec-code-drift]]` — this is the same failure mode one layer down. Spec↔code drift is caught by a merge gate; code↔schema drift is caught by a *runtime* gate, because the schema isn't in the repo and the merge gate can't see it. Worth cross-linking as siblings under one drift-gate family.
- **Strengthens:** `[[supabase-rls]]` — supplies the enforcement layer the page currently lacks. Its "deny-all default, USING/WITH CHECK" mechanics are all *file* mechanics; the missing half is "and here is how you prove the policy is in the database," which is `pg_policies` in a startup assertion.
- **Strengthens:** `[[2026-06-29-altego-rls-prep]]` and `[[2026-06-24-prop-signal-migration-017-gate]]` — both ended at "verify live." This generalizes that manual verify step into a mechanism.
- **Strengthens:** `[[2026-08-17-auctus-portal-auth-files]]` — the `process.env.VERCEL` shared-signal observation in that audit is an instance of the monitor-dependency rule stated generally here.
- **Contradicts (partially):** nothing in the wiki asserts the opposite. But the auctus-portal `SystemStatus` schema check reads, in the code comments, as though the fourth silent-config fault is *closed*. It is not — it is narrowed to one table's existence. If any page or brief records that check as the remediation, correct it.
- **New page worth writing:** `[[schema-code-drift-gates]]` — the concept page: version table vs. checksum vs. shape assertion, the three-tool column comparison, why "ran somewhere" fails, the startup-assertion placement question on serverless, and the monitor-independence rule.
- **New page worth writing:** `[[health-check-independence]]` — the monitor-dependency rule with the AWS taxonomy, K8s startup-probe rationale, and Borgmon meta-monitoring. It generalizes well past databases and is a rule Kenneth will reuse on JARVIS's own cockpit (the StatusBus phantom-error entry in memory is the same class: "the cockpit error badge lies both ways; agent-usage.log is truth").

## Where we're uncertain

- **Next.js `register()` throw semantics are unspecified in the docs.** The docs say it "must complete before the server is ready to handle requests" [12] but say nothing about failure. Docs fetched were version 16.3.3 (lastUpdated 2026-08-25); auctus-portal is on `next: ^15.5.0` — a caret range, so the installed version is whatever the lockfile resolved, and I did not verify it. Design the gate on an explicit module-scoped flag read by handlers, not on throw.
- **Prisma 8 has restructured its migrate CLI.** The commands in main are `db migrate` / `migration status` / `migrate-drift-check`, with `markerHash` / `migrationHash` in the document types [2b] — not the `migrate deploy` / `migrate status` widely cited from Prisma 5–6. I deliberately cited the `_prisma_migrations` *persistence* layer (stable in prisma-engines) rather than CLI command semantics or exit codes, which I could not verify for the current version. Kenneth doesn't use Prisma, so this is background, not load-bearing.
- **I could not read the Flyway schema-history column list from an official page** — the Redgate documentation page describes purpose and states, not columns. Column names are triangulated from two Redgate-hosted articles [1b, 1c]; the CRC32 algorithm and the three validate conditions *are* from official docs [1a, 1c]. Treat the exact column list as `(unverified)`; the checksum-exists claim is confirmed.
- **The AWS Builders' Library article** was extracted from AWS's own PDF (`d1.awsstatic.com`) because the HTML now redirects to a JS-rendered `builder.aws.com` page. Quotes are verbatim from that PDF; the PDF carries no revision date I could read, so the article's currency is unverified.
- **I did not query any live database.** Every auctus-portal claim is static source analysis of the repo at `C:\Users\lionelke\Downloads\auctus-portal`, branch `master`, HEAD `1d3e749`, on 2026-08-27. Whether production's schema currently matches `db/schema.sql` is exactly the question this brief says nobody can answer — and I can't answer it either. That's the point.
- **The `blobDriver()` supabase branch** — I read the driver-selection comment and the Postgres/local branches but did not read the Supabase Storage implementation end to end. The claim that bucket provisioning is separate from `db:push` is verified (they're different npm scripts); the claim that nothing checks bucket *existence* at runtime is `(inference)` from `SystemStatus` checking only `blobDriver() !== "local"`, which is an env-var-derived value.

## If Kenneth wants to push further

1. **Run `supabase migration list` against the PropSignal production project.** One command, and it closes a ledger entry that has been open since 2026-06-29. Then run the harder version: dump `pg_policies` for the tables in migrations 006/018/019 and diff against what the files say. That second step is the checksum-drift check Supabase cannot do for you, and it's the one that would have caught the 006 `dj_modify` case.
2. **Design the manifest generator, not the manifest.** A hand-maintained `(table, column)` list drifts the same way the schema does — you'd be adding a third artifact to keep in sync. The interesting version generates the manifest from `db/schema.sql` at build time (parse the `create table` blocks) so the manifest is derived, not maintained, and a schema edit automatically widens the assertion. That's a small, contained build step and it makes the gate self-updating. Worth a second pass to work out the parsing boundary — and worth auditing, because a manifest generator that silently parses nothing produces an assertion that passes against everything, which is `les-00009` (a fully-skipped suite exits 0) in a new costume.

## Sources

Accessed 2026-08-27. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Redgate Flyway documentation.**
   a. Validate command — https://documentation.red-gate.com/flyway/reference/commands/validate — the three validation failure conditions, verbatim. Tier: **primary**.
   b. Flyway schema history table — https://documentation.red-gate.com/fd/flyway-schema-history-table-273973417.html — purpose and migration states; does *not* list columns. Tier: **primary**.
   c. "Exploring the Flyway Schema History Table" / "Flyway's Validate Command Explained Simply", Redgate Hub — https://www.red-gate.com/hub/product-learning/flyway/exploring-the-flyway-schema-history-table/ — column names and the CRC32 algorithm. Tier: **trade** (vendor-hosted practitioner writing, not reference docs).
2. **Prisma engine source.**
   a. `schema-engine/connectors/sql-schema-connector/src/sql_migration_persistence.rs` — https://raw.githubusercontent.com/prisma/prisma-engines/main/schema-engine/connectors/sql-schema-connector/src/sql_migration_persistence.rs — read directly: `record_migration_started_impl` (checksum + started_at written *before* the migration runs), `record_successful_step`, `record_failed_step`, `mark_migration_rolled_back_by_id`, `baseline_initialize`. Tier: **primary**.
   b. `packages/…/cli/src/orm/migrate.ts` — https://raw.githubusercontent.com/prisma/prisma/main/packages/1-framework/3-tooling/cli/src/orm/migrate.ts — Prisma 8's restructured migrate surface (`markerHash`, `migrationHash`). Tier: **primary**.
3. **golang-migrate source.** `database/postgres/postgres.go` and `migrate.go` — https://raw.githubusercontent.com/golang-migrate/migrate/master/database/postgres/postgres.go — read directly: `schema_migrations (version bigint not null primary key, dirty boolean not null)`, `SetVersion` as TRUNCATE+INSERT, `Version()` mapping `undefined_table` → `NilVersion, false, nil`, `Lock()` via `pg_advisory_lock`, `runMigrations` setting dirty=true before and false after. Tier: **primary**.
4. **Supabase CLI source.** `apps/cli-go/pkg/migration/history.go` — https://raw.githubusercontent.com/supabase/cli/main/apps/cli-go/pkg/migration/history.go — read directly: `CREATE TABLE IF NOT EXISTS supabase_migrations.schema_migrations (version text NOT NULL PRIMARY KEY)` + `statements text[]` + `name text`, **no checksum column**; `seed_files (path text PK, hash text NOT NULL)` for contrast; `UPSERT_MIGRATION_VERSION` (the repair path); `SET lock_timeout = '4s'`. Tier: **primary**.
5. **Supabase CLI reference — `supabase migration list`.** https://supabase.com/docs/reference/cli/supabase-migration-list — LOCAL/REMOTE/TIME comparison; `migration repair --status applied` inserts a record without executing. Tier: **primary**.
6. **node-pg-migrate source.** `src/runner.ts` — https://raw.githubusercontent.com/salsita/node-pg-migrate/main/src/runner.ts — read directly: `pgmigrations (id SERIAL PRIMARY KEY, name varchar(255) NOT NULL, run_on timestamp NOT NULL)`, no checksum; `PG_MIGRATE_LOCK_ID = 7_241_865_325_823_964`; `lock()` defaulting to `pg_try_advisory_lock` + fail; `checkOrder()` positional out-of-order detection. Tier: **primary**.
7. **Rails source.** `activerecord/lib/active_record/migration.rb` — https://raw.githubusercontent.com/rails/rails/main/activerecord/lib/active_record/migration.rb — read directly: `PendingMigrationError`, `check_pending_migrations`, `check_all_pending!`, the `CheckPending` Rack middleware with `ActiveSupport::FileUpdateChecker`, `maintain_test_schema!` → `load_schema_if_pending!`, and `pending_migration_versions = migrations.collect(&:version) - get_all_versions`. Tier: **primary**.
8. **PostgreSQL docs — Explicit Locking (13.3.5, Advisory Locks).** https://www.postgresql.org/docs/current/explicit-locking.html — session-level locks survive rollback; transaction-level auto-release. Tier: **primary**.
9. **PostgreSQL docs — Frontend/Backend Protocol, Message Flow.** https://www.postgresql.org/docs/current/protocol-flow.html — multi-statement simple Query runs in an implicit transaction block; implicit commit at end of message, implicit rollback on error. Tier: **primary**.
10. **Kubernetes docs — Liveness, Readiness and Startup Probes.** https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/ — startup probe gates liveness/readiness; the Caution on cascading failures from misconfigured liveness probes. Tier: **primary**.
11. **PostgreSQL docs — System Information Functions (`to_regclass`).** https://www.postgresql.org/docs/current/functions-info.html — returns NULL rather than throwing when the name is not found. Tier: **primary**.
12. **Next.js docs — How to set up instrumentation.** https://nextjs.org/docs/app/guides/instrumentation — `register()` called once per server instance, must complete before the server is ready to handle requests; `NEXT_RUNTIME` gating. Docs version 16.3.3, lastUpdated 2026-08-25. Tier: **primary**.
13. **Amazon Builders' Library — "Implementing health checks," David Yanacek.** https://d1.awsstatic.com/builderslibrary/pdfs/implementing-health-checks.pdf — health-check taxonomy (liveness / local / dependency), the false-positive-across-the-fleet tension, the "deep enough… but not deep enough" example, fail-open caveats, and the health-check-thread blind spot. Text extracted from AWS's own PDF; the HTML URL now redirects to a JS-rendered page. Tier: **primary** (vendor engineering reference, first-party).
14. **Google SRE Book — "Practical Alerting from Time-Series Data."** https://sre.google/sre-book/practical-alerting/ — Borgmon exports rule-runtime metrics "for monitoring the monitoring"; ≥2 global replicas to remove the SPOF. Tier: **primary**.
15. **PostgreSQL docs — CREATE TABLE, `IF NOT EXISTS`.** https://www.postgresql.org/docs/current/sql-createtable.html — "A notice is issued in this case. Note that there is no guarantee that the existing relation is anything like the one that would have been created." Tier: **primary**.
16. **Google SRE Book — "Monitoring Distributed Systems."** https://sre.google/sre-book/monitoring-distributed-systems/ — symptom-vs-cause alerting; "The rules that catch real incidents most often should be as simple, predictable, and reliable as possible." Checked for a monitor-independence statement; it does not contain one. Tier: **primary**.
17. **auctus-portal source**, `C:\Users\lionelke\Downloads\auctus-portal`, branch `master`, HEAD `1d3e749`, read 2026-08-27: `db/schema.sql`, `scripts/db-push.mjs`, `components/SystemStatus.tsx`, `lib/store.ts`, `lib/db.ts`, `lib/blob.ts`, `lib/store-shape.ts`, `lib/types.ts`, `lib/events.ts`, `scripts/smoke.mjs`, `scripts/smoke-flows.mjs`, `app/admin/page.tsx`, `package.json`. Tier: **primary**.

### Triangulation notes

- **"A migration version table records a claim, not a fact about the schema"**: triangulated across [4] (`UPSERT_MIGRATION_VERSION` used by `migration repair`), [5] (repair `--status applied` "inserts a new record… without executing"), [2a] (`baseline_initialize` creates the table with no migration run), and [1b] (Flyway baseline). Four independent tools all ship a first-class command that writes a version row without running DDL. They converge completely; this is not a quirk of one implementation, it's a required capability for adopting a tool onto an existing database — which is exactly why the version number can't be the last word.
- **"Checksum support is not universal"**: triangulated across direct source reads of [3] (golang-migrate: version + dirty only), [4] (Supabase: version + statements + name, and the *seed* table has a hash while the migration table doesn't), [6] (node-pg-migrate: id + name + run_on) versus [1a/1c] (Flyway CRC32) and [2a] (Prisma SHA-256). Sharp split, and it correlates with tool age/target: the two tools built as products with drift as a named concern store checksums; the three built as thin runners don't. The Supabase seed-table asymmetry is the strongest single piece of evidence, because it shows the authors reached for a hash when they wanted one and chose not to for migrations.
- **"History-shaped tables detect out-of-order migrations; scalar-shaped ones can't"**: [7] (Rails set difference over one-row-per-version) and [6] (node-pg-migrate's positional `checkOrder` over the full run list) versus [3] (golang-migrate's TRUNCATE + single row). The two history-shaped tools each independently implemented an out-of-order detector; the scalar-shaped one has no place to put one. Converges cleanly on the state-shape argument.
- **"A monitor must not share a dependency with the fault it reports"**: [13] (AWS: local health checks are safe *because* they "test resources that are not shared with the server's peers"; the health-check-thread-exits blind spot), [10] (K8s: startup probe exists to prevent liveness from evaluating an uninitialized process; the cascading-failure Caution), [14] (Borgmon meta-monitoring + replica diversity). Three independent large-scale operators, three different mechanisms, one principle. [16] was checked as a fourth and does **not** support it — the SRE book's monitoring chapter is about symptom-vs-cause, not monitor independence. Reporting that as a non-find rather than stretching it.
