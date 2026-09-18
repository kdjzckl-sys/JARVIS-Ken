---
title: Multi-Agent LLM Privacy
type: concept
created: 2026-06-16
last_updated: 2026-09-17
sources: [2026-06-16-agentleak-a-benchmark-for-internal-channel-privacy-leakage-i, 2026-06-16-dynadebate-breaking-homogeneity-in-multi-agent-debate, 2026-06-24-privacy-preserving-rag-via-multi-agent-semantic-rewriting-ac, 2026-09-17-asleval-measuring-privacy-exposure-displacement-in-llm-agent]
tags: [multi-agent, llm, privacy, security, rag, evaluation, session-boundary]
status: stub
last_updated: 2026-09-17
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

## Defense: retrieval-time sanitization

[[2026-06-24-privacy-preserving-rag-via-multi-agent-semantic-rewriting-ac]] adds a second, distinct privacy attack vector: in RAG-augmented systems, malicious prompts can elicit PII embedded in retrieved documents before generation. This is separate from C2 inter-agent channel leakage — it operates at the retrieval-context boundary, not the agent message boundary.

Proposed fix: multi-agent semantic rewriting (privacy extraction → semantic analysis → reconstruction) as offline preprocessing — removes sensitive identifiers while preserving semantic content (BLEU-1 0.122 vs SAGE's 0.117). Reduces targeted exposure from 144 instances to 1 in LLaMA-3-8B. See [[privacy-preserving-rag]].

**Two-surface model for RAG-augmented multi-agent systems:**
1. **Retrieval-time leakage** — malicious prompts elicit PII from retrieved content → mitigate with semantic rewriting preprocessing
2. **Channel leakage** (AgentLeak) — PII leaks through C2 inter-agent messages at 68.8% → mitigate with channel-level audit

## Session-boundary completeness failure (ASLEval, 2026-09-17)

arXiv:2609.18864 introduces [[privacy-exposure-displacement]]: the mismatch between a local evaluation proxy (single exit) and target-grounded session exposure across all visible exits. Core finding: **expected-outlet-only view misses 46.9% of exposure recovered by the visible-exit union**. This is the third distinct privacy surface in multi-agent systems, orthogonal to channel leakage and RAG sanitization.

ASLEval's three-part design: pre-registered hidden target set (removes moving-goalposts) + enumeration of all declared visible exits (completeness gate) + internal traces reserved for diagnosis (early-warning signal). Schema-aligned internal evidence precedes visible exposure at the request/probe level — internal trace monitoring is the advance warning mechanism.

Privacy-utility tradeoff confirmed: reducing model-visible returns limits exposure paths but eliminates normal task success.

## Three-surface model (synthesized)

1. **Channel leakage** (AgentLeak): inter-agent messages (C2) leak at 68.8% vs 27.2% final output — internal channels dominate in coordinator-worker architectures
2. **Retrieval-time leakage** (privacy-preserving RAG): malicious prompts elicit PII from retrieved context at the RAG boundary
3. **Session-boundary completeness failure** (ASLEval): even output-layer audits covering all final responses miss ~47% of session exposure by ignoring non-designated visible exits

Each surface requires separate mitigation: channel auditing, retrieval sanitization, and visible-exit-union enumeration respectively. None substitutes for the others.

## Related

- [[jarvis]] — entity; JARVIS dispatch layer is a session-boundary target for all three surfaces; internal trace monitoring is the early-warning signal for channel + session-boundary leakage
- [[auctus-systems-and-ops]] — entity; builds multi-agent client deliverables; visible-exit-union audit required on all enterprise deployments
- [[privacy-exposure-displacement]] — founding concept for the session-boundary completeness surface; fourth source of this page
- [[privacy-preserving-rag]] — sibling concept; covers the retrieval-time attack vector in detail
- [[llm-agent-isolation-taxonomy]] — five-boundary taxonomy; visible exits correspond to the crossing points across those boundaries
- [[eval-safety-gap]] — ASLEval is the 25th instance; privacy-specific proxy-target divergence (expected outlet vs. visible-exit union)
- [[llm-sycophancy]] — sibling concept in the LLM behavioral-risk space
- [[multi-agent-debate]] — sibling concept; reasoning-homogeneity failure mode in the same architectural class
- [[2026-06-16-agentleak-a-benchmark-for-internal-channel-privacy-leakage-i]] — primary source on channel leakage (abstract only)
- [[2026-06-24-privacy-preserving-rag-via-multi-agent-semantic-rewriting-ac]] — second source; retrieval-time sanitization defense
- [[2026-09-17-asleval-measuring-privacy-exposure-displacement-in-llm-agent]] — fourth source; session-boundary completeness failure + visible-exit-union requirement

# TODO: source needed
Full paper AgentLeak (arXiv:2602.11510) not yet clipped — abstract only. Ingest the methods and results sections for channel definitions (C3, C4, C6, C7) and per-domain breakdowns.
