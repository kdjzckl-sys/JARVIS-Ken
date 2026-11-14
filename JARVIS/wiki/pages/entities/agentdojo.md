---
title: AgentDojo
type: entity
created: 2026-11-05
last_updated: 2026-11-05
sources: [2026-11-14-semantic-overlays-mitigating-prompt-injection-with-annotatio, 2026-11-05-safety-or-just-capability-a-validity-audit-of-agent-safety-b]
tags: [ai-safety, benchmarking, agent-safety]
status: stub
---

# AgentDojo

Agent-safety benchmark. One of four benchmarks audited in arXiv:2607.28685v2 for cross-benchmark ranking agreement and validity. Also used as an evaluation surface in arXiv:2608.23873 (Semantic Overlays).

**Key finding from D116**: Part of the three broad-coverage benchmarks that rank the same 18 models differently. The disagreement is a small-panel artifact. See [[agent-safety-benchmark-validity]].

**Key finding from D135**: Semantic overlay defense reduces AgentDojo attack success from 12.8% to 0%. This is an in-distribution result (attacks seen during training). OOD generalization is measured on [[tensortrust-benchmark]].

## Sources

- 2026-11-14-semantic-overlays-mitigating-prompt-injection-with-annotatio (arXiv:2608.23873, D135 in [[agentic-evaluation]])
- 2026-11-05-safety-or-just-capability-a-validity-audit-of-agent-safety-b (arXiv:2607.28685v2, D116 in [[agentic-evaluation]])

## Connections

- [[agent-safety-benchmark-validity]] — founding concept page (D116)
- [[semantic-overlays]] — defense method; 12.8% → 0% result
- [[r-judge]] — co-audited benchmark
- [[injecagent]] — co-audited benchmark; also used in Semantic Overlays cluster
- [[agentharm]] — co-audited benchmark; strongest held-out validity
- [[eval-safety-gap]] — 53rd instance
- [[agentic-evaluation]] — D116, D135
- [[auctus-systems-and-ops]] — delivery surface #127, #149
- [[jarvis]] — applies to JARVIS safety gates
