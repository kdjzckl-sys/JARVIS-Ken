---
title: Vision — Supabase Row Level Security (how it's enforced, policy bugs, perf)
type: source
created: 2026-05-26
last_updated: 2026-05-26
sources: []
raw: raw/agents/vision/2026-05-25-supabase-row-level-security.md
source_id: 2026-05-25-vision-supabase-row-level-security
author: vision (security + coding learning agent)
published: 2026-05-25
tags: [alt-ego, auctus, supabase, security, rls, secure-coding]
status: mature
---

# Vision — Supabase Row Level Security

First brief from the new [[vision]] learning agent. A concept-mode deep dive on Supabase RLS: how it's actually enforced, the policy-bug taxonomy, and the per-row performance cliff — landed on Alt. Ego's multi-tenancy and the [[propsignal-ai]] RLS hole Ultron flagged.

## Key claims

- **load-bearing** — **RLS is a per-row `WHERE` clause the Postgres planner injects**; it only protects requests arriving as `anon`/`authenticated` JWTs. **`service_role` (and any `BYPASSRLS`/owner role) skips RLS entirely** — so if your server talks to Supabase with the service key, your policies do nothing. This is the mechanism behind Ultron's "PropSignal RLS is theatre" finding ([[2026-05-22-ultron-prop-signal-client-readiness]]).
- **load-bearing** — **A naive policy re-runs `auth.uid()` once per row**, turning a 9ms query into seconds on a 100K-row table. Wrap the call (`(select auth.uid())`) so the planner caches it.
- Enabling RLS with **no policy = deny-all**; the danger is forgetting to enable it. `USING` filters visible rows (read side); `WITH CHECK` validates written rows (write side) — UPDATE needs both.
- Permissive policies combine with **OR**, restrictive with **AND** — a frequent source of wider-than-intended grants.
- **Authorize on `app_metadata` (user cannot edit), never `user_metadata` (user can)** — a policy gating on `user_metadata.role = 'admin'` is self-serve privilege escalation.
- FK/unique/PK referential-integrity checks always bypass RLS — a documented covert channel for probing whether a value exists in a table you can't read.

## How this applies to Kenneth's stack

- **Alt. Ego (Next.js + Supabase):** RLS is the multi-tenancy primitive for persona/character data. Never let a `service_role` key touch a user-facing path; gate authorization on `app_metadata`.
- **PropSignal AI (Auctus):** directly explains Ultron's P0 — the app runs every request as `service_role`, so RLS is bypassed. The fix is the anon-key + per-user-JWT model (see [[2026-05-26-vision-jwt-vs-sessions-supabase-nextjs]]).

## Connections

- [[alt-ego]] — the Next.js + Supabase app where RLS is the multi-tenancy primitive (entity)
- [[supabase]] — the backend this is about (entity)
- [[supabase-rls]] — the concept hub this anchors
- [[propsignal-ai]] — RLS theatre finding this explains
- [[2026-05-22-ultron-prop-signal-client-readiness]] — Ultron found the hole; Vision explains the mechanism
- [[2026-05-26-vision-jwt-vs-sessions-supabase-nextjs]] — sibling brief; the per-user-JWT fill for the RLS bypass
- [[vision]] — agent of origin
