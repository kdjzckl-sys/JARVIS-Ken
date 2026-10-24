---
title: Publication Authority Protocol
type: concept
created: 2026-10-23
last_updated: 2026-10-23
sources: [2026-10-23-making-ai-assisted-claims-independently-challengeable-public]
tags: [ai-governance, accountability, falsifiability, publication-authority, pac-2026, aijim]
status: stub
---

# Publication Authority Protocol

Formal mechanism for making AI-assisted claims independently challengeable. Defined within **PAC-2026** (Publication-Accountability Calculus), a candidate AIJIM Protocol. Founding source: arXiv:2609.17631 ([[2026-10-23-making-ai-assisted-claims-independently-challengeable-public]]).

## Core concept

A Publication Authority is **exact-state, non-transferable, and single-use**. The load-bearing property: "only a fresh, complete all-pass record derives a permit consumed by one atomic publication transition." No cached authorization, no partial obligation pass, and no permit transfer to a different surface or claim version can authorize publication.

## SF-4: Six Non-Compensating Obligations

Each obligation yields a target-bound witness, a localized counterexample, or a localized unverifiability result. None can offset another:

1. **Evidence** — the evidentiary basis for the claim
2. **Runs and artifacts** — the computational runs and artifacts that produced it
3. **Measurement disclosure** — how the claim was measured
4. **Authorization** — who authorized it; "authentic but causally invalid authorization" is rejected — the authorizing party must have causally produced the specific output
5. **Surface correspondence** — whether the surface presentation corresponds to the accepted record; a passing surface check cannot authorize publication unless admitted by the accepted record
6. **Lifecycle continuity** — correction history and lifecycle state

## Key properties

- **Non-compensability**: a strong evidentiary basis does not excuse missing measurement disclosure, and vice versa
- **Evidence horizon vs. verification time**: evidence can predate verification, but authorization and surface correspondence must be current
- **Minimum retained core**: for permitted claim edits, PAC-2026 defines the minimum retained core that qualifies every permitted selection; a quadratic frontier computes all strongest-core sizes for the full hypothesis universe (U=H)

## Formal validation

10 formal models; 110,764 distinct safe reachable states explored; 76 unsafe configurations each yielded the expected violation or observer countermodel. In-house study G7-B matched 183 scored expectations.

## Gaps vs. in-toto/OPA

Author-led comparisons identified three gaps in a constructed in-toto/OPA profile: measurement-state admission, proof-expiry evaluation, and required-run identity. All repaired; parity on tested cases restored. Independent conformance and field evaluation remain open.

## Related

- [[ai-governance-legitimacy]] — contestation principle; this protocol operationalizes contestation at the individual claim level
- [[auctus-systems-and-ops]] — applies to Auctus client deliverables (AI-assisted reports, analysis, recommendations)
- [[ai-operator-governance]] — objective-coherence requirement; the authorization obligation maps directly
- [[model-cards]] — adjacent accountability artifact (model documentation); this covers claim-level publication authority, not model-level documentation
