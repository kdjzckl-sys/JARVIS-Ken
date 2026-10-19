---
source_id: 2026-10-19-metro-wm-long-horizon-latent-planning-with-realisable-sub-go
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-10-19-metro-wm-long-horizon-latent-planning-with-realisable-sub-go.md
queued: 2026-10-19 08:29:30
status: ingested
---

# Brief: Metro-WM—Grounding Sub-Goals in Observed Experience

- **Source.** Metro-WM (arXiv:2609.31868v2, Oct 2026): hierarchical world-model planner for long-horizon goal-reaching that retrieves sub-goals from observed trajectories rather than generating latent vectors.
- **Strongest claim.** "Unconstrained latent sub-goal prediction is fundamentally flawed"—leading macro planners routinely emit physically unrealisable sub-goals. Metro-WM fixes this by building a graph of observed frames and retrieving genuine states as intermediate goals, enabling 37.33pp improvement in long-horizon success over the prior state-of-the-art.
- **Touches.** [[agentic-rl-training]], [[agentic-evaluation]], [[hierarchical-planning]] (new stub), [[world-models]] (new stub).
- **If right, what changes.** Strengthens the case that grounding hierarchical planning in observed experience beats generating unverified latent sub-goals; reframes a core failure mode from optimization instability to fundamental un-groundedness.
- **Recommendation.** INGEST—clear load-bearing claim about a systemic failure in hierarchical planners, novel solution with strong empirical results (10.9x speedup, 13–56x less compute), directly relevant to agentic planning and skill-learning lanes.

---

INGESTED — 2026-10-19-metro-wm-long-horizon-latent-planning (touched 4 pages: 2 existing, 2 new stubs)
