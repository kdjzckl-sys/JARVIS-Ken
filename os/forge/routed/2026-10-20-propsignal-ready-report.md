# ANVIL -> TORQUE: PropSignal "up and ready" readout

Date: 2026-10-20. Answers os/auctus/routed/2026-10-20-propsignal-ready.md. Facts below were measured today unless dated otherwise. No owner names or addresses appear in this file; they live only in gitignored CSVs inside the Prop-Signal-AI repo.

## Two corrections to the brief

- **027/028 are APPLIED** (2026-08-27, commits 3a94911/9d0683c). The "NOT applied" note is stale. What is actually unapplied: **029** (security) and **030** (signal provenance, uncommitted).
- **The web port is 3046, not 3000** (commit c06aa5c). The API is still on 8000 via `_run_api.py`.

## Where it stands (table 1)

| Check | State 2026-10-20 | Evidence |
|---|---|---|
| Supabase project | ACTIVE_HEALTHY, PG 17.6 | get_project |
| Stack boots | **NOT RUNNING, NOT BOOTED.** Nothing on :3046 or :8000 | Get-NetTCPConnection |
| Why not booted | Box has ~400 MB free RAM, commit 32.9/34.7 GB (95%), C: 1.4 GB free. Next dev + API need ~1+ GB. Booting would risk the live seats. | Win32_OperatingSystem |
| Can a user log in | **Unverified.** 2 auth users, last sign-in 2026-08-21 (60 days). 0 invitations ever minted. 0 real client orgs. | auth.users, invitations |
| Leads render with real scores | **52 leads; 44 are synthetic** (`seed_data.py`, `random.seed(42)`, 15 national counties, all 2026-08-21). **8 are real** (ACRIS Kings/Queens, 2026-08-25), with 0 phones. 0 A-tier. Nothing ingested in 56 days. | leads grouped by created_at/apn |
| Migrations | 001-028 applied. **029 NOT applied** (P1, below). **030 written, uncommitted, unapplied.** | catalog |
| **P1 open 54 days** | anon can EXECUTE `active_scoring_weights(uuid)` AND `signal_weight_defaults()`, so the scoring IP is readable pre-auth. | has_function_privilege = true, both |
| ACRIS (NYC, keyless) | **LIVE.** 90-day pull: 442 unique residential parcels (TODD 170, Life Estate 260, RTXL 12). 240-day RTXL: 45. JUDG returned 0 (judgment_unclassifiable). | certify_premls dry-run + rank script |
| NJ sheriff sales (keyless) | **Built and tested LIVE** (Bergen: 98 sales listed today). **Disabled on purpose.** It names foreclosure defendants beside their home addresses, and there is no Daniel's Law suppression list or takedown path. | env gate refused; correct |
| NYC HPD emergency-repair charges (keyless) | Built and tested LIVE (newest work order 2026-10-07). Uncommitted. | test_nyc_hpd_charges |
| Paid distress (ATTOM, PropertyRadar, BatchData, Probate) | Built, unkeyed | memory 08-27 |
| RentCast pre-MLS gate | **Window reset: 0/45 spent, 45 remaining.** Ledger present. | `python -m connectors.rentcast_budget` |
| Missing keys | SUPABASE_SERVICE_ROLE_KEY (so `/discovery/run` returns 503 and client provisioning can't run), HUD_API_TOKEN, FRED, CENSUS (all free) | memory 08-27; not re-checked |
| Uncommitted WIP since 2026-09-08 | 12 modified + 8 new files (NJ sheriff, NYC HPD, 030 provenance, SignalLedger UI). **All four suites pass today** (sheriff, HPD, provenance, migrations-parse 30/30). It sits on one box, unbacked. | git status + tests |

## "Up and ready" = demo-able to a real buyer this week

This is the shortest list. Items marked **K** are Kenneth-only.

1. **Apply the corrected 029** (the P1). ultron returned **HOLD on the original**: it revoked only anon and authenticated, but both functions are also executable through a **PUBLIC** grant, so 029 as written was a **no-op on `active_scoring_weights`** and only half-closed the defaults. ANVIL re-verified that with aclexplode and applied ultron's exact 2-line fix (`FROM PUBLIC, anon, authenticated`). The comment is corrected and migrations-parse passes 30/30. The file is uncommitted. With the fix in, the verdict is SHIP. Audit: os/forge/audits/2026-10-20-propsignal-029-gate.md. ultron confirmed no app call site, all 4 DB callers are SECURITY DEFINER (including `draw_exploration_batch`), no policy or view calls it, and login (`domain_allowed_for_any_org`) is untouched. **K**: apply it (the auto-mode classifier blocks the live write). Afterward `has_function_privilege` must be false for anon and authenticated on both functions. P3 follow-up: pin `search_path` on `domain_allowed_for_any_org`.
2. **Free ~1.5 GB RAM, then boot and smoke.** **K**: which apps or seats to close is his call. After that, ANVIL runs `bin/loops/gates/propsignal-smoke.ps1` (typecheck, lint, vitest, build, healthz, offline security suite).
3. **Log in once as the demo user** and confirm `/feed` renders. **K** (holds the password).
4. **Replace the synthetic demo book with real leads.** A buyer who sees random phones scattered over 15 states is a credibility kill. The path is to certify the 45 RTXL parcels against RentCast (exactly the 45 free checks) and ingest them into the demo org so `compute_lead_score` scores them live. This needs SUPABASE_SERVICE_ROLE_KEY as an env var. **K**: paste the key from Supabase dashboard -> Settings -> API.
5. **Commit the 09-08 WIP to a branch** so six weeks of work stops living on one disk. ANVIL can do this on Kenneth's word (local branch only, no merge, no push).

Out of "ready" on purpose: enabling NJ sheriff sales (that's a Daniel's Law / legal call and needs a suppression list first), and buying ATTOM.

## "10 leads for 2 people"

This waits on TORQUE's answer about which reading Kenneth meant.

- **If it means Auctus sales prospects** (people for Kenneth or a partner to call), that's TORQUE's lane (bmw -> dyno), not PropSignal. ANVIL does nothing there.
- **If it means PropSignal output** (20 distress leads, 10 each for two buyers), here is the honest state:
  - A zero-spend ranked pack of the top 40 real NYC parcels is staged at `Prop-Signal-AI/propsignal_candidates_2026-10-20.csv` (gitignored; owner name + mailing address on all 40, 36 absentee).
  - **None are MLS-certified yet.** Certifying 20 costs 20 of the 45 free RentCast checks: `python -m scripts.certify_premls --input propsignal_candidates_2026-10-20.csv --limit 20`. ANVIL held this until the reading is confirmed, so the month's quota isn't spent on the wrong question.
  - **"Able to close within a short amount of time" mostly isn't true of this pack.** 34 of the top 40 are Transfer-on-Death or Life Estate deeds. Those are estate-planning filings by a living owner, so they mean long horizon, not distress. The current `work_rank` scores them at 70, close to RTXL's 85, and that overstates them for a speed brief. The genuinely near-term signal NYC has is RTXL (estate tax lien released, so the heir is now free to sell): 12 in 90 days, 45 in 240. The fastest-closing signal in the whole stack is the NJ sheriff sale (an auction with a date on it), and it's disabled for the legal reason above.
  - **None carry a phone.** ACRIS records names and mailing addresses only. "Callable" needs skip tracing (BatchData, unkeyed) or mail.
  - The live `compute_lead_score` breakdown exists only after ingest (item 4). Until then, the only score on these rows is `work_rank` (signal base + absentee 10 + recency band). That's a triage rank, not the product score.
  - **So the fast, honest version is 20 RTXL estate-settled parcels, certified not-on-market, as a mail/door list. They are not 20 phone-ready motivated sellers.** That can be done today in one command once the reading is confirmed.

## What needs Kenneth (in order)

1. Which "10 leads for 2 people" did he mean, and who are the 2 people?
2. Apply the corrected 029: run `migrations/029_revoke_anon_scoring_weights.sql` in the Supabase SQL editor, or approve the prompt. Also, ultron was denied writing `areas/learning/security-ledger.md` and `areas/learning/vision/queue.md`. ANVIL won't write them on its behalf. The ledger line is in the audit brief.
3. Free RAM so the stack can boot.
4. Paste SUPABASE_SERVICE_ROLE_KEY as an env var (needed for ingest and client provisioning).
5. "Yes" to committing the 09-08 WIP to a local branch.
6. Later, a legal call: does NJ sheriff-sale data get a Daniel's Law suppression path, or stay off?
