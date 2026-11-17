---
title: Agentic RL Training
type: concept
created: 2026-07-01
last_updated: 2026-09-04
sources: [2026-11-16-certified-policy-optimisation-for-nested-causal-bandits-via, 2026-11-06-diagnosing-and-improving-probabilistic-reasoning-in-large-la, 2026-11-05-reinforcement-learning-in-gui-agents-a-survey-toward-digital, 2026-10-27-terminus-4b-can-a-smaller-model-replace-frontier-llms-at-age, 2026-10-21-rewards-for-budget-aware-multi-turn-agents-that-adapt-to-arb, 2026-10-19-oscc-certified-observation-safe-coupling-optimization-for-gr, 2026-07-01-literesearcher-a-scalable-agentic-rl-training-framework-for, 2026-08-03-role-agent-bootstrapping-llm-agents-via-dual-role-evolution, 2026-08-11-acevo-adversarial-co-evolution-of-problem-distributions-and, 2026-08-12-cusearch-curriculum-rollout-sampling-via-search-depth-for-ag, 2026-08-12-memory-augmented-reinforcement-learning-agent-for-cad-genera, 2026-08-18-listen-reason-and-segment-aligning-lalms-with-editorial-judg, 2026-08-25-reinforcing-the-worlds-edge-a-continual-learning-problem-in, 2026-09-04-coral-towards-autonomous-multi-agent-evolution-for-open-ende, 2026-09-07-a-verifier-guided-explainable-reasoning-framework-with-gold, 2026-10-01-skillmaster-toward-autonomous-skill-mastery-in-llm-agents, 2026-10-01-survival-is-the-only-reward-sustainable-self-training-throug, 2026-10-09-masked-diffusion-language-models-are-strong-and-steerable-te, 2026-10-19-contractrl-shielded-group-relative-policy-optimization-for-a, 2026-10-19-r-2-flow-recursive-self-improvement-via-recursive-skill-evol, 2026-10-19-metro-wm-long-horizon-latent-planning-with-realisable-sub-go]
tags: [reinforcement-learning, llm-agents, deep-research, training-paradigm]
status: stub
last_updated: 2026-11-16
---

# Agentic RL Training

Applying reinforcement learning to train LLM-based agents for complex multi-step tasks — especially deep research — rather than relying on supervised fine-tuning or hand-crafted synthetic data.

## Core failure modes (per LiteResearcher)

Two coupled challenges constrain agentic RL scaling for research:
1. Hand-crafted synthetic data cannot elicit genuine real-world search behavior — agents learn to match training distribution, not to actually search.
2. Real-world search dependency during RL training creates instability (noisy rewards, variable retrieval) and prohibitive cost at scale.

## LiteResearcher's approach (founding source)

Construct a "lite virtual world" that mirrors real-world search dynamics: stable enough for RL training (reproducible, controllable environments), realistic enough to elicit genuine search strategies. Enables a continuously improving training recipe without real-world dependency. Result: LiteResearcher-4B (4B parameters) achieves GAIA 71.3% and Xbench 78.0% — open-source SOTA, reportedly beating Claude-4.5 Sonnet and Tongyi DeepResearch.

## Relevance to JARVIS / Auctus

Model scale is less determinative than training regime quality for research-agent capability. Relevant to model selection on research-heavy Auctus deliverables and to understanding the capability trajectory of models JARVIS dispatches. Abstract only — preliminary.

## Role-Agent: dual-role bootstrapping (2026-08-03)

A complementary self-improvement mechanism: a single LLM plays both agent and environment roles simultaneously, generating its own training signal via two loops:

- **WIA** (World-In-Agent): predicts future states after each action; alignment between prediction and reality is a process reward → encourages environment-aware reasoning without a separate world model.
- **AIW** (Agent-In-World): analyzes failure modes from failed trajectories, retrieves tasks with similar failure patterns, reshapes training data distribution for targeted curriculum practice.

Average gain: >4% over strong baselines across multiple benchmarks (arXiv:2606.10917, abstract only).

Positioning: where LiteResearcher addresses the *environment stability* bottleneck (simulated virtual world avoids noisy real-world retrieval), Role-Agent addresses the *signal quality* bottleneck (self-generated process rewards from world-model prediction alignment, plus failure-driven curriculum). The two are complementary rather than competing. See also [[llm-agent-skill-revision]] (SkillRevise) — AIW's failure-retrieval curriculum is the training-time analog of SkillRevise's trace-grounded per-skill revision.

## ACEvo: adversarial co-evolution of training distribution (2026-08-11)

Third axis: adversarial co-evolution of the training distribution itself. Both the problem generator and the heuristic solver are LLM programs that co-evolve — generator is refined to propose harder instances calibrated to solver's current ceiling; solver is refined on that evolving distribution. Training distribution never saturates.

Orthogonal to LiteResearcher (fixed environment, evolving policy) and Role-Agent (fixed environment, self-generated process rewards). Generator-solver co-evolution makes the evaluation distribution itself a dynamic, adversarially calibrated artifact. Instantiated on routing problems (TSP, OP, CVRP). Abstract only — treat as preliminary. See [[adversarial-curriculum-design]].

## CuSearch: search-depth curriculum (2026-08-12)

Fourth axis: trajectory sampling strategy within a fixed batch. Core claim (load-bearing): per-trajectory search depth is a reliable, annotation-free proxy for retrieval supervision density. Deeper-search trajectories contain more retrieval decision points and thus provide denser direct supervision for the retrieval sub-policy. Standard GRPO samples uniformly — this wastes update budget on shallow, less-informative trajectories. The SDGA operator reallocates the fixed budget toward the deepest trajectories in each batch: SDGA-Auto always picks the deepest available (implicit curriculum as depth distribution shifts upward); SDGA-Phase explicitly advances the threshold as deeper trajectories become abundant. Up to 11.8 exact-match point gain over GRPO on ZeroSearch.

Orthogonal to all three prior axes: LiteResearcher addresses *environment stability*, Role-Agent addresses *process reward signal quality*, ACEvo addresses *training distribution co-evolution*. CuSearch addresses the *sampling strategy within a fixed batch* — which trajectories receive the update budget. No environment change, no extra reward signal, no co-evolution required. Abstract only. See [[search-depth-curriculum]].

## Memory-augmented RL: dual-track memory + retrieval policy (2026-08-12)

Fifth axis: RL applied to the retrieval policy over a structured dual-track memory module. arXiv:2605.19748 addresses CAD generation — a domain with hard geometric constraints that expose a failure mode embedding-based retrieval cannot avoid alone.

The framework exposes the geometric kernel as a structured typed toolchain (callable by the agent) and runs a closed-loop pipeline: design intent understanding → global planning → execution → multi-dimensional verification. Memory is split into two tiers:
- **Case library**: past CAD examples (instance-level; episodic / hippocampal)
- **Skill library**: reusable geometric procedures (procedure-level; analogous to neocortical consolidation)

A **dynamic utility retrieval algorithm** governs which items from each tier are surfaced. Rather than ranking by embedding cosine similarity alone, RL trains a retrieval *policy* optimized on downstream task utility — whether the retrieved item actually helped the agent succeed. This directly addresses the **retrieval trap**: examples that are semantically similar but geometrically infeasible rank high on cosine but cause downstream failures. RL penalizes these retrievals at the policy level. Result: online self-correction and continual evolution without extra annotated data.

Positioning against other four axes:
- LiteResearcher addresses the *environment stability* bottleneck (stable simulated world for RL training).
- Role-Agent addresses the *signal quality* bottleneck (self-generated process rewards from world-model alignment).
- ACEvo addresses the *training distribution* bottleneck (adversarial co-evolution keeps the distribution from saturating).
- CuSearch addresses the *batch sampling* bottleneck (depth-aware reallocation of the update budget within a fixed batch).
- This axis addresses the *retrieval policy* bottleneck (what gets fetched from a dual-track memory store under hard constraints) — orthogonal to all four.

See [[retrieval-trap]] (founding source). Abstract only.

## AudioChaps: GRPO for audio chapterization (2026-08-18)

Sixth axis: GRPO applied without SFT cold start to end-to-end LALMs for audio chapterization — the first audio-modality instance of GRPO training in this wiki.

AudioChaps-R1-Zero (GRPO, no SFT cold start) improves average F1 by **33 points** over SOTA LALM (Audio-Flamingo-3-Think). AudioChaps-R1 (full framework) reaches **+49 points**. Training is guided by Chain-of-Thought reasoning over long acoustic contexts, supervised on creator-annotated YouTube chapter boundaries plus a structured CoT dataset for boundary-decision reasoning.

Key design insight: audio chapterization boundaries are defined by subjective editorial judgment, not objective acoustic events — making this a test of GRPO's ability to align models toward approximating human intent rather than detecting measurable signals. GRPO succeeds without an SFT warm start on this task, extending GRPO's validated scope beyond text/code/math domains into long-context audio sequence reasoning.

Positioning against other five axes:
- LiteResearcher addresses the *environment stability* bottleneck (stable virtual world for RL training).
- Role-Agent addresses the *process reward signal quality* bottleneck (world-model prediction alignment).
- ACEvo addresses the *training distribution* bottleneck (adversarial co-evolution).
- CuSearch addresses the *batch sampling* bottleneck (depth-aware update reallocation).
- Memory-augmented RL addresses the *retrieval policy* bottleneck (utility-trained retrieval over dual-track memory).
- AudioChaps addresses *cross-modal generality* — not a new failure mode fix, but a domain validation showing GRPO is modality-agnostic for editorial-alignment task types.

Abstract only. See [[audio-chapterization]] and [[large-audio-language-models]].

## Formal degradation theory: invariant core and survival horizon (arXiv:2603.06813)

Seventh axis: a formal theory of *when* learned RL structures degrade in multi-agent settings — not a new training method, but the theoretical foundation for understanding the durability of anything the prior six axes produce.

The central insight: in a stationary decentralized Markov game, the joint game is stationary but the focal agent faces a continual RL problem as peers update. The **invariant core** — maximal abstract patterns in successful focal trajectories — is the reusable structure at stake. The conditioning theorem gives a worst-case-tight degradation bound: peer-policy drift ε → coverage loss ≤ ε/p₀ (sharp), yielding a certified Ω(1/η) survival horizon. Under an explicit effective-conflict condition → matching Θ(1/η) first-exit law.

Implications for the prior six axes:
- LiteResearcher's learned search strategies degrade as the information environment evolves (peers = web/retrieval landscape).
- Role-Agent's WIA world-model predictions degrade as the opponent adapts.
- CuSearch's depth-based sampling assumes a stable trajectory distribution — peer drift invalidates this.
- Memory-augmented RL's dual-track memory entries age out as the task environment shifts.
- AudioChaps GRPO alignment degrades as editorial standards drift.

The survival-horizon bound provides the principled expiry criterion: once ε × (1/p₀) exceeds the coverage margin, a cached behavior pattern should be re-derived. This connects directly to [[library-drift-governance]] — the governance-side failure mode this theory explains from first principles.

Abstract only. See [[invariant-core]] and [[continual-rl-multi-agent]] for concept pages.

## Ninth axis: Verifier-Guided RLVR (2026-09-07)

Ninth axis: RLVR where the reward signal is constructed from symbolic domain verifiers — not a trained reward model, not human feedback, not process-prediction alignment. A task-aware MoE router dispatches each problem to its domain verifier (FOL/Z3 for logic; formula + unit-aware solver for physics), and verifier feedback drives three downstream uses: candidate evaluation, self-revision, and RLVR reward construction.

**Key result** on 438 held-out educational QA examples (Qwen2.5-3B-Instruct): RLVR increases P3 (reasoning depth + explainability) from 50.68% to 72.20% (+21.52pp) while hybrid P1 (answer correctness) remains approximately stable at 55.94%. Self-consistency alone adds +1.37pp on P1; symbolic verification provides the remaining hybrid P1 gain. RLVR and symbolic verification improve different dimensions and are complementary.

**Gold-anchored initialization**: QLoRA fine-tuning anchored to authoritative gold answers precedes RLVR. This prevents reward hacking — without the anchor, the policy could learn to satisfy the verifier surface-level criteria without improving reasoning quality. Analogous role to the KL anchor in [[anchored-supervised-fine-tuning]], but applied as a pre-RLVR seam rather than a data-quality filter.

**Positioning against eight prior axes**:
- LiteResearcher: *environment stability* (stable virtual world for RL)
- Role-Agent: *process reward signal quality* (world-model prediction alignment)
- ACEvo: *training distribution* (adversarial co-evolution)
- CuSearch: *batch sampling* (depth-aware update reallocation)
- Memory-augmented RL: *retrieval policy* (utility-trained retrieval under hard constraints)
- AudioChaps: *cross-modal generality* (GRPO for editorial-alignment audio tasks)
- Invariant core theory: *formal degradation* (survival-horizon bound for learned structures)
- CORAL: *inference-time evolution* (shared persistent memory, no gradient RL)
- **This axis**: *verifier-grounded reward construction* — domain verifiers as the authoritative, deterministic reward signal; the reward cannot be gamed by pattern-matching because the verifier is formal and task-specific.

**P1/P2/P3 evaluation framework** (portable): P1 = answer correctness; P2 = evidence/unit consistency; P3 = reasoning depth + explainability. Abstract only. See [[verifier-guided-rlvr]] for the concept page.

## Thirteenth axis: ContractRL — Contract-Constrained Sequential Patch Repair (2026-10-19)

This axis diverges from all twelve prior axes in what it targets: not the reward function, training distribution, world model architecture, sampling strategy, or selection mechanism — but the **action space formalization** for structured output correction.

**The core problem**: full regeneration of a failed JSON/tool-call enlarges the action surface (any token sequence is legal) and makes repair behavior unauditable. Prior axes produce capable policies but leave the repair surface unstructured.

**ContractRL's mechanism**: a contract-derived action mask (derived from the JSON Schema / execution contract) restricts each step to a bounded set of RFC-6902 operations (add/remove/replace/move/copy/test at a specific JSON Pointer path). A deterministic validator handles the state transition. Three decision types — patch, retry, abstain — are policy-optimized under a contract-constrained group-relative objective. Canonical targets and semantic labels stay outside the online state until trace freeze, preventing shortcut learning.

**Key results** (abstract only; 192 cases/seed × 5 seeds):
- ContractRL: 0.9362 semantic success, 34.4 tokens
- Patch-SFT: 0.9076 semantic success, 44.9 tokens (23.6% more tokens, lower accuracy)
- Full regeneration: 0.9148 semantic success, 137.2 tokens (3.99× more tokens)
- Policy optimization: supervised ContractRL 0.9186 → optimized 0.9375
- Paired vs. Patch-SFT: +0.0396 semantic difference (95% CI [+0.0137, +0.0662], p=0.0039)

**Relationship to axis 9 (verifier-guided RLVR)**: axis 9 uses verifier feedback as the reward signal. ContractRL uses verifier feedback to derive an action mask — constraining the legal action set *before* sampling, not scoring after. The two compose: a ContractRL repair loop could use a verifier-guided reward (axis 9) while enforcing a contract-derived action mask (axis 13).

**Implication for JARVIS**: JARVIS's agent fleet makes structured tool calls on every dispatch, research, and enrichment step. The 4× token reduction on single-field schema violations (34.4 vs 137.2 tokens) is directly applicable. The action mask also makes repair traces auditable — only RFC-6902 operations are legal at each step.

**Positioning against prior twelve axes**:
- All twelve prior axes address training regime, reward design, world model architecture, sampling strategy, or selection mechanism.
- This axis addresses the *repair action space* — how to formalize and constrain the set of legal edits to a structured output when a schema/contract violation is detected.
- Orthogonal to all twelve prior axes — not a competing method but a distinct problem layer.

Abstract only — one source. See [[contractrl]] for the concept stub.

## Sixteenth axis: OSCC — Certified Gradient-Aware Counterfactual Coupling (2026-10-19)

This axis diverges from all fifteen prior axes in what it targets: not the reward signal, training distribution, sampling strategy, world model architecture, repair action space, flow training, or inference-time retrieval — but the **noise in the policy gradient estimator itself** when using counterfactual rollout comparisons in imperfect-information environments.

**The problem**: coupled rollouts reduce the variance of counterfactual action comparisons. But in imperfect-information environments (partial observability, hidden state, multi-agent games), standard CRN constructions fail in two ways: (1) invalid couplings can expose hidden state, synchronize endogenous policy randomness, or misalign chance events after counterfactual histories diverge; (2) for multi-action policy optimization, minimizing return-contrast variance is the wrong objective — the optimizer depends on the return covariance projected through local policy-gradient geometry.

**OSCC's approach**: define an admissible coupling class through five criteria (marginal preservation, information-state safety, branch-local policy randomness, semantic event alignment, trace-before-oracle replay). The central theoretical result: for marginal-preserving couplings, policy-gradient noise changes are determined by **policy-Jacobian-weighted off-diagonal return covariance** — not raw return-contrast variance. OSCC-Select is a calibration-only algorithm choosing among four strategies (independent, root-only, continuation-only, fully coupled) using separate safety and gain certificates.

**Key results** (on Leduc poker, 100,000 fixed-root comparisons):
- Fully coupled CP-GRPO reduces return-contrast variance from 41.1158 to 18.1441 — **55.87% reduction** — while preserving declared branch marginals.
- With three actions, OSCC-Select (continuation coupling) attains gradient-noise trace 0.0783 vs. 0.0917 for return-variance selection — the correct gradient-aware objective outperforms naive variance minimization.
- Calibration certification rises from 0.327 (64 calibration groups) to 0.995 (2,048 groups).

**Positioning against prior fifteen axes**:
- Axes 1–15 address what to optimize (reward, verifier, flow), how to sample, how to select, or what architecture to use.
- This axis addresses a lower-level bottleneck: **the statistical quality of the policy gradient estimate** when comparing counterfactual rollouts in partially-observable environments. Invalid coupling is worse than no coupling; certified coupling is meaningfully better than uncoupled baselines.
- Orthogonal to all prior axes — a coupling correctness gate that applies to any GRPO-style training in multi-action imperfect-information settings.

**Relationship to prior GRPO axes (6/9/10/13)**: axis 6 (AudioChaps GRPO) demonstrated GRPO's cross-modal generality; axis 9 (verifier-guided RLVR) addressed reward signal construction; axis 10 (SkillMaster DualAdv-GRPO) separated skill-editing from task-solving advantage estimation; axis 13 (ContractRL) constrained the repair action space. This axis addresses what happens **before** the GRPO update: whether the rollout pairs being compared are gradient-informationally valid.

Abstract only — one source. See [[counterfactual-coupling]] for the concept hub.

## Seventeenth axis: Budget-Aware Multi-Turn RL — Reward-Shaping for Resource Allocation (2026-10-21)

This axis diverges from all sixteen prior axes in what it trains: not the reward signal construction, sampling strategy, world model architecture, skill repertoire, or gradient estimator — but the agent's ability to **internalize a stated resource budget as a behavioral constraint** across multi-turn interactions.

**The problem**: LLM agents are typically given an inference budget (tokens, API calls, environment steps, turns) and told to maximize task success within it. An external harness can enforce the cutoff, but an externally-enforced agent does not learn to adapt its strategy to the budget — it just runs until cut off. This paper asks whether reward shaping can teach agents to self-regulate.

**The approach**: adapt existing length-penalty reward formulations to multi-resource budget constraints, introduce new penalty formulations, and compare 11 objectives in a shared training pipeline. Qwen3.5 4B and 9B trained on AppWorld (tokens, API calls, environment steps) and BabyAI (turn budgets). A separate policy per environment-resource combination, but each policy trained across a distribution of budget values rather than a single fixed budget.

**Core finding** (load-bearing): penalizing overspending substantially improves both within-budget success and natural compliance over task-success-only training. The agent learns to adapt to stated budget AND task difficulty — not just to a fixed threshold.

**Reward design tradeoffs**:
- **Sigmoid overspend penalty**: most often achieves the highest within-budget success at a given budget value.
- **Fixed negative overspend reward**: yields the strongest natural compliance (voluntary budget respect without external enforcement).
- **Combined frequency + magnitude penalty**: smallest average gap to the best method across budget values — the most robust choice when the deployment budget is not known in advance.

**Generalization**: gains extend to unseen budgets and zero-shot to a shifted task distribution and a new benchmark. This validates training across budget values rather than per-budget policies.

**Positioning against prior sixteen axes**:
- All sixteen prior axes address: training environment design (axes 1–4, 6–8), reward signal quality (axes 5, 9), skill management (axis 10), survival without reward (axis 11), world model architecture (axis 12), repair action space (axis 13), flow-based training (axis 14), sub-goal grounding (axis 15), gradient estimator correctness (axis 16).
- This axis addresses *budget-adaptive behavioral learning via reward shaping* — the agent learns to treat stated resource limits as first-class task constraints, not external guardrails. Orthogonal to all prior axes.

**Implication for JARVIS**: JARVIS overnight loops and multi-step dispatch chains have implicit token and API-call budgets. Any RL-trained loop component can incorporate overspend-penalty rewards to produce a budget-adaptive policy. The combined frequency + magnitude penalty is the recommended starting point for a deployment where the budget is set at runtime.

Abstract only — one source. See [[budget-aware-multi-turn-rl]] for the concept hub. Related but distinct: [[observation-budgeting]] governs external state checks given an observation budget; this axis governs total resource spend via a trained policy.

## Eighteenth axis: Terminus-4B — SFT+RL Post-Training for Terminal Execution Subagents (2026-10-27)

This axis diverges from all seventeen prior axes in what it targets: not reward signal construction, training distribution, sampling strategy, world model architecture, skill repertoire, gradient estimator correctness, or budget internalization — but **task-specialized post-training of a small model to replace a frontier model as a subagent for a narrow execution class**.

**The problem**: modern coding agents delegate terminal execution (running builds, tests, shell commands) to subagent loops. The verbose outputs those loops produce (build logs, stack traces, test results) are isolated inside the subagent context, keeping the main agent's context clean. But those subagents typically use frontier models — the same expensive models as the orchestrator — even though terminal execution is a far narrower and more structured task than general coding.

**Terminus-4B's approach**: post-train Qwen3-4B via SFT (demonstrations of terminal execution) followed by RL with rubric-based LLM-as-judge reward (measuring whether the subagent successfully completed the terminal task). No architectural change to the orchestrator; only the subagent's backbone changes.

**Key results** (SWE-Bench Pro + internal SWE-Bench C#, abstract only):
- Main agent token usage: **~30% reduction** vs. no-subagent baseline, zero performance cost
- Terminal execution quality: "not only closes the gap between the Vanilla Qwen model and frontier models like Claude Sonnet / Opus / GPT-5.3-Codex, but often even exceeds their performance"
- Main agent delegation behavior improves — it delegates more terminal execution tasks once a capable SLM is available

**Why this holds**: terminal execution is a narrow, structured task class with deterministic correctness signals (did the command succeed? did the test pass?). These signals make RL reward construction straightforward and precise. Frontier model generality is overhead here, not an advantage.

**Positioning against prior seventeen axes**:
- Axes 1–4, 6–8 address training environment design, signal quality, curriculum, or distribution
- Axis 5 addresses retrieval policy under hard constraints
- Axis 9 addresses verifier-grounded reward signal construction
- Axis 10 addresses autonomous skill repertoire management
- Axis 11 addresses reward-free environment-mediated selection
- Axis 12 addresses world model architecture for text-based RL
- Axis 13 addresses repair action space formalization
- Axis 14 addresses flow-based training
- Axis 15 addresses sub-goal grounding in world models
- Axis 16 addresses gradient estimator correctness in partial-observability settings
- Axis 17 addresses budget-adaptive behavioral learning
- **This axis addresses task-class specialization**: SFT+RL to produce a narrow-task SLM that outperforms frontier on that class while reducing system cost

**Relationship to axis 1 (LiteResearcher)**: axis 1 established "training paradigm > model scale" for general research tasks. Terminus-4B confirms this principle specifically for terminal execution, adding an architectural dimension: the specialized model should run as a subagent inside a context isolation boundary, not as a drop-in replacement for the orchestrator.

**Implication for JARVIS and Auctus**: the JARVIS routing law already routes "mechanical/classify" tasks to Haiku at low effort. Terminus-4B provides the empirical basis for routing terminal execution tasks specifically to a fine-tuned SLM rather than a frontier model. The [[subagent-context-isolation]] pattern is the structural mechanism: build/test loop verbose outputs stay in the subagent context; the orchestrator receives the result summary only.

Abstract only — one source. See [[terminus-4b]] for the entity and [[subagent-context-isolation]] for the architectural concept.

## Sources

- [[2026-11-16-certified-policy-optimisation-for-nested-causal-bandits-via]] — 21st axis; NCCBs (hierarchical SCM, strategic action sets tactical context), NCTS (mechanism-factorised belief, recursive action), causal PAC-Bayesian deployment certification, progressive certified handover; abstract only
- [[2026-11-06-diagnosing-and-improving-probabilistic-reasoning-in-large-la]] — 20th axis; decision-theoretic decomposition of LLM probabilistic reasoning into belief formation + belief-to-action translation; RL interventions are component-specific — improve target but do not transfer to other component; joint training requires matched training/eval formats; decision performance can improve without belief improvement; synthetic benchmark with known ground truth; frontier + open-source models; three domains; abstract only
- [[2026-11-05-reinforcement-learning-in-gui-agents-a-survey-toward-digital]] — 19th (survey); RL for GUI agents; Offline/Online/Hybrid taxonomy; three trends: composite multi-tier reward, world-model-based training (GUI I/O latency driver), spontaneous System-2 deliberation; roadmap: process rewards, continual RL, cognitive architectures, safe deployment; abstract only
- [[2026-10-27-terminus-4b-can-a-smaller-model-replace-frontier-llms-at-age]] — 18th axis; SFT+RL post-training of Qwen3-4B for terminal execution subagents; ~30% main-agent token reduction at zero SWE-Bench Pro performance cost; matches/exceeds Claude Sonnet/Opus/GPT-5.3-Codex on terminal execution; founding [[terminus-4b]] entity + [[subagent-context-isolation]] concept; abstract only
- [[2026-10-21-rewards-for-budget-aware-multi-turn-agents-that-adapt-to-arb]] — 17th axis; budget-aware multi-turn RL; 11 reward objectives compared; sigmoid penalty → highest within-budget success; fixed negative → strongest natural compliance; combined frequency+magnitude → most robust; generalizes to unseen budgets + zero-shot shifted distribution; Qwen3.5 4B/9B on AppWorld + BabyAI; abstract only
- [[2026-10-19-oscc-certified-observation-safe-coupling-optimization-for-gr]] — OSCC; certified observation-safe counterfactual coupling; 55.87% return-contrast variance reduction on Leduc; gradient-aware coupling criterion (policy-Jacobian-weighted off-diagonal covariance); OSCC-Select calibration-only selector; abstract only
- [[2026-07-01-literesearcher-a-scalable-agentic-rl-training-framework-for]] — founding source; abstract only
- [[2026-08-03-role-agent-bootstrapping-llm-agents-via-dual-role-evolution]] — Role-Agent dual-role bootstrapping; abstract only
- [[2026-08-11-acevo-adversarial-co-evolution-of-problem-distributions-and]] — ACEvo adversarial co-evolution of training distribution; abstract only
- [[2026-08-12-cusearch-curriculum-rollout-sampling-via-search-depth-for-ag]] — CuSearch search-depth curriculum via SDGA; abstract only
- [[2026-08-12-memory-augmented-reinforcement-learning-agent-for-cad-genera]] — memory-augmented RL for CAD generation; dual-track memory + RL retrieval policy + retrieval-trap failure mode; abstract only
- [[2026-08-18-listen-reason-and-segment-aligning-lalms-with-editorial-judg]] — AudioChaps; GRPO + CoT for LALM audio chapterization; +49 F1 points over SOTA; first audio-modality GRPO instance; abstract only
- [[2026-08-25-reinforcing-the-worlds-edge-a-continual-learning-problem-in]] — invariant core + survival horizon; formal degradation theory for RL structures in decentralized Markov games; conditioning theorem (sharp bound ε/p₀); two registered 64-stream studies; abstract only
- [[2026-09-04-coral-towards-autonomous-multi-agent-evolution-for-open-ende]] — CORAL autonomous multi-agent evolution; NOT gradient-based RL — pure LLM-based inference-time evolution with shared persistent memory; SOTA on 10 tasks; 3-10× improvement over fixed evolutionary baselines; 1363→1103 on Anthropic kernel task; the cluster's strongest positive result for persistent-memory multi-agent coordination; abstract only
- [[2026-09-07-a-verifier-guided-explainable-reasoning-framework-with-gold]] — verifier-guided RLVR; symbolic verifiers as reward signal; P1/P2/P3 evaluation decomposition; RLVR +21.52pp on reasoning depth, symbolic verification provides answer-reliability gain; gold-anchored QLoRA initialization; abstract only
- [[2026-10-01-skillmaster-toward-autonomous-skill-mastery-in-llm-agents]] — SkillMaster; DualAdv-GRPO for autonomous skill mastery; trajectory-informed review + counterfactual utility on probe tasks; +8.8% ALFWorld / +9.3% WebShop vs. SOTA; agents become self-improving skill managers; abstract only
- [[2026-10-01-survival-is-the-only-reward-sustainable-self-training-throug]] — "Survival is the Only Reward"; environment-mediated selection replaces reward function entirely; NSL (negative-space learning) = improvement through persistence + pruning under consolidation pressure; no proxy → reward hacking evolutionarily unstable; meta-learning strategies emerge without explicit instruction; abstract only
- [[2026-10-09-masked-diffusion-language-models-are-strong-and-steerable-te]] — MDLMs as steerable text-based world models for agentic RL; bidirectional anchor-aware denoising outperforms AR LMs 4× parameter size on coherence, groundedness, rollout diversity; GRPO + deterministic state checks; 47% absolute OOD gains (ScienceWorld/ALFWorld/AppWorld); 239,403 grounded trajectories; abstract only
- [[2026-10-19-contractrl-shielded-group-relative-policy-optimization-for-a]] — ContractRL; contract-constrained sequential JSON/tool-call patch repair; action mask from contract filters RFC-6902 operations before sampling; 0.9362 semantic success at 34.4 tokens vs. full regeneration 0.9148/137.2 tokens (4× token reduction); paired vs. Patch-SFT +0.0396 (p=0.0039); abstract only
- [[2026-10-19-metro-wm-long-horizon-latent-planning-with-realisable-sub-go]] — Metro-WM; retrieval-based sub-goal grounding in JEPA world models; 15th axis; 37.33pp long-horizon success improvement; 10.9× faster; 13–56× less offline compute; unrealisable sub-goal failure mode documented; abstract only

## Eighth axis: CORAL — Autonomous Multi-Agent Evolution (2026-09-04)

CORAL diverges from every prior axis in this cluster: it is not reinforcement learning in any gradient sense. No reward model, no policy gradient, no training loop. It is inference-time evolutionary search where LLM agents are both the generators and the explorers, coordinated entirely through shared persistent memory.

**What CORAL adds to this cluster**: all seven prior axes involve either a training-time feedback loop (RL, GRPO, curriculum learning) or a formal degradation theory. CORAL is the first axis grounded in inference-time evolution without any training signal — the improvement mechanism is knowledge reuse across agents, not gradient-informed policy updates.

**The four CORAL mechanisms** (structural, not hyperparameters):
1. Shared persistent memory — prior discoveries are accumulated and retrievable by all co-evolving agents; this is the primary improvement driver (per mechanistic analyses)
2. Asynchronous multi-agent execution — no synchronization bottleneck; agents explore in parallel
3. Heartbeat-based interventions — stalled-agent detection and recovery without halting the search
4. Evaluator separation — independent evaluator, not the evolving agents, scores candidates

**Results**: SOTA on 10 mathematical, algorithmic, and systems optimization tasks; 3-10× higher improvement rates vs. fixed baselines; 1363→1103 cycles on Anthropic's kernel engineering task (four co-evolving agents, 18% improvement on the best known result).

**Implication for this cluster**: the distinction between training-time RL and inference-time evolutionary search may matter less than the distinction between *fixed heuristics* and *adaptive knowledge reuse*. CORAL's result suggests that shared persistent memory at inference time can achieve the kind of compounding improvement that RL training achieves at training time — at least for open-ended discovery tasks. This is the strongest positive result in this cluster for persistent-memory multi-agent coordination.

Abstract only — treat quantitative results as preliminary pending full paper. See [[autonomous-multi-agent-evolution]] for the concept hub and [[open-ended-discovery]] for the problem class.

## Tenth axis: SkillMaster — Autonomous Skill Mastery via DualAdv-GRPO (2026-10-01)

SkillMaster diverges from the prior nine axes in what it trains: not *how* an agent searches, reasons, or retrieves — but *how* an agent manages its own skill repertoire. Prior axes improve task execution; SkillMaster improves the skill library the agent uses for task execution.

**What SkillMaster adds**: all prior axes treat skill management as external — governed by teachers, auxiliary modules, or the researcher's design. SkillMaster is the first axis where the agent itself is trained to create, refine, and select skills from trajectory evidence alone.

**Three mechanisms**:
1. **Trajectory-informed skill review** — after each episode, the agent proposes/updates/retains skills from episode evidence. The training signal comes from the agent's own execution trace, not from an external evaluator.
2. **Counterfactual utility** — each candidate skill edit is evaluated on related probe tasks before commitment, providing a direct, targeted learning signal rather than using overall task success as a noisy proxy.
3. **DualAdv-GRPO** — separate advantage estimation for task-solving actions vs. skill-editing decisions. Without the separation, GRPO's single advantage estimate conflates the two objectives and training destabilizes.

**Results**: +8.8% ALFWorld / +9.3% WebShop vs. SOTA baselines; best among all compared methods. Post-training analysis: agents identify skill failures, refine procedural knowledge from trajectory evidence, and transfer improvements to future tasks — with limited skill-bank edits. A smaller, higher-quality library, not unconstrained accumulation.

**Positioning against prior axes**:
- All nine prior axes address the *quality or efficiency of task solving* (environment stability, reward signals, batch sampling, retrieval policy, cross-modal generality, formal degradation, inference-time evolution, verifier-grounded reward).
- SkillMaster addresses *skill repertoire management as a trainable capability* — orthogonal to all nine.

**Relationship to SkillRevise and Gavel**:
- [[llm-agent-skill-revision]] (SkillRevise): revises skill *artifacts* post-hoc from execution traces — the repair loop runs after training, outside the agent.
- [[frozen-llm-skill-routing]] (Gavel): routes among skills at inference time by probing frozen LLM activations.
- SkillMaster: trains the agent to do what SkillRevise does, intrinsically, during task solving. The three compose: SkillMaster → SkillRevise → Gavel.

Abstract only — treat quantitative results as preliminary. See [[autonomous-skill-mastery]] for the concept hub.

## Eleventh axis: NSL — Environment-Mediated Selection for Reward-Free Self-Training (2026-10-01)

This axis diverges from all ten prior axes in one fundamental way: it removes the reward function entirely. Every prior axis assumes some optimization signal — GRPO, curriculum signals, verifier feedback, counterfactual utility, survival horizon bounds. This paper argues the signal itself is the problem.

**What this axis adds**: environment-mediated selection as a mechanism where differential survival as world-altering events replaces any reward proxy. The agent-side process is **negative-space learning (NSL)**: improvement through persistence + pruning under consolidation pressure, not reward maximization.

**Why reward hacking is evolutionarily unstable here**: Goodhart's Law operates when there is a measurable proxy separate from the true objective. Environment-mediated selection defines no proxy — only survival. There is nothing to hack.

**Meta-learning without explicit instruction**: meta-learning strategies emerge under environment-mediated selection without being explicitly taught — a structural consequence of sustained selection pressure rather than a designed objective.

**Positioning against prior ten axes**:
- Axes 1–10 all define some optimization signal (reward, GRPO objective, verifier score, curriculum signal, counterfactual utility, survival horizon) and improve how well the agent optimizes it.
- This axis removes the signal. The improvement mechanism is not "better optimization" but "survival under selection."
- Orthogonal to all ten prior axes — not a competing method but a different regime entirely.

One source only, abstract only — treat all claims as preliminary. See [[negative-space-learning]] for the agent-side process and [[environment-mediated-selection]] for the selection mechanism.

## Twelfth axis: MDLMs as Steerable Text-Based World Models (2026-10-09)

This axis diverges from all eleven prior axes in what it targets: not the reward signal, training distribution, sampling strategy, memory policy, retrieval approach, or reward-free selection mechanism — but the **architecture of the world model** used as the training environment.

**The core argument**: autoregressive LMs, when used as world models, suffer from left-to-right generation bias that prevents conditioning on globally interdependent state anchors. Text-based RL environments require conditioning on: tool schemas, prior turns, domain rules, and expected outcomes — all of which are globally interdependent. An AR model generating state tokens from left to right commits to early tokens before processing later anchors, introducing structural incoherence in the simulated trajectory. MDLMs use bidirectional anchor-aware denoising, resolving all five components simultaneously.

**Formalization**: the paper formalizes text-based world modeling as a steerable transition-dynamics problem with five decomposed components — initial state, task context, tool schemas, domain rules, and steering directives. "Steerable" means the steering directives can be varied at test time to generate diverse rollouts on demand.

**Key results** (abstract only; treat as preliminary):
- MDLMs outperform AR LMs over 4× their parameter size on coherence, groundedness, and rollout diversity at comparable inference latency
- GRPO training with deterministic state checks enables zero-shot transfer: up to 47% absolute gains on three OOD environments (ScienceWorld, ALFWorld, AppWorld) across 1.2B–7B backbones (LFM2.5, Qwen3, Mistral) — no environment-specific fine-tuning
- Dataset: 239,403 grounded state-action trajectories, 9 environments, 12 frontier model families

**Positioning against prior eleven axes**:
- Axes 1–11 all take the world-model architecture as fixed (typically AR) and optimize the policy, reward signal, curriculum, sampling, retrieval, or selection mechanism.
- This axis asks: what if the architecture of the world model itself is the bottleneck? And shows: for text-based environments with globally interdependent state anchors, yes — AR architecture is structurally limited, MDLMs close the gap.

**Implication for this cluster**: the "world model quality" variable was previously unexamined. If AR world models systematically underestimate rollout diversity, every prior axis that uses AR world models as training environments may be working in a regime of artificially constrained diversity. This axis adds an architectural upstream gate to all prior training-regime work.

Abstract only — one source. See [[masked-diffusion-language-models]] for the model class and [[text-based-world-modeling]] for the paradigm.

## Fourteenth axis: R²Flow — Flow-Based Recursive Skill Evolution (2026-10-19)

This axis diverges from all thirteen prior axes in training paradigm: it uses flow matching rather than RL (GRPO, PPO, curriculum RL, or reward-free selection). Flow training samples procedures in proportion to reward — a different objective structure that changes the credit-assignment problem.

**Three specific failure modes in flow-based agent training** (not previously cataloged in this cluster):
1. Strategy collapse over tree-structured histories — when execution branches, flow credit diffuses without pooling. Fix: shared-state orchestration graph that merges histories differing only in independent-step ordering.
2. Frequency-as-benefit bias — nonnegative flow credit makes frequently-used skills appear valuable regardless of marginal contribution. Fix: flow-share readout invariant to the backward policy.
3. Task-reward entanglement — library edit decisions rest on the same reward signal the policy optimizes, creating circular feedback. Fix: independent verifier evidence + residual-variance plateau trigger.

**The recursive loop**: committed edits reshape the graph the next policy learns on — the mechanism that makes skill evolution truly recursive rather than one-pass.

**Results**: R²Flow outperforms heuristic orchestration, RL baselines, and skill-evolution baselines across QA, math reasoning, interactive decision-making, and code generation. Transfers across executors. Abstract only — preliminary.

**Positioning against prior axes**:
- Axes 1–13 are all RL-based (GRPO, curriculum RL, reward-free selection) or address complementary aspects (world model architecture, action space formalization, verifier-guided reward).
- This axis is the first in this cluster to use flow matching as the training objective — a different inductive bias (proportional sampling vs. expected-reward maximization) that surfaces different failure modes.

Abstract only — one source. See [[flow-based-agent-training]] for the concept hub and [[llm-agent-skill-revision]] for the full skill lifecycle table (updated to include R²Flow).

## Fifteenth axis: Metro-WM — Retrieval-Based Sub-Goal Grounding (2026-10-19)

This axis diverges from all fourteen prior axes in its core planning mechanism: it replaces latent sub-goal *generation* with sub-goal *retrieval* from observed experience, and operates entirely at inference time without training.

**The diagnosed failure**: every prior hierarchical JEPA-based approach trains a macro planner to predict latent sub-goals. Metro-WM shows empirically that this is structurally flawed — SOTA macro planners routinely emit physically unrealisable latent states that the micro planner cannot follow, regardless of training quality.

**The Metro-WM fix**: construct a graph whose vertices are frames from offline expert demonstrations or random trajectories. Frames from different episodes can be stitched into routes. Planning over the full graph finds an optimal path of real, observable states to the goal. If the micro planner drifts, the graph is re-queried from the current position — instant re-planning, no retraining required.

**Key results** (abstract only — treat as preliminary):
- 37.33pp improvement in long-horizon success over next-best hierarchical approach
- 10.9× faster inference
- 13–56× less offline compute; fewer tuned hyperparameters
- Outperforms an oracle with access to the query's own demonstration (graph stitching finds shorter paths)
- Maintains performance under extremely sparse dataset conditions

**Positioning against prior axes**:
- Axes 1–14 all involve training (RL, GRPO, curriculum, flow matching), inference-time evolution (CORAL), or formal theory.
- This axis involves no training and no evolutionary search. It is pure inference-time retrieval-based planning. The world model is the dataset of observed frames itself, not a learned approximation of dynamics.
- Orthogonal to axis 12 (MDLM world model architecture — improves the learned world model) and axis 8 (CORAL inference-time evolution — improves through knowledge reuse across agents). Metro-WM bypasses the learned world model for sub-goal selection entirely, using raw observed states.

**Implication for this cluster**: the unrealisability finding casts doubt on any hierarchical approach that generates latent sub-goals without a grounding constraint, regardless of training quality. The "quality of learned world model" variable that axes 8 and 12 optimize may be avoidable for sub-goal selection when a graph of observed states is available.

Abstract only — one source. See [[hierarchical-planning]] for the concept hub and [[world-models]] for the broader world model landscape.

## Nineteenth: GUI RL Survey — Taxonomy and Emerging Trends (2026-11-05)

This entry diverges from the prior eighteen axes (each a primary research paper on a specific RL technique) in format: it is the first **survey-level** addition to this cluster. Its contribution is not a new training algorithm but a principled taxonomy and three cross-cutting trend observations specific to the GUI domain.

**Why GUI is a distinct RL training domain** (survey's core argument): SFT-pretrained models face three structural gaps in GUI automation that no amount of pretraining data resolves:

1. **Long-horizon credit assignment** — a GUI workflow that spans 50 interactions before producing a success signal cannot be reliably learned from supervised imitation alone; the credit signal is too sparse for SFT.
2. **Distribution shifts** — real GUI environments drift as applications update, layouts change, and user-specific configurations vary; a frozen SFT model cannot adapt.
3. **Safe exploration in irreversible environments** — a sent message, completed purchase, or deleted record cannot be undone; the standard RL exploration-exploitation tradeoff requires a safety constraint layer specific to GUI irreversibility (see [[mobile-gui-agent-safety]] for SeerGuard's pre-execution approach).

**Taxonomy** (Offline RL / Online RL / Hybrid Strategies): Standard RL taxonomy applied to GUI agents specifically. Offline learns from logged interaction data without environment access; Online trains through live GUI interaction; Hybrid combines both. The survey organizes prior art into these three classes.

**Three emerging trends**:

1. **Composite multi-tier reward architectures**: Reliability demands fine-grained process rewards (was each intermediate GUI state correct?); scalability demands coarse outcome rewards (did the task succeed?). Neither alone is sufficient. The emerging solution is layered reward structures — see [[reward-model-variants]] for the broader reward architecture cluster.

2. **World-model-based training for GUI**: GUI I/O latency — waiting for screen redraw after every action — is a bottleneck that makes online RL against real GUI interfaces prohibitively expensive at training scale. World models allow training against simulated GUI transitions, "yielding substantial performance gains" (abstract). See [[world-models]] — this is the fifth variant in the JARVIS cluster (GUI-latency-driven, distinct from accuracy-driven JEPA/text/code variants).

3. **Spontaneous System-2 deliberation**: Explicit reasoning supervision is not required when reward signals are sufficiently rich — structured deliberate reasoning emerges from RL training. Consistent with the CORAL axis (inference-time evolution from rich environment interaction) and NSL axis (meta-learning without explicit instruction under selection pressure).

**Roadmap targets**: process rewards, continual RL, cognitive architectures, safe deployment.

**Implications for JARVIS and Auctus**: JARVIS's playwright MCP and computer-use agents operate in GUI environments — the three structural gaps (credit assignment, distribution shift, irreversibility) define the capability ceiling for those agents under a pure SFT/prompting approach. For Auctus GUI automation proposals: when a client's workflow is long-horizon, involves irreversible actions, or requires adaptation to a customized UI, RL-trained agents are structurally required, not optional.

Abstract only — survey; treat all trend claims as preliminary pending individual primary-source verification. One source: (2026-11-05-reinforcement-learning-in-gui-agents-a-survey-toward-digital).

## Twenty-first axis: NCCBs + NCTS — Causal Hierarchical Bandit RL (2026-11-16)

This axis diverges from the prior twenty axes in problem class: it is the first in this cluster to formalize multi-timescale causal coupling between decision levels. All twenty prior axes address RL training for single-timescale agents (even when multi-step); none treat the causal coupling between strategic and tactical decision timescales as the core modeling object.

**The problem**: critical sequential decisions are rarely single-timescale. A strategic decision causally shapes the context in which every tactical choice is made. Standard bandit and RL theory treats timescales independently and does not capture this causal coupling.

**NCCBs (Nested Contextual Causal Bandits)**: a hierarchical SCM where each level's action sets the next level's context distribution. This is the problem class that formalizes multi-timescale causal coupling. Standard bandit theory is a special case (flat hierarchy, one timescale).

**NCTS (Nested Causal Thompson Sampling)**: draws one mechanism-factorised belief per episode and acts recursively under it. The factorised belief captures the causal mechanism structure rather than a joint distribution over outcomes — the key departure from joint regression baselines.

**Main theoretical result**: a causal PAC-Bayesian excess-risk bound certifying any candidate deployment policy from historic data alone, off-policy and anytime. This directly answers the deployment question: "can we trust this agent here, and at what risk?"

**Progressive certified handover**: each timescale independently flips from a legacy controller to NCTS once the gains are certifiable. No global deployment decision required — each layer of the hierarchy can be certified and flipped independently of the others.

**Key empirical results** (abstract only — treat as preliminary):
- Factorised SCM-mechanism posterior transfers significantly better zero-shot under exogenous distribution shifts than matched RFF-GP joint regression on the same function class
- Recursive meta-to-inner commit significantly dominates joint-commit in distribution
- Certificate contracts as offline data accumulates — anytime certification improves monotonically with data

**Positioning against prior twenty axes**:
- Axes 1–20 address: training environment design, reward signal quality, batch sampling, retrieval policy, cross-modal generality, formal degradation, inference-time evolution, verifier-guided reward, skill repertoire management, reward-free selection, world model architecture, action space formalization, flow-based training, sub-goal grounding, gradient estimator correctness, budget-adaptive RL, task-class specialization, GUI domain survey, probabilistic reasoning decomposition.
- This axis addresses: **multi-timescale causal coupling as the problem class** — formalizing the structural relationship between strategic and tactical decision layers, then certifying deployment policies from historic data alone. Orthogonal to all prior axes.

**Implication for JARVIS and Auctus**: JARVIS orchestrates hierarchical agent loops where strategic loop decisions causally shape execution context for downstream agents — the NCCB structure is a formal model of this coupling. Progressive certified handover is the deployment pattern for JARVIS loop components: each timescale can be certified from JARVIS run logs before committing to a new loop component, without requiring a live deployment gate.

Abstract only — one source. See [[nested-causal-bandits]] for the problem class and [[pac-bayes-policy-certification]] for the certification method.

## Related

- [[jarvis]] — runs Claude-based research agents; Claude-4.5 Sonnet is a comparison baseline in the LiteResearcher paper
- [[auctus-systems-and-ops]] — deployed research agents in this capability space
- [[dual-role-agent-bootstrapping]] — concept stub for the Role-Agent mechanism
- [[llm-agent-skill-revision]] — sibling technique (per-skill revision from execution traces)
- [[adversarial-curriculum-design]] — concept hub for ACEvo's co-evolution paradigm; generator G + solver S co-evolve; evaluation distribution is itself a dynamic, adversarially calibrated artifact
- [[search-depth-curriculum]] — concept stub for CuSearch's SDGA sampling paradigm; CuSearch is the founding source
- [[retrieval-trap]] — failure mode introduced by the fifth axis (semantic similarity ≠ feasibility under hard constraints); RL retrieval policy is the fix
- [[audio-chapterization]] — concept stub for the AudioChaps sixth axis; founding source this paper
- [[large-audio-language-models]] — concept stub for the LALM model class; founding source this paper
- [[anchored-supervised-fine-tuning]] — non-RL contrast paradigm; ASFT achieves BFCL Core SOTA (0.785) with 626 verified synthetic trajectories and KL anchor — no RL infrastructure required; founding model [[palmyra-x6]]; see [[writer]]
- [[invariant-core]] — the reusable-structure object the seventh axis formalizes; survival bound is the degradation criterion
- [[continual-rl-multi-agent]] — the problem framing: stationary Markov game → focal-agent continual RL problem
- [[autonomous-multi-agent-evolution]] — concept hub for the CORAL eighth axis; founding source arXiv:2604.01658
- [[open-ended-discovery]] — problem class for the CORAL eighth axis; best-known score as target; knowledge accumulation as structural requirement
- [[library-drift-governance]] — governance-side failure mode that the invariant-core expiry bound explains from first principles
- [[autonomous-skill-mastery]] — concept hub for the tenth axis (SkillMaster); founding source arXiv:2605.08693
- [[frozen-llm-skill-routing]] — skill selection at inference time; pairs with SkillMaster (create/refine) as complementary lifecycle layers
- [[negative-space-learning]] — concept hub for the 11th axis; improvement through pruning under consolidation pressure, not reward maximization; founding source arXiv:2601.12310
- [[environment-mediated-selection]] — concept hub for the 11th axis; world-side selection mechanism; no proxy → reward hacking evolutionarily unstable; founding source arXiv:2601.12310
- [[masked-diffusion-language-models]] — the model class for the 12th axis; bidirectional anchor-aware denoising as world model architecture; founding source arXiv:2607.16204
- [[text-based-world-modeling]] — the paradigm formalized by the 12th axis; steerable transition-dynamics decomposition (initial state / task context / tool schemas / domain rules / steering directives); founding source arXiv:2607.16204
- [[contractrl]] — concept stub for the 13th axis; contract-constrained patch repair; founding source arXiv:2610.00328
- [[paired-output-contract-evaluation]] — sibling concept; PECA is the evaluation-time analog of ContractRL's training-time contract check
- [[flow-based-agent-training]] — concept hub for the 14th axis; R²Flow; flow matching for recursive agent skill evolution; three flow-specific failure modes cataloged
- [[hierarchical-planning]] — concept hub for the 15th axis; Metro-WM; retrieval-based sub-goal grounding via graph-of-frames JEPA world models; founding source arXiv:2609.31868
- [[world-models]] — broader landscape of world model architectures used in this cluster; JEPA visual / text-based (axis 12) / code-based variants
- [[counterfactual-coupling]] — concept hub for the 16th axis; OSCC; certified observation-safe coupling for gradient-noise control in imperfect-information environments; founding source arXiv:2609.33543
- [[nested-causal-bandits]] — concept hub for the 21st axis; hierarchical SCM where each level's action sets the next level's context distribution; founding source arXiv:2605.29788
- [[pac-bayes-policy-certification]] — concept hub for the 21st axis; causal PAC-Bayesian excess-risk bound for certifying deployment policies from historic data alone, off-policy and anytime; progressive certified handover; founding source arXiv:2605.29788
