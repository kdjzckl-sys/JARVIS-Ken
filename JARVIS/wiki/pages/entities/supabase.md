---
title: Supabase
type: entity
created: 2026-05-26
last_updated: 2026-05-26
sources: [2026-05-25-vision-supabase-row-level-security, 2026-05-26-vision-jwt-vs-sessions-supabase-nextjs, 2026-05-22-ultron-prop-signal-client-readiness]
tags: [supabase, backend, postgres, auth, infrastructure]
status: stub
---

# Supabase

The Postgres-based backend-as-a-service Kenneth runs for both ventures — [[alt-ego]] (Next.js + Supabase consumer app) and [[propsignal-ai]] (the Auctus product, Supabase + Streamlit + Python). Auth, database, RLS, and storage layer. Long-referenced in tags across the wiki without its own hub; this page is that hub.

## What the wiki knows about it

- **RLS is the multi-tenancy primitive** — a per-row `WHERE` clause the Postgres planner injects, enforced only on `anon`/`authenticated` JWT requests; `service_role` bypasses it entirely. See [[supabase-rls]]. ([[2026-05-25-vision-supabase-row-level-security]])
- **Auth is JWT-based by design** — short-lived (1h) access tokens (un-revocable mid-life) + single-use rotating refresh tokens (revocable); new projects use asymmetric signing keys from Oct 2025. See [[supabase-auth-model]]. ([[2026-05-26-vision-jwt-vs-sessions-supabase-nextjs]])
- **The `service_role` key is the recurring footgun** — using it as the app's default DB credential silently disables all RLS. This is the root of Ultron's PropSignal P0. ([[2026-05-22-ultron-prop-signal-client-readiness]])

## Agent research feeds

| Agent | Role | Latest brief |
|---|---|---|
| `vision` | Security + coding learning — Supabase auth/RLS internals | [[2026-05-25-vision-supabase-row-level-security]], [[2026-05-26-vision-jwt-vs-sessions-supabase-nextjs]] |
| `ultron` | Security audit — found the `service_role`/RLS hole in PropSignal | [[2026-05-22-ultron-prop-signal-client-readiness]] |

## Connections

- [[alt-ego]] — consumer app built on Supabase (entity)
- [[propsignal-ai]] — Auctus product built on Supabase (entity)
- [[supabase-rls]] · [[supabase-auth-model]] — the concept hubs
