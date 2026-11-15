---
title: PAL-Bench
type: entity
created: 2026-11-14
last_updated: 2026-11-14
sources: [2026-11-14-pal-bench-evidence-grounded-profile-reconstruction-from-long]
tags: [benchmark, multimodal, identity, profile-reconstruction, computer-vision, privacy]
status: stub
---

# PAL-Bench

Controlled benchmark for evidence-grounded profile reconstruction from longitudinal personal photo albums. Introduced in arXiv:2606.16175v2 (cs.AI). Paper #230 in the JARVIS multi-agent cluster.

PAL-Bench frames personal albums as "weak-schema multimodal databases" — noisy perceptual records requiring joins across faces, text, timestamps, locations, and repeated events. Uses 50 synthetic users, 36,659 public photo records, and 2,799 targets under a public-record contract (privacy-preserving synthetic data generation).

Main finding: gap between plausible profile summarization and faithful social reconstruction. PAL-TRACE (freeze identity bindings before owner-fact mining) is the best-performing reference framework but hard identity resolution remains unsolved.

## Connections

- [[alt-ego]] — direct venture relevance; PAL-Bench measures the gap between plausible identity summarization and faithful reconstruction — the core challenge Alt. Ego Astra must address from the inside
- [[jarvis]] — JARVIS cluster paper #230; design rule for multimodal subagent pipelines (entity resolution before attribute mining)
- [[auctus-systems-and-ops]] — Auctus delivery surface #155
- [[perceptual-entity-resolution]] — founding source; PAL-Bench's primary technical contribution is benchmarking this problem
- [[agentic-evaluation]] — D141 in JARVIS evaluation cluster
