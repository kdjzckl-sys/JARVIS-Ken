---
title: VLoc Bench
type: entity
created: 2026-09-15
last_updated: 2026-09-15
sources: [2026-09-15-vulnerability-localization-benchmark-measuring-agentic-secur]
tags: [security, benchmarking, repository-scale, vulnerability]
status: stub
---

# VLoc Bench

Vulnerability Localization Benchmark (arXiv:2609.15939). First benchmark measuring repository-scale vulnerability localization as a distinct agentic capability.

**Scope**: 500 real-world vulnerabilities from 290 repositories, 6 package ecosystems, 147 CWE categories. Each task: CWE description + read-only terminal access → agent must return affected files. Paired patched snapshot tests whether the agent can confirm a vulnerability is no longer present.

**Scale of evaluation**: 27 language models + 4 static-analysis tools under a common agent interface.

**Key number**: best system achieves 0.229 File F1. 38.4% of tasks: no correct localization from any model.

**Dual finding**: localization skill and post-remediation verification are orthogonal failure axes — good localizers can still hallucinate unsupported locations on patched repositories.

D64 in [[agentic-evaluation]]. 23rd instance of [[eval-safety-gap]]. Auctus delivery surface #63. Paper #137 in JARVIS multi-agent cluster.

## Sources

- (2026-09-15-vulnerability-localization-benchmark-measuring-agentic-secur) — founding source; arXiv:2609.15939; abstract only

## Related

- [[vulnerability-localization]] — concept page for the capability this benchmark measures
- [[agentic-evaluation]] — D64 dimension
- [[eval-safety-gap]] — 23rd proxy-target divergence instance
- [[auctus-systems-and-ops]] — security agent delivery surface
- [[jarvis]] — security analysis application
