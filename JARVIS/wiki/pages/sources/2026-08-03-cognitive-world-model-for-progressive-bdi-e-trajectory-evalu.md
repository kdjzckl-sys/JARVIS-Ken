---
title: "Cognitive World Model for Progressive BDI/E Trajectory Evaluation of Conversational Agents"
type: source
created: 2026-08-03
last_updated: 2026-08-03
tags: [arxiv, cs-ai, conversational-agents, evaluation, bdi-e, cognitive-modeling, user-simulation]
status: draft
raw: raw/web/2026-08-03-cognitive-world-model-for-progressive-bdi-e-trajectory-evalu.md
source_id: 2026-08-03-cognitive-world-model-for-progressive-bdi-e-trajectory-evalu
author: unknown
published: 2026-08-03
url: https://arxiv.org/abs/2606.29495
---

# Cognitive World Model for Progressive BDI/E Trajectory Evaluation of Conversational Agents

arXiv:2606.29495v2 (cs.AI). Auto-clipped 2026-08-03 from arXiv cs.AI feed. Abstract only — full paper not clipped.

Proposes **CogWM (Cognitive World Model)**, an LLM-based user simulation model that jointly models user beliefs, desires, intentions, and emotions (BDI/E) alongside the corresponding conversational response — enabling explicit cognitive trajectory tracking across multi-turn agent interactions. Trained on 150K user-turn samples using Qwen3-14B. Evaluated by interacting six state-of-the-art LLMs with CogWM as the simulated user, enabling progressive comparison of agents through cognitive trajectory analysis.

## Key claims

- **Task completion alone is insufficient** to evaluate conversational agents in open-ended, interaction-intensive scenarios: "the evolution of users' internal states ... serves as an intermediate signal connecting agent behaviors with interaction outcomes and reflects how conversational strategies shape users during multi-turn interactions." **load-bearing**
- CogWM jointly models BDI/E states and user responses in a single model — enabling cognitive trajectory tracking rather than post-hoc annotation or behavioral-only observation.
- CogWM "achieves superior performance over existing user simulation baselines in both response fidelity and cognitive state understanding" (Qwen3-14B, 150K user-turn samples).
- "Interactions with six state-of-the-art LLMs demonstrate that CogWM enables progressive comparison of agents through cognitive trajectories, revealing distinct agent patterns and complementary relationships between cognitive evolution and behavioral outcomes."

## Quotes

> "As LLM-based conversational agents advance toward increasingly open-ended and interaction-intensive scenarios, task completion alone provides an incomplete assessment of their effectiveness." (Abstract)

> "The evolution of users' internal states, including beliefs, desires, intentions, and emotions (BDI/E), serves as an intermediate signal connecting agent behaviors with interaction outcomes and reflects how conversational strategies shape users during multi-turn interactions." (Abstract)

Abstract only. No methodology detail, architecture diagram, dataset breakdown, or ablation results clipped.

## Connections

- [[alt-ego]] — **primary entity link.** BDI/E state trajectory modeling is the computational analogue of Alt. Ego's four-graph identity engine (Identity / Capability / Commitment / Social Graphs). Alt. Ego's Astra world ("Know Yourself") requires exactly this: an explicit model of the user's evolving beliefs about themselves, desires, intentions (commitments), and emotional state across multi-turn interactions. CogWM provides a peer-reviewed computational precedent for tracking internal state evolution as the correct signal for evaluating whether an AI system is actually changing who someone is — directly grounding Alt. Ego's "System computes, LLM explains" engineering rule applied to identity-state evolution.
- [[jarvis]] — paper #53 in the JARVIS multi-agent cluster; adds cognitive trajectory tracking as a new evaluation axis for conversational agent interactions; complements existing evaluation dimensions in [[agentic-evaluation]].
- [[auctus-systems-and-ops]] — Auctus client deliverables building conversational agents for operations-heavy clients (healthcare intake, RE lead qualification) can use CogWM's framing to move beyond task-completion metrics; whether an intake agent is changing a patient's beliefs and intentions about follow-through is a richer measure than form-completion rate.
- [[bdi-e-cognitive-modeling]] — new concept stub; this paper is the founding source.
- [[agentic-evaluation]] — cognitive trajectory tracking (BDI/E state evolution as the primary evaluation signal over task completion alone) is a new evaluation dimension complementary to all prior dimensions in the cluster.
