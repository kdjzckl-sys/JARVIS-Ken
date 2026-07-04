# Goal: SaaS Lead-Gen Enterprise â€” pitch-ready demo for Kenneth's partner by Fri 2026-07-03
owner: stark
verify: ultron
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/leadgen-enterprise-smoke.ps1` exits 0
require_checklist: true
status: done
completed: 2026-07-04
review: once

Repo: `C:\Users\lionelke\Downloads\saas-lead-gen-enterprise` (NEW standalone SaaS app,
sibling to Prop-Signal-AI â€” NOT inside the JARVIS repo). Stack mirrors jarvis-ui + PropSignal:
Next.js 15 App Router + React 19 + Tailwind 3.4 + TS 5.6 on the front; Supabase Postgres
(Auth + RLS) on the back. Run model: **reviewed Stark+Ultron build sprint, NOT an overnight
loop** â€” auth/RLS/secrets are security-sensitive; Ultron gates them before "done".

## What this is
The enterprise version of JARVIS's Auctus lead-gen platform. The existing one is flat-file
(`deals.json`), small-volume, hand-verified. This one is **database-backed and built to do
50,000+ verified leads/month**. Every lead carries the four fields Kenneth named: **key
decision-maker, company, phone, email** â€” each with a verification flag. Kenneth's call
(2026-06-30): **pitch-ready demo** (real DB seeded with 50k+ realistic verified leads, full
enterprise UI, provider+verification architecture stubbed behind keys â€” looks fully live to
his partner, honest about the key swap to go production). Provider connector = **provider-
agnostic, defaulting to the Apollo.io API shape**; real key plugs in later.

## Design discipline
UI must NOT read as AI slop. Build follows the Anthropic `frontend-design` skill
(`C:\Users\lionelke\.claude\plugins\marketplaces\claude-plugins-official\plugins\frontend-design\skills\frontend-design\SKILL.md`,
now enabled). Kenneth's content defaults apply: premium / cinematic / minimal, dark theme,
ultra-concise finance-native copy.

## Schema model (re-modeled from jarvis-ui `config/pipelines.ts` `Deal`/`DealChannels`)
company=`title`, decision-maker name+title=`subtitle`, phone/email/linkedin=`channels`,
`phone_verified` is the proven quality gate. Enterprise tables: `orgs`, `profiles`, `leads`
(the four fields + verification + confidence + industry/location/score/status/source/provider),
`lead_events` (append-only audit, mirrors `log.csv`), `enrichment_jobs`. RLS on every table by
`org_id`. Two-store discipline kept: live row state + append-only event log.

## P0 â€” must be gate-green by Friday (these are the gate)
<!-- PROGRESS 2026-06-30 (Stark): ALL P0 done + 2 bonus P1. Smoke gate = GO (tsc/lint/build green,
app boots, /api/leads totalAll=52000, pagination 50/pg, search 1856, verified filter 34146, CSV
export 34147 lines, / and /leads render 200). 52k leads seeded ~65.8% verified in ~1.4s. Committed
locally, NOT pushed. Design: ink #0A0E14 / amber #F2B441 / mint #5EEAD4 (verified-only), Space
Grotesk+Inter+JetBrains Mono, signature = "verification ledger gauge" filling toward 50k. 44 files.
Bumped Next 15.1.6->15.5.19 (CVE). Two bugs fixed: Number(null)===0 score filter wiped all leads;
PS5.1 BOM/em-dash/`$home` gate breakage. P0-8 Ultron audit DISPATCHED 2026-06-30 (brief ->
wiki/raw/agents/ultron/2026-06-30-leadgen-enterprise.md). -->
- [x] **P0-1 Smoke gate** `bin/loops/gates/leadgen-enterprise-smoke.ps1` â€” GO.
- [x] **P0-2 Scaffold** standalone Next.js 15 + React 19 + Tailwind + TS app, running, `git init`.
- [x] **P0-3 Supabase schema + RLS** `supabase/migrations/0001_init.sql` â€” 5 tables + RLS + pg_trgm GIN indexes.
- [x] **P0-4 Seed 52,000 realistic verified leads** (~65.8% verified) â€” `scripts/seed.ts`, regenerates if missing.
- [x] **P0-5 Provider-agnostic connector** `lib/providers/{types,apollo,mock,index}` + `lib/verify/{email,phone}` stubs.
- [x] **P0-6 Dashboard** â€” verification-ledger gauge (verified-this-month vs 50k quota) + trend + recent jobs.
- [x] **P0-7 Leads table** â€” server-paginated 50k table, all columns, search/filter/sort + bulk select + CSV export.
- [x] **P0-8 Ultron audit** â€” DONE 2026-06-30, verdict **conditional-GO**. Brief: `JARVIS/wiki/raw/agents/ultron/2026-06-30-leadgen-enterprise.md`. 1 P0 / 2 P1 / 2 P2. **Friday demo on `LEADS_BACKEND=local` = GO (safe).** Secrets clean, Next CVE bump confirmed, service-role key server-only. The condition: do NOT point the demo at a real Supabase project, and do NOT pitch it as "RLS-enforced" â€” see PROD GATE below.

## PROD GATE â€” mandatory before ANY Supabase/multi-tenant/real-data cutover (the "key swap")
<!-- These are NOT Friday-demo blockers (local backend never runs this path). They ARE blockers the moment LEADS_BACKEND=supabase.
PROGRESS 2026-07-01 (Stark): PG-1..PG-4 DONE on branch `prod-gate` (commit 91cd3c8, app repo, NOT pushed).
tsc + lint + smoke gate = GO on local backend (52k, pagination/search/filter/sort/CSV all pass). Cloud-mode boot
(LEADS_BACKEND=supabase, no live project) verified fail-closed: /api/leads + /api/leads/export -> 401, / + /leads ->
307 /login, /login -> 200, /auth/callback (no code) -> error redirect. supabase-js pinned 2.58.0 (auth-js 2.72.0,
GHSA cleared). PG-5 is NOT Stark's to close â€” needs the provisioned project + Ultron re-audit against 2 live orgs. -->
- [x] **PG-1 Real RLS-enforced client** â€” `serverClient()` implemented in `lib/supabase/server.ts` (anon key + caller session via `@supabase/ssr createServerClient`, cookie-based, async/request-scoped). All `SupabaseLeadStore` reads (`query`/`getById`/`exportCsv`/`stats`) route through it; `serviceClient()` now bypass-RLS seed/admin-only (not imported into `supabaseStore.ts`). Session-derived `org_id` belt `.eq("org_id")` added everywhere. Misleading "RLS-enforced" comments corrected.
- [x] **PG-2 Auth + middleware + org bootstrap** â€” magic-link `/login` + `LoginForm`, `/auth/callback` PKCE exchange, `/auth/signout`, root `middleware.ts` (pages redirect / `/api/*` 401), route-level `requireApiAuth` guards on all 3 routes, sessionâ†’org helper `lib/auth/session.ts`. First-login org provisioning via **SECURITY DEFINER `bootstrap_org()` RPC** (`supabase/migrations/0002_auth_bootstrap.sql`) â€” no service-role key in the request path. Auth required ONLY when `LEADS_BACKEND=supabase`; local demo stays open (gate GO).
- [x] **PG-3 `@supabase/auth-js` GHSA-8r88-6cj9-9fh5** â€” pinned `@supabase/supabase-js@2.58.0` (pulls auth-js 2.72.0). `npm audit` now: advisory cleared; only the deferred build-time postcss moderate remains (do NOT force-fix â€” downgrades Next to 9).
- [x] **PG-4 PostgREST `.or()` filter injection** â€” `sanitizeNeedle()` in `supabaseStore.ts` strips filter-grammar chars (`, . ( ) : *` + `" \`) and escapes LIKE wildcards; needle can no longer inject OR conditions.
- [x] **PG-5 Re-audit â€” GO 2026-07-01.** Ultron certified tenant isolation LIVE (impersonated authenticated role, not postgres): User A sees only Northwind's 50,000 / User B only Meridian's 2,000 / anon blind; cross-org insert + retag-move + update/delete all blocked (RLS WITH CHECK, 42501); forged `org_id` JWT claim leaks 0 (org derives from `profiles` keyed to `auth.uid()`, and `profiles` has no INSERT policy). 3 WARN lints justified benign â€” notably the `revoke EXECUTE on current_org_id()` "fix" was live-tested and BREAKS RLS (policies eval as querying role), so deliberately NOT applied. Prior P0-1/P2-1/P1-2 fixes re-verified. 0 P0 / 0 P1. Brief: `wiki/raw/agents/ultron/2026-07-01-leadgen-enterprise-pg5.md`. Non-blocking follow-ups: (1) confirm service-role key custody in the real deploy env; (2) one browser magic-link login smoke test to certify auth UX end-to-end.
      <!-- Project PROVISIONED: `leadgen-enterprise` ref `ixjjtdpfktrqjckmyptw` (us-east-1, $0/mo, org dcfxkaazlulrghujfxla). Migrations 0001+0002 applied. Seeded 2 tenants: Northwind Capital Partners `0d2be44f-b8b7-4a6a-bc89-e493b2204bea` (50,000 leads, 66.1% phone-verified) + Meridian Growth Advisors `80002044-50b2-4337-99cc-ef692faccb58` (2,000). `get_advisors` security = NO errors (RLS on everywhere), 3 WARN lints (pg_trgm in public; current_org_id/bootstrap_org SECURITY DEFINER execute grants) handed to Ultron to adjudicate. Ultron dispatched for live cross-tenant isolation test â†’ brief `wiki/raw/agents/ultron/2026-07-01-leadgen-enterprise-pg5.md`.
  Env for cloud demo: URL `https://ixjjtdpfktrqjckmyptw.supabase.co`, anon key `eyJhbGci...SQao` (legacy anon, public by design) or publishable `sb_publishable_J7UI8aWif5nu7wUWU3VBoA_Xw_rO7P6`; set `NEXT_PUBLIC_SUPABASE_URL` + `NEXT_PUBLIC_SUPABASE_ANON_KEY` + `LEADS_BACKEND=supabase` and REBUILD (anon key inlined at build). NOTE: cloud requires login (magic-link); a fresh signup bootstraps an EMPTY new org â€” to demo Northwind's 50k on cloud, repoint Kenneth's profile.org_id to the Northwind id after his first sign-in. Local backend stays the friction-free demo surface. -->

## P2 â€” Native sourcing engine (replaces Apollo-default; Kenneth 2026-07-03)
Kenneth's call: the Rev Engine loop must be **self-sourcing â€” no Apollo, no paid data broker**,
and persist to Supabase. Chosen model = **self-owned engine**: no paid brokers, but the engine
may hit FREE public endpoints it fully controls (web search, company sites, MX/SMTP email verify,
public registries). Honest physics kept on record: sourcing + email verify are fully self-ownable
and free; **phone `verified` degrades to format/heuristic** without a paid lookup â€” the provider
seam is KEPT so a single paid key can later upgrade phone-verification only, without touching the loop.
Owner stark, gate ultron (SSRF on outbound fetch of untrusted URLs is a real surface â€” hard gate).
<!-- PROGRESS 2026-07-03 (Stark build, agent watchdog-stalled at the finalize step AFTER writing+committing;
JARVIS verified on disk + ran the authoritative gate). Branch `native-sourcing-engine` (commit 84934cf).
Smoke gate = GO (tsc/lint/build/boot all green; warnings benign: next-lint deprecation + supabase realtime
Edge-Runtime import-trace, both pre-existing). Files: lib/providers/{native,discovery,extract}.ts,
lib/net/{safeFetch,politeness}.ts, real lib/verify/{email,phone}.ts, lib/providers/index.ts (default mock->native).
Discovery legs proven working: OSM/Overpass (real leads for location-mapped categories) + Mojeek SERP fallback;
0-result cases = honest free-sourcing physics for B2B-abstract categories, upgradable via the paid seam.
P2-1..P2-4 verified by JARVIS; P2-5 left for Ultron (the gate decides). -->
- [x] **P2-1 NativeProvider** `lib/providers/native.ts` implementing `LeadProvider` â€” free public discovery
      (search â†’ company sites â†’ public registries), dedupe, no key required. Registry default flips `mock`â†’`native`.
- [x] **P2-2 Real email verify** `lib/verify/email.ts` â€” MX lookup + SMTP RCPT probe + disposable/catch-all detection (free).
- [x] **P2-3 Honest phone validate** `lib/verify/phone.ts` â€” libphonenumber format + region + DNC-shape; `verified` only on strong signal, documented downgrade.
- [x] **P2-4 Enrich loop persists to Supabase** â€” `/api/enrich` writes new `leads` + append-only `lead_events`, org-scoped via serverClient/RLS (not preview-only).
- [x] **P2-5 Ultron gate â€” GO 2026-07-03.** 0 P0 / 0 P1. Ultron tried to break the SSRF client and couldn't: zero bypass path (grep-proved every untrusted-URL fetch routes through `safeFetch`/guarded SMTP; only raw server `fetch` is Apollo's fixed key-gated endpoint), DNS-rebinding TOCTOU genuinely closed (pinningLookup pins to the validated IP), IP-literal encodings canonicalized, redirect-to-private re-validated per hop, budget enforced. RLS on the new writes textbook (serverClient, session-derived org_id, WITH CHECK on all 3 tables; the `sb as unknown` cast can't touch RLS). Auth fails closed on cloud path; secrets clean. Brief: `wiki/raw/agents/ultron/2026-07-03-revengine-native-sourcing.md`. Vision topic emitted (IPv6 transition-mechanism SSRF bypasses).
      <!-- FOLLOW-UPS LANDED 2026-07-03 (JARVIS, not deferred): P2-1 (IPv6 6to4 2002::/16 + fec0::/10 site-local now decoded+blocked in isPrivateIpv6) + P3-1 (port allowlist 80/443/8080/8443 in assertSafeUrl) applied to lib/net/safeFetch.ts per Ultron's exact patch. Verified: tsc clean + new scripts/ssrf-check.ts asserts all 16 vectors (6to4 loopback+metadata block, public 6to4 allowed, port :6379/:9200 block, regression set) â€” run `node --conditions=react-server --import tsx scripts/ssrf-check.ts`. Smoke gate re-run green after the edit. Remaining Ultron backlog (non-blocking, pre-cloud): P3-2 thread FetchBudget into SMTP probe IF EMAIL_SMTP_PROBE=1; P3-3 honest UA for Mojeek; live impersonated-role insert test on enrichment_jobs/lead_events before any real-customer cloud deploy. -->

## P1
- [x] Auth (Supabase magic-link) + first-login org bootstrap â€” BUILT under PG-2 (was the only unbuilt SPEC item; now done + RLS-certified). Local demo stays open (no login) when `LEADS_BACKEND` != supabase.
- [x] `/enrich` page â€” live mock enrichment run end-to-end (`app/enrich/*`, `app/api/enrich/route.ts`).
- [x] Lead detail + event timeline â€” `app/leads/[id]`.

## Kenneth's hands â€” NOT loopable (plain bullets so they don't gate)
- Green-light a **free Supabase project** to provision (or it stays on the local seeded fallback). $0 tier.
- Confirm the **product name / wordmark** (build ships a tasteful placeholder, swappable in one file).
- Real provider key (Apollo etc.) + email/phone verifier keys â€” only needed to go from demo to live production volume.
