---
title: MIRAGE Benchmark
type: entity
created: 2026-09-17
last_updated: 2026-09-17
sources: [2026-09-17-mirage-how-conversation-state-shapes-historical-evidence-use]
tags: [evaluation, multimodal, agent-benchmarks, conversation-state, retrieval]
status: stub
---

# MIRAGE Benchmark

MIRAGE (Multimodal Interaction Retrieval, Attribution, and Grounding Evaluation) is a controlled evaluation framework for measuring historical evidence use in multimodal personal LLM agents under conversation-state variation.

## Design

Holds evidence objects, questions, and scoring fixed while varying only conversation state. Three evaluation axes:

1. **Answerability determination** — can the agent determine whether a question is answerable given its current state?
2. **Source recovery** — can the agent identify the correct source for an answer?
3. **Grounded answer generation** — can the agent answer using the correct historical source?

## Core finding

Pre-compaction depth and post-compaction continuation form distinct, non-monotonic failure regimes — not a single degradation curve. See [[conversational-memory]] (16th axis) and [[eval-safety-gap]] (26th instance).

## Sources

- [[2026-09-17-mirage-how-conversation-state-shapes-historical-evidence-use]] — founding source; arXiv:2609.19059v1; abstract only

## Connections

- [[auctus-systems-and-ops]] — any Auctus long-running agentic deliverable should be evaluated with MIRAGE-style state-variation design
- [[jarvis]] — JARVIS compaction behavior is the primary in-system application
- [[conversational-memory]] — 16th axis; session-boundary failure dimension
- [[agentic-evaluation]] — D67
