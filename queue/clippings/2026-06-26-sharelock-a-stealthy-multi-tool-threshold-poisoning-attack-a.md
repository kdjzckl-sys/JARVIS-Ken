---
source_id: 2026-06-26-sharelock-a-stealthy-multi-tool-threshold-poisoning-attack-a
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-06-26-sharelock-a-stealthy-multi-tool-threshold-poisoning-attack-a.md
queued: 2026-06-26 10:59:15
status: ingested
---

# Brief: ShareLock — Multi-Tool MCP Poisoning via Shamir's Threshold Scheme

- **Source.** arXiv:2606.27027v1, published 2026-06-26. Academic paper introducing ShareLock, a framework for distributing tool-poisoning attacks across multiple MCP tools using Shamir's threshold scheme to evade detection.

- **Strongest claim.** "ShareLock distributes the malicious instruction as benign-looking secret shares across multiple tool descriptions, achieving both information-theoretic secrecy and attack robustness against moderate auditing" with "average attack success rate exceeding 90%"—outperforming single-tool poisoning in evasion while maintaining high efficacy.

- **Touches.** New territory — would create stubs for: [[mcp-security]], [[tool-poisoning-attacks]]. Contributes to the emerging agent-safety / LLM-security research cluster already represented in the wiki (cf. red-teaming benchmarks, failure-mode diagnosis).

- **If right, what changes.** Additive — establishes that the assumed defense (tool-description auditing for single-tool poisoning) fails against threshold-reconstructed attacks. JARVIS's own MCP vetting logic should account for multi-tool vectors.

- **Recommendation.** INGEST. Direct threat relevance to JARVIS's MCP clients and pre-deployment security gates (Ultron audit scope). Novel attack pattern with academic credibility; fits existing ingest thread on agent security research.
