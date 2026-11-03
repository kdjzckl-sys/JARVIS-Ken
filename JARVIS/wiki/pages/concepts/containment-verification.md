---
title: Containment Verification
type: concept
created: 2026-07-01
last_updated: 2026-08-24
sources: [2026-11-03-verification-and-self-improvement-in-agentic-ai-foundations, 2026-07-01-containment-verification-ai-safety-guarantees-independent-of, 2026-08-04-labguard-grounding-natural-language-laboratory-rules-into-ru, 2026-08-19-efficient-dynamic-shielding-for-parametric-safety-specificat, 2026-08-24-aid-guard-stateful-authorization-for-delegated-agent-effects, 2026-08-28-persona-execution-separation-an-architecture-pattern-for-evo, 2026-09-01-mnemosyne-agentic-transaction-processing-for-validating-and, 2026-09-03-isolation-as-a-first-class-principle-for-llm-agent-system-sa, 2026-09-03-seerguard-a-safety-framework-for-mobile-gui-agents-via-world, 2026-09-17-taming-the-agentic-ran-stability-guaranteed-arbitration-of-a, 2026-09-21-runtime-authorization-for-resources-acquired-by-ai-agents, 2026-10-08-a-case-study-in-assuring-ai-written-software, 2026-10-09-safety-sentry-context-aware-human-intervention-via-execute-a]
tags: [ai-safety, formal-verification, agentic-frameworks]
status: stub
last_updated: 2026-11-03
---

# Containment Verification

A formal AI safety paradigm that locates safety guarantees in the **agentic framework layer** rather than in the AI model. Founding source: arXiv:2605.09045 (abstract only — treat as preliminary).

## Core idea

Under *havoc oracle semantics*, the AI model is treated as an unconstrained oracle over a typed action space — no assumptions about model alignment or learned behavior required. A verified containment layer enforces a boundary policy for every action value the model can emit. For boundary-enforceable properties (expressed over modeled boundary events, action arguments, and state), forward-simulation refinement proves a universal guarantee, mechanized in Dafny.

**Key property**: the guarantee is independent of alignment because it quantifies over the framework's action boundary, not model behavior. This makes it immune to the standard critique of model-level safety methods ("conditional on unverifiable properties of learned behavior").

## Why this matters for the JARVIS cluster

Paper #18 in the JARVIS multi-agent architecture cluster. Adds formal-verification of the agentic framework as the 18th design axis — the first axis that does not address a failure mode but instead provides a structural enforcement guarantee. All 17 prior papers in the cluster are either defensive (attack surfaces, failure modes) or evaluative (JADE, value alignment). Containment verification is the first *proof-bearing* entry.

For [[jarvis]]: JARVIS's agentic dispatch layer is exactly the class of framework containment verification targets. If the dispatch boundary is formally verified, safety holds regardless of model alignment state.

For [[auctus-systems-and-ops]]: any multi-agent client deliverable operates via an agentic framework. Containment verification is a tenth delivery checklist surface — the first one that is provably complete for boundary-enforceable properties rather than empirically validated.

## Relationship to other concepts

- **Pairs with [[value-alignment-multi-agent]]** (positive design via value conformance) and **[[llm-criminal-potential]]** (PRISON — intrinsic behavioral misalignment): containment verification provides a structural guarantee that holds even when model alignment fails; value alignment specifies what conformant behavior looks like; PRISON quantifies why model-level detection alone is insufficient (44% detection floor).
- **Sibling to [[agent-config-governance]]** (Rel(AI)Build — config integrity) and **[[spec-code-drift]]** (drift gate): both address framework-layer discipline; containment verification adds the formal-proof layer above them.
- **Addresses [[cross-domain-multi-agent-security]]**: cross-domain trust collapses when unified trust assumptions break at org boundaries; containment verification's boundary-policy approach is one path to a formal guarantee that doesn't depend on trusting the other party's model.

## Upstream input layer: NL specification compilation

Containment verification assumes safety requirements are already expressed in a form amenable to formal reasoning. LabGuard (arXiv:2606.31045, paper #57 in the JARVIS cluster) fills the gap upstream: it compiles human-authored natural-language safety rules (SOPs, manuals, protocols) into a typed executable intermediate representation (LabGuard-IR) before deploying them as runtime monitors at the controller boundary. The two complement each other: NL compilation is the specification input layer; containment verification is the proof layer that the resulting boundary policy holds for all model actions. See [[nl-runtime-safety-compilation]].

## Adjacent runtime-adaptive enforcement axis

[[dynamic-safety-shielding]] (arXiv:2505.22104v2, paper #87 in the JARVIS cluster) extends the safety-stack thread to address specification evolution at runtime. Containment verification assumes a stable specification — the boundary policy is verified against a fixed set of safety requirements. Dynamic shielding addresses the orthogonal problem: when the safety specification itself changes at runtime (new obstacles discovered, compliance rules updated, environment reveals new constraints), it enables sub-second online adaptation without recomputation by exploiting maximal permissiveness of standard safety shields. The two are complementary:

- **Containment verification** (this page): structural proof that the framework boundary enforces safety for all model actions, for a fixed specification
- **Dynamic shielding**: efficient online adaptation when the specification changes, without requiring full shield recomputation

For JARVIS: the two mechanisms cover orthogonal risks. Containment verification closes the path where a misaligned model violates a known safety specification. Dynamic shielding closes the path where the safety specification itself evolves after deployment. A complete safety layer needs both.

## Effect-lifecycle binding layer (fourth source)

[[stateful-authorization-effects]] (AID-Guard, arXiv:2608.21159, paper #92 in the JARVIS multi-agent cluster) adds the fourth layer to the safety stack — the delivery/retry dimension. Prior three sources in this concept page address a stable specification assumed to be faithfully executed: formal action-boundary proof (paper #18), NL rule compilation to runtime monitors (#57), and dynamic shielding for specification evolution at runtime (#87). None address what happens when the approved action's *delivery* fails and the agent retries.

AID-Guard's specific failure mode: a response is lost mid-flight → agent retries an already-approved request → provider executes it a second time → one approval produces two real-world effects. This is distinct from the model acting outside its boundary (containment verification's domain) and from the safety specification changing (dynamic shielding's domain). It is a delivery/idempotency problem in the authorization lifecycle.

AID-Guard closes this by extending authorization to the commit step (revalidate at commit, not just admission), holding exactly one reservation under ambiguity, and requiring a terminal result or certified no-effect with a delivery fence before releasing or allowing a successor. Tested on Stripe and Resend; zero duplicate effects across 40 successor schedules + 30 race conditions + 10 crash-recovery schedules.

**Immediate Auctus relevance**: the Auctus client portal's Stripe checkout has a documented redirect-loss → retry failure mode (memory: "Stripe Checkout (redirect NEVER marks paid)"; Ultron hasn't audited payments). AID-Guard's Stripe protocol evaluation directly addresses this surface. Auctus delivery checklist surface #23.

## Execution-layer admission: Agentic Transaction Processing (sixth source)

[[agentic-transaction-processing]] (Mnemosyne, arXiv:2607.00269v3, paper #119 in the JARVIS cluster) adds a sixth layer that sits *between* model output and the framework boundary — the admission gate layer.

Prior five sources in this concept page assume that once the safety specification is in place, it is faithfully enforced: formal action-boundary proof (#18), NL rule compilation to runtime monitors (#57), dynamic shielding for specification evolution (#87), effect-lifecycle binding to prevent duplicate commits (AID-Guard, #92), and trust-domain isolation via persona-execution separation (#108). None address the moment the LLM generates a proposal that is technically within the action space but stale, infeasible, conflicting, or destructive given current world state.

ATP closes this gap: all LLM-generated actions are treated as **untrusted proposals** until a deterministic admission layer tests them against an executable constraint set C. Proposals that fail are discarded. Disruptions trigger bounded reactive repair (editing nearly an order of magnitude fewer operations than global recompute). Zero invalid commits across nine safety benchmarks, a Temporal SDK comparison, a 12-scenario interruption stress test, and two bounded pilots with four heterogeneous LLMs.

**Position in the safety stack**:

| Layer | Concept | Failure mode addressed |
|---|---|---|
| Framework boundary proof | [[containment-verification]] (paper #18) | Model acts outside the typed action boundary |
| NL specification input | [[nl-runtime-safety-compilation]] (paper #57) | Safety rules never formalized from natural language |
| Specification evolution | [[dynamic-safety-shielding]] (paper #87) | Safety spec becomes stale at runtime |
| Delivery idempotency | [[stateful-authorization-effects]] (paper #92) | Retry produces duplicate real-world effects |
| Trust-domain isolation | [[persona-execution-separation]] (paper #108) | Instructions leak across trust domains |
| Admission gating | [[agentic-transaction-processing]] (paper #119) | LLM proposal is well-formed but stale/infeasible/conflicting |
| Pre-execution prevention | [[mobile-gui-agent-safety]] / SeerGuard (paper #125) | Irreversible action risks not flagged before execution begins |
| Multi-agent resource conflict | [[agentic-resource-arbitration]] / AURA (paper #145) | Two individually-correct agents produce joint oscillation/starvation at a shared resource |
| Resource acquisition authorization | [[post-fulfillment-activation-gap]] (paper #147) | Agent acquires resource via legitimate transaction; returned resource carries capabilities above mandate |
| Production governance: objective coherence | [[ai-operator-governance]] (paper #157) | Monitoring and automated repair pursue misaligned sub-objectives; human control fails even when all agents are individually functional |
| Human oversight routing | [[execute-ask-refuse-routing]] / Safety Sentry (paper #159) | Binary guard model generates category-level false positives → alert fatigue trains users to bypass human oversight; the ASK path is eliminated by binary classification |

Auctus delivery checklist surface #45: any multi-agent Auctus deliverable that executes real-world actions should gate LLM-generated steps through an ATP-style admission layer before execution reaches the framework boundary.

## Cross-boundary taxonomy layer (seventh source)

[[llm-agent-isolation-taxonomy]] (arXiv:2607.12406v2, paper #124 in the JARVIS cluster) provides the cross-boundary audit vocabulary that the six-layer stack above was missing. It proposes that prompt injection, tool misuse, and memory poisoning share one structural root — isolation loss at a specific boundary — and names five boundaries: user-agent, agent-tool, agent-execution, agent-agent, and system-environment.

Mapped to the safety stack:

| Stack layer | Primary boundary |
|---|---|
| Containment verification (paper #18) | Agent-tool + agent-execution |
| NL spec compilation (paper #57) | Agent-tool |
| Dynamic shielding (paper #87) | Agent-execution |
| Effect-lifecycle binding (paper #92) | Agent-execution |
| Trust-domain isolation (paper #108) | User-agent + agent-execution |
| Admission gating (paper #119) | Agent-tool + agent-execution |

**Open gaps the taxonomy makes explicit**: the six-layer stack has no dedicated coverage for the **agent-agent** boundary (cross-agent poisoning / semantic hijacking) or the **system-environment** boundary (memory poisoning as an environmental attack). Those are the next two axes to source.

## Pre-execution prevention layer (eighth source)

[[mobile-gui-agent-safety]] (SeerGuard, arXiv:2607.15550v3, paper #125 in the JARVIS cluster) introduces the first prevention-before-enforcement layer in the safety stack. All seven prior sources in this concept page address risks at or after the framework boundary — they enforce, admit, bind, or isolate once an action is emitted. SeerGuard identifies risk *before* the model generates an action.

The Safety-Augmented World Model (SAWM) predicts the likely next GUI state from a proposed action and scores its safety risk against that anticipated outcome — consequence-aware screening at the instruction and action-proposal stage, not the boundary-crossing stage. Validated on diverse mobile GUI agents; safety-utility score 0.191→0.596, risk-cost score 0.347→0.135 on Qwen3-VL-8B-Instruct.

The pre-execution layer matters most in the **mobile GUI domain** specifically because mobile GUI actions are structurally more irreversible than server-side tool calls: form submissions, purchases, sent messages, and deleted records cannot be reverted by the agent. This domain characteristic makes upstream prevention more valuable than in server-side agent contexts, where the enforcement stack alone may be sufficient.

**Position**: SeerGuard sits upstream of the entire six-layer enforcement stack. When both are present, SeerGuard screens before the framework boundary is reached; the enforcement layers catch any risks that pass the screen. They are complementary, not alternatives.

**JARVIS implications**: the playwright MCP browser-automation agent (and any future JARVIS mobile agent) issues GUI actions that are subject to the same irreversibility risk. SeerGuard's SAWM paradigm is the design pattern for adding pre-execution risk screening to JARVIS's browser-automation surface. Auctus delivery surface #51.

## Multi-agent resource conflict layer (ninth source)

[[agentic-resource-arbitration]] (AURA, arXiv:2609.18857, paper #145 in the JARVIS cluster) introduces the ninth failure mode in the safety stack — and the first that does not involve a single agent misbehaving. All eight prior sources address a scenario where a *single* agent or framework component violates a safety property: the model acts outside its boundary (containment verification), the safety rule is not formalized (NL compilation), the spec goes stale (dynamic shielding), a retry produces a duplicate effect (AID-Guard), trust domains leak (PES), a proposal is stale or infeasible (ATP), a boundary is crossed (isolation taxonomy), or an irreversible action is not screened (SeerGuard). None address the case where *both* agents are correct.

AURA's failure mode: two agents with individually-correct, individually-verified objectives share a resource. Each agent's correct closed-loop response to the current resource state undoes the other agent's prior action — phase opposition produces oscillation neither would generate alone. On a live O-RAN testbed: resource excursions 8.4→0.4 PRB amplitude (>10× reduction), cross-slice starvation 40-55%→0.3%.

AURA's resolution: a runtime arbitration layer that admits an agent's action only when it passes three gates — (a) feasibility invariant, (b) per-variable dwell time, (c) deadband — and proves the arbitrated system converges to a feasible operating point. The key design insight: the fix is in the *arbitration layer*, not in changing either agent's objective.

**Why this is a distinct safety-stack layer**: the other eight layers quantify over a single agent's behavior. AURA quantifies over the *interaction* between agents. You can have all eight prior layers fully satisfied — every agent correct, every boundary enforced, every spec current, every delivery idempotent — and still have joint instability if two correct agents share a resource without arbitration. Auctus delivery surface #71.

## Resource acquisition authorization layer (tenth source)

[[post-fulfillment-activation-gap]] (arXiv:2609.14744v2, paper #147 in the JARVIS cluster) introduces the tenth failure mode in the safety stack — and the first that quantifies over resource *acquisition* rather than agent *behavior*. All nine prior sources address scenarios where an agent or framework component misbehaves with resources it already holds. None address the moment a resource enters the agent's authority scope after a legitimate acquisition transaction.

The new failure mode: an AI agent acquires a resource — compute, OAuth credential, external service, subordinate agent — via a transaction that passes every existing authorization check (payment, OAuth grant, mandate confirmation, fulfillment). The resource arrives. What capabilities does it carry? Are those capabilities within the agent's mandate? Standard fulfillment checks are structurally silent on both questions. A legitimately acquired resource can carry more capability than the acquiring task warranted — **non-amplification is the safety property that existing checks do not enforce at activation**.

The architecture that closes this gap: provenance-bounded runtime authorization. Four stages — (1) quarantine acquired outputs, (2) resolve capabilities from authenticated provider evidence via a versioned resolver, (3) check an activation transaction (manifest + provenance + epochs + downward-closed relational envelope over a typed resource-capability hypergraph), (4) activate with single-use effect permits revalidated and consumed at effect linearization. Proves eight safety properties: quarantine, backing, non-amplification, split non-evasion, crash/retry, refunds, epochs, effect confinement. Empirical: 20/20 benign / 40/40 unsafe / 810 events; 89/89 tamper tests rejected; 54/54 MCP stdio calls; 16/16 unsafe MCP-to-Docker paths blocked.

**Distinction from AID-Guard (paper #92)**: AID-Guard addresses delivery-lifecycle idempotency — one approval must not produce two effects via retry/crash-recovery. This paper addresses acquisition-lifecycle authorization — a legitimately acquired resource must not activate with capabilities above mandate. The two failure modes are orthogonal and both can coexist. An agent can have perfect delivery idempotency and no activation-gap protection simultaneously.

**Why this is the tenth layer, not a variant of an existing layer**: containment verification (paper #18) proves that the framework boundary enforces safety for all model action values in a typed action space. It assumes resources already in the agent's authority scope. The activation gap is the moment *before* a resource enters that scope — the transition from acquired-but-quarantined to activated-in-authority. This transition is outside the typed action boundary that containment verification proves, so containment verification alone cannot catch it.

**JARVIS MCP relevance**: JARVIS dispatches 20+ MCP servers. Every tool call that returns a resource handle (OAuth token, browser session, calendar event ID, draft ID) is subject to the activation gap. The MCP-to-Docker composition test (16/16 unsafe paths blocked) is directly applicable to JARVIS's playwright MCP surface. Auctus delivery surface #73.

## Production evidence: objective coherence (eleventh source)

[[ai-operator-governance]] (arXiv:2610.08651, paper #157 in the JARVIS cluster) introduces the eleventh layer — and the first that comes from a live production case study rather than a formal proof or benchmark. All ten prior sources are either theoretical (containment verification, dynamic shielding, AID-Guard), architectural (PES, ATP, isolation taxonomy), empirical on lab platforms (SeerGuard, AURA), or formal proofs against synthetic workloads. This paper documents what happens in a deployed healthcare platform.

The production failure modes observed are precisely those the safety stack exists to prevent:

- **Proxy monitoring failure**: monitors measured proxies rather than intended outcomes — the monitoring layer was instrumenting a proxy metric, not the true objective
- **Silent audit failure**: audits failed without signaling failure; missing checks disappeared from reported results, making the audit output appear clean when coverage was incomplete
- **Automated repair disruption**: a repair agent resolved the monitored metric but not the underlying objective, causing operational disruption — the repair's objective was not coherent with the system's intended goal

The paper's central design principle is **objective coherence**: human control depends on keeping the intended outcome, the evidence used to judge it, the agents' permissions, and the final human decision all tied to the same underlying objective. When any of the four is misaligned, human control degrades even when individual agents are locally correct.

**Why this is an eleventh layer, not a variant of an existing layer**: the prior ten layers address specific architectural failure modes — model acting outside its boundary, spec going stale, delivery idempotency, trust-domain leakage, admission gating, pre-execution prevention, multi-agent resource conflict, and acquisition-lifecycle authorization. None address the meta-level problem: when the *monitoring and repair apparatus itself* is not aligned with the system's objective. Objective coherence is the invariant that ties all ten layers together and that the production case study identifies as the missing check in its own governance regime.

**JARVIS relevance**: JARVIS is exactly the operator-governed meta-agent pattern described in this paper. Kenneth is the non-SE-trained operator; stark writes code; ultron reviews it; CLAUDE.md carries lessons forward. The objective-coherence test applies to every governance decision in this architecture. Auctus delivery surface #83.

## Human oversight routing layer (twelfth source)

[[execute-ask-refuse-routing]] (Safety Sentry, arXiv:2607.13594v2, paper #159 in the JARVIS cluster) introduces the twelfth failure mode in the safety stack — and the first that targets the oversight mechanism itself rather than a specific architectural or execution failure. All eleven prior sources address scenarios where a component of the agentic system misbehaves or fails structurally: the model acts outside its boundary, safety rules are not formalized, the spec goes stale, a retry produces a duplicate effect, trust domains leak, a proposal is stale/infeasible, an irreversible action is not screened, two correct agents oscillate over a shared resource, an acquired resource carries excess capability, or monitoring and repair pursue misaligned sub-objectives. None address the case where the human oversight mechanism itself has been rendered ineffective by its own design.

The new failure mode: a guard model using binary safe/unsafe classification operates at action-category granularity rather than per-instance. It conflates two distinct decisions — whether an action is harmful in itself vs. whether it is appropriate given the user's context. Category-level classification generates routine false-positive interruptions (actions that are not harmful for this user in this context are still flagged because the category is sometimes risky). Over time, routine interruptions produce alert fatigue: users learn to approve alerts without scrutiny, including the most consequential ones. Human oversight degrades not from absence but from the guard's own over-triggering.

Safety Sentry's resolution: three-way routing {EXECUTE, ASK, REFUSE}. The ASK path is the intermediate case — action warrants human judgment given this user's context — that binary models structurally eliminate. A single-decoding-call lightweight guard instantiates the routing with a deployment-time repositionable threshold (no retraining needed to adjust risk tolerance across deployments). Outperforms open-weight and frontier closed-source baselines on accuracy and safety-related recall while controlling both directional error rates.

**Why this is a distinct safety-stack layer**: the other eleven layers close failure modes in the enforcement, specification, delivery, isolation, admission, prevention, coordination, acquisition, and governance apparatus. This layer closes a failure mode in the oversight-routing apparatus itself — the mechanism that decides whether a human needs to be involved. A fully-enforced, well-specified, idempotent, isolated, admitted, pre-screened, arbitrated, quarantine-checked, objective-coherent system can still have its human oversight pathway defeated if the guard model creates alert fatigue. Auctus delivery surface #85.

## Measurement layer: search gain vs. capability expansion (thirteenth source)

[[task-relative-verification]] (arXiv:2610.10611, paper #197 in the JARVIS cluster) provides the formal measurement layer that sits above the entire enforcement stack. All twelve prior sources in this concept page address how to enforce, specify, deliver, isolate, admit, prevent, arbitrate, authorize, govern, or route safely — none address the prior question: when a self-improving agent claims to have improved, did its verification interface actually accept new tasks (genuine capability expansion), or did it just find existing solutions more efficiently (search gain)?

The paper establishes formal machinery to answer this: a **native reach** (tasks accepted with default support), a **closure frontier** (ceiling of what the declared interface permits), a **semantic containment criterion** (the authority/exposure condition every genuine escape must violate), and **guard-transfer invariance** (prevents representation re-encoding from masquerading as capability expansion). Empirical grounding: 36,864 paired runs on a Boolean-program repair agent — counterexample feedback is confirmed as a search-gain mechanism (fewer verifier calls, unchanged coverage); an enforced permission change is confirmed as genuine capability expansion (new target admitted with a proof excluding every old-interface program).

**Why this completes the stack**: the twelve prior layers collectively enforce that the agentic boundary holds for current capability scope. Task-relative verification adds the complementary check — whether the capability scope itself changed. A self-improving JARVIS loop that reports improvement must now be audited against both: the enforcement stack (did the boundary hold?) and the measurement layer (did the boundary change, and if so, does the semantic containment criterion confirm it as genuine expansion rather than representation laundering?). Auctus delivery surface #124.

## Connections

- [[jarvis]] — direct application: JARVIS dispatch layer and action-boundary enforcement; MCP tool calls with retry logic are in scope for effect-lifecycle binding; ATP admission pattern applies to all JARVIS agent-generated actions; isolation taxonomy is the audit vocabulary for JARVIS multi-agent architecture reviews; MCP returns carrying resource handles are in scope for activation-gap protection; EXECUTE-ASK-REFUSE routing is the design pattern for any JARVIS human-in-the-loop boundary over MCP tool calls
- [[auctus-systems-and-ops]] — tenth surface on Auctus multi-agent delivery checklist (formal proof); surface #23 (effect-lifecycle binding for Stripe/Resend provider calls); surface #45 (ATP admission gating for real-world action execution); surface #50 (isolation taxonomy — audit all five boundary axes on every multi-agent Auctus deliverable); surface #73 (resource acquisition authorization — OAuth credential activation gap in Auctus agent workflows); surface #85 (human oversight routing — any Auctus deliverable with a human oversight layer should use EXECUTE-ASK-REFUSE rather than binary classification); surface #124 (task-relative verification — any Auctus deliverable claiming self-improvement must distinguish search gain from capability expansion)
- [[pocketflow]] — the minimalist agentic LLM framework instantiated and verified in the founding source
- [[nl-runtime-safety-compilation]] — the upstream NL specification input layer that feeds this verification paradigm
- [[stateful-authorization-effects]] — the concept page for the effect-lifecycle binding layer added by AID-Guard; orthogonal to the activation-gap layer (delivery vs. acquisition lifecycle)
- [[agentic-transaction-processing]] — the execution-layer admission paradigm; composable with containment verification
- [[llm-agent-isolation-taxonomy]] — the cross-boundary framing layer; maps each stack layer to its boundary axis and surfaces the agent-agent and system-environment gaps
- [[mobile-gui-agent-safety]] — the pre-execution prevention layer (SeerGuard, paper #125); upstream complement to the entire enforcement stack; highest marginal value in the mobile GUI domain
- [[agentic-resource-arbitration]] — the ninth layer (AURA, paper #145); covers the multi-agent resource conflict failure mode (jointly-produced oscillation from individually-correct agents) that the other eight layers do not address; runtime arbitration layer with convergence proof
- [[post-fulfillment-activation-gap]] — the tenth layer (arXiv:2609.14744, paper #147); resource-acquisition authorization; closes the gap between transaction fulfillment and capability activation; orthogonal to AID-Guard's delivery-lifecycle binding
- [[ai-operator-governance]] — the eleventh layer (arXiv:2610.08651, paper #157); production evidence; objective-coherence requirement; documents proxy monitoring failure, silent audit failure, and automated repair disruption in a live healthcare deployment
- [[task-relative-verification]] — the measurement layer (arXiv:2610.10611, paper #197); formalizes when a self-improving agent's claimed improvement is genuine capability expansion vs. search gain; guard-transfer invariance prevents representation laundering; completes the stack by adding the check the enforcement layers cannot answer: did the boundary change?
