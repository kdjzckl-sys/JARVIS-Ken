---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-06-29
scope: Alt. Ego server-side Supabase tables — RLS posture for 4 tables (credentials, course_completions, module_completions, profiles) across all migration files and route handlers. Project ref oinualxjxvyyysxypdfj (INACTIVE — code-analysis only, no live DB commands).
p0_count: 1
p1_count: 2
p2_count: 1
p3_count: 0
vision_topics: 1
top_finding: Three tables (credentials, course_completions, module_completions) have no migration — no DDL, no RLS — meaning RLS policies cannot exist on them even though the code assumes they do.
---

# Alt. Ego — RLS prep audit — 2026-06-29

## Scope

Code-analysis-only audit of the Alt. Ego Express server (`C:\Users\lionelke\Downloads\Alt.-Ego-\server\`). The Supabase project (ref `oinualxjxvyyysxypdfj`, us-east-1) is INACTIVE and was NOT restored. No live DB commands were run. All findings derive from:

- `routes/credentials.js` — credentials table + course_completions reads
- `routes/module-progress.js` — module_completions + course_completions writes
- `routes/profile.js` — profiles table
- `routes/_supabase.js` — client construction
- `routes/_auth.js` — JWT verification
- `migrations/20260621_profiles_courses_assignments.sql` — the only migration file

**Not checked:** the Supabase dashboard RLS toggle state (cannot verify without restoring the project), actual table existence in the paused DB, Supabase Auth configuration, Storage bucket policies, Edge Functions (none appear to exist yet), Realtime subscription RLS.

---

## Threat model

At beta, Alt. Ego will have real users submitting identity data (archetype, shadow, hexagon scores) and earning signed credentials. Two realistic adversaries at this stage:

**Adversary 1 — Credential forger.** A user who wants to claim a Pathway Mark they did not earn. They know your PostgREST URL (it is derivable from the project ref). If they can reach `course_completions` via the anon key + direct PostgREST INSERT, they can inject a completion row and then hit `/api/credentials/mint` to get a legitimately-signed HMAC credential for a course they never completed. The server design explicitly blocks this on the application layer — but RLS is the database-layer lock that makes it impossible even if the server layer is bypassed.

**Adversary 2 — PII harvester.** A curious or malicious user who tries to enumerate other users' `profiles` rows via the PostgREST API using the anon key. `hexagon`, `archetype`, and `shadow` are psychographic PII. Without RLS, a single `GET /rest/v1/profiles` with the anon key returns every row in the table.

**Adversary 3 — Token scraper.** Someone who captures or enumerates credential IDs from the `credentials` table. The `token` column is an HMAC-signed payload — leaking it does not let an attacker forge new credentials, but it exposes the complete signed identity profile of every user. Without RLS the entire column is readable via PostgREST.

---

## Findings

### P0 — fix before next deploy

#### [P0-1] Three tables have no migration — no DDL, no RLS — while the code treats them as live Supabase tables

- **Where:** No file in `server/migrations/` covers `credentials`, `course_completions`, or `module_completions`. The only migration is `20260621_profiles_courses_assignments.sql`, which covers `profiles`, `courses`, and `course_assignments`.
- **What:** The three tables referenced in `credentials.js` (`public.credentials`) and `module-progress.js` (`public.module_completions`, `public.course_completions`) exist nowhere in the migration history. When the project is restored, these tables do not exist in the DB unless they were created manually through the Supabase dashboard (which means the schema lives nowhere in version control). This has two sub-problems: (a) the tables may not exist at all, causing every Supabase-path code call to fail with a 42P01 relation-does-not-exist error; (b) even if they were created manually through the dashboard, `ENABLE ROW LEVEL SECURITY` has almost certainly never been run on them, making them globally readable and writable to anyone with the anon key via PostgREST.
- **Why it matters:** For `credentials`: the `token` column (HMAC-signed identity payload), `hexagon_snapshot` (psychographic scores), `archetype`, and `shadow` are all readable via `GET /rest/v1/credentials` with the anon key. For `course_completions`: writable via `POST /rest/v1/course_completions` with anon key — an attacker inserts `{user_id: "<their_own_uuid>", course_slug: "<target>"}` and the server's `hasCompletedCourse()` check passes, allowing a signed Pathway Mark to be minted for a course they never completed. This directly breaks the integrity invariant the entire module-progress.js server design was built to enforce. For `module_completions`: same write exposure; the sequential gate, dwell gate, and artifact validation all live in the application layer, not in DB constraints.
- **Fix:** Write and apply the migration in the "RLS policy SQL" section below. This is copy-paste work — the SQL is written here.
- **Effort:** S

---

### P1 — fix this week

#### [P1-1] `email` is a client-writable profile field — any user can set an arbitrary email string on their profile

- **Where:** `routes/profile.js`, line 43: `email` is in the `WRITABLE` array and flows through `bodyToRowPatch()` with no validation against the JWT email claim.
- **What:** A PUT to `/api/profile` can include `{"email": "victim@altego.io"}` and it will be written to that user's profile row. The server does not check that `body.email` matches `req.auth.email`. The `email` is correctly seeded from the JWT on first touch (line 210 in `profile.js`) — but after that it is freely overwritable.
- **Why it matters:** If any admin view, customer support tool, or future feature does email-based user lookup against the `profiles` table, a user who has poisoned their profile email creates false-positive matches and potential confusion. If email is ever used as an identity claim downstream, this becomes an escalation path.
- **Fix:** Remove `email` from the `WRITABLE` list in `profile.js`. Email updates should go through Supabase Auth's `updateUser` flow. The profile email field should be treated as a read-only mirror of the auth email — update it server-side on login if it has changed, not via client PUT.
  ```js
  // In profile.js, change WRITABLE to:
  const WRITABLE = [
    'displayName', 'archetype', 'secondaryArchetype', 'shadow',
    'lifePhase', 'motivationalStyle', 'pathwayPhase', 'pathwayPhaseName',
    'hexagon', 'onboardingComplete', 'chart', 'data'
  ];
  // Remove 'email' from the list above.
  ```
- **Effort:** XS

#### [P1-2] `credentials` table `hexagon_snapshot` column will be exposed by any future public-read RLS policy

- **Where:** Design constraint on `public.credentials` — applies when writing the RLS policy.
- **What:** The `hexagon_snapshot` JSONB column contains per-axis psychographic scores (mind, body, skill, execution, emotion, purpose — each 0-100) at the time of course completion. The public cert page (`/cert/:id`) correctly renders only an SVG polygon shape without exposing numeric values. If a public SELECT policy is ever added to `credentials` (e.g. "anyone can look up a credential by ID"), the `hexagon_snapshot` values would be readable by any caller via PostgREST.
- **Why it matters:** Hexagon scores are the core PII of the product. Leaking them via PostgREST to anyone who knows a credential ID is an unrecoverable trust breach at beta. The `/api/credentials/verify` endpoint handles public verification server-side already — there is no user-facing need for a public PostgREST SELECT on this table.
- **Fix:** The RLS policy below includes no public-read policy on `credentials`. Document this explicitly in the migration file and in any future schema review — do not add a public or anon SELECT policy. If client-side lookup by credential ID is ever needed, use a Postgres view or RPC function that returns only display fields (`id`, `display_name`, `course_title`, `archetype`, `pathway_phase_name`, `completed_at`) and excludes `hexagon_snapshot`, `token`, `shadow`, and `user_id`.
- **Effort:** XS (design constraint — document in migration, no code change today)

---

### P2 — fix this month

#### [P2-1] Type mismatch risk: `profiles.user_id` is `uuid` but the three new tables have no migration defining their `user_id` column type

- **Where:** `migrations/20260621_profiles_courses_assignments.sql` line 35: `user_id uuid primary key references auth.users(id)`. The three new tables (`credentials`, `course_completions`, `module_completions`) reference `user_id TEXT` in the context notes, but have no migration to verify against.
- **What:** The `profiles` table uses `user_id uuid` and the existing RLS policy uses `auth.uid() = user_id` (uuid vs uuid comparison — correct). If the three new tables are created with `user_id TEXT`, the RLS policies must use `auth.uid()::text = user_id` instead. If they are created with `user_id uuid`, the same `auth.uid() = user_id` syntax works. Writing the wrong type means the policy either silently denies all rows or throws a type cast error.
- **Fix:** The migration below uses `user_id uuid references auth.users(id) on delete cascade` for all three tables — consistent with `profiles`. The `req.auth.sub` string from the JWT is the Supabase Auth UUID; supabase-js casts it to uuid automatically. No `::text` cast needed anywhere.
- **Effort:** XS (resolved by the migration below)

---

## RLS policy SQL (the deliverable)

Apply as `migrations/20260629_credentials_completions_rls.sql` after restoring the project.

```sql
-- =====================================================================
-- Alt. Ego — credentials + completions tables
-- Migration: 20260629_credentials_completions_rls.sql
--
-- Prerequisites:
--   * Project restored from paused state (ref: oinualxjxvyyysxypdfj)
--   * Run AFTER 20260621_profiles_courses_assignments.sql
--   * Verify existing tables first:
--       SELECT tablename, rowsecurity
--       FROM pg_tables
--       WHERE schemaname='public';
--
-- Type decision: user_id uuid everywhere, FK to auth.users(id) with
-- cascade delete. Consistent with profiles. auth.uid() = user_id works
-- without ::text cast. supabase-js auto-casts req.auth.sub string to uuid.
-- =====================================================================

-- =====================================================================
-- credentials
-- =====================================================================
create table if not exists public.credentials (
  id                   text primary key,
  user_id              uuid not null references auth.users(id) on delete cascade,
  version              integer not null default 1,
  display_name         text,
  course_slug          text not null,
  course_title         text,
  archetype            text,
  shadow               text,
  pathway_phase        integer,
  pathway_phase_name   text,
  hexagon_snapshot     jsonb,   -- PII: per-axis identity scores. Never expose publicly.
  external_credentials jsonb,
  completed_at         timestamptz,
  issued_at            timestamptz,
  token                text,    -- HMAC-signed payload. Sensitive. Owner-read only.
  created_at           timestamptz not null default now(),
  unique (user_id, course_slug, completed_at)
);

alter table public.credentials enable row level security;

-- Owner may read their own credentials (for /list and /:id endpoints).
-- No public read. Verification (/verify?token=) goes through the server.
-- NEVER add a public or anon SELECT policy on this table.
drop policy if exists credentials_select_own on public.credentials;
create policy credentials_select_own on public.credentials
  for select using (auth.uid() = user_id);

-- No insert/update/delete policies for authenticated or anon role.
-- Service-role is the ONLY writer (/api/credentials/mint).
-- RLS default (deny when no matching policy) enforces this.

-- =====================================================================
-- course_completions
-- =====================================================================
create table if not exists public.course_completions (
  id          uuid primary key default gen_random_uuid(),
  user_id     uuid not null references auth.users(id) on delete cascade,
  course_slug text not null,
  created_at  timestamptz not null default now(),
  unique (user_id, course_slug)
);

alter table public.course_completions enable row level security;

-- Owner may read their own completions.
drop policy if exists course_completions_select_own on public.course_completions;
create policy course_completions_select_own on public.course_completions
  for select using (auth.uid() = user_id);

-- CRITICAL: NO insert/update/delete policy for any non-service-role.
-- Service-role (recordCourseCompletion in module-progress.js) is the
-- ONLY writer. A client insert here would bypass the entire module
-- sequence gate and allow credential forgery.
--
-- DO NOT add: create policy course_completions_insert_own ...

-- =====================================================================
-- module_completions
-- =====================================================================
create table if not exists public.module_completions (
  id          uuid primary key default gen_random_uuid(),
  user_id     uuid not null references auth.users(id) on delete cascade,
  course_slug text not null,
  module_id   text not null,
  passed_at   timestamptz not null,  -- server clock only, never client-supplied
  unique (user_id, course_slug, module_id)
);

alter table public.module_completions enable row level security;

-- Owner may read their own module progress (for /progress reconcile endpoint).
drop policy if exists module_completions_select_own on public.module_completions;
create policy module_completions_select_own on public.module_completions
  for select using (auth.uid() = user_id);

-- No insert/update/delete policies for any non-service-role.
-- Service-role (recordModulePass in module-progress.js) is the ONLY writer.
-- Sequential gate, dwell gate, and artifact validation are server-enforced.
-- A direct PostgREST insert bypasses all of them.
--
-- DO NOT add: create policy module_completions_insert_own ...
```

---

## auth.uid() vs user_id TEXT — decision record

The existing `profiles` migration uses `user_id uuid` and `auth.uid() = user_id`. The three new tables above follow the same pattern. The Express server sends `req.auth.sub` (the Supabase Auth UUID as a string like `"550e8400-e29b-41d4-a716-446655440000"`); supabase-js's PostgREST driver casts it to `uuid` automatically when building the query. No `::text` cast is needed in either the application code or the policies.

If Alt. Ego ever adopts a non-Supabase Auth identity provider whose `sub` is not a UUID (e.g. a social sign-in that returns an opaque string), the `user_id` column type must be revisited before migration. For now: uuid everywhere, `auth.uid() = user_id` in every policy.

---

## Cert page — no public-read RLS policy needed

The `/api/credentials/cert/:id` endpoint reads the row via service-role (bypasses RLS) and renders a fixed HTML template. No raw row JSON is returned to the public. `hexagon_snapshot` values are rendered as an SVG polygon shape — not exposed as numbers. The `token` is only embedded in a `?token=` query param for the verify link, which is intentional (the token IS the shareable artifact). Conclusion: no public SELECT policy on `credentials` is warranted.

---

## Supabase project INACTIVE — prerequisite

All policies above require a live project. Before applying:

1. Restore the project from the Supabase dashboard (project ref `oinualxjxvyyysxypdfj`).
2. Verify the first migration ran: `SELECT tablename, rowsecurity FROM pg_tables WHERE schemaname='public';` — `profiles`, `courses`, `course_assignments` should all show `rowsecurity = true`.
3. Apply `20260629_credentials_completions_rls.sql` via the dashboard SQL editor or `supabase db push`.
4. Confirm: `SELECT tablename, rowsecurity FROM pg_tables WHERE schemaname='public' AND tablename IN ('credentials','course_completions','module_completions');` — all three should show `rowsecurity = true`.
5. Test with anon key: `GET /rest/v1/credentials` should return `[]` or 403, not all rows. `POST /rest/v1/course_completions` with a valid anon JWT should return 403.

---

## Not checked

- Whether the three tables currently exist in the paused DB (created manually via dashboard, or not at all). Cannot verify without restoring the project.
- Supabase Auth settings: email confirmation, password strength policy, session duration, MFA availability.
- Storage buckets — none appear to exist in the current codebase.
- Edge Functions — none in `server/`.
- Realtime subscriptions — not wired yet. When added: RLS applies to Realtime by default; confirm the Supabase project has Realtime enabled per-table only for tables where you intend it.
- `CREDENTIAL_SIGNING_SECRET` entropy — the code correctly refuses to operate without it, but the key length and randomness source were not verified. It should be >= 32 bytes from a CSPRNG (`openssl rand -hex 32`).
- `npm audit` on server dependencies — deferred.

---

## For Vision (knowledge-gap topics)

- Why the absence of an explicit INSERT/UPDATE/DELETE RLS policy is not the same as an explicit deny, and how to document "service-role-only write tables" in migrations so the next developer (or agent) does not accidentally add a client-accessible write policy. Anchored in the `course_completions` integrity invariant. [ultron alt-ego 2026-06-29 P0]

---

## Next pass

1. After restoring and applying the migration: re-audit the live DB with the Supabase MCP `get_advisors` tool — it surfaces missing RLS, security-definer functions without hardened `search_path`, and privilege issues. Confirm all four tables show clean.
2. Audit `CREDENTIAL_SIGNING_SECRET` key entropy and rotation procedure. If the current key was set to a short or human-readable value, rotate it (existing tokens become invalid — plan the migration window).