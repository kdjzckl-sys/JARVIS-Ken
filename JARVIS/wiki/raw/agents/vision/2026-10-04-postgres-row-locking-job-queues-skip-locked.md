---
agent: vision
query: Postgres row locking as a concurrency primitive. Covers SELECT ... FOR UPDATE / NOWAIT / SKIP LOCKED, advisory locks vs row locks, and building a correct job queue on Postgres without a lost or double-run job
date: 2026-10-04
mode: concept
domain: cs-fundamentals
top_finding: A lock tells you who holds a row right now. It cannot tell you who held it when your work finishes. Both of Kenneth's Postgres codebases get the claim right and the hand-back wrong. auctus-portal's webhook lease (`lib/events.ts`) claims atomically, but `completeEvent` and `releaseEvent` carry no holder or fencing token. A handler that outlives the 5-minute lease can delete or complete a claim another instance re-took. Alt. Ego's credential mint comment says the `ON CONFLICT DO NOTHING` + fallback-SELECT CTE has no race window. The Postgres docs say the opposite: under Read Committed the fallback SELECT cannot see a row committed by the concurrent inserter, so the losing request returns 500. Both fail closed (no double-run, no corrupt row), so these are P3 correctness items, not exploits. The portal's store-wide `pg_advisory_xact_lock` is the right primitive for its scale and pooler. It has no `lock_timeout`, so one stalled holder queues every write in the portal.
applies_to: [auctus, alt-ego, jarvis]
connects_to: [auctus-systems-and-ops, alt-ego, jarvis, supabase-auth-model]
---

# Postgres row locking as a concurrency primitive: FOR UPDATE, SKIP LOCKED, advisory locks, and a queue that never loses or double-runs a job

## Mode
**Concept**, grounded in code. I read `auctus-portal` @`1d3e749` (`lib/db.ts`, `lib/store-pg.ts`, `lib/events.ts`, call sites of `mutate`/`claimEvent` in `app/api/webhooks/*`) and Alt. Ego @`2812a56` (`server/routes/_db.js`, `server/routes/credentials.js:286-335`, `server/migrations/neon/0001_init.sql:230-253`). I re-fetched the Postgres `SELECT`, Transaction Isolation and Explicit Locking pages today [1][2][3]. JARVIS keeps no queues in Postgres, so it gets only the transfer lesson.

## Answer
Postgres gives you three concurrency tools, and they solve different problems:

- **Row locks** (`SELECT ... FOR UPDATE` and its weaker siblings) serialize writers on *specific rows*. They are held until the transaction ends [3].
- **`NOWAIT` / `SKIP LOCKED`** change what happens when a row is already locked. `NOWAIT` errors. `SKIP LOCKED` pretends the row isn't there. The docs call that "an inconsistent view of the data … not suitable for general purpose work" and recommend it only for "multiple consumers accessing a queue-like table" [1].
- **Advisory locks** lock an *application-defined number*, not a row. They come in two scopes: session-level, which ignores rollback, and transaction-level, which releases at commit or rollback [3].

A correct Postgres job queue has three parts:
1. **Claim** with `UPDATE ... WHERE id = (SELECT id ... FOR UPDATE SKIP LOCKED LIMIT 1) RETURNING`. Each worker gets a different row and none of them block.
2. **Make the claim durable** as a lease (`locked_until`) plus a holder token, so a crashed worker's job comes back.
3. **Fence every completion and release on that token**, so a worker whose lease expired cannot overwrite the worker that re-took the job.

Most homegrown queues get step 1 right. The lost-job and double-run bugs live in steps 2 and 3.

## How it works

**1. What a row lock actually guarantees under Read Committed.** `UPDATE`, `DELETE` and `SELECT FOR UPDATE/SHARE` find rows "committed as of the command start time". If a found row is being changed by another transaction, the second command waits. When the first commits, "the search condition of the command (the `WHERE` clause) is re-evaluated to see if the updated version of the row still matches", and "it is the updated version of the row that is locked and returned" [2]. Two consequences:
- `UPDATE jobs SET status='running' WHERE id=$1 AND status='queued'` is already a correct compare-and-set. The loser re-checks `status='queued'` against the winner's committed row, matches zero rows, and gets back `rowCount = 0`. No explicit lock is needed for a single-row CAS. The `WHERE` predicate *is* the lock condition.
- The re-check covers only the target row. Any other table your `WHERE` or subquery read was seen at the statement snapshot. This is the "EvalPlanQual" edge: a predicate that joins a second table can pass on stale data.

**2. The four row-lock strengths** [3]. `FOR UPDATE` blocks every other lock and every write. `FOR NO KEY UPDATE` (what a plain `UPDATE` that doesn't touch a key takes) does not block `FOR KEY SHARE`. `FOR SHARE` lets readers share and blocks writers. `FOR KEY SHARE` is what foreign-key checks take. In practice: lock with `FOR NO KEY UPDATE` when you'll update non-key columns, so you don't block child-table inserts that FK-reference the row. Plain `FOR UPDATE` is the conservative default.

**3. `NOWAIT` vs `SKIP LOCKED` vs waiting.**
- Waiting (the default) is right when the work *must* happen on that row: a balance, a single document.
- `NOWAIT` is right when contention means "someone else is already doing it, tell the user". It raises `55P03 lock_not_available`. Use it for a "this record is being edited" UX.
- `SKIP LOCKED` is right only when *any* row will do, which is the queue case. Both modifiers "apply only to the row-level lock(s)"; the table-level `ROW SHARE` lock is still taken normally [1].
- A setting that is easy to miss: **`lock_timeout`** bounds the *wait* on any lock, row or advisory, and **`idle_in_transaction_session_timeout`** kills a session that holds locks while doing nothing. Without them, "waiting" means "forever, if the holder is stuck".

**4. Queue anatomy and the canonical claim.**
```sql
-- claim one job (at-least-once, lease-based)
UPDATE jobs SET status='running', locked_by=$worker, lease_token=gen_random_uuid(),
       locked_until=now() + interval '5 minutes', attempts=attempts+1
WHERE id = (
  SELECT id FROM jobs
  WHERE status='queued' AND run_at <= now()
     OR (status='running' AND locked_until < now())   -- reclaim expired leases
  ORDER BY run_at
  FOR UPDATE SKIP LOCKED
  LIMIT 1)
RETURNING id, lease_token, payload;
```
Three details matter:
- **The `LIMIT` lives inside the subquery.** The docs warn that a top-level `ORDER BY` plus a locking clause can return rows out of order under Read Committed, because sorting happens before locking [1].
- **For advisory-lock queues the same ordering trap is worse.** `SELECT pg_advisory_lock(id) FROM foo WHERE id > N LIMIT 100` is flagged "danger!", because `LIMIT` "is not guaranteed to be applied before the locking function is executed". You can acquire locks you never release [3]. Lock in an outer query over a limited subquery.
- **Index the claim predicate.** A partial index such as `ON jobs(run_at) WHERE status='queued'` keeps the claim cheap as the done-pile grows.

**5. Two ways to hold a job, and why the lease wins.**
- *Hold the row lock for the whole job* (claim with `FOR UPDATE SKIP LOCKED`, do the work, `DELETE`, `COMMIT`, all in one transaction). This is exactly-once with respect to the DB: a crash rolls back and the row reappears. The cost: a transaction stays open for as long as the job runs. It pins a pooled connection, holds back vacuum's xmin horizon, and in PgBouncer transaction mode it occupies a real server connection the whole time. It's fine for millisecond jobs. It's wrong for anything that calls an external API.
- *Lease*. Claim and commit immediately, work outside any transaction, then complete. Connections are free during the work. The price is that "I hold this job" is now a timestamp, not a lock, and timestamps expire under a slow worker. That brings in step 3 of the Answer.

**6. Fencing: the part everyone skips.** Kleppmann's argument [5] applies to any lease: a holder can stall (GC pause, cold start, slow vendor API) past expiry. A second holder takes over. Then the first wakes and writes. The fix is a **fencing token**, a value that changes on every claim and is required on every write that ends the claim:
```sql
UPDATE jobs SET status='done' WHERE id=$1 AND lease_token=$2;          -- complete
UPDATE jobs SET status='queued', locked_until=NULL
       WHERE id=$1 AND lease_token=$2;                                  -- release
```
`rowCount = 0` means you lost the lease. Stop, and don't report success. Without the token, "complete" and "release" are blind writes against whoever holds the row now.

**7. Advisory locks: scope is everything.** Session-level advisory locks "do not honor transaction semantics: a lock acquired during a transaction that is later rolled back will still be held following the rollback" [3]. Behind PgBouncer in **transaction** pooling mode a "session" is not yours. Your next statement may run on a different server connection, so a session advisory lock can be orphaned on a connection another client then inherits. PgBouncer's feature matrix lists session-level advisory locks as unsupported in transaction mode [4]. Transaction-level `pg_advisory_xact_lock` is safe there, because it lives and dies inside one transaction, which transaction pooling keeps on one server connection.

When to use which:
- **Advisory lock**: mutual exclusion over something that isn't a single row. Examples: "only one cron runner", or "serialize all mutations to a document store spread across tables".
- **Row lock**: everything that *is* a row.

**8. `INSERT ... ON CONFLICT` is not a lock, and its visibility is surprising.** `ON CONFLICT DO UPDATE` "will either insert or update", even against a row from a concurrent transaction "not yet visible" to the command [2]. That makes it a correct atomic upsert/claim. `ON CONFLICT DO NOTHING`, however, "may have insertion not proceed for a row due to the outcome of another transaction whose effects are not visible to the `INSERT` snapshot" [2]. So a *same-statement* fallback `SELECT` for the conflicting row reads the old snapshot and **finds nothing**. The safe forms:
- use `DO UPDATE SET k = EXCLUDED.k RETURNING *` (a no-op update that returns the row), or
- re-select in a **second statement**, which gets a fresh snapshot under Read Committed.

## How this applies to Kenneth's stack

### Auctus portal (`auctus-portal` @`1d3e749`)

**a. Store-wide advisory lock: right primitive, missing timeout.** `lib/db.ts:85` runs `select pg_advisory_xact_lock($1)` inside `begin … commit`, and the comment at `:77-79` gives the correct reason for xact scope over session scope ("a session lock leaked by a crashed lambda would wedge the whole portal"). That matches §7 and is correct behind the pooled `6543`/`-pooler` URL the file asks for (`:12-14`). Every `mutate()` (`lib/store-pg.ts:83-97`) is serialized on one key: 15 call sites across admin, auth, messages, sign, pay and both webhooks. At the portal's volume (one operator, a handful of clients) global serialization is the simpler, correct choice. The gap: `grep lock_timeout|statement_timeout|idle_in_transaction` over the repo returns **nothing**. A `mutate` callback that stalls (an `await` on anything slow inside `fn`, since `fn` may be async at `:84-94`) holds the lock while every other lambda's `mutate` waits until the 10 s `connectionTimeoutMillis` (`:52`)... or longer, because that timeout bounds *acquiring a pooled client*, not waiting on the lock. Fix: `await client.query("set local lock_timeout = '5s'")` (and optionally `set local statement_timeout = '15s'`) right after `begin` in `withStoreLock`. That turns a wedge into a fast, retryable error. Effort: XS.

**b. Webhook lease claim: correct claim, unfenced hand-back (P3).** `lib/events.ts:103-110` is a textbook lease claim via `ON CONFLICT (id) DO UPDATE ... WHERE completed_at IS NULL AND at < now() - LEASE` with `RETURNING`. Per §8 it is atomic, and exactly one concurrent caller gets the row. The hand-back is the problem:
- `completeEvent` → `update portal_events set completed_at = now() where id = $1` (`:154`)
- `releaseEvent` → `delete from portal_events where id = $1 and completed_at is null` (`:181`)

Neither carries a holder or token. Scenario: instance A claims a Stripe event, then stalls past `LEASE_MS` (5 min, `:70`; the default is configurable via env). Stripe retries, and instance B reclaims through the takeover branch. A now throws and calls `releaseEvent`, which **deletes B's live claim**. A third delivery can then claim and run the handler while B is still running: a double-apply. Or A finishes and calls `completeEvent` while B is mid-flight, so `isCompleted` returns true to the next retry before B's work is durable. The window needs a >5-minute handler, which today's handlers don't approach, and `mutate` inside the handler still serializes the store writes. So this is P3 latent, not live. Fix (S): add `claim_token uuid` to `portal_events`, set `claim_token = gen_random_uuid()` in both the insert and the takeover `DO UPDATE`, `RETURNING claim_token`, and require `AND claim_token = $2` on `:154` and `:181`. Treat `rowCount = 0` as "lost the lease": log it, never ack 200. This is the same pattern as the ledger's open `store-pg.ts:131-135` item (add a CAS predicate to `ON CONFLICT DO UPDATE`), the second time this repo has shown a correct claim with an unguarded follow-up write.

**c. Ledger items this topic closes the theory on.** `sendForSignature` (`admin/actions.ts:515-549`, open P2) reads outside the lock, calls OpenSign, then mutates. That is §5's lease shape without a lease. The fix the ledger names ("reserve slot inside first mutate, complete inside second") *is* the claim→work→fenced-complete pattern. The reservation needs a token that the second `mutate` checks. Otherwise two admins reserve, the second overwrites the first's reservation, and both send.

### Alt. Ego (`Alt.-Ego-` @`2812a56`, Neon)

**d. The mint CTE's "no race window" comment is wrong; it fails closed (P3).** `server/routes/credentials.js:288-292` says the insert and fallback read "are the same statement against the same snapshot, so that window doesn't exist." The statement (`:308-324`) is `WITH ins AS (INSERT ... ON CONFLICT (user_id, course_slug, completed_at) DO NOTHING RETURNING *) SELECT ... FROM ins UNION ALL SELECT ... FROM credentials WHERE ... AND NOT EXISTS (SELECT 1 FROM ins)`. Per §8 and [2], when two mints for the same key race, the loser's `INSERT` waits for the winner, then does nothing. Its fallback `SELECT` runs on the **pre-statement snapshot** and cannot see the winner's row, so the query returns zero rows. `:326-328` then returns **500 `internal_error`** instead of `action: 'existing'`. No duplicate credential is created: the `unique (user_id, course_slug, completed_at)` at `0001_init.sql:250` holds. The real cost is a spurious error on a double-click, plus a comment that will mislead the next reader. Fix (XS): replace `DO NOTHING` with `DO UPDATE SET user_id = EXCLUDED.user_id RETURNING *, (xmax = 0) AS _minted`. `xmax = 0` is the widely used inserted-vs-updated tell. It relies on an implementation detail, so flag it in the code comment. Or, on an empty result, re-run the plain `SELECT` as a second statement.

**e. Dead helper with a stale contract.** `tx()` (`_db.js:83-97`) documents itself as "Used where a read and a dependent write must not interleave … the credential mint path". `grep 'tx('` finds no caller. Worse, a bare `BEGIN` read-then-insert under Read Committed would *not* prevent that interleave without `FOR UPDATE` or a unique constraint (§1). Delete it, or fix the comment so nobody reaches for it believing a transaction is a lock.

### JARVIS
JARVIS queues on files (the agent bus under `runtime/`, `goals/<slug>/run` lockfiles), not Postgres, so none of the SQL applies directly. The **lease + fencing** lesson transfers exactly. The open ledger item on `goals/[slug]/run/route.ts:53-69` (stat+writeFile lock) needs `O_EXCL` for the claim. If that lock ever gets a staleness timeout, it also needs a token in the lockfile that the runner re-checks before it writes results. Otherwise a slow `claude -p` that outlives the timeout writes over its successor. Same failure as §6, different substrate.

## How this connects to the wiki
- [[auctus-systems-and-ops]]: the portal's webhook ledger and `mutate` store are the live instances (§a–c).
- [[alt-ego]]: credential mint idempotency (§d).
- [[jarvis]]: file-lock analogue (JARVIS section).
- [[supabase-auth-model]]: the portal still runs on Supabase/Neon pooled endpoints, which is why §7's pooler point decides session vs xact advisory locks.
- Prior Vision briefs this builds on: `2026-06-14` transaction isolation, `2026-08-07` atomic writes / lost-update on file stores, `2026-08-24` data-modifying CTEs + `ON CONFLICT ... WHERE`, `2026-09-14` connection management under serverless pooling, `2026-09-24` webhook exactly-once (claim vs lease). This brief is the missing piece under the 09-24 one: *how* a lease must be handed back.

## Where we're uncertain
- **Portal §b exploitability is reasoned, not reproduced.** I did not run two instances against a 5-minute stall. The ordering is straight from the code plus [2], but there was no measurement.
- **Alt. Ego §d is from the docs plus reading, not a race test.** A reproduction needs two concurrent connections, with one transaction holding an uncommitted insert of the same key while the other runs the CTE. It is cheap to do in `psql`, and it's the first thing to try before changing the code.
- **`xmax = 0` as an inserted-flag** is folklore that works on current Postgres but isn't a documented contract. Prefer the second-statement re-select if that matters.
- **PgBouncer's transaction-mode advisory-lock caveat [4]** is cited from the PgBouncer features page, which I did not re-fetch this run. Neon and Supabase run their own pooler builds (Supavisor on Supabase). I believe the transaction-mode semantics are the same, but I have not verified it per vendor.
- I did not check whether `mutate` callbacks today ever `await` external I/O inside the lock. §a's wedge risk is the *mechanism*; whether any current call site triggers it is unchecked.

## If Kenneth wants to push further
1. Two-terminal `psql` drill (~15 min): reproduce §1's WHERE re-check, `NOWAIT`'s `55P03`, `SKIP LOCKED` handing two workers different rows, and §8's empty fallback SELECT. Once seen, never forgotten.
2. Read the claim query of a production Postgres queue (`graphile-worker`, `pg-boss`, or `river` for Go) and find where each puts its fencing check. That's the lesson in 30 lines of real code.
3. Apply §a and §b in the portal together: one migration (`claim_token`), two predicate edits, one `set local lock_timeout`.

## Sources
Accessed 2026-10-04. Tiers: **primary** (spec / official docs / source), **trade**, **scraped**.

1. **PostgreSQL docs, `SELECT`: The Locking Clause.** https://www.postgresql.org/docs/current/sql-select.html. NOWAIT/SKIP LOCKED semantics, the "queue-like table" guidance, table-level `ROW SHARE` still taken, ORDER BY + locking out-of-order caveat. Tier: primary (fetched today).
2. **PostgreSQL docs, 13.2 Transaction Isolation (Read Committed).** https://www.postgresql.org/docs/current/transaction-iso.html. WHERE re-evaluation on the updated row version; `ON CONFLICT DO UPDATE` always inserts-or-updates; `DO NOTHING` may not proceed due to a transaction not visible to the INSERT snapshot. Tier: primary (fetched today).
3. **PostgreSQL docs, 13.3 Explicit Locking.** https://www.postgresql.org/docs/current/explicit-locking.html. Row-lock modes; session vs transaction advisory locks; advisory-lock + LIMIT "danger!" example. Tier: primary (fetched today).
4. **PgBouncer, Features (pooling-mode SQL feature map).** https://www.pgbouncer.org/features.html. Session-level advisory locks unsupported in transaction pooling. Tier: primary (not re-fetched this run).
5. **Martin Kleppmann, "How to do distributed locking," 2016-02-08.** https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html. Fencing tokens; why a lease without one is unsafe under process pauses. Tier: trade (author-authoritative; not re-fetched this run).
6. **Source read:** `auctus-portal` @`1d3e749` `lib/db.ts:17,52,75-97`, `lib/store-pg.ts:74-141`, `lib/events.ts:60-73,100-181`; `Alt.-Ego-` @`2812a56` `server/routes/_db.js:77-97`, `server/routes/credentials.js:286-335`, `server/migrations/neon/0001_init.sql:230-253`. Tier: primary.

### Triangulation notes
- **ON CONFLICT DO NOTHING visibility**: doc text [2] plus the Alt. Ego statement shape (§d). The doc states the mechanism directly, so this is not inferred.
- **Session advisory locks vs poolers**: Postgres's own "do not honor transaction semantics" [3] plus PgBouncer's mode matrix [4] plus the portal author's independent reasoning at `lib/db.ts:77-79`. Three sources agree.
- **Fencing**: Kleppmann [5] for the general argument; the portal's own `releaseEvent` comment (`:176-177`) already guards against deleting a *completed* claim, which shows the author saw half the problem. The other half is the live claim.

Save to: JARVIS/wiki/raw/agents/vision/2026-10-04-postgres-row-locking-job-queues-skip-locked.md
