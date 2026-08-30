---
title: "ProvenanceGuard: Source-Aware Factuality Verification for MCP-Based LLM Agents"
type: source
created: 2026-08-29
last_updated: 2026-08-29
sources: []
raw: raw/web/2026-08-29-provenanceguard-source-aware-factuality-verification-for-mcp.md
source_id: 2026-08-29-provenanceguard-source-aware-factuality-verification-for-mcp
author: unknown
published: unknown
url: https://arxiv.org/abs/2606.18037
tags: [mcp, factuality, source-attribution, evaluation, provenance, multi-agent]
status: draft
---

# ProvenanceGuard: Source-Aware Factuality Verification for MCP-Based LLM Agents

arXiv:2606.18037v3 (cs.AI). Abstract only. Paper #112 in the JARVIS multi-agent cluster.

## Summary

Standard LLM factuality metrics test whether an answer is supported by pooled evidence. They miss a distinct failure mode: a claim may be supported *somewhere* while being attributed to the *wrong source*. ProvenanceGuard names this **cross-source conflation** and introduces a source-aware verifier for MCP-grounded answers.

The verifier consumes captured MCP traces with stable tool IDs, source IDs, and raw outputs. It:
1. Decomposes answers into atomic claims
2. Routes each claim to source-specific evidence (not pooled evidence)
3. Checks support with NLI and a token-alignment proxy
4. Compares stated attribution with the routed source
5. Returns per-claim verdicts plus an answer-level allow/block decision

Blocked answers can be repaired via retrieval-augmented answer revision and re-verified.

## Key claims

- **load-bearing**: "Source attribution is an independent axis for factuality verification in MCP-based agents." Standard factuality metrics can pass a conflated answer while ProvenanceGuard blocks it.
- On 40-trace held-out split (medical domain): block F1 0.802, source accuracy 0.858 over 260 source-eligible claims — outperforms source-blind baselines.
- On harder multi-source benchmark: block F1 0.846, but source-plus-relation accuracy drops to 0.229 — showing exact source ownership is difficult when sources are semantically close.
- In 50 controlled clinical conflation probes: detects all injected attribution swaps with zero retained wrong attribution.
- Repair-and-reverify resolves all blocked answers in the full trace set, often via conservative fallback.

## Evaluation

- 281 medical-domain MCP-agent traces total
- 266-trace adjudicated subset: 2,325 LLM-assisted claim labels split by trace
- 361 held-out labels: human-verified
- 40-trace held-out split: primary evaluation surface

## Connections

- [[auctus-systems-and-ops]] — D47 in [[agentic-evaluation]] (Auctus delivery surface #38): any Auctus client build deploying MCP-grounded agents answering from multiple tool sources must treat source attribution as an independent verification axis alongside pooled factuality; the block F1 0.802 result shows provenance-aware verification is achievable
- [[jarvis]] — JARVIS runs MCP tool calls at every session boundary (Gmail, Google Calendar, Google Drive, Calendly, Neon, Playwright, Supabase, Vercel, etc.); any JARVIS answer synthesized from multiple MCP tool outputs carries cross-source conflation risk; this paper is the design input for a provenance-aware output layer
- [[agentic-evaluation]] — D47: provenance-aware factuality evaluation as an independent dimension orthogonal to pooled-evidence correctness; source-blind baselines systematically miss cross-source conflation even when aggregate factuality is high
- [[eval-safety-gap]] — cross-source conflation is a proxy-target divergence instance: pooled-evidence factuality (the proxy) passes answers that provenance-accurate factuality (the target) blocks; the divergence grows with source count and semantic proximity
- [[hallucination-detection-uq]] — complementary output-layer factuality detection lane: UQ ensembles detect whether a claim is supported by ANY evidence; ProvenanceGuard detects whether it is attributed to the RIGHT evidence; the two checks are orthogonal and both required for full factuality assurance
- [[cross-source-conflation]] — founding source; concept hub for the cross-source attribution failure mode in MCP-grounded agents
