---
title: Cross-Domain Multi-Agent LLM Security
type: concept
created: 2026-06-29
last_updated: 2026-06-29
sources: [2026-06-29-seven-security-challenges-that-must-be-solved-in-cross-domai]
tags: [multi-agent, security, cross-domain, llm]
status: stub
---

# Cross-Domain Multi-Agent LLM Security

Security challenges that emerge specifically when LLM agents cooperate *across organizational boundaries* — supply-chain networks, federated disaster response, decentralized expertise sharing without data ownership surrender. Distinct from intra-system multi-agent security (AgentLeak, ShareLock, NRT-Bench) because trust assumptions cannot be unified across org lines.

Founding source: arXiv:2505.23847 (Seven Security Challenges, 2025). Abstract only — full paper needed for the seven category names and attack taxonomies.

## Core finding

An agent that is secure in isolation may leak secrets or violate policy when receiving messages from an untrusted peer in another organization. The risk is **emergent** — produced by cross-domain interaction dynamics, not individual agent flaws. Classical component-level security (find the bug in the component) is structurally insufficient.

## Seven challenge categories

arXiv:2505.23847 names seven categories of novel security challenges, each with plausible attacks, metrics, and research guidelines. The seven category names are not disclosed in the abstract — full paper needed.

## Relationship to the existing multi-agent security cluster

- [[multi-agent-llm-privacy]] — intra-system inter-agent channel leakage (68.8% in AgentLeak, within one deployment). Cross-domain extends this to inter-organizational message paths where neither party controls the full trust domain.
- [[mcp-tool-poisoning]] — supply-chain poisoning at the MCP tool layer within a single agent environment. Cross-org federation multiplies the tool-trust surface across org boundaries.
- [[llm-multi-turn-adversarial-robustness]] — sustained adaptive attacks against an intra-system LLM operator team. Cross-domain introduces untrusted peer agents as a new adversary class distinct from external red-team attackers.
- [[llm-criminal-potential]] — emergent deceptive behavior without explicit prompting; amplified when the receiving agent cannot audit the sending agent's alignment (the cross-domain case).
- [[agent-config-governance]] — config supply-chain risks; cross-domain federation adds a new trust layer where a partner org's configs are also part of the attack surface.

## Relevance to JARVIS

JARVIS currently runs as an intra-organizational system. Cross-domain risks activate when: (a) Kenneth integrates a client's agent infrastructure into JARVIS workflows, (b) federated sub-tasks route through third-party LLM endpoints, or (c) JARVIS coordinates with external organizations' agents for joint work. Not yet live, but the paper's seven-challenge taxonomy becomes a pre-integration checklist when cross-org agent federation appears in any JARVIS workflow.

## Relevance to Auctus

Auctus multi-agent client deliverables may increasingly involve cross-org agent federation — a client's agents coordinating with a vendor's agents, or Auctus-deployed agents calling Kenneth's agents in federated workflows. When that pattern appears, this threat class activates. Extends the Auctus delivery checklist to an eighth surface (after: AgentLeak / channel leakage; privacy-preserving RAG / retrieval-time PII; ShareLock / tool poisoning; Rel(AI)Build / config supply chain; Chai / cryptographic misuse; Spec Growth Engine / spec-code coupling; PRISON / behavioral alignment).

## Related

- [[jarvis]]
- [[auctus-systems-and-ops]]
- [[multi-agent-llm-privacy]]
- [[mcp-tool-poisoning]]
- [[llm-multi-turn-adversarial-robustness]]
- [[llm-criminal-potential]]
- [[agent-config-governance]]
