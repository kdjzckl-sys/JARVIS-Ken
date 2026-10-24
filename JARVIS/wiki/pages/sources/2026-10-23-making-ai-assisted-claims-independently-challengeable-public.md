---
title: "Making AI-Assisted Claims Independently Challengeable: Publication Authority and a Protocol for Falsifiable Publication Records"
type: source
created: 2026-10-23
last_updated: 2026-10-23
sources: []
tags: [ai-governance, publication-authority, accountability, falsifiability, pac-2026, aijim]
status: stub
raw: raw/web/2026-10-23-making-ai-assisted-claims-independently-challengeable-public.md
source_id: 2026-10-23-making-ai-assisted-claims-independently-challengeable-public
author: unknown
published: 2026-10-23
url: https://arxiv.org/abs/2609.17631
---

arXiv:2609.17631v2 (cs.AI). Abstract-only. Introduces **Publication Authority** — an exact-state, non-transferable, single-use publication capability within PAC-2026 (Publication-Accountability Calculus), a candidate AIJIM Protocol. Addresses the failure mode where AI-assisted claims appear authoritative even when evidence, analysis, human authorization, presentation, and correction history describe different states.

## Key claims

- **Load-bearing**: "Only a fresh, complete all-pass record derives a permit consumed by one atomic publication transition" — partial obligation passes do not derive a permit; cached authorization is not reusable; the permit is consumed on first publication and cannot be transferred to a different claim or surface.
- SF-4 defines six **non-compensating obligations**: evidence, runs and artifacts, measurement disclosure, authorization, surface correspondence, and lifecycle continuity. Each yields a target-bound witness, a localized counterexample, or a localized unverifiability result — no obligation can offset another.
- PAC-2026 rejects "authentic but causally invalid authorization": a legitimate authorizing party who did not causally produce the specific output does not satisfy the authorization obligation. SF-4 also separates evidence horizon from verification time.
- A surface passing its correspondence check cannot authorize publication unless admitted by the accepted record — closes the gap where a correctly-worded summary misrepresents the underlying evidence.
- Formally validated: 10 formal models explored 110,764 distinct safe reachable states; 76 unsafe configurations each yielded the expected violation or observer countermodel.
- In-house study (G7-B) matched 183 scored expectations after shared integration.
- Three author-led comparisons with a constructed in-toto/OPA profile identified three gaps (measurement-state admission, proof-expiry evaluation, required-run identity); all repaired and parity restored on tested cases.
- A minimum retained core (exact claim-edit regions under existing e-closure semantics) qualifies every permitted selection; for the full hypothesis universe (U=H), a quadratic frontier computes all strongest-core sizes.
- **Independent conformance and field evaluation remain open.**

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #108: any Auctus client deliverable containing AI-assisted claims (research output, AI-generated analysis, automated recommendations) should be gated by a publication-authority check; the "surface correspondence" obligation is the most operationally critical — a deliverable cannot be approved if AI-generated text misrepresents the underlying evidence even when the evidence itself is valid; the "authorization" obligation closes the proxy-authorization gap (a manager approving output they cannot independently verify is causally invalid); abstract only; arXiv:2609.17631.
- [[ai-governance-legitimacy]] — formal mechanism for the "contestation" principle: PAC-2026 operationalizes [[2026-07-28-regulating-for-ai-legitimacy]]'s contestation principle at the individual claim level, supplying the technical spec for making AI-assisted claims independently challengeable.
- [[publication-authority-protocol]] — founding source for this concept.
- [[ai-operator-governance]] — the "authorization" obligation and PAC-2026's rejection of "authentic but causally invalid authorization" directly extend the objective-coherence requirement from [[2026-10-08-a-case-study-in-assuring-ai-written-software]].
