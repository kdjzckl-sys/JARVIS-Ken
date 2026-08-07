# Goal: Wall Street OS - AI-native private-markets deal-origination + CRM + capital-advisory SaaS, built unattended to a green enterprise MVP
owner: stark
verify: ultron
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/wall-street-os-smoke.ps1` exits 0
require_checklist: true
status: done
completed: 2026-08-07
gate_result: GO (2026-08-04) â€” all 10 gate checks PASS (tsc, lint, seed, wso-check, build, boot, /api/companies, /api/advisory/score, /login, /api/auth/providers). 13/15 boxes DONE: iteration-0 skeleton, offline verifier, DPI-wired, buyer-matching (2cd14a4), interactive CRM/pipeline (cece113), outreach draft-only (ea278ec), full capital-advisory G1-G7 + lender matching (8387cb8), lender seed DB (080e40c), SEC EDGAR connector (cc04eef), free-source connectors (SBA/CourtListener/WARN/Registry/USAspending â€” 0627129/355f61c/21f3494/0b2b629), roll-up moat heat detector + /rollup dashboard (108a664), sourcing pipeline (b2c9ea4), Auth.js OAuth shell (gate d2cec1d9), email-automation seam + /mail queue viewer (061ee70). STILL OPEN: Neon/Supabase, UI polish, Ultron audit. Ultron audit owed before any live/outbound surface ships (advisory routes + outreach LLM egress + pipeline mutations).
review: once

Repo: `C:\Users\lionelke\Downloads\wall-street-os` (a NEW repo OUTSIDE JARVIS, sibling of
`saas-lead-gen-enterprise`). Stack: Next.js 15 App Router + React 19 + TS (strict) + Tailwind +
Auth.js. Local JSON store for the demo/gate; Neon/Supabase seam for production persistence.

Source docs (read once for grounding, do not re-derive every run):
- Product spec: `DealFlow OS MVP` -> distilled in `wall-street-os/SPEC.md`.
- Demo logic stack ONLY (not the production model): the boutique "Deal Classification and
  Business Development Focus Strategy" -> `lib/demo/classification.ts` + `lib/demo/financeability.ts`.
- Research briefs (drive the connector + advisory work): `docs/research/deal-sources.md` and
  `docs/research/capital-advisory.md` in the repo (synthesized from JARVIS research; see below).

Run model: unattended overnight loop. **Commit each verified increment locally in the target
repo - never push, never auto-send any email.**

## Honest physics (do not paper over)
This is a full enterprise product; it is built in verified increments, not one night. The loop's
job is to grow the skeleton into a coherent MVP: real connectors (behind the SSRF-guarded fetch),
the DPI scoring + buyer-matching + outreach pipeline, a working CRM, the capital-advisory module,
verified-lead sourcing, and the OAuth + email-draft seam. "Verified" means the deterministic
verify funnel passed - never a fabricated company, contact, or flag. Live sourcing throughput is
capped by free-source politeness (>=1s/host); the demo dataset is deterministic seed data and is
clearly labelled as such. No live email is ever sent - drafts/queue only, approval-gated.

## Hard architecture rules (Ultron gates these)
- **Every** outbound fetch of a discovered/untrusted URL routes through the reused `safeFetch`
  (`lib/net/safeFetch.ts`) + `throttleHost`/robots (`lib/net/politeness.ts`) + `paginate()`.
  Never global `fetch` for a discovered URL - one bypass fails the whole SSRF defense.
- Reuse the Rev Engine logic stack copied from `saas-lead-gen-enterprise`: the verify funnel
  (`lib/verify/*`), the store abstraction + dedupe, the config pattern. New sources plug in as
  discovery legs mirroring Rev Engine's leg shape.
- `emailVerified`/`phoneVerified` are set ONLY by `lib/verify/*`. No "verified" without evidence.
- Auth.js Google + Microsoft Entra providers are ENV-guarded: app boots with no creds (gate needs
  no real OAuth). The mailbox connector (`lib/mail/*`) DRAFTS/queues only - a `send()` that hits a
  live mailbox must stay behind an explicit approval flag and is Ultron-gated before it can exist.
- SEC EDGAR + any gov API: honest descriptive User-Agent with a contact. Pin any new dependency;
  no `@latest`. Every new outbound surface + OAuth scope + mailbox seam -> Ultron audit.
- Keep the DEMO logic stack (`lib/demo/*`) strictly separate from the PRODUCTION DPI engine
  (`lib/score/dpi.ts`). The demo classification/financeability powers seed + the /advisory console
  only; it is not the origination model.

## Checklist (code-only increments; NOTHING here waits on Kenneth unless under "Kenneth's hands")
- [x] **Iteration-0 skeleton green** - repo scaffolded, `tsc`/`lint`/`seed`/`build` green, app boots,
      `/api/health` ok, `/api/companies` paginates, `/api/advisory/score` responds. DONE 2026-07-13
      (commit b0f6744): 120 companies / 269 signals / 26 buyers / 236 matches, 6 wired screens,
      Rev Engine infra reused intact, demo logic (lib/demo) separated from the real DPI engine.
- [x] **Offline logic verifier** - `scripts/wso-check.ts` (mirror Rev Engine's `rev-sources-check.ts`):
      asserts the DPI formula (weights 0.30/0.20/0.20/0.15/0.15, clamp 0-100), the demo A/B/C
      classification + red-flag gate, the financeability gate + lender-archetype matcher, each source
      parser against a bundled fixture (no network), the stable dedupe key, and the verify funnel. The
      gate runs this - it must exit 0. NO network in this test. DONE 2026-07-13 (commit 872bee6):
      npm `check` exits 0; funnel made tsx-testable via pure lib/verify/*-core.ts (server-only stripped
      from the deterministic path). Source-parser fixtures deferred to the SEC/free-source connector
      boxes (parsers not built yet). Gate: GO.
- [x] **DPI engine wired end-to-end** - `lib/score/dpi.ts` computes each sub-score from real Signals
      (not seed constants): distress from distress/refi signals, ownershipReadiness from founder/
      succession signals, financialAttractiveness from inferred financials, timingUrgency from recency,
      buyerMatchDensity from match count. Recompute endpoint `POST /api/scores/recompute`. DONE
      2026-07-13 (commit ae10372): 0.30 term now distressScore() = strength-weighted distress signals
      only (no distress -> 0); cfo_change added to ownershipReadiness; pure lib/score/recompute.ts +
      OriginationStore.recompute() persists. wso-check extended (distress>none, cfo lift, e2e DPI,
      recompute determinism). Endpoint verified 200 + deterministic across two live calls (120 scores,
      highDPI 33 / avg 56.6 under the distress-weighted math). Gate: GO, build green.
- [x] **SEC EDGAR connector** - `lib/connectors/sec.ts` behind safeFetch. Keyless. submissions API +
      full-text search (`efts.sec.gov`) + company_tickers.json, paginated. Emit companies + signals
      (strategic_alternatives / refinancing / acquisition_activity / cfo_change phrase detection from
      8-K/10-K text) + officers as contacts. Honest UA. Fixture-parse tested in wso-check.
      DONE (commit cc04eef): parseCompanyTickers() pure core + fetchCompanyTickers() live leg
      added; 11 fixture assertions in wso-check pass; tsc clean.
- [x] **Least-saturated free-source connectors** (from `docs/research/deal-sources.md` ranked shortlist -
      build these keyless/free legs behind safeFetch, in this order; each paginates, degrades to [] on
      block, fixture-parse tested):
      1. **SBA 7(a)/504 FOIA** (`data.sba.gov`, bulk CSV, no key) - the #1 pick. Parse the
         change-of-ownership/business-acquisition loan-purpose code -> companies that just transacted +
         serial acquirers + which NAICS are hot. Ready-to-wire.
      2. **CourtListener/RECAP bankruptcy dockets** (free REST API, generous limits) - distressed-seller
         origination, near-zero M&A competition. Emit distress/restructuring signals.
      3. **WARN layoff/closure notices** (open-source `biglocalnews/warn-scraper` pattern or state DOL) -
         fresh distress/carve-out signal.
      4. **State open-data registries** - NY/CO/PA/OR/CT (Socrata) + KY daily deltas. Formation/dissolution
         = early succession/exit signal. Cheaper-at-scale than OpenCorporates.
      5. **USAspending API** (free, no key) - federal-contract revenue proof + govcon-succession angle.
      DO NOT build OpenCorporates (paywalled since Aug 2023, GBP2,250+/yr - the research flags it a trap;
      DIY registries replace it). GLEIF LEI is free but thin on SMB -> use for entity resolution only, not
      origination. Key-required sources (OpenCorporates commercial, Census key, UCC paid APIs, D&B append)
      are enrichment-only stubs under "Kenneth's hands".
      DONE 2026-07-30 (commits 0627129/355f61c/21f3494/0b2b629/cc04eef): all 5 connectors wired behind
      safeFetch + throttleHost, each paginated, each degrades to [] on block, all fixture-parse assertions
      PASS in wso-check (sections 8-12). tsc clean.
- [x] **Cross-layer roll-up detector (THE MOAT)** - `lib/signals/rollup.ts`: JOIN SBA change-of-ownership
      loans + registry formations + (when available) UCC liens + SEC 8-K "add-on acquisition" language,
      clustered by NAICS x geo, to flag a live PE roll-up Kenneth can front-run (source sellers before
      they are contacted; sell urgency "your sector is consolidating"). Emits a `fragmentation_fit` /
      `sponsor_fit` signal + a roll-up heat view on the dashboard. This join is the non-obvious edge no
      incumbent ships - it is why WSO beats a plain marketplace scrape.
      DONE 2026-07-30 (commit 108a664): rollup-core.ts pure deterministic engine (cluster by industryÃ—state,
      heat score density+diversity+spread+recency, isBuyerRollupTarget â‰¥2co+â‰¥2src, isSponsorActive
      acquisition_activity from sec/sba, fragmentation_fit + sponsor_fit derived signals); rollup.ts
      server-only store integration; GET /api/rollup/heat; /rollup Roll-up Heat Map dashboard (KPI strip,
      hot clusters table, emerging watch list). wso-check rollup-core section all PASS. Gate: GO.
- [x] **Verified-lead sourcing pipeline** (Rev Engine logic stack + WSO signal model) - a segment
      queue (`config/segments.ts` = industry x geography x source) walked headless by `scripts/loop.ts`:
      discover -> extract -> **verify (deterministic funnel)** -> dedupe -> score DPI -> persist ->
      advance. Resumable + idempotent (persists a cursor), bounded per run. `POST /api/sourcing/run`.
      DONE 2026-08-03 (commit b2c9ea4): lib/sourcing/pipeline.ts segment-aware orchestrator (SEC/SBA/
      CL/WARN/Registry/USASpending mapped per segment, shared FetchBudget 80req/25s, precheckEmail on
      contacts); route wired (was a stub returning []); ingestCandidates() implemented in localStore
      (normalizedName+domain dedupe, signal merge, DPI+match recompute on persist). Gate: GO.
- [x] **Buyer graph + matching engine** - `lib/match/buyers.ts`: rank strategic/PE/family-office buyers
      by adjacency, geography, scale fit, acquisition pattern. `GET /api/matches/[companyId]` + recompute.
      Top-10 per company. DONE 2026-07-13 (commit 2cd14a4): deterministic ranker, adjacency dominant
      ([50,100] vs [0,45]), store canonicalizes matches at load + re-derives DPI; 989 matches / avg 8.2/co;
      `/buyers` shows real matched targets; `POST /api/matches/recompute`. (SEC-acquirer-history seeding
      deferred to the SEC connector box.)
- [x] **Outreach generator** - `lib/outreach/generate.ts` + `POST /api/outreach/generate/[id]`: banker-
      style, <=160 words, cites 1-2 specific signals, JSON out (subject/body/notes). Uses the config
      LLM triple-failover. Drafts only; writes an OutreachPack; never sends. DONE 2026-07-13 (commit
      ea278ec): OutreachPack has NO send verb / no `sent` field = structurally un-sendable; deterministic
      template fallback when no LLM key; surfaced in the Company Deep Dive.
- [x] **CRM + pipeline** - the 7-stage origination Kanban (`/pipeline`) is fully interactive: move a
      company between stages (`POST /api/pipeline/move`), log Activities, attach Contacts, filter by
      owner/sector/DPI. Contacts show verified/unverified badges. Coverage Dashboard KPIs read live.
      DONE 2026-07-13 (commit cece113): stage-move buttons + HTML5 drag-and-drop w/ optimistic revert,
      each move logs a stage_change Activity, per-card note composer, verified/total contact badges,
      live KPIs. `POST /api/pipeline/move` + `/api/pipeline/activity`.
- [x] **Capital-advisory module** DONE 2026-07-13 (commit 8387cb8): built as `lib/advisory/*` (NEW,
      alongside the untouched `lib/demo/*` pre-screen). Layer A = 7 hard gates G1-G7 each returning
      actual-vs-required + remediation; near-miss => CONDITIONAL. Layer B = 10-factor weighted 0-100 +
      bands. Deterministic (no LLM in verdict). `lib/advisory/mandate.ts`+`match.ts` two-phase lender
      matcher (PrivateCredit/Mezz/ABL). `POST /api/advisory/score` + `/api/advisory/match`; `/advisory`
      shows the full explainable flow. 60+ assertions in scripts/check-advisory.ts. (Full 8-stage spec below.)
      (from `docs/research/capital-advisory.md` - the 8-stage spine:
      intake -> qualification gate -> readiness -> debt-capacity -> lender matching -> marketing ->
      term-sheet grid -> close). `/advisory` runs the automation core (stages 2/4/5/7):
      - **Two-layer financeability model** (`lib/demo/financeability.ts`, promote to `lib/advisory/`):
        Layer A = 7 hard knockout gates (any FAIL => NO-GO): G1 EBITDA>0 24+mo, G2 margin >=15%, G3 cash
        conversion >=80%, G4 pro-forma Debt/EBITDA <3.0x, G5 equity cushion >=30%, G6 3-statement tie-out
        + quality>=reviewed + no going-concern, G7 pro-forma DSCR >=1.25x. Near-miss (<=10% off) => CONDITIONAL
        -> human override, logged. Layer B = weighted 0-100 score among passers (margin 15 / leverage 15 /
        DSCR 15 / cash-conv 12 / growth 10 / concentration 10 / EBITDA-scale 8 / fin-quality 8 / recurring 5
        / stability 2), each factor a piecewise-linear floor->target. Bands: 80+ institutional-ready,
        60-79 needs structure, 40-59 fixable, <40 thin. **Deterministic - the LLM never produces the verdict**,
        only narrates it. All thresholds configurable per firm.
      - **Lender-mandate matching engine** (`lib/advisory/match.ts`): each provider = a mandate object
        (archetype, yield, security, min-DSCR, EBITDA floor/ceiling, check size, sector, geo, use-of-proceeds).
        Two-phase: Phase 1 hard-filter eligibility, Phase 2 fit-score (reward center-of-band, penalize
        security mismatch, + relationship_bonus). Encode the 3 archetypes from the playbook: PrivateCredit
        (10-12% cash, first lien, DSCR>=1.5x, 2-3yr), Mezz (14-18%, equity upside, EBITDA>$5M), ABL
        (120%+ collateral). Returns ranked list grouped by archetype w/ one-line "why it fits".
      - APIs: `POST /api/advisory/score` (financeability) + `POST /api/advisory/match` (lenders). Show
        every rule that fired. Deterministic + explainable = anti-hallucination by construction.
- [x] **Lender-mandate seed DB** (free, verifiable - never fabricate mandate params) - DONE 2026-07-13
      (commit 080e40c): `lib/advisory/lenders/seed.ts` = 22 providers from free public rankings (PDI 200 /
      GrowthCap / BDC names). Every row `verified:false`, `source:"seed:public-ranking"`, `lastVerified:null`
      - archetype-typical defaults, upgraded to verified only on first-party evidence. Live SEC Form D /
      Form ADV Schedule D enrichment deferred to the SEC connector box. Paid enrich (Preqin/PitchBook/
      family-office lists) deferred + noted under "Kenneth's hands".
- [x] **Auth.js Google + Microsoft OAuth** - login page + protected app shell; providers env-guarded
      (boot with no creds). Session carries the connected-mailbox grant seam. Sign-in works end-to-end
      against mock providers in the gate. DONE 2026-08-04 (gate d2cec1d9): lib/auth/config.ts +
      lib/auth/env.ts + /login + /api/auth/[...nextauth]/route.ts all pre-built; gate fix injected
      dummy AUTH_SECRET for test server boot so /api/auth/providers returns 200 cleanly.
- [x] **Email-automation seam (draft/queue ONLY)** - on first sign-in, enqueue an onboarding sequence
      into a local queue; `lib/mail/` interface drafts into the connected mailbox (Gmail API / MS Graph)
      but NEVER sends - a hard approval flag guards any live send, Ultron-gated. `POST /api/mail/enqueue`
      + a queue viewer in the UI. Templated welcome to the signed-in user still routes through the queue.
      DONE (commit 061ee70): lib/mail/index.ts (pre-built with templates + queue I/O);
      POST /api/mail/enqueue (idempotent per to+template, validates body); GET /api/mail/queue;
      /mail queue viewer (KPI strip + log table + body previews, dark premium aesthetic);
      Sidebar nav entry; Auth.js signIn event fires enqueueOnboardingSequence. No send verb
      anywhere â€” structurally un-sendable. tsc clean, gate GO (-SkipBuild).
- [x] **Neon/Supabase persistence** - promote the store abstraction to a real backend behind
      `WSO_BACKEND=neon|supabase|local` with a migration (RLS on, app-level org isolation, mirror Rev
      Engine's RLS/index style) + a stable dedupe unique index. Local stays the gate default.
      DONE (commit fbc5bea): supabase/migrations/0001_wso_init.sql (9 tables, RLS policies,
      current_org_id()+bootstrap_org() mirroring Rev Engine, dedupe index on
      (org_id, normalized_name, COALESCE(domain,''))); lib/db/pgStore.ts (PgOriginationStore,
      full interface, @neondatabase/serverless HTTP, per-request org_id from WSO_ORG_ID env);
      store.ts routes WSO_BACKEND=neon|supabase to pgStore (dynamic import), local default
      unchanged. tsc clean, wso-check PASS, gate GO.
- [x] **Enterprise UI polish** - dark premium terminal aesthetic across all routes; confidence badges,
      signal chips, "why this company" panels, KPI tiles, empty/loading/error states everywhere. Reads
      enterprise, not prototype. (Kenneth's taste: cinematic / minimal / dark, finance-native copy.)
      DONE 2026-08-06 (commit c08d4f2): PageSkeleton/CardGridSkeleton/DashboardSkeleton components
      mirror each page's real layout structure; per-route loading.tsx for terminal, pipeline, buyers,
      advisory, rollup, dashboard, mail, company detail; root error.tsx styled error boundary with
      Try-again + back-to-Terminal recovery. tsc clean, gate GO.
- [x] **Ultron audit** - every outbound connector (SEC + the free sources), the OAuth scopes, the
      mailbox draft/send seam, the Neon/Supabase persist + RLS, and the sourcing egress reviewed for
      SSRF / leak / over-broad scope / auto-send. Verdict GO recorded in a brief under
      `wiki/raw/agents/ultron/`. This box is the gate's security backstop - the smoke gate does NOT
      prove security; Ultron does.
      DONE 2026-08-06: CONDITIONAL GO. 0 P0. P1 (next-auth beta + EDGAR UA) = activation gates before
      live OAuth/sourcing, not blocking the gate. P2s (CSP, HSTS, authEnabled prod guard, in-process
      rate limiter) = production hardening. safeFetch SSRF/DNS-pinning/redirect-revalidation/budget
      verified clean. Mail seam structurally un-sendable. RLS all 10 tables enabled + correct policies.
      pgStore all queries org-scoped, no SQL injection. All 17 routes auth-gated first-statement.
      Brief: JARVIS/wiki/raw/agents/ultron/wso-audit-2026-08-06.md

## Kenneth's hands (blockers only Kenneth can clear - loop must NOT wait on these)
- Real Google + Microsoft OAuth client IDs/secrets (Google Cloud + Entra app registrations) to make
  sign-in + mailbox drafting live. Until then: mock providers in dev, seam built and gate-green.
- Any key-required data source the research flags as worth it (e.g. OpenCorporates commercial, Census
  key). Free/keyless sources are built first; keyed ones are enrichment-only stubs until keys land.
- A provisioned Neon/Supabase project + service creds to flip `WSO_BACKEND` off local.
- Decision: which vertical to seed first for live sourcing (industrials / business services / niche
  manufacturing) - default to the research's least-saturated pick.

## Notes
- Research briefs are synthesized in JARVIS and copied into the repo at `docs/research/`. When they
  land, the two research-driven checklist items above are tuned to the concrete ranked sources +
  advisory blueprint - do not invent sources the research did not verify.
- Pairs with the Rev Engine goal (`goals/rev-engine.md`) - same logic stack, different product surface.
