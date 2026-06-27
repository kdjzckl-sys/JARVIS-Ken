---
title: Agent Config Governance
type: concept
created: 2026-06-27
last_updated: 2026-06-27
sources: [2026-06-27-a-deterministic-control-plane-for-llm-coding-agents]
tags: [jarvis, auctus, agent-config, security, supply-chain, infrastructure]
status: stub
---

# Agent Config Governance

The discipline of treating LLM coding agent configuration files (rules files, agent definitions, IDE-specific markdown) as a managed software supply chain rather than write-once artefacts.

## Why it matters

An empirical study of 10,008 public GitHub repos (arXiv:2606.26924) found that agent configs propagate like unmanaged shared libraries: **10.1% SHA-256 exact duplicate rate** across independent orgs, 58% single-commit, <1% declaring permission boundaries. The comparison benchmark is CI/CD workflows, where 33% declare permission boundaries — a 33× gap.

The governance failure has two failure modes:

1. **Supply-chain duplication** — an org copies an agent config from another repo without knowing it; if the source is compromised, the copy inherits the compromise.
2. **Permission vacuum** — agent configs rarely declare what the agent is allowed to do, so the harness runs with implicit broad access. [[jarvis]]'s prior Ultron audit surfaces the same pattern locally (wildcard `Bash(npm run *)` permission).

## Rel(AI)Build framework (founding proposal)

The paper proposes a deterministic control plane with five mechanisms:

| Mechanism | Problem it solves |
|---|---|
| SHA-256 content addressing + HMAC lockfiles + hash-chained audit log | Supply-chain traceability — detects if a config was tampered or copied without attribution |
| Tiered permissions + attack-derived blocklists | Permission vacuum — enforced before LLM invocation |
| Phase state machine with requirement-to-file-to-test traceability | Unbounded agent scope — gates feature work through a structured lifecycle |
| Single canonical definition compiled to seven IDE targets | Config drift across IDE formats — one source of truth |
| Jaccard similarity drift detection | Prompt drift — detects when configs diverge from their baseline |

Core principle: **governance must be deterministic and tool-agnostic — not delegated to further LLM orchestration.**

## JARVIS application

JARVIS's `.claude/agents/*.md` files are the exact artifact class this paper studies. The prior Ultron audit (2026-05-20) already surfaced the permission-boundary gap locally. Rel(AI)Build's framework suggests three durable additions:

1. **Version + hash tracking** on `.claude/agents/` files so changes are auditable
2. **Explicit permission declarations** on every agent skill file (already partially done via frontmatter `tools:` field)
3. **Phase-gating** for agent skill authoring: requirement → implementation → execution-verified → merged (pairs with [[llm-agent-skill-revision]]'s SkillRevise trace-conditioned revision loop)

## Auctus application

Any Auctus multi-agent client deliverable ships agent config files. Rel(AI)Build's permission-tier enforcement and audit-log pattern belong in the Auctus delivery checklist alongside:
- [[multi-agent-llm-privacy]] (AgentLeak — inter-agent channel leakage)
- [[mcp-tool-poisoning]] (ShareLock — MCP tool-description poisoning)
- [[privacy-preserving-rag]] (retrieval-time PII sanitization)

Together these four cover the attack surface model for any Auctus multi-agent build: (1) channel leakage, (2) retrieval-time PII, (3) tool-layer poisoning, (4) config-layer supply chain.

## Related

- [[jarvis]] — operates the Claude Code harness whose `.claude/agents/` files are the primary artifact
- [[auctus-systems-and-ops]] — ships agent configs as client deliverables
- [[mcp-tool-poisoning]] — adjacent: ShareLock attacks the MCP tool-description layer; this concept governs the config layer above it
- [[llm-agent-skill-revision]] — SkillRevise improves agent skill quality; Rel(AI)Build governs the config integrity that contains those skills
