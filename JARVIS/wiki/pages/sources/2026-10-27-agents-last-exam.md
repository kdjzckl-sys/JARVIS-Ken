---
title: "Agents' Last Exam (ALE)"
type: source
created: 2026-10-27
last_updated: 2026-10-27
raw: raw/web/2026-10-27-agents-last-exam.md
source_id: 2026-10-27-agents-last-exam
author: unknown
published: 2026-06-05
url: https://arxiv.org/abs/2606.05405
tags: [agentic-evaluation, benchmarking, ai-evaluation, economics, real-world-tasks]
status: stub
---

# Agents' Last Exam (ALE)

arXiv:2606.05405v4 (cs.AI). Living benchmark for evaluating AI agents on long-horizon, economically valuable, real-world tasks with verifiable outcomes. Developed in collaboration with 250+ industry experts. Scope: non-physical industries defined via O*NET/SOC 2018; 55 sub-fields; 13 industry clusters; 1,000+ tasks. Task pool grows continuously as new workflows and industries are onboarded. Abstract only.

## Key claims

- **load-bearing**: "the hardest tier remains far from saturated: across mainstream harness and backbone configurations, the average full pass rate is below 1%" — current AI agents are far from economically meaningful deployment on professional work.
- "widely used benchmarks lack sustained performance measurement on real and economically valuable workflows" — existing benchmark ecosystem measures lab proxies, not economic impact.
- "this gap is largely an evaluation problem" — frames the benchmark-to-deployment gap as an evaluation design failure, not solely a capability ceiling.
- ALE is a "living benchmark": task pool grows continuously as new workflows and industries are onboarded.

## Connections

[[auctus-systems-and-ops]] — Auctus delivery surface #109: current AI agents complete under 1% of professional workflows at the hardest tier; accurate scoping of Auctus client deployments requires stating this as the calibration baseline; ALE's O*NET anchoring provides a replicable framework for measuring AI effectiveness on specific industry workflows.

[[agents-last-exam]] — the benchmark entity itself.

[[agentic-evaluation]] — D100. Introduces economic-value and verifiability as evaluation axes anchored in O*NET/SOC 2018 occupational taxonomy. Paper #182 in JARVIS multi-agent cluster.

[[eval-safety-gap]] — 47th instance. Proxy: lab-benchmark scores on standard suites. Target: full-pass rate on economically valuable professional workflows. Gap measured directly: <1% average full pass rate on the hardest tier.

[[jarvis]] — paper #182 in JARVIS multi-agent cluster. ALE's <1% pass rate is a calibration anchor for realistic expectations from JARVIS overnight loops and multi-step dispatch workflows on professional tasks.
