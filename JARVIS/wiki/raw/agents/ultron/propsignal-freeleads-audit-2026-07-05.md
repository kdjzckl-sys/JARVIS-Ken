---
agent: ultron
mode: audit
surface: propsignal
date: 2026-07-05
scope: four new keyless connectors on feat/free-leads-and-ui — county_arcgis (5 counties), socrata (3 datasets), census_acs enricher, fred enricher. SSRF safety, untrusted-response injection, secrets hygiene, pipeline isolation.
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 3
vision_topics: 0
top_finding: Clean. No blocker findings. Three P3 hygiene notes; none gate the deploy.
---

# PropSignal: keyless connectors security audit — 2026-07-05

## Scope

**In scope:**
- `connectors/county_arcgis.py` — 5-county ArcGIS parcel discovery (maricopa_az, pima_az, king_wa, harris_tx, miami_dade_fl)
- `connectors/socrata.py` — 3-dataset Socrata distress discovery (chicago_vacant_buildings, nyc_hpd_violations, phila_li_violations)
- `connectors/census_acs.py` — Census ACS state-level enricher (keyless)
- `connectors/fred.py` — FRED macro enricher (keyless-degradable)
- `connectors/base.py` sanitization layer — `_sanitize_text()`, `RawLead.__post_init__`
- `connectors/registry.py` — registration and enricher-exclusion logic
- `discovery_planner.py` — enricher-only exclusion at the planning layer
- `agents/discover.py` — pipeline wiring
- `ingest.py` — dedup, RentCast gate, org-scoped Supabase insert
- `scripts/test_keyless_connectors.py` and `scripts/test_raw_lead_sanitization.py`

**Not in scope for this pass:**
- Live RentCast gate behavior for ArcGIS/Socrata leads (requires live key and production run)
- Supabase RLS policies on `leads`/`lead_signals` tables (audited and confirmed correct in prior passes; not re-flagged)
- `skip_mls_check` flag DB-level access control (existing discovery job auth model, outside this connector gate)
- Web frontend changes on this branch

**Access used:** Read-only codebase read on branch `feat/free-leads-and-ui` via absolute path. No credentials consumed.

## Threat model

This surface has no novel threat class introduced by the keyless connectors — the threat model is the same as prior PropSignal audits. At this stage the realistic adversaries are:

1. **Hostile external API response.** A county GIS server or Socrata portal returns a malformed or adversarially crafted property record that attempts prompt injection into downstream LLM calls (the `agent.llm_search` path) or type confusion into the scoring engine.
2. **SSRF via redirect.** A trusted API endpoint issues an unexpected redirect that lands an internal httpx call against the AWS metadata service or a localhost control plane.
3. **Secret leakage.** An optional API key makes it into git history, a log line, or a response body.
4. **Enricher-as-discovery source.** An enricher connector (`census_acs`, `fred`) is selected as a discovery source, pollutes the RentCast gate, or opens a Supabase write path it shouldn't have.

Nation-state and supply-chain attacks on the government API domains (api.census.gov, api.stlouisfed.org) are out of scope for a solo-founder threat model.

## Findings

### P0 — fix before next deploy

None.

### P1 — fix this week

None.

### P2 — fix this month

None.

### P3 — backlog

#### [P3-1] `follow_redirects=True` in census_acs.py and fred.py

- **Where:** `connectors/census_acs.py:208` (`_fetch_context`), `connectors/fred.py:92` (`_fetch_series`)
- **What:** Both enricher connectors pass `follow_redirects=True` to `httpx.get()`. The discovery connectors (`county_arcgis.py`, `socrata.py`) do not set this flag, inheriting httpx's default of `follow_redirects=False`.
- **Why it matters:** `follow_redirects=True` is the correct setting only when redirect-following is semantically required. For government data APIs (api.census.gov, api.stlouisfed.org), the practical SSRF risk is extremely low: a redirect-to-internal-target attack would require the government API to issue a redirect response pointing at an internal endpoint. In practice this cannot happen. This is a hygiene note, not a live exploit path.
- **Fix:** Change both calls to `follow_redirects=False`. If either API ever requires redirect-following in production (unlikely), restore it with a comment explaining why.
  ```python
  # census_acs.py _fetch_context():
  r = httpx.get(_ACS_URL, params=params, timeout=TIMEOUT, follow_redirects=False)
  # fred.py _fetch_series():
  r = httpx.get(_FRED_BASE, params=params, timeout=TIMEOUT, follow_redirects=False)
  ```
- **Effort:** XS

#### [P3-2] FRED API key could appear in exception log strings on HTTP error

- **Where:** `connectors/fred.py:95` — `logger.error("fred._fetch_series(%r) failed: %s", series_id, str(e)[:200])`
- **What:** The FRED API receives the API key as a URL query param (`api_key=<key>`) per their documented API design. When httpx raises an HTTPStatusError on a 4xx/5xx response, `str(e)` includes the request URL, which contains the key. The 200-char truncation reduces (but does not eliminate) the probability that the key survives in the log line, depending on URL length.
- **Why it matters:** `FRED_API_KEY` is a free optional key. If it leaks into logs it doesn't unlock any partner-grade capabilities, and it's absent by default. Impact is low. This is endemic to the FRED API's key-in-query-param design — PropSignal cannot change that.
- **Fix (XS):** Catch the specific httpx.HTTPStatusError before the broad except and log only the status code, not the full exception string.
  ```python
  except httpx.HTTPStatusError as http_err:
      logger.error("fred._fetch_series(%r) HTTP %s", series_id, http_err.response.status_code)
      return None
  except Exception as e:
      logger.error("fred._fetch_series(%r) failed: %s", series_id, str(e)[:200])
      return None
  ```
- **Effort:** XS

#### [P3-3] maricopa_az (original county) absent from offline fixture test suite

- **Where:** `scripts/test_keyless_connectors.py` — `NEW_COUNTIES = ("pima_az", "king_wa", "harris_tx", "miami_dade_fl")`. The original county `maricopa_az` is only covered by the optional live probe, not the offline fixture branch.
- **What:** If maricopa_az's `_row_to_lead` mapping breaks (e.g., a field rename), the offline gate passes and only the live probe (which never fails CI) catches it.
- **Why it matters:** Low impact — maricopa_az was previously tested and is the most-exercised county. The offline gap means a field rename would be caught only on the next live probe run, not on the gate itself.
- **Fix:** Add a `scripts/fixtures/county_arcgis/maricopa_az.json` fixture (pull one real row from the live endpoint, save it) and add `maricopa_az` to `NEW_COUNTIES` in the test.
- **Effort:** S

## Detailed findings per connector

### county_arcgis.py

**SSRF:** Zero exposure. The outbound URL is always `cfg["url"]` where `cfg` is the value of `_COUNTIES.get(ckey)`. The `county` parameter from callers is only used as a dict lookup key — if not found in `_COUNTIES`, the function returns `[]` without making any HTTP call. No user-supplied string is ever interpolated into a URL or hostname.

**SQL injection (ArcGIS WHERE clause):** The `_lit()` function correctly doubles single-quotes and caps to 120 chars before interpolation. The field names in the WHERE clause (`cfg['city_field']`, `f['owner_name']`) come exclusively from the hardcoded `_COUNTIES` dict — they are not user-controllable. The `city` and `owner_name` criteria are operator-supplied (stored in `discovery_jobs.criteria` in the DB), not end-user web inputs. `_lit()` adequately defangs them regardless.

**Response injection:** All text fields flow through `RawLead.__post_init__` which applies `_sanitize_text()`. The `raw_metadata["mailing_address"]` field is also explicitly wrapped in `_sanitize_text()` before storage. No string from the ArcGIS response escapes the sanitization boundary.

**Secrets:** Keyless. `is_configured()` always returns True. No token is sent. Clean.

### socrata.py

**SSRF:** Zero exposure. The URL is always `_SOCRATA_BASE.format(domain=cfg["domain"], dataset_id=cfg["dataset_id"])` where both values come from the hardcoded `_DATASETS` dict. The `dataset` parameter is only a dict lookup key.

**Response injection:** `rows = r.json(); if not isinstance(rows, list): return []` is the correct shape check. Each row is passed to `_row_to_lead()` which constructs the address from column values (`raw_addr`, `cfg['city']`, `cfg['state']`, `zip_val`). Note that `cfg['city']` and `cfg['state']` are hardcoded — only `raw_addr` and `zip_val` are API-derived, and both flow into `RawLead(property_address=address)` which sanitizes via `__post_init__`. The `raw_metadata["raw_address"]` field is also explicitly passed through `_sanitize_text()`.

**Secrets:** `SOCRATA_APP_TOKEN` is read via `os.environ.get("SOCRATA_APP_TOKEN") or None`. If present, it's added only as an `X-App-Token` request header — never logged. If absent, the header is omitted and the connector operates keyless. Clean.

### census_acs.py

**SSRF:** Zero exposure. URL is the hardcoded string `_ACS_URL`. The `state` parameter maps through `_STATE_FIPS.get(state.upper().strip())` — any state abbreviation not in the hardcoded dict returns `None` immediately with no HTTP call. The FIPS code (a 2-digit string from the hardcoded dict) is passed as a query param value, not as part of the URL path or host.

**Response injection:** The Census ACS response is an array-of-arrays. Values are parsed numerically via `_safe_int()`. The only string that enters the data model is `state_name` (e.g., `"Arizona"`), which is attached to `lead.raw_metadata["census_context"]["state_name"]`. This string is not passed through `_sanitize_text()`, but it is also not inserted into Supabase — `raw_metadata` is absent from `_insert_lead()`'s `record` dict. It does not reach the LLM agent's prompt either (agent.py's llm_search uses `property_address` and `owner_name`, not `raw_metadata`). No injection surface exists for this field.

**Enricher isolation:** `discover()` explicitly returns `[]`. The connector is listed in `_ENRICHER_ONLY` in `discovery_planner.py` and excluded from source selection. Session-level `_CONTEXT_CACHE` is keyed by state abbreviation — no cross-request contamination in a single-process FastAPI deployment.

**Secrets:** `CENSUS_API_KEY` read via `os.environ.get("CENSUS_API_KEY") or None`. If present, appended as a query param. If absent, omitted — connector operates keyless. Never logged. Clean.

### fred.py

**SSRF:** Zero exposure. URL is the hardcoded string `_FRED_BASE`. Series IDs are the hardcoded strings `"MORTGAGE30US"` and `"FEDFUNDS"` — not user-supplied. API key is from env, never from user input.

**Response injection:** `_parse_fred_response()` extracts a single float from `observations[0]["value"]` with explicit handling of the FRED `.` missing-value sentinel. Only numeric data enters the enrichment path. `fred_market_points` (int) and `fred_context` (dict of floats and bools) are attached to `raw_metadata` — not stored in Supabase, not passed to the LLM.

**Keyless-degradable behavior:** When `FRED_API_KEY` is absent, `_fetch_context()` returns `None` immediately — no HTTP call is made. `enrich()` attaches `fred_market_points=0` and `fred_context.degraded=True`. The system never blocks on the missing key. Clean.

**Enricher isolation:** `discover()` explicitly returns `[]`. Listed in `_ENRICHER_ONLY`. Session-level `_CONTEXT_CACHE` with a single sentinel key — no cross-request leak.

**P3-2 note above applies here:** The `api_key` query param could appear in error log strings on HTTP 4xx/5xx responses.

## Pipeline isolation verification

New discovery connectors (`county_arcgis`, `socrata`) implement `discover() → list[RawLead]`. This is the same interface as all existing connectors. The full ingest pipeline is applied identically:

1. `db._require_org_id()` fires before any DB read/write — fails closed if org_id is missing or empty.
2. `_existing_keys(org_id)` fetches only current-org APN/address pairs (`"org_id": f"eq.{org_id}"`).
3. APN dedup → normalized address dedup → RentCast `check_exclusion()` gate.
4. `_insert_lead()` writes only to the current org's row with an explicit `org_id` field.

The enrichers (`census_acs`, `fred`) have no Supabase write path. Their data attaches to `RawLead.raw_metadata` in memory only. Confirmed that `raw_metadata` is absent from `_insert_lead()`'s `record` dict.

The `discovery_planner.py` `_ENRICHER_ONLY` set correctly excludes both enrichers from source selection. Even without this exclusion, `discover()` returning `[]` means `ingest_leads(candidates=[])` results in zero insertions — there is belt-and-suspenders enforcement.

## Sanitization boundary

`RawLead.__post_init__` is the single choke point. All four connectors construct `RawLead()` objects, which means sanitization fires at construction time regardless of which connector produced the data. The `test_raw_lead_sanitization.py` suite covers the full injection surface: control chars, whitespace, SYSTEM:/ASSISTANT:/IGNORE-PREVIOUS patterns, length clamping, type coercion. The `test_keyless_connectors.py` suite covers offline fixture parsing for all four connectors.

Confirmed that `test_raw_lead_sanitization.py` has not been modified on this branch (not in `git diff main..feat/free-leads-and-ui --name-only`). The sanitization tests are not regressed.

## Not checked

- Live RentCast gate behavior for ArcGIS/Socrata leads requires a live `RENTCAST_API_KEY` and a production run. The gate code is unmodified from the prior audited version; no regression risk.
- Supabase RLS policies were audited in prior passes and are unmodified on this branch. Not re-checked.
- `skip_mls_check` flag access control: this is a field on `discovery_jobs` rows in Supabase, protected by the existing org-scoped authz layer. Not re-audited here.
- GitHub Dependabot/code-scanning/secret-scanning alerts: the repo is under `Prop-Signal-AI/` and may not have GitHub Advanced Security enabled. Not checked.

## For Vision

No knowledge-gap topics emitted. All findings on this branch are correct implementations of patterns already in the codebase. No mental model is missing.

## Next pass

1. Apply `discovery_jobs` authz review: verify that `skip_mls_check=True` can only be set by an org admin, not a member. If it can be set via the web, an authenticated non-admin member could route connector leads around the RentCast gate.
2. Once the branch ships, run the live probe in `test_keyless_connectors.py` against all five ArcGIS counties to confirm live field-map accuracy (especially King WA and Harris TX — their FeatureServer URLs need a live GET to verify the column names haven't drifted from the fixture).
