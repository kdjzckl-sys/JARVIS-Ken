---
title: SWE-Bench
type: entity
created: 2026-08-28
last_updated: 2026-08-28
sources: [2026-08-28-swe-prime-fewer-trajectories-better-performance]
tags: [benchmark, coding-agents, software-engineering, evaluation]
status: stub
---

# SWE-Bench

Canonical benchmark suite for evaluating LLM coding agents on real-world GitHub issue resolution. Two main variants in active use:

- **SWE-Bench Verified** — a curated, human-verified subset of software engineering tasks drawn from real GitHub repositories; the standard comparison surface for coding-agent SFT research
- **SWE-Bench Pro** — a harder, newer variant emphasizing professional-grade software engineering challenges with higher difficulty ceiling

SWE-Bench is the primary evaluation surface for repository-level code generation research and SFT data selection work. Also referenced in Palmyra x6's multi-benchmark comparison cohort.

## Sources

- (2026-08-28-swe-prime-fewer-trajectories-better-performance) — SWE-Prime trains on SWE-Bench trajectories; 10% quality-filtered subset outperforms full resolved dataset by up to 12.2% (Pro) / 24.2% (Verified); abstract only

## Connections

- [[repository-level-code-generation]] — SWE-Bench is the standard evaluation surface for this concept; paper #106 in JARVIS multi-agent cluster
- [[anchored-supervised-fine-tuning]] — SWE-Prime's results set the data-quality bar for SFT on SWE-Bench trajectories; segment-level loss masking as the mechanism
- [[auctus-systems-and-ops]] — benchmark surface relevant to Auctus coding agent deliverables and custom fine-tuning practice
- [[jarvis]] — benchmark surface for JARVIS coding agents (Stark, Ultron)
