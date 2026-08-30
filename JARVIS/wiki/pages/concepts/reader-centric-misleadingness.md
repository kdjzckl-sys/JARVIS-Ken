---
title: Reader-Centric Misleadingness
type: concept
created: 2026-08-29
last_updated: 2026-08-29
sources: [2026-08-29-rcmn-understanding-misleadingness-in-influential-public-disc]
tags: [nlp, misleadingness, evaluation, public-discourse, content-safety]
status: stub
---

# Reader-Centric Misleadingness

Framework for operationalising misleadingness in influential public discourse as a multi-dimensional phenomenon that extends well beyond fabrication. Founding source: arXiv:2608.27358 (paper #113 in JARVIS multi-agent cluster).

## Core claim

Misleadingness arises not only through false statements but through how information is framed, omitted, contextualised, and communicated. Evaluating only factual accuracy (fabrication detection) systematically misses the other mechanisms. This is a direct instance of [[eval-safety-gap]] proxy-target divergence.

## The RCMN five dimensions

1. **Misleading mechanism** — what structural technique makes the content misleading (fabrication, unsupported inference, exaggeration, omission, framing)
2. **Likely reader interpretation** — what a reader will actually take away from the content
3. **Evidence-warranted interpretation** — what a reader *should* take away given the available evidence
4. **Emotional arousal** — degree to which the content heightens emotional response as a misleadingness amplifier
5. **Communicative intent** — whether the intent is informative or distortive

## Empirical findings (arXiv:2608.27358)

- Unsupported inference, exaggeration, and omission are prevalent mechanisms alongside fabrication — fabrication is not the dominant case.
- Heightened emotional arousal and distortive communicative intent co-occur frequently with misleadingness.
- Lightweight claim-and-context representations are sufficient to recover reader-level interpretations (dimensions 2–3).
- Mechanism identification (dimension 1) remains considerably harder and requires richer contextual and evidential grounding — current models cannot reliably diagnose *how* they are being misled, only *what* they take away.

## Relationship to existing evaluation proxies

Standard NLP safety evaluation focuses on fabrication/hallucination detection. RCMN demonstrates that this proxy covers only one mechanism axis. Four additional mechanisms remain systematically unmeasured by existing benchmarks — consistent with the [[eval-safety-gap]] thesis that proxy metrics improve while the true target (comprehensive misleadingness) remains underspecified.

## Auctus application

For any Auctus AI-generated content deliverable, the five RCMN dimensions provide a structured audit checklist:
1. Is the content mechanism-neutral (no unsupported inference, exaggeration, strategic omission)?
2. Does the likely reader interpretation match the evidence-warranted interpretation?
3. Is emotional arousal calibrated to the evidential strength of the claim?
4. Is communicative intent verifiably informative, not distortive?

## Connections

- [[auctus-systems-and-ops]] — content-generation pipeline audit surface; RCMN taxonomy as delivery checklist layer
- [[eval-safety-gap]] — fabrication detection is the proxy; comprehensive misleadingness across five dimensions is the target; RCMN provides the mechanism taxonomy for the gap
- [[agentic-evaluation]] — D48 in the wiki evaluation hierarchy; reader-centric misleadingness as an evaluation axis for foundation models
- [[jarvis]] — knowledge graph node; connects to the JARVIS multi-agent research cluster
