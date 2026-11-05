---
source_id: 2026-11-05-safety-or-just-capability-a-validity-audit-of-agent-safety-b
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-11-05-safety-or-just-capability-a-validity-audit-of-agent-safety-b.md
queued: 2026-11-05 00:53:03
status: ingested
---

# Brief: Agent-Safety Benchmarks Lack Validity

- **Source.** arXiv:2607.28685v2 (2026-11-05): Validity audit of 4 major agent-safety benchmarks (R-Judge, InjecAgent, AgentHarm, AgentDojo) run on 22 models, with MMLU/GPQA measured as capability composite.
- **Strongest claim.** Metric itself is the problem: on binary-trace benchmarks scored by F₁, an "always positive" policy achieves F₁ = 0.690 on R-Judge—above five of 21 models that discriminate. Across three broad-coverage benchmarks, the same 18 models rank differently; R-Judge specificity vs. AgentHarm safety correlates −0.64 at n=7 but +0.02 at n=18 (small-panel artifact). Capability predicts task success (ρ=+0.60) but correlates negatively with misalignment safety (ρ=−0.44, n=21, p<0.001).
- **Touches.** [[agentic-evaluation]], [[eval-safety-gap]].
- **If right, what changes.** Strengthens eval-safety-gap evidence with concrete methodological critique: current agent-safety benchmarks exhibit metric pathologies, small-panel instability, and an unexpected capability-safety tradeoff. Fundamental validity problem, not just sampling noise.
- **Recommendation.** INGEST.

---

INGESTED – `2026-11-05-agent-safety-benchmarks-validity-audit` (touched 2 pages)
