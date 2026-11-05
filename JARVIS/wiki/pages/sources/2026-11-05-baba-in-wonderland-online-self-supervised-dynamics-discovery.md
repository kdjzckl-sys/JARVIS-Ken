---
title: "Baba in Wonderland: Online Self-Supervised Dynamics Discovery for Executable World Models"
type: source
created: 2026-11-05
last_updated: 2026-11-05
sources: []
raw: raw/web/2026-11-05-baba-in-wonderland-online-self-supervised-dynamics-discovery.md
source_id: 2026-11-05-baba-in-wonderland-online-self-supervised-dynamics-discovery
author: unknown
published: unknown
url: https://arxiv.org/abs/2605.16725
tags: [world-models, executable-world-models, self-supervised-learning, online-learning, prior-misalignment, game-ai, neurips-2026]
status: stub
---

# Baba in Wonderland: Online Self-Supervised Dynamics Discovery for Executable World Models

arXiv:2605.16725v2. NeurIPS 2026 submission. Auto-clipped 2026-11-05 from arXiv cs.AI. Abstract only.

Introduces **Alice**, a closed-loop system for online executable world-model learning under *prior misalignment*: the agent must induce state-dependent dynamics from interaction evidence alone, with no rule descriptions, no reward signals, and no trustworthy lexical priors. Evaluated on **Baba in Wonderland**, a prior-misaligned variant of Baba Is You that preserves the simulator dynamics while replacing semantically meaningful rule-property labels with unrelated words — the hardest possible prior mismatch short of a fully novel environment.

## Key Claims

- **load-bearing**: Preservation conflicts — when a candidate update explains a new transition but loses previously explained ones — are structural signals, not noise. They reveal that the current program conflated distinct dynamics classes.
- Alice uses preservation conflicts to refine hypothesis classes (each broken example provides one per affected class) and to guide frontier exploration toward transitions that are novel and underrepresented with respect to the current program.
- Five-run ablations confirm that class structure and exploration signals each contribute to overall improvement: class structure alone improves over baseline; adding conflict-guided exploration improves further.
- Scope: online learning, no offline corpus, no reward signal, no rule descriptions — the prior-misalignment regime is structurally distinct from standard RL and from rule-description-conditioned program synthesis.

## Connections

- [[jarvis]] — world-model learning under prior misalignment is directly relevant to JARVIS agents operating in novel client environments where documented rules may be absent or misleading; the preservation-conflict signal is a design pattern for any system that learns transition dynamics incrementally
- [[auctus-systems-and-ops]] — Auctus delivery surface #130: executable world-model learning without rule descriptions applies to agentic client builds where process documentation is sparse, stale, or absent; Alice's conflict-based hypothesis refinement is the design pattern for learning workflow dynamics from interaction evidence rather than spec review
- [[baba-in-wonderland]] — the benchmark/system entity for this paper
- [[world-models]] — fourth axis in the JARVIS cluster: executable/program-based world models learned online under prior misalignment (see §"Alice / Baba in Wonderland axis (2026-11-05)")
- [[prior-misaligned-world-modeling]] — founding source for this concept stub
- [[code-based-world-models]] — adjacent: code as the world-model representation format; this paper is program-based but specifically targets online learning under prior mismatch, distinct from ChronoAgentic's multi-agent simulation axis
