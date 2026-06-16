---
title: "AgentLeak: A Benchmark for Internal-Channel Privacy Leakage in Multi-Agent LLM Systems"
type: source
created: 2026-06-16
last_updated: 2026-06-16
sources: []
tags: [multi-agent, llm, privacy, security, benchmark, arXiv]
status: draft
raw: raw/web/2026-06-16-agentleak-a-benchmark-for-internal-channel-privacy-leakage-i.md
source_id: 2026-06-16-agentleak-a-benchmark-for-internal-channel-privacy-leakage-i
author: unknown
published: unknown
url: https://arxiv.org/abs/2602.11510
---

# AgentLeak: A Benchmark for Internal-Channel Privacy Leakage in Multi-Agent LLM Systems

arXiv preprint (arXiv:2602.11510v3). Benchmark paper evaluating privacy leakage across seven internal communication channels in multi-agent LLM systems — inter-agent messages, shared memory, tool arguments, and final outputs among them. Evaluated 1,000 scenarios spanning healthcare, finance, legal, and corporate domains using five production LLMs (GPT-4o, GPT-4o-mini, Claude 3.5 Sonnet, Mistral Large, Llama 3.3 70B) across 4,979 validated execution traces, in a coordinator-worker multi-agent setting. Abstract only — full paper not clipped.

## Key Claims

- **Load-bearing**: Inter-agent messages (C2) leak at 68.8%; final outputs (C1) leak at 27.2% — output-only audits miss 41.7% of violations. The pattern C2 ≥ C1 holds consistently across all five tested LLMs and all four domains.
- Multi-agent configurations *reduce* final-output leakage relative to single-agent (C1: 27.2% vs 43.2% in single-agent mode) but raise total system exposure to 68.9% (aggregated across C1 final output, C2 inter-agent messages, and C5 shared memory).
- "Privacy risk in multi-agent systems is strongly shaped by architectural coordination channels rather than final-output behavior alone: it arises from internal channels that remain invisible to standard output-level defenses." (abstract, verbatim)

## Implications

For [[jarvis]]: the JARVIS subagent dispatch pattern (coordinator sends tasks → workers like Mercedes/BMW/Aston receive and process context → coordinator aggregates) is architecturally the coordinator-worker setting this paper benchmarks. Current Ultron audit methodology inspects final JARVIS outputs, not inter-agent messages — this paper predicts it misses most leakage.

For [[auctus-systems-and-ops]]: any client AI deliverable built on multi-agent patterns needs internal-channel privacy design as a first-class concern, not just output-level audits. Internal-channel review belongs in the Auctus delivery checklist for any multi-agent build touching PII-adjacent data (healthcare admin, RE tenant files, legal documents).

## Quotes

> "Inter-agent messages (C2) leak at 68.8%, compared with 27.2% for final outputs (C1), meaning that output-only audits miss 41.7% of violations."

> "Privacy risk in multi-agent systems is strongly shaped by architectural coordination channels rather than final-output behavior alone: it arises from internal channels that remain invisible to standard output-level defenses."

## Connections

- [[jarvis]] — JARVIS runs the exact coordinator-worker multi-agent pattern benchmarked here; this paper is a direct audit prompt for the JARVIS dispatch architecture
- [[auctus-systems-and-ops]] — Auctus builds multi-agent AI deliverables for clients; internal-channel privacy is a delivery checklist item this paper grounds
- [[multi-agent-llm-privacy]] — concept hub for internal-channel leakage in multi-agent LLM systems
