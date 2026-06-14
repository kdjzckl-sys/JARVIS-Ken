---
agent: vision
query: Database transaction isolation levels and the anomalies each permits, grounded in PostgreSQL/Supabase (MVCC, no true READ UNCOMMITTED, SSI), with a concrete write-skew race under REPEATABLE READ
date: 2026-06-14
mode: concept
domain: cs-fundamentals
top_finding: Postgres has only 3 real isolation levels (READ UNCOMMITTED == READ COMMITTED), its REPEATABLE READ is Snapshot Isolation that blocks phantoms but still permits write skew, and only SERIALIZABLE (SSI) closes that gap — at the cost of 40001 aborts the app must retry.
applies_to: [alt-ego, propsignal-ai, jarvis, general]
connects_to: [supabase-rls, supabase, supabase-auth-model, alt-ego, propsignal-ai, jarvis]
---

# Database Transaction Isolation Levels and the Anomalies Each Permits (PostgreSQL / Supabase)

## Mode
**concept** — this is a CS-fundamentals brick Kenneth will stand on every time two Alt. Ego users (or two retries) touch the same row concurrently. Shaped for retention: the anomaly taxonomy, how Postgres's MVCC actually maps the SQL-92 levels, the one race that bites you at the default level, and what to do on his stack. It's also the foundation under the idempotency brief's "SERIALIZABLE vs FOR UPDATE" choice ([[2026-06-10-idempotency-keys-safe-retries]]).

## Answer
The SQL standard names four isolation levels (READ UNCOMMITTED, READ COMMITTED, REPEATABLE READ, SERIALIZABLE) and defines them by which **anomalies** each forbids. Postgres implements only **three** of them internally — its READ UNCOMMITTED *behaves identically to* READ COMMITTED, "the only sensible way to map the standard isolation levels to PostgreSQL's multiversion concurrency control architecture" [1]. So in Postgres/Supabase you cannot actually read uncommitted (dirty) data — that whole row of the standard table is unreachable. The default level is **READ COMMITTED**. Two more things diverge from the textbook: (1) Postgres's **REPEATABLE READ is Snapshot Isolation**, which is *stronger* than the standard requires — it forbids phantom reads, which the standard allows at that level [1] — but it still permits **write skew**, an anomaly the SQL-92 spec never named [5]; and (2) Postgres's **SERIALIZABLE is SSI (Serializable Snapshot Isolation)** — it runs at snapshot-isolation speed but monitors read/write dependencies and **aborts** one transaction with `ERROR: could not serialize access` (SQLSTATE **40001**) rather than blocking, so the application **must be written to catch 40001 and retry** [1][4]. The load-bearing trap: at REPEATABLE READ, two transactions that each read a set of rows and then write based on what they read can both commit and leave the database in a state no serial order could produce. Only SERIALIZABLE closes it.

## How it works

### The anomaly taxonomy (what each level forbids)
The standard defines levels by phenomena, not mechanism [1][5]:

- **Dirty read** — you read a row another transaction wrote but hasn't committed. It might roll back; you read a value that never officially existed.
- **Non-repeatable read** — you read a row, another transaction commits an *update* to it, you read it again in the same transaction and get a different value.
- **Phantom read** — you run a predicate query (`WHERE class = 1`), another transaction *inserts/deletes* a row matching that predicate and commits, you re-run the query and the *set* of rows changed. (Non-repeatable = a row's value changed; phantom = membership of a set changed.)
- **Serialization anomaly** (the standard's catch-all for the rest) — a set of transactions all commit successfully but the result is inconsistent with **any** one-at-a-time (serial) ordering of them. **Write skew** and **read skew** live here.

**Table 13.1 from the Postgres docs [1]** — the critical column is "but not in PG":

| Level | Dirty read | Non-repeatable read | Phantom read | Serialization anomaly |
|---|---|---|---|---|
| Read uncommitted | Allowed by standard, **not in PG** | Possible | Possible | Possible |
| Read committed | Not possible | Possible | Possible | Possible |
| Repeatable read | Not possible | Not possible | Allowed by standard, **not in PG** | Possible |
| Serializable | Not possible | Not possible | Not possible | Not possible |

Two cells are where Postgres ≠ the standard: it never allows dirty reads at all (no true READ UNCOMMITTED), and its REPEATABLE READ never allows phantoms. The standard only says which anomalies *must not* occur; providing *stronger* guarantees is conformant [1].

### How each level is actually implemented (MVCC, not locks)
Postgres uses **MVCC** — every row version is tagged with the transaction that created it; readers never block writers and writers never block readers. Isolation is a question of *which snapshot* a statement sees:

- **READ COMMITTED (default):** each *statement* takes a **fresh snapshot** of all data committed up to the instant that statement starts [1]. So within one transaction, two `SELECT`s can disagree (non-repeatable read is possible). A write conflict (you `UPDATE` a row another transaction just committed an update to) silently re-evaluates against the *new* committed value rather than aborting.
- **REPEATABLE READ:** takes **one snapshot at the first statement** of the transaction and holds it for the whole transaction [1]. Every `SELECT` sees the same frozen world → no non-repeatable reads, no phantoms. This is **Snapshot Isolation** (the academic name). If you try to `UPDATE`/`DELETE` a row that a concurrent transaction has committed a change to, *your* transaction aborts: `ERROR: could not serialize access due to concurrent update` [1]. First-committer-wins.
- **SERIALIZABLE:** identical to REPEATABLE READ's snapshot behavior, **plus** it monitors for read/write dependency patterns that would break serializability [1]. Added in **PostgreSQL 9.1 (2011)** as **SSI** [2], based on Cahill/Röhm/Fekete's work [6][7].

### Why REPEATABLE READ (snapshot isolation) still permits write skew
Snapshot isolation prevents anomalies where transactions **write the same row**. It does **not** prevent anomalies where two transactions **read an overlapping set, then each write a *different* row** based on what they read — because they never write-conflict, first-committer-wins never fires, and both commit. The combined result violates an invariant that each transaction individually preserved. That's **write skew** [5].

The textbook case is **two doctors going off-call** (Cahill/Fekete) [6][7]. Invariant: *at least one doctor must remain on call.* Start: Alice and Bob both on call.

```sql
-- Both transactions run at REPEATABLE READ. Both start, taking their snapshots.

-- Transaction 1 (Alice wants off):
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT count(*) FROM doctors WHERE on_call = true;   -- sees 2 (Alice + Bob)
-- 2 >= 2, safe to remove myself:
UPDATE doctors SET on_call = false WHERE name = 'Alice';
COMMIT;   -- succeeds

-- Transaction 2 (Bob wants off), concurrent — its snapshot predates T1's commit:
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT count(*) FROM doctors WHERE on_call = true;   -- ALSO sees 2 (snapshot is frozen)
-- 2 >= 2, safe to remove myself:
UPDATE doctors SET on_call = false WHERE name = 'Bob';
COMMIT;   -- ALSO succeeds — different row, no write conflict
```

Both commit. **Now zero doctors are on call** — a state no serial order could produce (run serially, the second doctor would have seen count = 1 and been blocked). Neither transaction is a dirty/non-repeatable/phantom read; it's a pure serialization anomaly that snapshot isolation does not catch. The Postgres docs give the structurally identical "batch / cross-insert" variant (each transaction `SUM`s one class and `INSERT`s into the other) with the same outcome [1].

**Switch both to `SERIALIZABLE`** and SSI detects the read/write-dependency cycle (each transaction read what the other wrote) and aborts the second committer: `ERROR: could not serialize access due to read/write dependencies among transactions` (SQLSTATE 40001) [1]. The app retries it; on retry it sees count = 1 and correctly refuses.

### How SSI catches it without locking reads
To make SERIALIZABLE work at snapshot speed, Postgres uses **predicate locks** — non-blocking `SIReadLock` markers (visible in `pg_locks`) on the data a transaction *read* [1]. These never block anything and can't deadlock; they're bookkeeping so the engine can tell, at commit, "would this write have changed a read a concurrent transaction already did?" SSI tracks **rw-antidependencies** and aborts a transaction sitting at the "pivot" of a dangerous structure (a T_in → T_pivot → T_out pattern of rw-conflicts) [6][7]. Cost: predicate-lock memory, and **false-positive aborts** — SSI sometimes rolls back transactions that *would* have been fine, because it tracks conflicts conservatively. That's the price of no read locks.

### Related anomalies worth naming
- **Lost update:** two transactions read a value, both compute a new one, both write — one write is silently lost. At READ COMMITTED, `UPDATE x SET v = v + 1` is safe (the row lock + re-read protects it), but a read-then-write in *application code* (`SELECT v; … v+1; UPDATE`) is not — that's the classic lost update, and it needs `SELECT … FOR UPDATE`, an atomic SQL expression, or SERIALIZABLE.
- **Read skew:** you read row A, a concurrent transaction updates A and B and commits, you read B — A and B are now mutually inconsistent within your transaction. REPEATABLE READ's frozen snapshot eliminates read skew entirely; READ COMMITTED does not. The docs' `hits = 10` DELETE-misses-the-row example is a within-statement read-skew variant at READ COMMITTED [1].

## How this applies to Kenneth's stack

**The single most important fact for Supabase: the default is READ COMMITTED, and it does NOT prevent write skew or app-level lost updates.** Supabase runs stock Postgres, so every Server Action, Edge Function, and RPC that doesn't explicitly set an isolation level is at READ COMMITTED. RLS ([[supabase-rls]]) decides *which rows you may touch*; it says nothing about *concurrent consistency*. These are orthogonal — a policy-correct query can still lose an update or skew a write. Don't conflate "RLS passes" with "concurrency-safe."

**Alt. Ego — where write skew actually bites.** A gamified persona app is full of invariant-guarded counters and limited resources, which is exactly the write-skew shape:
- **"At most one active persona of type X"**, "claim this limited daily reward once", "only N seats in a challenge", "spend currency you have". The pattern *read a count → check an invariant → write a new row* is the doctors-on-call structure. Two fast taps (or two devices) both pass the check and both write.
- **Two defenses, pick deliberately:**
  1. Push the invariant into the **database as a constraint** so concurrency can't break it — a `UNIQUE` constraint (the [[2026-06-10-idempotency-keys-safe-retries]] lesson: the unique index *is* the lock), a `CHECK`, or an atomic `UPDATE … WHERE balance >= cost` that the row lock serializes. This is the cheapest and most robust; prefer it.
  2. When the invariant spans rows a constraint can't express (the on-call count, "sum of bets ≤ pool"), run that transaction at **SERIALIZABLE** and **wrap it in a 40001 retry loop**. There is no escaping the retry loop — SSI *will* abort transactions; an Alt. Ego backend without a generic "on SQLSTATE 40001, retry the whole transaction up to N times" wrapper is incorrect under concurrency, not merely slow.
- Keep SERIALIZABLE transactions **short and read-minimal** — fewer predicate locks, fewer false-positive aborts, less retry churn.

**Supabase pooler caveat (resolves the open question from the idempotency brief).** Supabase's transaction-mode pooler (Supavisor/PgBouncer) hands you a *different* backend connection per statement, so a multi-statement REPEATABLE READ / SERIALIZABLE transaction must run inside a single explicit `BEGIN … COMMIT` over one session — fire-and-forget statements through the transaction pooler will not share a snapshot. Run isolation-sensitive logic inside a Postgres **function/RPC** (one server-side transaction) or against the session-mode (direct, port 5432) connection, not as separate pooled calls. *(inference — consistent with how transaction pooling works; verify against current Supabase pooler docs before relying on it for money.)*

**PropSignal AI — the FastAPI POST routes.** The "generate signals for this address" flow reads state and writes derived rows; under the auth/multi-tenancy rebuild already on its gate-to-customer-#2 list ([[propsignal-ai]]), any read-modify-write that guards a per-customer quota or dedup wants either a DB constraint or SERIALIZABLE+retry — same toolkit. This is the concurrency layer beneath the idempotency-key work already specced for it.

**JARVIS — webhook/agent dispatch.** The not-yet-on SMS/email/Slack channels receive provider retries (memory: Twilio re-POSTs). The dedup there is a `UNIQUE` constraint on the provider message ID (idempotency brief), which is the *constraint* defense above — note that it's the same concurrency primitive as write-skew prevention, just expressed as uniqueness. If two retries race, the unique index serializes them; you do not need SERIALIZABLE for the dedup, only for invariants no single constraint can express.

## How this connects to the wiki
- **Strengthens:** `[[2026-06-10-idempotency-keys-safe-retries]]` — that brief offered "SERIALIZABLE vs SELECT FOR UPDATE vs locked_at" and flagged the pooler uncertainty; this is the foundation that explains *why* (snapshot isolation permits write skew, SERIALIZABLE aborts with 40001) and resolves the pooler note (single-session transaction or RPC).
- **Strengthens:** `[[supabase-rls]]` — sharpens the boundary: RLS is *authorization* (which rows), isolation is *concurrency* (consistent view). Both are "let the database enforce it, not app code," but they're orthogonal guarantees; a brief that conflates them is wrong.
- **Strengthens:** `[[supabase]]` — adds the "default is READ COMMITTED, no true READ UNCOMMITTED, SERIALIZABLE is SSI" facts to the platform hub; adds the transaction-pooler-snapshot footgun next to the service_role footgun.
- **Strengthens:** `[[2026-06-11-postgres-indexing-btree-gin-partial-explain]]` — predicate locks (`SIReadLock`) and serialization aborts are influenced by which rows a query touches; index choices that narrow the read set also narrow predicate-lock scope under SERIALIZABLE.
- **New page worth writing:** `[[transaction-isolation-levels]]` — concept page: the anomaly taxonomy, Postgres's 3-real-levels mapping, snapshot isolation vs serializability, write skew, SSI/40001-retry. The page Ultron cites when auditing any Alt. Ego/PropSignal concurrent-write route.
- **New page worth writing:** `[[mvcc]]` (stub) — Postgres multiversion concurrency control: row versions, snapshots, readers-don't-block-writers; the substrate under both isolation and indexing/VACUUM.

## Where we're uncertain
- **Version:** all level-mapping and the SSI behavior are current as of PostgreSQL 17 docs [1], verified against the "current" docs 2026-06-14; SSI has been in since 9.1 (2011) [2] and the model is stable. Supabase tracks recent Postgres majors, so this holds — but confirm the project's Postgres version if a behavior detail ever looks off.
- **The doctors-on-call SQL** is my reconstruction of the canonical Fekete/Cahill example [6][7] adapted to Postgres syntax; the *anomaly and outcome* are textbook and triangulated, the exact statements are illustrative (the Postgres docs' own example is the cross-insert/SUM variant [1], which I cite as the primary-source-verified version).
- **Supabase transaction-pooler snapshot behavior** is flagged `(inference)` above — load-bearing enough to verify against live Supabase pooler docs before shipping money-touching SERIALIZABLE logic.
- SSI's false-positive abort *rate* is workload-dependent; I make no quantitative claim. "Keep transactions short" is sound qualitative guidance [1], not a tuned number.

## If Kenneth wants to push further
1. A **dossier on `SELECT … FOR UPDATE` / `FOR NO KEY UPDATE` and `pg_advisory_lock`** — the pessimistic-locking alternative to SERIALIZABLE-and-retry, with the exact tradeoff (explicit locks block and can deadlock; SSI never blocks but aborts). This is the other half of the concurrency-control toolkit and directly informs the Alt. Ego "limited resource" routes.
2. A **focused verification of Supabase's pooler + multi-statement transactions** — resolve the inference above so the Alt. Ego implementation pattern (RPC vs session-mode vs transaction-pooler) is concrete, closing the same open thread the idempotency brief left.

## Sources

Accessed 2026-06-14. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering writing, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **PostgreSQL Documentation — Chapter 13.2, Transaction Isolation (current).** https://www.postgresql.org/docs/current/transaction-iso.html — Table 13.1, the READ UNCOMMITTED→READ COMMITTED mapping, REPEATABLE-READ-as-snapshot-isolation, phantom-not-in-PG, the cross-insert write-skew example, SSI/predicate-locks, 40001, "could not serialize access" messages. The load-bearing primary source. Tier: **primary**.
2. **PostgreSQL Wiki — Serializable (SSI).** https://wiki.postgresql.org/wiki/SSI — SSI shipped in PostgreSQL 9.1; black/white write-skew demo; predicate-lock behavior. Tier: **primary** (project wiki).
3. **PostgreSQL Documentation — `SET TRANSACTION`.** https://www.postgresql.org/docs/current/sql-set-transaction.html — syntax for setting isolation level per transaction (`BEGIN ISOLATION LEVEL …`). Tier: **primary**.
4. **PostgreSQL Documentation — Appendix A, Error Codes.** https://www.postgresql.org/docs/current/errcodes-appendix.html — Class 40 transaction-rollback codes; 40001 `serialization_failure`. Tier: **primary**.
5. **Berenson, Bernstein, Gray, Melton, O'Neil, O'Neil — "A Critique of ANSI SQL Isolation Levels"** (SIGMOD 1995). https://www.microsoft.com/en-us/research/publication/a-critique-of-ansi-sql-isolation-levels/ — the paper that named snapshot isolation and write skew (A5B), showing SQL-92's phenomena are underspecified and SI sits outside the lock-based hierarchy. Tier: **primary** (peer-reviewed paper).
6. **Fekete, Liarokapis, O'Neil, O'Neil, Shasha — "Making Snapshot Isolation Serializable"** (ACM TODS 2005). https://dl.acm.org/doi/10.1145/1071610.1071615 — the theory (dangerous-structure / pivot) Postgres SSI implements; source of the on-call/doctors write-skew exemplar lineage. Tier: **primary** (peer-reviewed paper).
7. **Cahill, Röhm, Fekete — "Serializable Isolation for Snapshot Databases"** (SIGMOD 2008 / TODS 2009). https://dl.acm.org/doi/10.1145/1376616.1376690 — the SSI algorithm (rw-antidependency tracking, abort the pivot) Postgres 9.1 adopted. Tier: **primary** (peer-reviewed paper).

### Triangulation notes
- **"Postgres has no true READ UNCOMMITTED; it maps to READ COMMITTED"**: stated verbatim in the Postgres docs [1]; consistent with the MVCC model where there is no mechanism to expose uncommitted row versions. No dissent.
- **"REPEATABLE READ = snapshot isolation, forbids phantoms but permits write skew"**: the docs [1] state RR is snapshot isolation and forbids phantoms ("not in PG"); the Berenson critique [5] establishes that snapshot isolation permits write skew (its anomaly A5B) and is *not* serializable. The two converge: Postgres RR is SI, SI is stronger than SQL-92 RR on phantoms but weaker than serializable on write skew. The docs' own SUM/cross-insert example [1] is a concrete write-skew instance, confirming it empirically.
- **"SERIALIZABLE is SSI, aborts with 40001, must be retried"**: docs [1] describe the predicate-lock/monitor mechanism and 40001; error-code appendix [4] confirms 40001 = serialization_failure; SIGMOD/TODS papers [6][7] supply the algorithm; wiki [2] dates it to 9.1. Four-way convergence on mechanism, signal, and version.
- **Doctors-on-call example**: the *pattern* (read-count → invariant-check → write-different-row) is the canonical write-skew shape across [5][6][7]; the Postgres docs [1] give a structurally identical primary-source example (different surface story). My SQL reconstruction is illustrative; the anomaly is verified.
