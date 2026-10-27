---
source_id: 2026-10-27-latent-goal-prediction-from-language-for-model-based-plannin
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-10-27-latent-goal-prediction-from-language-for-model-based-plannin.md
queued: 2026-10-27 03:45:14
status: ingested
---

# Brief: LAGO — Latent Goal Prediction from Language for Model-Based Planning

- **Source.** LAGO (arXiv:2606.20627v3): a hierarchical world model that jointly trains action-conditioned dynamics prediction and language grounding in a shared latent space, decomposing long-horizon instructions into dynamically repredicted subgoal sequences.

- **Strongest claim.** On long-horizon navigation with curved, hazard-constrained paths, LAGO "more than doubles the success rate of a goal-conditioned behavior cloning policy trained on the same demonstrations" and outperforms vision-language reward models, including ones with ground-truth dynamics.

- **Touches.** `[[agentic-evaluation]]`, `[[hierarchical-planning]]`, `[[long-horizon-terminal-evaluation]]`, `[[eval-safety-gap]]`; new entity stub: `[[latent-goal-prediction]]`.

- **If right, what changes.** Unified latent-space training on dynamics + language outperforms decoupled vision-language models—suggests language grounding is stronger in the world model's own geometry than in external vision-language reward functions.

- **Recommendation.** INGEST — primary research source with clear technical novelty and strong empirical results on agent planning; extends the agentic-evaluation thread (next paper in JARVIS cluster).

---

INGESTED – sources/2026-10-27-lago.md (touched 4 pages, created 1 stub: latent-goal-prediction)
