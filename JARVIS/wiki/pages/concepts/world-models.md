---
title: World Models
type: concept
created: 2026-10-19
last_updated: 2026-11-14
sources: [2026-11-14-world-model-collapse-as-a-phase-transition, 2026-11-05-reinforcement-learning-in-gui-agents-a-survey-toward-digital, 2026-11-05-baba-in-wonderland-online-self-supervised-dynamics-discovery, 2026-10-19-metro-wm-long-horizon-latent-planning-with-realisable-sub-go, 2026-10-27-latent-goal-prediction-from-language-for-model-based-plannin]
tags: [world-models, planning, deep-learning, jepa, agents]
status: stub
---

# World Models

Internal representations of environment dynamics that enable an agent to simulate future states, plan ahead, and derive sub-goals without repeatedly interacting with the real environment.

## JEPA (Joint-Embedding Predictive Architectures)

JEPA world models produce strong zero-shot goal-reaching planners for short horizons via model-predictive control. Two limitations become apparent at long horizons:

1. Short planning horizon — direct JEPA MPC degrades rapidly as horizon extends.
2. Latent sub-goal unrealisability — hierarchical extensions that predict intermediate latent sub-goals routinely emit physically unrealisable states (Metro-WM founding finding, abstract only).

Metro-WM resolves (2) by replacing latent sub-goal *generation* with *retrieval* from a graph of observed frames. See [[hierarchical-planning]] for the full finding.

## Variants in the JARVIS cluster

- [[code-based-world-models]] — code-based multi-agent world simulators (ChronoAgentic axis)
- [[text-based-world-modeling]] — text-based RL world modeling formalized as steerable transition-dynamics (MDLM axis, arXiv:2607.16204)
- JEPA-based visual world models — this page (Metro-WM axis, arXiv:2609.31868; LAGO language-grounded variant, arXiv:2606.20627)
- Executable/program-based online world models — this page (Baba in Wonderland / Alice axis, arXiv:2605.16725; see [[prior-misaligned-world-modeling]])
- GUI world-model-based training — this page (RL-GUI survey axis, arXiv:2604.27955v2; latency-driven motivation distinct from accuracy-driven variants above)

## LAGO: language-grounded JEPA planning (2026-10-27)

LAGO (arXiv:2606.20627) is a third JEPA world model variant that grounds language instructions as latent subgoal sequences in the world model's own latent space — no separate VLM required. A single predictor and a single regression objective train both action-conditioned dynamics prediction and language grounding simultaneously. Key empirical finding: language grounding via the world model's internal latent space **outperforms external vision-language reward models, including one that plans with ground-truth dynamics** (2026-10-27-latent-goal-prediction-from-language-for-model-based-plannin).

Relation to Metro-WM's unrealisability finding: Metro-WM showed *unconstrained* latent subgoal generation fails; LAGO resolves this via *language-constrained* generation rather than retrieval. Complementary, not contradictory — each is appropriate when the other's prerequisite (offline demo graph vs. language spec) is unavailable.

See [[lago]], [[hierarchical-planning]].

## Alice / Baba in Wonderland axis (2026-11-05)

Alice (arXiv:2605.16725, NeurIPS 2026) is a closed-loop system for online executable world-model learning under **prior misalignment** — no rule descriptions, no reward signals, no trustworthy lexical priors. The agent must induce state-dependent dynamics from interaction evidence alone. Evaluated on Baba in Wonderland, a modified Baba Is You with scrambled rule-property labels (simulator dynamics preserved, vocabulary severed).

Core mechanism: **preservation conflicts** — when a candidate update explains a new transition but loses previously explained ones — are treated as structural signals revealing conflated dynamics classes, not as noise to discard. Alice uses them to refine hypothesis classes and guide exploration toward underrepresented transitions.

Structural position: distinct from JEPA (latent representations) and from language-grounded planning (requires a language spec). The prior-misalignment regime applies when neither a demonstration graph nor a language spec is available — the agent has only raw interaction evidence. See [[prior-misaligned-world-modeling]] and [[baba-in-wonderland]].

(2026-11-05-baba-in-wonderland-online-self-supervised-dynamics-discovery; abstract only)

## GUI world-model-based training (2026-11-05)

A distinct motivation for world models in GUI agents: **I/O latency**. GUI environments impose a structural bottleneck that most other RL training domains do not face — after issuing an action (click, keystroke, form submit), the agent must wait for the screen to redraw before observing the result. At training scale, this latency compounds across millions of interactions and makes online RL against the real GUI interface prohibitively slow. World-model-based training sidesteps this by training against simulated screen-state transitions rather than live GUI responses.

The RL-GUI survey (arXiv:2604.27955v2) identifies this as an emerging trend that "can yield substantial performance gains" — framing GUI I/O latency as a primary driver of world-model adoption, distinct from the accuracy motivation driving JEPA and text-based approaches.

**Position in variants table**: a fifth variant alongside code-based, text-based, JEPA-based, and executable/program-based. Founding source for this axis: abstract only — no specific architecture named; the claim is trend-level, not method-specific.

(2026-11-05-reinforcement-learning-in-gui-agents-a-survey-toward-digital)

## World-model collapse as a phase transition (2026-11-14)

A deterministic-task study (arXiv:2606.31399v3) asks whether long-horizon language agents show a phase transition in their ability to maintain an accurate world-state representation. Grid search over six parameters (state size, state dependency, horizon, number of available actions, observation mode, frequency of state changes) produces a three-region phase diagram: low-stress (consistent success), narrow transition band (sharp drop), high-stress (consistent failure).

**load-bearing**: "Stronger models reach the critical boundary later but do not eliminate the sharp transition" — collapse is a structural property of long-horizon agent architectures, not a capability gap fixed by scaling.

Mechanism: the agent loses track of the true world *before* its actions become invalid — it acts from a corrupted world model, not from a correct world model with bad action selection. This is a distinct failure mode from poor action selection over a correct model.

Structural position: a sixth variant in the variants table alongside JEPA, text-based, executable/program-based, GUI-I/O, and code-based. It operates at the measurement level — a phase diagram that characterizes when *any* world model type collapses — rather than proposing a new architecture.

Design rule for JARVIS/Auctus: adding steps or expanding scope in a deployed long-horizon agent can cause sudden failure (not graceful degradation) if it crosses a critical task-parameter threshold. The transition is sharp: a small addition near the boundary collapses behavior; the same addition far from the boundary is benign.

(2026-11-14-world-model-collapse-as-a-phase-transition; abstract only)

## TODO: source needed

More primary sources on world model architectures (Dreamer, RSSM, JEPA paper itself) needed to mature this page. For GUI world models specifically: specific architecture papers (e.g., OSWorld-RL, GUI-World) needed to validate and extend the RL-GUI survey trend claim.

## Related

- [[hierarchical-planning]] — Metro-WM combines a JEPA world model with graph-based hierarchical planning
- [[agentic-rl-training]] — axes 8 (CORAL), 12 (MDLMs), 15 (Metro-WM) all involve world models
- [[jarvis]] — world models underlie JARVIS planning and simulation capabilities
- [[auctus-systems-and-ops]] — world model quality affects agentic AI delivery reliability
