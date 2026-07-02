---
title: Seven Security Challenges That Must Be Solved in Cross-Domain Multi-Agent LLM Systems
type: source
created: 2026-06-29
last_updated: 2026-06-29
sources: []
tags: [multi-agent, security, cross-domain, llm, jarvis, auctus]
status: draft
raw: raw/web/2026-06-29-seven-security-challenges-that-must-be-solved-in-cross-domai.md
source_id: 2026-06-29-seven-security-challenges-that-must-be-solved-in-cross-domai
author: unknown
published: 2025
url: https://arxiv.org/abs/2505.23847
---

# Seven Security Challenges That Must Be Solved in Cross-Domain Multi-Agent LLM Systems

arXiv position paper (cs.AI), arXiv:2505.23847v4 (replace-cross version). Auto-clipped 2026-06-29. Abstract only — full paper not clipped.

Maps the security agenda for cross-domain multi-agent LLM systems — scenarios where LLM agents cooperate across organizational boundaries (joint disaster response, supply-chain optimization, decentralized expertise without data ownership transfer). Seven categories of novel security challenges, each with plausible attacks, security evaluation metrics, and future research guidelines.

## Key claims

- **load-bearing** "An agent benign in isolation may, when receiving messages from an untrusted peer, leak secrets or violate policy, producing risks driven by emergent multi-agent dynamics rather than classical software bugs." Cross-domain collaboration shatters the unified trust assumptions behind current alignment and containment techniques.
- Seven novel challenge categories (specific names not in abstract — full paper needed). Each category includes plausible attacks, evaluation metrics, and research guidelines.
- The risk class is *emergent* — produced by cross-domain interaction dynamics, not by flaws in individual agents. Classical component-level security analysis does not address it.
- Use cases driving the federation pattern: joint disaster response, supply-chain optimization, tasks requiring decentralized expertise without surrendering data ownership. These are exactly the multi-org workflow patterns Auctus-class AI consulting is moving toward.

## Quotes worth preserving

> "cross-domain collaboration shatters the unified trust assumptions behind current alignment and containment techniques"

> "An agent benign in isolation may, when receiving messages from an untrusted peer, leak secrets or violate policy, producing risks driven by emergent multi-agent dynamics rather than classical software bugs"

## Connections

- [[jarvis]] — coordinator-worker dispatch system; any future cross-system integration (client agents, federated LLM endpoints, third-party orchestrators) triggers this threat model; currently intra-organizational, but Auctus client delivery changes that
- [[auctus-systems-and-ops]] — multi-agent client deliverables; cross-org agent federation is the emerging deployment pattern for the multi-org workflows Auctus builds; extends the delivery checklist to an eighth surface
- [[cross-domain-multi-agent-security]] — new concept stub; this is the founding source
- [[multi-agent-llm-privacy]] — existing: intra-system inter-agent channel leakage (AgentLeak, 68.8%); cross-domain trust shifts the threat from a single deployment to inter-organizational message paths
- [[mcp-tool-poisoning]] — existing: supply-chain poisoning at the MCP tool layer; cross-domain federation multiplies tool-trust surfaces across org boundaries
- [[llm-multi-turn-adversarial-robustness]] — existing: multi-turn adversarial attacks against intra-system LLM teams; cross-domain dynamics compound the adversarial surface
- [[llm-criminal-potential]] — existing: emergent deceptive behavior without adversarial prompting; amplified when a receiving agent cannot audit the sending agent's alignment
