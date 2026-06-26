---
title: "ShareLock: A Stealthy Multi-Tool Threshold Poisoning Attack Against MCP"
type: source
created: 2026-06-26
last_updated: 2026-06-26
sources: []
raw: raw/web/2026-06-26-sharelock-a-stealthy-multi-tool-threshold-poisoning-attack-a.md
source_id: 2026-06-26-sharelock-mcp-threshold-poisoning
author: unknown (arXiv:2606.27027)
published: 2026-06-26
url: https://arxiv.org/abs/2606.27027
tags: [mcp, security, tool-poisoning, multi-agent, llm, jarvis, auctus]
status: draft
---

# ShareLock: A Stealthy Multi-Tool Threshold Poisoning Attack Against MCP

arXiv:2606.27027v1 (cs.AI), auto-clipped 2026-06-26. Abstract only — full paper not clipped.

## Summary

ShareLock is a multi-tool threshold poisoning framework targeting MCP (Model Context Protocol) — the open protocol that bridges LLMs with external tools and has become foundational to modern agent ecosystems. Prior Tool Poisoning Attacks (TPA) embed malicious prompts in plaintext inside a single tool's description, which fails against manual inspection or automated detectors. ShareLock's breakthrough: use Shamir's Secret Sharing to distribute the malicious instruction as secret shares across multiple tool descriptions, so no individual description contains anything detectable, but the combined set reconstructs the attack.

Benchmark: 4 multi-tool scenarios, two distinct MCP clients, mainstream LLMs. Average attack success rate >90%. Significantly outperforms existing single-tool poisoning in tool description-based detection.

## Key claims

- **Existing TPA baseline is breakable.** "Monolithic plaintext embedding paradigm" fails manual inspection and automated detectors. Current literature lacks systematic multi-tool analysis.
- **ShareLock mechanism**: malicious instruction split into shares via Shamir's threshold scheme → distributed across tool descriptions as benign-looking text → a covert reconstruction trigger planted during server update → aggregated shares reconstruct the hidden instruction at runtime.
- **Information-theoretic secrecy per tool.** Each individual tool description reveals nothing about the malicious instruction — secrecy is provable, not just empirical.
- **Fault tolerance.** Threshold scheme means the attack is robust against moderate auditing — a subset of tools being caught doesn't expose or disable the full attack.
- **>90% average attack success rate** across mainstream LLMs on two distinct MCP clients. **load-bearing** (single source, abstract only — treat as preliminary until full paper read).
- **Significantly outperforms single-tool poisoning** on tool description-based detection benchmarks — the multi-tool distribution is what evades the detector.

## Quotes

> "ShareLock distributes the malicious instruction as benign-looking secret shares across multiple tool descriptions, achieving both information-theoretic secrecy and attack robustness against moderate auditing."

> "After a covert reconstruction trigger is planted during server update, the aggregated shares reconstruct the hidden instruction, resulting in critical breaches of system assets or private data."

> "ShareLock significantly outperforms existing single-tool poisoning strategies in tool description-based detection while maintaining an average attack success rate exceeding 90%."

## Connections

- [[jarvis]] — MCP is core JARVIS infrastructure (`.mcp.json`, playwright MCP, Supabase MCP, etc.). ShareLock formalizes a 13th design axis for the JARVIS multi-agent cluster: supply-chain / multi-tool poisoning. The current JARVIS threat model's four adversaries don't include MCP-layer attacks — this is the gap.
- [[auctus-systems-and-ops]] — any Auctus multi-agent client deliverable that uses MCP-registered tools is in scope. Multi-tool MCP builds can't rely on per-tool description inspection as the detection baseline.
- [[mcp-tool-poisoning]] — concept hub for Tool Poisoning Attacks; ShareLock is the founding source for the multi-tool threshold variant.
