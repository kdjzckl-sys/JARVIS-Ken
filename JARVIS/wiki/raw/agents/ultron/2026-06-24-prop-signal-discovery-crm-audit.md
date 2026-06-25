---
agent: ultron
mode: audit
surface: other
date: 2026-06-24
scope: PropSignal AI discovery + CRM surface from commit be4218b — /discovery/run, /discovery/saved-search, /leads/find, /leads/discover, /agents/search; the service_role contextvar fence; discovery_jobs RLS + the new web server actions; connector SSRF/abuse; LLM prompt-injection. Regression-checked JWKS/HS256 auth + RLS pass-through.
p0_count: 0
p1_count: 1
p2_count: 2
p3_count: 2
vision_topics: 0
top_finding: Hardcoded demo-user credential (demo@propsignal.ai / PropSignal!Demo2026) committed in scripts/seed_test_user.py — a known-password owner account in any DB this script has been run against.
---

# PropSignal AI discovery + CRM: security audit — 2026-06-24

## Scope

In: the four flagged surfaces of commit `be4218b` (Streamlit → Next.js + FastAPI discovery/CRM migration) plus the requested regression check. Files walked: `api/main.py`, `api/supabase_client.py`, `api/jwt_verifier.py`, `api/rate_limit.py`, `lead_finder.py`, `discovery_planner.py`, `connectors/{base,registry,_config,propertyradar,county_arcgis}.py`, `agent.py` (prompt fence), `migrations/006_discovery_jobs.sql`, `web/app/(app)/leads/{actions.ts,LeadFinder.tsx}`, `web/lib/{fastapi.ts,supabase/server.ts}`, `scripts/seed_test_user.py`.

Out / not verified (no live creds): live Supabase project RLS state (read migration SQL only — cannot confirm policies are *applied* on the running DB); the other 11 connectors beyond propertyradar + county_arcgis (spot-checked the two representative URL-construction patterns, did not read attom/batchdata/realie/datatree/probate/rentcast/usps_vacancy/zillow_check line-by-line); the CRM tables in migration 015 (out of the discovery scope); production CORS env values; `npm audit`/Dependabot (no GH alert pull this pass).

No credentials used. No secrets touched. No migrations applied. No code modified.

## Threat model

Realistic adversaries at PropSignal's stage (one paying RE firm, multi-tenant by org):

1. **A logged-in user of tenant A trying to reach tenant B's leads/jobs.** The highest-value attack here — discovery jobs encode a firm's sourcing strategy and the leads table is owner PII + distress signals. This is the org_id/RLS surface (Surfaces 1 + 2).
2. **A logged-in user abusing the discovery engine to burn the firm's partner-API budget / pivot the connector at an internal host** (Surface 3 — SSRF + cost-abuse). PropertyRadar/ATTOM are metered $; an unbounded or steerable loop is a billing and confused-deputy risk.
3. **A hostile data record** (a property whose owner field is `"...SYSTEM: ignore prior instructions"`) trying to hijack the LLM matcher to surface or fabricate rows (Surface 4). The data is third-party, not user-typed — but it is untrusted.
4. **Opportunistic credential reuse** — a known seed password in the repo against a DB that's been seeded.

Not in scope for this stage: nation-state, DDoS, side-channel.

## Findings

### P0 — fix before next deploy

None. The four flagged surfaces are built correctly. See verdicts below.

### P1 — fix this week

#### [P1-1] Hardcoded demo owner credential committed in seed script
- **Where:** `scripts/seed_test_user.py:37-38` — `EMAIL = "demo@propsignal.ai"`, `PASSWORD = "PropSignal!Demo2026"`. Used at line 57 to create/confirm a Supabase auth user via the GoTrue admin API and (per the docstring) wired to an **owner** membership on "Demo Firm".
- **What:** A known-password, email-confirmed, owner-role account exists in any Supabase project this script has been run against — including, plausibly, the project that will back the client deploy (the script reads the same `SUPABASE_KEY` from `.streamlit/secrets.toml` that the app uses). The password is in git history forever (`git log -p` will surface it regardless of a later edit).
- **Why it matters:** If the client's production project shares this Supabase instance, an attacker who reads the public repo (or git history) logs straight in as an owner — full read/write on that org's leads + discovery jobs, and owner-only access to trigger `/discovery/run`. Owner is exactly the role `_authorize_org_run` blesses. This is the single thing on this surface that converts "public repo" into "tenant compromise."
- **Fix:**
  1. Confirm whether this script was ever run against the project backing the client deploy. If yes: **delete the `demo@propsignal.ai` user from that project's Auth, today** (Kenneth's go-ahead required — I do not touch the live project).
  2. Stop hardcoding. Read from env with no default: `PASSWORD = os.environ["SEED_TEST_PASSWORD"]` and fail if unset. Same for `EMAIL`.
  3. Gate the script so it refuses to run against a non-dev project: require `ENVIRONMENT=development` (or a `SEED_ALLOW=1`) or abort.
  4. The password is burned in history — rotating the value in the file does not un-leak it; the account deletion in step 1 is the real remediation.
- **Effort:** S

### P2 — fix this month

#### [P2-1] RLS is the *sole* tenant boundary for `toggleSavedSearch` / `deleteSavedSearch`, unverified against the live DB
- **Where:** `web/app/(app)/leads/actions.ts:160-172`. Both actions do `supabase.from("discovery_jobs").update(...).eq("id", id)` / `.delete().eq("id", id)` — keyed on `id` only, **no `org_id` filter, no membership check in the action body.** Cross-tenant safety rests entirely on the `dj_modify` RLS policy.
- **What:** The migration (`006_discovery_jobs.sql:38-41`) *does* define `dj_modify FOR ALL ... USING (has_org_role(org_id,'owner','admin','analyst')) WITH CHECK (...)`, which is correct — a user passing another org's job `id` gets zero rows affected. **So the design is sound IF that policy is live on the production DB.** The risk is not the code; it's that I can only read the migration file, not confirm it's applied. If migration 006 was skipped, or RLS got toggled off on the table during a manual fix, this becomes silent cross-tenant edit/delete of any discovery job by guessable/enumerable UUID — and the audit trigger would even log it under the *victim's* org_id.
- **Why it matters:** Defense-in-depth principle: a user-facing destructive write should not depend on a single control I can't verify. One missing migration = cross-tenant job deletion.
- **Fix (two layers, pick at least the first):**
  1. **Verify RLS is live** before the client link goes out: run `select tablename, rowsecurity from pg_tables where tablename='discovery_jobs';` and `select polname, cmd from pg_policies where tablename='discovery_jobs';` against the production project. Confirm `rowsecurity=true` and both `dj_select`/`dj_modify` present. (Kenneth runs this against the live DB, or hands me read creds.)
  2. **Belt-and-suspenders in code:** resolve the caller's org first and add an explicit `.eq("org_id", callerOrgId)` to both queries, so the row scope is correct even if a policy regresses. This mirrors what `create_saved_search` already does server-side (stamps the server-authorized org_id). The two toggle/delete actions are the only discovery writes that *don't* go through the FastAPI `_authorize_org_run` gate — they're the asymmetry worth closing.
- **Effort:** S (code), XS (the SQL verify)

#### [P2-2] `/discovery/run` rate limit is burst-3 / 10-per-hour but the limiter is single-process in-memory
- **Where:** `api/rate_limit.py:93-121` (limits) + the module docstring's own "single-process caveat" (lines 25-32). `discovery_run` = capacity 3, refill 10/hr.
- **What:** The per-user token bucket is correct and well-reasoned (per-user not per-IP is the right call, line 10-15, and the cost mapping to PropertyRadar's 5 req/s / RentCast 50/min is documented). But it lives in process memory. The moment the deploy runs more than one uvicorn worker or scales horizontally, the effective limit becomes `limit × worker_count` and the partner-budget protection silently weakens. For a single paying client this is acceptable *if* the deploy is pinned to one worker.
- **Why it matters:** Not exploitable today at one worker; becomes a cost-abuse hole the day someone bumps `--workers` or autoscales, with no error to signal the regression.
- **Fix:** For ship, **pin the deploy to a single uvicorn worker** and note it in `DEPLOY.md` as a security constraint, not just a perf default. When the client needs >1 worker, swap the bucket store to Redis (the docstring already sketches this; keep the `rate_limit_for()` signature). Owner-only authz on `/discovery/run` (verified — see Surface 1) already caps the blast radius to privileged users, which is why this is P2 not P1.
- **Effort:** XS (pin workers) / M (Redis later)

### P3 — backlog

#### [P3-1] `/leads/find` connector failure leaks the raw partner exception to the client
- **Where:** `api/main.py:837-838` and `:1005-1006` — `raise HTTPException(status_code=502, detail=f"{partner['name']} discover() failed: {e}")`. The connector internals (`propertyradar.py:172`, `county_arcgis.py:239`) correctly truncate exceptions in *logs* to 200 chars to keep key/account context out of log aggregation — but the FastAPI 502 path puts the full `{e}` into the HTTP response detail, which `actions.ts:83` surfaces to the user.
- **What:** A partner-side error string could carry request URLs, account identifiers, or library internals into the browser. Low-value (the connector already strips secrets from its own logs and the API process holds no partner secret beyond the key) but it's an information-leak inconsistency with the logging discipline two layers down.
- **Fix:** Mirror the connector pattern — return a generic `f"{partner['name']} is temporarily unavailable."` to the client and log the full `{e}` server-side (truncated) instead of echoing it.
- **Effort:** XS

#### [P3-2] `/research/sources`, `/partners`, `/healthz` are unauthenticated
- **Where:** `api/main.py:696-702` (`healthz`), `:889-894` (`research_sources`), `:897-927` (`partners`).
- **What:** Intentional and documented as "public reference data, no tenant rows" — and that's accurate, none of the three return tenant data. `/partners` does reveal *which* partner API keys are configured on the deployment (`configured: true/false` per partner), and `/healthz` reveals the active LLM backend. Minor recon value (tells an attacker which paid sources are wired) but no data exposure.
- **Fix:** Optional. If you want to deny the recon, put `/partners` behind `require_user` (it's only consumed by the authed UI anyway). `/healthz` is fine to leave open for uptime checks but could drop the `llm_backend` field. Backlog.
- **Effort:** XS

## The four flagged surfaces — verdicts

**Surface 1 — service_role fence on `/discovery/run` + `/discovery/saved-search`: CLEAN.**
`org_id` is server-stamped, never trusted from the body. `_authorize_org_run` (`main.py:436-514`) derives the org from the caller's own RLS-resolved memberships; a supplied `org_id` is re-checked against the caller's privileged memberships (`:488-498`) so a JWT for org A cannot target org B (403). Only `owner`/`admin` pass (`:493`). The row written by `create_saved_search` uses `org_id` = the authorized value (`main.py:1124`), not the client payload. The contextvar fence (`supabase_client.py:240-258`) raises `ServiceRoleInUserScopeError` if any user-scoped handler accidentally constructs a service_role client, and the one legitimate privileged path opts in explicitly via `allow_in_user_scope=True` (`main.py:428`) *after* passing the authz gate. service_role is kept out of the request process's boot env (`main.py:73-101` allow-list) and read lazily only inside the privileged path (`supabase_client.py:197-208`). This is textbook.

**Surface 2 — RLS scoping of the new server actions: CLEAN (code) / VERIFY (live DB) — see P2-1.**
`dj_modify` (`006_discovery_jobs.sql:38-41`) scopes writes/reads to `has_org_role(org_id, ...)` with both `USING` and `WITH CHECK` — RLS genuinely enforces the boundary, not just the code's `.eq("id", id)`. The web server client (`supabase/server.ts`) is anon-key + cookie JWT with **no service_role**, so PostgREST runs as the authenticated role and RLS fires. The only gap is verification that the policy is applied on the running DB (P2-1) and the optional defense-in-depth `org_id` filter.

**Surface 3 — `/leads/find` SSRF + abuse: CLEAN.**
No user-controlled host reaches an outbound request. Every connector's target is a **hardcoded module constant** — `propertyradar.py:23` `BASE_URL`, `county_arcgis.py:53` `_COUNTIES[...]["url"]`. The user picks a `partner_key`, which selects from the fixed `PARTNERS` registry (`registry.py:135-139`; unknown key → 422 / `None`). User `criteria` is filtered through `adapt_discover_kwargs` (`registry.py:173-224`) to **only the params the connector's signature declares** — so an injected `url`/`host`/arbitrary key is dropped before it reaches `discover()`. The ArcGIS `where` clause escapes single quotes by doubling and caps length (`county_arcgis.py:197-204`), and `county` selects from the hardcoded `_COUNTIES` dict (unknown → `[]`). Input is length-bounded at the Pydantic layer (`query` max 2000, `limit` 1–50). Rate-limiting is genuinely applied (`leads_discover` bucket, `main.py:794`) — the one caveat is single-process (P2-2). Result counts are capped (`limit` clamp + `resultRecordCount`).

**Surface 4 — LLM prompt-injection on `/leads/discover`: CLEAN.**
The `owner_name` enforcer holds and is **double-pinned**: heuristic backend hardcodes `"Owner of record (verify)"` (`lead_finder.py:154`) and `_normalize_candidate` overwrites whatever the model returned with the same literal (`:343`) — the model cannot inject owner PII regardless of backend. Crucially, **no model output is trusted downstream into a sink**: `/leads/discover` candidates are display-only (never persisted — confirmed via `LeadFinder.tsx`, the "Pursue" path calls `/discovery/run` which **re-pulls from the connector** and ingests *real partner data*, not the LLM's generated rows). All UI rendering is JSX `{}` interpolation — React auto-escapes; zero `dangerouslySetInnerHTML` in the new surface (grep confirmed). For the *separate* `/agents/search` LLM path: matched IDs are validated against the caller's supplied, RLS-scoped ID set (`agent.py:478`), so the model can only echo IDs that already exist in-scope — it cannot conjure a cross-tenant row. Partner data flowing into the matcher prompt is sanitized at the ingest boundary (`connectors/base.py:28-42`, `__post_init__:108-112`) — control chars stripped, role headers + "ignore prior" tokens redacted, length clamped — and the prompt frames `<dataset>` as untrusted (`agent.py:337-338`).

## Regression check (prior-audit strengths)

- **JWKS auth + HS256 rejection: still strong.** `jwt_verifier.py:43` `ALLOWED_ALGS = ("RS256","ES256")`; `:171` rejects any other alg including HS256 (the docstring `:20-22` names the secret-confusion-with-anon-key forge it's defending). Local signature + iss + aud + exp + sub-is-UUID enforced (`:188-214`), then the `/auth/v1/user` revocation round-trip with identity-match (`main.py:286-294`) as belt-and-suspenders. Fails closed throughout (503/502 on verifier/upstream unreachable). Not weakened.
- **service_role contextvar fence: still strong.** See Surface 1.
- **RLS pass-through via `make_user_client`: still strong.** `supabase_client.py:214-237` — anon key + caller JWT, constructed per-request, explicitly not cached, with a doc warning against pooling. `require_user` even resolves the caller's org *under the caller's own JWT* (`main.py:301-314`) so a broken RLS policy fails loudly at auth time rather than leaking inside a handler. Not weakened.

## For Vision (knowledge-gap topics)

None. Every finding is a one-off operational slip (a committed seed credential, an unverified-but-correct policy, a worker-count caveat, an error-string echo) — not a missing mental model. Stark's secure-coding discipline on this surface is strong: the org-stamping, the contextvar fence, the dual owner_name pin, the signature-filtered kwargs, the alg allow-list are all evidence the underlying models are sound. Manufacturing a Vision topic here would be theater.

## Next pass

1. **Confirm RLS is live on the production project** (P2-1 step 1) — the one thing this file-only audit can't close. A read-only connection or the two `pg_policies`/`pg_tables` queries run by Kenneth settles it.
2. **The other 11 connectors + the CRM tables (migration 015).** I spot-checked propertyradar + county_arcgis as representative URL-construction patterns; a full pass over attom/realie/batchdata/datatree (the metered gold partners) and the CRM RLS would be the natural next scope.
3. **Dependency/CVE + secret-scanning sweep** (`/sweep`) on the repo — this audit was code-logic only; no Dependabot/secret-scanning/git-history-secret pull. Given P1-1 (a secret *was* committed), a git-history secret scan is warranted to confirm nothing worse is in history.
