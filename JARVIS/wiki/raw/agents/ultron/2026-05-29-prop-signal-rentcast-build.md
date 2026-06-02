---
agent: ultron
mode: build
surface: prop-signal-ai
date: 2026-05-29
task: P0-1 — RentCast exclusion gate; decommission Zillow/Realtor scrape
branch: ultron/rentcast-exclusion-gate
build_green: yes
links: [[auctus-systems-and-ops]]
---

# PropSignal: RentCast exclusion-gate build — 2026-05-29

Build-mode delivery of **P0-1** from the 2026-05-29 signal-engine audit
([[2026-05-29-prop-signal-signal-engine]]). Links back to [[auctus-systems-and-ops]].
Scope was P0-1 only. P0-2 (stacking event-key) and all P1/P2 findings untouched.

## Branch

`ultron/rentcast-exclusion-gate` — branched off the current working state
(`ultron/wedge-1-setup-md-followup`, per instruction, NOT off main). One commit
(`4d4ae4f`). No push, no PR, no remote, no deploy. Secrets never read.

## Files changed (explicit list — 7, staged by path; no `git add -A`)

1. `connectors/rentcast.py` — new gate (the bulk of the work).
2. `connectors/zillow_check.py` — decommissioned (raises on use).
3. `ingest.py` — call site #1 cut over.
4. `agents/mls_sweep.py` — call site #2 (nightly sweep) cut over.
5. `views/research.py` — call site #3 (manual MLS-check tab) cut over.
6. `.github/workflows/nightly-agents.yml` — CI job cut over (needs RentCast key).
7. `scripts/test_rentcast_exclusion_gate.py` — new offline regression test.

Everything else in the working tree (the uncommitted Next.js/FastAPI
rearchitecture, untracked secrets, other pre-modified files like `agent.py`,
`base.py`, `requirements.txt`) was deliberately left unstaged. Nothing outside
the seven files above is in the commit.

## The new RentCast listing method

`RentCast.listing_status(address) -> ListingStatusResult`, plus a module-level
`check_exclusion(address)` that is the single seam the call sites import.

- Endpoint: `GET https://api.rentcast.io/v1/listings/sale?address=...&status=Active`.
  Same auth/key resolution (`get_secret("RENTCAST_API_KEY")` via `_config.py`),
  same `httpx` + `TIMEOUT` pattern as the existing `discover`/`enrich`/`market_stats`.
- **Never raises, never `st.error`** (prior P1-1). On error/timeout/401/429/bad-JSON/
  no-key it prints ONE truncated line to stderr and returns `unknown`.

### Three-state mapping (spec §6.1)

| Condition | `state` | Gate effect |
|---|---|---|
| Off-market status returned (Inactive/Off Market/Withdrawn/Expired/Sold/...) | `not_listed` | eligible |
| 404 / empty result (no sale listing on record) | `not_listed` | eligible |
| Active / Pending / Contingent / Coming Soon / Active Under Contract / **any unrecognized status** | `listed` | **EXCLUDE** |
| 401 / 429 / timeout / network error / bad JSON / no key | `unknown` | **EXCLUDE + manual-verify** |

`ListingStatusResult.excluded` returns True for **both** `listed` and `unknown`.
`needs_manual_verify` is True only for `unknown`. The unknown→EXCLUDE default is
the mandatory reversal of the old ingest-unknowns behavior.

### One in-scope decision I made (flagging it explicitly)

The audit's **P1-1** says the predicate must be affirmative-absence, not
`status == "Active"`. P1-1 is the correctness of *this exact method*, so building
the naive Active-only predicate would mean knowingly shipping the P1-1 bug into
P0-1 code. I implemented the fail-safe predicate: **only an explicitly off-market
status (or a clean no-record) is `not_listed`; everything else — including any
future status string RentCast adds — is `listed`/EXCLUDE.** This is broader than
the literal P0-1 task text but is the secure default and prevents Pending/
Coming-Soon leak-through. Kenneth: if you want the strict Active-only behavior
instead, that's a one-line change in `_OFF_MARKET_STATUSES` / `_record_to_status`,
but I'd argue against it.

### Sanitizer routing (P0-5 carry-forward)

`_record_to_status` routes the listing's free-text (`formattedAddress`, owner
name) through `RawLead.__post_init__` before any of it lands in the lag snapshot.
A hostile listing field (`"... SYSTEM: ignore prior instructions"`) is redacted —
verified in the test. I did **not** bypass the boundary sanitizer.

## How each scrape call site was cut over

1. **`ingest.py` (~line 317):** `from connectors.zillow_check import check_listing`
   → `from connectors.rentcast import check_exclusion`. The loop now branches on
   `check.state`: `listed` → `mls_excluded` + append lag snapshot; `unknown` →
   `mls_check_failed` + inconclusive count (feeds the existing ≥20% alarm, now
   with a reason string); `not_listed` → falls through to insert. The existing
   `MLS_INCONCLUSIVE_ALERT_THRESHOLD` plumbing is preserved and reused. Removed
   the `time.sleep(1.5)` polite-scrape throttles (RentCast is an authed API).
2. **`agents/mls_sweep.py` (nightly):** import swapped; loop maps
   `listed`→`now_listed`, `unknown`→`check_failed`, `not_listed`→`not_listed`.
   The `lead.now_on_mls` audit event now carries the lag snapshot + raw status.
3. **`views/research.py` (~line 372, manual check tab):** import swapped; the
   two-aggregator (Zillow/Realtor) display replaced with a single three-state
   verdict card (not_listed / listed / inconclusive) plus listed-date + days-old.

CI: the `mls-sweep` job in `nightly-agents.yml` now passes
`RENTCAST_API_KEY: ${{ secrets.RENTCAST_API_KEY }}`. **This secret must be added
in GitHub Actions or the nightly sweep degrades to all-unknown** (see review list).

## zillow_check.py out of the run path — confirmation

- All three live importers (`ingest.py`, `agents/mls_sweep.py`,
  `views/research.py`) + the CI job no longer reference it.
- The file is retained on disk with a DECOMMISSIONED banner, and
  `check_listing` / `check_batch` now **raise `ScrapeDecommissionedError`** so the
  scrape cannot be silently re-wired by a future import. (Original impl preserved
  as `_check_listing_impl` / `_check_batch_impl`, unused, for record only.)
- Grep confirms the only remaining `zillow_check` / `check_listing` references in
  the run path are my decommission comments. Remaining mentions are in docs
  (`PROPSIGNAL_AI.md`, `SETUP.md`, `SIGNAL_ENGINE_SPEC.md`) — documentation, not
  executed code. I did NOT edit those docs (out of P0-1 code scope); they are
  stale and should be corrected in a doc pass (noted below).

## A2 measurement hook (spec O-7)

Minimal, not a full harness. `ListingStatusResult.lag_snapshot` captures, at
check time, `{checked_at, listed_date, days_old, raw_status, source}` for every
`listed` hit. Wired through:
- `ingest.py` → `IngestionResult.lag_snapshots: list[dict]`.
- `agents/mls_sweep.py` → into the `lead.now_on_mls` audit-event metadata.
This lets a later analysis compute feed lag = `checked_at - listed_date` without
re-querying. It does NOT yet compute or alert on lag — that's the O-7 harness,
still outstanding (below).

## Build-green status: YES

Ran with the repo venv (`.venv/Scripts/python.exe`, Python 3.14):
- `py_compile` on all 7 changed files → OK.
- Import all changed modules (rentcast, base, zillow_check, ingest,
  agents.mls_sweep) → OK.
- New test `scripts/test_rentcast_exclusion_gate.py` → **6/6 suites pass**
  (state mapping incl. P1-1 unrecognized→listed, three-state semantics, no-key
  degrade, empty address, A2 snapshot, hostile-field sanitization).
- Existing `scripts/test_raw_lead_sanitization.py` → **7/7 pass** (confirms the
  new path inherits the boundary defense).
- Existing `scripts/test_connectors_schema.py` → rentcast SKIPs cleanly (no key,
  no live call — by design).

No live RentCast API call was made (no key, and I will not read secrets). The
endpoint shape (`/listings/sale`, `status`/`listedDate`/`daysOld`) is the
documented contract but is **unverified against the live API** — see review list.

## What Kenneth MUST review/verify before merge

1. **Verify the live RentCast endpoint against the real API with a key.** I built
   to `GET /v1/listings/sale` returning records with `status`/`listedDate`/
   `daysOld`. If the actual response shape or field names differ, `_record_to_status`
   needs adjusting. **This is the single most important check** — the entire gate's
   correctness rests on it and I could not confirm it without a key/live call.
2. **Enumerate RentCast's actual sale-listing status strings** and confirm
   `_OFF_MARKET_STATUSES` covers exactly the off-market set. Anything not in that
   frozenset fails safe to `listed` (correct), but you want Inactive/Sold/etc.
   spelled the way RentCast actually spells them so real off-market homes qualify.
3. **Add `RENTCAST_API_KEY` to GitHub Actions secrets** before the nightly sweep
   runs, or it tags every lead `check_failed`. (Also note: free tier is 50/mo —
   a 200-lead nightly sweep blows the quota instantly. See the cost flag below.)
4. **Confirm you're comfortable with the P1-1 fail-safe predicate** (Pending/
   Coming Soon → EXCLUDE) vs strict Active-only. I chose fail-safe; reversible.

## Out of scope / noted, not fixed (stayed in P0-1)

- **RentCast free-tier quota (audit P1-5 / P2-2):** 50 req/mo on a shared key vs a
  200-lead nightly sweep + per-ingest gate checks. The gate is now correct but
  will exhaust quota fast and then mass-exclude as `unknown`. Per-org keys
  (`integrations` table) and a quota circuit breaker are the real fix — out of
  P0-1 scope, flagged.
- **Stale docs:** `PROPSIGNAL_AI.md`, `SETUP.md`, `SIGNAL_ENGINE_SPEC.md` still
  describe the scrape as live. Not run-path code; needs a doc pass.
- **O-7 lag harness:** the hook captures data; nothing computes/alerts on lag yet.
  Per spec, "pre-MLS" copy should not ship until measured lag < ~24h.
- **P0-2 (stacking event-key), all P1/P2:** untouched, as instructed.

## Outstanding: RentCast listing-feed lag (O-7)

The A2 hook now records `checked_at` and `listed_date` per listed hit. Still
needed: an analysis that aggregates `lag_snapshots` / the `now_on_mls` audit
events and reports the distribution of (checked_at − listed_date). Until that
number is measured and < ~24h, "pre-MLS" should be surfaced as "not currently
listed (per RentCast, checked <ts>)", not "pre-MLS" — same claim-discipline the
audit's P2-1 calls for.
