---
title: Supervised Financial NLP
type: concept
created: 2026-07-15
last_updated: 2026-07-15
sources: [2026-07-15-measurement-risk-in-supervised-financial-nlp-rubric-and-metr, 2026-08-27-fraudbench-protocol-sensitive-benchmarking-of-adversarial-ro, 2026-08-27-when-do-supervised-uq-ensembles-improve-llm-hallucination-de, 2026-08-29-from-accuracy-to-auditability-a-survey-of-determinism-in-fin, 2026-09-02-from-confusion-to-clarity-confusion-aware-retrieval-and-know, 2026-09-10-how-small-can-you-go-lora-fine-tuning-270m-8b-models-for-mer]
tags: [financial-nlp, benchmarks, evaluation, llm, adversarial-robustness, determinism, reproducibility]
status: stub
last_updated: 2026-09-10
---

# Supervised Financial NLP

LLM evaluation on structured financial language tasks using human-labeled test sets. Covers earnings call transcripts, investor-relations Q&A, forward guidance, and regulatory disclosure language. As LLMs become credible readers of these text types, supervised benchmarks increasingly function as decision evidence for model selection and deployment in capital-markets workflows.

## Benchmark measurement risk

**Core problem (arXiv:2604.27374):** gold labels do not make benchmark evidence objective. The evaluation ruler — rubric wording, metric choice, aggregation policy — is itself a variable that materially affects model rankings and label assignments.

Three failure modes identified on JF-ICR (253-item Japanese financial implicit-commitment test, 4 frontier LLMs × 5 rubrics × 3 temperatures × 5 ordinal metrics):

1. **Rubric sensitivity**: inter-rubric label agreement 70.0%–83.4%; movement concentrated near the pragmatic commitment boundary (+1/0). The rubric variants confound semantics, examples, and verbosity — linguistic causality not established.
2. **Metric non-identifiability**: class-distribution skew makes some metrics uninformative. Within-one accuracy too easy (near-misses credited, majority class dominates); worst-class accuracy too noisy (rarest class has only two examples). Identifiable subset: exact accuracy, macro-F1, weighted κ.
3. **Rank instability**: full-metric rank aggregation disagrees on the closest model pair; restricting to the identifiable subset restores agreement across Bradley-Terry, Borda, and Ranked Pairs.

**Implication**: a model "winning" a supervised financial benchmark may be an artifact of metric choice, not capability. A metric-identifiability audit is required before any benchmark-based model-selection claim is defensible. Abstract only — treat as preliminary until full paper reviewed.

## Evaluation protocol sensitivity (arXiv:2608.24551)

Second axis on financial ML benchmark discipline. Where arXiv:2604.27374 established that **metric choice** is a measurement variable (rubric wording → 70–83% inter-rubric agreement; metric identifiability audit required before ranking claims), arXiv:2608.24551 (FraudBench) establishes **evaluation protocol** as an orthogonal second variable.

Three protocols compared on identical dataset–model–attack–defence configurations in financial fraud and credit-risk detection:

1. Unconstrained attacks (no domain constraints)
2. Post-hoc feasibility filtering (attacks run, infeasible examples filtered after)
3. Deployment-aware constraint-integrated attacks (domain constraints inside the attack generator, attacker mutability masking)

**Protocol gap**: On Lending Club Loan Data (white-box), same perturbation budget — post-hoc → 3.7 feasible-flipped examples; constraint-integrated → 2,832.3 feasible-flipped examples. ~765× difference. Same model, same dataset.

**IEEE-CIS result**: feasibility and attacker capability are separable axes; collapsing them conflates two distinct threat dimensions.

**Black-box finding**: protocol choice can reverse model-family robustness rankings.

**Design implication**: financial ML robustness evaluations must specify the evaluation protocol explicitly and report predictive degradation and attack feasibility jointly. Abstract only — treat as preliminary until full paper reviewed.

See [[2026-08-27-fraudbench-protocol-sensitive-benchmarking-of-adversarial-ro]] for the source page.

## Sample efficiency in supervised NLP evaluation

Third axis on supervised NLP evaluation discipline. Where arXiv:2604.27374 established **metric identifiability** as a measurement variable and arXiv:2608.24551 established **evaluation protocol** as an orthogonal second variable, arXiv:2608.24492 (D41 in [[agentic-evaluation]]) establishes **sample efficiency** as a third: supervised ensemble classifiers over UQ signals require as few as 100 domain-specific labeled instances to achieve consistent improvement over individual scorers. Abstract only — treat as preliminary.

**Implication for financial NLP**: small labeled datasets are common in capital-markets AI tooling (scarce analyst-labeled examples, proprietary datasets). The 100-label threshold makes domain-adaptive supervised evaluation feasible without large annotation campaigns.

See [[2026-08-27-when-do-supervised-uq-ensembles-improve-llm-hallucination-de]] for the source page.

## Algorithmic determinism (arXiv:2605.23955)

Fourth axis on supervised financial evaluation discipline. Where arXiv:2604.27374 established **metric identifiability**, arXiv:2608.24551 established **evaluation protocol**, and arXiv:2608.24492 established **sample efficiency**, arXiv:2605.23955 establishes **algorithmic determinism** — hardware/architecture-level reproducibility — as a fourth orthogonal variable.

Mechanical nondeterminism (GPU floating-point non-associativity, stochastic CUDA kernels, tensor-parallel routing, batch-dependent attention) produces divergent model outputs and explanations across identical-input runs. In regulated financial environments, this is an audit failure independent of aggregate accuracy:

- **Tabular (credit scoring)**: post-hoc explanation rank instability (RBO) — same prediction, different SHAP/LIME feature attribution across runs
- **Graph networks (fraud detection)**: temporal decision instability (TDI) — stochastic neighborhood sampling + temporal asynchrony
- **LLM-agentic workflows (AML, entity extraction)**: cosine drift (D_cos) + spectral divergence (PSD) — batch-dependent divergence and trajectory drift

The full evaluation discipline now spans four independent measurement variables. A financial ML deployment audit should report against all four, not just prediction accuracy. Abstract only — treat as preliminary until full paper reviewed.

See [[financial-ai-auditability]] for the full concept entry and [[2026-08-29-from-accuracy-to-auditability-a-survey-of-determinism-in-fin]] for the source page.

## Connections

- [[finance-career]] — financial NLP and ML benchmark quality directly relevant to AI-in-finance tooling for S&T and capital markets
- [[agentic-evaluation]] — metric-identifiability audit and evaluation protocol specification are general benchmark governance techniques applicable beyond financial NLP; D39 in the cluster; D41 adds sample-efficiency threshold for supervised evaluation; D45 adds algorithmic determinism
- [[eval-safety-gap]] — evaluation protocol sensitivity is a concrete instance of proxy-target divergence: the protocol defines the proxy; true adversarial robustness is the target; explanation rank instability is a second instance in the financial domain
- [[hallucination-detection-uq]] — sibling supervised evaluation methodology; UQ ensemble sample efficiency (100 labels) generalizes to domain-specific supervised NLP tasks; founding source arXiv:2608.24492 (D41)
- [[financial-ai-auditability]] — concept hub for the determinism/reproducibility axis in regulated financial AI

## Label-space disambiguation discipline (arXiv:2609.01564)

Fifth axis on supervised financial evaluation discipline. Where arXiv:2604.27374 established **metric identifiability**, arXiv:2608.24551 established **evaluation protocol**, arXiv:2608.24492 established **sample efficiency**, and arXiv:2605.23955 established **algorithmic determinism**, arXiv:2609.01564 establishes **candidate-set disambiguation quality** as a fifth orthogonal variable.

Applied to the LEDGAR benchmark (legal contract provision classification), the paper shows that top-K embedding retrieval is a structurally insufficient evaluation baseline: when two semantically similar provisions both appear in the candidate set, the model's per-provision accuracy is governed by its ability to distinguish them — not by retrieval recall alone.

**The two axes are independent:** a retrieval system with high recall (all correct labels in the top-K) can still produce poor classification if similar labels appear together without a disambiguation signal. Evaluation protocols that report only top-K recall or aggregate F1 conflate these two orthogonal failure modes.

**Design implication**: supervised financial NLP benchmarks involving taxonomies with many similar provisions, disclosure categories, or risk labels (LEDGAR, financial regulation tagging, earnings-call topic classification) must separately assess retrieval quality and disambiguation quality. Confusion-pair profiling (which label pairs does the model confuse?) belongs in the evaluation protocol alongside metric choice, adversarial protocol, and annotation-count thresholds. See [[confusion-aware-retrieval]] for the concept entry.

Abstract only — treat as preliminary until full paper reviewed.

See [[2026-09-02-from-confusion-to-clarity-confusion-aware-retrieval-and-know]] for the source page.

## Compact model viability for financial extraction (arXiv:2606.08051)

Sixth axis on supervised financial NLP evaluation discipline. The five prior axes address measurement quality (metric identifiability, evaluation protocol, sample efficiency, algorithmic determinism, candidate-set disambiguation). This axis addresses **deployment efficiency**: how much accuracy can be traded for throughput when selecting a production model for structured financial extraction tasks.

Evaluated on merchant information extraction from noisy financial transaction descriptors — a structured NLP task representative of production fintech pipelines. 23 LoRA fine-tuning runs across Gemma 3 (270M–4B), Qwen 3.5 (0.8B–4B), Aya 3.35B, LLaMA 3.1-8B. Production reference: rank-32 LLaMA 3.1-8B at 96.95% F1.

Key finding: Qwen 3.5 4B + JSON-Only prompting achieves 96.60% F1 and 91.67% strict exact match at **3.8× lower inverse-throughput** than the rank-8 8B baseline. LoRA rank is not a significant lever (rank-8 vs rank-32: only 0.20pp gap). Reasoning templates (Qwen Think vs. Nothink) provide <0.004 F1 difference — no benefit for extraction tasks.

Serving-stack finding: across 14 Databricks endpoints, mean F1 degradation from local evaluation is −0.0081. Aya is the outlier: 2.7–5.1 point decline under serving, suggesting model-family differences in quantization or batching sensitivity.

**Design implication**: supervised financial NLP deployment decisions require three variables beyond model size — prompt format, throughput budget, and serving-environment behavior. Any benchmark that reports only accuracy on a single local environment is incomplete as deployment evidence.

Abstract only — treat as preliminary until full paper reviewed.

See [[2026-09-10-how-small-can-you-go-lora-fine-tuning-270m-8b-models-for-mer]] for the source page.

## TODO: source needed

- Non-LLM-era sources on financial NLP benchmark design (FinBERT, FLUE, FLANG, FinGPT eval)
- Primary sources on the JF-ICR corpus and Japanese financial disclosure language
- Full text of FraudBench when available — abstract-only currently
