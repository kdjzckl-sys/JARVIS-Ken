---
title: Multi-Agent LLM Privacy
type: concept
created: 2026-06-16
last_updated: 2026-06-16
sources: [2026-06-16-agentleak-a-benchmark-for-internal-channel-privacy-leakage-i, 2026-06-16-dynadebate-breaking-homogeneity-in-multi-agent-debate, 2026-06-24-privacy-preserving-rag-via-multi-agent-semantic-rewriting-ac]
tags: [multi-agent, llm, privacy, security, rag]
status: stub
last_updated: 2026-06-24
---

# Multi-Agent LLM Privacy

Privacy risks that arise from multi-agent LLM coordination patterns, distinct from single-agent output-level risks. The core finding from AgentLeak (2026-06-16-agentleak-a-benchmark-for-internal-channel-privacy-leakage-i) is that architectural coordination channels — inter-agent messages, shared memory, tool arguments — are the dominant leakage surface, not final outputs.

## Key distinction from single-agent privacy

Multi-agent systems *reduce* final-output leakage (27.2% vs 43.2% in single-agent mode) but *increase* total system exposure to 68.9% (aggregated across C1 final output, C2 inter-agent messages, C5 shared memory). Output-level audits — the standard tool — miss 41.7% of violations. The system looks safer at the output boundary while being more exposed inside.

## Channels (AgentLeak taxonomy)

AgentLeak instruments 7 pathways (C1–C7) in a coordinator-worker setting:
- **C1**: Final output — 27.2% leakage rate
- **C2**: Inter-agent messages — 68.8% leakage rate (**load-bearing: highest-leakage channel**)
- **C5**: Shared memory — part of the 68.9% aggregated total

C2 ≥ C1 holds across all five production LLMs tested (GPT-4o, GPT-4o-mini, Claude 3.5 Sonnet, Mistral Large, Llama 3.3 70B) and all four domains (healthcare, finance, legal, corporate). This cross-model, cross-domain consistency is the durable architectural finding — it's not a model quirk.

## Relevance

[[jarvis]] runs a coordinator-worker dispatch pattern matching the AgentLeak benchmark setting. Current Ultron audit methodology focuses on final outputs; this benchmark says that misses most of the exposure. [[auctus-systems-and-ops]] builds multi-agent AI systems for clients in healthcare, real estate, and adjacent domains — all touch PII-adjacent data, so internal-channel privacy is a delivery checklist item, not an afterthought.

## Related

- [[jarvis]] — entity; runs multi-agent coordinator-worker dispatch (Mercedes / BMW / Aston / Ultron / Ford / etc.)
- [[auctus-systems-and-ops]] — entity; builds multi-agent client deliverables
- [[llm-sycophancy]] — sibling concept in the LLM behavioral-risk space
- [[multi-agent-debate]] — sibling concept; DynaDebate covers the reasoning-homogeneity failure mode in the same class of systems (debate degenerates to majority voting without path diversity)
- [[2026-06-16-agentleak-a-benchmark-for-internal-channel-privacy-leakage-i]] — primary source (one source, abstract only)
- [[2026-06-16-dynadebate-breaking-homogeneity-in-multi-agent-debate]] — sibling source; different failure mode (homogeneity) in the same architectural space

# TODO: source needed
Full paper (arXiv:2602.11510) not yet clipped — abstract only. Ingest the methods and results sections for channel definitions (C3, C4, C6, C7) and per-domain breakdowns.
