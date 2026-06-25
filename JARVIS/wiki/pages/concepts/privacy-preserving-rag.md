---
title: Privacy-Preserving RAG
type: concept
created: 2026-06-24
last_updated: 2026-06-24
sources: [2026-06-24-privacy-preserving-rag-via-multi-agent-semantic-rewriting-ac]
tags: [rag, privacy, multi-agent, llm]
status: stub
---

# Privacy-Preserving RAG

Techniques for deploying Retrieval-Augmented Generation (RAG) in privacy-sensitive contexts without leaking confidential information from the retrieved knowledge base. The attack vector: a malicious or compromised prompt can elicit PII or other sensitive data embedded in retrieved documents by manipulating the LLM's generation toward disclosure.

## Semantic rewriting approach

The founding source ([[2026-06-24-privacy-preserving-rag-via-multi-agent-semantic-rewriting-ac]]) addresses this via multi-agent semantic rewriting — a three-agent pipeline (privacy extraction → semantic analysis → reconstruction) that sanitizes retrieved documents **before** they enter the LLM context. Key properties:

- Removes sensitive identifiers without collapsing semantic content (BLEU-1 0.122 vs SAGE's 0.117)
- Operates as offline preprocessing — zero online latency
- Reduces targeted exposure from 144 instances to 1 in LLaMA-3-8B (ChatDoctor/Wiki-PII datasets, 6 LLMs tested)

One source, abstract only — treat as preliminary.

## Relevance

Sits at the intersection of [[multi-agent-llm-privacy]] (which covers inter-agent channel leakage) and RAG system design. Together they define the two dominant privacy exposure surfaces in RAG-augmented multi-agent deployments:

1. **Retrieval-time leakage** (this concept) — malicious prompts elicit PII from retrieved content before or during generation
2. **Channel leakage** (AgentLeak / [[multi-agent-llm-privacy]]) — PII leaks through inter-agent messages at 68.8% vs 27.2% final-output rate

## Related

- [[jarvis]] — entity; any JARVIS subagent using RAG over sensitive knowledge stores faces the retrieval-time attack vector
- [[auctus-systems-and-ops]] — entity; Auctus RAG-based client deliverables in healthcare + RE need retrieval-time sanitization before the RAG layer is exposed to untrusted inputs
- [[multi-agent-llm-privacy]] — sibling concept; covers inter-agent channel leakage (the other dominant privacy surface)
- [[2026-06-24-privacy-preserving-rag-via-multi-agent-semantic-rewriting-ac]] — founding source

# TODO: source needed
Full paper (arXiv:2606.24623) not yet clipped — abstract only. Ingest methods + results sections for per-model/per-dataset breakdowns and the privacy extraction agent's identifier taxonomy.
