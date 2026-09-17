---
title: α-Robustness (Social Laws)
type: concept
created: 2026-09-17
last_updated: 2026-09-17
sources: [2026-09-17-social-laws-for-multi-agent-coordination-in-stochastic-envir]
tags: [multi-agent, coordination, robustness, formal-methods, stochastic-environments]
status: stub
---

# α-Robustness (Social Laws)

A measure of the guaranteed utility each agent retains while pursuing its optimal single-agent policy in a stochastic, reward-based multi-agent environment, assuming all agents obey the social law.

## Definition

A social law is **α-robust** if every agent, when obeying the law and following its optimal single-agent policy, is guaranteed to achieve at least α of the utility it would achieve as an unconstrained single agent in the same environment. Formally: α ∈ [0,1], where α=1 means no utility loss and α=0 means no guarantee.

## Why it matters

In stochastic multi-agent settings, interference is probabilistic — an agent's actions may sometimes block another's reward signals, not deterministically. The α-robustness measure captures the worst-case guarantee under this uncertainty. It answers the operative design question: "What does each agent give up to participate in the coordinated system?"

- **High α** → strong utility guarantee → the law is safe for agents to accept; more restrictive on coordination behavior
- **Low α** → weak guarantee → agents take substantial individual-utility hits under the law; the law may not be worth imposing

## Verification

α-robustness is verified by reduction to solving a series of [[markov-decision-processes]]. The reduction is the key computational result: it turns "can we bound the utility loss?" into "can we solve these MDPs?", which standard RL tooling handles.

## Relationship to other coordination concepts

- [[social-laws-multi-agent]] — α-robustness is the quantitative viability criterion for a social law
- [[markov-decision-processes]] — the verification reduction; MDPs are the computational substrate
- [[continual-rl-multi-agent]] — α-robustness bounds apply within a Markov game; continual RL formalizes what happens when the game's effective rewards drift (peer policy updates)
- [[auctus-systems-and-ops]] — coordination design gate for multi-agent client builds
- [[jarvis]] — fleet design: α quantifies the cost each JARVIS sub-agent pays to participate in coordinated dispatch
