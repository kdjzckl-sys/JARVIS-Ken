---
title: Prior-Misaligned World Modeling
type: concept
created: 2026-11-05
last_updated: 2026-11-05
sources: [2026-11-05-baba-in-wonderland-online-self-supervised-dynamics-discovery]
tags: [world-models, prior-misalignment, online-learning, executable-world-models, program-synthesis]
status: stub
---

# Prior-Misaligned World Modeling

The regime where an agent must learn a world model under *prior misalignment*: the agent's lexical or semantic priors about the environment are untrustworthy or actively misleading. No rule descriptions, no reward signals, no reliable vocabulary mapping. The agent must induce state-dependent dynamics from interaction evidence alone.

Founding source: arXiv:2605.16725 (Baba in Wonderland / Alice system, NeurIPS 2026). Abstract only.

## The preservation-conflict signal (Alice)

When a candidate world-model update explains a new transition but causes previously-explained transitions to become unexplained, that *preservation conflict* is structural evidence: the current program conflated two or more distinct dynamics classes. Alice exploits these conflicts in two ways:

1. **Hypothesis class refinement** — the broken examples (one per affected class) seed a refined hypothesis class that must simultaneously explain the new transition and restore the lost ones.
2. **Conflict-guided frontier exploration** — the agent directs exploration toward transitions that are novel and underrepresented with respect to the current program, biasing sample collection toward the parts of the state space most likely to surface further conflicts.

## Why this regime matters

Standard RL assumes reward signals that implicitly or explicitly encode the transition law. Rule-description-conditioned synthesis assumes readable, correct, human-readable rules. Prior-misaligned world modeling is the third regime: environments where neither holds — the vocabulary is scrambled, documentation is absent or stale, and reward is unavailable. This is structurally the hardest regime and the most realistic one for deploying agents in novel enterprise environments.

## TODO: source needed

Full Alice paper for detailed numbers; primary sources on program synthesis for world models (e.g., ILASP, learning answer set programs from examples).

## Related

- [[world-models]] — parent concept; prior-misalignment is a fourth axis in the JARVIS cluster
- [[baba-in-wonderland]] — founding entity (benchmark + Alice system)
- [[code-based-world-models]] — adjacent: code/program as the world-model representation
- [[auctus-systems-and-ops]] — delivery relevance: enterprise environments often lack reliable process documentation; preservation-conflict learning applies to agentic workflow induction
- [[jarvis]] — applies to JARVIS agents learning client-specific behaviors from interaction evidence
