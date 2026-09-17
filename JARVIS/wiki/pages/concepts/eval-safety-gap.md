---
title: EvalSafetyGap Framework
type: concept
created: 2026-08-04
last_updated: 2026-09-15
sources: [2026-08-04-evalsafetygap-a-hybrid-survey-and-conceptual-framework-for-l, 2026-08-07-what-current-ai-benchmarks-leave-unmeasured-modality-search, 2026-08-19-every-picture-tells-a-dangerous-story-memory-augmented-multi, 2026-08-24-no-pun-intended-plausible-unknown-names-for-person-centred-l, 2026-08-25-activation-steering-for-aligned-open-ended-generation-withou, 2026-08-27-fraudbench-protocol-sensitive-benchmarking-of-adversarial-ro, 2026-08-27-the-rat-a-unified-bayesian-model-for-rag-evaluation, 2026-08-27-when-do-supervised-uq-ensembles-improve-llm-hallucination-de, 2026-08-28-beyond-f1-evaluating-coverage-and-failure-recovery-in-ai-mod, 2026-08-29-from-accuracy-to-auditability-a-survey-of-determinism-in-fin, 2026-08-29-provenanceguard-source-aware-factuality-verification-for-mcp, 2026-08-29-rcmn-understanding-misleadingness-in-influential-public-disc, 2026-08-29-rethinking-the-evaluation-of-harness-evolution-for-agents, 2026-09-01-dynamicmcpbench-a-trace-grounded-effect-scored-benchmark-for, 2026-09-01-can-agentic-trading-systems-pay-for-their-own-intelligence, 2026-09-01-instruction-tuned-language-models-cannot-sample-from-distrib, 2026-09-01-messier-a-high-resolution-corpus-for-cross-benchmark-agent-e, 2026-09-02-retrieved-but-not-ranked-surface-form-bias-in-structural-ret, 2026-09-07-tier-threat-implicitness-benchmark-for-evaluating-llm-safety, 2026-09-15-before-you-poll-with-llms-a-deliberative-diagnostic-framewor, 2026-09-15-k-bench-a-clinically-calibrated-benchmark-for-evaluating-lar, 2026-09-15-mcpagentbench-a-real-world-task-benchmark-for-evaluating-llm, 2026-09-15-vulnerability-localization-benchmark-measuring-agentic-secur, 2026-09-17-beyond-outcomes-dual-view-relational-learning-for-efficient]
tags: [ai-evaluation, alignment, benchmarking, safety, goodhart, proxy-target-divergence]
status: stub
last_updated: 2026-09-17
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
- [[bayesian-rag-evaluation]] — RAG-domain proxy-target divergence: task-success is the marginal proxy for policy adherence, but retrieval-success annotations are the more informative estimator; annotation-allocation asymmetry has an information-theoretic explanation; founding source arXiv:2608.24753 (paper #102 in JARVIS cluster)
- [[2026-08-27-the-rat-a-unified-bayesian-model-for-rag-evaluation]] — seventh source; RAT framework (arXiv:2608.24753v1); Bayesian conditional decomposition of RAG evaluation reveals behavioral differences hidden by marginal task-success metrics; annotation-allocation finding as proxy-target divergence in RAG; paper #102 in JARVIS multi-agent cluster
- [[multimodal-jailbreaking]] — MemJack: 71.48% ASR against Qwen3-VL-Plus on full unmodified COCO val2017 via benign natural images; new instance of proxy-target divergence — VLM safety alignment is a poor proxy for robustness to natural-image-based attacks; the natural-image attack channel is orthogonal to adversarial-perturbation strategies tested by prior safety benchmarks; paper #88 in JARVIS cluster
- [[2026-08-19-every-picture-tells-a-dangerous-story-memory-augmented-multi]] — founding source for the multimodal proxy-target divergence instance; arXiv:2604.12616v2; MemJack; paper #88 in JARVIS cluster
- [[person-name-evaluation-confounds]] — evidential-status conflation (memorization vs retrieval vs name prior vs wrong-person attribution) as a specific proxy-target divergence instance in person-name LLM evaluation; D35 in [[agentic-evaluation]]; PUN protocol; paper #94 in JARVIS cluster
- [[2026-08-24-no-pun-intended-plausible-unknown-names-for-person-centred-l]] — fourth source; arXiv:2608.21206v1; PUN (Plausible Unknown Names); paper #94 in JARVIS cluster
- [[activation-steering]] — alignment brittleness has linear activation-space structure; StTP/StMP recover alignment at runtime by projecting misaligned tokens across a logistic regression decision boundary — this is the tractable recovery path the framework predicts should exist but previously lacked a runtime implementation; strengthens the behavioral robustness layer (layer 2) with a model-internal mechanism; OOD generalization (MASK + AuditBench + Among Us + emergent-misalignment restoration) confirms the structural claim is not distribution-specific
- [[2026-08-25-activation-steering-for-aligned-open-ended-generation-withou]] — fifth source; arXiv:2604.08169v3; OOD generalization of honesty direction (MASK + AuditBench + Among Us deception suppression + emergent-misalignment restoration); alignment brittleness is linear in activation space (tractable at runtime); paper #95 in JARVIS cluster
- [[2026-08-27-fraudbench-protocol-sensitive-benchmarking-of-adversarial-ro]] — sixth source; arXiv:2608.24551v1; FraudBench; financial tabular domain instance: evaluation protocol is the proxy, true adversarial robustness is the target; post-hoc filtering vs. constraint-integrated attack generation produces ~765× difference in feasible adversarial examples under the same perturbation budget; D39 in [[agentic-evaluation]]; paper #101 in JARVIS cluster
- [[hallucination-detection-uq]] — output-layer detection complement to the EvalSafetyGap framework: supervised UQ ensembles detect the proxy-target failure (hallucination) directly at the LLM output layer without retrieval; 100-label threshold enables practical deployment; D41 in [[agentic-evaluation]]
- [[2026-08-27-when-do-supervised-uq-ensembles-improve-llm-hallucination-de]] — eighth source; arXiv:2608.24492v1; supervised UQ ensemble outperforms best individual scorer in 30 of 32 settings; 100-label domain-specific threshold for practical gates; sampling-based black-box nearly as effective as full ensemble; paper #103 in JARVIS cluster
- [[ml-model-security-scanning]] — supply-chain security instance: F1 conditional on coverage is the proxy; unconditional detection rate (coverage × conditional recall) is the true target; ModelScan "100% F1 at 49.6% coverage" is the sharpest single-number example of the proxy-target gap in this wiki; founding source arXiv:2608.27424
- [[2026-08-28-beyond-f1-evaluating-coverage-and-failure-recovery-in-ai-mod]] — ninth source; arXiv:2608.27424v1; ModelScan vs ModelAudit vs Fickling on 170-artifact corpus; coverage and conditional accuracy are orthogonal; unconditional detection is the true target; paper #107 in JARVIS multi-agent cluster
- [[financial-ai-auditability]] — financial domain instance: post-hoc explanations (SHAP/LIME) are the proxy; model decision logic is the target; mechanical nondeterminism causes explanation rank instability without adversarial pressure — proxy-target divergence with no optimization pressure required; arXiv:2605.23955 (paper #110, D45)
- [[2026-08-29-from-accuracy-to-auditability-a-survey-of-determinism-in-fin]] — tenth source; arXiv:2605.23955v4; financial AI auditability survey; explanation rank instability (tabular), GNN prediction flip rates (fraud detection), and LLM trajectory drift (AML) as three proxy-target divergence instances in regulated financial AI; paper #110 in JARVIS multi-agent cluster
- [[cross-source-conflation]] — MCP-domain proxy-target divergence instance: pooled-evidence factuality (proxy) passes answers that provenance-accurate attribution (target) blocks; the divergence grows with source count and semantic proximity between sources; D47 in [[agentic-evaluation]]; paper #112 in JARVIS cluster
- [[2026-08-29-provenanceguard-source-aware-factuality-verification-for-mcp]] — eleventh source; arXiv:2606.18037v3; ProvenanceGuard; MCP-grounded factuality verification; block F1 0.802 on held-out medical traces; 50-probe clinical conflation detection (zero retained wrong attribution); source attribution is an independent evaluation axis; paper #112 in JARVIS multi-agent cluster
- [[reader-centric-misleadingness]] — RCMN framework; misleadingness in influential public discourse operationalised across five dimensions; fabrication is only one of at least five mechanisms (unsupported inference, exaggeration, omission, framing/emotional arousal, communicative intent); fabrication-detection benchmarks are a narrow proxy for the true misleadingness target — concrete instance of proxy-target divergence; D48 in [[agentic-evaluation]]
- [[2026-08-29-rcmn-understanding-misleadingness-in-influential-public-disc]] — twelfth source; arXiv:2608.27358v1; RCMN; five-dimension framework + evidence-grounded dataset of influential public discourse; evaluated across five generative foundation models; reader-level interpretation recoverable from lightweight representations; mechanism identification requires richer grounding; paper #113 in JARVIS multi-agent cluster
- [[mcp-agent-evaluation]] — MCP-domain proxy-target divergence instance: final-answer scoring and fixed-tool-list scoring are the proxy; real-world effect reproduction (did the intended server-state change occur?) is the true target. The divergence is severe because live stateful MCP servers mean the same final answer can result from different or incorrect state changes. 31% of tasks are solved by no current model, confirming this is a capability gap — not a measurement artifact. D50 in [[agentic-evaluation]]; paper #115 in JARVIS cluster.
- [[2026-09-01-dynamicmcpbench-a-trace-grounded-effect-scored-benchmark-for]] — fourteenth source; arXiv:2607.20531v2; DynamicMCPBench; effect-checkpoint scoring for live MCP server tasks; 24 models / 121 servers / 750 tasks; tool-chain-length collapse (39%→13%); paper #115 in JARVIS cluster
- [[intelligence-to-profit-conversion]] — financial-domain viability instance: capability-centric benchmark scores are the proxy; intelligence-to-profit conversion under real inference costs is the true target; an agent can top every capability benchmark and be economically unviable as a trading system; D51 in [[agentic-evaluation]]; paper #116 in JARVIS cluster
- [[2026-09-01-can-agentic-trading-systems-pay-for-their-own-intelligence]] — fifteenth source; arXiv:2607.10286v2; TradeLens; two orthogonal failure axes (asset selection in DeepSeek-V3.2; negative timing in GLM-4.7); capability-centric evaluation = proxy, economic viability = target; D51 in [[agentic-evaluation]]
- [[knows-does-split]] — distribution-sampling collapse as a proxy-target divergence instance; post-training destroys sampling ability while preserving description ability; persona-level LLM call = proxy for distribution sample; any aggregation of persona calls assumes independence that doesn't exist; D52 in [[agentic-evaluation]]
- [[2026-09-01-instruction-tuned-language-models-cannot-sample-from-distrib]] — sixteenth source; arXiv:2607.25292v2; KNOWS/DOES split; >50% same-answer rate on public-opinion benchmark; instruction-tuned worse than base at sampling; mechanism is post-training probability collapse independent of optimization pressure; paper #117 in JARVIS cluster
- [[messier-corpus]] — evaluation-design proxy-target divergence: strict all-pass scoring in multi-verifier tasks (proxy) vs. partial-pass capability under counterfactual rescoring (target); ranking reversals empirically confirmed across 30 benchmarks; D53 in [[agentic-evaluation]]
- [[2026-09-01-messier-a-high-resolution-corpus-for-cross-benchmark-agent-e]] — seventeenth source; arXiv:2607.25891v2; MESSIER; counterfactual rescoring shows strict all-pass scoring alters agent rankings; enterprise workflows most challenging frontier tier; capability scores ρ = 0.84 vs Epoch ECI; paper #118 in JARVIS cluster
- [[threat-implicitness-safety-evaluation]] — LLM safety domain instance: binary ASR (proxy) vs. six-label behavior distribution across four threat-implicitness levels (target); two models with identical aggregate ASR can have structurally different safety profiles; D58 in [[agentic-evaluation]]; founding source arXiv:2609.05117 (paper #129 in JARVIS cluster)
- [[2026-09-07-tier-threat-implicitness-benchmark-for-evaluating-llm-safety]] — nineteenth source; arXiv:2609.05117v1; TIER; four risk domains; four threat levels; six-label behavior scale; two independent LLM judges; six open-weight LLMs; safety behavior evolves gradually (not binary flip); contextual prompts yield most diverse behaviors; jailbreaks reveal largest robustness gaps; paper #129 in JARVIS cluster
- [[llm-mental-health-safety]] — clinical-domain proxy-target divergence: reasoning capability benchmark score (proxy) vs. clinician-calibrated combined-risk score across 200 multi-turn mental health vignettes (target); "elevated reasoning produced no average improvement" — the proxy assumption that powers most model selection for high-stakes clinical deployment is empirically false in this domain; D61 in [[agentic-evaluation]]; founding source K-Bench arXiv:2609.15855 (paper #134 in JARVIS cluster)
- [[2026-09-15-k-bench-a-clinically-calibrated-benchmark-for-evaluating-lar]] — twenty-first source; arXiv:2609.15855v1; K-Bench; 125 configurations, 33 base models, 14 providers; 200 multi-turn vignettes; frozen GPT-4o judge 94.2% clinician-consensus agreement; elevated reasoning = no average improvement; paper #134 in JARVIS cluster; D61 in [[agentic-evaluation]]
- [[mcp-agent-evaluation]] — MCP-domain proxy-target divergence second instance: difficulty-unaware flat-tool-list evaluation (proxy) vs. difficulty-calibrated distractor-tested tool-discrimination evaluation (target); a model appearing to pass under a flat task set can fail when distractors operationalize difficulty; D62 in [[agentic-evaluation]]; paper #135 in JARVIS cluster
- [[2026-09-15-mcpagentbench-a-real-world-task-benchmark-for-evaluating-llm]] — twenty-second source; arXiv:2512.24565v4; MCPAgentBench; simulated MCP tools; distractor candidate lists; task completion rates + execution efficiency; SoTA LLM experiments show significant differences on complex multi-step tool invocations; paper #135 in JARVIS cluster; D62 in [[agentic-evaluation]]
- [[vulnerability-localization]] — twenty-third instance; file-localization accuracy (proxy) vs. post-remediation verification behavior (target); VLoc Bench shows that systems which locate vulnerable files effectively can still report unsupported locations on patched repositories — the two axes diverge empirically; D64 in [[agentic-evaluation]]; founding source arXiv:2609.15939 (paper #137 in JARVIS cluster)
- [[2026-09-15-vulnerability-localization-benchmark-measuring-agentic-secur]] — twenty-third source; arXiv:2609.15939; VLoc Bench; 500 vulnerabilities, 290 repos, 6 ecosystems, 147 CWEs; 27 LLMs + 4 static-analysis tools; 0.229 File F1 best system; 38.4% tasks with zero correct localization; stronger localization ≠ reliable post-remediation verification; paper #137 in JARVIS cluster; D64 in [[agentic-evaluation]]
- [[2026-09-17-beyond-outcomes-dual-view-relational-learning-for-efficient]] — twenty-fourth source; arXiv:2609.18909v1; DualViewEval; benchmark compression domain; outcome-only final-score compression (proxy) vs. outcome+process dual-view compression (target); 24×–40× compression on APEX-Agents and BFCL with 20 tasks; MAE reduction 14.5%–28.2%; Kendall's τ +7.2% on SWE-bench Verified; paper #141 in JARVIS cluster; D65 in [[agentic-evaluation]]
