---
title: "World-Model Collapse as a Phase Transition"
type: source
created: 2026-11-14
last_updated: 2026-11-14
source_id: 2026-11-14-world-model-collapse-as-a-phase-transition
raw: raw/web/2026-11-14-world-model-collapse-as-a-phase-transition.md
author: unknown
published: unknown
url: https://arxiv.org/abs/2606.31399
sources: []
tags: [world-models, long-horizon, phase-transition, language-agents, agentic-evaluation]
status: draft
---

# World-Model Collapse as a Phase Transition (arXiv:2606.31399v3)

arXiv:2606.31399v3, cs.AI. Auto-clipped 2026-11-14. Abstract only.

## Summary

Studies whether long-horizon language agents show a phase-transition in their ability to maintain an accurate representation of an evolving world state. Uses a deterministic task family with known ground truth at every step — a stronger epistemic guarantee than most benchmark setups. A large grid search over six parameters (state size, state dependency, horizon, number of available actions, observation mode, frequency of state changes) produces a phase diagram with three regions: low-stress (consistent success), narrow transition band (sharp drop), and high-stress (consistent failure). Stronger models push the critical boundary later but do not eliminate the sharp transition. The mechanism is identified step-by-step: the agent loses track of the true world state before its actions become invalid — the agent is not choosing a bad action from a correct world model; it is acting from a corrupted one.

## Key claims

- **load-bearing**: "Stronger models reach the critical boundary later but do not eliminate the sharp transition" — world-model collapse is a structural property of long-horizon agent architectures, not a capability gap closed by scaling alone.
- The phase transition is sharp, not gradual: a small change in a task parameter near the critical boundary causes sudden collapse, while the same change far from the boundary leaves behavior nearly unchanged.
- Collapse mechanism is world-state corruption before action invalidity — the agent acts from a wrong world model, not from a correct world model with bad action selection. These are distinct failure modes.
- Six parameters contribute to the phase diagram: state size, state dependency, horizon, number of available actions, observation mode, frequency of state changes.
- World-model collapse is "a measurable bottleneck for long-horizon agents" — the paper frames it as an engineering constraint, not just a research curiosity.

## Quotes worth preserving

> "near a critical boundary, the same small change causes a sudden collapse"

> "the agent is not merely choosing a bad action; it is acting from a corrupted world"

> "Stronger models reach the critical boundary later but do not eliminate the sharp transition"

> "These results make world-model collapse a measurable bottleneck for long-horizon agents."

## Connections

- [[jarvis]] — JARVIS fleet agents operate over long horizons; world-model collapse is the structural failure mode above a task-complexity threshold that no amount of model strength eliminates; the phase diagram framing gives a principled way to characterize where JARVIS agents sit relative to the critical boundary.
- [[auctus-systems-and-ops]] — Auctus deploys long-horizon agents in client workflows; the sharp-transition finding means client deployments that add steps or expand scope can hit sudden failure (not graceful degradation) if they cross a critical boundary. D137 in [[agentic-evaluation]]. Auctus delivery surface #151.
- [[world-models]] — founding source for the collapse-as-phase-transition mechanism; extends the existing degradation-at-long-horizon finding with sharp-transition characterization and a measurable phase diagram.
- [[long-horizon-terminal-evaluation]] — adds phase-diagram framing to the stress-analysis picture; complements CivBench's commitment-failure metrics with a structural collapse mechanism.
- [[agent-drift]] — related but mechanistically distinct: drift (TACT) is gradual, steerable via activation steering; collapse (this paper) is sharp, structural, and not eliminated by stronger models. Both are long-horizon failure modes with different engineering responses.
