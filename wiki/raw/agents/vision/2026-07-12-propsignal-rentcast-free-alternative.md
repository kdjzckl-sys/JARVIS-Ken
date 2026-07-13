---
title: "PropSignal — replacing paid RentCast with a FREE property-data path"
agent: vision
date: 2026-07-12
tags: [propsignal, connectors, property-data, rentcast, free-stack, keyless, njny]
entities: ["[[auctus-systems-and-ops]]", "[[jarvis]]"]
status: research-brief
---

# PropSignal: free replacement for the paid RentCast API

**Bottom line up front.** You can replace ~70% of what RentCast gives PropSignal with a free, mostly-keyless stack built on government parcel/tax data (NJ MOD-IV + NYS/NYC parcel feeds) for property details/owner, the Census Geocoder for address normalization, and Census ACS + HUD Small-Area FMR for coarse value/rent *benchmarks*. The remaining ~30% — a true per-property **AVM**, real **comps**, and (most important for PropSignal specifically) a **live listing feed** — **cannot be replicated for free.** Those are proprietary MLS-derived products. Be honest with yourself about that gap before ripping RentCast out.

One thing the code review surfaced that reframes the whole task: **in PropSignal today, RentCast's load-bearing job is the `listing_status` pre-MLS exclusion gate** (connectors/rentcast.py, `check_exclusion`), not AVM or discovery. That gate asks "is this address on the market right now?" and there is **no free real-time listing feed.** See §8 (the honest gap) — this is the decision that actually matters.

---

## 1. What RentCast provides today (the replacement target)

| RentCast capability | RentCast endpoint | Used in PropSignal? |
|---|---|---|
| Property details / characteristics | `/properties`, `/properties/random` | Yes — `discover()` |
| Property value estimate (AVM) | `/avm/value` | Yes — `enrich()` |
| Rent estimate (AVM) | `/avm/rent` | Available, light use |
| Sale/listing comps | inside AVM responses | No direct use |
| Address lookup / normalization | `/properties?address=` | Implicit |
| Owner info | `owner.names[]` on `/properties` | Yes — `_row_to_lead` |
| **Live listing status (on-market?)** | `/listings/sale` | **Yes — the P0-1 exclusion gate. This is the real dependency.** |
| Market stats (median price, DOM) | `/markets` | Yes — `market_stats()` |

RentCast free tier is real but tiny: **50 requests/month, $0, no credit card** (confirmed on rentcast.io/api). Paid starts at Foundation $74/mo → 1,000 req. 50/mo is a dev-test allowance, not a production path.

---

## 2. Ranked free / free-tier substitutes

Ranking = (coverage in NJ/NY) × (keyless or free-no-CC) × (data value to PropSignal) × (integration ease), penalized hard for ToS risk.

### TIER 1 — keyless government data, mirror the saas-lead-gen pattern (USE THESE)

**#1 — NJ MOD-IV + Parcels Composite (NJGIN Open Data / ArcGIS REST)** ★ best NJ source
- **Provides:** property details/characteristics (year built, land/improvement value, property class, lot size, building description), **assessed value** and **last sale price/date** (proxy for value), APN, address. Statewide NJ.
- **Auth:** keyless. Public ArcGIS REST FeatureServer — query with `?where=...&outFields=*&f=json`, same shape as the county ArcGIS sourcing already proven in saas-lead-gen-enterprise.
- **Rate limits:** standard ArcGIS Online throttling; be polite (reuse the per-host throttle). Bulk FGDB/SHP download also available (annual refresh) if you want a local table instead of live queries.
- **Coverage:** all 21 NJ counties, statewide, refreshed annually (previous-year MOD-IV lands late spring/early summer).
- **ToS/legality:** fully open public records. Clean.
- **⚠ Critical caveat:** the statewide **Composite `OWNER_NAME` field is REDACTED per Daniel's Law** for public web access. So the composite gives you *everything but the owner name*. Owner name in NJ has to come from county-level assessor portals (Monmouth OPRS, Vital Communications/ADP tax systems) which are per-county and mostly scrape-gray — not a clean statewide API. **This is the NJ owner-info gap.** The raw MOD-IV tax-list download (not the geo composite) historically carried owner names; verify current redaction state of the flat MOD-IV list before relying on it.
- **Integration difficulty:** LOW. It's an httpx GET returning JSON, maps straight onto `RawLead`.

**#2 — NYC PLUTO + ACRIS (NYC Open Data / Socrata SODA API)** ★ best NYC source
- **Provides:** PLUTO = 70+ fields of property characteristics (lot, bldg area, year built, units, assessed value, land use, **OwnerName** — NOT redacted for NYC), zoning. ACRIS = deed/mortgage records → sale price/date + **party (owner/buyer) names**. Covers all 5 boroughs.
- **Auth:** keyless for low volume; a free **Socrata app token** (no CC) lifts throttling. SODA REST + SoQL (`$where`, `$select`, `$limit`).
- **Rate limits:** generous with app token; be polite without one.
- **Coverage:** NYC only (5 boroughs). For NY *State* outside the city, see #3.
- **ToS/legality:** open public data. Clean. ACRIS party names are public record.
- **Integration difficulty:** LOW. JSON REST, well-documented.

**#3 — NYS Statewide Tax Parcels (NYS GIS Clearinghouse / ORPTS)** — rest of NY State
- **Provides:** parcel geometry + ORPTS assessment attributes (assessed value, property class, sale price where populated) from the annual assessment roll.
- **Auth:** keyless ArcGIS REST + bulk FGDB download.
- **Rate limits:** ArcGIS throttling; polite pacing.
- **Coverage:** ~38 of 62 NY counties consented to public redistribution; the rest must be pulled from the county directly. Updated **annually**.
- **ToS:** open. Clean.
- **Integration difficulty:** LOW–MED (coverage gaps mean per-county fallback logic).

**#4 — US Census Geocoder** ★ replaces RentCast address normalization
- **Provides:** address normalization/standardization + lat/long + census tract/block assignment (the tract key you need to join ACS below). Single or batch (up to 10,000 addresses).
- **Auth:** **keyless, no CC.** REST.
- **Rate limits:** generous; batch endpoint for bulk.
- **Coverage:** all US incl NJ/NY.
- **ToS:** open. Clean.
- **Integration difficulty:** LOW. This is a direct 1:1 replacement for RentCast's address lookup and unlocks every ACS/HUD join.

**#5 — US Census ACS (5-year) — coarse value & rent benchmark**
- **Provides:** `B25077_001E` median home **value** and `B25064_001E` median **gross rent**, per census tract/block-group. This is your free stand-in for the value/rent *estimate* — but it's an **area median, not a per-property AVM.**
- **Auth:** free API key (email signup, no CC); works keyless at very low volume.
- **Rate limits:** generous.
- **Coverage:** all US, tract-level.
- **ToS:** open.
- **Integration difficulty:** LOW. Geocode → tract → ACS lookup.

**#6 — HUD Small-Area Fair Market Rents (SAFMR) API** — zip-level rent benchmark
- **Provides:** HUD's fair-market rent by bedroom count, at **ZIP level** (SAFMR) — a better-than-ACS rent benchmark for a specific address's area.
- **Auth:** free bearer token (HUD developer portal, no CC). 60 queries/min.
- **Rate limits:** 60/min.
- **Coverage:** all US; ZIP-level via SAFMR (needs the ZIP↔FMR-area crosswalk HUD publishes).
- **ToS:** open government data.
- **Integration difficulty:** LOW–MED (token + crosswalk step).

**#7 — OpenAddresses** — bulk address/parcel backfill
- **Provides:** openly-licensed bulk address points (and some parcel data) aggregated from the same gov portals; good for offline normalization / coverage backfill.
- **Auth:** keyless bulk download.
- **Coverage:** strong US incl NJ/NY (it's literally re-publishing the county/state feeds).
- **ToS:** open, attribution.
- **Integration difficulty:** MED (it's bulk files, not a live API — you'd load into your own store).

### TIER 2 — free tiers that need a key (usable, watch the ceiling)

**#8 — Realie.ai** — closest thing to a free RentCast-shaped API
- **Provides:** nationwide tax/deed/mortgage/foreclosure/parcel + ownership across 3,100+ counties, 100 parcels/request, same endpoints on every tier.
- **Auth:** API key required, and the **free tier requires a card on file** (to cover overage) — so it fails your "free-no-CC" preference. Paid from $50/mo.
- **Coverage:** national incl NJ/NY.
- **ToS:** legit licensed data. Clean.
- **Integration difficulty:** LOW (REST, clean docs). Good $50 upgrade path if the free gov stack proves too coarse.

**#9 — RentCast's own free tier (50 req/mo, no CC)** — keep it as the exclusion-gate fallback
- Already integrated. Keep the key for the **listing_status gate specifically**, where nothing free replaces it (§8). 50/mo won't cover production volume but preserves the capability for spot checks.

**#10 — ATTOM Property API free trial**
- **Provides:** full RentCast-class data incl AVM + rental AVM.
- **Auth:** 30-day free trial, **no credit card** — but it's a *trial*, not a standing free tier. Estated (now ATTOM-owned) sandbox is free-but-tiny and being deprecated in 2026.
- **Use:** one-time evaluation / backfill, not a durable free path.

**#11 — Rentometer API free** — not viable for automation
- Free tier = **5 reports / 30 days**, API is credit-priced. Too small to matter for a pipeline.

### TIER 3 — DO NOT USE (ToS / legal risk — flagged honestly)

**#12 — Zillow / Realtor.com unofficial endpoints & scrapers (incl. Zestimate)** ❌
- Zillow's public API was retired in 2021. Scraping Zillow **violates its ToS** and carries CFAA + copyright exposure; Zillow actively deploys anti-bot and litigates. Third-party "Zillow APIs" (Zillapi, Apify actors, RapidAPI wrappers) are re-scrapes riding the same ToS violation — the risk is just laundered through a vendor. **Do not wire any of these into PropSignal.** This is the exact trap the codebase already backed out of once: the decommissioned `connectors/zillow_check.py` scrape was replaced by the RentCast listing gate precisely because the scrape violated ToS. Don't reintroduce it.

---

## 3. RentCast-field → free-source map

| RentCast field | Best free replacement | Quality vs RentCast |
|---|---|---|
| Property details/characteristics | NJ MOD-IV / NYC PLUTO / NYS parcels | ~Equal (gov is the *source* RentCast resells) |
| Address normalization | Census Geocoder | Equal, keyless |
| Owner info | NYC PLUTO+ACRIS (good); **NJ = redacted** (gap) | NYC equal, NJ worse |
| Value estimate (AVM) | Last sale price + assessed value + ACS tract median (+FHFA HPI adj) | **Much worse** — benchmark, not AVM |
| Rent estimate | HUD SAFMR (zip) + ACS median gross rent (tract) | **Much worse** — area benchmark, not per-unit |
| Comps | Parcel last-sale records within a geo radius (self-built) | **Much worse** — no MLS comps |
| Live listing status (on-market) | *(none free)* — keep RentCast free tier or ATTOM trial | **No free equivalent** |
| Market stats | Census ACS + build your own from parcel sales | ~Adequate |

---

## 4. RECOMMENDATION — the best free stack (a combination)

Mirror the saas-lead-gen keyless philosophy. Build a **`connectors/parcel_gov.py`** that fans out to native gov feeds, routed by state, all behind the existing SSRF-guarded fetch + per-host throttle:

1. **Details + owner + last-sale (value proxy):** NJ MOD-IV/Parcels Composite (ArcGIS REST) for NJ; NYC PLUTO + ACRIS (Socrata) for NYC; NYS Clearinghouse parcels for rest-of-NY. **Keyless.**
2. **Address normalization + tract key:** Census Geocoder. **Keyless.**
3. **Value estimate (coarse):** last sale price / assessed value from #1, contextualized by ACS `B25077` tract median; optionally age-adjust old sales with free FHFA HPI. Label it a **range/benchmark, never an "AVM."**
4. **Rent estimate (coarse):** HUD SAFMR (zip, free token) primary, ACS `B25064` (tract) fallback. Same labeling honesty.
5. **Owner-name NJ gap:** accept "owner unknown" from the gov path, or upgrade just that field to **Realie.ai free/$50** rather than paying full RentCast.
6. **Listing-status gate:** keep RentCast's **free 50/mo** key wired *only* for `check_exclusion`, with the existing "unknown → EXCLUDE" fail-closed default doing the heavy lifting when quota runs out. There is no free live-listing feed to replace it.

Net: **$0/mo covers details, owner (NYC), normalization, and coarse value/rent benchmarks.** The only things you'd ever pay for are a real AVM/comps or higher-volume owner/listing data — and PropSignal's design (a distress-signal exclusion pipeline, not a valuation product) mostly doesn't need a real AVM.

---

## 5. Integration note for the connectors layer (4-6 lines)

- Add `connectors/parcel_gov.py` implementing `BaseConnector`; `discover()` queries the state-routed ArcGIS/Socrata REST endpoints (NJ MOD-IV, NYC PLUTO/ACRIS, NYS parcels) and maps rows → `RawLead` (populate `apn` from the parcel ID — it's the real dedup key per P1-3).
- Route **every** outbound call through a shared SSRF-guarded `safe_fetch` + per-host throttle ported from saas-lead-gen-enterprise; all gov free-text (owner, address) still flows through the existing `RawLead.__post_init__` sanitizer, so prompt-injection defense is inherited unchanged.
- Add thin enrichers: `census.py` (geocode→tract→ACS value/rent) and `hud_fmr.py` (bearer token, zip SAFMR); set `source_confidence` LOW on ACS/FMR-derived `estimated_value` and store the raw benchmark in `raw_metadata` so scoring never mistakes a tract median for a per-property AVM.
- Keep `rentcast.py` in place for `check_exclusion` only (free 50/mo), preserving the "unknown → EXCLUDE" fail-closed contract; new gov connectors register alongside it, they don't replace the listing gate.
- All new keys server-side via `connectors/_config.get_secret`; version-pin nothing new that isn't a plain REST GET; gate the new module through Ultron before it lands (supply-chain review, same as any new source).

---

## 6. The honest gap (say it plainly to Kenneth)

Three things RentCast does that **no free stack can replicate**, in order of how much they hurt PropSignal:

1. **Live listing status (the actual dependency).** RentCast's `/listings/sale` feed powers PropSignal's pre-MLS exclusion gate — the one that keeps already-listed homes out of the "pre-MLS distressed" surface. That is an MLS-derived, near-real-time feed. Free gov parcel data is refreshed **annually** and has no on-market flag. There is **no free substitute.** Keep the RentCast free tier (or an ATTOM trial) for this one job, and lean on the existing fail-closed "unknown → exclude" default when quota is gone. If PropSignal ever needs this at volume, this is the line item worth paying for — not the AVM.
2. **A true AVM.** Zillow/RentCast AVMs are proprietary ML models over MLS + full transaction histories. Free = last sale price + assessed value + ACS/HPI context. That's a defensible *range*, not a per-property estimate. Don't ship it labeled "AVM."
3. **Real comps.** No free MLS = no real comp set. You can hand-build crude comps from parcel last-sale records in a radius, but it won't match RentCast's.

Everything else — details, characteristics, owner (NYC), address normalization, coarse value/rent benchmarks — is **free and keyless** off government data, and it's genuinely the *same source* RentCast resells. NJ owner-name is the one field the gov path can't give you (Daniel's Law redaction); Realie's free/$50 tier is the cheapest patch for that.

---

## Sources
- [RentCast API pricing](https://www.rentcast.io/api) · [RentCast billing](https://developers.rentcast.io/reference/billing-and-pricing)
- [NJGIN MOD-IV / Parcels Composite (Open Data)](https://njogis-newjersey.opendata.arcgis.com/datasets/parcels-and-mod-iv-composite-of-nj-download) · [Rutgers NJ MOD-IV historical](https://modiv.rutgers.edu/about/)
- [NYC PLUTO](https://www.nyc.gov/content/planning/pages/resources/datasets/mappluto-pluto-change) · [ACRIS Real Property Master (Socrata)](https://nycopendata.socrata.com/City-Government/ACRIS-Real-Property-Master/bnx9-e6tj)
- [NYS GIS Clearinghouse Parcels (ORPTS)](https://gis.ny.gov/parcels)
- [US Census Geocoder](https://geocoding.geo.census.gov/geocoder/Geocoding_Services_API.html) · [Census ACS 5-year developers](https://www.census.gov/data/developers/data-sets/acs-5year.html)
- [HUD FMR API](https://www.huduser.gov/portal/dataset/fmr-api.html) · [HUD SAFMR](https://www.huduser.gov/portal/datasets/fmr/smallarea/index.html)
- [Regrid API pricing](https://app.regrid.com/api/plans) · [Realie.ai pricing](https://www.realie.ai/pricing)
- [Estated → ATTOM](https://estated.com/) · [Rentometer API pricing](https://www.rentometer.com/rentometer-api-pricing)
- [OpenAddresses](https://openaddresses.io/)
- [Zillow Group Data & API Terms](https://www.zillowgroup.com/developers/terms/) · [Zillow scraping legal risk](https://softwarecosmos.com/is-scraping-zillow-legal/)
