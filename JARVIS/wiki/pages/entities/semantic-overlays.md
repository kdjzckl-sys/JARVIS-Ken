---
title: Semantic Overlays
type: entity
created: 2026-11-14
last_updated: 2026-11-14
sources: [2026-11-14-semantic-overlays-mitigating-prompt-injection-with-annotatio]
tags: [ai-safety, prompt-injection, residual-stream, defense, activation-steering]
status: stub
---

# Semantic Overlays

Trained adapter defense method against prompt injection in LLM serving stacks. Small adapters edit a frozen model's residual stream at chosen token spans to mark untrusted content; the mark is a residual-stream property that cannot be forged, created, or removed by input text.

**Structural property**: "No input text can create or remove a mark" — this is what makes semantic overlays categorically different from formatting-based defenses (instruction hierarchy, nonces, fencing): the trust boundary is enforced at a layer the token sequence cannot reach.

**Key results** (arXiv:2608.23873): AlpacaFarm attack success 99.0% → 0.5%; [[agentdojo]] 12.8% → 0%; [[tensortrust-benchmark]] (OOD) 4.4% through vs. 43% Meta-SecAlign; 93% SEP utility retained vs. 64-80% for weight fine-tuning. White-box GCG: 72%; 14% after adversarial training.

## Sources

- 2026-11-14-semantic-overlays-mitigating-prompt-injection-with-annotatio (arXiv:2608.23873, D135 in [[agentic-evaluation]])

## Connections

- [[activation-steering]] — the same residual-stream intervention principle; overlay is a trained adapter variant
- [[agentdojo]] — benchmark result: 12.8% → 0%
- [[alpacafarm]] — benchmark result: 99.0% → 0.5%
- [[tensortrust-benchmark]] — OOD benchmark result: 4.4% through vs. 43% Meta-SecAlign
- [[agentic-evaluation]] — D135
- [[auctus-systems-and-ops]] — delivery surface #149
- [[jarvis]] — operational injection surface: web clippings, MCP tool outputs, Hermes email ingestion
- [[injecagent]] — prompt-injection benchmark family
