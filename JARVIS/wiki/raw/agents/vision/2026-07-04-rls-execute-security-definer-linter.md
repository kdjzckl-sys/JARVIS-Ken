---
agent: vision
query: Why RLS policies need the querying role to hold EXECUTE on referenced functions — and when the Supabase anon_security_definer_function_executable linter WARN is a false alarm
date: 2026-07-04
mode: concept
domain: secure-coding
top_finding: RLS policy expressions run as the querying role, so revoking EXECUTE on a policy-referenced SECURITY DEFINER helper fails every query closed (ERROR 42501) — the opposite of hardening.
applies_to: [general]
connects_to: [supabase-rls, postgresql-privileges, jwt-claims-trust]
---

# RLS policies require EXECUTE on referenced functions — SECURITY DEFINER doesn't change who may *call* the function

## Mode
concept — Kenneth hit this live on leadsignal and needs a durable mental model plus a decision rule he can reuse, not a one-off yes/no. The core is a single orthogonality (who may *call* vs. whose privileges the *body* runs with) that, once seen, kills a whole class of linter false alarms.

## Answer
A row-security policy is not evaluated by the table owner or by Postgres-superuser — it is evaluated **as the querying role** (`anon` / `authenticated`). So every function a policy references, the querying role must hold `EXECUTE` on. Revoking `EXECUTE` on a policy helper like `current_org_id()` to "harden" it therefore makes every query on the protected table fail with `ERROR 42501: permission denied for function current_org_id` [1][2]. That is a hard denial of service, not a security gain.

`SECURITY DEFINER` is **orthogonal** to this. It controls *whose privileges the function body runs with* (the owner's — which is what lets `current_org_id()` read the RLS-gated `profiles` table), **not who is allowed to invoke it**. Invocation is governed by the `EXECUTE` grant, and Postgres grants `EXECUTE` to `PUBLIC` by default on every function [3][4]. The Supabase `anon_security_definer_function_executable` linter flags that default grant generically; it is a **false alarm precisely when the flagged function is referenced by an RLS policy or is a caller's-own-data reader** — which is exactly what `current_org_id()` and `bootstrap_org()` are. The revoke is only genuinely safe when the function is unreachable by any policy and any client (e.g. PropSignal's `member_role()`, called only internally by a DEFINER `log_audit`).

## How it works

**1. Policy expressions run as the querying role.** From the PostgreSQL docs, verbatim [1]:

> "Policy expressions are run as part of the query and with the privileges of the user running the query, although security-definer functions can be used to access data not available to the calling user."

So when `authenticated` runs `SELECT * FROM leads`, and the policy is `USING (org_id = current_org_id())`, the `current_org_id()` call is made **by `authenticated`**. If `authenticated` lacks `EXECUTE`, the call is a privilege violation and the whole query aborts — SQLSTATE `42501`, `permission denied for function`. It doesn't fail *open* (row returns nothing), it fails *closed* (query errors out). Every read/write on that table dies. This is what Kenneth's live test reproduced: `revoke execute on current_org_id from authenticated` → 42501.

**2. `SECURITY DEFINER` ≠ "who may call it."** Two independent axes on a function:
- **Invocation right** — the `EXECUTE` privilege. Who is *allowed to call* the function at all. Governed by `GRANT/REVOKE EXECUTE`. Default: `PUBLIC` (everyone) [3][4].
- **Execution identity** — `SECURITY INVOKER` (default) vs `SECURITY DEFINER`. *Once called*, whose privileges the function **body** executes with. `INVOKER` = the caller's; `DEFINER` = the function owner's.

`DEFINER` is the reason `current_org_id()` can read `profiles` even though `profiles` is itself RLS-gated: the body runs as the owner (which bypasses or satisfies the profiles policy), returns just the caller's own `org_id`, and hands that scalar back. But `DEFINER` says nothing about *who may pull the trigger* — that still requires `EXECUTE`. Revoking `EXECUTE` doesn't "lock down the powerful DEFINER function"; it just makes it uncallable, and if a policy is the caller, it makes the policy uncallable.

**3. Functions are `EXECUTE`-to-`PUBLIC` by default.** From the PostgreSQL privileges docs, verbatim [3]:

> "PostgreSQL grants privileges on some types of objects to `PUBLIC` by default when the objects are created. No privileges are granted to `PUBLIC` by default on tables... For other types of objects, the default privileges granted to `PUBLIC` are as follows: ... `EXECUTE` privilege for functions and procedures..."

This is *why the linter fires at all*: every function you `CREATE` is, by default, executable by `anon` and `authenticated` (both inherit `PUBLIC`). The linter sees "a `SECURITY DEFINER` function that `anon`/`authenticated` can execute" and warns generically, because in the *general* case an anon-callable DEFINER function is an RLS-bypass primitive an attacker can invoke directly through PostgREST (`POST /rest/v1/rpc/fn`). The linter cannot tell, from grants alone, whether the function is (a) a dangerous directly-callable escalation RPC or (b) a benign scalar helper a policy needs. That discrimination is what you supply.

**4. Why `current_org_id()` is safe to leave `EXECUTE`-able.** It reads `profiles` by `auth.uid()` and returns **only the caller's own** `org_id` (NULL for `anon`, since `auth.uid()` is NULL). There is no argument an attacker can pass to make it return *someone else's* org. Direct invocation via `rpc/current_org_id` returns the caller their own org id — zero cross-tenant exposure. And it **must** stay `SECURITY DEFINER` because its whole job is reading the RLS-gated `profiles` table on the policy's behalf. Downgrading it to `INVOKER` would make it unable to read `profiles` under the querying role's own (RLS-restricted) view, breaking isolation a different way.

## How this applies to Kenneth's stack

**leadgen-enterprise / leadsignal (the surface that generated this).** Ultron's 2026-07-01 audit flagged `current_org_id()` and `bootstrap_org()` under `anon_security_definer_function_executable`. Verdict: **false positive on both; do not apply the revoke.** Concretely:

- `current_org_id()` — referenced by the RLS policies on the tenant tables (the `org_id = current_org_id()` isolation predicate). It is a **policy helper AND a caller's-own-data reader** — it trips *both* false-alarm conditions. Kenneth already proved the harm live: `revoke execute ... from authenticated` → `42501 permission denied for function current_org_id`, every tenant query dead. Leave the grant. Keep it `SECURITY DEFINER` (it reads RLS-gated `profiles`). This is the load-bearing isolation primitive — do not touch it to satisfy a linter.
- `bootstrap_org()` — the intended idempotent, auth-gated first-login RPC. Its grant already **excludes `anon`** (only `authenticated` can call it), which is the correct posture for a bootstrap RPC: a logged-in user provisions their own org exactly once. That's not the linter's dangerous case (anon-reachable escalation); it's a scoped, authenticated, idempotent write. Leave it.

The deeper reason the whole pattern is sound (Ultron's 2026-07-01 "confirmed/proven" finding): `current_org_id()` derives the tenant from `auth.uid()` reading `profiles`, and `profiles` has **no INSERT policy**, so a user cannot forge a row binding their uid to a foreign `org_id`. A forged `org_id` **JWT claim is therefore ignored** — the org is read from server-controlled DB state, not from the token. This is the correct multi-tenant isolation primitive: *DEFINER helper + `auth.uid()` + a profiles table the client can't write.* Trusting an `org_id` claim straight off the JWT would be the classic break; this design sidesteps it. (See the JWT-trust connection below — this is the same lesson as "never authorize off unverified token claims," applied at the RLS layer.)

**The PropSignal mirror — when the revoke IS correct (2026-06-24, open P3).** `member_role(uuid)` is flagged by the same lint (advisor 0029, the `authenticated` twin of 0028/0011). Here the revoke **is** safe: `member_role()` is **not referenced by any RLS policy** and **not reachable by the frontend** — it's called *only internally* by a `SECURITY DEFINER` `log_audit` function. When one DEFINER function calls another, the inner call runs under the **outer function's owner identity**, not the original client's role, so the inner function never needs a `PUBLIC`/`authenticated` `EXECUTE` grant to be reachable through its intended path. Revoking `EXECUTE ... FROM authenticated` on `member_role` removes the client-reachable RPC surface (an attacker can no longer `POST /rpc/member_role` to probe roles) while leaving the internal `log_audit` path intact. That P3 is a *real* finding — Kenneth should apply it.

**The decision rule (pin this):**

> A `SECURITY DEFINER` function flagged by `anon/authenticated_security_definer_function_executable` — do NOT revoke `EXECUTE` if **either**:
> 1. it is **referenced by an RLS policy** (`USING`/`WITH CHECK` expression), or
> 2. it is a **caller's-own-data reader** — it takes no attacker-controlled key and returns only data scoped to `auth.uid()`.
>
> DO revoke `EXECUTE` (from `anon`, from `authenticated`, or both — whichever can't legitimately reach it) when **all** hold:
> 1. **no** RLS policy references it, AND
> 2. it is **only called internally** by another `SECURITY DEFINER` function (or a trigger), AND
> 3. it is **not part of the intended client RPC surface** (frontend never calls it, and it shouldn't be a public `rpc/` endpoint).
>
> Test the revoke on a **branch/preview DB**, not prod — the failure mode (42501 on every query) is total, not partial.

This rule generalizes to Alt. Ego's Supabase backend (`oinualxjxvyyysxypdfj`), which uses the same `auth.uid()`-derived-tenancy shape. Any future `current_*_id()` helper there falls under case (1)/(2) — leave it; any internal-only DEFINER audit/log helper falls under the revoke case.

## How this connects to the wiki
The wiki currently has **no `index.md`, no `pages/concepts/`, and no prior Vision or Ultron briefs saved** — it's just `raw/agents/<agent>/`. So there's nothing existing to strengthen or contradict; this brief is a seed. Proposed pages (in priority order):
- New page worth writing: `[[supabase-rls]]` — the canonical concept page for Kenneth's RLS model: `auth.uid()` → DEFINER helper → policy predicate; profiles-has-no-INSERT-policy is the isolation keystone. This brief is its first source.
- New page worth writing: `[[postgresql-privileges]]` — `EXECUTE`-to-`PUBLIC`-by-default, `GRANT/REVOKE`, `SECURITY DEFINER` vs `INVOKER`, `BYPASSRLS`. The mechanics half.
- New page worth writing: `[[supabase-database-linter-false-positives]]` — a running ledger of which advisor WARNs are noise on Kenneth's surfaces and why (this decision rule is entry #1; the `security_definer_view` 0010 rule is a likely entry #2).
- New page worth writing: `[[jwt-claims-trust]]` — "never authorize off unverified token claims"; the RLS `org_id`-claim-ignored finding is the DB-layer instance of this, and it'll connect to the Alt. Ego JWT/HS256 notes in memory.
- Entities to create as stubs: `[[Supabase]]`, `[[PostgreSQL]]`, `[[Row Level Security]]`, `[[Ultron]]`.

## Where we're uncertain
- **Lint rule numbering drift.** The ledger cites rule `0011`; live search returns `0028` (`anon_...`) and `0029` (`authenticated_...`) for the executable-DEFINER-function checks, and `0010`/`0011` for the `security_definer_view` checks. Supabase has renumbered/renamed advisor lints over time. The *name* `anon_security_definer_function_executable` is stable; treat the number as a moving reference. Confirm the current number against your own `get_advisors` output.
- **The Supabase troubleshooting page I fetched** ("Do I need to expose security definer functions in RLS policies") answers a *different* question — PostgREST exposed-schema/search-path config, not DB-level `EXECUTE` grants. It says you don't need to add DEFINER functions to the exposed schema, which is true and separate. The DB-`EXECUTE`-grant requirement is established by the PostgreSQL RLS + privileges docs [1][3] plus Kenneth's live 42501 repro, which is the stronger evidence anyway.
- **Version.** Confirmed against PostgreSQL "current" docs (PG 16/17-era wording) as of 2026-07-04. The "policy expressions run with the privileges of the user running the query" language has been stable since RLS shipped in PG 9.5, so this is not version-fragile. `EXECUTE`-to-`PUBLIC`-by-default is likewise long-standing.
- **Not verified:** whether leadsignal's policies reference `current_org_id()` in `WITH CHECK` as well as `USING` (they should, for write isolation). Worth a glance — a `USING`-only policy leaves INSERTs under-guarded regardless of this EXECUTE question.

## If Kenneth wants to push further
1. **Harden the RPC surface the *right* way.** Instead of revoking `EXECUTE` (which breaks policies), the real lever for genuinely-dangerous DEFINER functions is `REVOKE EXECUTE ... FROM anon` (keep `authenticated`) plus setting a locked `search_path` on the function (`ALTER FUNCTION ... SET search_path = ''`) to close the classic `SECURITY DEFINER` search-path-hijack attack. Worth a short dossier: "SECURITY DEFINER search_path hijack" — it's the *actual* CVE-class risk these functions carry, and the linter doesn't check for it.
2. **Audit whether any leadsignal DEFINER function is both anon-`EXECUTE`-able AND takes an attacker-controlled argument** — that's the true-positive shape of this lint. `current_org_id()` (no args, own-data) is safe; a hypothetical `get_org_leads(org_id uuid)` that trusts its argument would be the real hole. One pass across the `rpc/` surface would confirm none exist.

## Sources

Accessed 2026-07-04. Tiers: **primary** (spec / official docs / source / CVE), **trade** (recognized practitioner writing / talks), **scraped** (SO / blog / vendor marketing / search-snippet).

1. **PostgreSQL Documentation — Row Security Policies (5.9 / ddl-rowsecurity).** https://www.postgresql.org/docs/current/ddl-rowsecurity.html — the load-bearing quote: policy expressions run "with the privileges of the user running the query"; SECURITY DEFINER as the sanctioned escalation inside a policy; superuser/BYPASSRLS/FORCE ROW LEVEL SECURITY semantics. Tier: **primary**.
2. **PostgreSQL Error Codes (Appendix A).** SQLSTATE `42501` = `insufficient_privilege`, surfaced as `permission denied for function` — the exact error Kenneth's live revoke produced. https://www.postgresql.org/docs/current/errcodes-appendix.html — Tier: **primary**.
3. **PostgreSQL Documentation — Privileges (5.8 / ddl-priv).** Verbatim default-privilege list: `EXECUTE` granted to `PUBLIC` by default on functions and procedures (Table 5.2). This is why the linter fires on every DEFINER function. https://www.postgresql.org/docs/current/ddl-priv.html — Tier: **primary**.
4. **PostgreSQL Documentation — GRANT / CREATE FUNCTION.** `SECURITY DEFINER` vs `INVOKER` body-execution semantics; `GRANT/REVOKE EXECUTE ON FUNCTION` governs invocation independently of definer-status. https://www.postgresql.org/docs/current/sql-grant.html · https://www.postgresql.org/docs/current/sql-createfunction.html — Tier: **primary**.
5. **Supabase Docs — Performance and Security Advisors (database linter).** Lists the `*_security_definer_function_executable` advisor checks and the generic "grant EXECUTE only to appropriate roles / review DEFINER functions" recommendation the linter emits. https://supabase.com/docs/guides/database/database-advisors — Tier: **primary** (official docs; but the rule *rationale* is thin — the check itself is the artifact).
6. **Supabase Docs — Row Level Security.** Supabase's model for `auth.uid()`, `SECURITY DEFINER` helper functions inside policies, and the recommended tenant-isolation pattern. https://supabase.com/docs/guides/database/postgres/row-level-security — Tier: **primary**.
7. **Supabase Troubleshooting — "Do I need to expose SECURITY DEFINER functions in RLS policies?"** Confirms DEFINER helpers used *inside* policies do NOT need PostgREST exposed-schema/search-path entries (a distinct concern from DB `EXECUTE` grants — flagged in Uncertainty). https://supabase.com/docs/guides/troubleshooting/do-i-need-to-expose-security-definer-functions-in-row-level-security-policies-iI0uOw — Tier: **primary**.
8. **Ultron audit ledger — leadsignal (2026-07-01) & propsignal (2026-06-24).** Kenneth's own live-test evidence: the 42501 repro on `current_org_id`, the profiles-no-INSERT-policy isolation proof, and the `member_role`/`log_audit` internal-only mirror case. Tier: **primary** (own-system empirical).

### Triangulation notes
- **"Policy expressions run as the querying role, so it needs EXECUTE on referenced functions"**: converges across [1] (explicit doc statement), [3] (PUBLIC-default explains why it *usually* works silently), and [8] (live 42501 when the grant is removed). The three independently establish mechanism + default + failure mode. No disagreement.
- **"The linter revoke is sometimes correct"**: [5] (generic recommend-revoke) vs [1]/[8] (revoke breaks policy helpers). These don't contradict — the linter is right for the true-positive shape (anon-reachable escalation RPC) and wrong for the policy-helper/own-data-reader shape. The decision rule is the reconciliation, grounded in [8]'s two real cases (leadsignal false-positive, propsignal true-positive).

Save to: JARVIS/wiki/raw/agents/vision/2026-07-04-rls-execute-security-definer-linter.md — ready to /ingest after save.
