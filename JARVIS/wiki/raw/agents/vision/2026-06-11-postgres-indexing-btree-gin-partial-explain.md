---
agent: vision
query: PostgreSQL indexing — B-tree vs GIN vs partial indexes, and reading an EXPLAIN ANALYZE plan
date: 2026-06-11
mode: concept
domain: stack-internals
top_finding: B-tree handles sortable equality/range (the default, and what RLS-injected WHERE auth.uid()=user_id needs); GIN handles "contains" queries on composite values (arrays/jsonb/full-text) at a write-cost penalty; partial indexes shrink the index to the rows you actually query — and EXPLAIN ANALYZE is the only honest verdict because it runs the query and reports real rows/time vs the planner's estimate.
applies_to: [alt-ego, propsignal-ai, auctus, jarvis]
connects_to: [supabase-rls, supabase, propsignal-ai, alt-ego, supabase-auth-model]
---

# PostgreSQL Indexing: B-tree vs GIN vs Partial, and Reading EXPLAIN ANALYZE

## Mode
**concept** — this is foundational craft Kenneth is learning and will reuse across every Supabase table he touches; the goal is retention and stack-application, not a single lookup. Shaped as: what each index is for, how to read the plan that proves it works, and where it bites his actual schemas.

## Answer
Three index choices cover ~95% of what Kenneth will hit on Supabase/Postgres. **B-tree** is the default and the right answer for equality and range on sortable scalars — `=`, `<`, `>`, `BETWEEN`, `IN`, `IS NULL`, and *prefix* `LIKE 'foo%'` [1]. This is exactly what an RLS policy's `auth.uid() = user_id` filter needs, which is why an unindexed `user_id` is the single most common Supabase performance cliff. **GIN** (Generalized Inverted Index) is for *composite* values — arrays, `jsonb`, and full-text `tsvector` — where you ask "does this row *contain* X" via `@>`, `?`, `@@` [2][5]. It reads fast but writes slow. **Partial indexes** index only the rows matching a `WHERE` predicate — smaller, faster, and usable only when the planner can prove your query's `WHERE` implies the index's predicate [3].

You never trust your intuition about whether an index is used. You run `EXPLAIN ANALYZE` (which *actually executes* the query) and read the plan: `Index Scan` good, `Seq Scan` on a big table bad, and the gap between estimated `rows` and `actual ... rows` tells you whether the planner's statistics are lying to it [4].

## How it works

### B-tree (the default)
- `CREATE INDEX ... ON t (col)` builds a B-tree. The planner uses it for any comparison with `< <= = >= >`, plus `BETWEEN`, `IN`, `IS NULL`/`IS NOT NULL`, and pattern matching with `LIKE`/`~` **only when the pattern is anchored to the start** (`col LIKE 'foo%'` works; `col LIKE '%bar'` does not) [1].
- It also returns rows in sorted order, so it can satisfy `ORDER BY` and `GROUP BY` without a separate sort step [1].
- Multi-column B-tree: column order matters. An index on `(a, b)` serves queries filtering on `a`, or `a AND b`, but is weak for `b` alone. (inference, standard B-tree behavior — the docs cover this in the multicolumn-index section, not quoted here.)

### GIN — "inverted index" for things that contain things
- GIN stores "a separate entry for each component value" so it can answer "which rows contain this element" efficiently [2]. The items are arrays, `jsonb` keys/values, or lexemes in a `tsvector`.
- **Write cost is the catch.** "Insertion into a GIN index can be slow due to the likelihood of many keys being inserted for each item" — one row can produce many index entries [5]. For bulk loads the docs recommend dropping the GIN index and rebuilding it after.
- GIN mitigates this with `fastupdate`: new entries go to an unsorted **pending list** and get merged into the main structure on vacuum/autoanalyze or when the list exceeds `gin_pending_list_limit` [5]. Downside: searches must also scan the pending list, so a large list "will slow searches significantly" [5].
- For `jsonb`, two operator classes: `jsonb_ops` (default, more operators: `@> @? @@ ? ?| ?&`) vs `jsonb_path_ops` (fewer operators, but smaller and faster for those it supports — essentially just containment `@>`) [5].

### Partial indexes — index a slice, not the table
- Built over a subset defined by a `WHERE` predicate; "contains entries only for those table rows that satisfy the predicate" [3]. Three documented uses [3]:
  1. **Skip common values** — a value covering more than a few percent of rows won't use an index anyway, so don't index it (e.g. index only `status = 'active'`).
  2. **Exclude uninteresting rows** so they can't be reached via that index.
  3. **Partial uniqueness** — enforce a unique constraint on the subset only (e.g. one `is_primary = true` per user, while allowing many `false`).
- **Usability rule (the gotcha):** "A partial index can be used in a query only if the system can recognize that the `WHERE` condition of the query mathematically implies the predicate of the index" [3]. The planner only reasons about simple inequalities; otherwise the query's `WHERE` "must exactly match part of the index's predicate" or the index is ignored [3]. So if your index is `WHERE status = 'active'`, your query must literally contain `status = 'active'` — a bound parameter `status = $1` won't qualify.

### Reading EXPLAIN ANALYZE
- `EXPLAIN` shows the *estimated* plan; `EXPLAIN ANALYZE` *actually runs the query* and shows estimate vs reality [4]. **Warning:** because it runs, side-effects happen — an `EXPLAIN ANALYZE UPDATE/DELETE` really mutates rows. Wrap mutating queries in `BEGIN; ... ROLLBACK;` [4].
- The estimate line: `(cost=0.00..445.00 rows=10000 width=244)` — `cost=startup..total` in arbitrary disk-page units (startup = work before first row, e.g. a sort; total = full run), `rows` = estimated rows *emitted* by the node, `width` = avg row bytes [4]. An upper node's cost includes its children [4].
- The reality line: `(actual time=0.017..0.051 rows=10.00 loops=1)` — milliseconds of real time, actual rows, and how many times the node ran. **`actual time` and `rows` are per-loop averages; multiply by `loops` for the true total** [4]. This is the #1 misread of nested-loop plans.
- **Estimate vs actual `rows` is the diagnostic.** A large divergence (planner thought 5 rows, got 50,000) means stale/insufficient statistics → run `ANALYZE table` or raise the column's statistics target. Bad estimates cause bad plan choices.
- Scan node types, worst-to-best for a selective query [4]:
  - **Seq Scan** — reads the whole table. Fine for tiny tables, a red flag on large ones with a selective filter.
  - **Bitmap Index Scan → Bitmap Heap Scan** — index builds a bitmap of matching locations, then the heap is read in physical order. Postgres picks this when a query matches *many* rows (more than an index scan justifies, fewer than a seq scan). A `Recheck Cond` and a `Filter:` line may appear; `Filter` is applied *after* fetch and discards rows — a high "rows removed by filter" means the index isn't selective enough [4].
  - **Index Scan** — walks the index, fetches matching heap rows in index order. Best for highly selective queries.
  - **Index Only Scan** — answers entirely from the index without touching the heap (needs a covering index + a visible/vacuumed table). Fastest; aim for this on hot read paths.
- `EXPLAIN (ANALYZE, BUFFERS)` adds I/O: `shared hit=` (found in cache) vs `shared read=` (read from disk) [4]. High `read` on a repeated query = cold cache or a working set that doesn't fit in memory.
- Don't extrapolate from toy tables — "the planner's cost estimates are not linear" and small-table results don't predict large-table behavior [4]. Test against realistic row counts.

## How this applies to Kenneth's stack

**Supabase RLS performance (Alt. Ego + PropSignal) — the load-bearing connection.** Every RLS policy is a planner-injected `WHERE` (this is the mechanism the prior RLS brief documented). A policy like `auth.uid() = user_id` runs that comparison on every row the query touches. If `user_id` has **no B-tree index**, Postgres does a Seq Scan and evaluates the policy row-by-row — fine at 100 rows, a cliff at 100k. **Action: every column an RLS policy filters on (`user_id`, `tenant_id`, `org_id`) needs a B-tree index.** Confirm it with `EXPLAIN ANALYZE` on a query run as an authenticated user — you want `Index Scan using ..._user_id_idx`, not `Seq Scan`. This is the concrete payoff of the RLS brief's "per-row perf cliff" note.

**The `auth.uid()` wrapping note connects here too.** The RLS brief flagged wrapping `auth.uid()` in `(select auth.uid())` so the planner treats it as a constant (an `InitPlan` evaluated once) instead of re-calling it per row. EXPLAIN ANALYZE is how you *see* that: without the wrap you'll see the function in a per-row `Filter`; with it, an `InitPlan` node at the top. That optimization plus an index on the filtered column is the standard Supabase RLS fix.

**Alt. Ego's persona/character data → GIN.** If personas carry tags (`text[]`) or flexible attribute blobs (`jsonb`), and you query "characters with tag X" (`tags @> '{warrior}'`) or "personas where the JSON has key Y" (`attributes @> '{"archetype":"sage"}'`), that's a **GIN index** on the array/jsonb column — a B-tree can't do containment. Use `jsonb_path_ops` if you only ever do `@>` containment (smaller, faster); `jsonb_ops` if you need key-existence (`?`) operators [5]. Watch the write cost: if persona-update is hot, the GIN pending-list/`fastupdate` behavior matters, and bulk seed loads should drop-and-rebuild the GIN index [5].

**Partial indexes for Alt. Ego/PropSignal status columns.** Classic fits: `WHERE deleted_at IS NULL` (soft-delete — index only live rows), `WHERE status = 'active'`, or a one-primary-per-user partial unique index. Remember the implication rule — the app's query must literally contain the predicate, and a bound `$1` parameter for status won't trigger it [3]. Verify with EXPLAIN that the partial index is actually chosen.

**PropSignal (Auctus deliverable, Supabase + Python).** Same RLS-index discipline applies, and it's the direct sequel to Ultron's PropSignal P0 (service_role bypass + missing auth). When PropSignal gets real per-user JWT auth so RLS binds, those policy columns must be indexed or the multi-tenant query layer will be slow under load. If any lead-scoring data lands in `jsonb`, GIN applies.

**Auctus Python/Streamlit deliverables.** EXPLAIN ANALYZE is the diagnostic Kenneth runs (via the Supabase SQL editor or `mcp__claude_ai_Supabase__execute_sql`) when a client dashboard query is slow — read the plan, find the Seq Scan, add the index, re-run, confirm Index Scan. That's a billable, demonstrable optimization.

**JARVIS itself.** If the recall/embeddings index or any vault-query layer ever moves to Postgres, full-text → GIN on `tsvector`; vector similarity is a *different* index family (pgvector HNSW/IVFFlat — out of scope here, flag for a follow-up).

## How this connects to the wiki
- **Strengthens:** `[[supabase-rls]]` — turns its "per-row perf cliff" and "wrap auth.uid()" notes into the concrete fix: B-tree-index every policy-filtered column; verify with `Index Scan` in EXPLAIN ANALYZE.
- **Strengthens:** `[[supabase]]` — adds the indexing layer to the auth/RLS hub; this is the third Postgres-internals brick.
- **Strengthens:** `[[propsignal-ai]]` and `[[alt-ego]]` — names the index types each schema needs (RLS B-trees; GIN for tags/jsonb; partial for soft-delete/status).
- **Relates to:** `[[supabase-auth-model]]` — the JWT carries `auth.uid()`; this brief is what makes the RLS check that consumes it fast.
- **New page worth writing:** `[[postgres-indexing]]` — concept hub: B-tree/GIN/partial decision table + EXPLAIN ANALYZE reading guide, linked from `[[supabase]]`. This brief is its seed.
- **New page worth writing:** `[[explain-analyze]]` — could be a sub-page or a section of the above; the plan-reading cheat sheet is reusable across every Auctus DB deliverable.

## Where we're uncertain
- **Version:** all citations are PostgreSQL 18 current docs [1–5], which the docs note are identical across supported versions 14–18. Supabase typically runs a recent major (15/16/17 era); the behavior here is stable across those. (inference) No version-specific divergence expected, but confirm the project's PG major if a plan looks off.
- **The `(select auth.uid())` wrapping optimization** is Supabase/community guidance carried from the prior RLS brief, not re-verified against a primary Postgres source in this pass — the *mechanism* (InitPlan caching a stable subquery) is standard Postgres, but the specific Supabase recommendation should be re-confirmed against Supabase's RLS performance docs before being treated as load-bearing.
- **pgvector / vector indexes** (HNSW, IVFFlat) are a separate index family not covered here — relevant if JARVIS recall or Alt. Ego semantic search moves to Postgres. Flagged, not researched.
- **BRIN, GiST, SP-GiST, Hash** exist [1] but are out of Kenneth's near-term path (geometric, block-range, time-series). Hash is rarely worth it over B-tree.

## If Kenneth wants to push further
1. **Multicolumn vs covering (`INCLUDE`) indexes** — when a composite `(tenant_id, created_at)` index beats two single-column ones, and how `INCLUDE` columns unlock Index Only Scans on hot read paths. Directly relevant to Alt. Ego's per-user timeline queries.
2. **pgvector index dossier** — HNSW vs IVFFlat tradeoffs for semantic search, if/when Alt. Ego or JARVIS recall needs in-database vector similarity.

## Sources

Accessed 2026-06-11. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **PostgreSQL 18 Documentation — 11.2 Index Types.** https://www.postgresql.org/docs/current/indexes-types.html — B-tree/Hash/GiST/SP-GiST/GIN/BRIN operator support; B-tree anchored-LIKE rule. Tier: **primary**.
2. **PostgreSQL 18 Documentation — Index Types (GIN subsection).** https://www.postgresql.org/docs/current/indexes-types.html — GIN as inverted index for composite values (arrays, jsonb, full-text). Tier: **primary**.
3. **PostgreSQL 18 Documentation — 11.8 Partial Indexes.** https://www.postgresql.org/docs/current/indexes-partial.html — definition, three use cases, predicate-implication usability rule. Tier: **primary**.
4. **PostgreSQL 18 Documentation — 14.1 Using EXPLAIN.** https://www.postgresql.org/docs/current/using-explain.html — cost/rows/width, actual time/rows/loops, scan node types, BUFFERS, the ANALYZE-executes-the-query warning. Tier: **primary**.
5. **PostgreSQL 18 Documentation — Chapter 64/70 GIN Indexes.** https://www.postgresql.org/docs/current/gin.html — GIN = Generalized Inverted Index; insert cost, fastupdate/pending list, `gin_pending_list_limit`, `jsonb_ops` vs `jsonb_path_ops`. Tier: **primary**.

### Triangulation notes
- **"Index the RLS-filtered column or pay a per-row cliff"**: B-tree equality support [1] + EXPLAIN's Seq-Scan-vs-Index-Scan diagnostic [4] + the prior `[[supabase-rls]]` brief's per-row-perf-cliff claim converge on the same fix. The Postgres docs supply the mechanism; the RLS brief supplies the Supabase-specific surface. No conflict.
- **GIN write-cost vs read-speed**: stated consistently in both the index-types overview [2] and the dedicated GIN chapter [5]; the chapter adds the fastupdate/pending-list mitigation and the bulk-load drop-and-rebuild guidance. Sources reinforce, don't disagree.
