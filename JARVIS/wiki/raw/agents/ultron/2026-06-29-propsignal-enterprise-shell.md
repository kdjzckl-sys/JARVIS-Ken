---
agent: ultron
mode: audit
surface: other
date: 2026-06-29
scope: PropSignal AI enterprise shell — branch feat/enterprise-shell (5 commits off 7367abd). Org bootstrap + invites (migration 018), Stripe billing (migration 019), webhook, service-role isolation, org switcher / X-Org-Id, plan + seat enforcement, dependency CVEs. NOT live-DB (no creds), NOT the unchanged engine internals.
p0_count: 0
p1_count: 1
p2_count: 2
p3_count: 5
vision_topics: 2
top_finding: New tables (invitations, org_billing, usage_events) ship correct-on-inspection RLS that has NEVER been live cross-tenant tested — run the RLS suite before Friday.
---

# PropSignal enterprise shell: security audit — 2026-06-29

## Scope

Audited the `feat/enterprise-shell` branch diff against `7367abd` (47 files, +9638/-699). Read every security-sensitive new surface: migrations 018/019, the Stripe webhook, the service-role client, all billing/members/api-keys/onboarding server actions, the invite token lib + route, `api/main.py` org-switcher diff, middleware (edge + plan gate), email integration, and the new env example. Ran `npm audit` (prod vs dev split). Confirmed no literal secrets in the diff.

**Not in scope / could not verify:** live DB state (no creds — RLS policies, GRANTs, and the migration-013 trigger are read from migration SQL, not confirmed applied/active on `ctfyjzubcfxqomfndkhc`); the live RLS test suite (`scripts/test_rls_cross_tenant.py`, `test_isolation.py`, `test_scoring.py`) needs live creds; runtime behavior of the FastAPI engine beyond the org-switcher diff.

**Headline: this is a genuinely well-built branch.** The SECURITY DEFINER RPCs are locked exactly to the migration-008/014/017 pattern, the webhook discipline is textbook, the service-role client is correctly quarantined, and the X-Org-Id path is membership-verified and fails closed. There are **zero P0/P1 confirmed vulnerabilities** in the code. The single P1 is a *verification gap*, not a defect. I made no code changes — there were no unambiguous P0/P1 fixes to apply (no theater), so the smoke gate's green state is unchanged.

## Threat model

Realistic adversaries for a paid B2B real-estate-lead SaaS at launch, single-instance:
1. **A paying free-tier customer trying to get paid features without paying** — a technically capable owner/admin with a valid JWT who can craft direct HTTP calls. Targets the paywall (scheduled discovery, API keys, seats). Most plausible attacker here.
2. **A curious/hostile customer probing tenant isolation** — tries `X-Org-Id`, cookie tampering, guessed org_ids, and forged invite tokens to read another org's leads/billing. The crown-jewel risk: cross-tenant data read = breach of paying-client data.
3. **An opportunistic internet attacker** — forges Stripe webhooks to flip an org to enterprise for free; floods auth endpoints; scans for the service-role key in the bundle.

## Findings

### P0 — fix before next deploy

None.

### P1 — fix this week (gate the Friday deploy)

#### [P1-1] New tables' RLS is correct-on-inspection but never live cross-tenant tested
- **Where:** `migrations/018_org_bootstrap_and_invites.sql` (`invitations`), `migrations/019_billing_stripe.sql` (`org_billing`, `stripe_webhook_events`, `usage_events` INSERT policy) — all UNAPPLIED.
- **What:** The branch introduces three RLS-governed tables plus a new INSERT policy. On inspection the policies are right: `invitations_select` exposes a row only to org owners/admins or the invitee by verified `auth.jwt()->>'email'`; `org_billing` is owner/admin-read, no client write; `stripe_webhook_events` has zero policies (service-role only); `usage_events` INSERT is `is_org_member(org_id)`. But correct-looking RLS that has never been executed against a live cross-tenant attempt is unproven RLS — the failure mode (a table that didn't get `ENABLE ROW LEVEL SECURITY`, a `has_org_role` signature mismatch, a policy that silently doesn't bind) is exactly the class that passes code review and leaks in production.
- **Why it matters:** Cross-tenant exposure of another paying client's `invitations` (emails + roles) or `org_billing` (subscription/customer ids) is the unrecoverable breach class for a B2B product. This is the crown-jewel boundary and it is currently unverified for the new tables.
- **Fix:** Apply migrations 018+019 to a branch/staging project, then run `scripts/test_rls_cross_tenant.py` + `test_isolation.py` against it with two real orgs, AND add cases for the three new tables specifically (org A cannot SELECT org B's invitations/org_billing; a non-member cannot INSERT usage_events for another org; anon/authenticated get nothing on stripe_webhook_events). Also run Supabase advisors (`get_advisors` security lint) post-apply to catch any table that didn't enable RLS. Gate Friday on green.
- **Effort:** M (needs a live project + two test orgs).

### P2 — fix this month

#### [P2-1] Plan entitlement (scheduled discovery) is enforced only in the Next.js layer, not at the FastAPI engine
- **Where:** `web/app/(app)/leads/actions.ts:168` (the only `scheduledDiscovery` gate) vs `api/main.py:1128` `POST /discovery/saved-search` (enforces `_authorize_org_run` = owner/admin authz, but **not** plan entitlement).
- **What:** The paywall for scheduled/saved searches lives in the Next server action. The actual privileged engine endpoint that creates the recurring `discovery_jobs` row only checks *authorization* (owner/admin of the org), never *entitlement* (is the org on a plan that includes `scheduledDiscovery`). A free-plan owner/admin who can reach the FastAPI service directly with their valid JWT can `POST /discovery/saved-search` and create a scheduled job — bypassing both the edge gate and the server-action gate. CORS is fail-closed for browsers but CORS does not stop a non-browser request (curl/script) carrying a bearer token.
- **Why it matters:** Revenue integrity + cost. Scheduled discovery is a paid feature and also consumes partner-API budget (real $). A capable free user gets the most expensive feature for free. Severity hinges on deploy topology — **this is P1 if uvicorn `:8000` is reachable from the internet**; P2/P3 if FastAPI is only reachable from the Next server on a private network.
- **Fix:** Enforce entitlement server-side at the engine. The engine already resolves the org and (per `api/main.py:186`) has service-role DB access — read `organizations.plan` inside `/discovery/saved-search` (and any other premium engine path) and reject with 402/403 when the plan lacks the feature. Belt-and-suspenders on top of the Next gate. This touches the core engine, so it's a Stark fix, not an unambiguous one I should make blind.
- **Effort:** S–M. **Judgment call for Kenneth: confirm whether `:8000` is internet-exposed in the Friday deploy.**

#### [P2-2] Next.js 14.2.35 carries runtime advisories (request smuggling in rewrites, RSC deserialization DoS)
- **Where:** `web/package.json` → `next@14.2.35` (production dependency).
- **What:** `npm audit --omit=dev` flags Next.js itself: HTTP request smuggling in rewrites (GHSA-ggv3-7p47-pfv8), HTTP request deserialization DoS via insecure RSC (GHSA-h25m-26qc-wcjf), and Image Optimizer DoS via `remotePatterns` (GHSA-9g9p-9gw9-jx7f). The Image Optimizer one is **not reachable** (no `next/image` `remotePatterns` usage in source — only a build artifact matched). The other two are config-dependent (rewrites; RSC handling) and are DoS, not data disclosure.
- **Why it matters:** Real runtime exposure on a self-hosted Next app, but DoS-class against an app with no production traffic yet. `npm audit fix --force` wants `next@16` (breaking) — do **not** do that two days before deploy.
- **Fix:** Bump to the latest patched `14.2.x` (Vercel backports security fixes within the 14.2 line) and re-run the gate. Verify the smoke gate stays green. Don't jump majors before Friday.
- **Effort:** S (but test the build). **Judgment call for Kenneth: bump now vs. immediately post-deploy.**

### P3 — backlog

#### [P3-1] `token_hash` is the credential passed to `accept_invitation` AND is exposed to the invitee via RLS SELECT
- **Where:** `migrations/018...sql:77-81` (`invitations_select` exposes the full row incl `token_hash` to the invitee by email), `web/app/onboarding/actions.ts:54` (passes `tokenHash` from the readable row straight into the RPC), `accept_invitation(p_token_hash)`.
- **What:** The point of hashing the token at rest is that a DB-read leak doesn't yield a usable credential. But the RPC accepts the *hash* directly (it doesn't re-hash a raw token), and the invitee can SELECT their own row including that hash. So for the in-app path the "secret" is readable by the same party and is sufficient to accept. **Not currently exploitable** — acceptance is hard-bound to `auth.jwt()->>'email' = invite email`, so a leaked/observed hash can't move a membership onto another account. It's a defense-in-depth weakening: if `invitations_select` is ever widened, or token_hash leaks via logs/another join, the hash becomes a directly-replayable credential (bounded only by email match).
- **Fix:** Either exclude `token_hash` from the invitee-visible SELECT (the email-link path doesn't need it; onboarding-list accept can key off invite `id` since RLS already scopes visibility), or have `accept_invitation` take the *raw* token and hash it inside the RPC, and never SELECT `token_hash` to clients. Effort: S.

#### [P3-2] Seat enforcement is invite-time only — no re-check at accept; plan-downgrade strands over-cap invites; TOCTOU race
- **Where:** `web/app/(app)/settings/members/actions.ts:69-88` (the only seat check), `accept_invitation` (no seat check).
- **What:** Seats are counted (members + pending invites) at invite creation. Acceptance does not re-check. So (a) if an org downgrades plan (webhook lowers `seat_limit`) while invites are outstanding, those invites still accept past the new cap; (b) two concurrent `inviteMember` calls can both pass the count-then-insert and exceed the cap (TOCTOU). Low impact at founder scale.
- **Fix:** Re-check seat cap inside `accept_invitation` against the org's current plan, and/or enforce a hard cap with a DB-level count check in the RPC. Effort: S.

#### [P3-3] `/invite/<token>` performs a state change on a GET (CSRF-on-GET)
- **Where:** `web/app/invite/[token]/route.ts:42` — `GET` calls `accept_invitation` and sets the active-org cookie.
- **What:** A GET mutates state. An attacker who knows a victim's email and can create an invite to *their own* org for that email could trick the logged-in victim into loading the link (`<img src>`, prefetch) and silently joining the attacker's workspace (active-org cookie repointed). The email-match binding limits blast radius (victim joins attacker's org; victim's own data is untouched; attacker gains nothing in the victim's org). Roughly the intended click-to-accept UX, just without a confirm.
- **Fix:** Land the invitee on a confirmation screen (the onboarding "you've been invited — Accept" POST already exists) rather than auto-accepting on GET. Effort: S.

#### [P3-4] Domain-allowlist × invite creates dead invites (UX, not security)
- **Where:** migration-013 trigger fires inside `accept_invitation`'s membership INSERT; `inviteMember` does no allowlist check at creation.
- **What:** An owner/admin of an allowlisted org can create an invite for an off-allowlist email; the invite saves fine but every accept attempt fails closed at the trigger. Correct security behavior (fail-closed), confusing UX. Validate the email domain against the org allowlist at invite-creation time and reject early.

#### [P3-5] Dev-tree CVEs incl. the reported "critical" are not production-reachable
- **Where:** `npm audit` full tree = 10 vulns (1 critical, 5 high, 4 moderate); `--omit=dev` = 2 (the Next.js items in P2-2).
- **What:** Triage of surface-10's "1 critical": it's **`vitest`** (via `@vitest/mocker`), and the noisy highs are `glob` CLI command-injection, `esbuild` dev-server request, `vite` path traversal, `eslint-config-next`. **All dev/test tooling — none ships in the production bundle or is reachable by an attacker against the deployed app.** The "critical" headline is a dev-tree false-alarm for deployed risk. Keep them off the gate's failure path; bump opportunistically. The only prod-relevant dependency finding is P2-2.

## Surface-by-surface verdict (Stark's flagged 10)

1. **018 RPCs** — PASS. `SECURITY DEFINER` + `SET search_path = pg_catalog, public`, `REVOKE...FROM PUBLIC` + `GRANT EXECUTE...TO authenticated`, anon excluded. `bootstrap_personal_org` self-bounds to one org (zero-membership guard). `accept_invitation` binds to `auth.uid()` + verified-email match. Both fire the migration-013 trigger. Correct.
2. **`invitations` RLS** — PASS on inspection (verify live, P1-1). One-pending-per-(org,email) partial unique index present; token_hash unique index present. token_hash exposure is P3-1.
3. **Invite token handling** — PASS. 32-byte `randomBytes` → base64url, SHA-256 hex at rest, raw only in the link, never logged/persisted. Design note P3-1.
4. **X-Org-Id / ?org_id= trust** — PASS. `require_user` binds a requested org only after confirming it's in the RLS-scoped `memberships_map`; non-member → 403 fail-closed (no silent fallback). `/discovery/run` + saved-search default to the verified caller org.
5. **Stripe webhook + service-role isolation** — PASS. Signature verified over raw body before any work; fail-closed 400. Idempotency claims `event.id` first, 23505→skip, rollback-on-error for retry. `getServiceClient` is `server-only`, webhook-only, returns null (degrades, never falls back to anon), documented do-not-import. Not reachable from any user path.
6. **Checkout/portal authz** — PASS. `requireOwner` re-checked server-side before any Stripe call; customer reuse via stored id; `org_id` metadata is set by our own authed checkout action and arrives Stripe-signed, so trust is sound.
7. **Plan/seat enforcement** — PARTIAL. Seats authoritative at invite (P3-2 edges). Plan entitlement has the FastAPI bypass (P2-1).
8. **Domain-allowlist × invite/accept** — PASS (fail-closed at the trigger). UX wart P3-4.
9. **Live RLS suite** — NOT RUN (no live creds). This is P1-1 — must run before deploy.
10. **Dev-dependency CVEs** — TRIAGED. 1 prod-relevant (P2-2); the "critical" + most highs are dev-only (P3-5).

## Not checked

- Live DB: whether 018/019 are applied, whether RLS is actually enabled on every table, GRANT/proacl state, the migration-013 trigger being active. All read from SQL only.
- The live RLS / isolation / scoring suites (no creds) — P1-1.
- FastAPI deploy topology (is `:8000` internet-exposed?) — determines whether P2-1 is P1.
- Engine internals beyond the org-switcher diff; the CRM email send recipient path (read enough to confirm plain-text-only + RLS-scoped record, no header-injection surface).

## For Vision (knowledge-gap topics)

- Defense-in-depth for capability tokens: when a hashed-at-rest secret is also the value passed to the verifier and is readable by the holder via RLS — when does hashing actually buy you anything, and the raw-token-in / hash-stored / never-select-the-hash pattern.  [ultron other 2026-06-29 P3]
- Entitlement vs authorization as distinct server-side gates in a two-service (Next BFF + Python engine) architecture — why the paywall must be re-enforced at the privileged engine and not only the BFF, and how CORS is not an authz boundary for non-browser callers.  [ultron other 2026-06-29 P2]

## Next pass

1. After Kenneth applies 018/019 to staging: run the RLS suite + the three new-table cases + `get_advisors` (closes P1-1) — I can drive this once creds exist.
2. Decide P2-1 by confirming FastAPI topology; if `:8000` is public, add the Python-side plan gate and re-audit.
3. Post-deploy: bump `next` within 14.2.x (P2-2), then a quick re-run of the dependency sweep.

---

## VERDICT

**Conditional GO for Friday.** The code is clean — zero P0/P1 *defects*. The deploy is gated on **one** thing: running the live RLS suite against applied migrations 018/019 with two real orgs (P1-1). If that passes, ship. The single biggest residual risk is **unverified RLS on the three new tables** — correct on paper, unproven live, and cross-tenant exposure of `invitations`/`org_billing` is the one breach class that's unrecoverable for a paid B2B product. Everything else (FastAPI plan bypass, Next CVEs) is post-deploy-tolerable.

## FOR KENNETH

1. **Before you flip the switch Friday: apply 018+019 to staging and run `scripts/test_rls_cross_tenant.py` + `test_isolation.py` (add the 3 new tables) + Supabase security advisors. Green = go.** This is the only hard gate. (P1-1)
2. **Decide: is uvicorn `:8000` reachable from the internet in your deploy?** If yes, a free-plan owner can curl `/discovery/saved-search` and get scheduled discovery for free — have Stark add a plan check in the engine before launch. If `:8000` is private-only behind the Next server, this drops to backlog. (P2-1)
3. **Don't run `npm audit fix --force`** — it pulls Next 16 (breaking). Bump within `14.2.x` instead, post-deploy is fine. The "1 critical" in the audit is dev-only `vitest`, not a deployed risk — ignore the headline. (P2-2, P3-5)
