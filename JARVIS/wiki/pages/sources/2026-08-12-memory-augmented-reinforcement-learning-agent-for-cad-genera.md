---
title: "Memory-Augmented Reinforcement Learning Agent for CAD Generation"
type: source
created: 2026-08-13
last_updated: 2026-08-13
source_id: 2026-08-12-memory-augmented-reinforcement-learning-agent-for-cad-genera
raw: raw/web/2026-08-12-memory-augmented-reinforcement-learning-agent-for-cad-genera.md
author: unknown
published: unknown
url: https://arxiv.org/abs/2605.19748
sources: []
tags: [reinforcement-learning, llm-agents, memory-systems, cad-generation, agentic-retrieval]
status: stub
---

# Memory-Augmented Reinforcement Learning Agent for CAD Generation

arXiv:2605.19748v2 (cs.AI). Auto-clipped from arXiv AI feed 2026-08-12. Abstract only.

## Summary

Proposes a memory-augmented RL framework for automated CAD model generation — a domain characterized by long operation sequences, diverse operation types, and hard geometric constraints. Prior LLM-based generation approaches fail because reasoning chains break under complexity and error-correction is reactive and shallow. The framework encapsulates the underlying geometric kernel as a structured toolchain callable by the agent, building a closed-loop pipeline: design intent understanding → global planning → execution → multi-dimensional verification. A dual-track memory module (case library for past CAD examples + skill library for reusable geometric procedures) is paired with a dynamic utility retrieval algorithm — RL optimizes the retrieval policy, not just embedding similarity — enabling the agent to avoid retrieval traps and improve via online self-correction without extra labeled data.

## Key claims

- **load-bearing**: "By introducing reinforcement learning into retrieval and policy optimization, the agent can effectively avoid retrieval traps in which examples are semantically similar but geometrically infeasible, enabling online self-correction and continual evolution without additional large-scale annotated data."
- The dual-track memory distinguishes between example *cases* (instances) and *skills* (reusable procedures) — two memory tiers mapped onto the CLS hippocampal/neocortical split.
- A dynamic utility retrieval algorithm governs which memory items are surfaced — utility is optimized via RL rather than being proxied by embedding cosine similarity alone.
- Experiments show "significant improvement in both success rate and geometric consistency on complex CAD model generation tasks." (specific benchmarks and numeric results not in abstract)
- The structured toolchain design — geometric kernel exposed as typed callable tools — is the constraint-boundary that makes retrieval-trap the primary failure mode: similarity is computable in embedding space, feasibility is only checkable through the kernel.

## Connections

- [[jarvis]] — RL-optimized retrieval policy is directly relevant to JARVIS's hybrid recall system; retrieval-trap is a failure mode for any memory system relying on semantic similarity in constraint-heavy agent tasks
- [[auctus-systems-and-ops]] — dual-track memory + RL-optimized retrieval applies to Auctus client builds where agent skill libraries accumulate; RL utility scoring is the complement to [[library-drift-governance]] (what stays) — it governs what gets retrieved
- [[agentic-rl-training]] — fifth orthogonal axis: RL applied to the retrieval policy over a dual-track memory module in a structured-toolchain agent; orthogonal to LiteResearcher (environment), Role-Agent (process rewards), ACEvo (co-evolved distribution), CuSearch (batch sampling)
- [[conversational-memory]] — dual-track case/skill memory with RL-driven utility retrieval is the twelfth architecture axis documented in the wiki
- [[retrieval-trap]] — founding source for this failure mode concept (semantic similarity ≠ task feasibility under hard domain constraints)
- [[library-drift-governance]] — complementary governance view: library-drift addresses *what accumulates* in the skill library; retrieval-trap addresses *what gets retrieved* from it — both problems compound as the library grows
