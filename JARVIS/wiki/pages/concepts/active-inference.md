---
title: Active Inference
type: concept
created: 2026-08-07
last_updated: 2026-08-07
sources: [2026-08-07-from-passive-mirrors-to-active-agents-holonic-digital-twins]
tags: [active-inference, free-energy, perception-action, bayesian-brain, agi-architecture]
status: stub
---

# Active Inference

Active inference is an AI/neuroscience framework in which an agent unifies perception, action, and learning under a single objective: **minimizing expected free energy** (a variational quantity that balances accuracy — how well the world model fits sensory data — and complexity — how far beliefs depart from priors). Action is chosen not to maximize reward but to minimize surprise (and its expectation over future states).

First wiki source: arXiv:2608.06227 ([[2026-08-07-from-passive-mirrors-to-active-agents-holonic-digital-twins]]), where active inference is the primary inference engine for each holonic digital twin in HDT-Net.

Prior wiki mention: [[agi-architecture-comparison]] lists Active Inference alongside RL, Universal AI, Causal RL, and Schema-Based Learning as one of five AGI architecture paradigms in a category-theoretic taxonomy (arXiv:2603.28906), but with no implementation details.

## What it adds over standard RL

- **Unified perception and action**: instead of a separate state estimator + policy, a single free-energy minimization covers both: perception updates beliefs to minimize current surprise; action selects to minimize expected future surprise.
- **Belief transmission by cognitive value**: in HDT-Net, agents decide *which beliefs to transmit* based on their cognitive value to the receiver — not bandwidth or latency. This is the multi-agent extension: each agent's outbound message is itself an active-inference action (minimize the receiver's future free energy).
- **No explicit reward function**: the objective is surprise-minimization under a generative model of the world, not a scalar reward. This avoids reward hacking at the formulation level.

## Relation to other wiki concepts

- [[llm-reward-hacking]] — active inference sidesteps the proxy-reward problem by grounding behavior in a generative world model rather than a learned reward signal. Whether LLM-based active inference agents are immune to reward hacking depends on the quality of the generative model.
- [[agi-architecture-comparison]] — Active Inference is one of the five architectures in the category-theoretic taxonomy (arXiv:2603.28906). HDT-Net (arXiv:2608.06227) is the first implementation-grounded source in this wiki for that architecture class.
- [[holonic-digital-twins]] — Active inference is the core inference engine of HDT-Net; the two concepts are paired.
- [[markov-decision-processes]] — active inference can be framed as a generalization of MDPs where the agent maintains a generative model rather than a state-reward table.

## TODO: source needed

This stub draws from an abstract-only clip (arXiv:2608.06227). A fuller source — Friston et al. (2016), Parr & Friston (2019), or a survey — would ground the free-energy formulation, its relationship to variational Bayes, and the empirical evidence for active inference vs. model-based RL in practice.

## Connections

- [[jarvis]] — active inference as a candidate design primitive for JARVIS dispatch: cognitive-value-gated belief transmission between subagents
- [[auctus-systems-and-ops]] — background architectural context for Auctus multi-agent client builds
- [[holonic-digital-twins]] — HDT-Net instantiates active inference in physical-AI systems
- [[agi-architecture-comparison]] — active inference is one of five AGI paradigms in the category-theoretic taxonomy
- [[markov-decision-processes]] — active inference generalizes MDPs via a generative world model
