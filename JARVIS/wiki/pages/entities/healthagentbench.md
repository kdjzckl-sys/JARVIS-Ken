---
title: HealthAgentBench
type: entity
created: 2026-10-27
last_updated: 2026-10-27
sources: [2026-10-27-healthagentbench-a-unified-benchmark-suite-of-realistic-agen]
tags: [benchmark, healthcare, microsoft, clinical-ai, agentic-evaluation]
status: stub
---

# HealthAgentBench

Microsoft benchmark suite of 75 agentic healthcare tasks across 9 categories (diagnosis, specimen assessment, research, data management), each with a unique clinical environment. Designed to challenge frontier AI agents on realistic end-to-end clinical workflows involving raw patient data, large clinical databases, and multimodal inputs including gigapixel pathology images.

Released at https://github.com/microsoft/HealthAgentBench.

## Key facts

- 75 tasks, 9 categories, 6 frontier agents evaluated (3 GPT via Codex, 3 Claude via Claude Code).
- Success range: 32.0%–57.3%. Claude Code Opus-5.5 leads at 57.3%; GPT-6-astra and Sonnet-5.5 tied at 50.7%.
- Hardest category: specialized imaging (CT, MRI).
- Binary success criteria: reference labels, executable rules, or computational baselines.

## Sources

- (2026-10-27-healthagentbench-a-unified-benchmark-suite-of-realistic-agen)

## Connections

[[auctus-systems-and-ops]] — first-party evidence of healthcare AI capability limits; calibration baseline for Auctus client healthcare deployments.

[[agentic-evaluation]] — D101 entry; first dedicated healthcare multi-task agentic benchmark in the JARVIS wiki cluster.

[[eval-safety-gap]] — 48th documented instance: static narrow healthcare benchmarks do not predict end-to-end agentic clinical workflow performance.

[[healthcare-front-office]] — overlapping domain; benchmark task categories (diagnosis, data management) map directly to front-office automation workflows.
