---
title: Perceptual Entity Resolution
type: concept
created: 2026-11-14
last_updated: 2026-11-14
sources: [2026-11-14-pal-bench-evidence-grounded-profile-reconstruction-from-long]
tags: [computer-vision, multimodal, identity, entity-resolution, face-recognition, longitudinal]
status: stub
---

# Perceptual Entity Resolution

The task of resolving perceptual observations — faces, voices, text mentions, location signals, timestamps — to named real-world identities across a longitudinal record. Distinct from single-image face recognition: the longitudinal context means the same person appears across many photos with varying quality, pose, and context, and the mapping from visual appearance to named identity must be stable across the whole record.

Coined / benchmarked in [[pal-bench]] (arXiv:2606.16175v2). PAL-Bench's key finding: current systems fail primarily at recurring identity binding (correctly and consistently assigning a name to a person across all their appearances), not at single-instance face detection. This makes perceptual entity resolution a bottleneck distinct from perception quality.

PAL-TRACE's order rule — freeze identity bindings before mining owner-fact attributes — is the evidence-based design principle: mixing entity resolution with attribute mining degrades both tasks.

## Design rule

For any pipeline that must identify recurring people across a longitudinal document or media corpus: run entity resolution (build stable person → identity mappings) as a separate, prior step before mining semantic attributes (facts, relationships, behavioral patterns) about those people. This is PAL-TRACE's core architectural insight, confirmed by outperforming all seven systems evaluated in PAL-Bench.

## Connections

- [[pal-bench]] — founding benchmark; the primary source
- [[alt-ego]] — Astra (Know Yourself) faces this problem if it reconstructs user identity from longitudinal behavioral data; PAL-TRACE's order rule is the design constraint
- [[jarvis]] — JARVIS multimodal subagents joining evidence across documents, emails, photos; design rule applies
- [[auctus-systems-and-ops]] — multi-source entity joins in Auctus analytics pipelines
