---
title: Ultron — PropSignal AI client-readiness audit (2026-05-22)
type: source
created: 2026-05-22
last_updated: 2026-05-22
sources: []
tags: [auctus, propsignal-ai, security-audit, ultron, multi-tenancy, supabase, streamlit]
status: mature
raw: JARVIS/wiki/raw/agents/ultron/2026-05-22-prop-signal-client-readiness.md
source_id: 2026-05-22-ultron-prop-signal-client-readiness
author: ultron (audit subagent)
published: 2026-05-22
---

# Ultron — PropSignal AI client-readiness audit (2026-05-22)

Full-surface read-only audit of `C:\Users\lionelke\Downloads\Prop-Signal-AI` at commit 78956c7. Scope: data pipeline + signal quality, multi-tenancy + data isolation, auth/billing/onboarding, productization gaps. **7 P0 / 9 P1 / 8 P2 / 5 P3.**

## Summary

PropSignal AI describes itself in `PROPSIGNAL_AI.md` as a multi-tenant SaaS — `org_id` on every row, RLS, per-org RBAC, audit taxonomy, background agent fleet. **The runtime does not deliver that.** Three load-bearing decisions collapse the architecture back into a single-tenant app: every UI request runs as Supabase service_role (bypassing RLS by design); the "tenant" is a single UUID literal in `.streamlit/secrets.toml`; the Streamlit URL has zero authentication in front of it. The clean fix is rebuilding `db.py` to use the anon key + per-user JWTs — 1–2 weeks of app-side work, no schema changes, but until it ships every "Auctus client" deployment is a copy-paste of the repo, which is not a product.

Secondary load-bearing finding: the "pre-MLS" pitch — the headline product promise — depends on a Zillow + Realtor.com scrape (`connectors/zillow_check.py`) that is one Zillow redesign or one WAF block away from silently degrading to "ingest everything." When the scrape fails, the customer gets already-listed leads framed as pre-MLS, with broker-license downstream risk on top of the product-claim risk.

## Verdict

**Ship-ready for ONE hand-held design partner only. Do not multi-tenant this as-is.**

## Key claims

- **load-bearing**: App is functionally single-tenant. `db.py` reads `SUPABASE_KEY` (which `SETUP.md` tells Kenneth is the service_role key), every request bypasses RLS, and the tenant is a hardcoded `DEFAULT_ORG_ID` UUID. The RLS in `migrations/001`–`006` does not protect anything the Streamlit app does. (P0-1)
- **load-bearing**: No application-level authentication. Anyone with the Streamlit URL has full owner access — read every lead with `owner_phone` PII, archive leads, burn the org's PropertyRadar/BatchData credit budget, and the `actor_role` in `audit_events` is `null` from service_role so there's no detection. (P0-2)
- **load-bearing**: The "pre-MLS" product promise depends on unauthenticated scraping of Zillow + Realtor.com with rotating User-Agents. On 403/429 the check returns "unknown" and `ingest.py:180-184` ingests the lead anyway with a warning string. First time Zillow ships a redesign or escalates WAF, the safe-to-ingest pipeline silently degrades. ToS violation on top — broker contractual termination risk. (P0-4)
- All three connector modules (`propertyradar.py`, `batchdata.py`, `rentcast.py`) call `st.error(...)` without importing `streamlit`. Every partner API failure raises `NameError` instead of degrading. The exception path also echoes raw partner response bodies into `discovery_jobs.last_run_error`, surfacing partner internals to the customer. (P0-3)
- LLM agent (`agent.py:357-388`) interpolates untrusted partner data (`owner_name`, `property_address`, `signals_detected`) directly into a Claude user-message payload with no fencing. A weaponized owner record is a live prompt-injection vector that can manipulate the matched_ids the operator acts on. (P0-5)
- Score recompute trigger fires per-row on `lead_signals` insert/update/delete. At the 100-customer-100-leads/day scale in the roadmap, that's 10k+ recomputes/day generating millions of `score_computations` rows nightly and >30-minute batch jobs (past GH Actions free-tier window). (P2-1)
- `scoring_configs` table per-org is defined with RLS but `compute_lead_score()` hardcodes weights — every org gets identical scoring. Schema makes a promise the function doesn't keep. (P2-2)
- Address dedup is whitespace-collapse on raw strings — `"123 MAIN ST"` and `"123 Main Street"` and `"123 N. Main"` produce three leads for one property. KPI cards on dashboard read inflated. Layer-1 fix is `usaddress`; layer-2 fix is APN-based dedup. (P1-3)
- Background agents (`score_refresh`, `invalidate_signals`) emit per-org audit events containing the platform-wide aggregate count, not the per-org count. Activity tab tells Org A "processed 14,832 leads" when Org A has 200. Credibility leak + side-channel of total platform scale. (P1-4)
- Connector quotas are platform-wide. One PropertyRadar key serves every customer, so customer A's aggressive discovery job eats customer B's allotment with no per-org throttle. Schema reserves the `integrations` table for per-org keys but it's unused. (P1-5)

## Top 3 P0s to fix before any customer touches this

1. **[P0-1]** `db.py` ↔ `data.py` — every UI request runs as service_role, bypassing RLS app-wide.
2. **[P0-2]** No app-level auth. Whoever lands on the Streamlit URL is the org's owner.
3. **[P0-3]** Connectors call `st.error(...)` without importing `streamlit` — every partner API error crashes the page with a `NameError` and the partner's raw response body in the stack trace.

The other 4 P0s: cache leaks across tenants once multi-tenant goes live, the Zillow/Realtor ToS-violating scrape that's load-bearing for "pre-MLS," secrets bleed in error toasts, and prompt-injection through ingested owner names into the Claude agent.

## Productization punch-list (Section 4 verbatim, ordered)

1. **Auth gate** (P0-1 Phase 1 + P0-2 interim) — until this exists, you literally cannot send a link to a customer. Day 0.
2. **MLS exclusion that doesn't depend on a scrape that's about to break** (P0-4) — without this, "pre-MLS" is a misrepresentation. Week 1.
3. **Connector error handling that doesn't crash the page** (P1-1) — 30-minute fix. Today.
4. **Onboarding doc that's actually one page, not a 273-line SETUP.md.** RentCast (free tier) as default, defer PropertyRadar/BatchData. Day 1–2.
5. **Per-tenant connector key flow** (P1-5) — caps gross margin and silently kills the cost model. Week 1.
6. **First-run experience.** Real RentCast leads in 5 min, not fake demo seed data. Week 1.
7. **Pricing page / sales asset.** Blocking, not code. Week 1.
8. **Real auth** (P0-1 Phase 2 + P0-2 real fix + P1-7 invite flow + P1-8 billing). Week 2–3. Gate to customer #2.
9. **Health monitor for silent discovery death** (P1-2 schema drift). Week 3.
10. **Org switcher** (P1-6) — month 2.
11. **Replace Zillow scrape with real MLS feed** (P0-4 Stage 2). Month 2 — design partner's broker membership.
12. **Per-org scoring config** (P2-2) — when customer pushes back.
13. **APN-based dedup** (P1-3 layer 2) — month 2.
14. **Billing webhook + plan enforcement** (P1-8) — when customer #1 says yes.
15. **Notification agent** (Phase A3 roadmap) — month 2–3.

## What changes if it's right

- **Auctus RE GTM is gated on a 2-week auth rebuild, not on signal quality.** No external customer link to PropSignal until Phase 2 of P0-1 ships. The Hudson County wedge calling list (`[[2026-05-21-bmw-hudson-county-real-estate-call-ready]]`) is operationally ahead of the product it would feed.
- **Single-deployment-per-customer is the only safe operating model in the interim**, which is not a product — it's a consulting engagement priced as software.
- **The "pre-MLS" claim should not be made publicly until the MLS feed (Stage 2 of P0-4) replaces the Zillow scrape.** Bridge Interactive / Trestle / ATTOM, ideally via design partner's broker membership.
- **The cost model in `PROPSIGNAL_AI.md` is wrong by the per-tenant key fix delta** — at one customer the math works; at three it doesn't, because the platform pays PropertyRadar for all of them.

## Not checked

- Live Supabase project state (no creds). Next pass: run `mcp__claude_ai_Supabase__list_tables` + `get_advisors` for live RLS + security-advisor findings.
- `seed_data.py` — verify no real PII before next public-repo push.
- `components/*` — XSS surface once auth ships (multiple `unsafe_allow_html=True` call sites).
- `pip` supply chain — `requirements.txt` uses `>=` ranges with no lockfile.

## Connections

- [[propsignal-ai]] — the product audited
- [[auctus-systems-and-ops]] — Kenneth's venture under which PropSignal AI is being built; this audit reshapes the RE-wedge GTM timeline
- [[hudson-county-real-estate]] — target market for the product; Hudson County operator wedge is the intended buyer for PropSignal
- [[kenneth]] — the builder

(No prior wiki sources cited — first audit of this product. Future audits should compare against this baseline.)
