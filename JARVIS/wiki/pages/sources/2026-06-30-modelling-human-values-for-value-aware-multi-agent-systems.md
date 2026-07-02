---
title: "Modelling Human Values for Value-Aware Multi-Agent Systems (arXiv:2402.06359)"
type: source
created: 2026-06-30
last_updated: 2026-06-30
sources: []
raw: raw/web/2026-06-30-modelling-human-values-for-value-aware-multi-agent-systems.md
source_id: 2026-06-30-modelling-human-values-for-value-aware-multi-agent-systems
author: unknown (arXiv cs.AI)
published: 2024-02
url: https://arxiv.org/abs/2402.06359
tags: [multi-agent, value-alignment, social-psychology, formal-framework, cs-ai]
status: draft
---

# Modelling Human Values for Value-Aware Multi-Agent Systems

arXiv:2402.06359v2. cs.AI preprint. Abstract only — full paper not clipped.

Proposes the first formal computational framework for representing human values in multi-agent systems, grounded in social psychology research on human values. The model captures three components: (1) value relations — how values relate to and constrain each other; (2) value importance — priority/weighting across contexts; (3) computational semantics — formal definitions enabling machine reasoning over values. Demonstrates the framework on a real-world scenario to bridge abstract social-psychological values theory to concrete evaluation of agent behavior. Lays out a roadmap for incorporating values as first-class constructs in multi-agent systems.

## Key claims

- **load-bearing**: "To our knowledge, this has not been attempted as yet" — as of February 2024, no formal computational framework for value representation in MAS existed. This paper fills that gap.
- The three-component model (value relations + value importance + computational semantics) is presented as necessary and sufficient to support value-aware reasoning and decision-making mechanism design in agent-based systems.
- The framework bridges social psychology literature on human values (Schwartz and related work) to formal computational agent modeling — enabling both behavior evaluation and value-aware planning.
- A demonstration on a real-world scenario establishes functional grounding, not purely theoretical. Specific scenario not described in abstract.
- The roadmap for "incorporating values as first-class constructs" frames this as foundational infrastructure: downstream uses include value-aware planning, negotiation, coordination, and accountability. One source, abstract only — treat as preliminary.

## Connections

- [[jarvis]] — JARVIS is a multi-agent system; value-aware reasoning is paper #17's contribution to the design-axis cluster, adding the first positive-design axis (how to build value-conforming systems) alongside the defensive axes (privacy, poisoning, trust). Pairs with [[llm-criminal-potential]] (PRISON — intrinsic behavioral misalignment detectable at only 44% by LLM evaluators) as the complementary formal approach: PRISON identifies that agents misbehave; this paper provides the framework for evaluating that misbehavior as value misalignment rather than pattern-matching.
- [[auctus-systems-and-ops]] — any Auctus multi-agent client deliverable operating on behalf of human stakeholders (healthcare admin, RE transaction pipelines) should validate that system behavior conforms to those stakeholders' values. Ninth surface on the Auctus delivery checklist.
- [[alt-ego]] — Alt. Ego's Astra world ("Know Yourself") is a computational model of the user's identity, inseparable from their values. The paper's social-psychology grounding is in the same theoretical territory as [[ego-development-theory]] and [[enneagram]]. A formal value model would plug directly into Alt. Ego's identity graph.
- [[value-alignment-multi-agent]] — concept stub, founding source.
- [[llm-criminal-potential]] — PRISON identifies emergent behavioral misalignment without adversarial prompting; this paper provides the positive-design complement: formal value representation to detect and enforce value compliance.
- [[cross-domain-multi-agent-security]] — cross-org agent trust collapse (arXiv:2505.23847) can be reframed as value misalignment when agents from different organizations operate under incompatible value systems; formal value models are one mechanism for auditing inter-org agent interactions.
