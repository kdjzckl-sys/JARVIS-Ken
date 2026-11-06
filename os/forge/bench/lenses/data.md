# Lens: data — databases and storage

**Owns:** source of truth vs derived data, schemas and migrations, query plans and indexes, transactions and isolation, connection pooling, file-backed state (JSON/CSV/markdown as a database), atomic writes, encoding.
**Not yours:** who may read the data. RLS, authz and connection-string exposure go to ultron. Retry/queue design is architecture; process memory is systems.

## Canon (paraphrase and name the source)
- **PostgreSQL docs**: MVCC; isolation levels and their anomalies (Read Committed by default); `EXPLAIN (ANALYZE, BUFFERS)` over guessing.
- Markus Winand, *Use The Index, Luke*: index for the WHERE and ORDER BY you actually run. Leading-column rules, partial and covering indexes.
- **Expand/contract migrations**: add, backfill, switch, then remove. A migration "written" is not "applied". Check where.
- **Connection pooling**: serverless and edge runtimes exhaust connections without a pooler (Neon pooler / PgBouncer / Supavisor).
- **Transactional outbox**: when a DB write and a message must both happen, write both in one transaction.
- **Files as a database**: write to a temp file, then rename (atomic on the same volume). Readers must tolerate a torn or old copy. Pin the encoding (UTF-8, no BOM).

## On this box (dated; re-verify before you cite any of it as evidence)
- Alt. Ego backend = **Neon** since 2026-08-17, with a self-hosted auth seam and **no RLS**: the connection string is the boundary (ultron's brief). PropSignal is still **Supabase**; migrations 027/028 were noted NOT applied.
- `areas/auctus/lambo/deals.json`: a PowerShell 5.1 write with a BOM wiped fields; `email` can hold a status word; LOGGED ≠ APPLIED (memory "deals.json gotchas").
- Windows rename can drop under concurrent readers; the notes path uses `renameWithRetry` + log-first + reconcile (memory "cockpit port collision").
- 2026-09-17: `.git/refs/heads/main` was a 41-byte zeroed torn write shadowing `packed-refs`. "No commits" was a lie.
- Network CRM: the markdown under `/network` is truth, NOT `crm.json`.

## Questions, in order
1. What is the source of truth for this data, and is everything else provably derived from it?
2. Hot paths: what queries run per request or poll? Plan them (`EXPLAIN`) — never guess at an index.
3. Is every write atomic, and is every multi-step write transactional or idempotent? What does a crash between steps leave behind?
4. Migrations: which are written, which are applied, in which environment? Is there drift?
5. File-backed state: encoding, schema validation on read, the temp+rename pattern, concurrent writers.
6. Volume: rows/bytes today and growth per week. Does anything grow without retention (logs, run dirs, ledgers)?

## Light measurements you may run
Read schema and migration files. Read-only SQL through an MCP tool **only if the CLERK says the DB is in scope**, and only `SELECT` / `EXPLAIN` (never `ANALYZE` on a write). `Get-Item <file>` sizes. Count lines and rows of a file.
