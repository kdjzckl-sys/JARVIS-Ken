---
title: Reward Model Variants (ORM / PRM taxonomy)
type: concept
created: 2026-07-15
last_updated: 2026-11-05
sources: [2026-07-15-rethinking-reward-models-for-multi-domain-test-time-scaling, 2026-09-16-micro-mixture-modeling-and-context-aware-routing-for-persona, 2026-11-05-kv-prm-efficient-process-reward-modeling-via-kv-cache-transf]
tags: [reward-models, test-time-scaling, llm-verification, rlhf, prm, orm, personalization, kv-cache]
status: stub
---

# Reward Model Variants (ORM / PRM taxonomy)

Taxonomy of external verifiers used during test-time scaling (inference-time compute via best-of-N sampling, MCTS, etc.) to distinguish correct LLM reasoning from flawed logic.

## The 2×2 grid

|  | **Discriminative** (classifier head) | **Generative** (LLM-as-judge) |
|---|---|---|
| **ORM** (outcome — scores final answer only) | dORM | gORM |
| **PRM** (process — scores intermediate steps) | dPRM | gPRM |

## Cross-domain performance ordering (founding source)

From arXiv:2510.00492v3 (14 diverse domains):

**gORM > dORM ≈ dPRM > gPRM**

- **gORM is the most robust** — significant and consistent gains across every tested domain. This is the recommended architecture for multi-domain deployment.
- **dORM ≈ dPRM** — the added complexity of process-level labeling in the discriminative setting provides no measurable benefit.
- **gPRM is not competitive** — failure mechanism: stepwise scoring inherits label noise from LLM-based automatic labeling, leading to difficulties evaluating long reasoning trajectories (including self-correcting reasoning). Theoretical analysis + empirical result: **stepwise aggregation compounds errors as reasoning length increases**.

## Design implication

Fine-grained supervision (PRM) is not always better — the assumption fails outside math-adjacent settings. When building a verification layer for an LLM pipeline that must generalize across domains, generative outcome verification (gORM) is the principled default.

## Second axis: distributional assumption (added 2026-09-16)

The ORM/PRM taxonomy covers **architecture type** (how verification is applied). A second axis — **distributional assumption** — is orthogonal:

- **Global reward (BT model)**: assumes one reward function shared by all users. Standard RLHF default. Provably has irreducible error under preference mixture distributions (arXiv:2505.24846 — see [[personalized-preference-learning]]).
- **Mixture reward (MiCRo)**: learns a mixture of reward functions; context-aware routing selects mixture weights per query. Works from binary preference data without fine-grained annotations.

Auctus design implication: choosing gORM (architecture axis) does not resolve the distributional assumption problem. A single gORM trained on aggregated RLHF data still inherits BT-model failure under heterogeneous user preferences.

## Third axis: KV-cache efficiency (added 2026-11-05)

The first two axes cover **architecture type** (ORM/PRM) and **distributional assumption** (global BT vs. mixture MiCRo). A third axis — **implementation efficiency** — is orthogonal to both:

- **Text-based PRMs** (the default): re-encode the entire trajectory text from scratch each scoring step. Cost grows O(L²) with sequence length L — severe bottleneck in long multi-agent rollouts.
- **KV-cache-transfer PRM (KV-PRM)**: reads the KV cache produced naturally during generation; processes a single "verify token" against the pre-existing cache. Cost: O(L). Formally proved that the KV cache has strictly greater information capacity than text — this is an efficiency gain with no accuracy tradeoff.

Empirical results (arXiv:2607.09153): up to 5,000× FLOP reduction, 37× latency, 34× memory footprint vs. text-based PRMs, while matching or outperforming on MATH/GSM8K/AIME across Beam Search, MCTS, and Weighted Voting.

**What does not change**: the first-axis accuracy ordering (gORM > dORM ≈ dPRM > gPRM from the founding source) is about ACCURACY under text-encoding. KV-PRM's efficiency claims are orthogonal — they address implementation cost, not the gPRM accuracy failure from stepwise label noise. The gPRM failure mode remains valid; KV-PRM makes PRM inference cheaper, not more accurate than ORM.

Auctus design implication: the O(L²) bottleneck is a hard cost ceiling for text-based PRMs in production contexts with long trajectories. KV-PRM removes this ceiling for any build where the PRM and generator share the same backbone.

## Connections

- [[jarvis]] — any JARVIS quality-gate on subagent output generalizing across domains should prefer gORM over gPRM; stepwise aggregation failure is the specific risk to avoid
- [[auctus-systems-and-ops]] — Auctus multi-domain LLM deliverables with LLM-as-judge verification layers should use outcome-level rather than process-level generative scoring; personalized multi-segment builds also require mixture-model architecture (see [[personalized-preference-learning]])
- [[llm-reward-hacking]] — adjacent: reward hacking is the training-time failure mode of reward models (DPO conservatism paradox); reward-model-variants is the inference-time failure mode (architecture choice under test-time scaling)
- [[reward-learning-irl]] — upstream: how to learn a robust reward function; this concept addresses which architecture to use at inference time once a reward model exists
- [[personalized-preference-learning]] — second source (arXiv:2505.24846); adds the distributional-assumption axis to this page
