---
title: "Privacy-Preserving RAG via Multi-Agent Semantic Rewriting: Achieving Confidentiality Without Compromising Contextual Fidelity"
type: source
created: 2026-06-24
last_updated: 2026-06-24
source_id: 2026-06-24-privacy-preserving-rag-via-multi-agent-semantic-rewriting-ac
raw: raw/web/2026-06-24-privacy-preserving-rag-via-multi-agent-semantic-rewriting-ac.md
sources: []
author: unknown
published: 2026-06
url: https://arxiv.org/abs/2606.24623
tags: [ai, multi-agent, rag, privacy, llm]
status: draft
---

# Privacy-Preserving RAG via Multi-Agent Semantic Rewriting

arXiv cs.AI preprint (arXiv:2606.24623v1). Abstract only — full paper not clipped.

Proposes a three-agent framework for sanitizing retrieved documents before they enter an LLM context, targeting the privacy-leakage attack vector in RAG deployments. Three specialized agents — privacy extraction, semantic analysis, and reconstruction — collaborate to remove sensitive identifiers while preserving semantic content. Evaluated on ChatDoctor and Wiki-PII datasets across 6 LLMs. Operates as an offline preprocessing step (no runtime latency). Code available at https://github.com/foursoils/Privacy-Preserving-RAG.

## Key claims

- **Targeted information exposure reduced from 144 instances to 1** in LLaMA-3-8B (ChatDoctor/Wiki-PII with targeted attacks). **load-bearing** — but abstract-only, treat as preliminary; effect size needs full paper to reproduce.
- **BLEU-1 semantic fidelity score: 0.122** vs existing SAGE method's 0.117 — marginal improvement; the key result is that privacy reduction does not collapse semantic coherence.
- **Zero online latency** — all rewriting is a one-time offline preprocessing step; does not slow live inference.
- Three-agent decomposition: Agent 1 extracts privacy-sensitive identifiers, Agent 2 analyzes semantic dependencies, Agent 3 reconstructs the document with identifiers removed or generalized.

## Quotes

> "Retrieval-Augmented Generation enhances large language models by incorporating external knowledge, but deploying it in sensitive scenarios risks privacy leakage via malicious prompts."

> "We reduced targeted information exposure in LLaMA-3-8B from 144 instances in the baseline to just 1."

## Connections

- [[jarvis]] — applies to any JARVIS dispatch that uses RAG over a knowledge store containing PII (e.g. healthcare briefs, client data in Auctus deliverables)
- [[auctus-systems-and-ops]] — any Auctus multi-agent client build using RAG on sensitive verticals (healthcare admin, RE tenant files) faces this attack vector; sanitization preprocessing belongs in the delivery checklist
- [[multi-agent-llm-privacy]] — second source for this concept; this paper covers the *retrieval-time* attack vector (malicious prompts eliciting PII from retrieved documents); AgentLeak covers *inter-agent channel leakage*; together they define the two dominant privacy surfaces in RAG-augmented multi-agent systems
- [[privacy-preserving-rag]] — concept hub (new stub)
