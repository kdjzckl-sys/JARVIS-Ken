---
agent: ultron
mode: audit
surface: jarvis
date: 2026-07-08
scope: web/ app (jarvis-web personal cockpit — areas/compass/decisions/inbox/journal/memory) + its Supabase schema; four layers only (Auth/RLS/Security/DR)
p0_count: 0
p1_count: 1
p2_count: 2
p3_count: 2
vision_topics: 1
top_finding: next pinned + installed at 9.3.3 (EOL 2020, CVE tail) and structurally incompatible with the App Router / server-action / React-19 code it ships
---

# jarvis-web (personal cockpit): security audit — 2026-07-08

## Scope

Audited `web/` — the **personal JARVIS chief-of-staff cockpit**: `areas`, `compass`,
`cadence`, `decisions`, `inbox`, `journal` (daily/weekly), `memory`, `settings`,
`today`. Supabase-backed via a service-role admin client, with a mock fallback.

Four layers only, per request: **Auth (L4), DB/RLS (L3), Security (L8), DR (L13)**.
Rate-limit / caching / LB explicitly out of scope.

**Scope correction:** the deals pipeline, brief viewer, markets terminal and WOW
brand-engine surfaces named in the tasking are **not in this app** — they live in
the separate `jarvis-ui` app and under `areas/`. This `web/` app has **no API routes,
no middleware, one server action (capture), and no flat-file store**. The WOW
"column-scoped anon writes" have no analog here (no anon client exists in this app).
Those surfaces were audited separately (WOW cockpit: ledger 2026-07-08).

No credentials used. Static read of code + schema + lockfile + git. No runtime probe,
so the `next dev` bind interface (loopback vs 0.0.0.0) is **not verified** — it changes
the auth finding's severity (noted below).

## Threat model

Realistic adversaries at this stage — a **single-user localhost personal app** holding
Kenneth's private life data (no other users, no payments, no client data):

1. **Anyone on Kenneth's LAN / Tailnet** if `next dev`/`next start` binds past loopback
   — reads his entire private OS (compass, decisions, journal, memory) and can write
   arbitrary inbox rows. No login stands in the way. This is the whole threat.
2. **A leaked/reused Supabase anon key** — RLS is off on every table, so anyone holding
   the anon key + project URL reads and writes all tables directly via PostgREST,
   bypassing the app. Latent, not active (the key isn't published today).
3. **A future deploy of a 2020 EOL framework** — bots scanning for the known Next 9.x
   CVE tail once this leaves localhost.

Not in the model: nation-state, targeted competitor, mass PII breach (no third-party PII here).

## Findings

### P0 — fix before next deploy

None. No active exposure right now: no committed secret, service-role key server-only,
`DATA_SOURCE` defaults to `mock`, single-user localhost.

### P1 — fix this week

#### [P1-1] `next` pinned + installed at 9.3.3 — EOL, CVE tail, and incompatible with the code
- **Where:** `web/package.json:17` (`"next": "^9.3.3"`); confirmed installed:
  `package-lock.json` and `node_modules/next/package.json` both resolve **9.3.3**.
- **What:** Next 9.3.3 is a March-2020 release, long past EOL. Two problems stacked:
  1. **CVE exposure.** The 9.x line carries the full post-2020 Next advisory tail with
     no patch path (EOL): open-redirect (GHSA-…<11.1.0), DoS (GHSA-…<12.0.9),
     cache/response-header leakage, and the middleware-auth-bypass class
     (CVE-2025-29927 / GHSA-f82v-jwr5-mffw) has **no 9.x fix**. (The middleware-bypass
     is N/A here — no middleware exists — but it illustrates that this line is a
     permanent-vuln dead end.)
  2. **Integrity / version-code mismatch.** The app ships App Router (`src/app/`),
     server actions (`"use server"` in `lib/data/actions.ts`), `next/cache`
     `revalidatePath`, RSC, and React 19 — **none of which exist in Next 9**. Next 9 is
     Pages-Router-only. So the pinned/locked dependency **cannot compile this code**.
     Either what's "running today" is not built from this lockfile, or it isn't building
     — meaning the lockfile/node_modules are not a trustworthy deploy artifact.
     `eslint-config-next` is at 15, React at 19 — the rest of the manifest already
     assumes Next 15.
- **Why it matters:** You cannot ship this. A deploy either fails or is assembled from a
  dependency tree that doesn't match the manifest — the classic supply-chain integrity
  gap where "the thing you audited isn't the thing that runs." And if it somehow serves,
  it serves on a framework with unpatchable known CVEs.
- **Fix:** Pin to a current release matching the rest of the manifest, regenerate the
  lockfile, rebuild:
  ```
  # web/package.json
  "next": "15.5.5"        # exact pin, aligned with eslint-config-next ^15.5.0 + react 19
  ```
  ```
  rm web/package-lock.json && cd web && npm install
  rtk next build          # must go green before any deploy
  ```
  Do **not** `npm audit fix --force` (it thrashes the Next major). Pin exact, not caret —
  a caret is what let `^9.3.3` sit here silently.
- **Effort:** S

### P2 — fix this month

#### [P2-1] RLS disabled on every table — sole protection is the anon key not being distributed
- **Where:** `web/supabase/schema.sql` (all 9 tables); explicit comment lines 2–3:
  "Single-user v1 (no user_id columns). Add RLS + auth.uid() filters when you turn on auth."
- **What:** No `enable row level security`, no policies, on any of `areas`, `compass`,
  `cadence`, `focus_contracts`, `inbox_items`, `area_state`, `area_threads`,
  `area_parked`, `decisions`, `daily_notes`, `weekly_reviews`, `memory`. The app itself
  reaches the DB only through the **service-role** client (`lib/supabase/admin.ts`), which
  bypasses RLS anyway — so the app works regardless. The exposure is the **PostgREST
  surface**: Supabase always enables the anon role, and with RLS off, anyone holding the
  anon key + project URL reads/writes all of Kenneth's life data directly.
- **Why it matters:** Same class that bit the WOW cockpit (ledger 2026-07-08). Today it's
  latent: this app never bundles or publishes the anon key (see P2-2 verification), and
  `.env.local` is gitignored. It becomes a live full-read/write breach the moment that
  anon key is reused in a browser context, pasted somewhere, or the project is shared.
- **Fix:** Two acceptable paths. (a) Cheapest for a single-user server-only app —
  **revoke the anon/authenticated grants** so PostgREST is inert:
  `revoke all on all tables in schema public from anon, authenticated;` (the app keeps
  working through service-role). (b) If any client-side read is ever added — enable RLS on
  every table and write real policies before that client ships. Do (a) now; it's one
  statement and closes the latent surface.
- **Effort:** XS (path a)

#### [P2-2] No auth on any route or on the capture server action
- **Where:** whole app — no `middleware.ts`, no login, no session. `lib/data/actions.ts`
  `captureAction` writes to `inbox_items` via service-role with only a
  `trim()`/non-empty check.
- **What:** Every page renders Kenneth's private data with no gate, and the one
  state-changing path (capture) accepts writes from anyone who can reach the origin. RLS
  won't help (off, and bypassed by service-role). Mitigants that ARE in place and verified:
  service-role key is server-only (`import "server-only"`, no `NEXT_PUBLIC` prefix, never
  referenced in a client component); the anon key appears only as a boolean presence check
  in `settings/page.tsx` (a Server Component) so its value is never bundled; capture is a
  Next server action, which carries built-in Origin/Host CSRF checks — **on a modern Next;
  on the installed 9.3.3 that protection does not exist** (another reason P1-1 gates this).
- **Why it matters:** On strict loopback this is P3 (Kenneth's own machine). The instant
  `next dev`/`next start` binds `0.0.0.0` — LAN or Tailnet — it's a full read of the
  private OS plus arbitrary inbox writes for anyone on the network. I could not verify the
  bind interface without a runtime probe, so this is filed P2 (treat as **P1 if exposed
  past loopback** — same calibration as the reel-cockpit entry in the ledger).
- **Fix:** Bind loopback explicitly for local use:
  `next dev -H 127.0.0.1` / `next start -H 127.0.0.1` (set in the `dev`/`start` scripts).
  If it must be reachable beyond the machine, front it with Supabase Auth + a redirect
  middleware, or at minimum a passphrase gate on the capture action. Do the bind pin now.
- **Effort:** XS (bind) / M (real auth)

### P3 — backlog

#### [P3-1] Capture action has no length/rate ceiling
- **Where:** `lib/data/actions.ts` + `lib/data/supabase.ts` `captureToInbox`.
- **What:** `text` is trimmed and inserted with no max length. Written via service-role, so
  no DB-side policy caps it. Not an injection vector — supabase-js parameterizes, and the
  render path (`ui/Markdown.tsx`, react-markdown v9) does **not** render raw HTML, so no
  stored XSS. Pure storage-abuse / junk-row risk, and only reachable given P2-2.
- **Fix:** cap at the boundary — `if (text.length > 5000) return { ok:false }` in
  `captureAction`; add a `check (char_length(text) <= 5000)` on `inbox_items.text`.
- **Effort:** XS

#### [P3-2] Migrations are additive-only with no rollback or restore doc
- **Where:** `web/supabase/schema.sql`, `web/supabase/views.sql`.
- **What:** DDL is idempotent forward-only (`create table if not exists`, `on conflict do
  nothing`, `drop view if exists` + recreate). Nothing destructive to reverse, but there
  are no down-migrations and no written restore procedure. This app's data lives in
  Supabase (platform PITR/backups — verified separately by the main thread via MCP), so
  the DR gap is documentation, not data-loss risk.
- **Fix:** add a one-paragraph restore note to `web/README.md` (which project, how to
  re-run schema+views on a fresh project, where Supabase backups live). Number future
  migrations if the schema starts changing.
- **Effort:** XS

## Not checked

- **Runtime bind interface** of `next dev`/`next start` (loopback vs 0.0.0.0) — decides
  whether P2-2 is P2 or P1. Needs a live `netstat`/probe.
- **Live `DATA_SOURCE` value** in `.env.local` — read type-only (not value) for hygiene;
  if it's `mock`, there is no live DB connection at all and P2-1/P2-2's DB dimension is
  dormant until flipped to `supabase`.
- **Supabase project backups / PITR** — main thread owns this via Supabase MCP (per tasking).
- **The named-but-absent surfaces** (deals pipeline, markets, WOW) — not in this app;
  covered by their own briefs. For the record, the flat-file stores the tasking asked
  about — `areas/auctus/lambo/deals.json`, `log.csv`, `cold-call-queue.csv` — **are
  tracked in git**, so the per-turn auto-commit Stop hook + watchdog off-box git-sync give
  them a versioned backup. That's the jarvis-ui/areas DR answer, not this app's.

## For Vision (knowledge-gap topics)

The P1 root cause is a real, recurring mental-model gap — caret ranges + lockfile drift
across all of Kenneth's repos, not a one-off. The RLS/auth findings are the already
heavily-covered "RLS != authz" class (no new topic warranted).

- npm semver caret ranges vs exact pins: what `^9.3.3` actually resolves to, how a
  committed `package-lock.json` / `node_modules` can silently diverge from code the
  manifest can no longer compile, and how to detect a version-code mismatch before deploy
  (npm ls, engines, lockfile-vs-manifest drift checks)  [ultron jarvis 2026-07-08 P1]

## Next pass

- 30-second runtime probe to settle the bind interface and resolve P2-2's real severity.
- Once P1-1 is fixed and the app builds on Next 15, re-verify the server-action CSRF
  protection is actually active (it depends entirely on the framework version).
- If this app ever adds a client-side Supabase read, that's the trigger to move P2-1 from
  "revoke grants" to "full RLS policies" — re-audit at that point.
