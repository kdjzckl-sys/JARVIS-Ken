---
title: Flow-Based Agent Training
type: concept
created: 2026-10-19
last_updated: 2026-10-19
sources: [2026-10-19-r-2-flow-recursive-self-improvement-via-recursive-skill-evol]
tags: [llm-agents, flow-training, skill-evolution, training-paradigm]
status: stub
---

# Flow-Based Agent Training

Applying flow matching (GFlowNet-style training objectives that sample procedures in proportion to reward) to LLM-based agent skill learning and library evolution. Distinct from standard RL (PPO, GRPO) in that it trains the policy to sample trajectories proportionally to their reward rather than to maximize expected reward — which changes the exploration–exploitation tradeoff and the credit-assignment structure.

## Known failure modes (per R²Flow)

1. **Strategy collapse** over tree-structured histories — when execution histories branch, flow training credit diffuses across branches without pooling, collapsing to a narrow strategy. Fix: graph merge (collapse branches that differ only in independent-step ordering).
2. **Frequency-as-benefit bias** — nonnegative flow credit makes frequently-executed skills look valuable even if they don't contribute marginal gain. Fix: signed utility readout invariant to the backward policy.
3. **Task-reward entanglement in library edits** — if library update decisions use the same reward the policy optimizes, the edit loop is circular. Fix: independent verifier evidence + residual-variance plateau trigger.

## Key frameworks

- **R²Flow** (arXiv:2609.33867) — recursive skill evolution via shared-state orchestration graph + versioned library updates; see [[2026-10-19-r-2-flow-recursive-self-improvement-via-recursive-skill-evol]].

## Connections

- [[jarvis]] — entity; JARVIS skill system is the deployment target for this research class
- [[llm-agent-skill-revision]] — concept; flow-based training is one mechanism for the training-time layer
- [[agentic-rl-training]] — concept; sibling paradigm (RL-based vs. flow-based training)
- [[autonomous-skill-mastery]] — concept; SkillMaster is the RL-based counterpart at the same training-time layer

# TODO: source needed
No primary survey of flow-based training for agents yet. R²Flow is the founding source for this concept in this wiki.
