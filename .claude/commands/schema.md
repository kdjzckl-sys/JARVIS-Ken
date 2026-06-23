---
description: Design or alter a Supabase table — migration + RLS policy + types, in one change. RLS is never optional.
---

# /schema [what]

Design a new table or alter an existing one in Supabase. The deliverable is always three things together: the migration, the **RLS policy**, and regenerated types. A table without an RLS policy is a security hole — RLS is off by default on new tables, so you write it every time.

## Read

- Existing migrations and the current schema (`list_tables` via the Supabase MCP, or the migration files).
- How related tables model ownership / tenancy (the `user_id` / FK pattern the RLS policies key on).

## Steps

1. Confirm: table name, columns + types, relationships/FKs, who can read and who can write (this drives the RLS policy).
2. Write the migration — columns, constraints, indexes on what you'll actually query by, FKs with sensible `on delete`.
3. Write the RLS policy in the same migration. Enable RLS on the table, then policy per operation (select/insert/update/delete) keyed on the ownership column. If you can't express a sensible policy, the schema is wrong — stop and rethink the shape.
4. Regenerate TypeScript types (`generate_typescript_types`) so the app layer stays in sync.
5. Apply to a **branch or local** first, not prod — confirm it applies clean. Show the result.

## Rules

- RLS on every table. No exceptions, no "I'll add it later."
- Never apply a destructive migration (drop column/table, type change that loses data) against live Supabase without Kenneth's explicit go-ahead and a note on what data is at risk.
- Index for the read paths the app actually uses — don't over-index.
- Hand the finished schema to Ultron for an RLS review before it backs a production surface.
