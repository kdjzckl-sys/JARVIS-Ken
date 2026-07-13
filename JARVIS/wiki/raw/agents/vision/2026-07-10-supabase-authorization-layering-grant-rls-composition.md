---
agent: vision
query: Supabase authorization layering — GRANT vs column-GRANT vs RLS policy composition, and why a server-side-only tool should be service-key-only (anon revoked) rather than lean on a USING(true) policy backed only by a column grant
date: 2026-07-10
mode: concept
domain: secure-coding
top_finding: A Supabase query must pass BOTH the SQL privilege check (table/column GRANT) AND every RLS policy — they compose as AND. A `USING(true)` policy therefore delegates the entire write decision to the GRANT, so a column GRANT becomes the sole load-bearing control and any later widening silently opens full-row write. For a server-side-only tool the fail-safe posture is revoke-all-from-anon + service-role-only, not permissive-policy + narrow-grant.
applies_to: [wow-brand-cockpit, alt-ego, leadsignal, propsignal, jarvis]
connects_to: [supabase-rls, supabase-service-role-vs-rls-client, supabase-auth-model, propsignal-ai, alt-ego, jarvis]
---

# Supabase authorization layering: GRANT vs column-GRANT vs RLS composition

## Mode
**concept** — this came out of a real Ultron P2 on the WOW Brand cockpit (2026-07-08), and it exposes a model gap Kenneth keeps reaching for across four surfaces (wow-brand, leadsignal, PropSignal, Alt. Ego): treating "I wrote an RLS policy" as if it were the whole authorization story. Shaped for retention — the four layers, exactly how they compose, why `USING(true)` is a non-control, and the fail-safe posture. Builds on [[supabase-rls]] and [[supabase-service-role-vs-rls-client]] instead of re-deriving them.

## Answer
There are **four distinct authorization layers** stacked in the Postgres/PostgREST/Supabase path, and they are not interchangeable: (1) **which Postgres role the request runs as** — decided by the API key + JWT, mapped by PostgREST; (2) **the SQL privilege system (GRANT)** — table-level and column-level, the SQL-standard "can this role touch this object/column at all"; (3) **Row-Level Security (RLS enable + policy)** — a per-row/per-command predicate the planner injects; and (4) **the two Supabase clients** — anon-key (+ optional caller JWT), which runs as `anon`/`authenticated` and is subject to both GRANT and RLS, vs **service-role**, which carries `BYPASSRLS` and skips layer 3 entirely.

They compose by **AND, not OR**: a normal (non-bypass) query must satisfy the GRANT check **and** every applicable RLS policy [1]. That is the whole point of the finding. A `USING(true) WITH CHECK(true)` policy passes layer 3 unconditionally, which means it **delegates the entire decision to layer 2 (the GRANT)**. In the WOW cockpit, the *only* thing stopping a full-row anon rewrite of `wow_leads` was a column-level `UPDATE(work, note)` GRANT — a genuine bound, but a **GRANT, not a policy**, so it's invisible to an RLS mental model and one `GRANT UPDATE ON wow_leads TO anon` (or a Supabase default-privilege reset) away from silently opening full-row write with no second gate [Ultron 2026-07-08 P2-1]. For a tool that runs **only server-side**, the correct posture is not "narrow the grant and trust the permissive policy" — it's **revoke all from `anon`/`authenticated` and run as service-role**, so the internet-facing PostgREST surface for those tables is inert. That posture **fails safe** (a widened grant or a leaked anon key hits a role with zero privileges); the `USING(true)` + column-grant posture **fails open** (one grant change disables the only real control).

## How it works

### The four layers, in request order

**Layer 1 — role selection (key + JWT → Postgres role).** Every PostgREST request carries a JWT derived from the Supabase key. PostgREST reads the `role` claim and runs `SET LOCAL ROLE <role>` for that HTTP request [3, prior brief]. No JWT / anon key → `anon`. A logged-in user's JWT → `authenticated`. The **service-role key's** JWT → `service_role`, a role Supabase gives the `BYPASSRLS` attribute [2]. Everything downstream keys off *which role you are now running as*.

**Layer 2 — the SQL privilege system (GRANT).** This is the SQL-standard "does this role hold the privilege on this object." Postgres: *"Any particular role will have the sum of privileges granted directly to it, privileges granted to any role it is presently a member of, and privileges granted to PUBLIC"* [5]. Two sub-cases matter here:
- **Table-level:** `GRANT UPDATE ON wow_leads TO anon` — the role can update *any* column of any row it can otherwise reach.
- **Column-level:** `GRANT UPDATE (work, note) ON wow_leads TO anon` — the role can update **only those columns**. Postgres: *"A user may perform SELECT, INSERT, etc. on a column if they hold that privilege for either the specific column or its whole table"* [5]. This is a **real, enforced bound** — the WOW cockpit's anon genuinely could not touch `business`/`phone`/`hook` because it held only the `(work, note)` column grant and no table-level UPDATE [Ultron 2026-07-08 P2-1]. Nuance worth internalizing: *"the table-level grant is unaffected by a column-level operation"* [5] — you **cannot** revoke a single column out of an existing table-level grant; a table grant is all-columns, period. Column-scoping only works if you *never* granted at the table level.

**Layer 3 — RLS (enable + policy).** Postgres, verbatim: *"In addition to the SQL-standard privilege system available through GRANT, tables can have row security policies that restrict, on a per-user basis, which rows can be returned… or inserted, updated, or deleted"* [1]. Three load-bearing facts:
- **RLS is *in addition to* GRANT** — this is the AND composition. Passing RLS never grants a privilege you don't hold; failing RLS never matters if the GRANT already denied you. Both must pass.
- **Enabling RLS with no policy = default-deny:** *"If no policy exists for the table, a default-deny policy is used, meaning that no rows are visible or can be modified"* [1]. This is why the WOW cockpit's anon INSERT/DELETE were safe *despite* having table grants — there was no INSERT/DELETE policy, so PostgREST default-denied them at layer 3 [Ultron 2026-07-08 P2-1].
- **USING vs WITH CHECK:** USING filters visible rows (SELECT/UPDATE/DELETE see-side); WITH CHECK validates written rows (INSERT/UPDATE write-side) [1]. A `true` on either side is a pass-through — it removes layer 3 from the decision for that command.

**Layer 4 — the two clients (and BYPASSRLS).** *"Superusers and roles with the BYPASSRLS attribute always bypass the row security system"* [1]. Supabase's service-role key is exactly that role [2]. So the service-role client is subject to **layer 2 (GRANT)** but **not layer 3 (RLS)** — it's the intended admin escape hatch, and the reason routing user reads through it silently voids every policy (the leadsignal/PropSignal pattern in [[supabase-service-role-vs-rls-client]]). The anon/authenticated client is subject to **both** layers 2 and 3.

### Why `USING(true)` is not a security control

A policy exists to *make a decision*. `USING(true) WITH CHECK(true)` decides nothing — it evaluates to a constant pass. Because the layers compose as AND, a policy that always passes hands the entire authorization verdict to whatever **remains** in the AND chain — layer 2, the GRANT. So the security question silently changes from "what does my policy allow?" to "what does my GRANT allow?" — and the GRANT is:
- **A different mechanism** (SQL privilege, not a row predicate), so it doesn't show up when you read `pg_policies` or reason about "my RLS."
- **Coarser** — it's per-column-or-table, with no per-row or per-JWT-claim logic.
- **Easy to widen accidentally** — a `grant update on <table> to anon`, a Supabase dashboard "enable write" toggle, an `alter default privileges`, or a migration that re-grants can all re-open it, and none of them *look* like an RLS change.

That's the trap in one line: **`USING(true)` moves the load onto a control (the GRANT) that your RLS mental model doesn't watch.** The WOW cockpit was one column-grant edit from full-row anon write, and nothing in the policy layer would have flagged it [Ultron 2026-07-08 P2-1].

### Why server-side-only ⇒ service-role-only, and how it fails safe

Two facts about the anon/publishable key: it is **designed to be public** and **safe to expose** [2], and the project's PostgREST endpoint is on the **public internet regardless of where the cockpit runs** [Ultron 2026-07-08 threat model]. So for a tool whose key never touches a browser, *every anon privilege is pure attack surface with zero functional benefit* — the anon role does no work the app needs.

Compare the two postures on the axis that matters, **how they fail:**

| | `USING(true)` + column GRANT | revoke-all-from-anon + service-role |
|---|---|---|
| Normal operation | works | works |
| Anon key leaks / is committed | attacker gets the column-grant write + all anon SELECT (call notes) | attacker gets a role with **zero grants** → inert |
| Someone widens the grant | **full-row anon write, silently** | widening a grant on a role nobody uses changes nothing reachable |
| Where the real control lives | one GRANT, unwatched by RLS review | the key custody boundary (service key stays server-side) |
| Failure direction | **fails open** (disclosure/write) | **fails safe** (denied) |

The service-role posture concentrates the whole risk into **one thing you already have to protect anyway** — the secret key never reaching the client — and makes the internet-facing surface for those tables a default-deny wall. That is strictly the stronger design for anything that isn't a browser client. (For a *browser* client you can't do this — you need anon + real RLS, because the key is in the user's hands. The rule is specific to **server-side-only** tools.)

The remediation Ultron prescribed, order-sensitive (add the key *before* revoking, or the cockpit 500s on read): deploy `SUPABASE_SERVICE_KEY` to the gitignored `.env.local`, then `revoke all on wow_leads, wow_worklog from anon, authenticated` and drop the four permissive policies, leaving RLS *enabled* (so anon/authenticated stay default-denied) [Ultron 2026-07-08 P2-1].

## How this applies to Kenneth's stack

**WOW Brand guest-queue cockpit (project `chjcmezyezlwuoteaicx`) — you hit this for real, P2 open.** The write/read boundary was exactly the anti-pattern above: one always-true UPDATE policy (`wow_leads_update`, `USING(true) WITH CHECK(true)`, roles `{anon, authenticated}`) plus a column `UPDATE(work, note)` GRANT as the *sole* write control, and anon SELECT on `wow_worklog` + `wow_leads.note` exposing **your call notes** to anyone holding the (designed-public) anon key [Ultron 2026-07-08 P2-1]. It holds today only because the cockpit runs on `127.0.0.1:3037` and the key is gitignored — Ultron's own note is that **it jumps to P1 the moment it leaves 127.0.0.1**. The fix is the service-key-only collapse. Three things to lock into memory from your own audit trail:
1. The column GRANT *was* doing real work — anon genuinely couldn't touch `business`/`phone`/`hook`, and INSERT/DELETE were default-denied for lack of a policy [Ultron 2026-07-08 P2-1]. So this isn't "the audit was wrong that it held." It's "the thing holding it is a GRANT, and GRANTs are widened by edits your RLS review never sees."
2. Because the cockpit is server-side, there is **no reason to grant anon anything** — the anon surface is all cost, no benefit.
3. Do it in the right order — key first, then revoke — or you take the cockpit down.

**And note the two later commits already applied the lesson on the newer surfaces**, which is the pattern worth generalizing: the Vercel Next.js rebuild (`@bb440a2`) set RLS **deny-all** on `wow_leads`+`wow_worklog` and routed *all* access server-side via service-role behind `requireUser()` (session + allowlist) — the anon key became inert surface that can't read notes [Ultron 2026-07-08]. The multi-tenant rebuild (`@35c44e1`, migration 0003) then **dropped the legacy `USING(true)` single-user policies** so the OR-permissive-defeat class is closed, keeping only tenant-scoped `_own` policies [Ultron 2026-07-09]. That migration also preserves the [[supabase-rls]] EXECUTE-on-RLS-helper lesson: `email_is_allowed` stays `authenticated`-executable *because RLS calls it*, while the other SECURITY DEFINER functions have EXECUTE revoked from anon (service-role only) with `search_path` pinned [Ultron 2026-07-09]. So the localhost cockpit (the P2) is the last surface still carrying the old posture.

**leadsignal (SaaS Lead-Gen Enterprise) & PropSignal — same anon-vs-service-role axis, different failure mode.** There the bug was the *inverse* — routing user reads through service-role so RLS was bypassed and never engaged [[supabase-service-role-vs-rls-client]]. WOW is the mirror image: anon left *too privileged* behind a non-policy. Same underlying model gap ("which role runs this query, and which layers actually gate it"), two opposite symptoms. The unifying rule: **for every Supabase query, name the role and name which of the four layers is actually deciding.** If the answer is "a `true` policy, so really the GRANT," you have a WOW-class hole; if it's "service-role, so RLS is off," you have a leadsignal-class hole.

**Alt. Ego — bake the distinction into the scaffold, pre-beta.** Alt. Ego is genuinely multi-tenant user data (Astra personas, Higher-Self progression, Brotherhood graph), so unlike WOW it **needs** the anon + real-RLS path for its browser clients — it can't just go service-role-only. That makes the discipline *harder*, not easier: every user table needs a **substantive** RLS predicate (`(select auth.uid()) = user_id`), never a `USING(true)`, and any column you don't want a user rewriting must be excluded by **not table-granting** it (column-grant only what the client legitimately writes), because you can't claw a column back out of a table grant [5]. Server-only admin/aggregation paths use service-role in one audited module; per-request user paths use anon + cookie JWT so RLS binds [[supabase-service-role-vs-rls-client]]. The WOW lesson for Alt. Ego: a permissive policy plus a "narrow enough" grant is a time bomb — the grant gets widened by a future migration and the policy never objects.

**JARVIS — one watch item, unchanged.** If JARVIS's Supabase MCP credential is ever a service-role key, an agent run inherits `BYPASSRLS` over live tenant data — the layer-4 footgun at the tooling layer. Scope the MCP credential; treat a service key as the DB-layer equivalent of a permission wildcard [[jarvis]].

## How this connects to the wiki
- **Strengthens:** [[supabase-rls]] — adds the missing layer *below* RLS: the GRANT system RLS composes with (AND), and the column-GRANT nuance. That page taught "RLS is a per-row WHERE"; this one taught "RLS is only half the check — the GRANT is the other half, and a `true` policy hands it the whole decision."
- **Strengthens:** [[supabase-service-role-vs-rls-client]] — that page is the "service-role bypass = RLS voided" failure mode; this is its mirror ("anon over-privileged behind a non-policy"). Together they're the full anon-vs-service-role decision matrix. Add a cross-link.
- **Strengthens:** [[supabase-auth-model]] — the key→role→layer chain is the authz consequence of the auth model.
- **Strengthens:** [[propsignal-ai]] — supplies the third data point that this is a *class* of model gap, not a one-off.
- **New page worth writing:** [[supabase-authorization-layering]] — promote this brief to a concept hub: the four layers, the AND-composition, `USING(true)` as a non-control, the server-side-only ⇒ service-role-only rule, and the column-grant nuance. This is the page Ultron cites on every future Supabase grants/RLS audit.
- **New page worth writing:** [[wow-brand-engine]] — this internship surface now has three Ultron briefs and a Vision brief but no entity hub; it's an orphan-in-waiting. Stub it, link to [[auctus-systems-and-ops]] or a dedicated internships entity + [[supabase-rls]].

## Where we're uncertain
- **Column-grant vs Supabase defaults.** The exact trigger that would silently re-widen the WOW anon grant (a manual `GRANT`, a dashboard toggle, or an `ALTER DEFAULT PRIVILEGES` on a future table) wasn't enumerated by the audit — Ultron flagged the *class* ("a future grant or a Supabase default-privilege reset"), not a specific reproduced path. The mechanism (a table-level grant would supersede the column scope) is primary-source-solid [5]; the specific Supabase automations that could issue one are not individually verified here.
- **Key naming mid-migration.** Supabase is moving `anon`/`service_role` → **publishable**/**secret** naming; semantics unchanged (publishable = low-priv = `anon` role; secret = BYPASSRLS = `service_role`) but env-var names/labels differ by project age [2]. Verify which naming each project uses before copying `revoke`/env snippets. (as of July 2026)
- **Not live-probed.** The WOW findings are from schema/grant/policy inspection + Kenneth's confirmed 401-on-`business` test, not from firing real PATCH/DELETE writes at the live table with the anon key [Ultron 2026-07-08 "Not checked"]. The grant+policy inference is sound, but it's inference, not a fired exploit.
- **Service-key custody is out of scope but defeats everything.** The service-role posture is only as safe as the secret key staying server-side; it converts a broad DB-surface risk into a single key-custody risk, it doesn't eliminate risk.

## If Kenneth wants to push further
- **A dossier on `ALTER DEFAULT PRIVILEGES` + Supabase's default grant behavior** — exactly what privileges `anon`/`authenticated` get on a *newly created* table by default in a Supabase project, and how that interacts with the "RLS enabled but no policy = deny" default. That's the "what's the real starting posture of every new table I make" question, which is where silent over-granting originates.
- **A short build-doc: the four-layer checklist as a pre-migration gate** — for each new table, name (role that reads it, role that writes it, table vs column grants issued, RLS policies and whether any are `true`, service-role vs anon path). Ultron could run it as a rubric; it's the operationalized version of this brief.

## Sources

Accessed 2026-07-10. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **PostgreSQL Docs — Row Security Policies (current).** https://www.postgresql.org/docs/current/ddl-rowsecurity.html — verbatim "In addition to the SQL-standard privilege system available through GRANT…" (the AND-composition), "If no policy exists… a default-deny policy is used," BYPASSRLS/owner/FORCE bypass, USING vs WITH CHECK. Tier: **primary**.
2. **Supabase Docs — Understanding API keys.** https://supabase.com/docs/guides/api/api-keys — anon/publishable "safe to expose" vs service_role/secret with `BYPASSRLS`; secret-key-never-in-browser. Tier: **primary**.
3. **PostgREST Docs — Authentication (JWT → role).** https://postgrest.org/en/stable/references/auth.html — `role` claim extraction, `SET LOCAL ROLE <role>` per request, anon fallback. Tier: **primary** (via [[supabase-service-role-vs-rls-client]]).
4. **Ultron brief — WOW Brand guest-queue cockpit audit, 2026-07-08.** `JARVIS/wiki/raw/agents/ultron/2026-07-08-wow-brand-supabase-cockpit.md` — P2-1 (column-grant-as-sole-control, `USING(true)`, anon-reads-notes, service-key-only fix), the localhost threat model, "jumps to P1 off 127.0.0.1." Tier: **primary** (internal).
5. **PostgreSQL Docs — GRANT (current).** https://www.postgresql.org/docs/current/sql-grant.html — column-level privilege syntax and "hold that privilege for either the specific column or its whole table"; "the table-level grant is unaffected by a column-level operation"; the sum-of-privileges/PUBLIC model. Tier: **primary**.
6. **Ultron briefs — WOW cockpit Vercel rebuild (2026-07-08 `@bb440a2`) + multi-tenant rebuild (2026-07-09 `@35c44e1`).** `JARVIS/wiki/raw/agents/ultron/2026-07-08-wow-cockpit-vercel-app.md`, `…/2026-07-09-wow-cockpit-multi-tenant.md` — deny-all RLS + service-role-behind-requireUser posture; migration 0003 dropping the legacy `USING(true)` policies; EXECUTE-on-RLS-helper handling. Tier: **primary** (internal).
7. **Vision brief — Supabase service-role vs RLS client split, 2026-07-02.** `JARVIS/wiki/raw/agents/vision/2026-07-02-supabase-service-role-vs-rls-client-split.md` — the mirror failure mode (service-role bypass voids RLS); the "which role runs this query" rule. Tier: **primary** (internal).
8. **Vision brief — Supabase Row Level Security, 2026-05-25.** `JARVIS/wiki/raw/agents/vision/2026-05-25-supabase-row-level-security.md` — RLS enforcement model, permissive-OR vs restrictive-AND, `app_metadata` not `user_metadata`. Tier: **primary** (internal).

### Triangulation notes
- **A query must pass BOTH GRANT and RLS (AND-composition):** [1] states it verbatim ("In addition to the SQL-standard privilege system available through GRANT, tables can have row security policies that restrict…"), [5] supplies the GRANT half it composes with, and [4] observes the live consequence (anon INSERT default-denied at RLS *despite* holding a table grant; anon UPDATE bounded by the *column* grant *despite* a `true` policy). Full convergence — this is the load-bearing claim.
- **Column-level UPDATE genuinely bounds writable columns, but is a GRANT not a policy:** [5] (Postgres: privilege held "for either the specific column or its whole table"; table grant unaffected by column op) + [4] (anon confirmed limited to `(work, note)` by `information_schema.column_privileges`, no table-level UPDATE). Converge.
- **Server-side-only ⇒ service-role-only fails safe vs `USING(true)`+grant fails open:** [2] (anon key is public by design) + [4] (server-side cockpit ⇒ anon surface is all cost, revoke-all fix) + [1] (revoking all grants leaves RLS-enabled tables default-denied to anon). Converge on the recommendation.
