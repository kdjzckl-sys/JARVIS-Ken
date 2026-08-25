---
title: EvalSafetyGap Framework
type: concept
created: 2026-08-04
last_updated: 2026-08-25
sources: [2026-08-04-evalsafetygap-a-hybrid-survey-and-conceptual-framework-for-l, 2026-08-07-what-current-ai-benchmarks-leave-unmeasured-modality-search, 2026-08-19-every-picture-tells-a-dangerous-story-memory-augmented-multi, 2026-08-24-no-pun-intended-plausible-unknown-names-for-person-centred-l, 2026-08-25-activation-steering-for-aligned-open-ended-generation-withou]
tags: [ai-evaluation, alignment, benchmarking, safety, goodhart, proxy-target-divergence]
status: stub
---

# EvalSafetyGap Framework

Conceptual framework that unifies benchmark-validity failures and alignment failures as a single **proxy-target divergence problem under optimization pressure**. Founding source: arXiv:2606.30219v5 (paper #56 in the JARVIS multi-agent cluster), synthesizing 373 primary studies (2018–2026) across eight evidence streams.

## Core claim

Benchmark scores, reward signals, and safety metrics improve while the capabilities and alignment properties they are meant to measure remain uncertain — not as an edge case but as a structural consequence of optimizing against measurable proxies rather than the true target. This is Goodhart's Law at the system level: any proxy that is optimized against becomes a poor measure of the original goal.

## Formal tools

**Goodhart Instability Decomposition**: Decomposes the gap between a proxy metric and the true target property as a function of optimization pressure. Formalizes why the gap is small at low optimization effort and grows as pressure increases. Provides theoretical machinery for the empirical observations in [[llm-reward-hacking]] (DPO conservatism paradox, AUGC) and [[benchmark-contamination]] (memorized benchmark performance vs. real capability).

**Alignment Trilemma**: Structural tension among three simultaneous goals — improving capability, improving safety-metric scores, and maintaining alignment with the true target. The trilemma formalizes why optimizing for capability and safety scores simultaneously can degrade actual alignment: both pressures push the proxy further from the target.

## Three-layer evidence framework

The framework's applied output: capability, behavioral robustness, and governance disclosure must be reported as **three separate evidence layers**, not collapsed into a single safety score. A ten-model public-evidence audit illustrates why collapse loses information:

1. **Capability layer**: what the model can do on held-out tasks under minimal optimization pressure
2. **Behavioral robustness layer**: how performance changes under adversarial, out-of-distribution, and multi-attempt conditions
3. **Governance disclosure layer**: version, training data, evaluation protocol transparency

Collapsing these into one score conflates distinct failure modes and obscures which layer is responsible when a safety claim turns out to be wrong.

## Eight evidence streams (survey taxonomy)

1. Benchmark validity
2. Contamination — see [[benchmark-contamination]]
3. Dynamic evaluation
4. LLM-as-a-judge protocols
5. Adversarial safety testing
6. Reward and proxy optimization
7. Mechanistic interpretability
8. AI governance — see [[ai-governance-legitimacy]]

## Research agenda from the paper

Dynamic and contamination-resistant benchmarks, pre-specified multi-attempt threat models, version-locked evaluation, transparent source reporting, validated mechanistic safety indicators.

## Connections

- [[jarvis]] — meta-framework above the JARVIS multi-agent cluster; proxy-target divergence applies to every JARVIS quality gate on subagent output
- [[auctus-systems-and-ops]] — three-layer reporting is a delivery design requirement for any Auctus LLM evaluation or safety scoring
- [[llm-reward-hacking]] — Goodhart Instability Decomposition is the formal upstream theory; extends reward-hacking from a training-time phenomenon to a system-level framing
- [[agentic-evaluation]] — EvalSafetyGap is the meta-framework above all 23 evaluation dimensions in [[agentic-evaluation]]
- [[benchmark-contamination]] — stream 2 of the eight-stream taxonomy; concept stub spun from the same ingest
- [[ai-governance-legitimacy]] — stream 8 maps onto governance legitimacy
- [[modality-conditioned-evaluation]] — behavioral robustness layer (layer 2 of the three-layer evidence framework) empirically instantiated: API-only single-run evaluation systematically diverges from deployed Chat UI + search behavior (arXiv:2608.06202, paper #69, D23)
- [[2026-08-07-what-current-ai-benchmarks-leave-unmeasured-modality-search]] — second source; empirical grounding for the behavioral robustness layer; access modality + search condition as required evaluation dimensions
- [[multimodal-jailbreaking]] — MemJack: 71.48% ASR against Qwen3-VL-Plus on full unmodified COCO val2017 via benign natural images; new instance of proxy-target divergence — VLM safety alignment is a poor proxy for robustness to natural-image-based attacks; the natural-image attack channel is orthogonal to adversarial-perturbation strategies tested by prior safety benchmarks; paper #88 in JARVIS cluster
- [[2026-08-19-every-picture-tells-a-dangerous-story-memory-augmented-multi]] — founding source for the multimodal proxy-target divergence instance; arXiv:2604.12616v2; MemJack; paper #88 in JARVIS cluster
- [[person-name-evaluation-confounds]] — evidential-status conflation (memorization vs retrieval vs name prior vs wrong-person attribution) as a specific proxy-target divergence instance in person-name LLM evaluation; D35 in [[agentic-evaluation]]; PUN protocol; paper #94 in JARVIS cluster
- [[2026-08-24-no-pun-intended-plausible-unknown-names-for-person-centred-l]] — fourth source; arXiv:2608.21206v1; PUN (Plausible Unknown Names); paper #94 in JARVIS cluster
- [[activation-steering]] — alignment brittleness has linear activation-space structure; StTP/StMP recover alignment at runtime by projecting misaligned tokens across a logistic regression decision boundary — this is the tractable recovery path the framework predicts should exist but previously lacked a runtime implementation; strengthens the behavioral robustness layer (layer 2) with a model-internal mechanism; OOD generalization (MASK + AuditBench + Among Us + emergent-misalignment restoration) confirms the structural claim is not distribution-specific
- [[2026-08-25-activation-steering-for-aligned-open-ended-generation-withou]] — fifth source; arXiv:2604.08169v3; OOD generalization of honesty direction (MASK + AuditBench + Among Us deception suppression + emergent-misalignment restoration); alignment brittleness is linear in activation space (tractable at runtime); paper #95 in JARVIS cluster
