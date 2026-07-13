# Decision: Build Wall Street OS as a loop-driven enterprise SaaS

Date: 2026-07-13
Status: active

## The call
Stand up **Wall Street OS** — an AI-native private-markets deal-origination + CRM + capital-advisory
platform (from the "DealFlow OS MVP" spec) — as a new product, built by an autonomous JARVIS build
loop rather than hand-built in one sitting.

## Options considered
1. Hand-build the whole spec now — rejected: 17-section spec, weeks of work; not one-turn honest.
2. Loop-driven incremental build (chosen) — scaffold a green-booting enterprise skeleton, encode the
   rest as a gated checklist the `stark` loop grows one verified increment at a time (like Rev Engine).
3. Fold into Auctus/PropSignal — rejected: different buyer (M&A boutiques / IB / PE), different data
   model; deserves its own repo + surface.

## What was decided
- **Repo:** `C:\Users\lionelke\Downloads\wall-street-os` (sibling of saas-lead-gen-enterprise, outside
  JARVIS). Next.js 15 + React 19 + TS + Tailwind + Auth.js; local JSON store for the gate, Neon/Supabase
  seam for prod.
- **Reuse the Rev Engine logic stack** (safeFetch SSRF guard, deterministic verify funnel, store/dedupe,
  triple-LLM-failover config) rather than reinventing — combined with WSO's own signal/DPI model.
- **Demo logic stack = the boutique "Deal Classification" doc ONLY** (A/B/C EBITDA tiers, red-flag gate,
  capital-advisory financeability model). Kept strictly separate from the production DPI engine.
- **Sourcing strategy (research-driven, free-first):** build SBA 7(a)/504 FOIA (change-of-ownership),
  CourtListener/RECAP bankruptcy, WARN, state open-data registries, USAspending. NOT OpenCorporates
  (paywalled). The differentiator is the **cross-layer JOIN** (SBA+registry+UCC+8-K) to front-run PE
  roll-ups — the one thing no incumbent (Grata, Cyndx, DealCloud, Axial, CAPX) ships.
- **Capital advisory** = deterministic 2-layer financeability gate + lender-mandate matching engine,
  lender DB seeded free from SEC Form D / Form ADV Schedule D / BDC filings. LLM narrates, never verdicts.
- **Verified leads only; email drafts never auto-send** (JARVIS hard rules). OAuth (Google + Microsoft)
  + mailbox drafting built as a seam, approval-gated, Ultron-audited before any live send can exist.

## Wiring
`goals/wall-street-os.md` (owner stark / verify ultron) + `bin/loops/configs/wall-street-os.loop.json`
+ `bin/loops/gates/wall-street-os-smoke.ps1`. Nightly JARVIS-Goal-Runner @02:00 drives it to green.

## What would change our mind
- If Kenneth's real design partner (the boutique) wants a different wedge than roll-up front-running.
- If the free public sources prove too thin at live volume and a paid layer (Grata/Preqin) is required
  earlier than planned.
