---
agent: vision
query: Postgres data-modifying CTEs — what a `with pruned as (delete ...)` branch actually sees and affects inside one statement, snapshot visibility between sibling branches, and why `on conflict do update ... where` is atomic where read-then-write is not
date: 2026-08-24
mode: concept
domain: cs-fundamentals
top_finding: Every sub-statement of one SQL statement runs under ONE snapshot, so a sibling CTE branch never sees another's writes — but `ON CONFLICT DO UPDATE` deliberately breaks that rule: the source locks the conflicting tuple FIRST (`table_tuple_lock`, nodeModifyTable.c:2768 in REL_18_STABLE) and only THEN evaluates the DO UPDATE `WHERE` against that freshly-locked, possibly-snapshot-invisible row (`ExecQual(onConflictSetWhere)`, :2883). That inversion — lock, then test — is the entire reason auctus-portal's lease takeover cannot race, and it is exactly what a `SELECT`→decide→`UPDATE` in application code cannot buy at any gap size.
applies_to: [auctus, alt-ego, jarvis, general]
connects_to: [transaction-isolation-levels-postgres-write-skew, atomic-writes-lost-update-toctou-file-state, idempotency-keys-safe-retries, rate-limiter-retention-horizon-shared-state, shape-validation-at-trust-boundaries, postgres-indexing-btree-gin-partial-explain, distributed-rate-limiting-instance-multiplication, auctus-systems-and-ops, supabase, jarvis]
---

# Postgres Data-Modifying CTEs, Snapshot Visibility, and Why `ON CONFLICT DO UPDATE ... WHERE` Is Atomic

`VERIFY: (1) INSERT ... ON CONFLICT DO UPDATE raises SQLSTATE 40001 "could not serialize access due to concurrent update" under REPEATABLE READ and SERIALIZABLE — this is in the SOURCE (nodeModifyTable.c, TM_Updated + IsolationUsesXactSnapshot()) and is NOT stated anywhere in the §13.2 isolation docs, which discuss only UPDATE/DELETE/MERGE/SELECT FOR UPDATE. The docs' "one of those two outcomes is guaranteed, even under high concurrency" is a READ COMMITTED guarantee only. (2) auctus-portal's magic-link single-use burn (app/api/auth/verify/route.ts:36-48) is a JavaScript check-then-act — read the link, test usedAt, set usedAt — and is correct ONLY because withStoreLock holds pg_advisory_xact_lock(4172026001) around the whole read-modify-write. The DB enforces nothing: portal_links has no partial unique index and no CAS predicate. Narrow the lock, shard it, or move that path off mutate() without rewriting the burn as a single UPDATE ... WHERE used_at IS NULL RETURNING, and magic links become replayable. (3) rateLimit()'s recent count in lib/store-pg.ts:172 IS computed against the PRE-delete snapshot — it sees every row the sibling DELETE branch is removing. It is correct today only because the two predicates (at < now()-W and at > now()-W) are exact complements under a single frozen now(). Nothing in the type system or a test enforces that disjointness.`

## Mode

**concept** — a semantics brick, shaped for retention, carrying dossier density on the ON CONFLICT half because that is where the load-bearing claim lives and where the docs are silent. It is downstream of an Ultron P1/P1-1 pair on auctus-portal (2026-08-22), so every example is Kenneth's own SQL rather than a textbook one. Deliberately does **not** re-tread the retention-horizon argument — that is settled in `[[2026-08-23-rate-limiter-retention-horizon-shared-state]]`. Today's question is narrower and different: *what does the statement actually see.*

## Answer

Two rules, and they point in opposite directions. That is the whole brief.

**Rule 1 — one statement, one snapshot.** "The sub-statements in `WITH` are executed concurrently with each other and with the main query. Therefore, when using data-modifying statements in `WITH`, the order in which the specified updates actually happen is unpredictable. **All the statements are executed with the same snapshot, so they cannot 'see' one another's effects on the target tables.** This alleviates the effects of the unpredictability of the actual order of row updates, and means that `RETURNING` data is the only way to communicate changes between different `WITH` sub-statements and the main query." [1, §7.8.4]. So in `with pruned as (delete ...), recent as (select count(*) ...)`, the `recent` branch counts the **pre-delete** rows. Always. Regardless of which branch the executor happens to run first.

**Rule 2 — `ON CONFLICT DO UPDATE` deliberately violates Rule 1, on purpose, and that is the feature.** The docs say the `WHERE` on the DO UPDATE arm is "evaluated last, after a conflict has been identified as a candidate to update," and that "all rows will be locked when the `ON CONFLICT DO UPDATE` action is taken" [2]. The source shows the order precisely: `table_tuple_lock(relation, conflictTid, ..., LockWaitBlock, ...)` at nodeModifyTable.c:2768, which **blocks until any concurrent writer of that row commits or rolls back** and yields the *latest* row version into the `existing` slot; then `ExecCheckTupleVisible` at :2874; then `econtext->ecxt_scantuple = existing;` and `ExecQual(onConflictSetWhere, econtext)` at :2883 [4]. The source comment states the consequence outright: *"This means we only ever continue when a new command in the current transaction could see the row, even though in READ COMMITTED mode the tuple will not be visible according to the current statement's snapshot."* [4]

That is **lock-then-test**. A `SELECT` → decide → `UPDATE` in application code is **test-then-lock**, and no amount of tightening the gap fixes it, because the window is not wall-clock — it is "between A's read and A's write, B read." Any interleaving, however brief, suffices.

The practical rule to memorize: **put the decision into the `WHERE` of the writing statement and let `RETURNING` tell you whether you won.** `rows.length === 1` is the win signal. A single SQL statement is the cheapest correct concurrency primitive available, and file-backed read-modify-write state has no equivalent — the point already established in `[[2026-08-07-atomic-writes-lost-update-toctou-file-state]]`; what's new here is the mapping from each check-then-act *shape* to the statement that collapses it.

## How it works

### 1. The snapshot rule, and the trap it sets

Kenneth's fixed rate limiter (lib/store-pg.ts:170-192) is the cleanest possible demonstration, because it is a data-modifying CTE that both prunes and counts the same table in one statement:

```sql
with pruned as (
   delete from portal_rate_events
    where bucket = $1
      and at < now() - ($3::double precision * interval '1 millisecond')
    returning 1
 ),
 recent as (
   select count(*)::int as n
     from portal_rate_events
    where bucket = $1
      and at > now() - ($3::double precision * interval '1 millisecond')
 ),
 ins as (
   insert into portal_rate_events (bucket)
   select $1 where (select n from recent) < $2
   returning 1
 )
 select (select n from recent) < $2 as allowed
```

**Is `n` computed pre- or post-delete? Pre-delete.** `recent` scans `portal_rate_events` under the statement's snapshot, in which `pruned`'s deletes have not happened and cannot happen. Rule 1 is unconditional; it does not depend on execution order, and the docs explicitly say the order is unpredictable anyway [1].

**So why is this correct?** Because the two predicates are exact complements. `pruned` takes `at < now() - W`; `recent` takes `at > now() - W`. Every row visible to `recent` is a row `pruned` is *not* deleting. The pre-delete snapshot is therefore indistinguishable from the post-delete one *for this count*.

That complementarity rests on a second fact worth naming: **`now()` is `transaction_timestamp()` and is frozen for the whole statement.** "Since these functions return the start time of the current transaction, their values do not change during the transaction. This is considered a feature" [11]. `clock_timestamp()`, by contrast, "returns the actual current time, and therefore its value changes even within a single SQL statement" [11]. Had the SQL used `clock_timestamp()`, the split point would drift between branches and a row could fall into both predicates or neither. `rateLimit` runs via `pool().query()` with no explicit `BEGIN`, so it is an implicit single-statement transaction and `now()` = the statement's start instant, shared by all four branches.

**The invariant to write down:** *in a prune-and-count statement, the prune predicate and the count predicate must be disjoint, or the count is computed over rows the same statement is deleting.* Nothing in Postgres, TypeScript, or a unit test enforces that; both predicates are `number` in the same position and the SQL is a string.

**Which way does it fail?** For a *limiter*, over-counting means denying more — fail-closed. Invert the design ("delete consumed credits, then count what's left") and the identical snapshot rule fails **open**: you'd count the credits you are in the middle of consuming. Same rule, opposite blast radius. That asymmetry is the reason to state the disjointness invariant explicitly rather than trusting that "it worked."

### 2. Data-modifying CTEs always run — even when nothing reads them

"Data-modifying statements in `WITH` are executed **exactly once, and always to completion**, independently of whether the primary query reads all (or indeed any) of their output. Notice that this is different from the rule for `SELECT` in `WITH`: as stated in the previous section, execution of a `SELECT` is carried only as far as the primary query demands its output." [1, §7.8.4]

In the limiter, nothing references `pruned` and nothing references `ins`. Both still run, exactly once. That is not luck or an optimizer accident — it is the documented contract, and it is what makes the pattern usable at all. (`pruned`'s `returning 1` is decorative here; it exists because the parser wants something referenceable if you ever do reference it. I did not verify against a live server whether a data-modifying CTE with *no* `RETURNING` at all parses — **(unverified)**; the docs say only that such statements "usually have `RETURNING` clauses" [1].)

The dangerous face of the same rule shows up in §6 below, where a link gets burned even though the session is refused.

### 3. "Do not modify a row twice in one statement"

"Trying to update the same row twice in a single statement is not supported. Only one of the modifications takes place, but it is not easy (and sometimes not possible) to reliably predict which one. This also applies to deleting a row that was already updated in the same statement: only the update is performed. Therefore you should generally avoid trying to modify a single row twice in a single statement. In particular avoid writing `WITH` sub-statements that could affect the same rows changed by the main statement or a sibling sub-statement. **The effects of such a statement will not be predictable.**" [1, §7.8.4]

The limiter is safe by construction: `pruned` only touches rows older than `now() - W`; `ins` only creates a row at `now()`, which cannot be older than `now() - W` for any positive `W`. The refactor that breaks it is obvious once named — a "touch the bucket" branch (`update portal_rate_events set at = now() where bucket = $1`) added alongside the delete would give the two branches overlapping targets, and per the rule *only the update is performed*, unpredictably. Silently.

### 4. What PG12 changed, and what it did not

PG12: "CTEs are automatically inlined if they have no side-effects, are not recursive, and are referenced only once in the query. Inlining can be prevented by specifying `MATERIALIZED`, or forced for multiply-referenced CTEs by specifying `NOT MATERIALIZED`. **Previously, CTEs were never inlined and were always evaluated before the rest of the query.**" [7]

Read against the limiter:

- **`pruned` and `ins` are unaffected.** They have side effects, so the inlining rule cannot reach them. Data-modifying CTEs remain optimization fences and remain governed by "exactly once, always to completion." `MATERIALIZED` / `NOT MATERIALIZED` are irrelevant to their correctness.
- **`recent` is affected, and in the direction you want.** It is a side-effect-free `SELECT` referenced **twice** — once in `ins`, once in the final `select` — so by the default rule it is *not* inlined, and per §7.8.3, "`WITH` queries ... are normally evaluated only once per execution of the parent query, even if they are referred to more than once by the parent query or sibling `WITH` queries" [1]. One evaluation means the value that gates the `INSERT` and the value returned as `allowed` are the same number by construction.
- **But do not lean on that.** Even if `recent` were inlined and evaluated twice, both evaluations run under the same snapshot with a frozen `now()`, so they would return the identical count regardless. The materialization guarantee here is belt-and-braces, not the load-bearing thing. Saying otherwise would be the folklore version.

The one place `NOT MATERIALIZED` genuinely matters is the pre-PG12 habit of writing `WITH` as a deliberate optimization fence — code carried forward from PG11 may quietly get inlined and re-planned now. That is a query-plan concern, not a correctness one, and belongs with `[[2026-06-11-postgres-indexing-btree-gin-partial-explain]]`.

### 5. `ON CONFLICT DO UPDATE`: the machinery, from the source

**The arbiter index is not optional and is not decoration.** "For `ON CONFLICT DO UPDATE`, a `conflict_target` *must* be provided." Inference: "All `table_name` unique indexes that, without regard to order, contain exactly the `conflict_target`-specified columns/expressions are inferred (chosen) as arbiter indexes." [2] The atomicity comes from the *unique index*, not from the SQL keyword. `on conflict (id)` on `portal_events` infers the primary-key index. Drop that index and the statement stops parsing — which is the right failure, loud and at deploy time.

**Speculative insertion (two phases).** From execIndexing.c's file header: "Speculative insertion is a two-phase mechanism used to implement `INSERT ... ON CONFLICT DO UPDATE/NOTHING`. The tuple is first inserted to the heap and update the indexes as usual, but if a constraint is violated, we can still back out the insertion without aborting the whole transaction." [5] The pre-check scan uses `InitDirtySnapshot` (execIndexing.c:743) — **a deliberately dirty snapshot that reads uncommitted rows**, because a snapshot-visible check would by definition miss the concurrent in-flight insert you are racing. When two backends collide, "one of the backends must back out first, and then wait, while the other one waits without backing out... we employ an arbitrary rule that the transaction with the higher XID backs out" — an anti-livelock tiebreak [5].

**Then the lock-then-test sequence** (nodeModifyTable.c, `ExecOnConflictUpdate`, identical structure in REL_17_STABLE and REL_18_STABLE [4]):

| Step | Line (REL_18_STABLE) | What it does |
|---|---|---|
| `table_tuple_lock(..., LockWaitBlock, ...)` | 2768 | Blocks on any concurrent writer; on success `existing` holds the **latest committed** row version |
| `TM_Invisible` + own xmin → `ERRCODE_CARDINALITY_VIOLATION` | 2805 | "ON CONFLICT DO UPDATE command cannot affect row a second time" |
| `TM_Updated` / `TM_Deleted` + `IsolationUsesXactSnapshot()` → `ERRCODE_T_R_SERIALIZATION_FAILURE` | 2828 / 2844 | 40001 under REPEATABLE READ / SERIALIZABLE |
| `TM_Updated` under READ COMMITTED → `return false` → `goto vlock` | ExecInsert:~1080 | Retries the whole INSERT internally; caller never sees it |
| `ExecCheckTupleVisible` | 2874 | Raises 40001 for the DO NOTHING path when the conflicting tuple isn't snapshot-visible and isolation demands it |
| `ecxt_scantuple = existing; ExecQual(onConflictSetWhere, ...)` | 2883 | **The `WHERE` is evaluated here — against the locked, current row** |

The docs corroborate the visibility inversion from the other side: "If a conflict originates in another transaction whose effects are not yet visible to the `INSERT`, the `UPDATE` clause will affect that row, **even though possibly no version of that row is conventionally visible to the command**." [3, §13.2.1]

**Isolation matters, and the docs undersell it.** §13.2.1 (Read Committed): "In Read Committed mode, each row proposed for insertion will either insert or update. Unless there are unrelated errors, one of those two outcomes is guaranteed." [3] §13.2.2 (Repeatable Read) says **nothing** about ON CONFLICT — I checked, and the section covers only UPDATE/DELETE/MERGE/SELECT FOR UPDATE/FOR SHARE. The source is where the answer lives: at REPEATABLE READ and above, a concurrent update of the conflicting row aborts your statement with 40001 instead of retrying it. **So "atomic insert-or-update, guaranteed" is a READ COMMITTED guarantee.** Raise the isolation level anywhere near an upsert and you owe the caller a retry loop. This is the ON CONFLICT-specific extension of the 40001-retry obligation established in `[[2026-06-14-transaction-isolation-levels-postgres-write-skew]]`.

**The two `WHERE`s are different clauses and get confused.** `insert ... on conflict (col) where <index_predicate> do update set ... where <condition>`. The first belongs to the *conflict target* and exists solely to infer a **partial** unique index. The second is the update filter — "Only rows for which this expression returns `true` will be updated" [2]. Swap them and you silently change which index arbitrates. In the DO UPDATE arm, `portal_events.` refers to the existing row and `excluded.` to the row proposed for insertion [2]; Kenneth's `claimEvent` qualifies both explicitly, which is the correct habit even where the parser would resolve it.

**The cardinality violation.** "`INSERT` with an `ON CONFLICT DO UPDATE` clause is a 'deterministic' statement. This means that the command will not be allowed to affect any single existing row more than once; a cardinality violation error will be raised when this situation arises." [2] Source hint: "Ensure that no rows proposed for insertion within the same command have duplicate constrained values." [4] Concretely: a multi-row `INSERT ... VALUES (a), (a) ON CONFLICT (id) DO UPDATE` errors out. This is dormant in the portal today because `persist()` loops one `INSERT` per client, but it arms the moment anyone writes a bulk upsert from an array — including an array derived from request input, at which point a duplicate id in a client-supplied payload is a caller-triggerable 500. De-duplicate before the statement, always.

**Do not "upgrade" to MERGE thinking it's equivalent.** The MERGE docs recommend the opposite direction: "You may also wish to consider using `INSERT ... ON CONFLICT` as an alternative statement which offers the ability to run an `UPDATE` if a concurrent `INSERT` occurs. **There are a variety of differences and restrictions between the two statement types and they are not interchangeable.**" [10] MERGE can raise a plain uniqueness violation under concurrency where ON CONFLICT would not.

### 6. Why the naive version loses, precisely

The pre-fix `claimEvent` used `on conflict (id) do nothing`, which made a claim a permanent flag. The obvious "fix in application code" is to read first:

```ts
const row = await q(`select completed_at, at from portal_events where id = $1`);
if (!row || (row.completed_at === null && olderThan(row.at, LEASE_MS))) {
  await q(`update portal_events set at = now() where id = $1`);   // or insert
  return true;
}
return false;
```

Trace two Stripe deliveries of the same event, both arriving after a stranded 6-minute-old claim:

1. **A** reads: `completed_at = null`, `at = T−6min`. Lease expired. A decides to take over.
2. **B** reads the same row and reaches the same decision. Nothing A has done is visible; A hasn't written yet.
3. A updates. B updates. Both return `true`. **Two handlers process the same payment.**

Read Committed's re-check does not save you here: "The search condition of the command (the `WHERE` clause) is re-evaluated to see if the updated version of the row still matches the search condition. If so, the second updater proceeds with its operation using the updated version of the row." [3, §13.2.1] — implemented by EvalPlanQual, which "re-run[s] the query from scratch for each modified tuple ... with the relation scan nodes tweaked to return only the current tuples" [6]. B's `WHERE` is `id = $1`. After A commits, the row's id is still `$1`. B's re-check passes and B wins too.

**The fix is to put the decision inside that re-evaluated `WHERE`.** Once the predicate is `completed_at is null and at < now() - lease`, EvalPlanQual works *for* you: B blocks on A's row lock, A commits with `at = now()`, B's predicate is re-evaluated against A's version, `at < now() - lease` is now false, B updates zero rows. That is a compare-and-swap, built out of the isolation machinery Postgres already runs.

`ON CONFLICT DO UPDATE ... WHERE` is that same CAS **plus** the row-doesn't-exist-yet case, in one statement. A bare `UPDATE ... WHERE` returns zero rows for a first-ever event, and you'd follow it with an `INSERT` — reintroducing a race between *those two* statements. Kenneth's shipped fix is right:

```sql
insert into portal_events (id, kind) values ($1, $2)
 on conflict (id) do update
   set at = now(), kind = excluded.kind
   where portal_events.completed_at is null
     and portal_events.at < now() - ($3 || ' milliseconds')::interval
 returning id
```

Three properties fall out, and each is worth stating separately because each closes a distinct P1-1 failure mode:

- **Unseen id** → the speculative insert succeeds → `RETURNING` yields one row → claimed.
- **Live claim, or completed** → conflict found, row locked, `WHERE` false → `ExecQual` returns false → `return true /* done with the tuple */` at :2887, **no update, no `RETURNING` row** → `rows.length === 0` → not claimed. A completed row matches no branch and can never be reclaimed.
- **Expired claim** → conflict found, row locked, `WHERE` true → update runs → one `RETURNING` row → exactly one concurrent caller can be that one, because the others are still queued on `table_tuple_lock` and will re-read `at = now()`.

The comment already in events.ts:95-99 — "The WHERE on a DO UPDATE runs against the existing row inside the same atomic statement, so the takeover decision cannot race" — is **correct**, and now has the source line numbers behind it.

### 7. Where one statement is not enough

An upsert can only arbitrate on what an index can express. Three cases where it can't:

- **The invariant spans rows or tables.** No arbiter index covers "this client's milestone and this client's message must move together." `SELECT ... FOR UPDATE` on the rows you read, acquired in a **fixed order** across all call sites (or you have traded a lost update for a deadlock), or an advisory lock.
- **The invariant is about rows that don't exist yet** — write skew, "at most N active X." There is no row to lock. `SERIALIZABLE` with a 40001 retry loop, or an advisory lock keyed on the predicate. This is the case `[[2026-06-14-transaction-isolation-levels-postgres-write-skew]]` settles.
- **The mutation is arbitrary application logic over an arbitrary row set** — which is exactly `mutate()`.

Advisory locks are the honest tool for the third case: "the system does not enforce their use — it is up to the application to use them correctly... a common use of advisory locks is to emulate pessimistic locking strategies typical of so-called 'flat file' data management systems" [9]. That sentence describes `lib/db.ts` verbatim. And Kenneth's choice of `pg_advisory_xact_lock` over the session-scoped variant is right for the reason the docs give: session-level locks "do not honor transaction semantics: a lock acquired during a transaction that is later rolled back will still be held following the rollback" [9] — a crashed Vercel lambda holding one would wedge the portal until the pooler recycled the connection. The code comment says exactly this.

### 8. The shape → statement table (the retention artifact)

| Check-then-act shape | Single-statement primitive | Win signal |
|---|---|---|
| create if absent | `insert ... on conflict do nothing returning id` | 1 row |
| claim if free **or lease expired** | `insert ... on conflict do update set ... where <reclaimable> returning id` | 1 row |
| consume exactly once | `update t set used_at = now() where k = $1 and used_at is null returning ...` | 1 row |
| decrement if available | `update t set n = n - 1 where k = $1 and n > 0 returning n` | 1 row |
| prune **and** count | data-modifying CTE — **predicates must be disjoint**, `now()` not `clock_timestamp()` | count is pre-delete |
| move a value between two rows | none — `FOR UPDATE` both, in a fixed key order |  |
| "at most N of X exist" | none — SERIALIZABLE + 40001 retry, or advisory lock on the predicate key |  |
| arbitrary logic over an arbitrary row set | none — `pg_advisory_xact_lock` + one transaction |  |

The last three rows are the honest part. Rows 1–5 are where Kenneth should be collapsing check-then-act and mostly isn't yet.

## How this applies to Kenneth's stack

### auctus-portal — `claimEvent` (P1-1, FIXED): correct, and now for a citable reason

The lease is right and the source backs the comment. Three watch items, none of which invalidate it:

1. **The atomicity is READ COMMITTED-specific.** `claimEvent` runs on the pool via `query()`, outside `withStoreLock`, so it is at the default level and safe today. If anyone ever wraps a payment path in `begin isolation level repeatable read`, an upsert inside it can throw 40001 and there is no retry anywhere in the portal. Worth a one-line comment at the `claimEvent` site saying the guarantee is level-dependent — that is the kind of assumption that silently expires two refactors later, the same way the 60-second webhook window armed the prune bug.
2. **`finiteEnv(PORTAL_EVENT_LEASE_MS)` is load-bearing in a way the SQL makes invisible.** The comment already records "eight concurrent claims, eight winners" when `LEASE_MS` was `NaN` — because `now() - ('NaN' || ' milliseconds')::interval` degrades the takeover predicate. The lock-then-test machinery is intact; the *predicate* evaporates. Atomicity guarantees the `WHERE` is evaluated exactly once against a locked row; it guarantees nothing about the `WHERE` being *meaningful*.
3. **`($3 || ' milliseconds')::interval` is string concatenation into a cast.** The value comes from `String(LEASE_MS)` after a finite-number guard, so it is not injectable today; note that the guard is what makes it safe, not the parameterization. `rateLimit` uses the better form — `$3::double precision * interval '1 millisecond'` — which needs no guard at all. Make that the house style.

### auctus-portal — `rateLimit` (P1, FIXED): correct, and one comment away from staying correct

The prune/count disjointness is the property that makes the pre-delete snapshot harmless, and it is currently undocumented while the *scoping* fix right above it gets 20 lines of comment. Add one line: `-- prune and count predicates are exact complements under one frozen now(); if they ever overlap, `recent` counts rows this statement is deleting.` The atomicity gap between the count and the conditional insert (C concurrent statements at count k all insert) is separately flagged in `[[2026-08-23-rate-limiter-retention-horizon-shared-state]]` and is not re-derived here — but note that it is *not* fixable by any rearrangement of these CTE branches, because Rule 1 forbids the branches from seeing each other. Fixing it needs either an advisory lock keyed on the bucket, or a counter-row design (`update ... set n = n + 1 where ... and n < $2 returning n`) that turns the limiter into row 4 of the table above.

### auctus-portal — the magic-link burn: the live one, and it's a genuine finding

`app/api/auth/verify/route.ts:36-48` reads the whole store, finds the link in JavaScript, tests `link.usedAt`, and sets it. Classic check-then-act. It is safe **only** because `withStoreLock` wraps it in `pg_advisory_xact_lock(4172026001)` — one global mutex for every mutation in the entire portal. The database enforces single-use nowhere: `portal_links` has `used_at timestamptz` with no partial unique index and no CAS predicate anywhere in the codebase.

That global lock is also a scaling ceiling: every admin edit, every message post, every link burn serializes on one lock id, and each one first does two unbounded full-table `SELECT`s (`READ_CLIENTS`, `READ_LINKS`) into JS. The obvious future optimization — narrow or shard the lock, or move hot single-row writes off `mutate()` — is precisely the change that makes magic links replayable. That is the dangerous shape: a *performance* refactor silently removing an *authentication* control, with no test that would notice.

Rewrite it as a CAS and both problems go away at once:

```sql
with burned as (
  update portal_links
     set used_at = now()
   where jti = $1
     and used_at is null
     and client_id = $2
     and exp > $3
  returning client_id
)
select c.id, c.doc
  from portal_clients c
  join burned b on b.client_id = c.id
 where c.archived = false
```

No global lock, no full-table read, and single-use enforced by Postgres rather than by a JS `if`. Zero rows back means replayed, forged, expired, or client-mismatched — indistinguishable to the caller, which is what you want.

**And it is a live demonstration of §2 of this brief.** The `burned` CTE runs to completion whether or not the main query returns a row, so the link is consumed even when the client is archived and the session is refused. That is the right fail direction (a token that reaches an archived client is spent, not retryable), but it must be a *decision*, written in a comment, not a surprise. Note also that the main query joins `portal_clients` — a **different** table from the one being modified. Join back to `portal_links` instead and Rule 1 bites you immediately: you would read the **pre-update** row with `used_at` still `null`. That is the entire snapshot trap, in one line, on his own code.

### JARVIS — the model gap this closes

`deals.json` BOM wipe, `writeDeals` fs.rename drop, `network.ts:161-176` valid-JSON-wrong-shape reading as empty and the round trip persisting the erasure. All three are the same class, and `[[2026-08-07-atomic-writes-lost-update-toctou-file-state]]` named it. The increment today is the *counterfactual*: none of those three could have happened over a table, because each one is a row in the shape table above. "Update a deal's note" is `update ... where id = $1 returning`; a wrong-shaped read cannot erase rows it never selected. **The `rate-limiter`/`claimEvent` fixes were not two portal bugfixes — they were the first two places in the stack where Kenneth stopped read-modify-writing and started letting the database decide the winner.** The generalization: any JARVIS state file with more than one writer that would be a `WHERE` clause in SQL is a file that shouldn't be a file.

### Alt. Ego — what this pre-arms

Alt. Ego moved off Supabase to self-hosted Neon (2026-08-17), so there is no RLS layer and the connection string is the boundary. That makes single-statement correctness *more* important, not less: there is no second gate behind an application-level check-then-act. The three shapes that will show up first — Brotherhood invite single-use, Higher-Self streak increments, and any payment claim — are rows 3, 4, and 2 of the table. Write them as CAS statements from the start rather than porting the portal's `mutate()` pattern over, and the class never appears. (Note this contradicts nothing in `[[supabase-rls]]`, which still governs any surface that stays on Supabase — but it does mean Alt. Ego cannot rely on RLS as the backstop that page assumes.)

## How this connects to the wiki

- **Strengthens:** `[[2026-08-07-atomic-writes-lost-update-toctou-file-state]]` — that brief established the class and ranked the fixes; this one supplies the SQL primitives that make "stop doing whole-file read-modify-write" actionable per shape.
- **Strengthens:** `[[2026-06-14-transaction-isolation-levels-postgres-write-skew]]` — extends the 40001-retry obligation to `INSERT ... ON CONFLICT`, which the isolation docs never mention and that brief therefore couldn't cover.
- **Strengthens:** `[[2026-06-10-idempotency-keys-safe-retries]]` — that brief's "unique constraint plus a lock" requirement is exactly the arbiter index plus `table_tuple_lock`; `claimEvent` is a working reference implementation, and the *lease* is the piece the idempotency brief left open.
- **Complements (does not overlap):** `[[2026-08-23-rate-limiter-retention-horizon-shared-state]]` — same statement, orthogonal question. That brief settled W vs H; this one settles what the branches see.
- **Qualifies:** `[[supabase-rls]]` — RLS policies participate in ON CONFLICT via `WCO_RLS_CONFLICT_CHECK` on the *existing* row before the DO UPDATE arm runs (nodeModifyTable.c:2894ff). An upsert against an RLS table is checked twice, on two different rows, under two different policy kinds. That is not covered on the current page.
- **New page worth writing:** `[[single-statement-concurrency-primitives]]` — the shape→statement table plus the lock-then-test vs test-then-lock distinction, as a standing reference Ultron can cite in audits instead of re-deriving.
- **New page worth writing:** `[[data-modifying-ctes]]` — the four rules (one snapshot, always-runs, unpredictable order, never-twice) with the disjointness invariant.

## Where we're uncertain

- **Source branch.** I read `REL_17_STABLE` in full and confirmed the same call ordering and the same four error sites in `REL_18_STABLE` (lock :2768, cardinality :2805, 40001 :2828/:2844, `ExecQual` :2883). I did not diff every line of the function between branches — **(unverified)** that nothing subtle changed inside. The doc text quoted is `docs/current`.
- **Which PG major auctus-portal actually runs.** The repo supports Supabase *or* Neon via `PORTAL_DB_URL` and pins no version. **(unverified.)** Everything load-bearing here is stable from PG12 (CTE inlining) / PG9.5 (ON CONFLICT) forward, so the exposure is low — but "cite the version" means I should say I don't have it.
- **Nothing here is empirically reproduced.** No concurrent-claim test was run today. The lease behavior was verified by Ultron on 2026-08-22 against the *file* driver, not the Postgres one. A four-connection `pgbench`-style script against `portal_events` — N concurrent `claimEvent` calls, assert exactly one `true` — would convert this from source-derived to measured, and it is cheap.
- **The data-modifying-CTE-without-`RETURNING`** parse question is untested (§2).
- **`ExecCheckTupleVisible`'s DO NOTHING path** raises 40001 only under `IsolationUsesXactSnapshot()`. I read the function; I have not confirmed the exact user-visible message text differs from the DO UPDATE path.
- **What would change this:** a PG release altering the ON CONFLICT lock ordering (extremely unlikely — it is the documented UPSERT guarantee), or Kenneth raising the default isolation level anywhere, which flips the internal retry into an application-visible 40001.

## If Kenneth wants to push further

1. **Run the concurrency test.** Four pooled connections, same event id, a stranded row aged past the lease, assert exactly one `RETURNING` row. Then run it again at `repeatable read` and confirm you get 40001 rather than a clean loser — that single experiment converts the whole ON CONFLICT half of this brief from source-derived to measured, and gives Ultron a regression test to point at.
2. **Do the magic-link CAS rewrite and measure what the advisory lock was costing.** Two questions answered at once: how much of the portal's p99 is the global mutex, and whether single-use survives being moved into the database. If it does, the same rewrite unblocks narrowing `withStoreLock` for everything else.

## Sources

Accessed 2026-08-24. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **PostgreSQL 18 docs — §7.8 WITH Queries (CTEs), §7.8.3 Materialization + §7.8.4 Data-Modifying Statements in WITH.** https://www.postgresql.org/docs/current/queries-with.html — the single-snapshot rule, unpredictable order, exactly-once-to-completion, RETURNING as the only channel, don't-modify-twice. Tier: **primary**.
2. **PostgreSQL 18 docs — `INSERT`, ON CONFLICT clause + Notes.** https://www.postgresql.org/docs/current/sql-insert.html — arbiter index inference, DO UPDATE requires conflict_target, `excluded`, "all rows will be locked", "condition is evaluated last", cardinality violation. Tier: **primary**.
3. **PostgreSQL 18 docs — §13.2 Transaction Isolation.** https://www.postgresql.org/docs/current/transaction-iso.html — Read Committed WHERE re-evaluation; the ON CONFLICT DO UPDATE / DO NOTHING paragraphs; Repeatable Read 40001. Notably **silent** on ON CONFLICT at RR. Tier: **primary**.
4. **PostgreSQL source — `src/backend/executor/nodeModifyTable.c`, `ExecOnConflictUpdate` + `ExecCheckTupleVisible` + the `vlock:` retry in `ExecInsert`.** REL_17_STABLE and REL_18_STABLE. https://github.com/postgres/postgres/blob/REL_18_STABLE/src/backend/executor/nodeModifyTable.c — the lock-then-test ordering, the 40001 sites, the cardinality-violation site, and the "not visible according to the current statement's snapshot" comment. The load-bearing source for the whole brief. Tier: **primary**.
5. **PostgreSQL source — `src/backend/executor/execIndexing.c` file header + `check_exclusion_or_unique_constraint`.** https://github.com/postgres/postgres/blob/REL_17_STABLE/src/backend/executor/execIndexing.c — speculative insertion two-phase mechanism, `InitDirtySnapshot`, higher-XID-backs-out livelock rule. Tier: **primary**.
6. **PostgreSQL source — `src/backend/executor/README`, "EvalPlanQual (READ COMMITTED Update Checking)".** https://github.com/postgres/postgres/blob/REL_17_STABLE/src/backend/executor/README — why the re-check re-runs the query from scratch against the locked tuple; the mechanism that makes `UPDATE ... WHERE <decision>` a CAS. Tier: **primary**.
7. **PostgreSQL 12.0 release notes — CTE inlining.** https://www.postgresql.org/docs/release/12.0/ — the exact wording of what became inlinable, and that side-effecting CTEs are excluded. Tier: **primary**.
8. **PostgreSQL 18.0 release notes** (released 2025-09-25) — `OLD`/`NEW` aliases in `RETURNING`. https://www.postgresql.org/docs/release/18.0/ — dates the newest relevant change; no ON CONFLICT or CTE semantics change. Tier: **primary**.
9. **PostgreSQL 18 docs — §13.3 Explicit Locking (FOR UPDATE + Advisory Locks).** https://www.postgresql.org/docs/current/explicit-locking.html — FOR UPDATE semantics, RR/SER error-on-changed-row, session vs transaction advisory locks and why session locks survive rollback, the LIMIT evaluation-order footgun. Tier: **primary**.
10. **PostgreSQL 18 docs — `MERGE`, Notes.** https://www.postgresql.org/docs/current/sql-merge.html — "not interchangeable" with ON CONFLICT; repeated INSERT → uniqueness violation, repeated UPDATE/DELETE → cardinality violation. Tier: **primary**.
11. **PostgreSQL 18 docs — §9.9.5 Date/Time Functions (`now()` / `transaction_timestamp()` / `clock_timestamp()`).** https://www.postgresql.org/docs/current/functions-datetime.html — frozen-for-the-transaction vs advances-within-a-statement; the basis for the prune/count disjointness argument. Tier: **primary**.
12. **PostgreSQL 18 docs — §6.4 Returning Data from Modified Rows.** https://www.postgresql.org/docs/current/dml-returning.html — INSERT returns the inserted row, UPDATE the new content, DELETE the deleted row's content. Tier: **primary**.
13. **auctus-portal source (working tree, 2026-08-24).** `C:\Users\lionelke\Downloads\auctus-portal\lib\store-pg.ts` (rateLimit CTE, mutate, persist), `lib\events.ts` (claimEvent lease, finiteEnv), `lib\db.ts` (withStoreLock, pg_advisory_xact_lock), `app\api\auth\verify\route.ts` (magic-link burn), `db\schema.sql`. Tier: **primary** (own code, read directly).
14. **`areas/learning/security-ledger.md`, entries 2026-08-22 auctus-portal P1 + P1-1.** — the originating findings and their verified reproductions. Tier: **primary** (own record).

### Triangulation notes

- **"The DO UPDATE `WHERE` is evaluated against the locked, current row, not the statement snapshot"**: triangulated across [2] (docs: "all rows will be locked when the ON CONFLICT DO UPDATE action is taken... condition is evaluated last"), [4] (source: `table_tuple_lock` at :2768 strictly precedes `ExecQual(onConflictSetWhere)` at :2883, with `ecxt_scantuple = existing` in between), and [3] (docs: "the UPDATE clause will affect that row, even though possibly no version of that row is conventionally visible to the command"). Three independent statements of the same fact from two document classes. **Confirmed.**
- **"ON CONFLICT DO UPDATE raises 40001 under REPEATABLE READ"**: source-only [4], in two branches (REL_17_STABLE and REL_18_STABLE). The docs [3] do **not** state it and do not contradict it — §13.2.2 simply omits ON CONFLICT. I could not find a second independent document asserting it. Marked **confirmed by source, undocumented** rather than confirmed by triangulation, and it is flagged in the VERIFY line for that reason. It does not currently drive any change to shipped code — it drives a comment.
- **"Sibling CTE branches share one snapshot"**: stated once and unambiguously in [1]; corroborated structurally by [7] (data-modifying CTEs are never inlined, so there is no plan-shape escape hatch) and by [11] (a frozen `now()` is what makes the shared snapshot usable). Single-document for the core sentence, but it is a normative statement in the reference manual, not an inference. **Confirmed.**
- **"The magic-link burn depends on the advisory lock"**: derived from reading [13] directly — `verify/route.ts` performs the test and the set inside a `mutate()` callback, and `mutate()` unconditionally routes through `withStoreLock`. No unique index or CAS predicate exists on `portal_links.used_at` in `db/schema.sql`. **Confirmed by code inspection; not empirically raced.**
