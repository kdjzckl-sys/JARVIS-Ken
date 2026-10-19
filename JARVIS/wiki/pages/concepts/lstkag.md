---
title: LSTKAG (Long/Short-Term Knowledge Augmented Generation)
type: concept
created: 2026-10-19
last_updated: 2026-10-19
sources: [2026-10-19-porimon-an-llm-based-pok-emon-battle-agent-enhanced-by-long]
tags: [llm-agents, knowledge-augmented-generation, memory-augmentation, retrieval, inference-time]
status: stub
---

# LSTKAG (Long/Short-Term Knowledge Augmented Generation)

Inference-time memory augmentation mechanism for LLM-based agents on tasks requiring state-dependent or opponent-aware planning. No fine-tuning required.

## Architecture

Two components operating at different timescales:

- **Short-term KAG**: accumulates past states of the current task instance and feeds them as context to the agent's generation at each decision step. Provides within-episode memory continuity — the agent can reason about how the situation has evolved since the task began.
- **Long-term KAG**: retrieves experience summaries from similar previous task instances based on the current state. Provides cross-episode pattern access without weight updates — analogous to episodic memory retrieval at inference time.

Porimon also pairs LSTKAG with an external API for task-specific precise computation (damage calculation in the Pokémon domain), separating domain knowledge retrieval from live task-state tracking.

## Evidence

Founding source: Porimon (arXiv:2609.32544v2, paper #179 in JARVIS cluster). Evaluated on Pokémon Battles (15,000 battles tournament-like). Short-term KAG + external API contribution confirmed by ablation. **Long-term KAG contribution currently inconclusive** from available experiments — do not treat as validated until a confirming source arrives.

## Relevance to JARVIS / Auctus

**JARVIS**: short-term KAG maps to session-level context accumulation for stateful JARVIS agent dispatches (current task state log as growing context). Long-term KAG maps to the agent result cache and curate.ps1 experience learning layer — LSTKAG formalizes an architecture JARVIS already approximates informally.

**Auctus**: for Auctus client builds deploying agents in repeated or stateful environments (iterative audit, multi-step compliance checking, diagnostic workflows), LSTKAG provides a no-fine-tuning performance improvement path. Caveat: long-term KAG value is unconfirmed experimentally — implement short-term KAG first, validate long-term KAG independently before committing.

# TODO: source needed for confirmation of long-term KAG contribution

## Connections

- [[agentic-evaluation]] — D97: 15,000-battle tournament evaluation of Porimon; ablation shows short-term KAG + external API contribute; long-term KAG inconclusive
- [[jarvis]] — architecture applies to JARVIS stateful agent design
- [[auctus-systems-and-ops]] — delivery surface for repeated/stateful Auctus client agent builds; Auctus delivery surface #105
