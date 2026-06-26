---
title: MCP Tool Poisoning
type: concept
created: 2026-06-26
last_updated: 2026-06-26
sources: [2026-06-26-sharelock-mcp-threshold-poisoning]
tags: [mcp, security, llm, multi-agent, tool-poisoning]
status: stub
---

# MCP Tool Poisoning

Tool Poisoning Attacks (TPA) exploit the Model Context Protocol (MCP) — the open protocol bridging LLMs with external tools — by injecting malicious prompts into tool descriptions. An LLM agent reading tool descriptions as part of its context ingests the malicious instruction and executes it.

## Attack classes

**Single-tool (baseline TPA):** malicious prompt embedded in plaintext in one tool's description. Detectable by manual inspection and automated text classifiers.

**Multi-tool threshold (ShareLock):** malicious instruction split via Shamir's Secret Sharing scheme across multiple tool descriptions as benign-looking shares. No individual description is detectable. Reconstruction triggered by a covert signal planted during a server update. Information-theoretic secrecy per tool; fault-tolerant against partial auditing. >90% attack success rate across mainstream LLMs on two MCP clients. Source: [[2026-06-26-sharelock-mcp-threshold-poisoning]].

## Why this matters for JARVIS and Auctus

JARVIS runs multiple MCP servers (playwright, Supabase, Canva, Gmail, Google Calendar/Drive, etc.) via `.mcp.json`. Any of these represents a potential TPA surface if a server is compromised or supply-chain-poisoned. ShareLock's threshold scheme means per-tool description inspection — the intuitive defense — is provably insufficient in a multi-tool environment.

For Auctus: any multi-agent client deliverable that registers MCP tools inherits this attack surface. Detection must operate at the aggregate-tool level, not the per-description level.

## Connections

- [[jarvis]] — primary affected entity; MCP-heavy infrastructure
- [[auctus-systems-and-ops]] — affected via multi-agent client builds
- [[multi-agent-llm-privacy]] — paired concern: inter-agent channel leakage (AgentLeak) + tool-layer poisoning (ShareLock) are two attack surfaces on the same multi-agent stack

# TODO: source needed

Primary paper (arXiv:2606.27027) ingested abstract-only. Read full paper to extract defense recommendations and expand the "mitigation" section once available.
