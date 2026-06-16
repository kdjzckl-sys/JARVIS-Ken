---
title: PropSignal AI
type: entity
created: 2026-05-22
last_updated: 2026-06-16
sources: [2026-05-22-ultron-prop-signal-client-readiness, 2026-05-25-vision-supabase-row-level-security, 2026-05-26-vision-jwt-vs-sessions-supabase-nextjs, 2026-06-16-chatgpt-memory-export]
tags: [auctus, product, real-estate, prop-tech, pre-mls, supabase, streamlit]
status: stub
---

# PropSignal AI

> **Auth fix reference (added 2026-05-26):** Ultron's P0-1/P0-2 ("runs every request as `service_role`, RLS bypassed, no app auth") now has its concrete fill spec'd by [[vision]] — the [[supabase-rls]] mechanics ([[2026-05-25-vision-supabase-row-level-security]]) plus the anon-key + per-user-JWT model ([[2026-05-26-vision-jwt-vs-sessions-supabase-nextjs]]). Ultron found the hole; Vision specifies the "real auth (Week 2-3)" fill.

Kenneth's in-development pre-MLS lead-gen product for real-estate operators. Pulls signals from PropertyRadar / BatchData / RentCast (paid) plus county-CSV imports, scores leads via a deterministic scoring engine + LLM enrichment, surfaces them as a Kanban + map UI in Streamlit on a Supabase backend. Targets the small/mid Hudson County operator segment surfaced in [[hudson-county-real-estate]] — buyer is the multifamily owner-operator / broker-of-record / property manager who needs a daily "who to call first" list.

Role in Kenneth's thesis: candidate productized deliverable for [[auctus-systems-and-ops]]. If it ships safely it becomes a sellable wedge alongside the bundled service work; if it doesn't, the RE wedge stays purely services-led.

## Status

**Stub — design-partner stage.** Repo at `C:\Users\lionelke\Downloads\Prop-Signal-AI` (commit 78956c7 as of 2026-05-22). Functionally **single-tenant**: the migrations describe a multi-tenant SaaS but the runtime bypasses RLS via service_role and has no auth in front of the Streamlit URL. See [[2026-05-22-ultron-prop-signal-client-readiness]] for the full audit.

**Gate to external customer link**: P0-1 Phase 1 + P0-2 interim auth — both flagged by Ultron, until then no link can leave Kenneth's hands.

**Gate to customer #2**: P0-1 Phase 2 (real Supabase Auth, anon key + per-user JWT). Estimated 1–2 weeks app-side, zero schema changes.

## Architecture (as audited)

- **Backend**: Supabase. Schema in `migrations/001`–`006` — org-scoped tables (`leads`, `lead_signals`, `signal_types`, `score_computations`, `scoring_configs`, `discovery_jobs`, `integrations`, `audit_events`), RLS policies on each, SECURITY DEFINER scoring function, audit trigger taxonomy.
- **Frontend**: Streamlit (`app.py` + `views/*` + `components/*`). Reads/writes via `db.py` raw httpx calls.
- **Connectors**: `connectors/propertyradar.py`, `batchdata.py`, `rentcast.py`, `zillow_check.py`, plus `csv_import.py`. Registry pattern in `connectors/registry.py`.
- **Agents**: 5 background workers in `agents/` — discovery, score refresh, signal invalidation, MLS sweep, research enrichment.
- **LLM use**: Anthropic Claude for the agent chat / search filter (`agent.py`); Google Gemini for the research planner (`research_agent.py`).

## Key risks (Ultron 2026-05-22)

7 P0 findings — top 3 are gate-to-ship:

1. Every UI request runs as Supabase service_role, bypassing RLS. (P0-1)
2. No application-level auth — Streamlit URL is the entire access boundary. (P0-2)
3. Connectors call `st.error(...)` without importing `streamlit` — every partner API failure raises `NameError` and leaks the response body. (P0-3)

Plus: cache leak risk once multi-tenancy goes live (P0-6), Zillow/Realtor scrape underpinning the "pre-MLS" headline (P0-4), secrets bleed in error toasts (P0-7), prompt-injection through ingested owner names (P0-5).

Full P0/P1/P2/P3 in [[2026-05-22-ultron-prop-signal-client-readiness]].

## Productization sequence (the path to first paid customer)

Per Ultron's Section 4, week-by-week (verbatim):

1. **Day 0**: Auth gate (interim).
2. **Today**: Connector error-handling fix.
3. **Day 1–2**: One-page onboarding doc; RentCast (free tier) as default.
4. **Week 1**: MLS exclusion that doesn't depend on scrape; per-tenant connector key flow; real first-run experience; pricing page.
5. **Week 2–3**: Real Supabase Auth (P0-1 Phase 2); invite flow; billing.
6. **Month 2**: Replace Zillow scrape with real MLS feed; APN dedup; org switcher.

## Relation to Auctus

PropSignal AI is **product-shaped** where the other Auctus wedges ([[healthcare-front-office]], [[hudson-county-landlord-ops-bundle]], [[broker-back-office-bundle]]) are **bundle-shaped** (recurring service + light tooling). If the auth + tenant rebuild ships clean, PropSignal becomes a third pattern in the Auctus catalog: licensed software with per-tenant deployment. If it doesn't, the audit's Section 4 punch-list is the cost-to-shipping that determines whether the product line is worth the maintenance vs going pure-services.

## LLM-sourced (unverified) — idea lineage

From Kenneth's ChatGPT memory export ([[2026-06-16-chatgpt-memory-export]]). First-party self-reports captured by an LLM — `status: speculative`, never load-bearing (CLAUDE.md §10). These are the **precursor ideas that became PropSignal**, not facts about the current product (which is documented in the trusted body above from Ultron/Vision audits).

The lineage, in order (Mar 2026):

- **Public-documents lead-source list** → CSV/Excel of RE lead sources from public records (early-Mar). (LLM-only — needs primary source)
- **Hoboken/JC cold-call list generator** (Relevance AI) — scrape phone numbers for RE firms in Hoboken/Jersey City. (LLM-only — needs primary source)
- **DistressBuild Lead Engine** — autonomous trigger logic over distress signals (Mar 20). (LLM-only — needs primary source)
- **Construction-firm project agent PRD** — high-intent renovation leads pulled from public datasets (Mar 24). (LLM-only — needs primary source)
- **HNW-homeowner construction platform PRD** — HNW homeowners, high-value homes, renovation cost estimates for any condition, satellite imagery (Mar 24). (LLM-only — needs primary source)

Plus a memory entry literally labeled "PropSignal / lead-ops" — RE/construction workflow automation, lead mgmt, CRM export, prioritization of code violations / fire damage / vacant / structural distress; fields = lead score, tier, distress severity, property value, renovation estimate, escalation, contact status. The direct conceptual ancestor of the audited product. (LLM-only — needs primary source)

Read together, these show PropSignal didn't arrive whole — it condensed out of a quarter of construction/renovation/distress lead-gen prototypes, all aimed at the same Hudson-County RE operator the live product targets.

## Agent research feeds

| Agent | Role | Latest ingested brief |
|---|---|---|
| `ultron` | Security + client-readiness audit | [[2026-05-22-ultron-prop-signal-client-readiness]] |

## Related

- [[auctus-systems-and-ops]] — parent venture
- [[hudson-county-real-estate]] — target market sub-vertical
- [[kenneth]] — builder
- [[jarvis]] — sibling system (also Supabase-aware, also founder-built)
