---
agent: vision
query: Deterministic source-grounding post-check as prompt-injection containment for untrusted web content fed to an LLM extraction step — verbatim-substring evidence gating, and where it does and does not belong
date: 2026-08-05
mode: concept
domain: llm-security
top_finding: An evidence gate contains the VALUE, not the SESSION. It works in Rev Engine only because findOwner is a pure extraction step whose sole channel out is the JSON it returns — so a deterministic post-check owns the accept/reject decision and model behavior is irrelevant. It therefore does nothing for the calendar MCP P1-1, where untrusted text enters a session holding Bash + Supabase + Stripe + Vercel + Playwright and the damage is a side effect, not a return value. Separately, measured this pass: `nameInEvidence` (evidence.ts:52) is a raw substring test with no word boundary — "Chris" passes inside "Christine Alvarez, Owner", "An" inside "Owner and operator", "a" inside "Board of Directors" — while `isCsuiteTitle` twelve lines below already uses `\b` correctly. A word-boundary check blocks 5/5 of those probes.
applies_to: [alt-ego, auctus, jarvis]
connects_to: [alt-ego, auctus-systems-and-ops, jarvis, propsignal-ai, supabase-rls, supabase-auth-model, 2026-05-27-prompt-injection-tool-use-authorization, 2026-07-30-shape-validation-at-trust-boundaries, 2026-07-31-fail-closed-gates-over-llm-written-data, 2026-08-02-hitl-approval-queue-trust-contract, 2026-08-04-unicode-security-human-review-controls]
---

# Deterministic source-grounding post-check as prompt-injection containment

`VERIFY: (1) evidence.ts:52 nameInEvidence is a raw String.includes with no word boundary — measured PASS on name="Chris"/quote="Christine Alvarez, Owner", name="An"/quote="Owner and operator since 1990", name="a"/quote="Board of Directors"; a Unicode word-boundary variant BLOCKS all five probe cases. (2) An NFD-normalized quote against an NFC source FAILS the gate — missing NFC normalization errs fail-closed, not fail-open. (3) An evidence gate fixes ZERO of the calendar MCP P1-1 exposure: there is no extraction claim to ground and the threat channel is tool side effects, not the return value.`

## Mode

**concept** — this is a reusable design pattern Kenneth will build a third time (Alt. Ego persona extraction), not a one-off lookup, and Ultron explicitly emitted it as a mental-model gap rather than a code gap. It carries dossier density on the shipped `evidence.ts`, because a claim about what the gate does and does not catch is folklore unless it is run, so I ran it against 15 probe strings in Node.

## Answer

The evidence gate converts an undecidable question — *did the model tell the truth?* — into two decidable ones: *is the model's claimed evidence a contiguous span of the input?* and *does the asserted entity appear inside that span?* Both are pure functions over strings, so the accept/reject decision sits entirely outside the model and no amount of prompt injection reaches it. That is the entire security property, and it is real: it makes the model's compliance with an injected instruction irrelevant, because a compliant model still has to produce a span the attacker's page actually contains and that contains the name.

What it buys is **attribution, not truth** — the same boundary the NLG literature formalized as AIS ("NLG output pertaining to the external world is to be verified against an independent, provided source"), which evaluates source-support only and explicitly not whether the source is correct [3]. Rev Engine's accepted P3-1 (a site lying about its own owner) is not a defect in the gate; it is the definition of the guarantee.

The critical routing rule, and the thing to carry forward: **an evidence gate contains a value, not a session.** It is sufficient in Rev Engine because `findOwner` is a pure extraction step with no tools — the only channel out of the LLM is the JSON it returns, so a post-check on that JSON is a complete cut. The moment an LLM step can call a tool, the injection's payoff is a *side effect* that has already fired before your post-check runs, and you need input-side containment plus capability reduction instead. That is exactly why the calendar MCP P1-1 is not an evidence-gate problem.

## How it works

### The decidability trick

`applyEvidenceGate` (`saas-lead-gen-enterprise/lib/verify/funnel/evidence.ts:41-61`) takes the model's `OwnerFindResult` and the exact source text the model was shown, and forces `owner_found=false` unless three conditions hold simultaneously:

- `name` is non-empty (`:45`)
- `evidenceInSource(quote, sourceText)` — the quote, whitespace-collapsed and lowercased, is a **contiguous substring** of the identically-normalized source, minimum 3 characters (`:20-26`, `:51`)
- `normalizeForMatch(quote).includes(normalizeForMatch(name))` — the asserted entity lives inside the quoted span (`:52`)

Negative results pass through untouched (`:42-44`). This is the correct polarity: the gate demands an affirmative, closed-form proof of grounding rather than searching for evidence of a problem — the exact inversion the 2026-07-31 fail-closed brief argued for after the `blockReason` denylist failed open on eight ordinary phrasings.

Clause (c) is the one people leave out, and it is load-bearing. Without it, "the quote is real boilerplate from the page" and "the name came from the page" are separate facts the model can decouple: quote the footer, assert any name. Clause (c) welds them.

### Why prompting can't reach it

The model is downstream of the decision, not part of it. This is the narrow, data-producing instance of the principle Beurer-Kellner et al. state directly: *"Once an LLM agent has ingested untrusted input, it must be constrained so that it is impossible for that input to trigger any consequential actions"* [8]. CaMeL makes the same move at the control-flow level — extract control and data flow from the trusted query so that untrusted data *"can never impact the program flow"*, enforced by non-LLM deterministic mechanisms, at a measured cost of 77% vs 84% task completion on AgentDojo [7]. The evidence gate is the cheap special case: when the LLM step has no tools, you don't need a capability system, you need one pure function on the return value.

OWASP LLM01:2025 is honest that nothing at the model layer closes this — *"Given the stochastic influence at the heart of the way models work, it is unclear if there are fool-proof methods of prevention for prompt injection"* — and its seven mitigations include both halves of this brief's contrast: **"segregate and identify external content"** (input side) and **"define and validate expected output formats… request detailed reasoning and source citations"** plus **"implement input and output filtering"** (output side) [1].

### Fail-safe composition — the ordering is the property

The gate survived three provider swaps byte-unchanged (Anthropic → NVIDIA NIM → +Cerebras/Mistral round-robin) precisely because it is the *last* transform and defaults deny [Ultron 2026-07-11, Deltas 1–3]. The chain is: `withFailover` returns `null` when every provider fails and never throws → `llm-parse` coerces `null`/malformed/partial JSON to the negative verdict with strict field coercion (`owner_found: o.owner_found === true`) → `applyEvidenceGate` runs on whatever survived (`index.ts:313`). Every degradation path lands on "no owner." A hostile page that induces well-formed JSON asserting `owner_found:true` from *whichever* provider answered still has to satisfy three string predicates.

This is the two-stage boundary from the 2026-07-30 shape-validation brief made concrete: `llm-parse` is the **shape** layer (is this the type I expect?), `evidence.ts` is the **semantic** layer (is this claim grounded?). Shape validation alone would have accepted a perfectly-typed lie.

### Why the refute-LLM is defense-in-depth only

Two LLM passes over the same attacker-controlled text are **correlated failures** — the injection that fools `findOwner` is sitting in `refuteOwner`'s context too (`index.ts:345` passes the same `site.text`). Ultron's ranking is right: the deterministic gate carries the guarantee, the second model is a nicety. Empirically, model self-citation is not trustworthy enough to be load-bearing: ALCE measured that *"on the ELI5 dataset, even the best models lack complete citation support 50% of the time"* [5]. You do not build a control on a coin flip; you build it on `String.includes`.

### What the gate cannot buy — three distinct layers

**1. Truth.** AIS boundary [3]. P3-1 is unsolvable from the target's own site. The only partial fix is corroboration across sources with independent write-authority — which is exactly what the registry path does.

**2. Faithfulness.** This one is under-appreciated and it is why clause (c) matters. Zhang et al. analyzed 1,600 summaries from 16 **extractive** (verbatim-copying) systems and found **30% contained at least one unfaithfulness problem**, taxonomized as incorrect coreference, incomplete coreference, incorrect discourse, incomplete discourse, and other misleading information — and noted that 5 existing faithfulness metrics correlate poorly with human judgment [4]. Verbatim copying is *not* automatically faithful. A contiguous span can misattribute an entity by pulling a pronoun away from its antecedent, or by juxtaposition. Clause (c) is the mitigation for the entity-misattribution subcase specifically; the discourse subcases are not addressed and are the honest residual on top of P3-1.

**3. Sanitization.** The accepted span is *still attacker-authored bytes*, now blessed with a provenance stamp and written to a database, a call list, and eventually a UI. The gate is admission control on provenance; it is not a content filter. Ultron's open "Not checked" item — a raw-HTML sink on `owner_evidence`/`owner_name` in the leads UI — is exactly this seam, and `stripTags` (which re-decodes numeric HTML entities) is not a security-grade sanitizer.

### Measured: Unicode behavior of this gate

`normalizeForMatch` collapses whitespace and lowercases. It does **not** apply NFC/NFKC, does not strip Default_Ignorable code points, and does not compute a UTS #39 skeleton. Probed in Node against the shipped functions this pass:

| Probe | Result | Reading |
|---|---|---|
| NFD-composed quote vs NFC source (visually identical "José Alvarez, Owner") | **BLOCK** | Missing NFC errs **fail-closed**. Safe direction; costs recall on accented names. |
| Cyrillic homoglyph (U+043E) in name *and* source | **PASS** | Correct — attacker owns both sides. Gate is provenance, not sanity. Accepted `name` codepoints: `4a 43e 6e …`, straight into the DB. |
| ZWSP inside name + source | **PASS** | Same. Invisible characters ride through into downstream display. |
| RLO (U+202E) in span | **PASS** | Same. This is the Trojan Source surface from the 2026-08-04 brief, arriving via an *accepted* field. |
| `"İSTANBUL"` source vs `"i̇stanbul"` quote | **PASS** | JS `toLowerCase` expands U+0130 to 2 code points; a length-changing case conversion inside the match form. Marginal, noted for completeness. |
| Quote with both leading `"` and trailing `.` | **PASS** | The strip regex carries `/g`; both ends strip correctly. No bug — I checked because a missing `/g` here would have been a silent recall loss. |
| Quote spanning the `\n\n` page join | **PASS** | The known marginal seam. Attacker already owns the whole site; immaterial. |
| Quote at char 12,000+ (model saw 12k via `clampText`, gate sees 16k via `site.text`) | **PASS** | Sound. Gate source is a **superset** of model input, which is the correct direction. |

The rule the last row encodes: **the gate must run against the retained bytes that were shown to the model, and the gate's source must be a superset-or-equal of the model's input.** A subset yields false negatives (fail-closed, tolerable). A *re-fetch* would be a TOCTOU hole — the attacker serves different content to the verification request than to the crawl. Rev Engine passes `site.text` from memory (`index.ts:186` → `:312-313`), so this is closed. `(inference on the TOCTOU framing — no CVE cited; the superset/subset behavior is measured.)`

### Measured: the substring weakness in clause (c)

`nameInEvidence` is a raw `String.prototype.includes` with no token boundary:

| name | evidence_quote | shipped gate | with word-boundary check |
|---|---|---|---|
| `Chris` | `Christine Alvarez, Owner` | **PASS** | BLOCK |
| `An` | `Owner and operator since 1990` | **PASS** | BLOCK |
| `Li` | `Family owned. Call us.` | BLOCK | BLOCK |
| `a` | `Board of Directors` | **PASS** | BLOCK |
| `Rob Katz` | `Privacy Policy \| Terms` | BLOCK | BLOCK |

Three of five false positives close with `(?<![\p{L}\p{N}])name(?![\p{L}\p{N}])` under the `u` flag. `isCsuiteTitle`, twelve lines below in the same file, already uses `\b` word-boundary patterns and its comment explicitly says *"Word-boundary matched so 'manager' never matches 'managing director'"* — the discipline exists in the file and did not carry to the name check. Impact in Rev Engine is data quality, not bypass (a short garbage name in a B2B lead row, still subject to the C-suite title gate). Impact in **Alt. Ego persona extraction is materially worse**, because persona attributes are short, common, single-token strings — `"anxious"` inside `"unanxious"`, `"lead"` inside `"leadership"`, a trait token inside any longer word. Fix it before you build the second instance, not after.

## Input-side vs output-side containment

These are orthogonal controls answering different questions. Kenneth's stack currently has one of each in one place, and neither in two others.

| | **Input-side** — fencing / nonce-guarded user-role data / sanitization (`jarvis_voice/mail_sanitizer.py`) | **Output-side** — deterministic source-grounding post-check (`applyEvidenceGate`) |
|---|---|---|
| **Where it sits** | At the connector's `normalize()` boundary, before untrusted text enters model context | After the model returns, before the value is persisted or acted on |
| **Threat** | Untrusted text acting as **instructions** — steering the session, invoking tools, exfiltrating | Untrusted text or the model producing an **unsupported assertion** |
| **Guarantee class** | Split. The *fence* is a prompt-level hint — probabilistic, the model may comply anyway. The *strip* (control chars, bidi, zero-width) is deterministic and genuinely closes the invisible-payload half. | Fully deterministic. Model behavior is irrelevant to the verdict. |
| **Fails when** | The model ignores the fence; or the payload is semantically hidden rather than syntactically marked | The source itself lies (AIS boundary); or the span is verbatim-but-misleading (Zhang's 30%) |
| **Does NOT buy** | Correct extraction. A perfectly fenced page still yields a hallucinated owner. | Any protection against the same text steering the session's tools. It is downstream of the damage. |
| **Belongs** | On every untrusted-content connector, at the single choke point where provider data becomes strings | On every LLM step whose output is a *claim about the input* that will be stored or acted on |

The one-line version: **fencing tries to stop the model from being convinced; the evidence gate stops caring whether it was convinced.** You want both, at different points, and the second one is worthless if the model can act before you check.

## How this applies to Kenneth's stack

### Which open findings an evidence gate actually fixes

**Rev Engine P3-1 (accepted) — not fixable by any gate.** It is the AIS boundary, not a bug. Correctly accepted. The only lever is corroboration against a source with independent write-authority — which brings us to the registry path.

**The registry-skip path (2026-07-12, `index.ts:193-204`) — correct, and here is the general rule.** When a Socrata gov record supplies the owner, the LLM is not called and `applyEvidenceGate` correctly does not run; the funnel applies only the deterministic `isCsuiteTitle` gate and records provenance as `registry record: <dataset>`. That honest label, rather than a synthesized site span, is the whole reason this is right. The test for whether skipping is legitimate:

1. **Can the party who benefits from the assertion write the source?** Own website: yes → gate required. City open-data portal: no, or at a vastly higher bar → gate not required.
2. **Is the model in the loop at all?** If no model produced the value, there is nothing to ground; grounding a deterministic field against itself is theater.
3. **Is the provenance recorded, distinctly, on the row?** This is the one that turns a correct skip into a hole. If downstream cannot tell which path produced a value, it cannot apply the right trust level, and the weaker path silently inherits the stronger path's credibility.

Skipping is a **hole** when any of those three fails — most commonly (3), and most dangerously when a "trusted" source turns out to be attacker-influenceable (a user-editable directory, a wiki, a partner-supplied feed).

**Calendar MCP P1-1 (open, 2026-08-04) — an evidence gate fixes none of it.** Say this plainly, because it is the tempting wrong answer. There is no extraction claim to ground: `title`, `location`, `organizer`, `url`, and `extractJoin`'s scraped `passcode`/`dial_in` are *carried*, not *asserted*. The threat channel is the model reading them and then doing something — in a session holding Bash, Supabase, Stripe, Vercel and Playwright. The payoff fires as a side effect before any post-check on any return value. This is the tool-holding case, and it needs (a) the input-side fence at `normalize()` in `google.mjs:89` / `microsoft.mjs:99` / `ics.mjs:326`, mirroring `mail_sanitizer.py` rather than inventing a second pattern, and (b) capability reduction on the session. `slim()` strips volume, not trust — Ultron's phrase is exact. **Right control, wrong shelf: this is a [[2026-05-27-prompt-injection-tool-use-authorization]] problem, not a grounding problem.**

**/network cockpit P2-1 (open, 2026-07-29) — partially, in a specific shape, and this is the interesting one.** Split the queue line:

- The **routing fields** (`to`, `channel`, gate values) *are* assertions the agent extracted from web-sourced markdown. They are gateable exactly like an owner name: a queued draft may carry a recipient or channel only if it is a verbatim, offset-anchored span of a named source document, with the `source_id` and offsets stored on the queue line. That kills the "a crafted bio steers extro into addressing a draft elsewhere" vector by construction, not by prompt — the recipient must literally appear in the contact file, and the reviewer can see where.
- The **body** is generative, not extractive. There is no span to ground. Its controls are the ones already briefed: HITL with a real approval contract (2026-08-02) and Unicode normalization so the human's eyes remain a control (2026-08-04).
- The consumer runs in Kenneth's logged-in Chrome over CDP — lethal trifecta. Grounding the routing fields shrinks the blast radius; it does not license writing that consumer before P2-1 is settled. Ultron's "do not write the queue consumer until P2-1 is settled" stands.

### Alt. Ego — the third instance, built better

Persona/trait extraction from user-supplied text (Astra intake, journal entries, onboarding free-text) is structurally identical to `findOwner`: `(claim, evidence span, source text)`. Build it once, correctly:

1. **Offset-anchor the span, don't substring-search it.** Store `{attribute, value, source_id, char_start, char_end, method}` and make the gate `source.slice(char_start, char_end) === quote`. That is exact, O(1), and immune to every normalization and substring game in the tables above. `(inference — this is an engineering improvement over Rev Engine's design, not a cited pattern; the substring failures it eliminates are measured.)` Keep the substring check as a fallback for models that won't emit offsets.
2. **Word-boundary the entity clause.** Persona tokens are short and common; this is where clause (c) breaks hardest.
3. **Normalize both sides with the same function, and don't let the gate be the sanitizer.** NFC + strip Default_Ignorable at the *ingest* stage, store raw and normalized separately, and compute a UTS #39 skeleton for any display or comparison surface — per the 2026-08-04 measurements, homoglyphs survive NFC and NFKC unchanged and only a skeleton catches them.
4. **RLS before the table exists.** `persona_evidence` rows are quoted user journal text — among the most sensitive PII in the product. Ultron's 2026-06-29 Alt. Ego finding was that three Supabase tables have *no migration and therefore no RLS*, leaving a direct-PostgREST path if the anon key is reachable. Do not create this table without a policy in the same migration.
5. **Never render `evidence_quote` through `dangerouslySetInnerHTML`.** Same open item as the leads UI.
6. **The gate is also a feature.** Astra can say "we said this about you *because you wrote this*," with the span highlighted in the user's own text. For an identity product, a fabricated trait is a trust-killer, and grounding is the product answer as much as the security answer. This is the cheapest differentiator in the build.

Note the trust inversion versus Rev Engine: in Alt. Ego the party who writes the source **is** the party the claim is about. So P3-1's analog — "the user lies about themselves" — is not a threat at all; it is the intended semantics. The gate proves the persona claim came from what the user actually wrote, which is exactly and only what you want. **The same gate, same code, different threat model, and it happens to be a tighter fit.**

### Auctus

Any client deliverable doing document extraction (lease abstraction, invoice fields, contract terms — the LeaseReader/PropSignal shape) gets the same pattern, and here it is *sellable*: every extracted field carries a verifiable source span with page and offset, so the deliverable is auditable and a wrong field is traceable to a wrong page rather than to a black box. That is a real differentiator against every competitor shipping raw LLM extraction, and it costs one pure function plus two columns.

## How this connects to the wiki

- **Strengthens** [[2026-07-31-fail-closed-gates-over-llm-written-data]] — the evidence gate is that brief's prescription executed correctly: affirmative assertion in a closed, decidable predicate, re-derived from state the LLM producer does not own (the source bytes), instead of a denylist over natural language.
- **Strengthens** [[2026-07-30-shape-validation-at-trust-boundaries]] — names the missing second stage. `llm-parse` is shape; `evidence.ts` is semantics. A well-typed lie passes stage one by design.
- **Strengthens** [[2026-08-04-unicode-security-human-review-controls]] — measured extension: a verbatim-substring check over un-normalized Unicode fails *closed* on NFC/NFD mismatch (safe) and passes homoglyphs/ZWSP/RLO straight through (by design — the gate is provenance, not sanity). Confirms that brief's general rule: match-a-dangerous-pattern controls are Unicode-fragile, closed-predicate controls are not.
- **Strengthens** [[2026-08-02-hitl-approval-queue-trust-contract]] — supplies the split for /network P2-1: gate the routing fields, HITL the prose.
- **Sharpens** [[2026-05-27-prompt-injection-tool-use-authorization]] — adds the value/session distinction, and routes calendar P1-1 away from grounding and back to that brief.
- **New page worth writing** — [[source-grounding-post-check]]: the pattern, the three-clause predicate, the AIS boundary, and the decision table for when to skip it (registry path) vs. when skipping is a hole.
- **New page worth writing** — [[attribution-vs-truth]]: the AIS distinction and Zhang's extractive-unfaithfulness taxonomy. This is the concept both Ultron and Vision keep re-deriving under different names.

## Where we're uncertain

- **NIST AI 100-2e2025 body not read.** The PDF fetched (1.9 MB) but no text extractor was available on this box; no Python PDF library and no `pip`. It is cited as a pointer only and nothing in this brief rests on it. Worth a second pass with a working extractor — its indirect-prompt-injection mitigation section is the one authority I could not triangulate against.
- **The `nameInEvidence` fix is proposed, not shipped.** My word-boundary variant was measured against 5 probe cases in isolation, not against the funnel's real fixture suite in `scripts/rev-sources-check.ts`. It will reduce recall on hyphenated and multi-part names in ways I did not measure. Run it against the existing tests before changing `evidence.ts`.
- **The TOCTOU framing on re-fetch** is an inference. Rev Engine passes retained bytes so it is moot there; I found no CVE or advisory specifically on verify-by-refetch in an LLM grounding pipeline.
- **Version/date caveat:** measurements are against the working tree at `C:\Users\lionelke\Downloads\saas-lead-gen-enterprise\lib\verify\funnel\evidence.ts` as of 2026-08-05, and Node v24.13.1. Ultron certified this file byte-unchanged across four deltas through 2026-07-12; I did not re-diff against git.
- **Zhang's 30% is on news summarization**, not entity extraction from web pages. The failure taxonomy transfers conceptually; the rate does not.

## If Kenneth wants to push further

1. **Build the Alt. Ego persona extractor with offset-anchored spans and have Ultron gate it against this brief as the spec.** That closes the loop the intended way — Vision writes the pattern, Ultron enforces it on the next instance — and it is the cheapest place to prove the pattern generalizes off Rev Engine.
2. **Second pass on the tool-holding case.** This brief deliberately stops at "the evidence gate contains a value, not a session." The follow-up is the containment ladder for steps that *do* hold tools — Plan-Then-Execute, Dual-LLM, and CaMeL's capability model measured against JARVIS's actual MCP surface, with the 77%-vs-84% AgentDojo utility cost as the honest price tag. That is the brief the calendar P1-1 actually needs.

## Sources

Accessed 2026-08-05. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / peer-reviewed paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **OWASP Top 10 for LLM Applications 2025 — LLM01:2025 Prompt Injection.** https://genai.owasp.org/llmrisk/llm01-prompt-injection/ — the seven mitigations, including "segregate and identify external content" and "define and validate expected output formats"; and the statement that fool-proof prevention is unclear. Tier: primary.
2. **OWASP Top 10 for LLM Applications 2025 — LLM09:2025 Misinformation.** https://genai.owasp.org/llmrisk/llm092025-misinformation/ — grounding via retrieval, automatic validation mechanisms, cross-verification and human oversight as the named controls. Tier: primary.
3. **Rashkin, Nikolaev, Lamm, Aroyo, Collins, Das, Petrov, Tomar, Turc, Reitter — "Measuring Attribution in Natural Language Generation Models."** *Computational Linguistics* 49(4):777–840, 2023. https://aclanthology.org/2023.cl-4.2/ — AIS: output "verified against an independent, provided source"; source-support, explicitly not truth. The formal statement of the P3-1 boundary. Tier: primary.
4. **Zhang, Nan, Dernoncourt, Bansal, Radev, et al. — "Extractive is not Faithful: An Investigation of Broad Unfaithfulness Problems in Extractive Summarization."** arXiv:2209.03549. https://arxiv.org/abs/2209.03549 — 1,600 summaries, 16 systems, 30% with ≥1 unfaithfulness problem; five-type taxonomy (incorrect/incomplete coreference, incorrect/incomplete discourse, other misleading); 5 existing metrics correlate poorly with human judgment. The proof that verbatim ≠ faithful. Tier: primary.
5. **Gao, Yen, Yu, Chen — "Enabling Large Language Models to Generate Text with Citations" (ALCE).** arXiv:2305.14627, EMNLP 2023. https://arxiv.org/abs/2305.14627 — "on the ELI5 dataset, even the best models lack complete citation support 50% of the time." Why model self-citation cannot be load-bearing. Tier: primary.
6. **Greshake, Abdelnabi, Mishra, Endres, Holz, Fritz — "Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection."** arXiv:2302.12173, ACM AISec '23. https://arxiv.org/abs/2302.12173 — the canonical indirect-injection primary; data theft, worming, ecosystem contamination, arbitrary code execution, API-invocation control; demonstrated against Bing GPT-4 Chat. Tier: primary.
7. **Debenedetti, Shumailov, Fan, Hayes, Carlini, Yona, Wallace, Tramèr, Balle — "Defeating Prompt Injections by Design" (CaMeL).** arXiv:2503.18813. https://arxiv.org/abs/2503.18813 — control/data flow separation so untrusted data "can never impact the program flow," enforced by non-LLM deterministic mechanisms; 77% vs 84% task completion on AgentDojo. The general form of the deterministic-enforcement argument. Tier: primary.
8. **Beurer-Kellner, Fischer, Vechev, et al. — "Design Patterns for Securing LLM Agents against Prompt Injections."** arXiv:2506.08837. https://arxiv.org/html/2506.08837v2 — six patterns (Action-Selector, Plan-Then-Execute, LLM Map-Reduce, Dual LLM, Code-Then-Execute, Context-Minimization) and the core principle: "Once an LLM agent has ingested untrusted input, it must be constrained so that it is *impossible* for that input to trigger any consequential actions." Tier: primary.
9. **Rev Engine funnel source — `evidence.ts`.** `C:\Users\lionelke\Downloads\saas-lead-gen-enterprise\lib\verify\funnel\evidence.ts` (lines 10-12, 20-26, 41-61, 69-96) — the shipped gate, read line-level this pass. Tier: primary (source).
10. **Rev Engine funnel source — `index.ts`.** same repo, `lib/verify/funnel/index.ts` (`:49` 16k cap, `:186` join+slice, `:312-313` gate call site, `:345` refute call site, `:193-204` registry path) — establishes that the gate's source is a superset of the model's 12k input and comes from retained bytes. Tier: primary (source).
11. **Ultron — Rev Engine funnel security audit + Deltas 1–5, 2026-07-11/12.** `JARVIS/wiki/raw/agents/ultron/2026-07-11-rev-engine-funnel.md` — the clean baseline, the P3-1 acceptance, the byte-unchanged certification across three provider swaps, the registry-skip reasoning. Tier: primary (internal audit).
12. **Ultron — Calendar MCP security audit, 2026-08-04.** `JARVIS/wiki/raw/agents/ultron/2026-08-04-calendar-mcp.md` P1-1 — the unsanitized third-party text path (`google.mjs:89`, `microsoft.mjs:99`, `ics.mjs:326` → `index.mjs:76/307`) and the `mail_sanitizer.py` precedent that did not carry. Tier: primary (internal audit).
13. **Ultron — /network cockpit audit, 2026-07-29.** `JARVIS/wiki/raw/agents/ultron/2026-07-29-network-cockpit.md` P2-1 — the draft-queue trust contract, absent recipient/provenance, CDP consumer in logged-in Chrome. Tier: primary (internal audit).
14. **Measured this pass.** Node v24.13.1 probes of the shipped `normalizeForMatch` / `evidenceInSource` / `applyEvidenceGate` against 15 Unicode and substring cases; word-boundary variant against the same 5 name cases. Scripts at `C:\Users\lionelke\AppData\Local\Temp\gate-probe.mjs` and `gate-probe3.mjs`. Tier: primary (measurement).
15. **NIST AI 100-2 E2025 — Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations.** https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf — **body not extracted** (no PDF text extractor available on this box). Cited as a pointer for the next pass; nothing here rests on it. Tier: primary (unread).

### Triangulation notes

- **"Grounding proves attribution, not truth"**: converges across [3] (AIS is source-support only, by construction), [Ultron 11] (P3-1, reached independently by code analysis), and [2] (OWASP LLM09 treats grounding and *cross-verification* as separate controls — i.e. grounding alone is not sufficient for correctness). No source disagrees; three independent framings of the same boundary.
- **"Deterministic non-LLM enforcement is the only durable containment"**: converges across [1] (OWASP: no fool-proof model-layer prevention), [7] (CaMeL: enforcement outside the model, with a measured utility cost), and [8] (impossibility constraint on consequential actions post-ingestion). [7] and [8] both quantify the price; [1] does not, which is the one gap — OWASP's guidance is directionally right but gives no cost signal.
- **"Verbatim spans can still be unfaithful"**: single strong source [4] at 30%/1,600/16-systems, corroborated in mechanism (not rate) by [3]'s AIS annotation categories and by the `nameInEvidence` clause existing at all in [9] — the shipped code independently arrived at the entity-misattribution mitigation. Rate does not transfer from summarization to extraction; flagged in Uncertainty.
- **"The evidence gate does not address tool-holding steps"**: derived, not cited — it follows from [8]'s side-effect framing plus the structural fact that `findOwner` has no tool surface [10]. Labelled as the brief's own argument, not a quoted claim.

Save to: JARVIS/wiki/raw/agents/vision/2026-08-05-source-grounding-post-check-llm-extraction.md
