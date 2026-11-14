---
title: AlpacaFarm
type: entity
created: 2026-11-14
last_updated: 2026-11-14
sources: [2026-11-14-semantic-overlays-mitigating-prompt-injection-with-annotatio]
tags: [ai-safety, prompt-injection, benchmark]
status: stub
---

# AlpacaFarm

Prompt-injection evaluation benchmark. Used in arXiv:2608.23873 (Semantic Overlays) to measure attack success rate against prompt-injection defenses.

**Key result**: Semantic overlay defense reduces AlpacaFarm attack success from 99.0% to 0.5% (arXiv:2608.23873).

## Sources

- 2026-11-14-semantic-overlays-mitigating-prompt-injection-with-annotatio (arXiv:2608.23873, D135 in [[agentic-evaluation]])

## Connections

- [[semantic-overlays]] — defense method; 99.0% → 0.5% result
- [[agentic-evaluation]] — D135
- [[auctus-systems-and-ops]] — delivery surface #149
- [[injecagent]] — sibling prompt-injection benchmark
- [[agentdojo]] — sibling agent-safety benchmark
