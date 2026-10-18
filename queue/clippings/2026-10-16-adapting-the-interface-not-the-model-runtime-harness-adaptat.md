---
source_id: 2026-10-16-adapting-the-interface-not-the-model-runtime-harness-adaptat
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-10-16-adapting-the-interface-not-the-model-runtime-harness-adaptat.md
queued: 2026-10-16 09:46:53
status: ingested
---

# Brief: Runtime Harness Adaptation Without Model Changes

- **Source.** arXiv:2605.22166v3, "Adapting the Interface, Not the Model: Runtime Harness Adaptation for Deterministic LLM Agents." Life-Harness improves frozen models through lifecycle-aware runtime adaptation, converting failure patterns into reusable interventions across environment contracts, skill execution, and trajectory regulation. Tested on AgentBench, τ-bench, τ²-bench, AppWorld; 18 open-weight models; 3 frontier models.

- **Strongest claim.** Qwen3-4B-Instruct achieves 28.7pp absolute improvement over Meta-Harness and 7.5pp over AHE through harness-only adaptation, using 8.5% and 68.4% fewer optimization tokens respectively. Proves the model-agnostic interface is often the capability bottleneck.

- **Touches.** [[jarvis]], [[agentic-evaluation]]; new concept [[runtime-harness-adaptation]] (lifecycle-aware intervention design from failure trajectories).

- **If right, what changes.** Strengthens thesis that JARVIS-class runtimes improve through orchestration design rather than model selection. Shifts optimization target from "which LLM" to "how do we mediate observation, tool binding, feedback, trajectory control"—JARVIS's core function.

- **Recommendation.** INGEST. Direct applicability to harness design, actionable mechanisms (environment contracts, trajectory regulation), minimal redundancy with existing eval papers. Fills a concept gap (no prior page on systematic harness adaptation).

---

INGESTED ? 2026-10-16-adapting-the-interface-not-the-model (touched 3 pages: [[jarvis]], [[agentic-evaluation]], [[runtime-harness-adaptation]] stub)
