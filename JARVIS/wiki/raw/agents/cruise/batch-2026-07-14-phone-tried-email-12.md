---
agent: cruise
type: outbound-brief
date: 2026-07-14
channel: email
cohort: NJ/NY real estate — phone-attempted, "email them"
count: 12
status: DRAFT — pending approval, nothing sent
---

# Cruise Brief — Phone-Tried Cold Email Batch (12)

## What this run did
Drafted 12 first-touch cold emails for Auctus Systems & Ops targeting NJ/NY real estate brokerages, title/abstract agencies, and property managers Kenneth already dialed (notes: "email them"). Each is per-lead (real decision-maker named), 60–110 words, one situation-specific hook, one soft 15-min CTA, Kenneth's voice. Draft-only — queued behind the approval gate, nothing sent.

Drafts: `areas/auctus/cruise/2026-07-14-phone-tried-email-them-batch-12/drafts.md`
Logged: 12 `drafted` rows in `areas/auctus/lambo/log.csv`.

## Angle map (productized offer -> lead)
- **Deal Desk** — On Track, Dwell, RE/MAX Dekanski, The Agency Rutherford, Tarvin, Christina Gibbons
- **Compliance Co-Pilot** (buyer-rep / FARE Act / rent-control) — Living New York, On Track, Dwell, RE/MAX Dekanski, The Agency Rutherford, Tarvin
- **Closing/Status Concierge** — Monarch, Homestead, Enterprise Search & Abstract
- **FinCEN setup** — Monarch, Enterprise Search & Abstract
- **FrontDesk / AI leasing agent** — Zona Properties, Lette Management Group

## Address risk (Kenneth verifies before release)
- INFERRED (3): Dwell `mlebovits@dwellrealtynj.com`, Monarch `linda@monarchtitlenj.com`, Christina Gibbons `christina@christinagibbonsgroup.com`. On Track `saneja@ontrackrealty.com` also inferred (firstinitiallastname pattern).
- Generic/role inboxes (3): Enterprise `searches@enterpriseabs.com`, Tarvin `contact@tarvinrealtors.com`, Lette `leads@lettegrp.com` — owner may not read directly.
- Verified: Living New York, Homestead, Zona.
- On Track (#2) is a **follow-up bump** (already emailed once) — confirm first send landed.

## Deliverability note
Batch of 12 to a warm-ish domain is fine on volume. Three inferred addresses are the bounce risk — if any bounce, that's ~8% on this batch, above the 3% at-risk gate. Recommendation: verify the 3 inferred addresses (or drop them to a role inbox / hold) before release so a single batch doesn't spike the bounce rate. No current deliverability export on file to normalize.

## Handoff
Any reply advances the lead past the outbound window -> hands to lambo (response front door); cruise goes silent on that lead.
