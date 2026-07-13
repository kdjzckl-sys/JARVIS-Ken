# Production Stack Checklist — the 13 layers

Source: IG/reel by "-MM" (VibeCoding / full-stack breakdown). His thesis: "full-stack" in most people's heads = frontend + backend. That's **2 of 13**. The gap between "works on my laptop" and "works for 10,000 users at 2 AM when something breaks" is the other 11.

This is the standing production-readiness gate for **everything we ship** — Alt. Ego, PropSignal, Auctus tools/cockpits, JARVIS surfaces. Stark builds each layer; **Ultron gates the security-sensitive ones (auth, security, secrets, RLS) before it goes live.** A layer is only checked when its "Done means" is true — not when the code merely exists.

Legend: `[ ]` not started · `[~]` partial · `[x]` done. Copy the matrix at the bottom per project.

---

## The 13 layers

### 1. Frontend
The UI users touch. Our default: Next.js (App Router) + React + TS + Tailwind, dark-first.
- **Why:** first and only impression; broken UI = no trust, no matter how good the backend.
- **On our stack:** Next.js on Vercel, Framer Motion for prototypes; production discipline for Alt. Ego (states, loading, empty, error).
- **Done means:** every route renders loading / empty / error / success states; responsive; no console errors in prod build (`next build`, not `next dev`).

### 2. Backend
The API and business logic. Node + Next.js route handlers / server actions + Supabase Edge Functions.
- **Why:** where the actual work and the trust boundary live; the client can never be trusted.
- **On our stack:** Next.js API routes / server actions, Supabase Edge Functions for webhooks and untrusted input.
- **Done means:** every input validated server-side (never trust the client); errors return typed responses, not stack traces; no secret logic shipped to the browser bundle.

### 3. Database / Data layer
Where state lives. Supabase Postgres.
- **Why:** the one layer you can't rebuild from a redeploy — data loss is permanent.
- **On our stack:** Supabase Postgres; migrations checked in; flat-file stores (deals.json, WOW CSVs) migrated to DB before they're load-bearing (see Alt. Ego + Auctus notes in memory).
- **Done means:** schema in version-controlled migrations (not hand-edited in the dashboard); indexes on hot query paths; no unbounded table scans on the felt path.

### 4. Auth  🔒 Ultron-gated
Who is who, and what they can touch.
- **Why:** the #1 way vibe-coded apps get owned — open endpoints, JWTs nobody verifies, RLS off.
- **On our stack:** Supabase Auth (HS256 JWT confirmed for Alt. Ego); **RLS is never optional** — every table, every policy scoped per-user.
- **Done means:** RLS on for every table; server verifies the JWT on every protected route; no service_role key in any client bundle; auth flow audited by Ultron (`/auth` → `/rls`).

### 5. Hosting / Deployment
Getting it onto a URL, repeatably.
- **Why:** "it deploys from my machine" isn't a deploy; you need a reproducible path.
- **On our stack:** Vercel for Next.js; Supabase-hosted DB/functions; cockpits currently run local (`next dev`) — **run production surfaces as a prod build**, not the dev supervisor.
- **Done means:** one documented command/pipeline deploys it; env parity between local and prod; a rollback path exists.

### 6. Cloud infrastructure
The compute, storage, and network under the app.
- **Why:** defaults are rarely right for cost or blast radius; misconfig here leaks data or burns money.
- **On our stack:** Supabase (managed Postgres/Storage/Edge), Vercel edge/serverless; Storage buckets with per-user isolation + MIME/size validation (`/storage`).
- **Done means:** storage buckets have access policies (not public-by-default); resource limits set; cost ceiling known and monitored.

### 7. CI/CD
Automated build → test → deploy on every push.
- **Why:** manual deploys are where 2 AM breakage is born; the pipeline is the safety rail.
- **On our stack:** GitHub Actions → Vercel; gate on green build + types + lint + tests before deploy (`/predeploy`).
- **Done means:** push runs build + typecheck + lint + tests; a red check blocks deploy; no manual "just push it" path to prod.

### 8. Security  🔒 Ultron-gated
OWASP top 10, secrets hygiene, dependency CVEs.
- **Why:** the layer that turns a bug into a breach.
- **On our stack:** Ultron audit mode is the gate; secrets server-side only; deps pinned; `/sweep` for CVE + secret-scan; new MCP servers pinned + Ultron-audited before landing in `.mcp.json`.
- **Done means:** no secrets in git history (rotate anything exposed — note the un-rotated GROQ key in memory); inputs sanitized; Ultron P0/P1 findings closed; deps have no known-exploited CVEs.

### 9. Rate limiting
Caps on how fast anyone can hit you.
- **Why:** without it, one script (or one bad actor) exhausts your DB, your bill, or your third-party quota.
- **On our stack:** middleware / Edge Function limits on auth, write, and expensive endpoints; per-IP + per-user.
- **Done means:** every public write + auth endpoint has a limit; abuse returns 429, not a downstream crash; limits documented.

### 10. Caching
Not recomputing what you already know.
- **Why:** the difference between a snappy app and one that melts under load.
- **On our stack:** Next.js data cache / route segment config; Supabase read patterns; the sub-300ms work (see `docs/perf-sub300ms.md`) — cache warm paths, keep cold ones off the felt path.
- **Done means:** hot reads cached with a sane TTL + invalidation; no N+1 on the main render; measured before/after (perf is proven with numbers, not vibes).

### 11. Load balancing
Spreading traffic so one instance isn't a single point of failure.
- **Why:** at scale, one box = one outage away from down.
- **On our stack:** largely handled by Vercel edge + Supabase's managed layer — but know where it *isn't* (anything self-hosted on the ThinkPad daemon box has zero LB).
- **Done means:** no single self-hosted instance is load-bearing for a user-facing SLA; you know which pieces auto-scale and which don't.

### 12. Error tracking / Monitoring
Knowing it broke before the user tells you.
- **Why:** "it works for 10,000 users at 2 AM when something breaks" — you can't fix what you can't see.
- **On our stack:** Sentry (or equivalent) on frontend + backend; Supabase logs + advisors (`get_logs`, `get_advisors`); uptime ping on prod surfaces.
- **Done means:** unhandled errors report with stack + user context; alert fires on error-rate spike; a dashboard shows prod health without SSH.

### 13. Disaster recovery / Backups
Getting back after the worst case.
- **Why:** DB corruption, bad migration, or a dropped table with no backup = the business, gone.
- **On our stack:** Supabase automated backups (verify the tier actually includes them); migrations reversible + tested (`/migrate` is branch-first); off-box git sync as a code backstop.
- **Done means:** automated backups on + restore actually tested (an untested backup is a hope, not a plan); rollback for the last migration; RTO/RPO known.

---

## Per-project matrix

Copy this block per app. Check a layer only when its "Done means" is true.

### Alt. Ego (Next.js + Supabase · beta target summer/fall 2026)
```
[ ]  1. Frontend
[ ]  2. Backend
[ ]  3. Database         ← flat-file stores to migrate before beta
[ ]  4. Auth       🔒    ← RLS every table; Ultron gate
[ ]  5. Hosting
[ ]  6. Cloud infra
[ ]  7. CI/CD
[ ]  8. Security   🔒
[ ]  9. Rate limiting
[ ] 10. Caching
[ ] 11. Load balancing
[ ] 12. Error tracking
[ ] 13. Disaster recovery
```

### PropSignal (Next.js :3000 + FastAPI :8000 + Supabase)
```
[ ]  1. Frontend        [ ]  8. Security   🔒
[ ]  2. Backend         [ ]  9. Rate limiting
[ ]  3. Database        [ ] 10. Caching
[ ]  4. Auth       🔒   [ ] 11. Load balancing
[ ]  5. Hosting         [ ] 12. Error tracking
[ ]  6. Cloud infra     [ ] 13. Disaster recovery
[ ]  7. CI/CD
```

### Auctus cockpits (deals.js pipeline, WOW brand engine — currently local `next dev`)
```
[ ]  1. Frontend        [ ]  8. Security   🔒   ← service_role key exposure risk noted
[ ]  2. Backend         [ ]  9. Rate limiting
[ ]  3. Database   ← deals.json/CSV → Supabase   [ ] 10. Caching
[ ]  4. Auth       🔒   [ ] 11. Load balancing   ← single daemon box = SPOF
[ ]  5. Hosting  ← move off `next dev` to prod build   [ ] 12. Error tracking
[ ]  6. Cloud infra     [ ] 13. Disaster recovery
[ ]  7. CI/CD
```

---

## Live audit — 2026-07-08 (Supabase advisors, pulled direct)

Ran the security linter against all live Supabase backends. Statuses below are from real data, not assumed.

**wow-brand (`chjcmezyezlwuoteaicx`) — ACTIVE, live 24/7 cockpit — Layer 4/3 status: `done` (hardened 2026-07-08, migration `wow_anon_least_privilege`, Ultron-gated GO)**
- ✅ **Severity corrected:** the initial "P1 — verified leads overwriteable" was wrong. `wow_leads` anon UPDATE was already **column-scoped to `(work, note)`** at the grant level, and there was no INSERT/DELETE *policy* — so RLS denied inserts/deletes despite broad table grants. Verified leads were never anon-overwriteable. Real residual was P2/P3 (scramble work/note; worklog spam).
- ✅ **Fixed** — revoked the inert table INSERT/DELETE/TRUNCATE grants on `wow_leads` (least privilege); reduced `wow_worklog` anon to `SELECT + INSERT(phone,slug,work,note)`; constrained the worklog INSERT policy (work enum + length caps); tightened `wow_leads_update` `WITH CHECK` to the work enum; pinned `wow_touch_updated_at` search_path. Advisors 3→1. Cockpit + nightly loader verified unaffected.
- 🟠 **Open P2 (separate, tracked)** — `wow_leads_read` is `SELECT true` to `anon` over 61 people's owner/phone/email PII. Safe *only* while the anon/publishable key stays server-side (it does today — 127.0.0.1 bind, key in gitignored `.env.local`). The day that key ships to a browser, all 61 contacts' PII is world-readable. Fix later: authenticated-only read, or route reads through the service key.

**Prop-Signal-AI (`ctfyjzubcfxqomfndkhc`) — ACTIVE — Layer 4/3 status: `partial` (mature, but exposed RPC)**
- Real multi-tenant org/RLS model (`is_org_member`, `has_org_role`, `current_org_id`) — no always-true policies. Good bones.
- 🟠 **P2 — `domain_allowed_for_any_org()` is a `SECURITY DEFINER` function callable by `anon` via `/rest/v1/rpc`.** Lets an unauthenticated caller probe which email domains are allow-listed. Revoke anon `EXECUTE` or switch to `SECURITY INVOKER`.
- 🟡 P3 — 8 more `SECURITY DEFINER` helpers (`compute_lead_score`, `promote_lead_to_crm`, `log_audit`, `member_role`, …) executable by `authenticated` via RPC. Mostly internal — revoke `EXECUTE` from `authenticated` unless a client genuinely calls them.
- 🟡 P3 — Auth: leaked-password protection (HaveIBeenPwned check) is **off**. One toggle in the dashboard.

**Alt-Ego (`oinualxjxvyyysxypdfj`) — INACTIVE/paused — Layer 3 status: `not-started`.** Advisors returned empty; project is paused, no app wired. Confirms Alt. Ego is pre-build — nothing to audit until the schema + app land. When it does, layers 4/8/3/13 are the pre-beta gate.

**`web/` (jarvis-web = the *personal* JARVIS cockpit: compass/journal/inbox/memory — NOT the Auctus deals/markets/WOW cockpit, which is `jarvis-ui/`) — Ultron code audit, 0 P0 / 1 P1.** Brief: `JARVIS/wiki/raw/agents/ultron/2026-07-08-jarvis-web-cockpit.md`.
- ✅ **P1 RESOLVED (2026-07-08, Stark) — `next` was EOL `9.3.3`, now pinned exact `15.5.20`.** Past the CVE-2025-29927 middleware-bypass fix line; no more EOL CVE tail. Lockfile regenerated, app migrated 9→15 (flat `eslint.config.mjs` added, 4 app files touched). **Compiles clean, typecheck clean, lint clean** — none of which was possible on Next 9. Verified via `npm run typecheck` + `npm run build` (compile phase).
- 🟠 **New residual (separate from the P1) — `next build` does not *complete*.** The prerender worker crashes generating the 2 static pages (`/_not-found` + root): `spawn UNKNOWN` under sandbox; native worker exit (`3221225773`) unsandboxed. Post-clean-compile native crash → environment/toolchain-flavored, not app-security. Cockpit runs via `next dev` today (that path is unaffected). Decision: accept dev-mode for this personal cockpit, or open a bounded `/debug` on the SSG worker crash. Not a security blocker.
- 🟠 **P2 — RLS off on all 9 tables** (schema defers it; app uses service-role which bypasses RLS anyway). Latent full read/write of Kenneth's private OS the instant the anon key touches a browser. Fix (XS): `revoke all on all tables in schema public from anon, authenticated`.
- 🟠 **P2 — no auth + open capture server action.** P2 on loopback; **P1 if `next dev`/`next start` binds `0.0.0.0`** (unverified). Fix (XS): bind `127.0.0.1` in the dev/start scripts.
- ✅ Secret hygiene clean — env gitignored, no committed/history secret, service-role key server-only (never bundled), no injection/XSS sink.
- L13 DR: `partial` — Supabase-backed (platform backups), migrations additive/idempotent but **no rollback scripts or restore doc**. The Auctus flat-file stores (`deals.json`, `log.csv`, `cold-call-queue.csv`) are in `jarvis-ui/areas`, git-tracked → auto-commit + off-box sync = versioned backup.
- **Four-layer status:** L4 Auth `not-started` · L3 DB/RLS `not-started` · L8 Security `partial` · L13 DR `partial`.

---

## How to work the checklist
- **Don't try to green all 13 at once.** For a pre-beta app the order that matters: 4 (auth/RLS) → 8 (security) → 3 (database) → 13 (backups) first — the ones where a miss is unrecoverable or a breach. 9–11 (rate limit / cache / LB) matter only once you have real traffic.
- **Every 🔒 layer routes through Ultron before it ships** — Stark builds, Ultron gates. `/predeploy` bundles auth + secrets + RLS into one go/no-go.
- **A checked box needs the "Done means" to be literally true**, verified, not "I wrote the code." An untested backup, an RLS policy nobody queried against, a rate limit with no 429 test — all still unchecked.
