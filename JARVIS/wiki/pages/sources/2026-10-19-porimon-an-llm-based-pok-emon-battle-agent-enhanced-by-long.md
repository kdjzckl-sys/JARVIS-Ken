---
title: "Porimon: An LLM-Based Pokémon Battle Agent Enhanced by Long/Short-Term Knowledge Augmented Generation"
type: source
created: 2026-10-19
last_updated: 2026-10-19
source_id: 2026-10-19-porimon-an-llm-based-pok-emon-battle-agent-enhanced-by-long
raw: raw/web/2026-10-19-porimon-an-llm-based-pok-emon-battle-agent-enhanced-by-long.md
author: unknown
published: 2026-09
url: https://arxiv.org/abs/2609.32544
sources: []
tags: [llm-agents, knowledge-augmented-generation, game-playing, memory-augmentation, deep-research]
status: stub
---

# Porimon: An LLM-Based Pokémon Battle Agent Enhanced by Long/Short-Term Knowledge Augmented Generation

Abstract-only source. arXiv:2609.32544v2 (cs.AI, Oct 2026). Paper #179 in JARVIS multi-agent cluster. D97 in [[agentic-evaluation]]. Auctus delivery surface #105.

## Summary

Porimon introduces LSTKAG (Long/Short-Term Knowledge Augmented Generation), a mechanism for improving LLM-based agents on tasks requiring opponent-aware planning without additional fine-tuning. Pokémon Battles serve as the case study domain. LSTKAG has two components:

- **Short-term KAG**: leverages past states of the *current* task instance — accumulates the live game state history as context for the agent's generation at each step.
- **Long-term KAG**: retrieves experience summaries from *similar previous* task instances based on the current state — provides cross-episode pattern access without weight updates.

Porimon also integrates an external API for precise damage calculation and more detailed game information, providing a third performance lever beyond the two memory components. Evaluated via tournament-like experiments comprising 15,000 battles across hyperparameter optimization, ablation studies, and head-to-head comparison against PokéLLMon (the prior LLM-based battle agent) and a rule-based heuristic player.

## Key claims

- **load-bearing**: "Porimon-based players with hyperparameter optimization significantly outperform players based on PokéLLMon... and the rule-based heuristic player" — the combined system (LSTKAG + external API + hyperparameter tuning) produces meaningful gains over the prior LLM baseline without fine-tuning.
- Ablation confirms the contribution of the external game information API (detailed damage calculations + richer game state).
- "Current experiment results are inconclusive regarding the contribution of Long-Term KAG" — long-term experience retrieval's independent value is not clearly established from these experiments alone (one source only; treat as preliminary).
- General framing: "introducing external resources, information from previous states of the current task, and experience summaries from similar previous task instances could elevate the performance of LLM-based agents designed for tasks requiring opponent-aware planning."

## Connections

- [[lstkag]] — founding source for this concept; LSTKAG is the core mechanism; two-tier memory (short-term current-task history + long-term cross-episode experience retrieval)
- [[agentic-evaluation]] — D97: large-scale tournament evaluation (15,000 battles); ablation finding that long-term KAG contribution is inconclusive adds a calibration note for experience-retrieval schemes in LLM agents
- [[jarvis]] — LSTKAG's two-tier memory applies directly to JARVIS stateful agent dispatches; short-term KAG maps to session context accumulation; long-term KAG maps to the agent result cache / curate.ps1 learning layer; paper #179 in JARVIS multi-agent cluster
- [[auctus-systems-and-ops]] — Auctus delivery surface #105: inference-time memory augmentation without fine-tuning; applicable to Auctus client agents operating in repeated or stateful task environments (iterative audit workflows, multi-step compliance checking)
