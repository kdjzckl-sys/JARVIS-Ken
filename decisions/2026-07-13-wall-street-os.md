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

---

## Retro 2026-08-16

**Scored 34 days after the call. First run of `board/ledger.ps1` surfaced it as UNSCORED.**

### What actually happened

The build shipped. 23 commits between 2026-07-13 and 2026-08-06, **17/17 checklist boxes
checked, zero unchecked**, goal retired to `goals/done/wall-street-os.md` on 08-07.

- All four free sourcing legs built (SBA 7(a)/504, CourtListener/RECAP, WARN, state SoS,
  USAspending) plus SEC EDGAR.
- The differentiator shipped: `108a664 feat(rollup): cross-layer roll-up heat detector` —
  the cross-layer JOIN this decision named as the one thing no incumbent ships.
- Capital-advisory two-layer financeability gate + lender-matching engine, lender DB seeded free.
- Auth.js OAuth, mail seam (structurally un-sendable — no `send()` verb exists), Neon/Supabase
  persistence behind `WSO_BACKEND`, enterprise UI polish.
- **Ultron audit 2026-08-06: verdict GO.** Not CONDITIONAL — the goal file recorded the
  intermediate CONDITIONAL GO and was never updated after P1-1 (EDGAR UA placeholder) was
  remediated in `6819c1d`. The audit brief's remediation summary is authoritative: *"verdict
  updated to GO."* All 17 routes `requireAuth()`, RLS on all 10 tables, `getScore()` org-filtered.

Cost discipline held: `maxUsd: 5`, `maxIters: 6`, `claude-sonnet-4-6`. Bursty cadence —
11 commits on day one, then 7 active days across the remaining 24.

### Did a change-our-mind trigger fire?

**No — and neither one *could* have.** This is the finding.

| Trigger | Status |
|---|---|
| Design partner wants a different wedge than roll-up front-running | **Untested.** No record of a boutique conversation since the call. |
| Free sources too thin at live volume, paid layer needed earlier | **Unfireable.** Live volume never happened. |

WSO has never been deployed. `.env.example` exists; there is no `.env`. `WSO_BACKEND` is still
local, `data/dataset.json` is seed data, and all four "Kenneth's hands" blockers from the goal
file remain open: OAuth client IDs, Neon/Supabase creds, keyed sources, and **which vertical to
seed first**.

Both triggers are market-facing. The decision wrote a scorecard that can only be read after
deployment, then the build finished and the deployment blockers were never cleared. **A decision
was live for 34 days with a scorecard structurally impossible to read.** That is a flaw in how
the decision was written, not in how it was executed.

### Score

**Right — on the question it actually decided.** "The call" chose loop-driven incremental build
over hand-building a 17-section spec. That is precisely what happened: 24 days, 17/17 boxes, a GO
audit, under a $5/iteration cap, without weeks of hand-building. Option 1 was rejected as "not
one-turn honest" and that judgement held.

**Too early to tell — on the question its triggers measure.** Whether WSO is the right product for
the right buyer is completely untested. The build bet and the product bet were bundled into one
decision, and only the build bet resolved.

**Gut calibration: unavailable.** The original records no Kenneth-gut vs JARVIS-gut split. Nothing
to score.

### Disposition — (c) too early, retro again

The build-method question is closed and answered right. The product question needs one input that
only Kenneth can give, and it is the cheapest of the four blockers: **which vertical to seed
first.** It gates live sourcing, which gates the volume test, which is the only thing that can fire
trigger 2. The other three blockers are procurement; this one is a call.

That vertical pick is a decision sitting inside a goal file's "Kenneth's hands" list — the exact
"undecided decision wearing a task's clothes" pattern in `board/BOARD.md` §8. It should go to
`/board`, not stay parked in a retired checklist.

**Kill condition:** WSO is still undeployed with no vertical picked and no live sourcing run
**Kill check:** 2026-09-30

If that condition is true on the check date, the honest read is that WSO is a finished product
with no buyer and no owner attention, and the call to build it should be superseded — not because
the build was wrong, but because shipping into a vacuum is a cost this decision never priced.

### Observations (not scored)

- `bin/loops/configs/wall-street-os.loop.json` still points `goalFile` at `goals/wall-street-os.md`,
  which moved to `goals/done/` on 08-07. Dangling reference; `JARVIS-Goal-Runner` is Ready.
- The Chairman's 2026-08-14 executive brief flagged `getScore()` cross-org leak, middleware-only
  auth on 19 routes, and the EDGAR placeholder as open, and that flag propagated into the
  2026-08-15 daily note. **All three were remediated on 08-06 in `6819c1d`.** The Chairman read the
  audit's findings section rather than its remediation summary. A stale security flag is worse than
  no flag — it spends attention on work already done.

## Retro 2026-08-17

**Not a re-score — a kill-condition state change, recorded the day after the first retro
because one of its three clauses cleared through work rather than through waiting.**

The 2026-08-16 kill condition reads: *still undeployed, no vertical picked, no live
sourcing run by 2026-09-30.* Status of each clause:

| Clause | State |
|---|---|
| No vertical picked | **Cleared.** Industrials, specifically NAICS 238xxx specialty trades. |
| No live sourcing run | **Unblocked, not yet run.** The SBA connector could not retrieve a row; it now does. |
| Still undeployed | **Open.** Blocked on credentials only Kenneth can issue. |

### What moved

Answering the vertical question required pulling the SBA 7(a) FOIA data, which exposed
that the connector meant to consume it was broken three ways — a dead CKAN API, a stale
dataset slug, and a filter on `LoanPurpose`, a column this dataset does not have. It had
returned zero rows since the build, and `wso-check` stayed green throughout because it
tested the parsers against invented fixtures.

That is the same failure as the [false-green gate] pattern, one layer out: **the gate
proved the code ran, not that the data arrived.** Fixed, plus a `scripts/sba-live-check.ts`
that hits the real source — the half a fixture-based gate structurally cannot cover.

Also found: four Ultron remediations from 2026-08-06 were applied to the working tree and
never staged, so commit `6819c1d` ("all findings resolved") did not contain them. They sat
uncommitted for 10 days while the audit brief carried `verdict: GO`. The load-bearing one
was `.gitignore` — `HEAD` ignored only `.env` and `.env*.local`, leaving `.env.production`
committable. Now merged.

Shipped on `master`: connector rewrite, stranded remediations, vertical research, per-lane
NAICS targeting, supply-weighted seed data. `tsc` clean, `wso-check` green, `next build`
green, live check green (24 of 134 real records in the Industrials lane, 17 in 238xxx).

### Still blocked on Kenneth — unchanged since 2026-07-13

1. Google + Microsoft OAuth client IDs (Cloud + Entra registrations under his identity)
2. A provisioned Neon/Supabase project + service creds to flip `WSO_BACKEND` off local
3. Any keyed data source worth paying for

**One audit claim remains open:** the 2026-08-06 remediation table states next-auth "ships
`^5.0.0` (stable track)". It does not — `beta.32` is still beta. That P1 is not closed.

**Kill condition and check date unchanged: 2026-09-30.** Two clauses moved on engineering;
the third needs an account, not a commit. If it is still undeployed then, the read stands —
a finished product with no buyer and no owner attention.
