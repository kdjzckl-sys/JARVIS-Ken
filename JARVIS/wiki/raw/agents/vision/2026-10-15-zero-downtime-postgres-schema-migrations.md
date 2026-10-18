---
agent: vision
query: Zero-downtime Postgres schema migrations — the lock level each ALTER TABLE takes, lock_timeout and the lock queue pile-up, expand/contract, NOT VALID constraints, CREATE INDEX CONCURRENTLY, and backfills that don't block writes
date: 2026-10-15
mode: concept
domain: stack-internals
top_finding: Table size is not what decides whether a migration causes an outage. What decides it is how long the DDL waits in the lock queue. An ALTER TABLE waiting for ACCESS EXCLUSIVE blocks every later SELECT on that table, and Postgres's default lock_timeout of 0 means it waits forever. Both of Kenneth's migration runners (Alt. Ego and auctus-portal `db-push.mjs`) send a whole .sql file as one simple-query message. That makes the file a single implicit transaction, with no lock_timeout, re-run in full on every push. So every lock any statement ever takes is held until the last statement finishes, and CREATE INDEX CONCURRENTLY can't be added to these files at all.
applies_to: [alt-ego, auctus, jarvis, general]
connects_to: [supabase, alt-ego, auctus-systems-and-ops, 2026-09-28-forward-migration-defaults-absent-permission-deny, 2026-10-04-postgres-row-locking-job-queues-skip-locked, 2026-09-14-postgres-connection-management-serverless-pooling, 2026-10-09-postgres-backup-pitr-restore-drills, 2026-06-14-transaction-isolation-levels-postgres-write-skew, 2026-06-11-postgres-indexing-btree-gin-partial-explain]
---

# Zero-downtime Postgres schema migrations

## Mode
Concept. This is a technique Kenneth will need the first time Alt. Ego or the portal changes the schema of a table that has live traffic. That hasn't happened yet, which makes now the cheap time to get the runner right. Where the mechanics matter they're taken from the PG 18 docs at dossier depth.

## Answer
Whether a migration is "safe" depends on two things: **which lock mode it takes** and **how long it holds or waits for that lock**. Row count matters much less. Most `ALTER TABLE` forms take `ACCESS EXCLUSIVE`, which conflicts with every lock mode, including the `ACCESS SHARE` a plain `SELECT` takes [1][2]. A DDL statement that *waits* for that lock behind one long-running transaction joins the queue, and every later query on the table then waits behind it. One slow report plus a metadata-only `ADD COLUMN` adds up to a full outage [7]. There are four standard defenses. (1) Set a short `lock_timeout` and retry, so the DDL fails fast instead of stalling the queue [4]. (2) Use the low-lock variants: `CREATE INDEX CONCURRENTLY`, constraints added `NOT VALID` and then `VALIDATE`d, and `SET NOT NULL` proven by a CHECK [2][3]. (3) Backfill in small committed batches, never in one `UPDATE`. (4) **Expand/contract**: every schema step must be compatible with both the code currently running and the code about to deploy.

## How it works

**1. Lock modes that matter for DDL (PG 18 docs [1][2]).**

| Operation | Lock | Blocks SELECT? | Blocks writes? |
|---|---|---|---|
| Most `ALTER TABLE` (ADD/DROP COLUMN, ALTER TYPE, ENABLE RLS, SET NOT NULL, RENAME…) | ACCESS EXCLUSIVE | **yes** | yes |
| `ADD FOREIGN KEY`, `ENABLE/DISABLE TRIGGER`, `CREATE TRIGGER` | SHARE ROW EXCLUSIVE (on **both** tables for FK) | no | yes |
| `CREATE INDEX` (plain) | SHARE | no | **yes, for the whole build** [3] |
| `CREATE INDEX CONCURRENTLY`, `VALIDATE CONSTRAINT`, `SET STATISTICS`, `ANALYZE` | SHARE UPDATE EXCLUSIVE | no | no |

The rules come straight from the docs. "An ACCESS EXCLUSIVE lock is acquired unless explicitly noted." When one statement has several subcommands, "the lock acquired will be the strictest one required by any subcommand" [2]. "Only an ACCESS EXCLUSIVE lock blocks a SELECT (without FOR UPDATE/SHARE)" [1]. And "Once acquired, a lock is normally held until the end of the transaction" [1]. That last rule matters most for Kenneth's runners (§How this applies).

**2. Lock time vs. rewrite time.** These are separate costs.
- *Metadata-only (fast once the lock is granted):* `ADD COLUMN` with no default or a **non-volatile** default. The value is "stored in the table's metadata… In neither case is a rewrite of the table required" [2]. Dropping a column is also metadata-only. Changing `text`↔`varchar` needs neither a rewrite nor an index rebuild [2].
- *Full rewrite (time scales with the table, and it holds ACCESS EXCLUSIVE throughout):* `ADD COLUMN ... DEFAULT clock_timestamp()` or any volatile default, a stored generated column, an identity column, a domain column with constraints [2], and most `ALTER COLUMN TYPE` changes. A rewrite can "temporarily require as much as double the disk space" [2].
- *Full scan under ACCESS EXCLUSIVE:* `SET NOT NULL` scans the whole table "unless NOT VALID is specified; however, if a valid CHECK constraint exists… which proves no NULL can exist, then the table scan is skipped" [2].

Even a metadata-only change still needs the ACCESS EXCLUSIVE lock for an instant. A fast change can therefore still cause an outage, because the outage comes from the wait (point 3).

**3. The lock queue pile-up.** Postgres grants locks roughly in arrival order. A new request that conflicts with a request already *waiting* queues behind it, even if it is compatible with the lock currently held. The sequence:
1. T1, a long `SELECT` or a transaction left idle, holds ACCESS SHARE on `users`.
2. The migration asks for ACCESS EXCLUSIVE on `users` and waits behind T1.
3. Every new `SELECT * FROM users` asks for ACCESS SHARE. It conflicts with the *waiting* ACCESS EXCLUSIVE, so it queues behind the migration.
4. The app now has zero throughput on `users` until T1 finishes, even though T1 and the new SELECTs never conflicted with each other.

GitLab's migration guide describes this exactly: "The lock request is waiting in a queue and it may also block other queries on the users table once it has been enqueued… A more pernicious effect is blocking the transactions that would usually not conflict" [7]. (The primary source for the FIFO wait-queue rule is `src/backend/storage/lmgr/README` in the Postgres source. I did not re-read it this run, so the load-bearing citation here is the trade source plus the conflict table [1].)

**4. `lock_timeout` is the circuit breaker.** It aborts "any statement that waits longer than the specified amount of time while attempting to acquire a lock… The time limit applies separately to each lock acquisition attempt… A value of zero (the default) disables the timeout" [4]. Set it per migration session, not in `postgresql.conf`, which "would affect all sessions" [4]. Setting `lock_timeout` equal to or above `statement_timeout` is "pointless" because the statement timeout always fires first [4]. Typical values: `lock_timeout = '2s'`–`'5s'`, wrapped in a retry with backoff. GitLab's helper "would repeatedly try the same transaction at different time intervals until it succeeded" [7]. `idle_in_transaction_session_timeout` kills the classic T1 in the sequence above, a session left idle with an open transaction, which "can be used to ensure that idle sessions do not hold locks for an unreasonable amount of time" [4].

**5. `CREATE INDEX CONCURRENTLY` (CIC) [3].**
- A plain `CREATE INDEX` lets reads continue, but writers "will block until the index build is finished" [3].
- CIC does two table scans across three transactions. It waits for existing writers before each scan, then for every snapshot older than the second scan. It is slower overall and doesn't block writes.
- **It "cannot" run inside a transaction block** [3].
- If it fails (deadlock, or a uniqueness violation), it leaves an **INVALID** index behind. The planner ignores it, but it "will still consume update overhead". A failed *unique* CIC keeps enforcing uniqueness [3]. To recover, drop it and retry, or run `REINDEX INDEX CONCURRENTLY`. Find leftovers with `select indexrelid::regclass from pg_index where not indisvalid;`.
- Only one CIC can run per table at a time. CIC isn't supported on a partitioned parent: build it on each partition, then create the parent index, which is metadata-only [3].

**6. `NOT VALID` → `VALIDATE`: split enforcement from proof.** Adding a CHECK or FK with `NOT VALID` skips the scan of existing rows. The constraint still applies to new inserts and updates. `VALIDATE CONSTRAINT` then scans under only SHARE UPDATE EXCLUSIVE, because "it knows that other transactions will be enforcing the constraint for rows that they insert or update" [2]. Validating an FK also takes ROW SHARE on the referenced table [2]. **PG 18 extends `NOT VALID` to not-null constraints** [2], so on PG 18 you can add NOT NULL without a blocking scan directly. Before PG 18 the standard workaround is:
```sql
alter table t add constraint t_x_nn check (x is not null) not valid;  -- instant
alter table t validate constraint t_x_nn;                              -- scans, writes continue
alter table t alter column x set not null;                             -- scan skipped: CHECK proves it [2]
alter table t drop constraint t_x_nn;
```

**7. Backfills.** A single `UPDATE t SET new_col = f(old_col)` is one transaction. It row-locks every row it touches until commit, creates one dead tuple per row, and blocks vacuum horizons the whole time. The pattern instead: loop over primary-key ranges (`where id > $last order by id limit 1000`), **commit each batch**, sleep between batches, make the loop resumable (store `$last`), and make it idempotent (`where new_col is null`). GitLab: "prefer migrating data in batches… Consider using a batched background migration for any reasonably large workload" [7]. The batching rules here are standard practice. The specific numbers are mine (inference), not from a source.

**8. Expand/contract (parallel change).** Any change that breaks the old code's assumptions (rename, type change, split, or drop) becomes a sequence of deploys:
1. **Expand.** Add the new column or table. It must be nullable, or have a non-volatile default, so it's metadata-only. Old code ignores it.
2. **Dual-write.** Deploy code that writes both old and new.
3. **Backfill** in batches (point 7).
4. **Switch reads** to the new column. Add constraints `NOT VALID` → `VALIDATE`.
5. **Contract.** Once no running code references the old column, stop writing it, then drop it in a *later* deploy.

The reason for this: during any rollout, and on any **rollback**, the *previous* code version runs against the *new* schema. (inference) On Vercel, instant rollback points traffic at an older deployment without touching the database. A schema step that the previous deployment can't tolerate turns your rollback button into a second outage.

## How this applies to Kenneth's stack

**Both migration runners make every push one implicit transaction with no lock timeout.** Verified in source, 2026-10-15:
- `Alt.-Ego-/server/scripts/db-push.mjs:44-50` (repo HEAD `5ae624d`) loops over `migrations/neon/*.sql` and runs `await client.query(sql)` once per **whole file**.
- `auctus-portal/scripts/db-push.mjs:28-38` (HEAD `1d3e749`) does `client.query(sql)` on all of `db/schema.sql` in one call.
- node-postgres sends a parameterless query over the simple-query protocol (from node-postgres docs; not re-fetched this run). Per the protocol spec, a simple Query message with several statements "are executed as a single transaction… an implicit transaction block" [5]. Combined with "a lock is… held until the end of the transaction" [1], **every lock any statement in the file takes is held until the last statement in that file finishes.**
- `grep -niE 'lock_timeout|statement_timeout'` over both migration directories gives **zero hits**, so the default `0` (wait forever) applies [4].

Four consequences:

1. **The rerun-everything model pays every historical lock on every push.** Both runners advertise idempotent re-runs as "the normal workflow" (db-push headers). In the portal that means `schema.sql:124-128`, five `alter table … enable row level security` statements, runs on every push. ENABLE RLS isn't in ALTER TABLE's list of exceptions, so it takes ACCESS EXCLUSIVE [2]. (inference, unverified: I believe Postgres takes the relation lock before it discovers RLS is already on, so the no-op still locks. No local Postgres was available to prove it. Proof recipe: in session A, `begin; select * from portal_clients limit 1;` and hold it open; in session B, run the push; in session C, `select 1 from portal_clients` and check whether C hangs, and confirm with `select locktype, mode, granted from pg_locks where relation='portal_clients'::regclass`.) If that inference holds, a push made while any transaction is open on `portal_clients` queues, and **every client and admin page read stalls behind it until that transaction ends**. No timeout is set. The tables are tiny today, so impact is milliseconds-to-seconds and this is a P3 operational risk, not a vuln. It grows with the longest concurrent transaction, not with table size.

2. **CIC can't be added to either system as written.** `CREATE INDEX CONCURRENTLY` "cannot" run in a transaction block [3], and a multi-statement file *is* one [5]. (inference from those two docs, consistent with Postgres's PreventInTransactionBlock behavior: the push will error.) Alt. Ego's fastest-growing table is `events`, which is append-only analytics with three indexes in `0002_events.sql:68-72`. The first index added to it once it has volume will be a plain `CREATE INDEX` that blocks every insert for the whole build, unless the runner learns to run some files outside a transaction. (inference) `create index if not exists` on an index that already exists probably still opens the table under SHARE before the name check, so re-running all of `0001`/`0002` may take a brief write lock on each indexed table on every push. This is unverified, and the same pg_locks recipe tests it.

3. **The runner tells Kenneth to use the wrong connection string.** The Alt. Ego runner's missing-URL error says "Neon → … → **pooled** connection string" (`db-push.mjs:22`). Neon's pooler is PgBouncer in transaction mode. Neon lists schema migrations as **Direct**, because "Tools may not support transaction pooling," and session `SET` isn't supported through the pooler [6]. Today it works because each file is one transaction. Once the runner adds `SET lock_timeout` as a separate query, or runs CIC as its own statement, the pooler will silently drop the session setting. Use the unpooled `DATABASE_URL_UNPOOLED` for `db:push`, or put `SET LOCAL lock_timeout` inside each transaction.

4. **Neither runner can express "add a column" yet.** Lesson les-00010 already established this: `create table if not exists` can't widen a table. So the **first** real ALTER is coming, and it should land on a runner built for it. Pair this with the 09-28 rule: a new capability column gets `default false`, never `default true`, because a non-volatile default is returned for every existing row the instant the statement commits [2].

**The fix, sized S.** It's one shared pattern for both repos:
- Add a `schema_migrations(filename text primary key, applied_at timestamptz)` ledger and **apply each file once**, instead of re-running everything idempotently. This ends point 1 at the root.
- Wrap each normal file in an explicit transaction: `begin; set local lock_timeout = '3s'; set local statement_timeout = '60s'; <file>; insert into schema_migrations …; commit;` On a lock timeout, retry about 5 times with backoff.
- Files containing `-- migrate:no-transaction` run statement-by-statement outside a transaction, for CIC and `DROP INDEX CONCURRENTLY`. Afterwards, assert `select count(*) from pg_index where not indisvalid` = 0.
- Use the direct, not pooled, connection [6].
- Set `idle_in_transaction_session_timeout` on the app's own role (`alter role … set …`) so an app bug can't be the T1 that wedges a deploy [4].

**PropSignal (Supabase).** Migrations 027/028 are recorded as not applied (memory). Before applying them, read each one for the constructs listed in point 2 of How it works, such as volatile defaults, type changes and plain `CREATE INDEX` on large tables. (not verified this run: whether the Supabase CLI wraps each migration file in a transaction. Check it before relying on CIC there.)

**Today's honest scale.** Alt. Ego has never had a real user (memory), and the portal has a handful of clients. Any migration run today is zero-downtime by accident. This brief is worth acting on *before* the beta launch, because the runner is the part you can't fix during an incident.

**Not an attack class.** This is availability and operational correctness, with no adversary. Wire 2 (an Ultron mini-audit) isn't warranted. The runner fix is Stark-sized build work.

## How this connects to the wiki
- Strengthens: `[[2026-09-28-forward-migration-defaults-absent-permission-deny]]` — same ADD COLUMN DEFAULT mechanic [2], here seen from the lock and rewrite side rather than the authorization side.
- Strengthens: `[[2026-10-04-postgres-row-locking-job-queues-skip-locked]]` — that brief covered row locks. This one covers table locks and the wait queue that sits above them.
- Strengthens: `[[2026-09-14-postgres-connection-management-serverless-pooling]]` — transaction-mode pooling breaks session `SET`, which is concretely why migrations need the direct connection [6].
- Strengthens: `[[2026-10-09-postgres-backup-pitr-restore-drills]]` — a failed expand/contract step is recovered by rolling *forward*, while PITR is the last resort. Do a restore drill before the first destructive "contract" step.
- Strengthens: `[[supabase]]`, `[[alt-ego]]`, `[[auctus-systems-and-ops]]` — migration runner posture is a stack fact.
- New page worth writing: `[[postgres-lock-queue]]` — the pile-up mechanic is recurring and cross-cutting (DDL, `VACUUM FULL`, `REINDEX`, `REFRESH MATERIALIZED VIEW`).
- New page worth writing: `[[expand-contract-migrations]]` — the deploy-sequencing rule, including the point that rollback runs the old code against the new schema.

## Where we're uncertain
- **Whether a no-op `ENABLE ROW LEVEL SECURITY` and an `IF NOT EXISTS` index on an existing index still take their locks.** Inference, unverified, with no local Postgres available. The pg_locks recipe above settles it in five minutes on a Neon branch. Consequence 1 depends on the answer. The pile-up mechanic itself doesn't.
- **The FIFO lock-queue rule** is cited to GitLab (trade) [7] plus the conflict table [1], not to the lmgr README (primary, not read this run).
- **node-postgres uses simple-query for parameterless queries.** Known library behavior, not re-fetched this run.
- **Neon's Postgres major version** is taken as 18 from the 10-09 brief. PG 18's `NOT NULL … NOT VALID` only applies if that's true. Run `select version();` before relying on it.
- The batch sizes and timeout values (1000 rows, 2–5 s) are conventional starting points (inference), not sourced constants.

## If Kenneth wants to push further
- Run the pg_locks experiment on a throwaway Neon branch. It converts both inferences into facts and doubles as the regression test for the new runner. The test should be able to fail: run it against today's runner first and show the session C stall.
- A second pass on **online table rewrites without ACCESS EXCLUSIVE**: `pg_repack`, `pg_squeeze`, the shadow-table-and-swap pattern, and logical replication for major-version upgrades. Relevant once `events` is large enough that a type change matters.

## Sources

Accessed 2026-10-15. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **PostgreSQL 18 — 13.3 Explicit Locking.** https://www.postgresql.org/docs/current/explicit-locking.html — lock modes, which commands take each, conflict table, "only ACCESS EXCLUSIVE blocks a SELECT," locks held to end of transaction. Tier: primary.
2. **PostgreSQL 18 — ALTER TABLE.** https://www.postgresql.org/docs/current/sql-altertable.html — default ACCESS EXCLUSIVE and the per-subform exceptions; ADD COLUMN default/rewrite rules; NOT VALID / VALIDATE locking (incl. not-null in PG 18); SET NOT NULL scan skip via CHECK; ALTER TYPE rewrite rules; 2× disk. Tier: primary.
3. **PostgreSQL 18 — CREATE INDEX, "Building Indexes Concurrently."** https://www.postgresql.org/docs/current/sql-createindex.html — writers blocked by plain build; CIC phases, invalid-index failure mode, unique caveat, not in a transaction block, partitioned tables. Tier: primary.
4. **PostgreSQL 18 — 19.11 Client Connection Defaults.** https://www.postgresql.org/docs/current/runtime-config-client.html — `lock_timeout` (per-acquisition, default 0), `statement_timeout`, `idle_in_transaction_session_timeout`, `transaction_timeout`; don't set them in postgresql.conf. Tier: primary.
5. **PostgreSQL 18 — 54.2.2.1 Multiple Statements in a Simple Query.** https://www.postgresql.org/docs/current/protocol-flow.html — multi-statement Query message = one implicit transaction block, abandoned at first error. Tier: primary.
6. **Neon — Connection pooling.** https://neon.com/docs/connect/connection-pooling — PgBouncer `pool_mode=transaction`; SET/RESET and session advisory locks unsupported through the pooler; schema migrations → direct connection. Tier: primary (vendor docs).
7. **GitLab — Migration Style Guide.** https://docs.gitlab.com/development/migration_style_guide/ — lock-queue blocking of non-conflicting queries, lock-retry helper with per-attempt lock_timeout, two-step FK validation, batched background migrations. Tier: trade.
8. **Kenneth's source, read 2026-10-15.** `Alt.-Ego-/server/scripts/db-push.mjs` (HEAD `5ae624d`), `Alt.-Ego-/server/migrations/neon/0001_init.sql`, `0002_events.sql`; `auctus-portal/scripts/db-push.mjs`, `auctus-portal/db/schema.sql` (HEAD `1d3e749`). Tier: primary (source).
9. **node-postgres docs — queries / simple vs extended protocol.** https://node-postgres.com/features/queries — not re-fetched this run; cited from known library behavior. Tier: primary (not re-verified).

Save to: JARVIS/wiki/raw/agents/vision/2026-10-15-zero-downtime-postgres-schema-migrations.md — ready to /ingest after save.
