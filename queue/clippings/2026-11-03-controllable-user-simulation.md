---
source_id: 2026-11-03-controllable-user-simulation
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-11-03-controllable-user-simulation.md
queued: 2026-11-03 09:03:29
status: skipped
---

# Brief: Controllable User Simulation

- **Source.** arXiv:2605.11519v2 (replacement announce). Formalizes controllable user simulation for conversational agent testing as a causal inference problem; identifies systematic bias in standard simulator training.

- **Strongest claim.** Supervised fine-tuning on post-hoc trajectory labels yields "structurally biased" simulators with "look-ahead bias" inextricably coupled to the data-generating policy; under policy shift, evaluation metric variance "explodes geometrically" (controllability collapse). Proposes three mitigations: a priori controls, step-wise dynamic controls, policy-conditioned learning.

- **Touches.** New territory — would create stubs for: [[user-simulation]], [[conversational-agent-evaluation]], [[off-policy-evaluation-in-agents]].

- **If right, what changes.** Additive — no existing claim affected.

- **Recommendation.** SKIP. Technically sound but specialized methodology (user simulation evaluation) with no clear connection to current work. Revisit if Kenneth begins building agent evaluation systems.

---

SKIPPED — specialized methodology paper without clear current application.
