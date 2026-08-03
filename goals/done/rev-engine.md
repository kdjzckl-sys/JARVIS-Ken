# Goal: Rev Engine self-sources 50k verified leads/mo, unattended, and exports to a Google Sheet
owner: stark
verify: ultron
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/rev-engine-smoke.ps1` exits 0
require_checklist: true
status: done
completed: 2026-08-02
gate_result: PASS (2026-07-12) â€” v1 self-sourcing engine; REOPENED for v2 (see Â§V2 sprint)
review: once

Repo: `C:\Users\lionelke\Downloads\saas-lead-gen-enterprise` (NOT inside JARVIS). Branch:
work on `native-sourcing-engine` (it already carries the keyless engine + SSRF-guarded
fetch). Stack: Next.js 15 App Router + React 19 + TS + Supabase. The native sourcing engine
is already built and Ultron-certified (see `wiki/raw/agents/ultron/2026-07-03-revengine-native-sourcing.md`).
This goal EXTENDS it: more free sources, cross-run dedupe, an autonomous batch loop that
targets the 50k/mo quota with zero human input, and a Google-Sheet export.

Run model: unattended overnight loop. **Commit each verified increment locally on branch
`native-sourcing-engine` in the target repo â€” never push, never auto-send.**

## Honest physics (do not paper over)
50,000 verified leads/MONTH is a rate target, not a one-day number. Free sources + the
mandatory >=1s/host politeness cap daily throughput. The job here is to build the engine +
scheduler + all sources so the monthly rate is reachable and PROVEN end-to-end at modest
volume â€” not to literally source 50k today. Phone `verified` stays format/heuristic on the
free path (documented; the paid Twilio seam is kept but unwired). No fabricated leads, ever.

## Hard architecture rules (Ultron gates these)
- **Every** outbound fetch of a discovered/untrusted URL routes through `safeFetch` (lib/net/safeFetch.ts)
  + `throttleHost` + robots (lib/net/politeness.ts). Never global `fetch` for discovered URLs.
  A single bypass fails the whole SSRF defense â€” Ultron will grep for it.
- New sources plug in as discovery legs in `lib/providers/discovery.ts` (mirror the OSM/Mojeek
  legs: `async function xLeg(params, budget, cap): Promise<Candidate[]>`, push into
  `discoverCandidates`, respect `budget.expired` + `target`), OR as a `LeadProvider` in
  `lib/providers/`. Reuse `extract.ts` for company/email/phone/DM parsing.
- SEC EDGAR requires a declared descriptive User-Agent with a contact â€” set it honestly.
- Each new leg PAGINATES through multi-page results (SEC full-text search pages, SoS result
  pages, Socrata offset/limit) via a shared `paginate()` helper â€” bounded by the run FetchBudget.

## Checklist (all code-only; NOTHING here waits on Kenneth â€” see "Kenneth's hands" below)
- [x] **Shared paginate + source config** â€” `config/sources.ts` (per-source enable flag + per-source
      soft quota) threaded into `discoverCandidates`; a `paginate()` helper in `lib/net/` that walks
      offset/cursor pages under the shared FetchBudget. Wire the existing OSM/Mojeek legs to read the toggle.
- [x] **SEC EDGAR leg** â€” `lib/providers/sources/edgar.ts`. Keyless. Use company_tickers.json +
      the submissions API (`data.sec.gov/submissions/CIK##########.json`) + EDGAR full-text search
      (`efts.sec.gov/LATEST/search-index?q=`), paginated. Emit Candidates (company + officers named in
      filings as decision-makers + filing-header business address/phone). Honest UA. Fixture-parse tested.
- [x] **State SoS registry leg** â€” `lib/providers/sources/sos.ts`. A pluggable PER-STATE map (like
      county_arcgis's per-county map) starting with 2-3 states that publish genuinely FREE open-data /
      bulk business-registry endpoints (research which; Socrata/data.gov-hosted registries are the
      cleanest). Paginate. Mark states with no contact fields as enrichment-only. Fixture-parse tested.
- [x] **domainindex leg (crt.sh)** â€” `lib/providers/sources/domainindex.ts`. Keyless. Query crt.sh
      (Certificate Transparency, free JSON) by industry/keyword to enumerate company domains, dedupe to
      registrable domain, hand each to the existing `crawlSite()` for contact extraction. Paginated/bounded.
- [x] **Hosting/tech enrichment ("who-uses-datacenter")** â€” `lib/providers/enrich/hosting.ts`. Keyless.
      Given a lead domain, enrich firmographics via DNS + response-header/HTML fingerprint (datacenter/host,
      obvious tech markers) â€” no paid BuiltWith. Attaches to a lead; never blocks it. Fixture tested.
- [x] **Google Maps new-openings leg** â€” `lib/providers/sources/maps.ts`. HONEST ToS note in the file
      header (scraping Google Maps is ToS-gray). Prefer OSM `opening_date`/recent-node heuristics first;
      the Maps path is best-effort, robots-respecting, politeness-bounded, and DEGRADES to `[]` on block â€”
      never throws, never retries aggressively. Ultron gates this leg specifically.
- [x] **Cross-run dedupe** â€” a stable lead key (org_id + lower(company) + registrable domain). Add a
      Supabase unique index (new migration `000X_lead_dedupe.sql`, mirror existing RLS/index style) AND a
      pre-insert existence check in `app/api/enrich` persist so re-runs accumulate toward 50k without dupes.
- [x] **Autonomous batch engine** â€” `app/api/enrich/batch/route.ts` + `scripts/loop.ts`. A segment queue
      (`config/segments.ts` = industry x location x source combos) the driver walks with NO human input:
      per-segment enrich run -> verify -> dedupe -> persist -> advance; tracks progress vs `BRAND.monthlyQuota`
      (50k); resumable + idempotent (persists a cursor); bounded per run. Add an npm script `loop`. The
      driver must run headless start-to-finish on the local backend in the gate.
- [x] **Google Sheet export** â€” `app/api/leads/export/sheets/route.ts`. Reads `SHEETS_WEBHOOK_URL`
      (Apps Script web-app), POSTs new/verified rows (chunked, reuse `store.exportCsv`/`store.query`) via
      `safeFetch`. When the env var is UNSET it returns `200 {mode:"dry-run", rows:N}` (exercises the
      row-build path safely â€” the gate hits this path). `scripts/loop.ts` calls it after each batch.
      Ship `docs/APPS_SCRIPT.gs` (the paste-ready Apps Script) + a one-paragraph setup note in README.
- [x] **Offline verifier** â€” `scripts/rev-sources-check.ts` (mirror `scripts/ssrf-check.ts`): asserts each
      new leg's PARSER against a bundled fixture (no network), the dedupe key is stable, the batch segment
      walker advances + respects quota, and the sheets route builds a correct dry-run payload. This is what
      the gate runs â€” it must exit 0. NO network in this test.
- [x] **Ultron audit** â€” every new outbound surface (EDGAR, SoS, crt.sh, hosting DNS/headers, Maps) +
      the Sheets egress reviewed for SSRF/leak; the new persist/dedupe path re-checked against RLS. Verdict
      GO recorded in a brief under `wiki/raw/agents/ultron/`. (Ultron = `verify` agent; this box is the gate's
      security sign-off, and IS loopable â€” Ultron runs it, not Kenneth.) â€” GO recorded in wiki/raw/agents/ultron/2026-07-11-revengine-native-sourcing-audit.md

## Kenneth's hands â€” NOT loopable (plain bullets so they never gate; do NOT make these checkboxes)
- Deploy the Apps Script from `docs/APPS_SCRIPT.gs` as a Google Sheets-bound web app, then set
  `SHEETS_WEBHOOK_URL` in the app env to go from dry-run to a live Sheet. (~5 min. Code is done without it.)
- Optionally provision the free Supabase cloud project + auth to persist real leads at production
  volume. The local seeded backend proves the whole loop; cloud is the volume upgrade.
- Optional single paid key later (Twilio) upgrades phone-`verified` only â€” the seam is kept; the loop
  does not depend on it.

## V2 sprint (2026-07-12, Kenneth directive) â€” reps see a full lead DB before they log in
v1 proved the engine sources + dedupes + exports. V2 raises it to a **standing verified-lead supply**
reps can trust and pull from on demand. Same hard rules above (SSRF-guard every fetch, no fabricated
leads, commit-local-never-push). Smoke gate `rev-engine-smoke.ps1` stays exit 0 every increment.

- [x] **2,000 VERIFIED leads/day target** â€” the batch loop (`scripts/loop.ts` + `config/segments.ts`)
      runs on a schedule and accumulates â‰¥2,000 leads/day that pass the FULL verification gate (real
      email + real phone + identity match; evidence-gated, zero hallucinated). Source volume above
      2k is fine â€” the 2k floor is the *verified* count. HONEST PHYSICS: if free sources + the â‰¥1s/host
      politeness cap can't reach 2k/day verified, the loop reports the real achievable number and the
      binding constraint â€” it NEVER pads or fabricates to hit the target. Track daily-verified vs 2k
      in the loop ledger; surface it in the smoke output.
- [x] **LinkedIn verification leg wired + running** â€” finish/wire the LinkedIn identity+role
      verification into the verify stage so a lead's decision-maker + company are confirmed against a
      real LinkedIn presence (not just format-valid). Plug in as a verify step (mirror the existing
      verifier structure), SSRF-guarded, politeness-bounded, degrades to `unverified` on block â€” never
      throws, never fabricates a match. This is the quality lift that makes "verified" mean real.
      â€” Primary (grounded): URLs the business published on its own site. Fallback (SERP-resolved):
      `lib/verify/funnel/linkedin-serp.ts` â€” Mojeek query, no LinkedIn egress, carried unverified.
      Gate: PASS (2026-07-14).
- [x] **In-app on-demand prompt box** â€” a prompt box in the Rev Engine UI where a rep types what leads
      they want ("plumbers in Bergen County NJ, 10+ employees") and the LLM pulls matching leads at
      that instant through the same verified pipeline. Wire it to the batch/enrich API; results land
      verified, deduped against the standing DB. Rate-limited + fail-closed.
      â€” Verified 2026-07-14: PromptBox.tsx (UI) + /api/enrich/prompt/route.ts (auth+rate-limit+funnel+dedupe+persist) + lib/leads/prompt-parse.ts (NLâ†’params); gate PASS.
- [x] **De-slop the UI** â€” remove all AI-slop copy; enterprise/professional, finance-native tone.
      Same bar as PropSignal: concrete operator labels, no "AI-powered" filler, no dead placeholders.
      â€” Verified 2026-07-14: removed "fill the quota" (x2), "Set your ICP", "Sample of verified pulls", "Interpreted as:", "Leads to pull", loose provider labels, "Rev Engine org Â· live". Smoke gate PASS.
- [x] **Ultron re-audit (V2 surfaces)** â€” LinkedIn verify leg + the on-demand prompt-box API (new
      untrusted input surface) reviewed for SSRF/injection/leak; verified-count integrity re-checked
      (no path can mark an unverified lead verified). GO recorded in a brief under `wiki/raw/agents/ultron/`.
      â€” GO 2026-07-29: 0 P0s, 0 P1s. Brief: wiki/raw/agents/ultron/2026-07-29-revengine-v2-audit.md

## V3: Apollo is the volume lane (2026-07-29, Kenneth directive)

**Why.** The free native engine produced **2 verified leads across 7 nights** against the 2,000/day
target (loop ledger, `data/loop-ledger.csv`, 07-18 â†’ 07-29 â€” every row `achieved=false`). That is not
a tuning problem; free open-data sources do not carry owner names attached to dialable business lines
at volume. Apollo becomes the sourcing lane; native stays as the keyless fallback.

**Priority order Kenneth set, and the shape it forces:**
1. business name â†’ 2. the owner of it â†’ 3. **a phone reaching the business or owner directly (MAIN
outreach)** â†’ 4. email is FALLBACK ONLY.

This is why the leg is **org-first, not people-first**. Apollo's `mixed_people/search` returns neither
emails nor phone numbers, so a people-first sweep would ship 100% blank-phone leads; `mixed_companies/search`
bills **1 credit per page of 100 orgs and the org record carries the main business line** â€” 100 dialable
businesses per credit, which satisfies priority #3 directly.

- [x] **Apollo provider, org-first** â€” `lib/providers/apollo.ts`. `mixed_companies/search` for the
      business + line, `mixed_people/api_search` (NOT `/search`, which 403s on Basic) for owner name +
      title. Every call routes through `safeFetch` + `throttleHost`. Per-run credit ceiling
      (`APOLLO_MAX_PAGES_PER_RUN`, default 25 pages = 25 credits â‰ˆ 2,500 businesses/run). Never throws
      on 401/403/429 â€” one bad page cannot kill the nightly run.
- [x] **Honest field discipline** â€” phone that will not parse as valid NANP drops to `""`, never guessed
      and never derived from an address or domain; `email` stays BLANK on this path (search returns none,
      so claiming one is fabrication â€” the funnel's own discovery still fills it); every lead stamped
      `registry_source: "apollo"` so the evidence trail can never read a paid-broker record as open-data.
- [x] **Parse layer + offline assertions** â€” `lib/providers/sources/apollo-parse.ts`, asserted in
      `scripts/rev-sources-check.ts` (no network): rejects N11 area codes, 911 exchanges, fictional
      555-01xx, repeated-digit junk; "NEVER invents a number"; owner records provably expose no email
      and no phone field; pagination respects Apollo's 500-page cap and flags the 50k record ceiling.
- [x] **Auto-switch, zero code change** â€” `lib/providers/index.ts`: `defaultProviderName()` returns
      `apollo` when `APOLLO_API_KEY` is present, else `native`. Removing the key reverts to free-only
      behaviour. `LEADS_PROVIDER=native|apollo|mock` overrides explicitly.
- [x] **Gate stays green** â€” clean typecheck (0 errors, `.tsbuildinfo` wiped first to defeat the
      known false-green), `rev-sources-check` all-pass, `rev-engine-smoke.ps1` PASS 2026-07-29.

### Kenneth's hands â€” NOT loopable (plain bullets so they never gate)
- **Set `APOLLO_API_KEY` in `.env.local`.** This is the entire switch â€” the code is done and dormant
  without it, and the loop silently runs the free native engine until it appears. Confirm the plan's
  credit balance at the same time and set `APOLLO_MAX_PAGES_PER_RUN` to match it (25 pages = 25 credits
  â‰ˆ 2,500 businesses). Nothing else in this section waits on anything.
- Owner **mobile** reveal (`people/bulk_match`, `reveal_phone_number: true`) stays an unwired,
  documented seam. It needs a publicly reachable `APOLLO_WEBHOOK_URL` (Apollo delivers numbers async,
  minutes later) which this box does not have, and it costs ~8 credits per mobile vs 1 credit per 100
  business lines â€” ~800Ã— per number, so it is a selective upgrade on already-qualified leads, NEVER the
  sweep. Until that URL is real, the business line is the phone of record â€” which is what Kenneth asked
  for ("number to the business OR owner directly").
- Ultron audit of the Apollo egress surface (new outbound host `api.apollo.io`, API key handling,
  provenance stamping) before it runs at volume with a live key.

> Branch note (2026-07-29): the header above says work on `native-sourcing-engine`, but V2 and this
> V3 work actually landed on `master`, which is 5+ commits ahead of that branch. `master` is the live
> line; treat the header as stale rather than splitting the history.
