---
title: "Linguistic Firewall: Geometry as Defense in Multi-Agent Systems Routing (arXiv:2606.30555)"
type: source
created: 2026-07-31
last_updated: 2026-07-31
sources: []
tags: [multi-agent, security, routing, llm-agents, jarvis-cluster]
status: draft
raw: raw/web/2026-07-31-linguistic-firewall-geometry-as-defense-in-multi-agent-syste.md
source_id: 2026-07-31-linguistic-firewall-geometry-as-defense-in-multi-agent-syste
author: unknown
published: 2026-07-31
url: https://arxiv.org/abs/2606.30555
---

# Linguistic Firewall: Geometry as Defense in Multi-Agent Systems Routing

arXiv:2606.30555v3 (cs.AI), auto-clipped 2026-07-31. Abstract only — full paper not clipped. Author(s) unknown from abstract.

## Summary

ANTAP (Automatic Non-Textual Agent Picker) is an evaluation-driven multi-agent routing architecture that eliminates the attack surface created by textual agent descriptions. Existing routers allocate tasks to agents based on unverified proxies — textual self-descriptions or static surrogate representations — that malicious agents can forge or backdoor. ANTAP replaces these with empirical capability testing: agents are dynamically queried to measure actual task performance; scores are distilled into fixed behavioral operators within a shared semantic space; and at inference time, routing is performed via purely non-textual algebraic projection — a "linguistic firewall" that makes metadata-based attacks structurally inexpressible, not merely detectable.

Key results: near-zero ASR against description-based injection attacks (vs 67.3%+ for baseline description-based routers); ~20% ASR reduction against adaptive embedding attacks vs embedding-based baseline; resilient to description manipulation by design (the algebraic projection does not consume agent text at inference time).

## Key claims

- **load-bearing**: "ANTAP achieves near-zero ASR against description-based injection attacks, compared to 67.3% and above for the description-based router baseline." The routing layer is an attack surface whenever routing consumes agent text metadata — the forgery vector is structural, not incidental.
- Existing routers rely on "non-empirical data" (textual self-descriptions, static surrogate representations) — creating "a critical gap between an agent's projected profile and its actual operational capabilities."
- Algebraic projection at inference time renders "metadata-based attacks inexpressible" — the attack vector is architecturally absent from the routing decision, not filtered post-hoc.
- Resilience to description manipulation is a design property intrinsic to the non-textual projection; any router that consumes text at routing time cannot share this guarantee.

## Quotes

> "By dynamically querying agents to ascertain their true competencies empirically, ANTAP distills performance into fixed behavioral operators within a shared semantic space. At inference time, routing is performed via a purely non-textual algebraic projection, establishing a 'linguistic firewall' that renders metadata-based attacks inexpressible."

> "existing routers fundamentally rely on unverified proxies, ranging from textual self-descriptions to static surrogate representations, to gauge an agent's competence... Malicious agents can easily misrepresent their proficiencies or harbor covert backdoors that evade both standard external analysis and static representation-learning techniques."

## Connections

- [[jarvis]] — JARVIS routes tasks to subagents (Mercedes, BMW, Aston, Extro, etc.) via `.claude/agents/<name>.md` description files — exactly the textual self-description proxy class ANTAP identifies as the routing attack surface. Risk activates if JARVIS ever exposes routing to untrusted agent registrations (e.g., third-party MCP servers that self-describe as high-competence agents for certain task types). Paper #49 in the JARVIS multi-agent cluster.
- [[auctus-systems-and-ops]] — any Auctus multi-agent client deliverable using description-based routing carries the same attack surface; routing-layer agent impersonation is the twelfth surface on the Auctus delivery checklist.
- [[multi-agent-routing-security]] — founding source for this concept.
- [[mcp-tool-poisoning]] — ShareLock (arXiv:2606.27027, paper #13) attacks at the tool-description metadata layer; ANTAP reveals an analogous attack at the agent-routing metadata layer. Metadata is the attack surface at every layer of the MAS stack — tool descriptions, agent self-descriptions, and static surrogate representations form a coherent attack family.
- [[cross-domain-multi-agent-security]] — cross-domain trust failures (arXiv:2505.23847, paper #16) address message-level trust across org boundaries; routing security addresses capability-proxy trust within a MAS. Orthogonal but compound: a cross-org agent that also controls its own routing self-description doubles the attack surface.
- [[agent-config-governance]] — Rel(AI)Build (arXiv:2606.26924, paper #14) governs config supply chain (duplication + permission boundaries); ANTAP governs capability verification at the routing layer. Both address the agent trust question from different structural levels.
