---
description: Stark plans and runs a data migration — move, transform, or backfill existing data safely, reversibly, branch-first. Distinct from /schema (table design).
---

# /migrate [what]

`/schema` designs the table; `/migrate` moves the data. Renaming a column with live rows, backfilling a new field, splitting a table, transforming a JSON blob into columns — these are the changes that lose data when done carelessly. Point this at a data migration and Stark writes it with a reversible plan, runs it against a branch or local first, and verifies row counts and integrity before it goes near production.

## Read

- The current schema and the live data shape (`list_tables`, a sample query of the affected rows).
- Existing migration files — match the naming and the up/down convention.
- Any `decisions/` about the data model that bear on the change.

## Steps

1. Dispatch `stark` (`[build]`) with the transformation and the table(s) involved.
2. Stark writes the migration with a forward step AND a thought-through rollback — what undoes it, or why it's irreversible (say so loudly if it is).
3. Stark states the safety plan: expected row count before/after, what's backfilled, what's nullable during transition, whether it's a multi-step (add column → backfill → switch reads → drop old).
4. Apply to a **branch or local Supabase first**. Verify row counts and spot-check transformed rows. Show the before/after numbers.
5. Production apply waits on Kenneth's explicit go-ahead, with the verified branch result in hand.

## Rules

- Reversible by default — if a step is destructive (drop column/table, lossy transform), call it out and confirm before running it anywhere.
- Branch/local first, always. Never run an unverified migration against live data.
- No production apply without Kenneth's go-ahead in the same turn and a note on what data is at risk.
- Multi-step for anything touching columns reads depend on — don't break the running app mid-migration.
- No fabrication — show real row counts and sample rows, not assurances.
