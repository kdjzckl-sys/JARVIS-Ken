---
agent: vision
query: Postgres SECURITY DEFINER functions — search_path privilege escalation + PostgREST anon exposure via Supabase RPC
date: 2026-06-20
mode: concept
domain: stack-internals
top_finding: Every SECURITY DEFINER function without SET search_path = pg_catalog, public is a privilege-escalation vector; every SECURITY DEFINER function in the public schema gets EXECUTE granted to PUBLIC by default, making it callable unauthenticated via Supabase's /rpc/ endpoint. PropSignal hit this three times across four migration cycles (008→014→016) despite fixing it each time — proof it needs to be structural (Supabase advisor in CI), not a discipline item.
applies_to: [alt-ego, auctus, jarvis]
connects_to: [2026-05-25-supabase-row-level-security, 2026-06-05-owasp-top-10-2021-nextjs-supabase, 2026-06-14-transaction-isolation-levels-postgres-write-skew]
---

# Postgres SECURITY DEFINER: search_path Hijack + PostgREST anon Exposure

## Mode
**concept** — Explicitly flagged by Ultron (2026-06-16 enterprise sprint, `vision_topics: 2`) as a recurring knowledge gap, not a one-off slip. PropSignal's migration history (three separate fixes across four migration cycles: 008 → 014 → 016) proves Kenneth will encounter this pattern again every time he writes a new trigger or privileged helper function. Mode is concept because the mechanics are the thing that change behavior — knowing "just add SET search_path" without knowing why produces the same miss migration 013 did.

## Answer
`SECURITY DEFINER` is Postgres's way to let a low-privilege caller execute a function as its owner (typically `postgres`) — it's the same mechanism Unix `setuid` uses. Without it, functions run as the calling role (`SECURITY INVOKER`, the default). The two hazards are distinct but co-occur on every SECURITY DEFINER function you write. **Hazard 1 — search_path hijack:** if the function definition doesn't pin `search_path`, a caller who can CREATE in any schema can shadow `pg_catalog` or `public` objects inside the function, and the function unwittingly calls the attacker's version while running as `postgres`. **Hazard 2 — PostgREST anon exposure:** Supabase uses PostgREST to expose every function in the `public` schema as a REST RPC at `/rest/v1/rpc/function_name`. Postgres grants EXECUTE to `PUBLIC` by default on newly created functions, which includes the `anon` role — so an unauthenticated HTTP caller can invoke a function that runs with owner privileges, bypassing RLS. The fix for both is two lines immediately after the function definition; the structural fix is a CI advisor check that fails loud if either is missing.

## How it works

### 1. SECURITY DEFINER vs SECURITY INVOKER

From the Postgres docs [1]:
> "SECURITY INVOKER indicates that the function is to be executed with the privileges of the user that calls it. That is the default."
> "SECURITY DEFINER specifies that the function is to be executed with the privileges of the user that owns it."

In Supabase, the function owner is typically the `postgres` superuser. That means a function marked `SECURITY DEFINER` — whether an RLS-helper, a trigger, or an RPC — runs as a superuser regardless of who calls it. The power is real and sometimes necessary:
- **RLS policy performance:** calling `is_org_member(org_id)` from a policy that needs to check a memberships table requires a lookup that bypasses the caller's own row-level filter. SECURITY DEFINER lets the function see all rows to do the join, then return only the boolean [see [[2026-05-25-supabase-row-level-security]] §performance — the 178,000ms→12ms SECURITY DEFINER fix].
- **Trigger functions:** a `BEFORE INSERT` trigger on `memberships` that reads `organizations.allowed_email_domains` must do so across all orgs, not just what the inserting user can see. SECURITY DEFINER is the right tool.

The privilege is exactly why both hazards are serious.

### 2. The search_path hijack

Postgres resolves unqualified object names (e.g., `FROM users`, `SELECT count(*)`) by searching schemas in order of the session's `search_path`. By default: `"$user", public` — and critically, `pg_temp` is always prepended by the planner as the first entry unless you explicitly exclude it [1].

**The attack path:**
1. Attacker has CREATE TEMP TABLE privileges (any authenticated user does in Postgres by default).
2. A SECURITY DEFINER function exists in `public` without a pinned `search_path`.
3. Attacker creates a temp table or function named to shadow something the DEFINER function calls — e.g., a `pg_temp.organizations` table returning fake rows, or a `pg_temp.log_audit` function that exfiltrates data.
4. Attacker calls the DEFINER function. The function's search_path resolves to the session's current path, which includes `pg_temp` first.
5. The function — running as `postgres` — calls the attacker's `pg_temp` version of the object, not the real one.
6. Result: privilege escalation under the owner's identity.

Postgres docs, verbatim [1]:
> "For security, search_path should be set to exclude any schemas writable by untrusted users. This prevents malicious users from creating objects (e.g., tables, functions, and operators) that mask objects intended to be used by the function. Particularly important in this regard is the temporary-table schema, which is searched first by default, and is normally writable by anyone."

**The fix (in the function definition):**
```sql
CREATE OR REPLACE FUNCTION compute_lead_score(p_lead_id uuid)
RETURNS numeric LANGUAGE plpgsql SECURITY DEFINER
SET search_path = pg_catalog, public   -- ← pins the path; pg_temp excluded
AS $$ ... $$;
```

Or via `ALTER FUNCTION` (what migrations 008, 014, 016 did after the fact):
```sql
ALTER FUNCTION public.compute_lead_score(uuid)
  SET search_path = pg_catalog, public;
```

Placing `pg_catalog` first is the standard safe order — built-in catalog objects resolve first, application objects second, with `pg_temp` never in the path.

Strictest option: `SET search_path = ''` (empty string) forces every reference inside the function to be fully qualified (`public.organizations`, `pg_catalog.count`, etc.) — more typing, but mechanically impossible to shadow anything.

### 3. PostgREST anon exposure

Supabase routes HTTP requests through PostgREST, which exposes functions in the `public` schema at `/rest/v1/rpc/<function_name>`. The calling role is mapped from the JWT: `anon` for unauthenticated requests (anon key only), `authenticated` for valid user JWTs, `service_role` for the service key.

**The exposure mechanism:**

Postgres grants EXECUTE to `PUBLIC` by default on newly created functions [1]:
> "by default, execute privilege is granted to PUBLIC for newly created functions."

`PUBLIC` is a pseudo-role that includes every role in the database, including `anon`. So immediately after you write:

```sql
CREATE OR REPLACE FUNCTION is_domain_allowed(p_domain text)
RETURNS boolean SECURITY DEFINER LANGUAGE plpgsql AS $$ ... $$;
```

An unauthenticated HTTP call `POST /rest/v1/rpc/is_domain_allowed` with `{"p_domain": "attacker.com"}` in the body calls that function with postgres-level privileges. The function's internal logic may be correct and safe — but the exposure surface itself is a footgun because:

1. **Info-leak probing:** even a function that only returns a boolean tells attackers something. `domain_allowed_for_any_org()` in PropSignal's migration 013 was correctly designed with minimal leakage (returns only `true`/`false`, no org names), but every anon-accessible SECURITY DEFINER function deserves a review of what a binary response reveals. An `org_exists(org_id)` function exposed to anon leaks org existence via timing or boolean.
2. **Surface area drift:** a function you thought was "safe" gains a new code path in a later migration, and the anon exposure was never re-evaluated.

**The fix — explicit REVOKE and selective GRANT:**

Postgres docs [1]:
> "Frequently you will wish to restrict use of a security definer function to only some users. To do that, you must revoke the default PUBLIC privileges and then grant execute privilege selectively."

```sql
BEGIN;
CREATE OR REPLACE FUNCTION enforce_membership_domain_allowlist()
RETURNS TRIGGER LANGUAGE plpgsql SECURITY DEFINER
SET search_path = pg_catalog, public
AS $$ ... $$;

-- Required: defeat the PUBLIC default
REVOKE EXECUTE ON FUNCTION public.enforce_membership_domain_allowlist()
  FROM PUBLIC, anon, authenticated;
-- Trigger fires regardless of EXECUTE grants; the REVOKE prevents direct /rpc/ calls
COMMIT;
```

For the one function that IS intentionally anon-callable (PropSignal's `domain_allowed_for_any_org` — needed for signup UX pre-flight check) [3]:
```sql
REVOKE ALL ON FUNCTION domain_allowed_for_any_org(TEXT) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION domain_allowed_for_any_org(TEXT) TO anon, authenticated;
-- ↑ Removes the implicit PUBLIC grant, re-grants only to named roles explicitly
```

### 4. SECURITY INVOKER vs DEFINER — the decision rule

The Supabase-relevant heuristic:

| Use case | Which |
|---|---|
| Trigger that only operates on its own table's data (no cross-table reads) | INVOKER (default) |
| Trigger that reads a second table at a privilege the calling session doesn't have | DEFINER — pin search_path, revoke anon/authenticated |
| RLS policy helper that needs to JOIN across tables (the 178,000ms→12ms case) | DEFINER — pin search_path, revoke anon/authenticated |
| RPC meant to be callable by authenticated users | INVOKER (let RLS do the work) |
| RPC that legitimately needs owner-level privilege to serve an anon caller | DEFINER — pin search_path, design for minimal leakage, explicit GRANT to anon |

When in doubt: INVOKER. SECURITY DEFINER is an escape hatch, not a default.

### 5. The structural fix: advisor in CI

The Supabase linter (surfaced via `get_advisors` MCP call or the dashboard) runs two checks relevant here [documented in PropSignal migration comments across migrations 008, 014, 016]:
- **`0011_function_search_path_mutable`** — flags any SECURITY DEFINER function without a pinned `search_path`.
- **`anon_security_definer_function_executable` / `authenticated_security_definer_function_executable`** — flags SECURITY DEFINER functions where anon or authenticated has EXECUTE.

**Making it structural** so migration N+1 doesn't repeat the miss migration 013 did:

**Option A — Supabase advisor in deploy checklist:** before merging any migration that adds a function, run `get_advisors` against a branch database (Supabase branching) and fail the PR if either advisor code appears with a new function name.

**Option B — CI SQL assertion** (no branch needed):
```sql
-- Fails if any public SECURITY DEFINER function lacks a pinned search_path.
-- Zero rows = pass. Any row = migration is missing a SET search_path.
SELECT p.proname AS function_name
FROM pg_proc p
JOIN pg_namespace n ON p.pronamespace = n.oid
WHERE n.nspname = 'public'
  AND p.prosecdef = true                          -- SECURITY DEFINER
  AND NOT (p.proconfig @> ARRAY['search_path=pg_catalog, public']);
```

**Option C — migration template convention** (cheapest, immediate):
```sql
-- TEMPLATE: paste these four lines for every new function
CREATE OR REPLACE FUNCTION public.new_function(...)
RETURNS ... LANGUAGE plpgsql SECURITY DEFINER
SET search_path = pg_catalog, public           -- ALWAYS: pin path
AS $$ ... $$;

-- ALWAYS: revoke PUBLIC default, then grant only what's needed
REVOKE EXECUTE ON FUNCTION public.new_function(...) FROM PUBLIC, anon, authenticated;
-- IF authenticated users need it:
GRANT EXECUTE ON FUNCTION public.new_function(...) TO authenticated;
-- IF explicitly intended for anon (rare — document why):
GRANT EXECUTE ON FUNCTION public.new_function(...) TO anon;
```

The PropSignal pattern of "fix it in a follow-up migration when the advisor catches it" has a cost: each follow-up is a separate deploy, a separate live-DB apply, and a window where the function is vulnerable between the creating and fixing migrations. The template locks it at author time.

## How this applies to Kenneth's stack

**PropSignal — the recurring pattern (not a one-off).**

PropSignal's migration history is the clearest possible evidence:
- **Migration 006** added `audit_discovery_job_changes()` SECURITY DEFINER. No search_path pin.
- **Migration 008** bulk-fixed the original 15 functions — but 006's function was added after 008 was written.
- **Migration 013** added `enforce_membership_domain_allowlist()` + `domain_allowed_for_any_org()` SECURITY DEFINER. No search_path pin on either [3].
- **Migration 014** fixed 006's function after the Supabase advisor caught it [4].
- **Migration 016** (enterprise sprint, 2026-06-16) fixed 013's two functions after the advisor caught them again [5].

The next SECURITY DEFINER function added to PropSignal will hit this again unless the migration template or CI assertion is in place. **Structural fix belongs in the repo before any new function is written.** The Ultron enterprise sprint brief called this out explicitly: "Migration 013 repeated the exact miss 014 had just fixed" [6].

The `domain_allowed_for_any_org()` case [3] is worth studying for its intentional anon exposure design: it does a boolean yes/no across all orgs' allowlists, returns only the boolean (not which org matched, not the list contents), and is explicitly documented in the migration comment. That's the minimum viable info-leak profile for an anon-accessible SECURITY DEFINER function. Any future anon-callable DEFINER function should be held to the same standard.

**Alt. Ego — install the template before the first function.**

Alt. Ego's Supabase schema is pre-built. The time to install the migration template convention is now, before the first SECURITY DEFINER function is written. Alt. Ego will need them for:
- **Astra identity engine:** aggregate queries across a user's journal entries where the user-facing RLS is too narrow for per-user aggregate views
- **Brotherhood leaderboards:** reading across users for ranking requires bypassing individual user-row RLS
- **Cross-table constraint triggers:** "user must complete Astra before Brotherhood unlocks" — a `BEFORE INSERT` trigger reading another table

Every one of these hits the same two-line fix + REVOKE pattern. The Brotherhood leaderboard case warrants extra scrutiny: if rank data is shown to unauthenticated visitors (landing page social proof, viral loops), that's a SECURITY DEFINER function intentionally exposed to `anon` — and the info-leak surface (ranks? user counts? scores?) is larger than PropSignal's boolean domain check. Design that interface with the same minimal-field discipline, not as an afterthought.

**JARVIS — lower priority, one watch item.**

JARVIS doesn't own a Postgres schema beyond the Supabase projects it connects to. But if Kenneth ever writes custom Supabase functions to support JARVIS features (agent-state tracking, semantic recall indexing), the same rules apply. JARVIS agents running off an MCP connection with service_role bypass RLS entirely for their own calls — but any function they touch that's also a PostgREST-accessible DEFINER function could be exploited by an external caller on the anon path.

## How this connects to the wiki
- **Strengthens:** [[2026-05-25-supabase-row-level-security]] — that brief flagged "A dossier on SECURITY DEFINER functions as a privilege boundary... worth a deep file before Alt. Ego leans on them." This is that file. The 178,000ms→12ms performance pattern appears in both; this brief adds the attack surface.
- **Strengthens:** [[2026-06-05-owasp-top-10-2021-nextjs-supabase]] — search_path hijack maps to A01 (Broken Access Control via privilege escalation) and A05 (Security Misconfiguration, the PUBLIC EXECUTE default). Now those categories have a concrete Supabase-specific instance beyond RLS-off.
- **Strengthens:** [[2026-06-14-transaction-isolation-levels-postgres-write-skew]] — both briefs are about hidden Postgres primitives that behave counterintuitively under concurrent or multi-privilege access. Common thread: "what your function body references isn't necessarily the object you think it is" (search_path injection parallels the way write skew exploits the gap between what a transaction read and what it wrote).
- **New page worth writing:** [[postgres-security-definer]] — concept hub: INVOKER vs DEFINER decision rule, search_path pin pattern, REVOKE/GRANT template, CI assertion SQL. This brief is its seed.
- **New page worth writing:** [[supabase-rpc-exposure]] — PostgREST function exposure mechanics, `anon`/`authenticated` EXECUTE defaults, info-leak probe surface, REVOKE-first-then-GRANT-selectively pattern. Pairs with [[postgres-security-definer]].

## Where we're uncertain
- **PostgREST function exposure mechanics (URL pattern, schema specifics):** the PostgREST docs were not directly fetchable this pass. The claim that functions in `public` are exposed at `/rpc/` and that `anon` inherits `PUBLIC` EXECUTE is sourced from [1] (the PUBLIC EXECUTE default) + PropSignal migration 008's inline comments that confirm the practical behavior [2]. The PostgREST docs on schema overrides and function exclusion should be confirmed at https://docs.postgrest.org/en/stable/references/api/functions.html before building new PostgREST-facing functions. Tier of the PostgREST claim: corroborated internal observation (primary behavior) + training knowledge (flag as needing primary doc confirmation).
- **Supabase advisor lint IDs (`0011_function_search_path_mutable`)** are sourced from migration comments, not directly from Supabase docs. The comments name the advisor as it appeared in advisor output at time of writing. The numeric ID may shift; the description string is more stable.
- **The CI SQL assertion (`proconfig @> ARRAY['search_path=pg_catalog, public']`):** the exact format of `pg_proc.proconfig` for a `SET search_path = pg_catalog, public` setting needs empirical verification against a live DB. The column stores GUC settings in `key=value` form, but whitespace handling in the array element needs a test before this assertion goes into CI. The concept is correct; the exact predicate string needs checking.
- **Alt. Ego's schema** doesn't yet exist — the Alt. Ego applications are pattern-level inferences from the described feature set, not confirmed findings in code.

## If Kenneth wants to push further
- **Write the PropSignal migration template now** — a `TEMPLATE.sql` file in `migrations/` with the four required lines (CREATE, SET search_path, REVOKE, GRANT) and a comment explaining why each exists. One artifact, permanently breaks the recurring miss.
- **A pulse on PostgREST schema isolation** — specifically, how to move a SECURITY DEFINER function to a non-public schema (e.g., `private`) so it's never PostgREST-accessible at all, and how Supabase's `private` schema convention works. For trigger functions and RLS helpers that should never be HTTP endpoints, this is the strictest isolation.

## Sources

Accessed 2026-06-20. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **PostgreSQL — CREATE FUNCTION (current docs).** https://www.postgresql.org/docs/current/sql-createfunction.html — SECURITY DEFINER vs INVOKER definitions (verbatim); the "Writing SECURITY DEFINER Functions Safely" section including the search_path warning, pg_temp risk, recommended `SET search_path = admin, pg_temp` pattern, and the `REVOKE ALL FROM PUBLIC` recommendation. Fetched 2026-06-20. Tier: **primary**.
2. **PropSignal AI — `migrations/008_lockdown_security_definer.sql`.** Local path `Prop-Signal-AI/migrations/008_lockdown_security_definer.sql` — the bulk lockdown: identifies 15 functions with mutable search_path and 9+9 with anon/authenticated EXECUTE exposure; documents the Supabase advisor lint IDs; shows the correct `ALTER FUNCTION ... SET search_path` + `REVOKE EXECUTE FROM anon, PUBLIC` pattern in production code. Tier: **primary** (live codebase, read 2026-06-20).
3. **PropSignal AI — `migrations/013_email_domain_allowlist.sql`.** Local path `Prop-Signal-AI/migrations/013_email_domain_allowlist.sql` — the miss: adds `domain_allowed_for_any_org()` SECURITY DEFINER without `SET search_path`; also shows the correct intentional-anon-exposure pattern (`REVOKE ALL FROM PUBLIC; GRANT TO anon, authenticated`) with inline security documentation. Tier: **primary** (live codebase).
4. **PropSignal AI — `migrations/014_audit_function_search_path.sql`.** Local path `Prop-Signal-AI/migrations/014_audit_function_search_path.sql` — fixes the migration 006 miss; names the attack class explicitly: "shadow pg_catalog references inside the function body and escalate the trigger's (table-owner) privileges." Tier: **primary**.
5. **PropSignal AI — `migrations/016_lockdown_013_definer_search_path.sql`.** Local path `Prop-Signal-AI/migrations/016_lockdown_013_definer_search_path.sql` — fixes migration 013's two functions; restates the recurring pattern and the advisor lint ID `0011_function_search_path_mutable`; added by the 2026-06-16 enterprise sprint. Tier: **primary**.
6. **Ultron brief — PropSignal enterprise sprint (2026-06-16).** `JARVIS/wiki/raw/agents/ultron/2026-06-16-prop-signal-enterprise-sprint.md` — flagged the two SECURITY DEFINER topics for Vision; identified the search_path miss on migration 013's functions via live Supabase advisor (not static read); noted "Migration 013 repeated the exact miss 014 had just fixed" as evidence of the structural gap. Tier: **primary** (internal).

### Triangulation notes
- **"EXECUTE granted to PUBLIC by default on new functions":** stated directly in the Postgres docs [1] with a verbatim quote. Corroborated by PropSignal migration 008 which observed the practical effect in the Supabase advisor output ("9+9 hits" on anon/authenticated callable DEFINER functions) [2]. Two independent sources, convergent.
- **"search_path = pg_catalog, public is the standard safe pin":** Postgres docs [1] recommend excluding `pg_temp` and writable schemas; migrations 008, 014, and 016 all independently use `pg_catalog, public` as the production implementation [2][4][5]. Four code instances + the docs recommendation. Convergent.
- **"PostgREST exposes public-schema functions at /rpc/":** sourced from PropSignal migration 008's inline comment ("can call ... via /rest/v1/rpc/") [2] + Ultron's enterprise sprint [6] ("SECURITY DEFINER functions to the anon/authenticated roles via PostgREST"). The PostgREST docs mechanism itself was not directly fetched — flagged in uncertainty.
