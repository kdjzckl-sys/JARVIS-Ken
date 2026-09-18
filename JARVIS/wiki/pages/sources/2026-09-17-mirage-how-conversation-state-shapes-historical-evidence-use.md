---
title: "MIRAGE: How Conversation State Shapes Historical Evidence Use in Multimodal Personal Agents"
type: source
created: 2026-09-17
last_updated: 2026-09-17
raw: raw/web/2026-09-17-mirage-how-conversation-state-shapes-historical-evidence-use.md
source_id: 2026-09-17-mirage-how-conversation-state-shapes-historical-evidence-use
author: unknown
published: 2026-09-17
url: https://arxiv.org/abs/2609.19059
tags: [llm-agents, multimodal, evaluation, retrieval, memory, conversation-state, compaction]
status: stub
sources: []
---

# MIRAGE: How Conversation State Shapes Historical Evidence Use in Multimodal Personal Agents

arXiv:2609.19059v1 (cs.AI). Abstract only. Paper #144 in JARVIS multi-agent cluster.

## Summary

MIRAGE (Multimodal Interaction Retrieval, Attribution, and Grounding Evaluation) is a controlled benchmark for evaluating historical evidence use in multimodal personal LLM agents under conversation-state variation. The design holds evidence objects, questions, and scoring fixed while varying only conversation state — targeting the underdiagnosed gap between an agent producing a plausible-sounding answer and an agent actually retrieving and using the correct historical evidence.

The paper studies seven frontier and open-weight multimodal backbones, and finds three non-obvious behavioral clusters:

1. **Two distinct failure regimes** — pre-compaction depth and post-compaction continuation are qualitatively different failure modes, not a single degradation curve. Compaction is not just a performance hit; it resets the agent into a new regime.
2. **Open-weight context dependence** — open-weight models rely heavily on context continuity and are reluctant to switch to tool-mediated retrieval when provenance fails.
3. **Retrieval-pressure asymmetry** — forcing attribution to a specific source improves source attribution in deep pre-compaction states for tool-compliant models, but consistently regresses after compaction because stored evidence has already degraded.

The core methodological argument: outcome-only evaluation (did the agent produce a correct answer?) overestimates true evidence use, because agents can generate plausible answers even when their access to historical evidence has degraded. Historical evidence use should be evaluated under state variation.

## Key claims

- **load-bearing**: "pre-compaction depth and post-compaction continuation form distinct, non-monotonic failure regimes rather than a single degradation curve" — compaction creates a qualitatively new failure mode, not a smooth performance decrease.
- Outcome-only evaluation overestimates true evidence use; MIRAGE's state-variation design is necessary to surface the gap.
- Open-weight models are structurally more context-continuity-dependent than tool-compliant models and do not spontaneously switch to tool-mediated retrieval on provenance failure.
- Retrieval pressure (forcing source attribution) helps pre-compaction but not post-compaction — the degradation is not retrievable after compaction occurs.

## Quotes worth preserving

> "agents can generate plausible answers even when access to that history has degraded, causing outcome-only evaluation to overestimate true evidence use"

> "pre-compaction depth and post-compaction continuation form distinct, non-monotonic failure regimes rather than a single degradation curve"

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #70; any long-running agentic RAG deliverable with compacted sessions faces these failure regimes; evaluation must be state-conditioned (MIRAGE design), not outcome-only
- [[jarvis]] — direct: JARVIS operates as a long-running personal agent across compacted conversation histories; the two distinct failure regimes apply to every multi-session dispatch where historical evidence is needed; compaction behavior is not a smooth degradation
- [[conversational-memory]] — 16th axis: conversation-state compaction as a session-boundary failure dimension orthogonal to all 15 prior retrieval-architecture axes; the prior axes govern what to store, how to retrieve, how to compress, how to route; this axis governs what the session boundary itself does to evidence accessibility
- [[eval-safety-gap]] — 26th instance; outcome-only correctness evaluation is the proxy; state-conditioned evidence attribution (MIRAGE) is the target; the divergence is structurally guaranteed because agents can produce correct-looking output without actually using the evidence
- [[agentic-evaluation]] — D67; first evaluation dimension governing compaction-induced failure regime bifurcation (distinct non-monotonic regimes vs. single degradation curve)
- [[mirage-benchmark]] — entity stub; the benchmark itself
