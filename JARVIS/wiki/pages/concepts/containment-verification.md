---
title: Containment Verification
type: concept
created: 2026-07-01
last_updated: 2026-08-24
sources: [2026-07-01-containment-verification-ai-safety-guarantees-independent-of, 2026-08-04-labguard-grounding-natural-language-laboratory-rules-into-ru, 2026-08-19-efficient-dynamic-shielding-for-parametric-safety-specificat, 2026-08-24-aid-guard-stateful-authorization-for-delegated-agent-effects, 2026-08-28-persona-execution-separation-an-architecture-pattern-for-evo, 2026-09-01-mnemosyne-agentic-transaction-processing-for-validating-and]
tags: [ai-safety, formal-verification, agentic-frameworks]
status: stub
last_updated: 2026-09-01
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

Auctus delivery checklist surface #45: any multi-agent Auctus deliverable that executes real-world actions should gate LLM-generated steps through an ATP-style admission layer before execution reaches the framework boundary.

## Connections

- [[jarvis]] — direct application: JARVIS dispatch layer and action-boundary enforcement; MCP tool calls with retry logic are in scope for effect-lifecycle binding; ATP admission pattern applies to all JARVIS agent-generated actions
- [[auctus-systems-and-ops]] — tenth surface on Auctus multi-agent delivery checklist (formal proof); surface #23 (effect-lifecycle binding for Stripe/Resend provider calls); surface #45 (ATP admission gating for real-world action execution)
- [[pocketflow]] — the minimalist agentic LLM framework instantiated and verified in the founding source
- [[nl-runtime-safety-compilation]] — the upstream NL specification input layer that feeds this verification paradigm
- [[stateful-authorization-effects]] — the concept page for the effect-lifecycle binding layer added by AID-Guard
- [[agentic-transaction-processing]] — the execution-layer admission paradigm; composable with containment verification
