---
title: "MemFly: On-the-Fly Memory Optimization via Information Bottleneck"
type: source
created: 2026-08-06
last_updated: 2026-08-06
raw: raw/web/2026-08-06-memfly-on-the-fly-memory-optimization-via-information-bottle.md
source_id: 2026-08-06-memfly-on-the-fly-memory-optimization-via-information-bottle
author: unknown
published: unknown
url: https://arxiv.org/abs/2602.07885
sources: []
tags: [llm, memory, retrieval, compression, information-bottleneck]
status: draft
---

# MemFly: On-the-Fly Memory Optimization via Information Bottleneck

arXiv:2602.07885v2 (cs.AI). Abstract only. Authors not in clip.

## Summary

MemFly addresses a named dilemma in long-term LLM agent memory: existing frameworks must choose between (a) compressing redundant information efficiently and (b) maintaining precise retrieval accuracy for downstream tasks. MemFly proposes a unified solution grounded in information bottleneck theory. The framework evolves memory "on the fly" — compressing continuously as interactions accumulate, not as a one-time preprocessing step — via a gradient-free optimizer that minimizes compression entropy while maximizing relevance entropy simultaneously. The compressed result is organized as a stratified memory structure for efficient storage. Retrieval is handled by a hybrid mechanism integrating three pathways — semantic, symbolic, and topological — with iterative refinement to handle complex multi-hop queries. Claims to substantially outperform SOTA baselines in memory coherence, response fidelity, and accuracy. Abstract only; specific benchmark names, numerical results, and model sizes not in the clip.

## Key claims

- **Information-bottleneck framing**: memory compression is cast as an information-bottleneck problem — minimize compression entropy (how much structure is lost) while maximizing relevance entropy (how much task-relevant signal is preserved). Gradient-free optimizer means no additional training required.
- The dual-objective optimization produces a stratified memory structure. "Stratified" implies hierarchical tiers, but the structural details (how many tiers, what determines tier assignment) are not specified in the abstract.
- Hybrid retrieval: semantic + symbolic + topological pathways fused, with iterative refinement for multi-hop queries. This extends beyond the flat semantic + lexical hybrid documented in [[conversational-memory]] and [[hybrid-retrieval]] — adding a topological (graph-structure) pathway and an iterative query-revision loop.
- Claims "substantially outperforms state-of-the-art baselines in memory coherence, response fidelity, and accuracy" (one source only — abstract self-report, no independent replication available here).

## Relationship to JARVIS recall architecture

JARVIS currently runs verbatim-chunk retrieval (ripgrep + fastembed + RRF). MemFly's compression layer is an alternative to verbatim storage — it compresses at the memory write step rather than at retrieval time. The information-bottleneck framing is the principled theoretical basis for when compression is safe: compress only what loses minimal relevance entropy. This is the first documented compression theory in [[conversational-memory]]; all prior axes (verbatim chunks, E-mem, GraphRAG, semantic enrichment, multimodal ingestion, ToC-guided retrieval, adaptive KG retrieval, the CLS ceiling) address storage and retrieval quality without formalizing when compression is permissible. Relationship to verbatim-chunk rule: the verbatim-chunk finding (2026-06-15) shows that *lossy extraction* beats verbatim by 0pp — extraction always loses. MemFly's claim is that a correctly-configured information-bottleneck compressor loses less than naive extraction. Consistent if MemFly actually preserves relevance entropy; contradictory only if its compression is as lossy as naive extraction. Cannot evaluate without full-text and benchmark details.

## Connections

- [[jarvis]] — primary entity; JARVIS recall architecture is the direct application context
- [[auctus-systems-and-ops]] — entity; applies to Auctus client builds with long-running persistent agent memory
- [[conversational-memory]] — concept hub; MemFly adds as the 10th architecture axis (compression layer within the lookup tier)
- [[hybrid-retrieval]] — concept; MemFly's retrieval path extends hybrid retrieval with a topological pathway and iterative refinement
