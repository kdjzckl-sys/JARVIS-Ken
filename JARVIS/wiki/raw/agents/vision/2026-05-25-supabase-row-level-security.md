---
agent: vision
query: Supabase Row Level Security — how RLS is enforced, common policy bugs, performance cost at scale
date: 2026-05-25
mode: concept
domain: stack-internals
top_finding: RLS is a per-row WHERE clause the Postgres planner injects — but it only protects requests that arrive as anon/authenticated JWTs; the service_role key bypasses it entirely, which is exactly why PropSignal's RLS is "theatre" today and why Alt. Ego must never let a service_role key touch a user-facing path.
applies_to: [alt-ego, jarvis, auctus]
connects_to: [propsignal-ai, jarvis, alt-ego]
---

# Supabase Row Level Security

## Mode
**concept** — Kenneth is learning RLS as a primitive he'll lean on for Alt. Ego's multi-tenancy and that Ultron already flagged as broken in PropSignal. Shaped for retention: mechanics, the bug taxonomy, the performance cliff, and exactly how it lands on his stack.

## Answer
RLS is row filtering enforced *inside Postgres*: when a table has RLS enabled, every query against it gets the matching policy's boolean expression silently AND-ed into its `WHERE`/`WITH CHECK`, per row, by the planner. Supabase's value-add is mapping the incoming API key/JWT to a Postgres role (`anon`, `authenticated`, or `service_role`) and exposing `auth.uid()` / `auth.jwt()` so policies can say "this row belongs to the logged-in user." The two things that bite everyone: (1) **`service_role` (and any `BYPASSRLS`/owner role) skips RLS entirely** — so if your server talks to Supabase with the service key, your policies do nothing; and (2) **a naive policy re-runs `auth.uid()` once per row**, turning a 9ms query into a 5-second one on a 100K-row table. Both are version-current as of May 2026 and both are live issues in Kenneth's stack.

## How it works

**The enforcement model (Postgres, not Supabase).** RLS is a core Postgres feature; Supabase wires auth into it. Mechanics from the Postgres docs [2]:
- You enable it per table: `ALTER TABLE t ENABLE ROW LEVEL SECURITY;`. With RLS on and **no policy, the default is deny-all** — zero rows visible or modifiable. This is the safe default *once enabled*; the danger is forgetting to enable it (see CVE below).
- A policy carries two expressions. **`USING`** filters which existing rows are *visible* (SELECT/UPDATE/DELETE see-side). **`WITH CHECK`** validates rows being *written* (INSERT/UPDATE write-side). If you omit `WITH CHECK`, Postgres copies the `USING` expression to it. So: INSERT needs `WITH CHECK` only; DELETE needs `USING` only; UPDATE needs **both** [1][2].
- **Permissive vs restrictive.** Multiple policies on a table combine with **OR** by default (permissive). Mark a policy `AS RESTRICTIVE` and it combines with **AND** [2]. Practical rule: permissive policies *grant* access (any one passing lets the row through); restrictive policies *subtract* (all must pass). Most bugs come from people writing two permissive policies expecting AND semantics and getting OR — i.e., a wider grant than intended.

**Who bypasses it — the load-bearing part [1][2]:**
- **Superusers and roles with `BYPASSRLS`** always skip RLS.
- **Table owners bypass it too**, unless you opt in with `ALTER TABLE t FORCE ROW LEVEL SECURITY`.
- Supabase's **`service_role` key is a `BYPASSRLS` role by design** — "These should never be used in the browser or exposed to customers" [1]. This is not a bug; it's the admin escape hatch. The bug is *using it as the app's default DB credential*.
- **Referential-integrity checks always bypass RLS** (FK/unique/PK), to keep integrity intact. Postgres explicitly warns this is a **covert channel**: an attacker can probe whether a value exists in a table they can't read by observing a unique-constraint or FK-violation error [2]. `leakproof` functions are the only other optimizer-level bypass.

**Supabase's role mapping [1]:**
- `anon` = unauthenticated request (just the publishable/anon key).
- `authenticated` = a valid user JWT.
- `service_role` = admin, bypasses everything.
- `auth.uid()` returns the user ID from the JWT, or **`null` when unauthenticated** — and `null = user_id` is `null` (falsy), so policies silently return nothing rather than erroring. Good failure mode, but it means a broken auth wiring looks like "no data" not "access denied."
- `auth.jwt()` exposes claims. **Critical:** use `app_metadata` (user *cannot* edit it) for authorization data, never `user_metadata` (user *can* edit it via the client) [1]. An RLS policy gating on `user_metadata.role = 'admin'` is self-serve privilege escalation.

**The performance model — why naive RLS falls off a cliff.** The policy expression is evaluated *per row scanned*. Supabase's benchmarks on a 100K–1M row table [4], triangulated against the docs [1]:
- **Wrap auth calls in a subquery.** `auth.uid() = user_id` calls the function per row; `(select auth.uid()) = user_id` makes Postgres run it once as an **initPlan** and cache the scalar for the whole statement. Benchmark: **179ms → 9ms** [4]. With a table join inside the function: **11,000ms → 7ms**.
- **Index the policy columns.** A btree index on `user_id` (the column the policy filters): **171ms → <0.1ms**, "over 100x" [4].
- **Specify `TO authenticated`.** Without it, the policy expression executes even for `anon` requests before failing. Adding `TO authenticated`: **170ms → <0.1ms** [4], because the planner short-circuits for the wrong role.
- **Security-definer function for joins.** Moving a join-heavy check (e.g., "is this user in this team") into a `SECURITY DEFINER` function that itself bypasses RLS on the lookup table: **178,000ms → 12ms** [4]. Caveat: a `SECURITY DEFINER` function is a privilege boundary — audit it like one, lock its `search_path`, and don't let it leak rows it shouldn't.
- **Minimize joins in policies / push filters client-side.** Restructure source↔target joins into `IN`/`ANY` on a subquery (**9,000ms → 20ms**), and have the client also send the explicit `.eq('user_id', …)` the policy implies, so the planner gets the filter early (**171ms → 9ms**) [1][4].

Net: well-written, indexed, `(select …)`-wrapped policies add **<5ms**; unindexed per-row subquery policies add **hundreds of ms to seconds** [3, scraped — but consistent with the primary benchmarks above].

**The common-bug taxonomy:**
1. **RLS never enabled.** Tables created via SQL or the table editor have RLS **off by default**; the anon key then reads everything. This is **CVE-2025-48757** — a scan found 303 endpoints across 170 Lovable/AI-builder + Supabase projects (10.3% of 1,645 analyzed) with tables readable by unauthenticated anon requests [3, scraped — needs primary CVE/NVD confirmation; see uncertainty]. The pattern, not the specific CVE, is the lesson: enable RLS on every table in an exposed schema.
2. **Trusting `service_role` to be "internal."** If the app's default DB client uses the service key, RLS is decorative. This is PropSignal exactly [Ultron, prop-signal brief].
3. **No `TO` clause.** Policy runs for `anon` too; both a perf hit and, if the expression is wrong, a leak.
4. **Gating on `user_metadata`** — user-editable, so forgeable [1].
5. **Only testing SELECT.** INSERT/UPDATE/DELETE need their own policies and their own tests; a missing `WITH CHECK` on UPDATE lets a user rewrite a row's `user_id` to steal it [3].
6. **Views silently bypass RLS.** A view is owned by `postgres`, so in Postgres ≤14 it runs as a definer and ignores the caller's RLS. **Postgres 15+** fixes this: create the view with `WITH (security_invoker = true)` so it obeys the *caller's* policies [3, scraped — corroborated by Supabase advisor lint `0010_security_definer_view`].

## How this applies to Kenneth's stack

**PropSignal (Auctus deliverable) — already diagnosed, now you know *why*.** Ultron's `2026-05-22` brief said "RLS is theatre" because `db.py` routes 100% of traffic through the `service_role` key with a hardcoded `DEFAULT_ORG_ID` [[propsignal-ai]]. This brief is the mechanism: `service_role` is a `BYPASSRLS` role [1][2], so the `org_id` policies in migrations 001–006 are *never evaluated* for anything the Streamlit app does. The fix Ultron prescribed — rebuild the app as an authenticated client using the **anon key + per-user JWT** — is precisely what flips those dormant policies into live enforcement. Nothing in the schema changes; the policies were correct, the *credential* was wrong. When that rebuild happens, watch the perf cliff: PropSignal's `compute_lead_score` trigger already does per-row work (Ultron P2-1), and org-scoped RLS on `leads`/`lead_signals` will add a per-row `org_id` check on top — so wrap any `auth.jwt() ->> 'org_id'` in `(select …)` and index `org_id` from day one, or the 200-lead bulk ingest will crawl.

**Alt. Ego (Next.js + Supabase) — this is the one to get right *before* beta.** Alt. Ego is multi-tenant user data (personas, character progression, journaling-type content) — the canonical RLS use case. The design rules, in order of how badly they bite:
- **Server vs client boundary is a `service_role` trap.** In Next.js, anything in a Server Component, Route Handler, or Server Action *can* hold the service key. The moment you instantiate a Supabase client with the service key to "just make this query work," you've turned off RLS for that path. Rule: the service key lives in exactly one audited admin module, never in the per-request user client. The per-request client must carry the user's JWT (via `@supabase/ssr` cookie handling) so it runs as `authenticated` and RLS applies.
- **Every user table:** `ENABLE ROW LEVEL SECURITY`, then a policy `TO authenticated USING ((select auth.uid()) = user_id) WITH CHECK ((select auth.uid()) = user_id)`, and a **btree index on `user_id`**. That's the <0.1ms path [4].
- **Authorization data goes in `app_metadata`**, never `user_metadata` [1] — if Alt. Ego ever has tiers/admin flags, this is where forgery happens.
- **If you build admin or aggregate views, use `security_invoker = true`** (Postgres 15+, which Supabase runs) or they'll leak across users.
- **Test the write side.** A user must not be able to UPDATE another user's persona's `user_id`. Untested `WITH CHECK` is the silent multi-tenant hole.

**JARVIS — mostly N/A, one watch item.** JARVIS's data is the local Obsidian vault, not Supabase, so RLS doesn't apply to the wiki. But the **`service_role`-bypasses-everything** principle generalizes to JARVIS's own secrets hygiene: any Supabase MCP credential JARVIS holds (it has the Supabase MCP toolset available) should be scoped, not a service key, so an agent run can't silently bypass tenant isolation on Kenneth's projects. Connects to [[jarvis]]'s config-hygiene baseline.

## How this connects to the wiki
- **Strengthens:** [[propsignal-ai]] — supplies the Postgres-level *why* behind Ultron's "RLS is theatre" finding; the `service_role` = `BYPASSRLS` mechanic is the root cause of P0-1.
- **Strengthens:** [[jarvis]] — extends the `2026-05-20` config-hygiene principle (wildcards/over-broad grants collapse intent) to DB credentials: a service key is the DB-layer equivalent of a permission wildcard.
- **Strengthens:** [[alt-ego]] — first concrete security primitive for the beta architecture; multi-tenant isolation is an RLS problem.
- **New page worth writing:** [[supabase-rls]] — a concept hub: enforcement model, role mapping, bug taxonomy, perf checklist. This brief is its seed; Ultron will cite it when auditing Alt. Ego auth.
- **New page worth writing:** [[nextjs-server-client-boundary]] — the service-key-on-the-server trap deserves its own page; it's where Alt. Ego is most likely to leak.

## Where we're uncertain
- **CVE-2025-48757 specifics** (303 endpoints / 170 projects / 10.3%) come from a single scraped blog [3]. The *pattern* (RLS-off-by-default → anon leak) is confirmed by Supabase's own docs and is uncontroversial, but the exact figures and the CVE number need confirmation against NVD/an official advisory before they're load-bearing. Treating as orientation, not citation.
- **"RLS off by default" nuance:** tables created in SQL/editor are RLS-off; some Supabase template flows and the AI-builder integrations now nudge toward enabling it. The default may have tightened in recent dashboard versions — verify against the current dashboard rather than assuming.
- **Benchmark numbers** [4] are Supabase's own, on synthetic 100K–1M row tables. Directionally robust and consistent across three sources, but absolute ms will differ on Alt. Ego's real schema and instance size.
- **`security_invoker` view behavior** is Postgres 15+; confirmed Supabase runs ≥15, but worth checking the specific project's PG version before relying on it.

## If Kenneth wants to push further
- **A second pass on the Next.js + Supabase auth wiring specifically** — how `@supabase/ssr` propagates the JWT through Server Components, middleware, and Server Actions so RLS stays live end-to-end, and where the service key is *safe* to use (webhooks, cron, admin). This is the concrete Alt. Ego build doc.
- **A dossier on `SECURITY DEFINER` functions as a privilege boundary** — the 178,000ms→12ms fix is also a footgun; `search_path` hijacking and over-broad definer functions are their own CVE class. Worth a deep file before Alt. Ego leans on them for team/sharing features.

## Sources

Accessed 2026-05-25.

1. **Supabase Docs — Row Level Security.** https://supabase.com/docs/guides/database/postgres/row-level-security — role mapping (anon/authenticated/service_role), `auth.uid()`/`auth.jwt()`, USING vs WITH CHECK, `app_metadata` vs `user_metadata`, the `(select …)` perf pattern, TO clause, indexing. Tier: **primary**.
2. **PostgreSQL Docs — Row Security Policies (current).** https://www.postgresql.org/docs/current/ddl-rowsecurity.html — engine-level enforcement, default-deny, BYPASSRLS/owner bypass, FORCE ROW LEVEL SECURITY, permissive (OR) vs restrictive (AND), referential-integrity covert-channel warning, leakproof. Tier: **primary**.
3. **Vibe App Scanner — Supabase RLS Common Mistakes & the (select auth.uid()) trap / CVE-2025-48757.** https://vibeappscanner.com/supabase-row-level-security — bug taxonomy, CVE-2025-48757 figures, security_invoker view note. Tier: **scraped** (orientation only; CVE figures unverified).
4. **Supabase GitHub Discussion #14576 — RLS Performance and Best Practices.** https://github.com/orgs/supabase/discussions/14576 — the canonical benchmark table (179→9ms, 171→<0.1ms, 178,000→12ms, etc.) on 100K–1M row tables. Tier: **primary** (official Supabase repo, maintainer-authored).
5. **Ultron brief — PropSignal AI client-readiness audit, 2026-05-22.** `JARVIS/wiki/raw/agents/ultron/2026-05-22-prop-signal-client-readiness.md` — the service_role/DEFAULT_ORG_ID coupling that makes PropSignal's RLS inert. Tier: **primary** (internal).

### Triangulation notes
- **`service_role` bypasses RLS:** triangulated across [1] (Supabase: "special Service keys… bypass RLS"), [2] (Postgres: BYPASSRLS roles always skip), and [5] (Ultron observed it live in PropSignal). Full convergence — this is the firmest claim in the brief.
- **`(select auth.uid())` initPlan caching:** triangulated across [1] (docs prescribe it), [4] (179→9ms benchmark), [3] (independent restatement of the per-query-vs-per-row mechanism). Converge cleanly.
- **RLS-off-by-default → anon leak (CVE-2025-48757):** asserted by [3] only for the specific numbers; the *mechanism* is corroborated by [2]'s default-deny-only-once-enabled and [1]'s anon-role model. Mechanism solid, figures unverified.
