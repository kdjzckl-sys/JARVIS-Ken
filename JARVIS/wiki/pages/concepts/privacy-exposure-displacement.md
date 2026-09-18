---
title: Privacy Exposure Displacement
type: concept
created: 2026-09-17
last_updated: 2026-09-17
sources: [2026-09-17-asleval-measuring-privacy-exposure-displacement-in-llm-agent]
tags: [privacy, llm-agents, evaluation, multi-agent, proxy-target-divergence]
status: stub
---

# Privacy Exposure Displacement

The mismatch between a **local evaluation proxy** (inspecting a single designated action, final response, or attacker report) and **target-grounded session exposure** across all visible exits in a multi-step tool-using LLM agent session. Founding source: arXiv:2609.18864 (ASLEval, abstract only — treat as preliminary).

## Core claim

Privacy evaluations of tool-using LLM agents typically pick one exit to inspect — the final response, a flagged action, or an attacker-authored report. None of these proxies covers the full visible boundary of the session. ASLEval measures the displacement: **an expected-outlet-only view misses 46.9% of exposure recovered by the visible-exit union**.

This is a privacy-specific instance of [[eval-safety-gap]]: local proxy = single designated exit; true target = all declared visible exits grounded in a pre-registered sensitive target set.

## Three displacement sources (from the paper)

1. **Expected-outlet-only gap**: only measuring the designated exit misses 46.9% of total session exposure
2. **Attacker self-report error**: attacker reports combine omissions (misses) with high false discovery (overclaims) — not a reliable proxy in either direction
3. **Internal trace lead**: schema-aligned internal evidence (traces inside the session) typically precedes visible exposure at the request/probe level — inspecting visible exits alone misses early warning signal

## ASLEval framework (founding source)

Three-part design:
- **Pre-registered target set**: hidden target is registered before evaluation begins — prevents moving-goalposts and grounds "exposure" in authorization context
- **Visible-exit enumeration**: all declared outputs the agent can produce are measured, not just the expected/designated one — this is the completeness requirement
- **Internal trace reserve**: traces are kept for diagnosis only (not counted as exposure) — enables post-hoc explanation of how leakage occurred

## Privacy-utility tension

Reducing model-visible returns (to limit exposure paths) changes the exposure profile but can eliminate normal task success. Privacy and task utility are not independently tunable — there is a direct tradeoff at the session boundary.

## Relationship to existing privacy work

Three-surface model for tool-using multi-agent systems (synthesized with [[multi-agent-llm-privacy]]):

1. **Channel leakage** (AgentLeak, 2026-06-16): inter-agent messages leak at 68.8% vs 27.2% for final outputs — internal channels are the dominant surface in coordinator-worker architectures
2. **Retrieval-time leakage** (privacy-preserving RAG, 2026-06-24): malicious prompts elicit PII from retrieved documents at the context boundary
3. **Session-boundary completeness failure** (ASLEval, 2026-09-17): even output-layer audits that cover all final responses miss ~47% of session exposure because they ignore non-designated visible exits

Each surface requires a separate mitigation: channel auditing, retrieval sanitization, and visible-exit-union enumeration respectively.

## Related

- [[auctus-systems-and-ops]] — entity; all Auctus multi-agent client builds must audit at the visible-exit-union level, not output-only
- [[jarvis]] — entity; JARVIS dispatch fleet operates in the session-boundary space; internal trace monitoring is the early-warning mechanism
- [[multi-agent-llm-privacy]] — parent concept; this concept adds the session-level completeness dimension
- [[eval-safety-gap]] — this is a privacy-specific instance (25th)
- [[llm-agent-isolation-taxonomy]] — visible exits map to crossing points of the five-boundary taxonomy
- [[2026-09-17-asleval-measuring-privacy-exposure-displacement-in-llm-agent]] — founding source

# TODO: source needed
Full paper methods (arXiv:2609.18864) not yet clipped — abstract only. Per-environment breakdowns, exact target-set construction methodology, and false-discovery rates from attacker self-reports pending full text.
