---
title: "A Deterministic Control Plane for LLM Coding Agents"
type: source
created: 2026-06-27
last_updated: 2026-06-27
sources: []
tags: [jarvis, auctus, agent-config, security, supply-chain, infrastructure]
status: draft
raw: raw/web/2026-06-27-a-deterministic-control-plane-for-llm-coding-agents.md
source_id: 2026-06-27-a-deterministic-control-plane-for-llm-coding-agents
author: unknown
published: 2026-06-27
url: https://arxiv.org/abs/2606.26924
---

# A Deterministic Control Plane for LLM Coding Agents

arXiv:2606.26924v1 (cs.AI). Abstract only — full paper not clipped.

## Summary

An empirical prevalence study of 10,008 public GitHub repositories (yielding 6,145 agent config files) finds that LLM coding agent configurations — rules files, agent definitions, IDE-specific markdown — function as an unmanaged shared supply chain. **10.1% of tracked paths are SHA-256 exact duplicates across independent repositories** (fork-adjusted, threshold-independent), with 75.5% of clone pairs crossing organisational boundaries. Two reinforcing patterns: configs are rarely revised (58% single-commit; 0.4 vs 0.6 commits/month age-normalised against CI/CD workflows), and <1% declare permission boundaries (vs 33% of GitHub Actions workflows — 31 true positives in the same sample).

The authors propose **Rel(AI)Build** — a deterministic control plane above the harness that maps one-to-one to these gaps:

- **SHA-256 content addressing + HMAC-stamped lockfiles + hash-chained audit logs** — treats agent definitions as a managed supply chain
- **Tiered permissions + attack-derived blocklists** — enforced before LLM invocation, not after
- **Phase state machine** — gates feature work with requirement-to-file-to-test traceability
- **Single canonical definition compiled to seven IDE targets** — eliminates divergent per-IDE config copies
- **Jaccard similarity drift detection** — detects prompt drift between config versions

Conformance tests on injected violations confirm each mechanism enforces its stated invariant. Developer outcomes remain future work.

Key governance conclusion: **"Governance of this layer must be deterministic and tool-agnostic — not delegated to further LLM orchestration."**

## Key claims

- **load-bearing**: 10.1% SHA-256 exact duplicate rate across independent repos (fork-adjusted); 75.5% of clone pairs cross org boundaries — agent configs propagate like unmanaged shared libraries
- 58% of agent configs have a single commit; normalised edit rate is 0.4 vs 0.6 commits/month for CI/CD workflows — configs are treated as write-once artefacts
- <1% of agent configs declare permission boundaries; 33% of GitHub Actions workflows in the same sample do — the governance gap between agent configs and CI/CD is a 33× permission-declaration difference
- Rel(AI)Build's phase state machine + traceability + seven-IDE compilation are the framework-level answers to the duplication and drift problems

## Quotes worth preserving

> "Governance of this layer must be deterministic and tool-agnostic — not delegated to further LLM orchestration."

> "A prevalence study of 10,008 public GitHub repositories (n=6,145 agent config files) finds that agent configurations propagate as undeclared shared components: 10.1% of tracked paths are SHA-256 exact duplicates across independent repositories (fork-adjusted, threshold-independent), with 75.5% of clone pairs crossing organisational boundaries."

> "Configurations are rarely revised (58% single-commit; 0.4 vs 0.6 commits/month age-normalised against CI/CD workflows), and rarely declare permission boundaries (<1% of agent configs vs 33% of Actions workflows, n=31 true positives)."

## Connections

- [[jarvis]] — JARVIS's `.claude/agents/` skill files are the exact artifact class this paper studies; the <1% permission-boundary statistic maps directly to JARVIS's prior Ultron audit finding that wildcards collapse intent; Rel(AI)Build's phase state machine + audit log apply to JARVIS's agent-invocation governance
- [[auctus-systems-and-ops]] — any Auctus multi-agent client deliverable ships agent config files; the supply-chain duplication risk applies at client handoff; Rel(AI)Build's permission-tier enforcement belongs in the Auctus delivery checklist alongside AgentLeak (channel privacy) and ShareLock (MCP poisoning)
- [[agent-config-governance]] — new concept stub; this paper is the founding source
- [[mcp-tool-poisoning]] — adjacent attack surface; ShareLock poisons at the MCP tool-description layer, this paper governs the agent-config layer above it — together they define the supply-chain + tool-layer threat model for JARVIS and Auctus builds
- [[llm-agent-skill-revision]] — SkillRevise improves agent skill quality via execution-trace feedback; Rel(AI)Build governs the config integrity that contains those skills — complementary, not redundant
