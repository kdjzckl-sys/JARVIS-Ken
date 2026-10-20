VERDICT: HOLD. 029 as written does not close anon on active_scoring_weights (it changes nothing there) and only half-closes signal_weight_defaults. Both stay pre-auth callable through a PUBLIC grant. A 2-line fix (below) turns this into SHIP.

agent: ultron | mode: audit | surface: propsignal (Supabase ctfyjzubcfxqomfndkhc) | date: 2026-10-20 | dispatched by ANVIL
scope: migration 029 vs the LIVE catalog (read-only SELECTs on pg_proc/pg_policies/pg_views/pg_attrdef/pg_constraint/pg_trigger/pg_default_acl) + repo grep | p0 0 / p1 1 / p2 0 / p3 1 | vision_topics 1

## Findings

### [P1-1] 029 revokes the wrong grantee. PUBLIC still holds EXECUTE on both functions
- **Where:** `Prop-Signal-AI/migrations/029_revoke_anon_scoring_weights.sql:49-53` (and the same miss at `020_learning_layer.sql:357-358`)
- **What (live aclexplode):** `active_scoring_weights(uuid)` = {PUBLIC, postgres, service_role}. There is NO direct anon or authenticated grant, so anon's EXECUTE comes only from PUBLIC (`=X/postgres`). `signal_weight_defaults()` = {PUBLIC, anon, authenticated, postgres, service_role}. 029 runs `REVOKE ... FROM anon` and `FROM authenticated` only. Postgres checks PUBLIC membership separately, so after 029 `has_function_privilege('anon', ...)` is still TRUE for both functions. I checked this live: the PUBLIC entry exists on both.
- **Why it happened:** 020 did revoke the direct anon/authenticated grants on active_scoring_weights, and those revokes worked. But CREATE FUNCTION's built-in PUBLIC grant was never revoked. Supabase's `pg_default_acl` for postgres in public adds anon, authenticated and service_role on top of that built-in PUBLIC grant. The fix must revoke both: the direct grants and PUBLIC. 018:255 learned half of this ("REVOKING FROM PUBLIC IS NOT ENOUGH"). 020 and 029 got the other half wrong. 029's "WHY IT CAME BACK" note (lines 34-41) gives the wrong cause. It did not come back. It was never closed.
- **Why it matters:** The open P1 stays open, now 54 days old. If 029 is applied as written, ANVIL's ticket closes on a no-op. Any request with the anon key (shipped in the web bundle) can still POST `/rest/v1/rpc/signal_weight_defaults` with no arguments and get the evidence-based priors. It can also POST `/rpc/active_scoring_weights` with any org UUID and get that org's learned weights and tier thresholds, cross-tenant.
- **Fix (replace lines 49-53):**
  ```sql
  REVOKE ALL ON FUNCTION public.active_scoring_weights(uuid) FROM PUBLIC, anon, authenticated;
  REVOKE ALL ON FUNCTION public.signal_weight_defaults()     FROM PUBLIC, anon, authenticated;
  ```
  Also rewrite the lines 34-41 comment to the real cause above. Post-apply gate, run live: `has_function_privilege` must be false for anon AND authenticated on both functions, and the sweep at the foot of 029 must return exactly one row: `domain_allowed_for_any_org`.
- **Effort:** XS

### [P3-1] domain_allowed_for_any_org is SECURITY DEFINER with no pinned search_path
- **Where:** live `pg_proc.proconfig` = null (013). Every other definer here pins `search_path=pg_catalog, public`.
- **What:** It is not exploitable today, because anon and authenticated have no CREATE on schema public (verified false). It is a hygiene gap on the one function that is anon-callable by design. Fix: `ALTER FUNCTION public.domain_allowed_for_any_org(text) SET search_path = pg_catalog, public;` (does not change the grants or login). **Effort:** XS

## Gate questions, answered against the live catalog

1. **Does the corrected 029 break anything?** No.
   - (a) App call sites: zero. The only hits outside migrations are docstrings (`connectors/nyc_hpd_charges.py:37`, `connectors/nj_sheriff_sale.py:39`) and `docs/`. No `.rpc(` call for either function in web/, api/ or agents/.
   - (b) DB callers: `compute_lead_score`, `learn_signal_weights`, **`draw_exploration_batch`** (the 029 header misses this third caller; it reads `signal_weight_defaults()->>'version'`), and `active_scoring_weights` itself (calls signal_weight_defaults). All four are prosecdef = true, owned by postgres, with search_path pinned. They run as the owner, and postgres keeps its explicit EXECUTE grant. No trigger function references either function.
   - (c) `domain_allowed_for_any_org` has DIRECT anon and authenticated grants and no PUBLIC entry. Neither the original nor the corrected 029 touches it, so login (`web/app/login/actions.ts:186`, `web/app/auth/callback/route.ts:66`) is unaffected.
2. **Anon EXECUTE sweep** (public schema, non-trigger): exactly 3 rows. They are the two targets plus `domain_allowed_for_any_org` (by design). **Nothing else is anon-callable.**
3. **RLS policies / views / matviews / column defaults / check constraints / triggers** that call either function: **zero**. Revoking FROM authenticated cannot break an invoker path, because no invoker path exists.

## Not checked
- The authenticated-role EXECUTE surface beyond these two functions (out of scope; member_role is already tracked P3).
- Exposed schemas other than public (graphql_public's default ACLs also grant anon).
- Whether 018-028 are fully applied live (the catalog shows the 020/021/025/026 functions present).
- A fresh project built from migrations will reproduce the hole at 020 until the corrected 029 runs.

## For Vision
- Postgres function privilege model: the PUBLIC pseudo-role vs direct role grants, acldefault, and how ALTER DEFAULT PRIVILEGES adds to the built-in PUBLIC EXECUTE grant. Why a REVOKE must name PUBLIC and every role.  [ultron propsignal 2026-10-20 P1]

## Next pass
Re-run this sweep live after Kenneth applies the corrected 029. Then sweep authenticated EXECUTE on public for definer functions that have no membership check.
