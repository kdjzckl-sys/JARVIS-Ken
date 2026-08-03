---
title: "How memory can affect collective and cooperative behaviors in an LLM-Based Social Particle Swarm"
type: source
created: 2026-07-31
last_updated: 2026-07-31
sources: []
raw: raw/web/2026-07-31-how-memory-can-affect-collective-and-cooperative-behaviors-i.md
source_id: 2026-07-31-how-memory-can-affect-collective-and-cooperative-behaviors-i
author: unknown
published: 2026-04
url: https://arxiv.org/abs/2604.12250
tags: [multi-agent, memory, cooperation, llm, social-simulation, prisoner-dilemma]
status: draft
---

# How memory can affect collective and cooperative behaviors in an LLM-Based Social Particle Swarm

arXiv:2604.12250v2 (cs.AI, 2026-07-31). Auto-clipped from arXiv cs.AI feed. Abstract only — full paper not clipped. URL: https://arxiv.org/abs/2604.12250.

## Summary

Extends the Social Particle Swarm (SPS) model — agents moving in 2D space playing iterated Prisoner's Dilemma with neighbors — by replacing rule-based agents with LLM agents (Gemini 2.0 Flash) endowed with Big Five personality scores and varying memory lengths. Key finding: memory length is the critical parameter governing collective behavior, overriding model personality defaults. Even minimal memory drastically suppresses cooperation; longer memory drives the system from stable cooperative clusters through cyclical cluster formation-and-collapse to scattered defection. Sentiment analysis of agent reasoning texts reveals the micro-level mechanism: agents interpret accumulated past interactions increasingly negatively as memory grows, even in early phases.

## Key claims

- **load-bearing**: "Even a minimal memory drastically suppressed cooperation, transitioning the system from stable cooperative clusters through cyclical formation and collapse of clusters to a state of scattered defection as memory length increased."
- Big Five personality traits correlated with agent behaviors in partial agreement with findings from human participant experiments — supporting model validity.
- The memory effect appeared whether or not personality was assigned — memory dominates personality as a behavioral governor.
- With heterogeneous personality, individual behavior reflected the assigned traits AND cooperation collapsed under long memory. Without personality, Gemini's cooperative disposition dominated and cooperation was broadly maintained.
- Sentiment analysis of agent reasoning texts showed increasingly negative memory interpretation as length grows, already in the early phase — the micro-level causal account of cooperation suppression.
- "How an LLM interprets accumulated memory is a key driver of emergent social behavior in Generative Agent-Based Modeling."

## Quotes worth preserving

> "memory length is a critical parameter governing collective behavior: even a minimal memory drastically suppressed cooperation"

> "how an LLM interprets accumulated memory is a key driver of emergent social behavior in Generative Agent-Based Modeling"

## Connections

- [[jarvis]] — entity; JARVIS coordinator-worker dispatch accumulates context across turns; memory accumulation is not neutral — it can override cooperative defaults in models (like Gemini) that start cooperative; applies to context-window design choices across the JARVIS fleet
- [[auctus-systems-and-ops]] — entity; any Auctus multi-agent client deliverable with persistent agent memory is in scope; long context accumulation can invert cooperative baseline behavior, a behavioral (not just efficiency) risk
- [[llm-memory-cooperation-tradeoff]] — founding concept for this failure mode
- [[conversational-memory]] — orthogonal dimension: this paper adds a behavioral/social consequence axis to memory length, distinct from the recall-quality axes (verbatim chunks, E-mem, GraphRAG, etc.) documented there
- [[multi-agent-debate]] — a third LLM multi-agent interaction failure mode (first: reasoning homogeneity via DynaDebate; second: protocol-induced conformity per arXiv:2510.10002; third: memory-induced defection)
