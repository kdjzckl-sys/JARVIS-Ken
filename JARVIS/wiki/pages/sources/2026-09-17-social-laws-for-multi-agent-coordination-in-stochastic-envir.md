---
title: "Social Laws for Multi-agent Coordination in Stochastic Environments"
type: source
created: 2026-09-17
last_updated: 2026-09-17
source_id: 2026-09-17-social-laws-for-multi-agent-coordination-in-stochastic-envir
raw: raw/web/2026-09-17-social-laws-for-multi-agent-coordination-in-stochastic-envir.md
author: unknown
published: 2026-09-17
url: https://arxiv.org/abs/2609.18929
sources: []
tags: [multi-agent, coordination, social-laws, stochastic-environments, markov-decision-processes, agentic-ai]
status: stub
---

# Social Laws for Multi-agent Coordination in Stochastic Environments

arXiv:2609.18929v1 (cs.AI cross-submission). Paper #142 in JARVIS multi-agent cluster. Auctus delivery surface #68. Abstract only.

## Summary

Extends the social-laws paradigm for multi-agent coordination from deterministic, goal-based settings to stochastic, reward-based environments. Proposes a formal framework for defining and verifying the robustness of social laws under various conditions. The core contribution is α-robustness: a measure of the guaranteed utility each agent retains while pursuing its optimal single-agent policy, given that all agents obey the social law. Robustness verification is achieved by reduction to solving a series of Markov decision processes. Empirical evaluation on toy environments demonstrates the framework.

## Key claims

- Prior social-law research was limited to deterministic, goal-based multi-agent settings — this is the first formal extension to stochastic, reward-based environments.
- **load-bearing**: α-robustness quantifies what each agent is guaranteed to retain under a social law, assuming universal compliance. This is the operative viability criterion for deploying a social law in a multi-agent system.
- Robustness verification reduces to solving a series of MDPs — meaning standard RL tooling (value iteration, policy gradient) is directly applicable to verifying whether a proposed social law is safe to deploy.
- Toy-environment empirical evaluation illustrates the framework's potential.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #68: any Auctus multi-agent client build that deploys cooperative agents (inter-agent coordination, task-decomposition, constrained parallel execution) can use the social-law formalism to design explicit coordination rules with certified utility retention; α-robustness gives the bound on what each agent keeps under the law vs. unconstrained execution; MDP verification is implementable with standard RL solvers; paper #142 in JARVIS cluster
- [[jarvis]] — JARVIS multi-agent fleet (coordinator + worker agents, dispatch + execution) is the in-house instance; social laws are a formal alternative to ad-hoc prompt-level coordination rules; α-robustness answers "what does each agent give up to participate in the coordinated system?"
- [[social-laws-multi-agent]] — founding source for this concept; establishes stochastic extension of the social-law formalism
- [[alpha-robustness]] — founding source; defines and motivates the α-robustness measure
- [[markov-decision-processes]] — the verification approach reduces directly to MDP solving; extends the MDP page's "decentralized Markov game" axis with a verification-via-MDP-reduction axis
- [[multi-agent-social-emergence]] — complementary framing: social emergence (Artificial Leviathan) documents top-down governance arising under survival pressure; this paper provides the formal design-time tool for imposing coordination laws rather than waiting for them to emerge
- [[continual-rl-multi-agent]] — related: continual RL in decentralized Markov games formalizes how peer policy drift affects a focal agent; social laws are one mechanism for constraining that drift
