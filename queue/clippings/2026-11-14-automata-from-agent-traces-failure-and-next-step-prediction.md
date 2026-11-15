---
source_id: 2026-11-14-automata-from-agent-traces-failure-and-next-step-prediction
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-11-14-automata-from-agent-traces-failure-and-next-step-prediction.md
queued: 2026-11-14 19:19:34
status: ingested
---

# Brief: Finite-State Machines from Agent Traces for Failure and Next-Step Prediction

- **Source.** arXiv:2608.23670v2, cs.AI. Collapses LLM agent execution traces into compact finite-state machines (7-43 states) that predict next steps and failures with AUROC up to 0.94 on held-out data; enables early stopping before task completion.
- **Strongest claim.** "Behavioral topology thus appears shaped more by the deployment harness than by the LLM, providing a model-agnostic structural primitive for safety auditing and runtime monitoring."
- **Touches.** [[agentic-evaluation]], [[harness-induced-belief-divergence]], [[auctus-systems-and-ops]]; new stubs: [[fsm-trace-extraction]], [[agent-behavioral-topology]].
- **If right, what changes.** Strengthens causal claim that deployment harness (not model capacity) drives agent behavior structure; adds toolkit for monitoring agent drift and failure detection independent of LLM swap.
- **Recommendation.** INGEST – clear fit to agentic-evaluation thread, peer-reviewed, specific measurable results, directly applicable to JARVIS's own runtime auditing work.

INGESTED – fsm-trace-extraction (touched 4 pages)
