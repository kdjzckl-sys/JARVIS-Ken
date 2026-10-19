---
title: "R²Flow: Recursive Self-Improvement via Recursive Skill Evolution"
type: source
created: 2026-10-19
last_updated: 2026-10-19
raw: raw/web/2026-10-19-r-2-flow-recursive-self-improvement-via-recursive-skill-evol.md
source_id: 2026-10-19-r-2-flow-recursive-self-improvement-via-recursive-skill-evol
author: unknown (arXiv:2609.33867)
published: 2026
url: https://arxiv.org/abs/2609.33867
sources: []
tags: [llm-agents, skill-evolution, flow-training, self-improvement, reinforcement-learning, jarvis]
status: draft
---

# R²Flow: Recursive Self-Improvement via Recursive Skill Evolution

arXiv:2609.33867v2. Code: https://github.com/beita6969/r2flow. Abstract-only source — claims are preliminary; no full methods section read.

## Summary

R²Flow is a recursive self-improvement framework for LLM-based agents that alternates three operations on a shared-state orchestration graph: (1) policy learning, (2) independent verification, and (3) versioned skill-library updates. The central architectural insight is that the orchestration graph merges execution histories that differ only in the order of independent steps — pooling evidence across equivalent executions and reducing variance in the flow training signal.

Three specific failure modes in existing flow-based agent training are identified and addressed:

1. **Strategy collapse over tree-structured histories** — addressed by graph merging (equivalent orderings → same node, so the flow signal is pooled rather than split across isomorphic branches).
2. **Frequency-as-benefit bias** — nonnegative flow-based credit rewards frequently-used skills as if frequency implied benefit; R²Flow introduces a *flow-share readout* that is invariant to the backward policy, replacing raw usage counts with a normalized contribution metric.
3. **Task-reward entanglement in library edits** — library updates in prior work rest on the same task reward the policy optimizes, creating circular signal; R²Flow gates edits with verifier evidence (independent of policy reward) and uses a *residual-variance plateau* to trigger updates.

The full edit decision is: flow-share readout ranks which skills to change → signed utility determines direction → verifier evidence decides whether the edit is warranted → residual-variance plateau determines when to apply.

## Key claims

- **load-bearing**: The orchestration graph merge (collapsing histories that differ only in independent-step ordering) enables flow training to pool evidence across equivalent executions — the mechanism that avoids strategy collapse.
- **load-bearing**: A signed utility (not nonnegative frequency) is required to correctly rank which skills to promote vs. retire in a flow-based skill library.
- R²Flow improves task accuracy and library-edit precision over heuristic orchestration, RL baselines, and skill-evolution baselines across QA, mathematical reasoning, interactive decision-making, and code generation.
- **load-bearing**: Skills and results transfer across executors — the skill library is executor-agnostic.
- Recursive skill evolution: committed edits reshape the graph the next policy learns on, creating a compounding loop.

## Relationship to existing skill lifecycle frameworks

R²Flow occupies the training-time layer of the [[llm-agent-skill-revision]] lifecycle, alongside [[autonomous-skill-mastery]] (SkillMaster). The two differ in training mechanism:

| Framework | Training mechanism | Key signal |
|---|---|---|
| SkillMaster | DualAdv-GRPO + counterfactual utility | Task reward + counterfactual probe |
| R²Flow | Flow matching + graph merge | Flow-share readout + verifier evidence |

R²Flow is the first in this wiki to address the *strategy collapse* problem in flow-based agent training specifically. SkillMaster does not use flow matching. The two are not directly compared in this abstract.

## Connections

- [[jarvis]] — entity; JARVIS skill files (.claude/agents/) are the deployment class this research targets
- [[llm-agent-skill-revision]] — concept; R²Flow adds a flow-based alternative at the training-time layer
- [[agentic-rl-training]] — concept; flow-based training is a distinct training paradigm alongside the RL methods cataloged here
- [[autonomous-skill-mastery]] — concept; sibling training-time framework (SkillMaster uses RL, R²Flow uses flow matching)
- [[flow-based-agent-training]] — concept stub; the broader class of flow matching applied to agent training
- [[library-drift-governance]] — concept; R²Flow's versioned library + verifier-gated edits is a training-time analog to the fleet-level governance pattern
