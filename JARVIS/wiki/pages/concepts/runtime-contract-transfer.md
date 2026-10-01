---
title: Runtime Contract Transfer
type: concept
created: 2026-10-01
last_updated: 2026-10-01
sources: [2026-10-01-evaluating-agents-across-runtime-contracts-when-mismatch-cos]
tags: [codeact, runtime, agents, evaluation, stateless, persistent, fine-tuning]
status: stub
---

# Runtime Contract Transfer

Whether a CodeAct-style language-model agent trained under one runtime contract (persistent state preserved across actions vs. stateless state cleared each action) remains effective when deployed under the other.

**The mismatch failure mode**: an agent trained on persistent-runtime traces develops strategies that maintain a running record across Python actions. Under stateless deployment, that record is erased at each step. The agent then spends its per-turn tool-call budget rebuilding the record — consuming calls needed for task progress.

**Two observable manifestations** (arXiv:2603.01209, founding source):

| Cap | Matched quality | Mismatched quality | Token cost ratio |
|---|---|---|---|
| 80 calls/turn | 0.77 | 0.61 | 4.4× |
| 25 calls/turn | 0.66 | 0.07 | (collapse) |

At a loose cap, mismatch appears as wasteful over-computation. At a tight cap, the same mismatch becomes near-total quality failure because the rebuild loop consumes the entire budget before progress is made.

**Evaluation implication**: fixed-runtime benchmarks can conceal this failure entirely — a persistent-trained agent evaluated only under matched persistent deployment looks fully capable. Evaluations must specify episode limits, test cross-contract deployment, and report cost alongside quality.

**JARVIS relevance**: `claude -p` headless agents are stateless per-invocation. Any fine-tuned agent seat trained on persistent-context traces (multi-turn research trajectories, sequential planning loops) faces this mismatch on the JARVIS fleet. Training traces and deployment runtime contract must match.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #76: fine-tuned agents in client deployments must document the runtime contract used during training; evaluation must run under the deployment contract; cost must be reported alongside quality
- [[agentic-evaluation]] — D72; runtime-contract mismatch as a required evaluation reporting dimension
- [[eval-safety-gap]] — 31st instance of proxy-target divergence; fixed-runtime score is the proxy; runtime-transfer quality + cost is the target
- [[jarvis]] — stateless headless fleet; runtime contract is a first-class design constraint for any fine-tuned seat
- [[2026-10-01-evaluating-agents-across-runtime-contracts-when-mismatch-cos]] — founding source; arXiv:2603.01209v3
