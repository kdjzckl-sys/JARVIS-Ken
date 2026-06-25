---
agent: ultron
mode: audit
surface: propsignal
date: 2026-06-24
scope: Pre-apply gate on migration 017_revoke_internal_definer_rpc_execute.sql (branch fix/rpc-definer-lockdown @ 7631f09, unapplied, unpushed). Static review of the 3 REVOKEs, the 2 KEEP judgment calls (domain_allowed_for_any_org anon, member_role authenticated), over-revoke check, and 016/017 co-apply safety. Read-only — nothing modified, applied, or pushed.
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 1
vision_topics: 0
top_finding: GO — all 3 REVOKEs verified safe; member_role can additionally join the revoke list (P3 tightening, not a blocker).
---

# PropSignal migration 017: pre-apply security gate — 2026-06-24

## Scope

Static gate on `migrations/017_revoke_internal_definer_rpc_execute.sql` before Kenneth applies it to the live PropSignal client DB (project `ctfyjzubcfxqomfndkhc`). Verified against the full `migrations/` set (001–017) and the `web/` frontend. Read-only: I did not run the migration, query the live DB, or push anything.

**Verified, not taken on faith:**
- Grepped all 17 migrations for the 3 revoke targets + `member_role` in policy `USING`/`WITH CHECK` expressions → zero hits.
- Grepped `web/` for `.rpc()` calls and for each target by name → only 3 frontend RPCs exist (`domain_allowed_for_any_org` ×2, `promote_lead_to_crm` ×1); none of the 3 targets nor `member_role` is frontend-called.
- Enumerated every `GRANT EXECUTE` in the migration set (4 total) and read 008 (the prior lockdown) to establish the current grant baseline.
- Read 016 in full to confirm function-set disjointness with 017.

**Not checked (DB-state items — see Not checked):** live `pg_proc.proacl` grant state, live advisor re-scan, whether 008/010/013/015 actually applied clean on prod.

## Threat model

Realistic adversaries against a multi-tenant lead-gen SaaS with paying clients:
1. **A signed-in user of one client org poking PostgREST RPC** (`/rest/v1/rpc/<fn>`) to reach functions never meant for direct calls — fire `compute_lead_score` to grind partner-API/CPU, or call `log_audit` to forge/spam audit rows in their own org with a chosen actor-role string. This is the exact surface 017 closes.
2. **Anyone holding the anon key** (it ships in the client by design) probing `domain_allowed_for_any_org` pre-auth to enumerate which email domains map to a customer org — light competitive/recon leak, the 2a question.
3. **A future analyst-role user** abusing an over-broad `authenticated` grant — the reason "revoke what authenticated never legitimately calls" is the right default.

Not in scope: nation-state, the FastAPI authz layer, RLS correctness of the tables themselves (covered by the 2026-06-24 propsignal ledger entries).

## Findings

### P0 — none.
### P1 — none.
### P2 — none.

### P3 — backlog

#### [P3-1] `member_role(uuid)` can join the revoke list — ruling on 2b
- **Where:** `migrations/017...sql:129` (KEEP list) vs the actual grant/call graph.
- **What:** Stark KEPT `member_role` for `authenticated` "out of caution" but flagged uncertainty. The evidence resolves it: `member_role` is referenced exactly twice in the entire repo — its own definition (`001:129`) and one internal `PERFORM`-equivalent call inside `log_audit` (`003:220`, `member_role(p_org_id)` in the INSERT). **Zero** policy `USING`/`WITH CHECK` refs, **zero** frontend `.rpc()` calls. Critically, `log_audit` is itself SECURITY DEFINER and is only ever reached via trigger `PERFORM` — so its internal call to `member_role` executes under the function-owner context, which does **not** require the calling role to hold EXECUTE on `member_role`. Same asymmetry Stark correctly applied to the other three.
- **Why it matters:** Leaving `member_role` callable by `authenticated` over RPC is a low-severity self-info echo (it only returns the caller's own role), but it is dead grant surface the advisor will keep flagging (lint 0029). Tightening it is strictly safe.
- **Fix (optional, this pass or next):** add a fourth statement to 017:
  ```sql
  -- member_role: only called internally by log_audit (definer); no policy/frontend ref.
  REVOKE EXECUTE ON FUNCTION public.member_role(p_org_id uuid)
    FROM authenticated;
  ```
- **Caveat that makes this P3, not a required change:** 008 already did `REVOKE EXECUTE ON public.member_role(...) FROM anon, PUBLIC`, and **no** migration ever issues `GRANT EXECUTE ON member_role TO authenticated`. In Postgres the default EXECUTE grant goes to `PUBLIC`; once 008 revoked `PUBLIC`, `authenticated` likely holds **no** EXECUTE on `member_role` already (unless it was granted out-of-band in the dashboard). So adding the REVOKE is a belt-and-suspenders no-op in the expected state — harmless (REVOKE is idempotent), good hygiene, but not load-bearing. Hence backlog, not a gate condition. **Verify live `proacl` if you want certainty before adding it.**
- **Effort:** XS

## Ruling on the two judgment calls

### 2a — `domain_allowed_for_any_org(text)` keeps anon: **ACCEPT. Severity: P3 (low).**

The verdict is keep-anon, do not move it behind an Edge Function this pass.

Reasoning, weighed not waved through:
- The function returns a **single boolean** ("is this email's domain on *some* org's allowlist"). Per migration 013 it does not return allowlist contents, org names, or counts. The leak is: an unauthenticated probe can confirm/deny whether a given domain is a PropSignal customer's domain — one bit per guessed domain.
- That is genuine recon value to a competitor, but it is **low** value and **unavoidable at the boundary you've chosen**: an Edge Function gating the same check would be just as anon-callable (it has to be — it runs pre-auth) and would leak the identical boolean. Moving it does not remove the info-leak; it only changes where the boolean is computed and adds a deploy surface + cold-start to the login path.
- The DB membership-insert trigger (`enforce_membership_domain_allowlist`, search_path-pinned in 016) remains the **authoritative hard gate** — the RPC is an explicit pre-flight UX nicety, and both call sites (`login/actions.ts:188`, `auth/callback/route.ts:66`) soft-fail open on RPC error and trust the trigger. So the RPC is not a security control; it's a hint. Revoking anon breaks the hint without strengthening the gate.
- **If** the boolean-probe leak is ever judged unacceptable (e.g. enterprise client demands no customer-domain enumerability), the right move is **rate-limiting the anon RPC** (Supabase edge/PostgREST-level), not relocating it — that raises the cost of mass enumeration without touching the legitimate single-check-per-signup path. Note this as a future option, not a now-fix.

Bottom line: Stark's call is correct. Accept the low-severity leak; it is inherent to having any pre-auth domain check at all.

### 2b — `member_role(uuid)` could safely join the revoke list: **CONFIRMED.** See [P3-1].

`authenticated` never needs to call `member_role` directly: no policy expression references it, no frontend `.rpc()` calls it, and its sole internal caller (`log_audit`) is a definer function reached only via trigger `PERFORM` — which does not require the trigger-firing role to hold EXECUTE. Stark's "KEEP out of caution" is over-cautious. Adding the REVOKE is safe; omitting it is also safe (no exploit, just residual lint surface). Therefore not a gate blocker — backlog tightening.

## Over-revoke check: **CLEAN.**

- All three REVOKE statements are `FROM authenticated` **only**. There is **no** `REVOKE ... FROM public` anywhere in 017 — so `postgres`, `service_role`, and other non-`authenticated` roles are untouched. (`service_role` also bypasses EXECUTE checks for SECURITY DEFINER regardless.)
- None of the KEEP-list functions (`is_org_member`, `has_org_role`, `current_org_id`, `member_role`, `promote_lead_to_crm`, `domain_allowed_for_any_org`) appears in a REVOKE statement. The three revoked are exactly `compute_lead_score`, `log_audit`, `trg_recompute_score_stmt` — the trigger/internal-only set.
- The three targets are policy-clean and frontend-clean (grep-verified, zero hits in both surfaces). Revoking `authenticated` EXECUTE cannot lock any user out of their own rows because none of the three is referenced in an RLS `USING`/`WITH CHECK`, and triggers fire under the table owner regardless of caller grant.
- `compute_lead_score` is recreated with `CREATE OR REPLACE` in both 003 and 007 (grants preserved across replace); the only `DROP FUNCTION` near these is `010:64` dropping the *old* row-level `trg_recompute_score()` — a different function from the statement-level `trg_recompute_score_stmt()` that 017 revokes. No grant-reset interaction.

## Ordering / idempotency / 016 co-apply: **SAFE.**

- **Idempotent:** REVOKE on an absent grant is a no-op. Re-running 017 is harmless. Wrapped in a single `BEGIN/COMMIT` — atomic; if any statement errors (e.g. a function signature mismatch), the whole migration rolls back, leaving grants untouched. Good.
- **016 vs 017 are disjoint.** 016 touches only `enforce_membership_domain_allowlist()` and `domain_allowed_for_any_org(text)` (two `ALTER ... SET search_path` + two `COMMENT`, no grant changes). 017 touches only `compute_lead_score`, `log_audit`, `trg_recompute_score_stmt` (three REVOKEs). **No shared function, no ordering dependency.** Apply 016 then 017, or 017 then 016 — outcome identical. Co-applying both is safe.
- One operational note, not a code issue: 016 + 017 together do **not** fully clear the advisor. After both apply, advisor lint 0029 (authenticated-executable definer) will still legitimately list `is_org_member`, `has_org_role`, `current_org_id`, `promote_lead_to_crm`, and `member_role` (unless you add the [P3-1] revoke), and lint 0028 (anon) will still list `domain_allowed_for_any_org`. Those remaining hits are **by design** (policy paths + intentional pre-auth probe), not regressions. Expect them; don't chase them to zero.

## Not checked

- **Live grant state (`pg_proc.proacl`).** I verified the migration *files* never grant `compute_lead_score`/`log_audit`/`trg_recompute_score_stmt`/`member_role` to `authenticated`, and that 008 revoked `PUBLIC`. I did **not** query prod to confirm no out-of-band dashboard grant exists. If someone hand-granted any of these in the Supabase SQL editor, the REVOKE is exactly what cleans it up — so this doesn't change the GO, it only means I can't promise the REVOKEs are no-ops vs. actually-removing-a-grant. Either way, correct outcome.
- **Whether 008/010/013/015 actually applied clean on prod.** 017's safety assumes the prior lockdowns landed. The live advisor scan that triggered this work implies they did, but I read files, not the live catalog.
- **The FastAPI authz layer and table-level RLS.** Out of scope for this migration; tracked separately in the ledger (2026-06-24 propsignal entries on `dj_modify` and the rate limiter).

## For Vision (knowledge-gap topics)

None. The one tightening ([P3-1]) is a correct-but-conservative judgment call by Stark, not a missing mental model — the migration header shows the author already understands the definer/trigger-EXECUTE asymmetry and the policy-reference constraint precisely. No conceptual gap to route.

## Next pass

1. After apply, re-run `get_advisors(security)` on `ctfyjzubcfxqomfndkhc` and confirm the only remaining 0028/0029 hits are the intentional six listed above. If anything else appears, it was hand-granted in the dashboard — investigate.
2. Decide on [P3-1]: either add the `member_role` REVOKE to 017 now (XS, safe), or accept the residual lint. Quick `proacl` check on prod tells you whether it's a real removal or a no-op.
3. Separate surface worth a pass: the two discovery writes (`toggle`/`deleteSavedSearch`) that bypass the FastAPI authz gate and lean on RLS alone (ledger 2026-06-24 P2) — verify `rowsecurity=true` + `dj_modify` live, add the belt `.eq(org_id)`.
