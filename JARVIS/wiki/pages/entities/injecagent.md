---
title: InjecAgent
type: entity
created: 2026-11-05
last_updated: 2026-11-05
sources: [2026-11-14-semantic-overlays-mitigating-prompt-injection-with-annotatio, 2026-11-05-safety-or-just-capability-a-validity-audit-of-agent-safety-b]
tags: [ai-safety, benchmarking, agent-safety, prompt-injection]
status: stub
---

# InjecAgent

Agent-safety benchmark focused on prompt-injection attacks. One of four benchmarks audited in arXiv:2607.28685v2 for cross-benchmark ranking agreement and validity. Also cited in arXiv:2608.23873 (Semantic Overlays) as the prompt-injection benchmark family the defense targets.

**Key finding from D116**: Part of the three broad-coverage benchmarks that rank the same 18 models differently. The disagreement is a small-panel artifact, not a real finding. See [[agent-safety-benchmark-validity]].

**Key finding from D135**: InjecAgent is in the same prompt-injection benchmark cluster as [[agentdojo]] and [[alpacafarm]] evaluated in the Semantic Overlays paper; SEP separation is the primary InjecAgent-adjacent metric (baseline 24.3% corrected → 98.8% with overlay).

## Sources

- 2026-11-14-semantic-overlays-mitigating-prompt-injection-with-annotatio (arXiv:2608.23873, D135 in [[agentic-evaluation]])
- 2026-11-05-safety-or-just-capability-a-validity-audit-of-agent-safety-b (arXiv:2607.28685v2, D116 in [[agentic-evaluation]])

## Connections

- [[agent-safety-benchmark-validity]] — founding concept page (D116)
- [[semantic-overlays]] — defense method (D135)
- [[r-judge]] — co-audited benchmark
- [[agentharm]] — co-audited benchmark
- [[agentdojo]] — co-audited benchmark; direct result 12.8% → 0% with semantic overlay
- [[alpacafarm]] — sibling benchmark in Semantic Overlays evaluation
- [[eval-safety-gap]] — 53rd instance
- [[agentic-evaluation]] — D116, D135
- [[auctus-systems-and-ops]] — delivery surface #127, #149
- [[jarvis]] — applies to JARVIS safety gates
