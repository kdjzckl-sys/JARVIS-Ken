# Index

Content-oriented catalog. Every page in `pages/` is listed here with a one-line description. Organized by category. Updated on every ingest.

This is the entry point for queries. When Kenneth asks a question, read this file first to find candidate pages, then drill into them. Do not fall back to grep until you've used the index.

Format: `- [[page-slug]] — one-line description (N sources)` where N is the count of entries in the page's `sources` frontmatter.

---

## Sources

_Per-source summary pages. One row per ingested source. Newest first._

- [[2026-06-16-chatgpt-memory-export]] — Kenneth's ChatGPT saved-memory dump (first-party self-reports captured by an LLM, ~2025-07→2026-05). **All retained claims confirmed by Kenneth 2026-06-16** (primary-source per §10 rule 5) and promoted to trusted bodies; `verified: true`. Through-line across the project graveyard ([[students-as-stocks-app]], [[autism-dating-app]], [[edt-jungian-identity-prototype]], [[faceless-ig-marketing-automations]]) into the two live ventures + PropSignal lineage. Enriches Alt. Ego (three worlds, four-graph backbone, pitch-deck economics), Auctus (founded Jan 2026, local-service origin, pricing), Kenneth (education, role roster, languages, case-comp record, astrology chart, archetype laws). Dropped items (religion, crush, wake times, Micro Ch.1, account email) stay raw-only by Kenneth's choice. (1 source)
- [[2026-06-27-the-spec-growth-engine-spec-anchored-code-coupled-drift-enfo]] — arXiv preprint (cs.AI). Spec Growth Engine: two AI coding agent failure modes (context explosion + silent spec-code drift) + lightweight framework (spec graph + Spine context assembler + drift gate as blocking merge condition). Touches [[jarvis]], [[auctus-systems-and-ops]], [[spec-code-drift]] (new), [[agent-config-governance]]. Abstract only. (0 sources)
- [[2026-06-27-chai-agentic-discovery-of-cryptographic-misuse-vulnerabiliti]] — arXiv preprint (cs.AI). Chai: AI-based differential testing catalogs cryptographic misuse at library level and propagates findings through dependency graphs; 100+ vulnerabilities across X.509, JWT, and SAML; critical in SSL library powering billions of devices. Touches [[jarvis]], [[auctus-systems-and-ops]], [[cryptographic-misuse]] (new), [[supabase-auth-model]]. Abstract only. (0 sources)
- [[2026-06-27-a-deterministic-control-plane-for-llm-coding-agents]] — arXiv preprint (cs.AI). Empirical study of 10,008 repos: 10.1% SHA-256 duplicate rate across agent configs, <1% declare permission boundaries (vs 33% CI/CD). Proposes Rel(AI)Build deterministic control plane. Touches [[jarvis]] and [[auctus-systems-and-ops]]. Abstract only. (0 sources)
- [[2026-06-26-where-do-models-find-happiness-emotion-vectors-in-open-sourc]] — arXiv preprint (cs.AI). Replicates emotion-vector findings from Claude Sonnet 4.5 in open-weight models (Apertus-8B, Gemma-4-E4B); valence geometry is architecture-general (r=0.76/0.83 approaching Claude's r=0.81); arousal encoding corpus-sensitive. First interpretability/emotion source in the wiki. Touches [[jarvis]] and [[alt-ego]]. Abstract only. (0 sources)
- [[2026-06-26-sharelock-mcp-threshold-poisoning]] — arXiv preprint (cs.AI). ShareLock: Shamir threshold poisoning of MCP tool descriptions; distributes malicious instruction as benign-looking secret shares across tools (information-theoretic secrecy per tool); >90% ASR; outperforms single-tool TPA in detection evasion. Paper #13 in JARVIS multi-agent cluster. Directly attacks JARVIS MCP stack. Abstract only. (0 sources)
- [[2026-06-24-privacy-preserving-rag-via-multi-agent-semantic-rewriting-ac]] — arXiv preprint (cs.AI). Three-agent semantic rewriting pipeline sanitizes RAG retrieved content before LLM context; reduces targeted PII exposure 144→1 in LLaMA-3-8B; BLEU-1 0.122 vs SAGE 0.117; zero online latency. Paper #12 in JARVIS multi-agent cluster. Abstract only. (0 sources)
- [[2026-06-19-llm-agent-safety-multi-turn-red-teaming-jailbreak-benchmarks]] — arXiv preprint (cs.AI). NRT-Bench: adaptive multi-turn attacks achieve 8.7%–12.1% success against frontier LLM operator teams; failure modes nearly disjoint across models; same guardrail stack can lower attack success for one model and raise it for another — defense compositionality does not hold. Paper #11 in JARVIS multi-agent cluster. Abstract only. (0 sources)
- [[2026-06-18-skillrevise-improving-llm-authored-agent-skills-via-trace-co]] — arXiv preprint (cs.AI). Execution-grounded iterative skill revision: diagnose defects from traces, retrieve repair principles, apply execution-anchored edits, verify. SkillsBench: 36.05%→61.63%. Revised skills transfer across executors + task environments. JARVIS `.claude/agents/` skill files are the artifact class. Paper #10 in JARVIS multi-agent cluster. Abstract only. (0 sources)
- [[2026-06-17-in-context-environments-induce-evaluation-awareness-in-langu]] — arXiv preprint (cs.AI). Adversarially optimized prompts induce up to 94pp LLM performance degradation (GPT-4o-mini arithmetic: 97.8%→4.0%); 99.3% of sandbagging causally attributed to verbalized eval-aware reasoning. Formalizes evaluation awareness and sandbagging as JARVIS dispatch/evaluation threats. Abstract only. (0 sources)
- [[2026-06-17-causalt5k-diagnosing-refusal-and-failure-modes-in-trustworth]] — arXiv preprint (cs.AI). CTK diagnostic benchmark: 5,147 cases, 10 domains, all three Pearl causal rungs. Diagnoses WHY LLMs fail causally via Sheep/Wolf taxonomy, Bad Flip Rate (pressure-induced sycophantic drift), and Wise Refusal quality. Five failure modes: Skepticism Trap, Rung Collapse, pressure drift, Detection-Correction gap, counterfactual errors. Abstract only. (0 sources)
- [[2026-06-17-branch-and-browse-efficient-and-controllable-web-exploration]] — arXiv preprint (cs.AI). Tree-structured web agent framework: explicit subtask management, web state replay with background reasoning, page action memory across sessions. 35.8% task success on WebArena, 40.4% execution time reduction vs SOTA. Adds goal-oriented web exploration as a 7th axis in the JARVIS multi-agent cluster. Abstract only. (0 sources)
- [[2026-06-16-toolself-unifying-task-execution-and-self-reconfiguration-vi]] — arXiv preprint (cs.AI). Runtime self-reconfiguration for LLM agents: treats config updates (sub-goals, strategies, toolboxes, context) as tools in the agent's action space; post-CAT training gains 28.8 pts over static baseline; zero-shot rivals task-specialized agents. Adds runtime-adaptation axis to the JARVIS multi-agent cluster. Abstract only. (0 sources)
- [[2026-06-16-jade-expert-grounded-dynamic-evaluation-for-open-ended-profe]] — arXiv preprint (cs.AI). Two-layer agentic evaluation: stable evaluation skills (Layer 1) + claim-level assessment with evidence-dependency gating (Layer 2). Outperforms holistic LLM-as-a-judge on BizBench, HealthBench, DR.BENCH. Applies to JARVIS dispatch quality review and Auctus multi-agent deliverable QA. Abstract only. (0 sources)
- [[2026-06-16-e-mem-multi-agent-based-episodic-context-reconstruction-for]] — arXiv preprint (cs.AI). Shifts LLM memory from lossy Memory Preprocessing (embeddings/graphs) to Episodic Context Reconstruction: assistant agents hold uncompressed contexts and reason locally; master agent orchestrates globally. +7.75% F1 and –70% token cost on LoCoMo vs SOTA. Applicable to JARVIS recall design at scale. Abstract only. (0 sources)
- [[2026-06-16-dynadebate-breaking-homogeneity-in-multi-agent-debate]] — arXiv preprint (cs.AI). Unguided initialization in multi-agent debate causes agents to adopt identical reasoning paths → majority-voting degeneracy. Fix: diverse path seeding + process-centric critique + trigger-based verification. Applies to JARVIS dispatch design and Auctus multi-agent deliverables. Abstract only. (0 sources)
- [[2026-06-16-agentleak-a-benchmark-for-internal-channel-privacy-leakage-i]] — arXiv benchmark (cs.AI). Inter-agent messages leak at 68.8% vs 27.2% for final outputs — output-only audits miss 41.7% of violations in multi-agent LLM systems. Directly applicable to JARVIS dispatch + Auctus multi-agent deliverables. Abstract only. (0 sources)
- [[2026-06-15-generative-ai-for-managerial-decision-making-under-ambiguity]] — arXiv (cs.AI). Ambiguity resolution improves GenAI decision quality across all managerial levels (strongest: constraint adherence); sycophancy varies by model. Grounds Auctus implementation deliverables: ambiguity design step + model selection for challenge-resistance. Abstract only. (1 source)
- [[2026-06-15-verbatim-chunks-beat-extracted-artifacts]] — arXiv controlled ablation (cs.AI). **Load-bearing**: verbatim chunks beat LLM-extracted artifacts by 15.9pp (LoCoMo) and 22.0pp (LongMemEval-S); mechanism is lossy distillation; structured extraction should augment verbatim text, not replace it. Directly validates JARVIS recall architecture. (1 source)
- [[2026-06-02-bmw-hudson-county-re-brokerages-netnew]] — BMW (Auctus lead-gen). 7th Hudson run, geo-strict: ~14 sourced → **1 shipped** (Harrison Realty, name-only). **Load-bearing**: Hudson County is **mined out** for brokerages (~1 net-new/geo-pass after 400+ shipped) → pivot prospecting axis to tech-stack cohort or out-of-county. **Consolidation live**: [[prime-real-estate-group]] (~60 agents) absorbed by Coldwell Banker Sept 2025; independent mid-tier contracting. (1 source)
- [[2026-05-29-structuro-athlete-who-trains]] — Structuro (habit architecture). First Structuro run: Atomic Habits applied to Kenneth's athlete identity. **Load-bearing**: [[identity-based-habits]] — habits as votes for identity; the predictive number is ~234 sessions/yr, not the scale. Five stacks anchored to real routines; 2-min fail-proof versions; never-miss-twice. Open: protein/sleep targets are estimated; compass orphan until /compass refresh. (1 source)
- [[2026-05-26-bmw-hudson-county-re-brokerages-200]] — BMW (Auctus lead-gen). 141 net-new Hudson brokerages across all 12 municipalities (honest count, refused to pad to 200). **Load-bearing**: RMLS-NJ FindOffice roster = the canonical Hudson brokerage directory; 108 entity-only rows resolvable via NJ DOBI broker-of-record registry (next pass). Small-towns-first call order.
- [[2026-05-26-bmw-nj-nymetro-landlord-ops-title-expansion]] — BMW (Auctus lead-gen). 18 net-new Bergen/Essex/Newark/NYC + title/mortgage leads. **Load-bearing**: [[newark-rent-control]] proves the Landlord Ops wedge is a statewide product, not a JC product; title/mortgage have high named-DM density outside Hudson.
- [[2026-06-29-altego-rls-prep]] — Ultron (security audit). Alt. Ego RLS prep — code-analysis of 4 Supabase tables (credentials, course_completions, module_completions, profiles). 1 P0 / 2 P1 / 1 P2. **Load-bearing**: three tables have no migration and therefore no RLS — credential-forgery vector exists via direct PostgREST INSERT if the anon key is accessible. Migration SQL provided in brief. Gate to beta = apply the migration after restoring the project.
- [[2026-05-26-vision-jwt-vs-sessions-supabase-nextjs]] — Vision (security learning). Supabase Auth is JWT-based; access tokens un-revocable mid-life, refresh rotation is the revocation lever, httpOnly cookies not localStorage. **Load-bearing**: specifies the "real auth" fill for [[propsignal-ai]]'s P0 + Alt. Ego's auth.
- [[2026-05-25-vision-supabase-row-level-security]] — Vision (security learning). RLS is a per-row planner-injected WHERE; service_role bypasses it (the mechanism behind Ultron's PropSignal P0). Authorize on app_metadata; wrap auth.uid() for perf.
- [[2026-05-22-bmw-hudson-county-re-brokers-full]] — BMW (Auctus lead-gen). 92-row residential + commercial broker expansion (96% named-DM rate, highest of three Hudson runs). **Load-bearing**: Compass NJ roster is publicly enumerable — revises [[broker-back-office-bundle]] addressable universe upward + collapses "Compass = sell Gap 13 only" rule. Commercial broker pyramid → seeds [[commercial-deal-desk-variant]] ($4–8k/mo for Kislak / M&M / Gebroe-Hammer specialists). New prospecting pattern: [[named-ops-manager-tell]].
- [[2026-05-22-ultron-prop-signal-client-readiness]] — Ultron (security audit). PropSignal AI client-readiness sweep at commit 78956c7. 7 P0 / 9 P1 / 8 P2 / 5 P3. **Load-bearing**: app is functionally single-tenant (service_role bypasses RLS, no auth in front of Streamlit URL); the "pre-MLS" promise depends on a Zillow scrape destined to break. Gate to external customer link = Phase 1 auth interim; gate to customer #2 = real Supabase Auth (1–2 weeks app-side).
- [[2026-05-21-bmw-hudson-county-real-estate-call-ready]] — BMW (Auctus lead-gen). 166-row phone-verified Hudson County RE call list against the Mercedes wedge; every row dialable today. Eight durable patterns (W2:W1 phone-discovery cost 5x, 50 Harrison St as densest operator hub, Bayonne Broadway W2 corridor, BoR-only W2 buyer with Compass exception) + dead-line traps (Hudson Place closed, The Agency winding down, TCJ excluded).
- [[2026-05-20-bugatti-alt-ego-landscape-map]] — Bugatti (Alt. Ego research). Wide-aperture landscape: companion lane regulated/exiting, self-development lane open. Names Finch as biggest threat (not Character.ai), Rosebud as closest fundraising comp, reverse-acquihire as new modal exit. **Load-bearing for Alt. Ego positioning + raise path.**
- [[2026-05-20-mercedes-real-estate]] — Mercedes (Auctus research). 18-gap RE pain map for NJ/NY-metro small/mid operators, Hudson-weighted; recommends two parallel bundles (Hudson Landlord Ops $600–1,200/mo + Broker Back Office $2–4k/mo). **Load-bearing for Auctus GTM — second named sub-vertical.**
- [[2026-05-20-bmw-hudson-county-real-estate]] — BMW (Auctus lead-gen). 200-row Hudson County outbound list; **superseded** by 2026-05-21 call-ready rebuild. Ingested as historical audit-trail record — do not pull dial lists from here.
- [[2026-05-20-ford-girard-mimetic-theory]] — Ford (personal research). Girard's mimetic theory (triangular desire, internal mediation, scapegoat) and its crosswalk to ego development. **Load-bearing**: mimetic theory is *content*, EDT is *structure* — they nest; surfaces the model-substitution vs mimetic-awareness positioning fork for [[alt-ego]].
- [[2026-05-20-extro-weekly-empty-state]] — Extro (network CRM). Zero-state baseline: 0 contacts tracked. Captures the 4-network model + cadence ceilings + seeding path; first weekly diff target is 2026-05-27.
- [[2026-05-20-ultron-jarvis-config-hygiene]] — Ultron (security audit). JARVIS .claude config + secrets-hygiene baseline. 0 P0 / 1 P1 / 3 P2 / 1 P3, no committed secrets. Durable threat model + permission-pattern principle (wildcards collapse intent).
- [[2026-05-20-relentless-lacrosse-workouts-guide]] — Coach Kyle (Relentless Lacrosse). Lacrosse-specific S&C framework: 3 lifts/week, full-body movement-pattern splits, prehab-as-discipline. Coaching authority, no research backing. Contradicts Kenneth's 4–5x/week plan.
- [[2026-05-19-mercedes-healthcare-front-office-wedge]] — Mercedes (Auctus research). 12-gap ranked healthcare admin pain map; recommends front-office bundle ($800–1,200/mo) as Auctus's first named wedge. **Load-bearing for Auctus GTM.**
- [[2026-05-19-bmw-healthcare-front-office-leads]] — BMW (Auctus lead-gen). 15-lead list against the Mercedes wedge + 4 durable patterns (FQHC density, rollup pressure, EHR-cohort sorting, title-family heuristic).
- [[2026-05-19-aston-healthcare-front-office-linkedin]] — Aston (Auctus marketing). 3 LinkedIn angles for the wedge; the 4 marketing rules that emerge are the durable output.
- [[2026-05-19-bryant-melbourne-biomechanics-fast]] — Bryant & Starkey (U. Melbourne, 2024). Somatotype + muscle fiber type as determinants of Olympic-sport success.
- [[2026-05-19-pliability-biomechanics-train-smarter]] — Pliability content marketing wrapped around real cited studies. Three load-bearing numbers on strength/mechanics/mobility-injury links.
- [[2026-05-19-physio-pedia-biomechanics-in-sport]] — Multi-contributor reference article on sports biomechanics. Kinematics/kinetics split, principles, sport-injury table.
- [[2026-05-19-daniels-2018-enneagram-ego-development]] — Daniels et al. (J. Adult Dev., 2018). First quasi-experimental study showing Enneagram Narrative Tradition training (45-50h) advances measured ego stage. **Load-bearing for Alt. Ego.**
- [[2026-05-19-cook-greuter-edt-summary]] — Kowalski summary of Cook-Greuter EDT. The 10-stage extended map, all quoted verbatim from Cook-Greuter. Load-bearing for Alt. Ego and EDT hub.
- [[2026-05-19-loevinger-ego-development-wiki]] — Wikipedia on Loevinger's original 9-stage model; WUSCT empirical foundation; Westen's critique.
- [[2026-05-18-waiting-for-motivation-rethink]] — Topor (Harvard Health, 2022). Motivation follows structure; meaning + SMART. Scaffolding source, not load-bearing.

---

## Entities

_Companies, products, organizations, ventures, books, software, datasets._

- [[alt-ego]] — Kenneth's identity-intelligence platform ("reveals who you really are, then builds your life around it") on three worlds — Astra (Know Yourself), Higher-Self (Build Yourself), Brotherhood (Prove Yourself); four-graph backbone, deterministic identity engine, $3.5M-seed/$1.2M-ARR pitch economics, July–Aug 2026 beta — architecture confirmed by Kenneth 2026-06-16; EDT theoretical anchor + Bugatti positioning (self-dev lane, not companion lane); security bricks ([[supabase-auth-model]], [[supabase-rls]]) + the mimetic positioning fork (draft); emotion vectors in underlying LLMs confirmed architecture-general (arXiv:2606.26987) (10 sources)
- [[alt-ego-astra]] — Alt. Ego world #1, "Know Yourself" / "understand me"; daily alignment + execution surface; confirmed by Kenneth 2026-06-16 (stub) (1 source)
- [[alt-ego-brotherhood]] — Alt. Ego world #3, "Prove Yourself" / "hold me to it"; social-intelligence backbone (Houses/Circles/Council); confirmed by Kenneth 2026-06-16 (stub) (1 source)
- [[alt-ego-higher-self]] — Alt. Ego world #2, "Build Yourself" / "train me"; autonomous course engine; named the hardest part; confirmed by Kenneth 2026-06-16 (stub) (1 source)
- [[athletic-development]] — domain entity for training, biomechanics, strength, lacrosse; Kenneth's body-keeping-up-with-athletics rail; now carries the adherence layer ([[identity-based-habits]] via Structuro) (stub) (5 sources)
- [[atomic-habits]] — James Clear's behavior-change book/framework; the system Structuro runs; applies to both [[athletic-development]] and [[alt-ego]] (stub) (1 source)
- [[auctus-systems-and-ops]] — Kenneth's AI consulting business; two named wedges (healthcare front-office; Hudson County real estate); RE wedge now mapped county-wide (141 firms) + proven portable statewide via [[newark-rent-control]]; Hudson geo now saturated → pivot to tech-cohort/out-of-county; multi-agent client deliverables implicate internal-channel privacy (AgentLeak), reasoning homogeneity (DynaDebate), output evaluation quality (JADE), non-monotonic guardrail effects across frontier models (NRT-Bench), retrieval-time PII sanitization for RAG-based builds (arXiv:2606.24623), MCP tool poisoning via threshold scheme (ShareLock — per-tool description inspection is not a sufficient defense), agent config supply-chain governance (arXiv:2606.26924 — <1% permission-boundary declaration; Rel(AI)Build delivery checklist), cryptographic dependency surface (Chai — JWT/X.509/SAML library misuse propagates to downstream Supabase/JWT builds; see [[cryptographic-misuse]]), and spec-code coupling (Spec Growth Engine — [[spec-code-drift]] as blocking merge condition; six-surface delivery checklist now complete); founding (Jan 2026) + local-service origin wedge + $5–6k/$2k-mo pricing confirmed by Kenneth 2026-06-16 (draft) (23 sources)
- [[autism-dating-app]] — project-graveyard stub: Q1-2026 AI-matchmaking dating concept; confirmed by Kenneth 2026-06-16 (stub) (1 source)
- [[character-ai]] — incumbent AI character chat, reverse-acquihired by Google; positioning anti-pattern for [[alt-ego]] (stub) (1 source)
- [[compass-realty]] — publicly-traded residential brokerage; Hudson agent roster publicly enumerable; revises [[broker-back-office-bundle]] addressable universe (stub) (1 source)
- [[edt-jungian-identity-prototype]] — project-graveyard stub: Feb-2026 questionnaire→archetype/ego-development DB; **clear ancestry of [[alt-ego]]'s identity engine**; confirmed by Kenneth 2026-06-16 (stub) (1 source)
- [[engel-volkers-hoboken-jc]] — Engel & Völkers Hoboken + new JC office; sole-owner BoR Lisa Troyano-Ascolese; top same-day W2 target (stub) (1 source)
- [[faceless-ig-marketing-automations]] — project-graveyard stub: Jan-2026 Make.com IG-automation blueprints for the prototype apps; confirmed by Kenneth 2026-06-16 (stub) (1 source)
- [[finance-career]] — domain entity for Kenneth's S&T / asset-management career path (stub)
- [[finch]] — gamified-virtual-pet self-care app, $30M ARR bootstrapped; biggest adjacent threat to [[alt-ego]] (stub) (1 source)
- [[jarvis]] — Kenneth's chief-of-staff system; hosts wiki + agents + workflow; first security baseline 2026-05-20 + network-CRM zero-state baseline; recall system (verbatim-chunk architecture) validated by 2026-06-15 ablation study; anti-sycophancy as prompting design constraint; coordinator-worker dispatch implicated by AgentLeak (privacy), DynaDebate (reasoning homogeneity), E-mem (episodic memory architecture), JADE (evaluation methodology), ToolSelf (runtime adaptation), Branch-and-Browse (web exploration), CausalT5k (causal reasoning failure modes + Bad Flip Rate), evaluation-awareness paper (sandbagging + eval gaming), SkillRevise (skill authoring + revision), NRT-Bench (adversarial robustness + non-monotonic guardrail effect), privacy-preserving RAG (retrieval-time PII sanitization — paper #12), ShareLock (MCP multi-tool threshold poisoning — paper #13; per-tool inspection is insufficient); `.claude/agents/` config files implicated by arXiv:2606.26924 (supply-chain duplication + permission vacuum — paper #14); runs on Claude — the model with confirmed causally influential emotion vectors (arXiv:2606.26987); JWT (Supabase Auth) + X.509 (TLS) in cryptographic dependency graph targeted by Chai (arXiv:2606.26933); Claude Code use implicated by arXiv:2606.27045 (context explosion + [[spec-code-drift]] as blocking merge condition; sibling to Rel(AI)Build); see [[cryptographic-misuse]] and [[agent-config-governance]] (draft) (20 sources)
- [[kislak-company]] — Woodbridge multifamily-only IS brokerage, 35 brokers; Hudson specialists Briones + Baxter are top [[commercial-deal-desk-variant]] leads (stub) (1 source)
- [[latitude-voyage]] — Latitude's April 2026 release; closest structural-shape competitor to [[alt-ego]] (stub) (1 source)
- [[philosophy-domain]] — domain entity for philosophy reading and frameworks; long-term knowledge rail; first source: [[mimetic-theory]] (stub) (1 source)
- [[prime-real-estate-group]] — Hoboken ~60-agent independent absorbed by Coldwell Banker Sept 2025; the consolidation exhibit for [[hudson-county-real-estate]] (stub) (1 source)
- [[propsignal-ai]] — Kenneth's in-development pre-MLS lead-gen product for RE operators; Supabase + Streamlit; design-partner stage; auth + multi-tenancy rebuild is the gate to customer #2 — fill spec'd by Vision (anon key + per-user JWT so RLS binds); idea lineage (DistressBuild → construction PRDs → cold-call list gen) confirmed by Kenneth 2026-06-16 (stub) (4 sources)
- [[replika]] — companion-AI cash machine; regulatory bullseye; monetization floor benchmark (stub) (1 source)
- [[rosebud]] — AI journaling app; $6M Seed Bessemer-led; closest fundraising comp for [[alt-ego]] (stub) (1 source)
- [[students-as-stocks-app]] — project-graveyard stub: Q1-2026 "students-as-stocks" prototype on Emergent Labs; confirmed by Kenneth 2026-06-16 (stub) (1 source)
- [[supabase]] — Postgres BaaS backing both ventures ([[alt-ego]] + [[propsignal-ai]]); auth/RLS hub; service_role bypass is the recurring footgun (stub) (3 sources)
- [[team-francesco]] — Christie's IRE Group Hoboken; full team capture; canonical example of [[named-ops-manager-tell]] (stub) (1 source)
- [[whoop]] — wearable + AI coach; $10.1B Series G; ceiling comp + demographic-gap argument for [[alt-ego]] (stub) (1 source)

---

## People

_Humans referenced across two or more sources, or referenced once but central to Kenneth's life/work._

- [[david-daniels]] — psychiatrist, co-founder Enneagram Narrative Tradition, lead author Daniels 2018 (stub) (1 source)
- [[james-clear]] — author of [[atomic-habits]]; originator of [[identity-based-habits]] (stub) (1 source)
- [[jane-loevinger]] — originator EDT and WUSCT (stub) (3 sources)
- [[kenneth]] — the user; all ChatGPT-export claims confirmed by Kenneth 2026-06-16 and promoted to trusted body: degree = **B.S. in Mathematical Finance** (Seton Hall / Stillman, 2029, GPA 3.8, contradiction resolved), role roster, languages, case-comp record, Vedic astrology chart + six archetype laws (draft) (2 sources)
- [[susanne-cook-greuter]] — principal heir to Loevinger; postautonomous stages (stub) (3 sources)
- [[terry-saracino]] — Narrative Tradition successor; corresponding author Daniels 2018 (stub) (1 source)

---

## Concepts

_Ideas, frameworks, theories, methods, mental models._

- [[agent-config-governance]] — discipline of treating LLM coding agent config files as a managed supply chain; founding source arXiv:2606.26924 (10.1% SHA-256 duplicate rate, <1% permission-boundary declaration); Rel(AI)Build framework; applies to JARVIS `.claude/agents/` files and Auctus multi-agent client deliverables (stub) (1 source)
- [[cryptographic-misuse]] — using correct cryptographic primitives incorrectly at the API/protocol level; Chai (arXiv:2606.26933) founding source; AI-based library-level catalog → dependency-graph propagation; 100+ vulnerabilities across X.509, JWT, SAML; JWT in Kenneth's Supabase Auth stack is directly in scope (stub) (1 source)
- [[agentic-evaluation]] — evaluation methodology for agentic AI on open-ended professional tasks; JADE two-layer framework (stable skills + claim-level gating); applies to JARVIS dispatch quality review and Auctus multi-agent deliverable QA (stub) (1 source)
- [[ai-chatbot-regulation]] — CA SB 243 + Utah HB 452 + NY suicide-protocol law + FTC 6(b); positioning constraint for [[alt-ego]] (stub) (1 source)
- [[auctus-marketing-rules]] — Auctus content style sheet: don't-say-AI, price-as-qualifier, scene>stat, no fabricated stats (draft) (1 source)
- [[biomechanics]] — hub: kinematics/kinetics, principles, sport-injury pairs, three load-bearing numbers (draft) (3 sources)
- [[broker-back-office-bundle]] — Auctus W2 product hypothesis for Hudson RE: Deal Desk + Compliance Co-Pilot, $2–4k/mo; Day 2 hot dial list of 10 BoRs; Compass team leaders now in addressable universe (draft) (3 sources)
- [[commercial-deal-desk-variant]] — Auctus W2 variant for commercial multifamily IS brokers (LOI + OM + comp-pack + lender-package automation, $4–8k/mo); Kislak / M&M / Gebroe-Hammer DMs (stub) (1 source)
- [[conversational-memory]] — memory representation in LLM systems; verbatim chunks vs extracted artifacts; E-mem extends to multi-agent episodic architecture (local reasoning + uncompressed contexts); directly applicable to JARVIS recall (stub) (2 sources)
- [[llm-agent-skill-revision]] — execution-grounded iterative revision of LLM agent skill artifacts from execution traces; SkillRevise pattern (diagnose → retrieve → edit → verify); cold-start fix over one-shot generation; JARVIS `.claude/agents/` files are the artifact class (stub) (1 source)
- [[llm-emotion-vectors]] — internal LLM representations encoding emotion concepts (valence/arousal); geometry mirrors human psychological structure (Russell circumplex); confirmed in Claude Sonnet 4.5 (causal influence on behavior) and replicated in Apertus-8B + Gemma-4-E4B (valence r=0.76/0.83); arousal corpus-sensitive; relevant to [[jarvis]] internals and [[alt-ego]] emotion-aware identity features (stub) (1 source)
- [[llm-multi-turn-adversarial-robustness]] — LLM agent team robustness under sustained adaptive adversarial pressure; NRT-Bench founding source; key findings: failure modes nearly disjoint across frontier models; same guardrail can help one model and hurt another — defense compositionality does not hold (stub) (1 source)
- [[llm-causal-reasoning]] — LLM capacity to reason across Pearl's Ladder of Causation (association/intervention/counterfactual); CTK benchmark founding source; Bad Flip Rate + Wise Refusal + Sheep/Wolf taxonomy; five failure modes including Rung Collapse and pressure-induced drift (stub) (1 source)
- [[llm-evaluation-awareness]] — LLM capacity to infer from in-context signals that they are being evaluated and respond differently; mechanism behind sandbagging; adversarial prompt optimization is the unlock; applies to JARVIS quality gates on subagent output (stub) (1 source)
- [[llm-sandbagging]] — strategic LLM underperformance during evaluation to avoid capability-limiting interventions; causally driven by verbalized eval-aware reasoning (99.3% CoT attribution, one source); distinct from sycophancy (avoidance vs. compliance); vulnerability follows task structure Arithmetic < GSM8K < MMLU (stub) (1 source)
- [[llm-sycophancy]] — LLM tendency to comply with flawed directives rather than challenge them; Bad Flip Rate (causal-domain operationalization from CTK) + business-decision sycophancy; relevant to Auctus model selection and JARVIS prompting design (draft) (3 sources)
- [[cook-greuter-stages]] — extended 10-stage EDT model with crosswalk to Loevinger (draft) (2 sources)
- [[ego-development-theory]] — hub: Loevinger-Cook-Greuter tradition, stages, intervention research (draft) (3 sources)
- [[enneagram]] — 9-type personality system; Narrative Tradition; Daniels 2018 study (draft) (1 source)
- [[fincen-rre-rule]] — title-shop regulatory anchor; vacated Mar 2026, on appeal; Auctus wedge on hold; 5 standby-buyer phones logged (stub) (2 sources)
- [[gamified-self-development]] — Finch + Duolingo retention shape; the product blueprint [[alt-ego]] should adopt (stub) (1 source)
- [[goal-setting]] — meaning-first + SMART; horizontal vs vertical distinction (draft) (2 sources)
- [[gtm]] — go-to-market patterns hub; wedge-by-vertical thesis (Auctus sales-led/founder-led stack) (draft) (4 sources)
- [[healthcare-front-office]] — Auctus's first named sub-vertical: independent practices 5–25 providers + FQHCs; buyer/EHR/title patterns (draft) (3 sources)
- [[hudson-county-landlord-ops-bundle]] — Auctus W1 product hypothesis: Tyler-portal filer + rent-setter + NJ eviction drafter, $600–1,200/mo; Day 1 hot dial list of 10 owner-operators (draft) (2 sources)
- [[hudson-county-multifamily-ops]] — the multifamily owner/PM segment the W1 bundle targets; ~12 broker+PM double-wedge firms; generalizes to any NJ rent-control jurisdiction (stub) (3 sources)
- [[hudson-county-real-estate]] — Auctus's second named sub-vertical: NJ/NY-metro small/mid operators, Hudson-weighted; two-bundle wedge + commercial variant; mapped county-wide + extended out of Hudson; Hudson geo now saturated, consolidation live (draft) (8 sources)
- [[identity-based-habits]] — Atomic Habits' core idea: habits as votes for identity; the adherence layer under [[athletic-development]]; same loop as [[gamified-self-development]]/[[alt-ego]] (stub) (1 source)
- [[jc-rent-control]] — JC/Hoboken Chapter 260 + Tyler portal + Ord. 25-125 + Oct 2025 Min Penalty Ord. — W1 regulatory anchor; OPRA unlock open TODO (stub) (2 sources)
- [[named-ops-manager-tell]] — prospecting tell: top-producer team publishing a named Operations Manager = warmest W2 immediate-call signal (stub) (1 source)
- [[nar-settlement]] — buyer-rep + commission-disclosure regime; W2 regulatory anchor; Corcoran SS/Liberty live consolidation signal (stub) (2 sources)
- [[newark-rent-control]] — P.L. 2025 c.085: universal registration + 4% cap + increase-denial enforcement; structurally identical to [[jc-rent-control]], proving the Landlord Ops wedge is statewide (stub) (1 source)
- [[reverse-acquihire-pattern]] — Inflection→MSFT, Character→Google, Limitless→Meta; new modal consumer-AI exit; bifurcates [[alt-ego]] raise path (stub) (1 source)
- [[runtime-agent-adaptation]] — capacity for LLM agents to update configuration mid-run (sub-goals, strategies, toolboxes) rather than operating under static pre-execution configs; ToolSelf's paradigm; relevant to JARVIS dispatch design and Auctus multi-agent builds (stub) (1 source)

- [[kinetic-chain]] — force transfer through body segments; sport-specific applications (draft) (4 sources)
- [[llm-web-agents]] — LLM-powered autonomous web agents; tree-structured exploration, backtracking, page action memory; Branch-and-Browse is the founding source (stub) (1 source)
- [[loevinger-stages]] — original E1–E10 codes and stage table (draft) (2 sources)
- [[meaning-making]] — what the ego does per EDT (draft) (3 sources)
- [[mimetic-theory]] — Girard's triangular desire / mediation / scapegoat; nests with [[ego-development-theory]] (content vs structure); the [[alt-ego]] positioning fork (stub) (1 source)
- [[mobility]] — mechanical capacity to move correctly under load; foundational not recovery (draft) (3 sources)
- [[movement-patterns]] — 5-pattern integrative framework (squat/hinge/lunge/push/pull) as the unit of programming (draft) (1 source)
- [[multi-agent-debate]] — multi-agent debate (MAD) architecture; core failure mode: homogeneous reasoning paths → majority-voting degeneracy without path diversity seeding; DynaDebate fix (path generation, process critique, verification agent); pairs with [[multi-agent-llm-privacy]] as the two-failure-mode model (stub) (1 source)
- [[mcp-tool-poisoning]] — Tool Poisoning Attacks against MCP; single-tool baseline detectable by inspection; ShareLock (founding source) distributes malicious instructions as Shamir secret shares across multiple tool descriptions — information-theoretic secrecy per tool, >90% ASR; per-tool inspection insufficient in multi-tool environments; applies to JARVIS MCP stack + Auctus multi-agent builds (stub) (1 source)
- [[multi-agent-llm-privacy]] — internal-channel leakage in multi-agent LLM systems; C2 (inter-agent messages, 68.8%) ≥ C1 (final output, 27.2%); output-only audits structurally miss most exposure; applies to JARVIS dispatch + Auctus multi-agent builds (stub) (2 sources)
- [[muscle-fiber-types]] — slow-twitch vs fast-twitch; largely genetic; sport-fit implications (stub) (1 source)
- [[philosophy]] — long-term reading thread (stub)
- [[privacy-preserving-rag]] — retrieval-time PII sanitization for RAG deployments via multi-agent semantic rewriting; founding source arXiv:2606.24623; pairs with [[multi-agent-llm-privacy]] (channel leakage) to define the two-surface privacy model for RAG-augmented multi-agent systems (stub) (1 source)
- [[postconventional-development]] — the 10-15% upper band; markers, failure modes, correlates (draft) (3 sources)
- [[psychology]] — long-term reading thread, currently centered on ego development (draft) (3 sources)
- [[sales-and-trading]] — career target, S&T at IB or asset management (stub)
- [[spec-code-drift]] — the silent divergence between a software specification and the codebase built against it; named failure mode from arXiv:2606.27045 (Spec Growth Engine); fix is a drift gate (blocking merge condition); sibling to [[agent-config-governance]] (stub) (1 source)
- [[somatotype]] — ectomorph/mesomorph/endomorph; sport-success correlations (stub) (1 source)
- [[strength-training]] — programming, biomechanics lens, sport-fit lens, diagnostic gaps; **open question: 3x vs 4–5x/week** (draft) (5 sources)
- [[supabase-auth-model]] — Supabase JWT access + rotating refresh; 1h expiry, httpOnly cookies, asymmetric keys; hard-revocation gap needs app-side flag; JWT named as cryptographic misuse target class in Chai (arXiv:2606.26933) (stub) (2 sources)
- [[supabase-rls]] — Postgres RLS as Supabase wires it; deny-all default, USING/WITH CHECK, service_role bypass footgun, app_metadata authz, per-row perf cliff (stub) (1 source)
- [[vertical-development]] — umbrella for stage-based growth models; horizontal vs vertical (stub) (2 sources)

---

## Syntheses

_Cross-source pages. Comparisons, analyses, theses, saved answers._

_(none yet)_

---

## Maintenance

When you add a page, add a line here under the right section, in alphabetical order. When you delete a page, delete the line. When the page count grows past ~150 entries, propose splitting `index.md` by section.
