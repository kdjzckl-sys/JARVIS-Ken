# Goal: PropSignal pulls REAL leads from keyless public data + a redesigned premium UI
owner: stark
verify: ultron
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/propsignal-freeleads-smoke.ps1` exits 0
require_checklist: true
status: done
completed: 2026-07-08
review: once

Repo: `C:\Users\lionelke\Downloads\Prop-Signal-AI` (the DASH repo â€” NOT the space-name dead
Streamlit copy). Stack: Next.js 14 App Router (`web/`, the ONLY live UI â€” Streamlit is dead,
do not touch it) + FastAPI trigger layer (`api/main.py`, entry `_run_api.py`) + Supabase +
Python signal engine at root. Run: `start-local.ps1` (Next :3000 + uvicorn :8000). Backend
ALWAYS via `.venv\Scripts\python.exe`. This goal is DISTINCT from `propsignal-enterprise.md`
(that one = commercial shell). This one = (a) real leads from FREE keyless sources, (b) a
frontend/UI redo.

Run model: unattended overnight loop. **Commit each verified increment locally on a branch
`feat/free-leads-and-ui` in the target repo â€” never push, never auto-send.**

## Kenneth's decision (2026-07-05): KEYLESS public data ONLY
Fully free, zero signup, no paid tiers, no API keys. The connector seam is purpose-built for
this: implement `BaseConnector.discover(**criteria) -> list[RawLead]`, set `is_configured()`
to return True (keyless), register in `connectors/registry.py` (`secret_key=""`). Then
`discovery_planner.plan_discovery()` auto-selects it and `/leads/find` (preview) + `/discovery/run`
(ingest) pick it up with no API-layer change; `ingest.ingest_leads()` handles dedup + the
RentCast exclusion gate + scoring + Supabase insert. Reference implementation to copy:
`connectors/county_arcgis.py` (the proven $0/keyless Maricopa AZ ArcGIS connector). Where a
free source carries no listing status, mark it gate-degraded like county_arcgis does
(`discovery_planner._GATE_DEGRADED` + `api/main.py`).

## Hard rules (Ultron gates these)
- All new connector outbound fetches must be SSRF-safe and treat every partner response as
  UNTRUSTED (raw-lead sanitization already exists â€” `scripts/test_raw_lead_sanitization.py`; keep it green).
- Keyless means keyless: `is_configured()` returns True with NO env/secret. If a source offers an
  optional free app-token (e.g. Socrata) for higher limits, it stays OPTIONAL â€” absent token must
  still work. No checkbox here may depend on Kenneth adding anything.
- Do not regress the offline Python security suite or the existing RLS/org-isolation guarantees.

## Checklist (all code-only; NOTHING waits on Kenneth)
- [x] **County assessor/recorder ArcGIS â€” expand coverage** â€” add 3-5 more counties beyond Maricopa to
      `connectors/county_arcgis.py`'s `_COUNTIES` + `_FIELD_MAP` (research public ArcGIS parcel/recorder
      REST servers; each county is a bespoke field map). Keyless. `supported_counties()` reflects them.
      Fixture-parse tested in `scripts/test_keyless_connectors.py`.
      Done: Pima AZ, King WA, Harris TX, Miami-Dade FL added (5 total). test_keyless_connectors.py
      created; all 24 fixture assertions pass, exit 0. Branch: feat/free-leads-and-ui, commit cfb6d42.
- [x] **Socrata open-data connector** â€” `connectors/socrata.py` implementing `BaseConnector`. Keyless
      (optional `SOCRATA_APP_TOKEN` for higher rate only). Pull genuinely-free distress datasets published
      on Socrata/data.gov portals (foreclosure filings, tax-delinquency lists, code-violation / vacant-
      registry datasets â€” research which cities/counties publish them). Offset/limit PAGINATION. Register
      in registry.py (tier bronze, keyless). Gate-degraded (no MLS status). Fixture-parse tested.
      Done: 3 datasets (Chicago vacant buildings, NYC HPD violations, Philadelphia L&I violations).
      All 34 offline fixture assertions pass, exit 0. Registered + gate-degraded. Branch: feat/free-leads-and-ui, commit 04a124f.
- [x] **Census ACS context connector/enricher** â€” `connectors/census_acs.py` (keyless, api.census.gov ACS
      is free/keyless for modest use). Provides absentee/vacancy/tenure CONTEXT that feeds scoring, not a
      standalone discovery signal â€” wire as a scoring multiplier/enricher. Fixture tested.
      Done: CensusACS enricher with state-level vacancy+owner-occ rates â†’ market_points_from_context().
      is_configured()=True keyless; discover()=[]; enrich() attaches census_market_points+census_context
      to raw_metadata. Optional CENSUS_API_KEY for rate boost only. Registered in registry.py.
      9 offline fixture assertions pass, suite exits 0. Branch: feat/free-leads-and-ui, commit d042ddc.
- [x] **FRED market-context enricher** â€” keyless-degradable market multiplier (rates/housing series) feeding
      `scoring.py` urgency/market factors. If it needs a free FRED key it stays OPTIONAL (absent = neutral
      multiplier, never blocks). Fixture tested.
      Done: connectors/fred.py pulls MORTGAGE30US + FEDFUNDS; absent FRED_API_KEY -> fred_market_points=0
      (neutral, never blocks). market_multiplier_from_fred() delta -2 to +4 based on rate environment.
      Registered in registry.py (tier bronze, keyless-degradable). 13 new fixture assertions in
      test_keyless_connectors.py pass; full suite exits 0. Branch: feat/free-leads-and-ui, commit 0db3ae4.
- [x] **Wire real path end-to-end** â€” new connectors selectable by `discovery_planner`; `/leads/find` +
      `/discovery/run` return REAL rows from at least one keyless connector with no keys set; gate-degraded
      flags correct; `ingest` dedup (APN then normalized address) + RentCast gate + scoring + insert all run.
      Done: added _ENRICHER_ONLY={"census_acs","fred"} to discovery_planner so county_arcgis (keyless, real
      discover()) is picked over enricher-only connectors; gate_degraded in /partners + /discovery/run now
      driven by _GATE_DEGRADED (covers socrata too). Live verified: planner->county_arcgis; connector returns
      3 real rows zero-key; test_keyless_connectors.py exits 0 (56 assertions). Branch: feat/free-leads-and-ui,
      commit 0da7e43.
- [x] **Keyless-connector test** â€” `scripts/test_keyless_connectors.py`: for each new connector assert
      `is_configured()` is True with a clean env, and `.discover()` parses a bundled fixture into well-formed
      `RawLead`s. Deterministic + offline (an optional live probe may WARN, never FAIL). This is what the gate
      runs (step 8) â€” it must exit 0.
      Done: 56 offline fixture assertions pass, exit 0. All 4 connectors (county_arcgis, socrata, census_acs,
      fred) verified is_configured()=True with clean env; fixtures parse to well-formed RawLeads. Live probes
      warn-only as designed. Verified 2026-07-05.
- [x] **Frontend redo â€” /feed + /leads** â€” rework `web/app/(app)/feed/*` + `web/app/(app)/leads/*` to
      Kenneth's visual defaults: premium / cinematic / minimal, dark theme, ultra-concise finance-native copy,
      NO AI-slop. Keep the REAL `/leads/find` path (LeadFinder already uses it). Must `next build` green +
      typecheck + lint clean. (A smoke gate can't judge taste â€” build-green is the machine bar; Ultron/Kenneth
      eyeball the aesthetic.)
      Done: verbose lede â†’ inline 4-metric serif strip (active Â· Tier A Â· pipeline Â· win rate); cut
      patronising LeadFinder paragraph + trailing hint sentence; compressed all empty/error states to 1-liners;
      thinned SavedSearches footer. TypeScript clean + `next build` EXIT 0, 22 pages. Branch:
      feat/free-leads-and-ui, commit 53b3375.
- [x] **Frontend redo â€” shell + CRM/pipeline** â€” bring `RailNav`, `/crm`, `/leads/kanban` into one coherent
      premium system (spacing, type scale, motion restraint). Consistent tokens in `web/app/globals.css`.
      Build green.
      Done: CrmNav tab strip (Contacts/Pipeline/Integrations) added to /crm + /crm/pipeline. Fixed all
      white-bg dark-theme regressions (StageSelect, kanban tier badge). Aligned all hardcoded hex colors
      to token literals (PipelineBoard stageColor, kanban STAGE_COLOR/TIER_BAR, activity TONE map). Fixed
      RailNav --bg-elevâ†’var(--bg). Added .select-dark utility + a.tab display fix to globals.css. TypeScript
      clean + next build EXIT 0, 22 pages. Branch: feat/free-leads-and-ui, commit 1d064c5.
- [x] **Ultron audit** â€” new keyless connectors reviewed for SSRF + untrusted-response handling; no RLS/
      org-isolation regression; secrets clean. Verdict GO in a brief under `wiki/raw/agents/ultron/`.
      (Loopable â€” Ultron runs it.)
      Done: GO â€” 0 P0, 0 P1, 0 P2. Three P3 hygiene notes (follow_redirects=True on enrichers, FRED key
      in error log string, maricopa_az fixture gap) â€” none blocking. Brief at
      JARVIS/wiki/raw/agents/ultron/propsignal-freeleads-audit-2026-07-05.md. Verified 2026-07-05.

## Kenneth's hands â€” NOT loopable (plain bullets; do NOT make these checkboxes)
- Nothing is required for the keyless engine or the UI redo. Everything above ships $0, no signup.
- OPTIONAL later: a free Socrata app-token or free FRED key (higher rate limits only â€” the code
  works without them). Add to `.streamlit/secrets.toml` if you ever want the higher ceiling.
- OPTIONAL: run the live Supabase RLS suite against your project before any real deploy (needs your
  service_role key) â€” same standing caveat as propsignal-enterprise.
