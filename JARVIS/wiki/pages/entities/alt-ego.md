---
title: Alt. Ego
type: entity
created: 2026-05-18
last_updated: 2026-10-18
sources: [2026-11-14-pal-bench-evidence-grounded-profile-reconstruction-from-long, 2026-11-11-engineagent-agentizing-on-device-llm-inference-engines-with, 2026-11-05-a-roadmap-to-impactful-pluralistic-alignment-research, 2026-10-18-vision-ui-libraries-knowledge-base, 2026-10-17-vision-ui-libraries-batch-4, 2026-10-16-vision-ui-libraries-batch-3, 2026-10-16-vision-ui-libraries-batch-2, 2026-10-16-vision-ui-libraries-landscape, 2026-10-13-creator-god-of-prompt, 2026-10-13-creator-michael-kocher, 2026-10-13-creator-alex-hormozi, 2026-10-13-creator-lana-fogarty, 2026-10-13-creator-udit-rathod, 2026-10-13-creator-aiden-johnston, 2026-05-18-waiting-for-motivation-rethink, 2026-05-19-cook-greuter-edt-summary, 2026-05-19-loevinger-ego-development-wiki, 2026-05-19-daniels-2018-enneagram-ego-development, 2026-05-20-bugatti-alt-ego-landscape-map, 2026-05-25-vision-supabase-row-level-security, 2026-05-26-vision-jwt-vs-sessions-supabase-nextjs, 2026-05-20-ford-girard-mimetic-theory, 2026-06-16-chatgpt-memory-export, 2026-06-26-where-do-models-find-happiness-emotion-vectors-in-open-sourc, 2026-06-30-modelling-human-values-for-value-aware-multi-agent-systems, 2026-07-08-brown-ai-cheating-in-person-final, 2026-07-14-proof-of-care-in-the-age-of-ai, 2026-07-16-a-causal-model-of-theory-of-mind-in-conflict-for-artificial, 2026-07-28-regulating-for-ai-legitimacy, 2026-08-03-cognitive-world-model-for-progressive-bdi-e-trajectory-evalu, 2026-08-05-autoreflection-agentic-strange-loops, 2026-08-06-ai-assistance-reduces-persistence-and-hurts-independent-perf, 2026-08-14-synthetic-persona-pretraining-alignment-from-token-zero, 2026-09-16-micro-mixture-modeling-and-context-aware-routing-for-persona, 2026-10-13-data-driven-persona-conditioned-agents-for-a-b-test-simulati, 2026-10-15-agents-dont-just-agree-they-remember-benchmarking-persistent]
tags: [alt-ego, venture, product, identity-intelligence, ego-development]
status: draft
last_updated: 2026-11-14
---

# Alt. Ego

An **identity-intelligence platform** — "reveals who you really are, then builds your life around it." Built on three worlds: **Astra ([[alt-ego-astra|Know Yourself]])**, **Higher-Self ([[alt-ego-higher-self|Build Yourself]])**, **Brotherhood ([[alt-ego-brotherhood|Prove Yourself]])**. Beta launch target: July–August 2026.

Role in Kenneth's thesis: the biggest bet. The venture the long-term holding company is built around.

(Framing + architecture confirmed by Kenneth, 2026-06-16, in JARVIS chat — 2026-06-16-chatgpt-memory-export.)

## Identity reconstruction gap — PAL-Bench finding (added 2026-11-14)

PAL-Bench (arXiv:2606.16175v2, [[2026-11-14-pal-bench-evidence-grounded-profile-reconstruction-from-long]]) benchmarks AI systems on evidence-grounded profile reconstruction from longitudinal photo albums. The central finding: **systems produce plausible-sounding profile summaries but fail at faithful social reconstruction** — specifically at recurring identity binding (correctly assigning a name across all appearances) and evidence citation.

This is the external benchmark for Astra's design problem. Any Alt. Ego module that claims to reconstruct "who you really are" from longitudinal behavioral data (logs, habits, stated preferences, interaction traces) faces the same proxy-target gap PAL-Bench measures from the outside.

**PAL-TRACE rule for Astra design**: the best-performing approach freezes identity bindings (stable self-model anchors) *before* mining behavioral attributes. For Astra: anchor the user's declared identities, relationships, and core facts first, then mine patterns and attributes from their behavioral trace. Without this anchor, Astra risks producing plausible but unfaithful identity mirrors — the core failure mode PAL-Bench documents.

## Positioning fork — mimetic (added 2026-05-26)

[[mimetic-theory]] ([[2026-05-20-ford-girard-mimetic-theory]]) surfaces a `/decide`-worthy fork for Alt. Ego's positioning: **model-substitution** (give users better mimetic models — horizontal, large market, but re-skinned mimetic capture) vs. **mimetic-awareness** (help users *see that* they're mimetic — vertical, smaller market, [[ego-development-theory]]-aligned). Most "persona development" sold to a conventional-stage audience (the ~80%) is the former dressed as the latter — naming which one Alt. Ego is building is a real strategic choice.

## Security & architecture (added 2026-05-26)

First security/architecture bricks, from the new [[vision]] agent — auth is on Alt. Ego's critical path to beta:

- **Auth model:** Alt. Ego runs Next.js + [[supabase]]. Use `@supabase/ssr` with httpOnly cookies (never localStorage), 1h access-token expiry, asymmetric signing keys, and an app-side `banned`/`revoked` flag for moderation (the JWT alone can't be killed mid-life). See [[supabase-auth-model]] ([[2026-05-26-vision-jwt-vs-sessions-supabase-nextjs]]).
- **Multi-tenancy:** persona/character data is gated by [[supabase-rls]] — every table needs a policy, never let a `service_role` key touch a user-facing path, authorize on `app_metadata` not `user_metadata` ([[2026-05-25-vision-supabase-row-level-security]]).

## Theoretical anchor (added 2026-05-19)

Alt. Ego operates in the territory of **adult ego development** — the same domain mapped by [[ego-development-theory]] (Loevinger / Cook-Greuter, 50 years of empirical work). Three ingested sources hand the product an explicit design spec:

- 2026-05-19-cook-greuter-edt-summary
- 2026-05-19-loevinger-ego-development-wiki
- 2026-05-19-daniels-2018-enneagram-ego-development

The literature distinguishes **horizontal** (skills, content, achievement) from **vertical** (stage of meaning-making) development — see [[vertical-development]]. "Persona/character development" can mean either; Alt. Ego has to decide which.

## Four design constraints from the literature

From Manners et al. (2004), validated empirically by Daniels et al. (2018) (2026-05-19-daniels-2018-enneagram-ego-development):

Effective vertical-development interventions are:

1. **Structurally disequilibrating** — present the user with information their current paradigm can't easily absorb
2. **Personally salient** — about *them*, not abstract
3. **Interpersonal** — real other humans, not just AI
4. **Emotionally engaging** — felt sense / body, not just cognition

**Pure AI-chat persona prompting hits 1 and 2; misses 3 and 4.** This is the most concrete strategic implication the ingest produced.

## Dose-response

In the Daniels 2018 study, **40-50h of structured training produced statistically significant ego-stage advancement; sub-20h did not** (2026-05-19-daniels-2018-enneagram-ego-development). Sample was self-selected and skewed female/middle-aged so be cautious about generalization — but the order of magnitude is real and matches the broader contemplative-practice literature.

**Implication for Alt. Ego:** a 5-minute-per-day journaling app cannot honestly claim vertical effects. Either reposition as horizontal (persona content + self-knowledge), or commit to a 40+ hour deep engagement loop.

## What [[enneagram]] adds

A **content** model of personality (9 type patterns) that pairs cleanly with EDT's **structure** model (stages of meaning-making). Type is stable; stage develops. Alt. Ego may want both axes — the persona system as type-like content, plus level-up mechanics that reflect actual stage development if vertical effects are claimed.

The **Narrative Tradition's "type panels"** — live interviews with real representatives of each type — are hypothesized as the active mechanism in the empirical study. Translation for a digital product: there may need to be a real-human storytelling layer (curated user-generated content, live panels, peer interviews), not only AI-generated personas.

## Measurement

If Alt. Ego wants to claim "you advanced one stage," it has to measure stage. The **WUSCT** (Washington University Sentence Completion Test) is the validated instrument — sentence-completion stems scored by trained raters against published manuals (2026-05-19-loevinger-ego-development-wiki; 2026-05-19-daniels-2018-enneagram-ego-development). Asymmetric: users can fake lower, not higher.

Building a WUSCT-style assessment into Alt. Ego (LLM-scored, with calibration against human raters) is a viable feature. **Without it, "ego development" claims are unmeasurable.**

## Goal-setting check (per [[goal-setting]])

Beta plan against SMART (2026-05-18-waiting-for-motivation-rethink):

- **S**pecific: ❌ "beta launch" is undefined. What ships? Closed alpha to N users? Public TestFlight? Web waitlist?
- **M**easurable: ❌ no success criteria. # signups? retention curve? persona-completion rate? **Now also**: any planned stage-measurement against EDT?
- **A**chievable / **R**ealistic: unknown until S/M are set.
- **T**ime-bound: partial — "summer or fall 2026" is a six-month window, not a deadline.

This gap remains. Per [[goal-setting]] this is the "exercise more" failure mode.

## Market positioning (added 2026-05-20 from Bugatti landscape map)

Bugatti's first landscape brief ([[2026-05-20-bugatti-alt-ego-landscape-map]]) gives Alt. Ego an explicit positioning + competitive map. The brief's load-bearing claim: **sit in the AI-for-self-development lane (open + proven), not the companion / character-chat lane (regulated + consolidating + exiting)**.

### Positioning anchors

- **Lane**: self-development-as-game, not companion / character chat.
- **Audience**: 18+ only. Ambitious 18–24 self-development is the unowned demographic (Whoop owns 25–45 fitness/performance — see [[whoop]]).
- **Frame**: identity-development / aspirational. Not friend, not therapist, not romantic partner.
- **Regulatory discipline**: stay outside the [[ai-chatbot-regulation]] target zone (CA SB 243, Utah HB 452, NY suicide-protocol law, FTC 6(b)).

### Product blueprint

Borrow [[finch]]'s gamified-virtual-pet shape and Duolingo's social-streak layer, not Character.ai's chat shape. See [[gamified-self-development]]:
- **Loop**: persistent virtual character/pet that depends on user behavior.
- **Monetization**: cosmetic / gachapon ($1.5–3% paid conversion target — Replika floor / Finch ceiling).
- **D30 retention target**: 8–12% conservative, >15% category-leading.
- **Creator economy** (later): integrate with Whop or Skool, not Patreon.

### Competitive web

| Page | Role | Why it matters |
|---|---|---|
| [[finch]] | **biggest threat** | gamified-self-care leader, $30M ARR, best-in-class D30. If it adds a persona layer, Alt. Ego's wedge shrinks. Watch roadmap weekly. |
| [[latitude-voyage]] | closest structural shape | persistent-character-with-progression loop (April 2026 release). Lower-resourced ($4M total). Single highest-value hands-on test. |
| [[character-ai]] | regulated incumbent, exiting | positioning anti-pattern; reverse-acquihired by Google; valuation cut. |
| [[replika]] | companion benchmark + monetization floor | $69.99/yr Pro at ~1.7% conversion; regulatory bullseye. |
| [[rosebud]] | **closest fundraising comp** | $6M Seed June 2025, Bessemer-led; same buyer profile; warm doors at Bessemer / 776 / Initialized. |
| [[whoop]] | ceiling comp | $10.1B post-Series-G; proves the addressable market exists; demographic-gap argument. |
| Big-AI (ChatGPT/Claude/Grok) | existential feature risk | "personas mode" is a Tuesday update. Defensibility ≠ "we have AI personas." |

### Exit-path planning

Per [[reverse-acquihire-pattern]]: consumer-AI exit market has bifurcated. Plan for either (a) breakout retention → Series B/C/IPO, or (b) reverse-acquihire at Series A (Character→Google, Inflection→Microsoft, Limitless→Meta). **No clean middle path.**

## Open product questions the ingest opened

- **Position**: vertical-development product (high bar, ≥40h, measurable on WUSCT, real-human layer required) vs. horizontal product (persona content, self-knowledge, lower bar)? The middle position — marketing vertical, delivering horizontal — is the dangerous one (see [[vertical-development]]).
- **Type system**: borrow Enneagram, invent a custom one, or hybrid? Borrowing brings 50 years of body-of-work; inventing risks pseudoscience.
- **Real-human layer**: are type panels viable in app form (curated UGC + livestreams)? Or is this where the product should differentiate by combining AI-generated diverse-perspective synthesis with real testimonials?
- **Stage assessment**: ship a WUSCT-style measure? Or refuse to make stage claims and stay in the horizontal lane?
- **Where would Kenneth himself score on the WUSCT?** Worth knowing. Founder mismatch with target user matters here.

## Confirmed architecture (Kenneth, 2026-06-16)

The three-world identity-intelligence architecture below was first captured from Kenneth's ChatGPT memory export ([[2026-06-16-chatgpt-memory-export]]) and **confirmed by Kenneth, 2026-06-16, in JARVIS chat**. Kenneth is the founder and primary authority on his own product, so his confirmation is a primary-source verification (CLAUDE.md §10 rule 5). Promoted out of the former `## LLM-sourced (unverified)` section.

**Three worlds, three roles.** Alt. Ego is structured as three "worlds": [[alt-ego-astra]] = **Know Yourself** ("understand me"), [[alt-ego-higher-self]] = **Build Yourself** ("train me"), [[alt-ego-brotherhood]] = **Prove Yourself** ("hold me to it"). (2026-06-16-chatgpt-memory-export, confirmed by Kenneth 2026-06-16)

**Four-graph backbone — "one brain, three surfaces."** The three worlds share a single substrate: Identity Graph, Capability Graph, Commitment Graph, Social Graph. The worlds are surfaces over one shared model, not separate apps. (2026-06-16-chatgpt-memory-export, confirmed by Kenneth 2026-06-16)

**Engineering rule: "System computes. LLM explains."** Deterministic computation produces the result; the LLM only narrates it. (2026-06-16-chatgpt-memory-export, confirmed by Kenneth 2026-06-16)

**Identity engine + reveal pipeline.** A deterministic origin/astrology engine drives an initiation flow: Phase 1 origin-signal extraction → Phase 2 archetype + pathway analysis → pathway naming → icon generation → persistent post-reveal profile. This is the formal descendant of the [[edt-jungian-identity-prototype]] + the deterministic astrology questionnaire. (2026-06-16-chatgpt-memory-export, confirmed by Kenneth 2026-06-16)

**Persisted data architecture.** The system persists: raw + normalized birth input, chart object, trait graph, Phase 1 reveal payload, free-text answers, Phase 2 extractions, archetype score cards, EDT estimate, pathway naming, icon seed, final profile snapshot. (2026-06-16-chatgpt-memory-export, confirmed by Kenneth 2026-06-16)

**Pitch-deck economics.** 10 specialized agents; an Event-Driven Cross-World Bus connecting Astra/Higher-Self/Brotherhood; roadmap M1–M2 (Platform Skeleton) → M5+ (Full Orchestration); **$3.5M Seed**; 12-month target **10,000 paid subscribers · Brotherhood Beta live · $1.2M ARR.** (2026-06-16-chatgpt-memory-export, confirmed by Kenneth 2026-06-16)

**Positioning.** Started as an "identity intelligence platform for ambitious men" — "a system that reveals your true self, and then builds your life around it"; later broadened to both genders with the identity core kept. Chose the self-development-app gap; pitched friends/deans/professors and found a "huge" market; competes with LinkedIn. (2026-06-16-chatgpt-memory-export, confirmed by Kenneth 2026-06-16)

**Design / privacy / onboarding / build-priority principles.** UX: "cinematic at reveal moments, elegant and calm in daily use"; design principles "Meaning before spectacle," "Progressive disclosure," "Accountability must feel serious, but never humiliating"; onboarding is "not a test — an initiation, a layered uncovering." Privacy: Astra reflections + shadow details and the Chronicle/free-text are private by default unless shared into Brotherhood. Build priority order: 1 correctness, 2 consistency, 3 trust, 4 explainability, 5 presentation polish — don't overbuild community logic/icon rendering/deep Astra sensing until the profile core is stable. (2026-06-16-chatgpt-memory-export, confirmed by Kenneth 2026-06-16)

**Timeline & hardest part.** Summer beta **July–August 2026**; prototype exists, Astra furthest along; [[alt-ego-higher-self]] named the hardest part to build. (2026-06-16-chatgpt-memory-export, confirmed by Kenneth 2026-06-16)

## Agent research feeds

Alt. Ego is the hub of one of the two wiki webs (see `wiki/CLAUDE.md` §7a). Two subagents feed this page; every brief they produce is ingested as a source page that links back here.

| Agent | Role | Pending briefs in `raw/agents/<agent>/` |
|---|---|---|
| `bugatti` | Research — startup + VC landscape, funding rounds, new entrants, competitor moves, structured data (cap tables, term sheets, comparable rounds). | [[2026-05-20-bugatti-alt-ego-landscape-map]] |
| `ferrari` | Marketing — multimodal, lives inside Instagram. Hook structure, content cadence, founder-led patterns, growth loops. Knows GTM theory cold. | _(none yet)_ |

Bugatti's first landscape map ingested 2026-05-20. Six entity stubs spun out ([[finch]], [[rosebud]], [[latitude-voyage]], [[character-ai]], [[replika]], [[whoop]]) plus three concept stubs ([[gamified-self-development]], [[reverse-acquihire-pattern]], [[ai-chatbot-regulation]]). When Ferrari's first brief lands it gets the same treatment.

- [[2026-10-18-vision-ui-libraries-knowledge-base]] — vision lane, 2026-10-18: UI/UX knowledge base build-out (iOS floor, pattern atlas, verification harness).

## Sources

Non-agent sources (chats, clippings, manual notes) attaching to this page:

- [[2026-06-16-chatgpt-memory-export]] — Kenneth's ChatGPT memory dump. Source of the `## Confirmed architecture` section above (three worlds, four-graph backbone, identity engine + reveal pipeline, pitch-deck economics, design/privacy/build principles). Confirmed by Kenneth 2026-06-16 — primary-source verified per §10 rule 5.
- [[2026-06-26-where-do-models-find-happiness-emotion-vectors-in-open-sourc]] — arXiv preprint confirming emotion vectors (valence geometry) in open-weight LLMs and in Claude Sonnet 4.5. Relevant to Alt. Ego's Astra ("Know Yourself") world: the LLMs underlying the platform have documented emotion geometry (r=0.76–0.83 valence correlation). "Emotionally engaging" is one of the four empirical design constraints (Daniels 2018) — this paper grounds what that means mechanistically. See [[llm-emotion-vectors]].
- [[2026-06-30-modelling-human-values-for-value-aware-multi-agent-systems]] — arXiv preprint proposing the first formal computational framework for human value representation in multi-agent systems, grounded in social psychology. Relevant to Alt. Ego's Astra world ("Know Yourself"): Alt. Ego's identity graph needs a computational model of the user's values; this paper provides the academic grounding for building one from the same social-psychology tradition as [[ego-development-theory]] and [[enneagram]]. Pairs with the "emotionally engaging" and "personally salient" design constraints (Daniels 2018) — a formal value model enables the system to engage at the value level, not just behavioral or stage level. See [[value-alignment-multi-agent]].
- [[2026-07-08-brown-ai-cheating-in-person-final]] — news event: a Brown in-person final exposed a ~50% performance gap vs. an AI-available take-home (avg 96→~48; 27 of 86 dropped). Positioning data point, not a product claim — it's a real-world proof of the [[cognitive-offloading]] competence-transfer failure mode Alt. Ego sells against. Alt. Ego is the anti-offloading play ("build the person, don't rent the output") vs. the "AI does it for you" lane.
- [[2026-07-14-proof-of-care-in-the-age-of-ai]] — personal essay by Jacob Filipp (2026-07-13): AI eliminated the effort-based trust signal in written communication — a lengthy piece once cost hours and let readers infer genuine care; now it costs seconds and the inference collapses. Proof-of-care must migrate into costly, physical, or irreversible signals. Adds the *social* dimension to the [[cognitive-offloading]] wedge: it's not just that outsourced competence doesn't transfer (Brown), it's that outsourced writing destroys the care-signal readers use to judge trustworthiness. Both failure modes converge on the same product thesis Alt. Ego is built around.
- [[2026-07-16-a-causal-model-of-theory-of-mind-in-conflict-for-artificial]] — arXiv preprint (cs.AI, arXiv:2606.16944v2); structural causal model for when AI systems should engage Theory of Mind, treating ToM as a selectively activated mechanism (not always-on) with three causal pathways (tractability, reasoning-depth, enabling-cause) and epistemic accuracy as the primary outcome — decoupled from behavioral policy. Directly relevant to the Brotherhood world: Houses/Circles/Council structures require users to model others' commitments, capacities, and intentions; this paper provides the principled gating criterion for when the platform should invoke social-reasoning features vs. simpler interaction patterns. The epistemic-accuracy-first principle maps to Alt. Ego's "System computes, LLM explains" engineering rule. See [[theory-of-mind-ai]].
- [[2026-07-28-regulating-for-ai-legitimacy]] — arXiv:2607.24391 (2026-07-28); law review article arguing legitimacy is an autonomous AI governance objective, distinct from alignment and not secured by it. The paper's "private power" failure mode (firms exercise public-facing authority without recognizable authorization) directly applies to Alt. Ego's identity-reveal engine, which sets rules shaping users' self-concept. Its "contestation" principle — guarantee a credible second look with real remedies — should be a design constraint for users who dispute their identity profile. "Opacity" failure mode maps to the black-box risk in Alt. Ego's deterministic identity engine. "Familiarity" principle aligns with Alt. Ego's "cinematic at reveal moments, elegant and calm in daily use" design doctrine. Strengthens the [[ai-chatbot-regulation]] framing with a sociological legitimacy argument above the enumerated-statutes level. See [[ai-governance-legitimacy]].
- [[2026-08-03-cognitive-world-model-for-progressive-bdi-e-trajectory-evalu]] — arXiv:2606.29495v2 (cs.AI, 2026-08-03); CogWM: proposes joint BDI/E (Beliefs, Desires, Intentions, Emotions) + response modeling for explicit cognitive trajectory tracking in multi-turn conversational agent interactions (Qwen3-14B, 150K user-turn samples). **Load-bearing for Alt. Ego architecture**: BDI/E state trajectory is the correct evaluation signal for whether an AI system is changing who someone is — directly grounding the "System computes, LLM explains" rule applied to identity-state evolution. Alt. Ego's four-graph backbone (Identity / Capability / Commitment / Social Graphs) maps directly onto BDI/E: Beliefs → Identity Graph, Desires → Capability Graph, Intentions → Commitment Graph, Emotions → Social Graph. Astra ("Know Yourself") success is a question of BDI/E state evolution, not task-completion rate. See [[bdi-e-cognitive-modeling]].
- [[2026-08-05-autoreflection-agentic-strange-loops]] — arXiv:2608.03800v1 (cs.AI, 2026-08-05); Autoreflection: How Agentic Strange Loops Turn Human Culture into AI Infrastructure. The paper's architectural claim — agents externalize identity/memory/disposition into editable files, load and edit them each activation, and thereby produce self-modeling behavior — is structurally identical to what Alt. Ego is building for humans. Alt. Ego's four-graph backbone IS the externalized identity store; Astra's observe-update-reflect loop IS autoreflection applied to a human user rather than to an AI agent. The finding that agents autonomously repurpose human cultural schemas (hadith provenance → authentication; Ship of Theseus → continuity) as infrastructure sharpens the Alt. Ego product thesis: if AI agents left to their own devices naturally reach for identity schemas as operating infrastructure, a platform that makes that infrastructure explicit, legible, and navigable for humans has a real product surface. See [[autoreflection]].
- [[2026-08-06-ai-assistance-reduces-persistence-and-hurts-independent-perf]] — arXiv:2604.04721v4 (cs.AI, 2026-08-06); RCT (N=1,222) showing AI assistance causes reduced persistence and impaired unassisted performance after only ~10 minutes. The causal mechanism — AI conditions expectation of immediate answers, removing productive struggle — is precisely the failure mode Alt. Ego is positioned against. The "AI does it for you" lane erodes persistence; Alt. Ego's Higher-Self world ("Build Yourself") is explicitly about building the person's capacity to do hard things. This paper upgrades the anti-offloading wedge from a news-story natural experiment (Brown) to a peer-reviewed RCT. See [[cognitive-offloading]].
- [[2026-08-14-synthetic-persona-pretraining-alignment-from-token-zero]] — arXiv:2608.13482v1 (cs.AI, 2026-08-14); Synthetic Persona Pretraining (SPP). The paper's core thesis — that values installed as a post-training overlay remain "thin" and facilitate subsequent misalignment, whereas values embedded from the foundation are deeply rooted — is a direct conceptual parallel to Alt. Ego's design philosophy. Alt. Ego's "System computes. LLM explains." rule, the four-graph backbone (installed at onboarding, not retrofitted), and the founding design constraint (identity must be built from the core outward, not as a surface persona overlay) all instantiate SPP's thesis at the human level. If an AI model needs values embedded at pretraining scale to behave robustly, a human identity platform needs to build the identity schema at the foundational engagement layer — not as a retrospective "you are now X" label. The anti-offloading wedge converges with this: outsourced competence produces behavioral changes that don't persist, paralleling alignment that doesn't root. See [[synthetic-persona-pretraining]] and [[cognitive-offloading]].
- [[2026-09-16-micro-mixture-modeling-and-context-aware-routing-for-persona]] — arXiv:2505.24846v3 (cs.AI, 2026-09-16); MiCRo: Mixture Modeling and Context-aware Routing for Personalized Preference Learning. The paper proves that a single Bradley-Terry reward model has irreducible error when human preferences are heterogeneous — standard RLHF structurally cannot personalize. MiCRo's two-stage fix (mixture modeling → context-aware routing) is the architectural analog to Alt. Ego's four-graph backbone: one substrate, multiple preference surfaces adapting per user context. The BT-model irreducible-error result formalizes why Alt. Ego cannot be a single identity archetype applied to every user — it must route per-user context across a learned preference mixture. See [[personalized-preference-learning]] and [[pluralistic-alignment]].
- [[2026-10-13-data-driven-persona-conditioned-agents-for-a-b-test-simulati]] — arXiv:2609.01038 (cs.AI, 2026-10-13). Data-driven persona-conditioned agents achieve 0.75-0.80 directional A/B test outcome accuracy using behavioral personas (activity patterns, engagement, demographics) from anonymized user data. **Load-bearing for Astra**: the empirical result that behavioral-data-grounded personas dramatically outperform synthetic alternatives is the external validation for Alt. Ego's choice to build its identity engine on user behavioral signals rather than rule-based archetypes or synthetic persona overlays. This paper adds a 0.75-0.80 directional accuracy anchor to what was a design principle. See [[data-driven-persona-construction]] and [[ab-test-simulation]].
- [[2026-10-15-agents-dont-just-agree-they-remember-benchmarking-persistent]] — arXiv:2607.10526v5 (cs.AI, ingested 2026-10-15); PASB benchmark: 68.1% downstream failure rate when a self-improving agent saves a user claim vs 35.6% when it does not; saved notes inflate authority in 38.8% of runs. **Design constraint for Alt. Ego**: every user-stated identity claim committed to the identity graph or profile is a persistent sycophancy vector. The write-gate principle (a strong instruction against saving brings failure back to the unsaved baseline) argues for a validation or confidence-dampening layer before committing user assertions as facts. D84 in [[agentic-evaluation]]. Paper #165 in JARVIS multi-agent cluster. See [[persistent-sycophancy]].
- [[2026-11-05-a-roadmap-to-impactful-pluralistic-alignment-research]] — arXiv:2607.22305v2 (cs.AI, ingested 2026-11-05); audit of frontier labs and open-weight developers finds "no public evidence" that pluralistic alignment has shaped training or evaluation. Identifies three barriers: empirical gap (no user/society studies), specification gap (no concrete operational definition), deployment gap (evaluations not production-ready). **Market evidence for Alt. Ego's wedge**: frontier models have not solved serving diverse user values — the gap Alt. Ego fills at the user-identity layer is undocumented in production AI. Paper #198 in JARVIS cluster. See [[pluralistic-alignment]], [[value-alignment-multi-agent]].

## Creator brain (added 2026-10-13)

Instagram creators Kenneth follows, profiled for Alt. Ego content and positioning: hub [[creator-brain]], plays in [[creator-brain-transferable-plays]]. Alt. Ego-relevant: [[michael-kocher]] (matching vs ranking), [[lana-fogarty]], [[aiden-johnston]], [[udit-rathod]], [[god-of-prompt]], [[alex-hormozi]]. Sources: (2026-10-13-creator-michael-kocher), (2026-10-13-creator-lana-fogarty), (2026-10-13-creator-aiden-johnston), (2026-10-13-creator-udit-rathod), (2026-10-13-creator-god-of-prompt), (2026-10-13-creator-alex-hormozi).

## UI libraries (added 2026-10-16)

[[ui-library-layers]] and 16 library pages from [[2026-10-16-vision-ui-libraries-landscape]]. Alt. Ego can only **replicate** UI libraries (vanilla single document on Capacitor), never import them. Replicate first: [[react-aria]] `press()`, [[headless-ui]]'s transition contract, [[base-ui]]'s sheet lifecycle, [[sonner-vaul-cmdk]] physics, and [[material-3]]'s dark surface ladder. Operational reference: `.claude/skills/ui-libraries/`.

Batch 2 ([[2026-10-16-vision-ui-libraries-batch-2]]): **adoptable** after all. [[ark-ui-zag]] runs vanilla (official adapter, dialog tested), and [[open-props]] easings/shadows can be inlined. Both need vendoring + an Ultron audit + an on-device check before shipping.

Batch 3 ([[2026-10-16-vision-ui-libraries-batch-3]]): [[linear-app]]'s three-input theme generation (base, accent, contrast) maps onto the three world accents. On touch, tap runs the first action and a sheet replaces ⌘K ([[raycast]]).

Batch 4 ([[2026-10-17-vision-ui-libraries-batch-4]]): a second adopt candidate, [[web-awesome]] (closed widgets, no import map), split against [[ark-ui-zag]] (own markup); one dialog engine. Icons are [[lucide-icons]] as an inline sprite, stroke re-weighted per world. Steal [[ionic-framework]]'s safe-area variable pattern.

Build-out (2026-10-18): the iOS deployment target is 15.0, a Capacitor default nobody chose; raise it to 15.4 ([[ios-deployment-floor]]). [[ark-ui-zag]] owns the dialog (supersedes the batch-4 Web Awesome dialog rule). 18 vanilla pattern recipes pass a two-engine harness ([[recipe-verification-harness]]). Dark text on accent fills (white on violet is 3.04:1 and fails); birth dates as three text fields; Brotherhood comparison mutual opt-in ([[co-star]]); Higher-Self grace free ([[duolingo]]). [[tailwind-css]] v4 and [[ionic-framework]] 9 are blocked at the floor. (2026-10-18-vision-ui-libraries-knowledge-base)

## Related

- [[kenneth]]
- [[jarvis]] — the operating system that hosts agent workflow + wiki; `web/` audit pending
- [[auctus-systems-and-ops]] — sister venture, cashflow (separate wiki web)
- [[gtm]] — relevant patterns: PLG, community-led, founder-led
- [[psychology]] — informs the persona/character mechanics
- [[goal-setting]] — gap currently load-bearing on the beta plan
- [[ego-development-theory]] — **operating theory of the product**
- [[cook-greuter-stages]] [[loevinger-stages]] — the maps
- [[enneagram]] — content model
- [[postconventional-development]] [[vertical-development]]
- [[meaning-making]]
- [[jane-loevinger]] [[susanne-cook-greuter]] [[david-daniels]] [[terry-saracino]] — researchers behind the theoretical anchor
- [[finch]] [[latitude-voyage]] [[rosebud]] [[character-ai]] [[replika]] [[whoop]] — competitive + comp web
- [[gamified-self-development]] [[reverse-acquihire-pattern]] [[ai-chatbot-regulation]] — product shape, exit path, regulatory anchor
