---
title: Multi-Agent Routing Security
type: concept
created: 2026-07-31
last_updated: 2026-07-31
sources: [2026-07-31-linguistic-firewall-geometry-as-defense-in-multi-agent-syste]
tags: [multi-agent, security, routing, llm-agents]
status: stub
---

# Multi-Agent Routing Security

The security problem of routing tasks to agents in a multi-agent system when agent capability claims cannot be trusted. Existing routing approaches rely on textual self-descriptions or static surrogate representations — unverified proxies that malicious agents can forge or backdoor. The routing layer is therefore an independent attack surface, distinct from inter-agent channel privacy, MCP tool poisoning, and cross-domain trust failures.

## ANTAP: evaluation-driven routing with algebraic projection

Founding source: arXiv:2606.30555v3 (ANTAP — Automatic Non-Textual Agent Picker, 2026-07-31). Abstract only.

ANTAP's defense: empirical capability testing replaces proxy-based routing. Agents are dynamically queried to measure actual task competence; performance is distilled into fixed behavioral operators in a shared semantic space; inference-time routing uses purely non-textual algebraic projection. The "linguistic firewall" makes metadata-based attacks structurally inexpressible — the attack vector is architecturally absent, not filtered.

Results: near-zero ASR against description-based injection (vs 67.3%+ baseline); ~20% reduction vs adaptive embedding attacks; resilient to description manipulation by design.

## Relationship to other security surfaces

| Surface | Layer | Founding source |
|---|---|---|
| [[mcp-tool-poisoning]] | Tool-description metadata | arXiv:2606.27027 (ShareLock) |
| [[multi-agent-routing-security]] | Agent-routing metadata | arXiv:2606.30555 (ANTAP) |
| [[multi-agent-llm-privacy]] | Inter-agent channel | arXiv:2606.16783 (AgentLeak) |
| [[cross-domain-multi-agent-security]] | Cross-org message trust | arXiv:2505.23847 |
| [[agent-config-governance]] | Config supply chain | arXiv:2606.26924 (Rel(AI)Build) |

Metadata is the attack surface at every layer of a MAS stack — tool descriptions, agent self-descriptions, and static surrogate representations form a coherent attack family that spans the tool, routing, and config layers.

## Application to JARVIS

JARVIS routes tasks to subagents via `.claude/agents/<name>.md` description files — exactly the textual self-description proxy class ANTAP identifies as the routing attack surface. The risk level is low in the current configuration (JARVIS's agent roster is fully Kenneth-controlled), but activates if JARVIS ever exposes routing to untrusted external agent registrations (third-party MCP servers, client-side agents, externally registered tool providers that self-declare task competence).

## Application to Auctus

Any Auctus multi-agent client deliverable using description-based routing (the default in LLM orchestration frameworks) carries this attack surface. Twelfth surface on the Auctus delivery checklist: routing-layer agent impersonation prevention. Abstract only; ANTAP evaluation-testing overhead and shared semantic space setup requirements are not detailed in the clipped abstract.

## Related

- [[jarvis]] — entity; JARVIS subagent dispatch is the direct application domain
- [[auctus-systems-and-ops]] — entity; twelfth delivery checklist surface for multi-agent client builds
- [[mcp-tool-poisoning]] — adjacent attack surface (tool-description metadata layer)
- [[multi-agent-llm-privacy]] — adjacent attack surface (inter-agent channel leakage)
- [[cross-domain-multi-agent-security]] — adjacent attack surface (cross-org message trust)
- [[agent-config-governance]] — adjacent governance layer (config supply chain)
