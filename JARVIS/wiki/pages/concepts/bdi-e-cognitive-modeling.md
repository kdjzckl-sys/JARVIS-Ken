---
title: BDI/E Cognitive Modeling
type: concept
created: 2026-08-03
last_updated: 2026-08-03
sources: [2026-08-03-cognitive-world-model-for-progressive-bdi-e-trajectory-evalu]
tags: [cognitive-modeling, bdi, conversational-agents, evaluation, user-simulation, identity]
status: stub
---

# BDI/E Cognitive Modeling

Explicit computational modeling of user internal cognitive states — **Beliefs, Desires, Intentions, and Emotions (BDI/E)** — during multi-turn conversational agent interactions. Distinct from behavioral observation or task-completion metrics; instead tracks the *trajectory* of internal state evolution as the primary evaluation and design signal for conversational AI systems.

Founding source: CogWM (arXiv:2606.29495 — [[2026-08-03-cognitive-world-model-for-progressive-bdi-e-trajectory-evalu]]). CogWM jointly models BDI/E states and user responses in a single LLM trained on 150K user-turn samples (Qwen3-14B), outperforming existing user simulation baselines in response fidelity and cognitive state understanding.

**Core claim (load-bearing from founding source)**: task completion alone is an incomplete evaluation signal for conversational agents in open-ended scenarios; BDI/E trajectory is the intermediate signal connecting agent behavior to interaction outcomes and "reflects how conversational strategies shape users during multi-turn interactions."

## Relevance to [[alt-ego]]

Alt. Ego's four-graph backbone maps directly onto the BDI/E framework:

| BDI/E component | Alt. Ego graph |
|---|---|
| **Beliefs** (about self, world, others) | Identity Graph |
| **Desires** (goals, aspirations) | Capability Graph |
| **Intentions** (commitments, plans) | Commitment Graph |
| **Emotions** (affective state, valence/arousal) | Social Graph + [[llm-emotion-vectors]] substrate |

CogWM provides a peer-reviewed computational precedent for Alt. Ego's "System computes, LLM explains" engineering rule applied to identity-state evolution: the BDI/E trajectory is deterministically computed; the LLM narrates it. Whether Alt. Ego's Astra world ("Know Yourself") is working is not a question of task completion (did the user fill in the questionnaire?) but of state evolution (did the user's self-beliefs, desires, or commitments shift?).

## Relevance to [[jarvis]] and [[auctus-systems-and-ops]]

JARVIS subagent interactions (chairman briefing the operator, hermes-mail triage, ford research briefs) are multi-turn conversational exchanges. CogWM's framing is an evaluation lens for assessing whether these interactions are changing the user's state vs. just completing discrete tasks.

For Auctus client builds with conversational interfaces (healthcare intake, RE lead qualification), BDI/E evaluation shifts the success metric from "did the bot complete the form?" to "did the bot update the patient's intention to follow through on the appointment?"

## TODO

- Source needed: primary BDI architecture literature (Rao & Georgeff 1995 or equivalent) as theoretical grounding.
- Validate CogWM claims beyond abstract once full paper is accessible.
