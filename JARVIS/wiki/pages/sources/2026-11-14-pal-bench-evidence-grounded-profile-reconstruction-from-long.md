---
title: "PAL-Bench: Evidence-Grounded Profile Reconstruction from Longitudinal Personal Albums"
type: source
created: 2026-11-14
last_updated: 2026-11-14
raw: raw/web/2026-11-14-pal-bench-evidence-grounded-profile-reconstruction-from-long.md
source_id: 2026-11-14-pal-bench-evidence-grounded-profile-reconstruction-from-long
author: unknown
published: 2026-11-14
url: https://arxiv.org/abs/2606.16175
sources: []
tags: [benchmark, multimodal, identity, profile-reconstruction, privacy, computer-vision, perceptual-entity-resolution]
status: stub
---

# PAL-Bench: Evidence-Grounded Profile Reconstruction from Longitudinal Personal Albums

arXiv:2606.16175v2 (cs.AI). Abstract only. Paper #230 in the JARVIS multi-agent cluster. D141 in [[agentic-evaluation]].

## Summary

PAL-Bench is a controlled benchmark for evaluating AI systems on evidence-grounded profile reconstruction from longitudinal personal photo albums. Personal albums are framed as "weak-schema multimodal databases" — noisy perceptual records whose key facts require joins across faces, text, timestamps, locations, and repeated events. The benchmark's central design challenge: ground-truth profiles (owner facts, social graphs, face-name maps, evidence provenance) are private state that real albums cannot safely release. PAL-Bench solves this via synthetic data generation (50 synthetic users, 36,659 public photo records, 2,799 targets) under a public-record contract — agents receive only perception-derived public records while targets and evidence paths remain hidden.

Across seven systems and two compute-matched diagnostics, using a seven-metric protocol, the main finding is a **gap between plausible profile summarization and faithful social reconstruction**: systems recover some owner facts but struggle with recurring identity binding and evidence citation. PAL-TRACE (a reference framework that freezes identity bindings before owner-fact mining) performs best but hard identity resolution remains far from solved.

## Key claims

- **load-bearing**: "a gap between plausible profile summarization and faithful social reconstruction: systems recover some owner facts but struggle with recurring identities and evidence citation"
- PAL-TRACE — freeze identity bindings (entity resolution) first, then mine owner facts — outperforms all seven evaluated systems; order-of-operations matters for identity reconstruction
- Existing visual, video, document, and lifelog benchmarks test sub-problems; PAL-Bench is the first to test album-scale profile reconstruction with social identity binding and evidence citation as a unified task
- 59th instance of [[eval-safety-gap]]: proxy = plausible-sounding profile summarization quality, target = faithful social reconstruction with cited evidence provenance; systems optimize the former while the latter remains unresolved

## Quotes worth preserving

> "Longitudinal personal albums are weak-schema multimodal databases: noisy perceptual records whose key facts require joins across faces, text, timestamps, locations, and repeated events."

> "PAL-Bench provides a testbed for perceptual entity resolution, multimodal data integration, temporal evidence aggregation, and provenance-aware structured prediction."

## Connections

- [[alt-ego]] — **direct relevance**: PAL-Bench's gap result is the external benchmark for the Astra (Know Yourself) design problem; any Alt. Ego system claiming to reconstruct "who you really are" from longitudinal behavioral data faces the same identity binding and evidence citation challenges measured here; PAL-TRACE's order rule (anchor identity bindings before mining attributes) is an Astra architectural principle
- [[jarvis]] — JARVIS perceptual subagents that join evidence across multimodal longitudinal records (documents, emails, chat history) face the same recurring-identity problem; design rule: run entity resolution (freeze who is who) before mining semantic attributes about those entities
- [[auctus-systems-and-ops]] — Auctus delivery surface #155; the PAL-TRACE ordering rule (resolve entity identities before mining attributes) applies to any Auctus pipeline joining multi-source records on the same business entity
- [[pal-bench]] — the benchmark entity itself
- [[perceptual-entity-resolution]] — founding source; the core technical challenge this paper benchmarks
- [[agentic-evaluation]] — D141 in the JARVIS evaluation cluster
- [[eval-safety-gap]] — 59th instance (proxy: profile summarization quality; target: faithful social reconstruction with evidence citation)
