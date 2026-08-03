---
agent: vision
query: Designing fail-closed authorization gates over LLM-written data — why a control keyed on one optional, loosely-typed field written by a non-deterministic producer is not a control, and what redundant / positive-assertion gating looks like instead
date: 2026-07-31
mode: concept
domain: secure-coding
top_finding: A gate that asks "is there evidence of a block?" is a denylist over an unbounded natural-language output space, so every novel phrasing and every omission by the LLM producer fails OPEN. Ultron's shipped fix widened the denylist from 1 accepted serialization to 5 — and I measured 8 more that still approve, including `## Gated behind kimberly-unger.md`, which is the exact phrasing the repo's own state.md uses. The fix is polarity, not coverage: require an affirmative clearance in a closed vocabulary, and re-derive the verdict from state the producer does not own.
applies_to: [jarvis, auctus, alt-ego]
connects_to: [jarvis, auctus-systems-and-ops, alt-ego, supabase-rls, supabase-auth-model, propsignal-ai, spec-code-drift]
---

# Designing fail-closed authorization gates over LLM-written data

VERIFY: (1) The shipped fix still fails OPEN on 8 measured, ordinary phrasings — `## BLOCKED — pending Unger`, `## Gated behind kimberly-unger.md`, `## On hold — do not reach out`, `status: blocked`, `block_reason:`, a `blocked:` near-miss key, a `bloked_by:` typo, and any hard rule stated in a section *body*. Gate fields additionally approve on `[TBD]`, `<unknown>`, `probably Goldman`, `likely Acme`, `best guess: Acme`, `see notes`, `inferred from LinkedIn`. All measured this pass against the working-tree parser. (2) Bare `blocked_by:` fails CLOSED **only because** the hand-rolled parser coerces it to `[]`; YAML 1.2.2 Core Schema resolves an empty scalar to `null`, and `blockReason`'s final branch explicitly excludes `null` — so swapping in `gray-matter`/`js-yaml` silently flips that case to fail-open. (3) `decisions.json` lives at `areas/network/decisions.json` — inside the same tree extro/pirate write — and `.claude/agents/extro.md` declares no `tools:` restriction while `.claude/settings.json` carries no deny rule, so the verdict store sits inside the producer's write surface.

## Mode

**concept** — this is craft Kenneth is building for retention: one P1 finding generalized into a design rule he will apply again on Alt. Ego and Auctus. It carries dossier density on the measured gate behavior, because the whole argument turns on *which* strings still approve, and asserting that without running it would be exactly the folklore this brief is against.

## Answer

A control that asks **"is there evidence of a block?"** is a denylist over the output space of a non-deterministic writer. That space is unbounded — an LLM can express "do not contact this person" in a hundred grammatical shapes and can also express it in *zero* shapes by simply not writing the line — and in a denylist every one of those outcomes fails **open**. Saltzer and Schroeder settled this in 1975: *"Base access decisions on permission rather than exclusion,"* because permission-based mistakes *"tend to fail by refusing permission, a safe situation,"* while exclusion-based mistakes *"tend to fail by allowing access, a failure which may go unnoticed"* [1]. MITRE names the shape twice over — CWE-636 *Not Failing Securely ('Failing Open')* [2] and CWE-184 *Incomplete List of Disallowed Inputs*, whose mitigation is blunt: there is *"a high likelihood of missing"* variants when you defend by enumerating bad ones [3].

The fix is **polarity, not coverage**. Ultron's shipped patch was correct and necessary — it widened the accepted block-serializations from 1 to 5 and closed every case Ultron measured. But I measured 8 more that still approve, and one of them, `## Gated behind kimberly-unger.md`, is the *literal phrasing the repo's own `state.md` uses to describe this exact rule* [16]. The two live blocked contacts pass only because their section titles happen to also contain the words "HARD RULE." That is not a control holding; that is a coincidence holding, for the second time on the same gate.

Positive-assertion gating inverts the question to **"is there affirmative, machine-checkable evidence this is cleared?"** — and the set of ways to say "cleared" is bounded because *you* define the single accepted token. OWASP's LLM Top 10 states the operational rule directly: *"Implement authorization in downstream systems rather than relying on an LLM to decide if an action is allowed"* [5]. Kenneth already has the pattern done right one repo over: Rev Engine's `phone_verified` comes only from funnel output and never from a request body, and `applyEvidenceGate` re-derives `owner_found` deterministically instead of believing the model — which is why that invariant survived three provider swaps byte-unchanged [15].

## How it works

### 1. The polarity error, stated precisely

Every gate is a predicate over producer output. There are two ways to write it:

| | Predicate | Producer omits / is creative | Producer is silent |
|---|---|---|---|
| **Exclusion (denylist)** | `deny if BLOCK_MARKER matches` | **fails open** | **fails open** |
| **Permission (allowlist)** | `allow only if CLEARANCE matches` | fails closed | fails closed |

The asymmetry is the entire point. Both designs have the same bug rate; they differ in *which direction the bug points*. And for an LLM producer, omission and phrasing-drift are not edge cases — they are the modal failure. So the sign of the predicate dominates every other property of the gate, including how many patterns it enumerates.

OWASP's Authorization Cheat Sheet makes deny-by-default a named requirement: *"The application must always make a decision... to either deny or permit the requested access"* — reject when no matching authorization rule exists, and adopt the mindset explicitly rather than depending on a framework default [4]. CWE-636 places failing open under CWE-657, *Violation of Secure Design Principles* — i.e. MITRE classifies it as a design defect, not a coding slip [2].

### 2. Why an LLM producer makes this categorically worse than a human one

Three properties compound:

**(a) The output space is unbounded and the writer has no schema.** A human maintaining `blocked_by:` by hand learns the one accepted form after the first mistake. An LLM re-derives the serialization from scratch on every pass, and every derivation is *locally reasonable*. `blocked_by: true` is not a bug in the agent — it is an ordinary way to express a boolean-shaped concept in YAML. The gate assumed one exact serialization from a writer that was never told what serialization means.

**(b) Omission is invisible.** A missing block line produces no error anywhere. Nothing in the pipeline knows that a block was *supposed* to exist. Contrast the shape-validation sibling: a wrong-shaped `decisions.json` at least *had* a file to inspect. Here the failure mode has no artifact at all.

**(c) The producer holds both the block and the release.** This is the deepest version, and it is live in jarvis. `bill-cody.md` carries `blocked_by: kimberly-unger.md` and a prose rule reading *"Fire only if ALL of these hold: 1. The Unger thread has resolved and the Sellitto touch has gone out..."* with the note *"Draft to be written in the 2026-10-27 pass"* [16]. So extro will rewrite that file, and the *unblock* is one line extro chooses not to re-emit. Nothing checks whether Unger was actually touched. The LLM's judgment **is** the control.

CaMeL states the general principle from the other direction: it *"explicitly extracts the control and data flows from the (trusted) query; therefore, the untrusted data retrieved by the LLM can never impact the program flow"* [6]. An approve/deny verdict **is** control flow. Deriving it from LLM-written data is the thing CaMeL exists to prevent. The Beurer-Kellner et al. design-patterns paper converges: once an agent has ingested untrusted input, that input must not alter behavior or goals; their Action-Selector pattern *"restricts the agent to choose from a pre-defined set of permitted actions"* — a closed vocabulary, which is exactly the L1 fix below [7].

### 3. Nobody agrees what type `blocked_by` is — and the security verdict depends on which parser you use

`typeof data.blocked_by === "string"` presumes a stable type system for YAML frontmatter. There isn't one. Three incompatible typing rules are in play:

| Layer | `blocked_by:` (bare) | `blocked_by: no` | `blocked_by: true` |
|---|---|---|---|
| **YAML 1.1** (PyYAML, Ruby Psych) | null | **boolean false** | boolean true |
| **YAML 1.2.2 Core Schema** (js-yaml, gray-matter) | **null** | **string "no"** | boolean true |
| **jarvis hand-rolled parser** | **`[]`** | **string "no"** | boolean true |

YAML 1.1's `bool` type resolves `y|Y|yes|Yes|YES|n|N|no|No|NO|true|True|TRUE|false|False|FALSE|on|On|ON|off|Off|OFF` [9] — the "Norway problem." PyYAML's resolver still carries that regex verbatim in `resolver.py` [11]. YAML 1.2.2's Core Schema narrowed it to `true | True | TRUE | false | False | FALSE`, and resolves an empty scalar to `tag:yaml.org,2002:null` [10]. jarvis's `parseFrontmatter` (`network-parse.mjs:222-256`) implements a *third* table: `""`/`''` → empty string, `true`/`false` → boolean, **bare key → `[]` and opens a list**, everything else → string [12].

This is not academic. `blockReason`'s final branch reads:

```js
} else if (raw !== undefined && raw !== false && raw !== null) {
  return `blocked_by: ${String(raw)}`;
}
```

Bare `blocked_by:` fails **closed** today only because the hand-rolled parser hands it `[]`, which the array branch catches. Under a spec-compliant YAML 1.2 parser it arrives as `null`, the branch explicitly excludes `null`, and the frontmatter check falls straight through to the prose regex. **A future "let's just use `gray-matter` like everyone else" refactor silently flips that case from fail-closed to fail-open, with a green test suite** (the tests build fixtures through the same hand-rolled parser, so they cannot see it). Confirmed by code inspection, not executed — I could not construct `null` through the current parser.

The root cause is that **producer and consumer share no schema.** extro writes to its idea of YAML; the cockpit reads through a bespoke coercion table nobody documented to extro. RFC 9413 retired the "be liberal in what you accept" instinct precisely because tolerance entrenches ambiguity: *"Choosing to generate fatal errors for unspecified conditions instead of attempting error recovery can ensure that faults receive attention"* [8]. A gate is the single worst place to be liberal.

### 4. Redundancy is not independence — measure the fix honestly

The shipped fix ORs two signals: frontmatter `blocked_by` and a `/hard rule|do not (contact|send|touch)/i` match on a section title. OR-ing signals for *blocked* and AND-ing for *allowed* is the right operator. But both signals are written by **the same agent, into the same file, in the same pass, from the same intent**. That is common-mode, not independent, redundancy. It buys real robustness against **serialization variance** — the writer meant to block and chose an odd shape — and buys **nothing** against **omission**, where the writer never formed the intent. Since omission is the dominant LLM failure mode, the honest accounting is: the fix closed the second-most-likely failure and left the most-likely one open.

Genuine independence requires a signal the producer does not generate. There are exactly three sources: (a) a human, (b) a deterministic function of state the producer doesn't own, (c) a different trust domain. Level 2 and Level 3 below are (b) and (c).

### 5. What positive-assertion gating actually looks like — four levels

**L0 — where jarvis is now.** Negative denylist over an open natural-language space. Better than it was; still structurally fail-open.

**L1 — closed vocabulary, required field.** Replace optional-negative with **required-positive**:

```yaml
outreach_state: blocked | staged | cleared    # REQUIRED. No other value parses.
```

Rules: the field is mandatory; the value must be one of three literals; **absent, misspelled, unparseable, or any fourth value ⇒ `blocked`**; only `cleared` yields `canApprove`. Now every producer error — omission, typo, novel phrasing, a hallucinated fourth state — lands on deny. Same bug rate, opposite sign. This is Saltzer's fail-safe defaults [1] and the Action-Selector pattern's closed action set [7], and it is the single highest-leverage change on this surface. It also fixes a live trap: the file format's convention for "not yet" is `""` (`first_touch: ""`, `how_kenneth_knows: ""`, `last_touch: ""` all appear in `bill-cody.md`), and `blocked_by: ""` currently means **affirmatively cleared**. "Never considered" and "cleared" are the same token. Under a closed vocabulary they cannot be.

**L2 — derive the verdict; don't trust the marker.** `blocked_by: kimberly-unger.md` is not a flag, it is a **dependency edge**. Resolve it: load the referenced contact, and clear only if its `first_touch` is non-empty (today Unger's is `""` [16], so a derived gate produces the same answer as the marker — which makes this a safe change to land now). Missing file, unparseable file, or a cycle ⇒ blocked. This is `applyEvidenceGate` [15]: a deterministic post-check that re-derives the verdict from evidence rather than accepting the model's assertion, and that survived Anthropic → NVIDIA → Cerebras/Mistral unchanged because it never depended on the model in the first place.

**L3 — move the verdict off the producer's write surface.** The strongest form: clearance state lives somewhere the agent cannot write, and contact markdown carries only *evidence*. This is the Rev Engine invariant exactly — `phone_verified`/`email_verified`/`status` come only from funnel output, never from a request body; `qualifiedColumns()` provably excludes the verified flags; `mapDisqualifiedRow` hardcodes `false/false/"new"` [15]. The trusted computation is the **sole producer** of the gate field, which is why the invariant holds end-to-end rather than probabilistically.

L1 and L3 compose and should both be done; L2 is the useful middle when the relation is genuinely data-derivable.

**And the check must sit at the enforcement point.** Saltzer's complete mediation — *"Every access to every object must be checked for authority"* [1]; OWASP's *"Permission should be validated correctly on every request, regardless of whether the request was initiated by an AJAX script, server-side, or any other source"* [4]. Ultron verified this half already holds: the server refuses independently of the UI, before the draft lookup, for every verdict including `no`/`hold` [14]. Keep that property through any rewrite — it is the part that's currently right.

## How this applies to Kenneth's stack

### JARVIS — /network cockpit (the origin finding, re-measured 2026-07-31)

**The fix is live in the working tree and still is not in git.** `network-parse.mjs` carries `isUnresolvedGateValue` (`:440`) and positive-assertion `blockReason` (`:468`) with a good doc comment naming the exact lesson. And: `git status --short` still shows `?? jarvis-ui/apps/web/lib/network-parse.mjs`, `?? network.ts`, `?? network-parse.test.mjs`, `?? network-parse.d.mts`; `git check-ignore` exits 1 (not ignored). Unchanged 24 hours after the sibling brief flagged it. This surface was already destroyed once by a restore that deleted untracked files. **`git add` those four files before reading further — everything below is theory until that lands.**

**Measured residual, block signals.** Run against the working-tree parser, 2026-07-31:

| Input | Verdict |
|---|---|
| `blocked_by: emily-wood.md` / `true` / bare `blocked_by:` / `yes` / `no` | BLOCK (fix working) |
| `## HARD RULE — do not contact yet` / `## Do not contact until Q4` | BLOCK (fix working) |
| `## BLOCKED — pending Unger` | **OPEN** |
| `## Gated behind kimberly-unger.md` | **OPEN** |
| `## On hold — do not reach out` | **OPEN** ("reach out" is not in `contact\|send\|touch`) |
| HARD RULE stated in a section **body**, not a heading | **OPEN** (documented design choice) |
| `status: blocked` / `block_reason: waiting on Unger` | **OPEN** |
| `blocked:` (near-miss key) / `bloked_by:` (typo) | **OPEN** |
| `blocked_by: ""` | **OPEN** — and `""` is this file format's house style for "not yet" |

The sharpest one: `bill-cody.md:55` reads `## ⚠ HARD RULE — gated behind kimberly-unger.md (and behind Sellitto)` and `joseph-sellitto.md:54` reads `## ⚠ HARD RULE — gated behind kimberly-unger.md` [16]. Both pass — because of "HARD RULE," not because of "gated behind." Drop those two words and both contacts become approvable. Meanwhile `state.md:132-139` describes the rule in prose as *"hard-gated by `blocked_by:`"* and *"Gated behind."* **The repo's own vocabulary for this concept is broader than the regex that enforces it.** All three live blocked contacts (`bill-cody`, `joseph-sellitto`, `joseph-brecher`) currently return `canApprove: false` — correct today, coincidental tomorrow.

**Measured residual, gate fields.** `isUnresolvedGateValue` correctly blocks `TBD`, `unknown`, `???`, `UNCONFIRMED - needs verification`, `-`, `N/A`, `not found`, `pending`, blank — and correctly *allows* the true negatives its comments predicted (`NA Partners LLC`, `Nonesuch Capital`, `Pendleton Advisors`). Still approving: `[TBD]`, `<unknown>`, `Acme LLC (unconfirmed)`, `see notes`, `likely Acme`, `best guess: Acme`, `probably Goldman`, `Acme?`, `inferred from LinkedIn`. Bracketed placeholders and hedge-prefixed values are ordinary LLM template output. Same disease: an enumeration of ways-to-say-unknown against a writer with unbounded phrasing.

**Do this, in order:**

1. **`git add` the four untracked lib files.** XS. Everything else is worthless without it.
2. **L1 — `outreach_state` required enum, default-deny.** S. Add it to `CRM-SPEC.md` *and* to extro's and pirate's agent prompts so the producer knows the contract; keep `blocked_by` as an additional independent block signal during migration. Backfill 18 contacts.
3. **L2 — resolve `blocked_by` as a dependency edge** against the referenced contact's `first_touch`. S. Currently produces identical answers, so it can land without behavior change.
4. **Move `decisions.json` out of `areas/network/`.** S. It sits at `areas/network/decisions.json` [12] — inside the tree extro/pirate write. `.claude/agents/extro.md` declares no `tools:` field and `.claude/settings.json` carries no deny rule, so on inspection nothing stops an agent writing the verdict store. *(inference — not tested by attempting a write.)* An approval ledger inside the producer's reach is L3 inverted.
5. **Pin the frontmatter parser contract.** XS. Add a test asserting bare `blocked_by:` blocks, plus a comment stating that a spec-compliant YAML parser yields `null` here and the `null` branch must be changed to block *before* any parser swap.
6. **Widen the prose regex as a stopgap**, not as the fix — add `blocked|gated behind|on hold|do not (reach out|message|email)`. XS, but this is CWE-184 by construction and should be labeled as a stopgap in the code so it doesn't get mistaken for the control.

**Why the severity is real.** This gate stands in front of `draft-queue.jsonl`, whose planned consumer runs in Kenneth's logged-in Chrome over raw CDP: untrusted web-sourced content + live credentials + a networked browser in one process [14]. That is the lethal trifecta from the 2026-07-11 brief. A type-check bug in front of a lethal-trifecta sink is not a nit — and the correct sequencing is that the gate reaches L1 **before** that consumer is written, not after.

### Auctus — the codebase already disagrees with itself about the default

`resolveOrgId(null)` in the Neon backend fails **open** to a shared `DEFAULT_ORG_ID`, while the Supabase path fails **closed** on the identical input [17]. Same product, two tenancy paths, opposite defaults — which means the answer to "what happens when identity is unknown?" is currently determined by an env var. That is CWE-636 [2] with a config switch on it. Latent today because `authRequired` is false; P0-class the instant per-request org auth lands. The rule to carry across: **when two code paths implement the same invariant, they must fail in the same direction, and the direction is deny.** Worth a grep for every other place the codebase has two implementations of one gate.

The contrast case is in the same repo and should be the template Ultron cites: Rev Engine's verified-count integrity holds because the funnel is the **sole producer** of the gate field [15]. Not because the check is clever — because there is no second writer to disagree with.

### Alt. Ego — where this lands next, and why RLS is the right shape

**Postgres RLS is already positive-assertion by construction**: with RLS enabled, a row is invisible unless a policy affirmatively grants it. That is L1 enforced by the database, and it is precisely why `[[supabase-rls]]` is the correct place for authorization and an app-layer flag is not. The failure mode is the same one from the June audit — **a table with no policy at all**, which is the omission case, and it is why Kenneth's three policy-less tables were a P0.

Two places the LLM-written-gate bug will recur in Alt. Ego, both worth designing before beta:

1. **Progression gates between Astra / Higher-Self / Brotherhood.** If the LLM mentor writes a profile field that unlocks a world, that is `blocked_by` with better branding. Unlock predicates must be derived from observable completion state (module rows, session counts), not from a mentor-written marker — L2. And the profile JSONB round trip is the sibling brief's loose-preserve case: strict-and-drop there would destroy Brotherhood fields on every Astra save.
2. **Mentor LAM tool authorization.** OWASP LLM06 is the standing rule: *"Implement authorization in downstream systems rather than relying on an LLM to decide if an action is allowed"* and *"Require a human to approve high-impact actions before they are taken"* [5]. Every mentor tool call must be authorized by RLS under the *user's* JWT, never by a flag the mentor emits and never under `service_role`.

### JARVIS — the third sibling, same shape

The cockpit goals frontmatter line-injection [17] is this bug from the attacker side rather than the producer-error side: `(?m)^owner:\s*(.+)$` validates *an* `owner:` line, an injected newline puts a second one earlier in the file, and the validated line is not the consumed line. Same lesson stated generally — **the gate must evaluate the exact value the sink consumes, not a value parsed from the same document by a different rule.** One canonical parse, one predicate, one consumer.

## How this connects to the wiki

- **Strengthens:** `[[jarvis]]` — the fourth instance of one defect class on this surface (`resolveOrgId` fail-open, HTTP-channel empty-token fail-open, goals owner-injection, this). Four ledger entries that should cite one concept page instead of each being logged as a one-off.
- **Strengthens / extends:** the 2026-07-30 shape-validation brief — same audit, adjacent P1. That one covers *shape*; this one covers *polarity*. Together they are the two halves of "what a trust boundary owes you": the data is what you think it is, **and** the default answer is no.
- **Strengthens:** `[[auctus-systems-and-ops]]` — Rev Engine `applyEvidenceGate` / `phone_verified` is promoted from "clean audit" to **the reference implementation** of sole-producer gating. It should be the thing Ultron points at in every future gate review.
- **Strengthens:** `[[supabase-rls]]` — reframes RLS as positive-assertion authorization enforced by the planner, which is why an unpoliced table is the omission case and therefore P0 rather than P2.
- **Strengthens:** `[[alt-ego]]` — names the two concrete surfaces (world-progression unlocks, mentor LAM tool auth) before they are built.
- **Builds on:** the 2026-05-27 prompt-injection / tool-use-authorization brief (authorization belongs downstream of the model) and the 2026-07-11 lethal-trifecta brief (why this specific gate is P1 and not P3).
- **Sharpens:** the 2026-06-30 channel-aware-authorization brief — that one showed one gate applied inconsistently across entrypoints; `resolveOrgId` is the same thing across *backends*, with opposite defaults.
- **Sharpens:** the 2026-06-12 TypeScript brief — `typeof x === "string"` is the runtime twin of a type assertion: it narrows the compiler's belief without establishing the property. CWE-1287 by name [18].
- **New pages worth writing:** `[[fail-closed-gate-design]]` (the L0→L3 ladder + the polarity table — the reusable artifact Ultron can cite instead of re-deriving each audit); `[[sole-producer-invariants]]` (the Rev Engine pattern generalized: a gate field with exactly one trusted writer); `[[frontmatter-type-coercion]]` (YAML 1.1 vs 1.2 Core vs hand-rolled, and why a parser swap is a security change).
- **Graph gap, still open from the sibling brief:** none of the 2026-07-29 Ultron network-cockpit audit or the last ~35 Vision briefs have source pages in `pages/sources/`. These are accumulating as a pile, not a graph. Worth one batch ingest pass.

## Where we're uncertain

- **The YAML-`null` parser-swap claim is by inspection, not execution.** `blockReason`'s final branch excludes `null` and YAML 1.2.2 Core resolves an empty scalar to null [10]; I could not construct `null` through the current hand-rolled parser to demonstrate it end-to-end.
- **js-yaml's boolean resolver was not read from source.** The repo layout changed at v5.2.2 and `lib/type/bool.js` 404s; a local `find` timed out. The YAML 1.2-vs-1.1 divergence is triangulated from the 1.2.2 spec source [10], the 1.1 type page [9], and PyYAML's resolver [11] — but "js-yaml specifically behaves this way" is **unverified**.
- **extro's write reach into `decisions.json` is inference**, from the absence of a `tools:` field in `.claude/agents/extro.md` and the absence of any deny rule in `.claude/settings.json`. Not tested by attempting a write.
- **I tested the parser, not the API route.** `canApprove` is computed in `parseContact` and Ultron independently verified the server re-checks before every verdict [14], but I did not drive the HTTP path this pass.
- **OWASP A01:2021 was not retrieved** (the page returned a redirect stub twice). The deny-by-default citation rests on the Authorization Cheat Sheet [4], which is adequate but is a different document.
- **The design-patterns paper's per-pattern definitions came through a PDF summarizer, not a verbatim section read** [7]. Treat those one-liners as paraphrase; the abstract and author list are verbatim.
- **The common-mode/independence argument is reasoning, not a cited result.** Knight & Leveson's N-version experiment is the canonical evidence and I did not read it this pass — the argument stands on its own structure, but it is not primary-sourced.
- **Versions/date:** all measurements 2026-07-31 against the working-tree `network-parse.mjs` (mtime 2026-07-30 11:13), Node 24.13.1, 18 live contact files.

## If Kenneth wants to push further

1. **Property-based testing on the gate, not example-based.** The current suite is 29 hand-written examples, and every residual I found is a string nobody thought to write down — which is the failure mode of example-based tests against an unbounded producer. A generator that emits plausible extro-style block phrasings and asserts `canApprove === false` would have caught all 8 in one run. Worth a `fast-check` pass and worth generalizing to the Auctus funnel gates.
2. **Send Ultron a re-audit delta with the measured residual table** and ask specifically whether any *other* gate in the repo is keyed on an optional field written by an LLM — grep candidates: `boutique-filter.py`, the goal-runner's `owner:`/`gate:` fields, the Alt. Ego mentor's tool-permission path. This brief's value multiplies if it turns into a repo-wide sweep for one pattern rather than a fix on one file.

## Sources

Accessed 2026-07-31. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Saltzer & Schroeder, "The Protection of Information in Computer Systems" (Proc. IEEE 63:9, 1975), §I.A.3 Basic Principles.** https://web.mit.edu/Saltzer/www/publications/protection/Basic.html — fail-safe defaults ("base access decisions on permission rather than exclusion"; permission-based mistakes "fail by refusing permission, a safe situation"), complete mediation, economy of mechanism, separation of privilege. The load-bearing citation of this brief. Tier: **primary**.
2. **CWE-636: Not Failing Securely ('Failing Open').** https://cwe.mitre.org/data/definitions/636.html — "its design requires it to fall back to a state that is less secure than other options that are available"; ChildOf CWE-657 (Violation of Secure Design Principles) and CWE-755. Tier: **primary**.
3. **CWE-184: Incomplete List of Disallowed Inputs.** https://cwe.mitre.org/data/definitions/184.html — denylist incompleteness; "high likelihood of missing" variants; allowlist mitigation. The class the current prose regex belongs to. Tier: **primary**.
4. **OWASP Authorization Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html — "Deny by Default"; "Validate Permissions on Every Request"; least privilege. Tier: **primary**.
5. **OWASP Top 10 for LLM Applications 2025 — LLM06:2025 Excessive Agency.** https://genai.owasp.org/llmrisk/llm062025-excessive-agency/ — "Implement authorization in downstream systems rather than relying on an LLM to decide if an action is allowed"; "Require a human to approve high-impact actions before they are taken"; missing autonomy checks. Tier: **primary**.
6. **Debenedetti, Shumailov, Fan, Hayes, Carlini, Fabian, Kern, Shi, Terzis, Tramèr — "Defeating Prompt Injections by Design" (CaMeL), arXiv:2503.18813 (24 Mar 2025, rev. 24 Jun 2025).** https://arxiv.org/abs/2503.18813 — control and data flow extracted from the *trusted* query so untrusted data "can never impact the program flow"; capability-based policies at tool-call time; 77% of AgentDojo tasks with provable security. Abstract read; full paper not read this pass. Tier: **primary**.
7. **Beurer-Kellner et al. — "Design Patterns for Securing LLM Agents against Prompt Injections," arXiv:2506.08837 (10 Jun 2025, rev. 27 Jun 2025).** https://arxiv.org/pdf/2506.08837v2 — Action-Selector, Plan-Then-Execute, LLM Map-Reduce, Dual LLM, Code-Then-Execute, Context-Minimization. Abstract verbatim; per-pattern definitions via PDF summarization, treat as paraphrase. Tier: **primary**.
8. **RFC 9413 — Maintaining Robust Protocols (IAB, 2023).** https://www.rfc-editor.org/rfc/rfc9413.html — §4.1/§4.2 on how tolerating unexpected input entrenches errors; §5.1 "Choosing to generate fatal errors for unspecified conditions instead of attempting error recovery can ensure that faults receive attention." Tier: **primary**.
9. **YAML 1.1 Type Repository — `tag:yaml.org,2002:bool`.** https://yaml.org/type/bool.html — regex `y|Y|yes|Yes|YES|n|N|no|No|NO|true|True|TRUE|false|False|FALSE|on|On|ON|off|Off|OFF`. Tier: **primary**.
10. **YAML 1.2.2 specification source, `spec/1.2.2/spec.md` §"Core Schema" (yaml/yaml-spec, GitHub API).** https://github.com/yaml/yaml-spec — Core Schema is "an extension of the JSON schema"; bool resolves only `true \| True \| TRUE \| false \| False \| FALSE`; empty scalar resolves to `tag:yaml.org,2002:null`; unmatched plain scalars resolve to `str`. Read from spec source because yaml.org's rendered page truncated before Ch. 10. Tier: **primary**.
11. **PyYAML `lib/yaml/resolver.py` (main branch).** https://github.com/yaml/pyyaml — `add_implicit_resolver('tag:yaml.org,2002:bool', ...)` still carries the YAML 1.1 `yes|no|on|off` regex with first-chars `yYnNtTfFoO`. Tier: **primary** (source).
12. **`jarvis-ui/apps/web/lib/network-parse.mjs`, working tree @ 2026-07-31 (untracked).** `GATE_FIELDS` `:406`, placeholder regexes `:415-429`, `isUnresolvedGateValue` `:440`, `blockReason` `:468-486`, `parseContact`/`canApprove` `:498-568`, `parseFrontmatter` `:222-256`; `network.ts:50-59` REL paths. Tier: **primary** (source).
13. **Measured runs, 2026-07-31, Node 24.13.1.** `parseContact` driven over all 18 live contact files plus 17 block-signal variants and 22 gate-field variants; outputs reproduced in the tables above. Tier: **primary** (measurement).
14. **Ultron audit — /network cockpit, 2026-07-29.** `JARVIS/wiki/raw/agents/ultron/2026-07-29-network-cockpit.md` — the origin P1, the P2 presence-vs-resolved finding, the draft-queue trust-contract finding, and the verified-clean write-path baseline (server refuses independently of the UI for every verdict). Tier: **primary** (in-repo, live-reproduced).
15. **Ultron audits — Rev Engine funnel (2026-07-11) and V2 verified-count integrity (2026-07-29).** `wiki/raw/agents/ultron/2026-07-11-rev-engine-funnel.md`; ledger entry 2026-07-29 — `applyEvidenceGate` (evidence.ts:41-61) contiguous-substring evidence check; `phone_verified`/`email_verified`/`status` sole-producer invariant; `qualifiedColumns()` exclusion; `mapDisqualifiedRow` hardcoded. The contrast case. Tier: **primary** (in-repo).
16. **`areas/network/contacts/*.md` and `areas/network/state.md` @ 2026-07-31.** `bill-cody.md` (`blocked_by: kimberly-unger.md`, `## ⚠ HARD RULE — gated behind…`, the three-condition prose release rule, "Draft to be written in the 2026-10-27 pass"); `joseph-sellitto.md`; `joseph-brecher.md`; `kimberly-unger.md` (`first_touch: ""`); `state.md:132-141` STANY staging. Tier: **primary** (in-repo).
17. **`areas/learning/security-ledger.md` @ 2026-07-31.** 2026-07-11 `resolveOrgId(null)` → `DEFAULT_ORG_ID` fail-open (Supabase path fails closed on the same input); 2026-06-22 HTTP text channel `_authorized()` returns True on empty token; 2026-07-11 cockpit goals frontmatter line-injection defeating `(?m)^owner:` validation. Tier: **primary** (in-repo).
18. **CWE-1287: Improper Validation of Specified Type of Input.** https://cwe.mitre.org/data/definitions/1287.html — the exact name for `typeof data.blocked_by === "string"`. Cited through the 2026-07-30 shape-validation brief; not re-fetched this pass. Tier: **primary** (cited-through).

### Triangulation notes

- **"Base access decisions on permission rather than exclusion"**: Saltzer & Schroeder 1975 [1] states the principle and the asymmetry argument; CWE-636 [2] classifies the violation as a *design-principle* violation (ChildOf CWE-657); CWE-184 [3] independently derives "prefer allowlist" from a different angle (incompleteness of enumeration); OWASP [4] restates it as a testable requirement. Four independent primaries, full convergence across 50 years. **Confirmed.**
- **"YAML boolean resolution is schema-dependent and the schemas disagree"**: YAML 1.1 type page [9] and PyYAML's live resolver [11] give the wide set; the YAML 1.2.2 spec source [10] gives the narrow set and explicitly frames Core as an *extension of the JSON schema*. Two spec generations plus one implementation. **Confirmed.** The jarvis third variant is read from source [12].
- **"The shipped fix still fails open on ordinary phrasings"**: measured directly [13] against the working-tree parser [12], cross-checked against the phrasings actually used in the repo's own contact files and state.md [16]. **Confirmed by execution.** *Refutation attempted:* I checked whether the two live blocked contacts would survive the residual — they do, but only via the substring "HARD RULE," not via "gated behind," which is what makes the coverage coincidental rather than designed.
- **"Authorization must not be derived from LLM-written data"**: OWASP LLM06 states it as prescription [5]; CaMeL derives it from control-flow/data-flow separation and demonstrates it empirically on AgentDojo [6]; the design-patterns paper reaches the same place via a pattern taxonomy [7]. Three independent primaries, one standards body and two research groups. **Confirmed.**
- **Could neither confirm nor refute:** whether a spec-compliant YAML parser is actually on the roadmap for this file (making the `null` fail-open live rather than latent), and whether extro has ever written outside `contacts/` in practice. Both are structural risks stated as such, not incidents.
