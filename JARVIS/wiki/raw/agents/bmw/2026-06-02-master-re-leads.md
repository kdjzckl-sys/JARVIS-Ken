---
agent: bmw
query: Consolidated master — every BMW real-estate lead across all 9 RE runs, deduped into one list
date: 2026-06-02
industry: real-estate
sub_segment: Hudson County + NJ/NY-metro brokerages, title, mortgage, multifamily PM (all RE cohorts to date)
geo: NJ (Hudson + ex-Hudson NJ-metro) + NY (Manhattan + NY-metro)
size_band: mixed — Auctus envelope, but early runs predate the strict gate
leads_delivered: 569
top_signal: This is a consolidation, not a sourcing run — see the individual run briefs for live signals
csv: 2026-06-02-master-re-leads.csv
---

# BMW master real-estate lead list — all runs deduped into one

This is a **derived consolidation**, not a new sourcing run. It merges every BMW real-estate lead CSV to date into a single deduplicated master for outbound tooling. Built by `bin/merge_bmw_leads.py` (re-runnable).

## What went in

9 real-estate run CSVs, **784 input rows → 569 unique companies** (215 duplicate rows collapsed; 70 companies appeared in more than one run):

| run | input rows |
|---|---|
| 2026-06-02-hudson-manhattan-brokers | 21 |
| 2026-06-02-nj-nymetro-re-200-expansion | 13 |
| 2026-06-02-real-estate | 25 |
| 2026-06-02-hudson-county-re-brokerages-netnew | 1 |
| 2026-05-26-hudson-county-re-brokerages-200 | 141 |
| 2026-05-26-nj-nymetro-landlord-ops-title-expansion | 17 |
| 2026-05-22-hudson-county-re-brokers-full | 177 |
| 2026-05-21-hudson-county-real-estate-call-ready | 166 |
| 2026-05-20-hudson-county-real-estate | 223 |

**Excluded:** `2026-05-19-healthcare-front-office.csv` (15 rows) — different vertical, not real estate. Fold it in on request.

## Method

- **Schema unification.** Three different CSV layouts across runs (old `sub_vertical`/`wedge`/`address` schema; mid 17-col no-phone; current 19/20-col). All mapped to one 25-col superset: `company,industry,hq_city,hq_state,sub_vertical,wedge,address,revenue_band,headcount,decision_maker_name,title,phone,phone_confidence,linkedin_url,email,email_confidence,signal,signal_date,signal_source,fit,signal_score,reachability,source_runs,times_seen,notes`.
- **Dedup key** = normalized company name (lowercase, punctuation stripped, whitespace collapsed). Processed **newest-run-first**, so the richest record (current schema, with phone + confidence) becomes the base and older runs only fill empty fields. `source_runs` lists every run a company appeared in; `times_seen` counts them.
- **No fabrication, no padding** — this is a join of existing verified rows, nothing new sourced.

## Quality tiers (read before outbound)

The 569 are NOT uniform quality. The two early runs (05-20 + 05-21 = 389 rows) **predate the strict verification gate**, so many carry weak or no DM/phone.

- **569** unique companies total
- **345** carry a named decision-maker
- **258** carry a phone number
- **184** carry BOTH a DM and a phone — the truly outbound-ready core
  - of those phones: 11 `verified` (direct/mobile), 73 `main-line`, 8 `guessed`, **92 unlabeled** (from the early no-confidence schema — treat as main-line at best, re-verify before dialing)
- **Geo:** 540 NJ, 28 NY (Manhattan + NY-metro), 1 mislabeled `enterprise` (source field misalignment — clean before use)

## Recommended use

- **Tier-1 call list:** filter `decision_maker_name != "" AND phone != ""` (184 rows). Of these, sort `phone_confidence = verified` first (11), then `main-line`.
- The early-run bulk (no DM/phone) is a **re-enrichment backlog**, not a call list — feed back to a future BMW enrichment pass rather than dialing cold.
- For freshest buying signals, pull from the individual run briefs — this master flattens signals but they age; the FARE Act (Manhattan rental brokerages) and FinCEN rule (NJ title) are the live wedges as of 2026-06-02.

## Connections

- [[auctus-systems-and-ops]]
