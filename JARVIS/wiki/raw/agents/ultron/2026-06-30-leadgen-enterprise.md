---
agent: ultron
mode: audit
surface: other
date: 2026-06-30
scope: SaaS Lead-Gen Enterprise (LeadSignal) pre-demo gate — RLS, export/list authz, service-role handling, secrets hygiene, dependency CVEs. Friday 2026-07-03 partner-pitch demo.
p0_count: 1
p1_count: 2
p2_count: 2
p3_count: 2
vision_topics: 2
top_finding: Supabase backend queries through the RLS-BYPASSING service-role client with zero in-code org filter — the entire RLS migration is inert and any org's leads exfiltrate cross-tenant the moment LEADS_BACKEND=supabase + a second org exist. Not active in the Friday local-seed demo.
---

# SaaS Lead-Gen Enterprise (LeadSignal): security audit — 2026-06-30

## Verdict: conditional-GO

**GO for the Friday partner demo — on the local-seed backend only** (`LEADS_BACKEND` unset/`local`, the shipped default). In that config the app serves one tenant of generated fake leads, the service-role/RLS path is never touched, and the open endpoints expose only synthetic data. That demo is safe to ship.

**The conditions (hard):**
1. **Verify the demo host actually runs `LEADS_BACKEND=local`** (or unset). If the pitch instance is pointed at a real Supabase project, this flips to **NO-GO** until P0-1 is fixed — the cloud path leaks across tenants.
2. **Do not represent the security model as "RLS-enforced" to the partner.** It is not, on the cloud path, as built (see P0-1). The honest line stays "key swap to go live" — but the key swap as-is also ships a cross-tenant data leak. P0-1 + P1-1 are mandatory before *any* multi-tenant / real-data / Supabase enablement.

Secrets hygiene is clean, the Next CVE bump is correctly landed, and the local demo is sound. The blocker is entirely the cloud seam Stark flagged as "safe once auth lands" — it is not safe; it bypasses the protection it claims to use.

## Scope

In scope: `supabase/migrations/0001_init.sql` (RLS), `app/api/leads/route.ts` + `app/api/leads/export/route.ts` + `app/api/enrich/route.ts` (authz/egress), `lib/leads/{store,supabaseStore,localStore}.ts` + `lib/supabase/server.ts` (service-role split), `lib/providers/*` + `lib/verify/*` (key handling), `.gitignore` + `.env.example` + git history (secrets), `package.json`/lockfile + `npm audit` (deps).

Not in scope / not verified: live Supabase project (none provisioned — RLS asserted from migration SQL, not from a running DB / `get_advisors`); auth flow (not built — P1); the seed generator's data realism; frontend XSS surface beyond the data path; `scripts/seed.ts` insert batching correctness.

Access used: local filesystem read, `git log`/`git ls-files`, `npm audit --omit=dev`, resolved-version check via node. No credentials, no live DB.

## Threat model

At demo stage, single founder, fake-data pitch instance, the realistic adversaries are:
- **A curious/competitor partner or anyone the demo URL leaks to** — if the demo is on a public URL, hits `GET /api/leads/export` and pulls all 50k rows. Today that's fake data (low impact), but it sets the exact pattern that becomes the breach below.
- **The future second tenant** (the moment this becomes the real multi-tenant product Kenneth is pitching) — logs in, and because every query runs as service-role with no org filter, reads/exports *every other client's* leads. For a lead-gen product the leads ARE the asset; cross-tenant read is the unrecoverable breach class.
- **Opportunistic bot** scanning a public deploy for open JSON endpoints — finds three unauthenticated routes.

Not in the model: nation-state, the seed data itself (synthetic).

## Findings

### P0 — fix before next deploy (here: before any cloud/multi-tenant enablement)

#### [P0-1] Supabase data path uses the RLS-bypassing service-role client with no in-code org filter — RLS is inert, cross-tenant exfiltration on enable
- **Where:** `lib/leads/supabaseStore.ts:50,73,80,99` (every method calls `serviceClient()`); `lib/supabase/server.ts:23-28` (only `serviceClient()` exists — the `serverClient()` the file's own doc comment promises at lines 3-4 is **never defined or exported**). Reached by `app/api/leads/route.ts`, `app/api/leads/export/route.ts`, and `app/api/enrich/route.ts` (when persisted).
- **What:** The service-role key bypasses Row Level Security by design. `query()`, `getById()`, `exportCsv()`, and `stats()` all run through it and **none of them apply an `org_id` filter** — `LeadQuery` carries no org at all. The carefully-correct RLS migration (every table `enable row level security`, `org_id = current_org_id()` on USING + WITH CHECK) therefore protects nothing on the application path: the app is the superuser. RLS would only stop a direct anon/PostgREST hit, not the app's own queries. The doc comments actively misstate this ("RLS by org_id is enforced in Postgres … this layer never widens scope", supabaseStore.ts:5-6) — it widens scope to **all orgs**.
- **Why it matters:** The instant `LEADS_BACKEND=supabase` and a second org's rows exist, any caller of `/api/leads` or `/api/leads/export` receives **every org's leads**, and `/api/enrich` reads/writes outside the caller's org. This is exactly the export-authz seam Stark asked to be certified, and it is not safe — it is not "TODO auth," it is wired to the wrong client. This is the breach Kenneth's whole pitch ("multi-tenant, RLS by org") would be selling against.
- **Not active Friday:** the shipped default is `LocalLeadStore` (single in-process tenant), so the demo is unaffected. This is a production/multi-tenant gate, ranked P0 for the severity of the defect class and because it is the central question of P0-8.
- **Fix (this is Stark's, non-trivial):**
  1. Implement the real `serverClient()` in `lib/supabase/server.ts`: anon key + the caller's session JWT (via `@supabase/ssr` `createServerClient` reading the auth cookie), so Postgres applies RLS as that user. Reserve `serviceClient()` for `scripts/seed.ts` and admin-only paths.
  2. Route `SupabaseLeadStore.query/getById/exportCsv/stats` through `serverClient()`, not `serviceClient()`. With a real session, `current_org_id()` resolves and RLS isolates automatically.
  3. Defense-in-depth belt: thread the caller's `org_id` into `LeadQuery` and add explicit `.eq("org_id", q.orgId)` on every builder, so a future service-role slip can't silently re-widen. (PropSignal lesson, ledger 2026-06-29: RLS primary + explicit `.eq(org_id)` belt.)
  4. Until 1-3 land, the migration's note "Ultron audits RLS/auth/export-authz before this goes live" is unsatisfied — keep `LEADS_BACKEND=local`.
- **Effort:** M (depends on P1 auth landing first — they're the same work item).

### P1 — fix this week (before cloud enablement)

#### [P1-1] No authentication on any route; no middleware; org identity never established
- **Where:** no `middleware.ts` (confirmed absent); `app/api/leads/route.ts`, `app/api/leads/export/route.ts`, `app/api/enrich/route.ts` have no auth check; spec lists auth as P1.
- **What:** All three API routes are fully public. There is no session, so there is no caller org to scope to — which is *why* P0-1's fix can't be "just add a filter" without auth first. The two are one work item: auth establishes the session → `serverClient()` carries it → RLS isolates.
- **Why it matters:** On a public demo URL, anyone can `GET /api/leads/export` and download the full (currently fake) 50k set. Acceptable for a fake-data localhost demo; unacceptable the moment real leads or real tenants exist.
- **Fix:** Supabase magic-link auth + first-login org bootstrap (the PropSignal pattern the spec already names), `middleware.ts` gating `/`, `/leads`, `/enrich`, `/api/*` to authenticated sessions, and an auth check at the top of each route handler. Ship this with P0-1.
- **Effort:** M.

#### [P1-2] `@supabase/auth-js` advisory GHSA-8r88-6cj9-9fh5 (insecure path routing) — becomes reachable the instant auth lands
- **Where:** `package.json:16` `@supabase/supabase-js@2.45.4` → bundles `@supabase/auth-js <=2.69.1` (vulnerable). Confirmed via `npm audit --omit=dev`.
- **What:** Auth-js mis-routes on malformed user input. Not reachable today (no auth flow exercised; the store uses `persistSession:false`), but P1-1 lights up the exact code path.
- **Why it matters:** Don't build the new auth flow on a known-vulnerable auth library.
- **Fix:** Bump `@supabase/supabase-js` to a release depending on `auth-js > 2.69.1` (current 2.x line) and re-run typecheck/build. Do **not** `npm audit fix --force` blindly (it jumps to 2.110.0 / outside the stated range and also tries to downgrade Next to 9 for the unrelated postcss item — see P3-2). Pin the new version explicitly. Verify before the cloud cutover, not before Friday.
- **Effort:** S.

### P2 — fix this month

#### [P2-1] PostgREST `.or()` filter injection on the search needle (supabase path)
- **Where:** `lib/leads/supabaseStore.ts:35-42`.
- **What:** The needle escapes `%` and `_` but not commas, dots, or parentheses. The value is interpolated raw into a PostgREST `.or("company.ilike.%${esc}%,dm_name.ilike.%${esc}%")` string. A comma in the needle (e.g. `acme,score.gte.0`) injects an additional OR condition into the filter grammar, letting a caller alter the query's logic (widen results, craft expensive scans).
- **Why it matters:** Once org-scoping (P0-1) is fixed it stays within the caller's org, so it's not a tenant-boundary cross — but it's a query-injection class bug and a DoS lever against the 50k table. Demo path is `LocalLeadStore` (plain JS `includes`, not affected).
- **Fix:** Strip/percent-handle PostgREST reserved chars (`, . ( ) :`) from the needle, or wrap each value in double quotes per PostgREST's reserved-character rule, or split into two `.ilike()` calls combined with an explicit `.or()` builder that quotes values. Clamp length is already in place (good).
- **Effort:** S.

#### [P2-2] Egress endpoints unauthenticated on a potentially public deploy
- **Where:** `app/api/leads/export/route.ts` (full filtered-set CSV stream), `app/api/leads/route.ts`.
- **What:** If the Friday demo is served from a public URL (Vercel preview, etc.) rather than localhost/screen-share, the export endpoint hands the entire seed to any visitor.
- **Why it matters:** Fake data → low impact now, but it's the same open door P1-1 closes. Flagging so the demo-host decision is deliberate.
- **Fix:** Demo from localhost / screen-share, OR put the public preview behind Vercel password protection / basic auth for the pitch. Real fix is P1-1.
- **Effort:** XS (host choice) / folded into P1-1.

### P3 — backlog

#### [P3-1] Security comments misstate the model (documentation hazard)
- **Where:** `lib/supabase/server.ts:3-4` (describes a `serverClient()` that doesn't exist); `lib/leads/supabaseStore.ts:5-6` ("RLS by org_id is enforced … never widens scope" — false on this path).
- **What:** Comments that assert a protection the code doesn't implement are how P0-1 ships unnoticed and how Kenneth flips the env switch believing it's safe. Fix the comments to match reality (or better, make the code match the comments per P0-1).
- **Effort:** XS.

#### [P3-2] `postcss <8.5.10` moderate advisory — dev/build tooling, not prod-reachable
- **Where:** `node_modules/next/node_modules/postcss` (Next's bundled build-time copy) + top-level devDep `postcss@8.4.49`.
- **What:** PostCSS XSS-via-CSS-stringify. Build-time only; not in the runtime bundle and not fed attacker-controlled CSS. The `npm audit fix --force` "fix" downgrades Next to 9.3.3 — do not run it.
- **Why P3 not ignored:** track it; bump when Next ships a patched bundled postcss. No demo action.
- **Effort:** XS (deferred).

## What's clean (verified, not assumed)

- **Service-role key never reaches the client.** `SUPABASE_SERVICE_ROLE_KEY` is read only in `lib/supabase/server.ts` and `scripts/seed.ts`, both behind `import "server-only"`; it is **not** a `NEXT_PUBLIC_*` var; no client component or bundle references it (grepped). The key-*handling* (scope #3) passes — the problem in P0-1 is *which* client is used, not key leakage.
- **Secrets hygiene clean.** Only `.env.example` is tracked (all values empty placeholders). `.gitignore` covers `.env`, `.env.local`, `.env*.local` and the generated seed. Single commit, no secret in history (`git ls-files`, `git log`). Provider/verify keys (`APOLLO_API_KEY`, `NEVERBOUNCE_API_KEY`, `TWILIO_*`) all server-only, constructor-gated, throw-when-absent → mock fallback. No hardcoded credentials.
- **Next CVE bump landed.** Lockfile + `node_modules` resolve `next@15.5.19` (not floating despite the `^`). The published CVE Stark patched is genuinely fixed.
- **RLS migration is internally correct** (it just isn't on the app path): every table `enable row level security`; `leads` has USING + WITH CHECK on `org_id = current_org_id()` for all of select/insert/update/delete; `lead_events` is correctly append-only (no update/delete policy); `current_org_id()` is `security definer` + `set search_path = public` (search-path pinned — good). The migration is the right artifact for the P0-1 fix to lean on.
- **Input boundary is solid** (`parseQuery`, store.ts:37-71): page/pageSize/score clamped, status/verified/sort allow-listed, search length-capped. Local path can't be injected. The one gap is the supabase `.or()` needle (P2-1).
- **Enrich route input** clamped (count ≤ 2000, titles ≤ 6, lengths capped).

## For Vision (knowledge-gap topics)

Two genuine mental-model gaps — both recurred from the PropSignal audits (ledger 2026-06-24/29: "RLS != authorization," service-role-vs-RLS-client). The pattern is repeating across builds, so it's a model gap, not a slip.

- Supabase service-role key vs. RLS-bound session client: when each is correct, why service-role on a user-facing read silently disables every RLS policy, and the `@supabase/ssr` `createServerClient` cookie-session pattern that keeps RLS live  [ultron other 2026-06-30 P0]
- PostgREST filter-string injection via `.or()`/`.filter()`: how unescaped reserved chars (comma, dot, parens) break the filter grammar, and the correct value-quoting / sanitization for `ilike` search needles  [ultron other 2026-06-30 P2]

## Next pass

- Re-audit the moment auth + the `serverClient()` rewrite (P0-1/P1-1) land — verify against a **live** Supabase project with two seeded orgs: run `get_advisors`, plus a cross-tenant read/export test (org A's session must never see org B's leads via `/api/leads`, `/api/leads/export`, `/api/enrich`). This is the test that actually certifies the seam; SQL inspection alone cannot.
- Credentials that would unlock more: a provisioned Supabase project ref + two test users in different orgs.
- Confirm the Friday demo host's real `LEADS_BACKEND` value before the pitch.
