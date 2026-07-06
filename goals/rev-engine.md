# Goal: Rev Engine self-sources 50k verified leads/mo, unattended, and exports to a Google Sheet
owner: stark
verify: ultron
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/rev-engine-smoke.ps1` exits 0
require_checklist: true
status: active
review: once

Repo: `C:\Users\lionelke\Downloads\saas-lead-gen-enterprise` (NOT inside JARVIS). Branch:
work on `native-sourcing-engine` (it already carries the keyless engine + SSRF-guarded
fetch). Stack: Next.js 15 App Router + React 19 + TS + Supabase. The native sourcing engine
is already built and Ultron-certified (see `wiki/raw/agents/ultron/2026-07-03-revengine-native-sourcing.md`).
This goal EXTENDS it: more free sources, cross-run dedupe, an autonomous batch loop that
targets the 50k/mo quota with zero human input, and a Google-Sheet export.

Run model: unattended overnight loop. **Commit each verified increment locally on branch
`native-sourcing-engine` in the target repo — never push, never auto-send.**

## Honest physics (do not paper over)
50,000 verified leads/MONTH is a rate target, not a one-day number. Free sources + the
mandatory >=1s/host politeness cap daily throughput. The job here is to build the engine +
scheduler + all sources so the monthly rate is reachable and PROVEN end-to-end at modest
volume — not to literally source 50k today. Phone `verified` stays format/heuristic on the
free path (documented; the paid Twilio seam is kept but unwired). No fabricated leads, ever.

## Hard architecture rules (Ultron gates these)
- **Every** outbound fetch of a discovered/untrusted URL routes through `safeFetch` (lib/net/safeFetch.ts)
  + `throttleHost` + robots (lib/net/politeness.ts). Never global `fetch` for discovered URLs.
  A single bypass fails the whole SSRF defense — Ultron will grep for it.
- New sources plug in as discovery legs in `lib/providers/discovery.ts` (mirror the OSM/Mojeek
  legs: `async function xLeg(params, budget, cap): Promise<Candidate[]>`, push into
  `discoverCandidates`, respect `budget.expired` + `target`), OR as a `LeadProvider` in
  `lib/providers/`. Reuse `extract.ts` for company/email/phone/DM parsing.
- SEC EDGAR requires a declared descriptive User-Agent with a contact — set it honestly.
- Each new leg PAGINATES through multi-page results (SEC full-text search pages, SoS result
  pages, Socrata offset/limit) via a shared `paginate()` helper — bounded by the run FetchBudget.

## Checklist (all code-only; NOTHING here waits on Kenneth — see "Kenneth's hands" below)
- [x] **Shared paginate + source config** — `config/sources.ts` (per-source enable flag + per-source
      soft quota) threaded into `discoverCandidates`; a `paginate()` helper in `lib/net/` that walks
      offset/cursor pages under the shared FetchBudget. Wire the existing OSM/Mojeek legs to read the toggle.
- [x] **SEC EDGAR leg** — `lib/providers/sources/edgar.ts`. Keyless. Use company_tickers.json +
      the submissions API (`data.sec.gov/submissions/CIK##########.json`) + EDGAR full-text search
      (`efts.sec.gov/LATEST/search-index?q=`), paginated. Emit Candidates (company + officers named in
      filings as decision-makers + filing-header business address/phone). Honest UA. Fixture-parse tested.
- [ ] **State SoS registry leg** — `lib/providers/sources/sos.ts`. A pluggable PER-STATE map (like
      county_arcgis's per-county map) starting with 2-3 states that publish genuinely FREE open-data /
      bulk business-registry endpoints (research which; Socrata/data.gov-hosted registries are the
      cleanest). Paginate. Mark states with no contact fields as enrichment-only. Fixture-parse tested.
- [ ] **domainindex leg (crt.sh)** — `lib/providers/sources/domainindex.ts`. Keyless. Query crt.sh
      (Certificate Transparency, free JSON) by industry/keyword to enumerate company domains, dedupe to
      registrable domain, hand each to the existing `crawlSite()` for contact extraction. Paginated/bounded.
- [ ] **Hosting/tech enrichment ("who-uses-datacenter")** — `lib/providers/enrich/hosting.ts`. Keyless.
      Given a lead domain, enrich firmographics via DNS + response-header/HTML fingerprint (datacenter/host,
      obvious tech markers) — no paid BuiltWith. Attaches to a lead; never blocks it. Fixture tested.
- [ ] **Google Maps new-openings leg** — `lib/providers/sources/maps.ts`. HONEST ToS note in the file
      header (scraping Google Maps is ToS-gray). Prefer OSM `opening_date`/recent-node heuristics first;
      the Maps path is best-effort, robots-respecting, politeness-bounded, and DEGRADES to `[]` on block —
      never throws, never retries aggressively. Ultron gates this leg specifically.
- [ ] **Cross-run dedupe** — a stable lead key (org_id + lower(company) + registrable domain). Add a
      Supabase unique index (new migration `000X_lead_dedupe.sql`, mirror existing RLS/index style) AND a
      pre-insert existence check in `app/api/enrich` persist so re-runs accumulate toward 50k without dupes.
- [ ] **Autonomous batch engine** — `app/api/enrich/batch/route.ts` + `scripts/loop.ts`. A segment queue
      (`config/segments.ts` = industry x location x source combos) the driver walks with NO human input:
      per-segment enrich run -> verify -> dedupe -> persist -> advance; tracks progress vs `BRAND.monthlyQuota`
      (50k); resumable + idempotent (persists a cursor); bounded per run. Add an npm script `loop`. The
      driver must run headless start-to-finish on the local backend in the gate.
- [ ] **Google Sheet export** — `app/api/leads/export/sheets/route.ts`. Reads `SHEETS_WEBHOOK_URL`
      (Apps Script web-app), POSTs new/verified rows (chunked, reuse `store.exportCsv`/`store.query`) via
      `safeFetch`. When the env var is UNSET it returns `200 {mode:"dry-run", rows:N}` (exercises the
      row-build path safely — the gate hits this path). `scripts/loop.ts` calls it after each batch.
      Ship `docs/APPS_SCRIPT.gs` (the paste-ready Apps Script) + a one-paragraph setup note in README.
- [ ] **Offline verifier** — `scripts/rev-sources-check.ts` (mirror `scripts/ssrf-check.ts`): asserts each
      new leg's PARSER against a bundled fixture (no network), the dedupe key is stable, the batch segment
      walker advances + respects quota, and the sheets route builds a correct dry-run payload. This is what
      the gate runs — it must exit 0. NO network in this test.
- [ ] **Ultron audit** — every new outbound surface (EDGAR, SoS, crt.sh, hosting DNS/headers, Maps) +
      the Sheets egress reviewed for SSRF/leak; the new persist/dedupe path re-checked against RLS. Verdict
      GO recorded in a brief under `wiki/raw/agents/ultron/`. (Ultron = `verify` agent; this box is the gate's
      security sign-off, and IS loopable — Ultron runs it, not Kenneth.)

## Kenneth's hands — NOT loopable (plain bullets so they never gate; do NOT make these checkboxes)
- Deploy the Apps Script from `docs/APPS_SCRIPT.gs` as a Google Sheets-bound web app, then set
  `SHEETS_WEBHOOK_URL` in the app env to go from dry-run to a live Sheet. (~5 min. Code is done without it.)
- Optionally provision the free Supabase cloud project + auth to persist real leads at production
  volume. The local seeded backend proves the whole loop; cloud is the volume upgrade.
- Optional single paid key later (Twilio) upgrades phone-`verified` only — the seam is kept; the loop
  does not depend on it.
