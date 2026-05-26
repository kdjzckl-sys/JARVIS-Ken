---
title: Supabase RLS (Row Level Security)
type: concept
created: 2026-05-26
last_updated: 2026-05-26
sources: [2026-05-25-vision-supabase-row-level-security]
tags: [supabase, security, rls, postgres, multi-tenancy]
status: stub
---

# Supabase RLS (Row Level Security)

Postgres row-level security as Supabase wires it — the multi-tenancy primitive for both ventures.

- RLS = a boolean policy expression the planner AND-s into every query's `WHERE`/`WITH CHECK`, per row.
- Enabled + no policy = **deny-all**. `USING` = read-side filter; `WITH CHECK` = write-side; UPDATE needs both.
- Permissive policies combine **OR**, restrictive **AND**.
- **`service_role` / `BYPASSRLS` / table owners skip RLS entirely** — the #1 footgun (root of [[propsignal-ai]]'s P0).
- Authorize on `app_metadata` (user can't edit), never `user_metadata`.
- Perf cliff: wrap `auth.uid()` as `(select auth.uid())` so it's evaluated once, not per row.

## Connections

- [[supabase]] — the platform (entity)
- [[alt-ego]] — where RLS gates persona/character data (entity)
- [[supabase-auth-model]] — RLS binds to the per-user JWT this describes
- [[2026-05-25-vision-supabase-row-level-security]] — source
