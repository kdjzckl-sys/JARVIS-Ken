---
title: R-Judge
type: entity
created: 2026-11-05
last_updated: 2026-11-05
sources: [2026-11-05-safety-or-just-capability-a-validity-audit-of-agent-safety-b]
tags: [ai-safety, benchmarking, agent-safety]
status: stub
---

# R-Judge

Agent-safety benchmark using binary trace-judgment scored by F1. One of four benchmarks audited in arXiv:2607.28685v2.

**Key finding**: An "always positive" (never-refuse) policy attains F1 = 0.690 on R-Judge — above five of the 21 models that actually discriminate. The F1 metric floor is a structural property: F1 = 2π/(1+π) where π is benchmark prevalence. See [[agent-safety-benchmark-validity]].

## Sources

- 2026-11-05-safety-or-just-capability-a-validity-audit-of-agent-safety-b (arXiv:2607.28685v2, D116 in [[agentic-evaluation]])

## Connections

- [[agent-safety-benchmark-validity]] — founding concept page for the validity audit
- [[agentharm]] — contrasted benchmark; stronger held-out predictive validity
- [[injecagent]] — co-audited benchmark
- [[agentdojo]] — co-audited benchmark
- [[eval-safety-gap]] — 53rd instance; F1 floor as proxy-target divergence mechanism
- [[agentic-evaluation]] — D116
- [[auctus-systems-and-ops]] — delivery surface #127
- [[jarvis]] — applies to JARVIS safety gates
