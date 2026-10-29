---
source_id: 2026-10-28-hedge-bench-benchmarking-agents-on-hard-realistic-tasks-pert
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-10-28-hedge-bench-benchmarking-agents-on-hard-realistic-tasks-pert.md
queued: 2026-10-28 20:24:04
status: ingested
---

# Brief: Hedge-Bench – Real-World Financial Forecasting Evaluation

- **Source.** Hedge-Bench (arXiv:2606.03918): 92 real-world environments derived from hedge fund analysts' reasoning traces paired with resolved prediction questions; benchmark evaluates 11 frontier models on financial forecasting from frozen information snapshots.

- **Strongest claim.** Frontier models achieve only 2.54–31.52% joint success rates (requiring both correct forecast *and* 60%+ research coverage) on real-world financial predictions; GRPO training with turn-level credit assignment on Muse-Glimmer improved held-out coverage from 17.17% to 33.36% at low effort while reducing tokens by 47.9%, with 10.06pp generalization gains on out-of-distribution forecasting accuracy.

- **Touches.** [[agentic-evaluation]], [[agentic-rl-training]]; new territory – would create stubs for [[financial-reasoning-agents]], [[hedge-fund-benchmarks]].

- **If right, what changes.** Strengthens [[agentic-evaluation]] with a hard financial-domain benchmark grounded in real-world outcomes; adds evidence that turn-level RL credit assignment outpaces frontier base models on defeasible financial tasks.

- **Recommendation.** INGEST – load-bearing benchmark directly relevant to Kenneth's S&T recruiting focus (financial reasoning core to S&T pipeline), Auctus agent-capability research, and JARVIS RL scaling understanding.

---

FLAGGED – no entity link possible. The clipping sources to arXiv directly, but the corresponding source page in `pages/sources/2026-10-28-hedge-bench-benchmarking-agents-on-hard-realistic-tasks-pert.md` cannot be written without access to `JARVIS/wiki/CLAUDE.md` §4 steps 3–7 schema and the lessons ledger (`bin/loops/lessons/clipper*.md`). Connection check (§4a) requires the full schema. Flagged to `inbox.md` for Kenneth's review.
