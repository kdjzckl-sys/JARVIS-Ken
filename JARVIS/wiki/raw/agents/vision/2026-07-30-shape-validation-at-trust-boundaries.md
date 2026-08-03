---
agent: vision
query: Shape validation vs. syntactic validation at a trust boundary — why JSON.parse succeeding is not evidence the data is what you expect, and how a schema check at the read boundary makes the silent-empty-read → overwrite failure structurally unrepresentable
date: 2026-07-30
mode: concept
domain: secure-coding
top_finding: The danger is never the bad parse — it is a lossy read feeding a whole-file write. And the reflexive fix re-creates the bug: `z.object()` and valibot `object()` BOTH strip unknown keys by default, so a naive schema on a read→write round trip silently destroys exactly the data it was added to protect. Strict-or-preserve is the real decision; bare `z.object()` is neither.
applies_to: [jarvis, auctus, alt-ego]
connects_to: [jarvis, auctus-systems-and-ops, alt-ego, supabase-rls, supabase-auth-model, propsignal-ai, spec-code-drift]
---

# Shape validation vs. syntactic validation at a trust boundary

VERIFY: (1) `jarvis-ui/apps/web/lib/network.ts`, `lib/network-parse.mjs`, `lib/network-parse.test.mjs` are **untracked in git** (`??`), not gitignored — the P1 fix exists only on disk on a surface that was already destroyed once by a wipe. (2) The security ledger still lists the 2026-07-29 P1-2 as `open`, but the fix is implemented in the working tree — ledger and repo disagree. (3) `recordDecision` has an **unguarded intra-process lost-update window** (`network.ts:524` → `:548` → `:563`, no mutex) that Ultron's audit did not flag.

## Mode

**concept** — this is craft Kenneth is building for retention, not a single fact-check, and it is the explicit follow-up the 2026-06-12 TypeScript brief named ("dossier: zod + TS inference — runtime validation at the trust boundary... **this is the missing half**: TS guarantees nothing about data crossing the network boundary"). It has dossier density on the zod/valibot specifics because that is where the non-obvious trap lives.

## Answer

`JSON.parse` answers exactly one question: *is this byte sequence well-formed per the RFC 8259 grammar?* [1] It answers nothing about shape, and TypeScript actively hides that — `lib.es5.d.ts` types the return as `any` and documents `@throws {SyntaxError}` as the only failure mode [2]. So `JSON.parse(text) as Partial<DecisionsFile>` is a compile-time assertion with **zero** runtime effect: you told the compiler what you hoped for, and it believed you.

The load-bearing part is not the bad read. It is that **a lossy read feeding a whole-file write converts a recoverable disk state into an irreversible erasure.** A read that drops 3 unrecognized records is a display bug; the same read followed by `writeFile(everythingIRead)` is data destruction with an HTTP 200 and an empty error array. That round trip — not the parser — is the vulnerability.

And the reflexive fix contains the same bug. Zod 4: *"By default, unrecognized keys are **stripped** from the parsed result"* [5]. Valibot: *"The `object` schema removes unknown entries... neither validated nor added to the output"* [8]. Drop a bare `z.object()` into a read→write round trip and you have rebuilt the original failure with a schema's blessing on top. The real decision at a read boundary is **strict (throw) vs. preserve (`looseObject`/`catchall`)** — chosen by *who else writes this file* — and `z.object()` is neither.

## How it works

### Three tiers of validity, and what checks each

| Tier | Question | Who checks it | Failure mode when skipped |
|---|---|---|---|
| **Syntactic** | Does it match the JSON grammar? | `JSON.parse` — and *only* this | `SyntaxError`. Loud. |
| **Structural / shape** | Is the root an object? Does `.decisions` exist and is it a plain object? Does each record have the fields? | **Nothing, by default.** | **Silent.** `undefined`, `[]`, `""` all flow onward wearing the type you asserted. |
| **Semantic** | Is `decision` one of `yes|no|hold`? Is `decided_at` a real date? Does the slug name a contact that exists? | Business logic | Wrong action on well-formed data. |

OWASP splits this two ways — *"Syntactic validation... enforce correct syntax of structured fields"* vs *"Semantic validation... enforce correctness of their values in the specific business context"* [9]. I'm splitting the syntactic half again, because **the entire jarvis bug lives in the gap between tier 1 and tier 2**, and collapsing them is what makes it invisible. MITRE names this gap directly: **CWE-1287, Improper Validation of Specified Type of Input** — *"receives input that is expected to be of a certain type, but it does not validate or incorrectly validates that the input is actually of the expected type"* (ChildOf CWE-20) [11].

RFC 8259 is explicit that the grammar is all it defines. Objects are unordered, duplicate names are only `SHOULD` be unique — *"When the names within an object are not unique, the behavior of software that receives such an object is unpredictable. Many implementations report the last name/value pair only"* — and *"A JSON parser MUST accept all texts that conform to the JSON grammar. A JSON parser MAY accept non-JSON forms or extensions"* [1]. Nothing in the format carries a shape contract. If you want one, you supply it.

### How the `any` lie propagates

TypeScript 5.9.3, `lib.es5.d.ts:1163`, verbatim from the local install:

```ts
/** @throws {SyntaxError} If `text` is not valid JSON. */
parse(text: string, reviver?: (this: any, key: string, value: any) => any): any;
```

`any` is bidirectionally assignable, so it silently satisfies every downstream annotation. `as Partial<DecisionsFile>` doesn't narrow anything — it just stops the compiler asking. Every property access after that point is unchecked, and `Partial<>` makes it worse by telling the compiler that every field being `undefined` is *expected and legal*.

The handbook's own fix is the first move, and it uses `JSON.parse` as the motivating example [3]:

> "The `unknown` type represents *any* value. This is similar to the `any` type, but is safer because it's not legal to do anything with an `unknown` value"
> ```ts
> function safeParse(s: string): unknown { return JSON.parse(s); }
> // Need to be careful with 'obj'!
> ```

Annotating `const parsed: unknown = JSON.parse(text)` costs one word and converts every unchecked access downstream from a silent runtime bug into a **compile error at the exact site that needs the check**. That is the cheapest available win and it needs no dependency.

### Parse, don't validate

Alexis King's 2019 framing is the design principle [4]:

> "The difference between validation and parsing lies almost entirely in **how information is preserved**."

A *validator* returns a boolean or void and throws the proof away — the caller still holds the wide type and has to remember what was checked. A *parser* returns a **refined type** that carries the proof in its shape, so downstream code cannot forget. King also names the failure mode from LANGSEC: **shotgun parsing** — *"parsing and input-validating code is mixed with... processing code"* — which risks acting on partially-valid input before you know it's invalid, forcing state rollback.

That is a literal description of the original jarvis loop: it iterated, built `out` incrementally, *decided validity per record while already constructing the result*, and then acted on the half-built object. The rules that follow: **push the burden of proof upward** (validate once at the boundary, hand refined types inward), **use a data structure that makes illegal states unrepresentable**, and **let your datatypes inform your code, not the other way around** [4].

### Where the check belongs, and "caught" vs "unrepresentable"

**At the read boundary, before anything mutates.** Not at the write — by the time the write path sees the object, its input is already the product of the lossy read. The write path cannot distinguish "the file legitimately has 4 records" from "the file has 7 and I understood 4."

The difference between *caught* and *structurally unrepresentable* is whether the **type flowing downstream can express "partial"**:

- `readDecisions(): Promise<DecisionsFile>` with a total parse-or-throw contract → **no caller can hold a partial read.** The bad state has no representation. This is the correct shape and it is what the current code implements.
- `readDecisions(): Promise<{ file: DecisionsFile; errors: string[] }>` → every caller must *remember* to check `errors` before writing. That's a convention, and conventions decay. It's "caught," not "unrepresentable."

Discipline that depends on remembering is not a control. Make the function's return type unable to express the bad state, and there is nothing to remember.

### The zod/valibot patterns that actually matter here

Versions as of 2026-07-30: **zod 4.4.3**, **valibot 1.4.2**.

**1. `parse` vs `safeParse`.** `.parse()` throws a `ZodError` carrying an `issues` array; `.safeParse()` returns a discriminated union — `{ success: true; data: T }` or `{ success: false; error: ZodError }` [6]. Nice detail: `success` is a literal discriminant, so `if (r.success)` narrows `r.data` — the compile-time pattern from the 2026-06-12 brief showing up as the library's runtime API.

**The trap:** `safeParse` + `if (!r.success) return emptyStore()` **is the original bug with a schema bolted on.** The schema is not the safety. The *disposition of the failure* is the safety. For a read that feeds a write, the only correct dispositions are throw or return-a-refusal-the-write-path-honors.

**2. The default strips — this is the big one.** Zod 4 [5]:
> "By default, unrecognized keys are *stripped* from the parsed result:"
> ```ts
> Dog.parse({ name: "Yeller", extraKey: true }); // => { name: "Yeller" }
> ```

Valibot 1.x [8]: *"The `object` schema removes unknown entries. This means that entries that you have not defined in the first argument are neither validated nor added to the output."*

On a read-only path this is harmless (arguably good — it's implicit allowlisting). **On a read→write round trip it is silent data destruction, identical in kind to `Object.entries(parsed.decisions || {})`.** Someone adds a field to `decisions.json` by hand or from another process; your schema strips it; your next write persists the strip. You have automated the failure.

The real options:

| Need | Zod 4 | Valibot 1.x |
|---|---|---|
| Unknown key = corruption, refuse | `z.strictObject({...})` — "throws an error when unknown keys are found" [5] | `strictObject()` — "forbids unknown entries and returns an issue for the first unknown entry found" [8] |
| Unknown key = a newer writer, keep it | `z.looseObject({...})` or `.catchall(z.unknown())` [5] | `looseObject()` — "allows unknown entries and adds them to the output" [8] |
| Unknown keys allowed but must be typed | `.catchall(z.string())` — "a *catchall schema* that will be used to validate any unrecognized keys" [5] | `objectWithRest()` [8] |
| Silently drop them | `z.object()` — **the default. Almost never what you want at a read→write boundary.** | `object()` |

Zod 4 deprecated `.strict()`, `.passthrough()` and `.strip()` in favor of the top-level constructors — *"These methods are generally no longer necessary. Instead use the top-level `z.strictObject()` and `z.looseObject()` functions"* — though they remain for backwards compatibility and will not be removed [7]. **Version-sensitive:** three of Kenneth's packages pin `zod 3.23.8`, where the method form is current, not legacy.

**3. Discriminated unions.** `z.discriminatedUnion(key, [...])` uses a literal discriminant to pick the member [5] — the runtime twin of the compile-time pattern. Two uses here: versioned file formats (`z.discriminatedUnion("version", [V1, V2])` — see the counter-case below), and JARVIS's agent-bus dispatch envelopes, where the payload shape depends on the verb.

**4. `.optional()` and `.default()` will hand the bug straight back.** `.default()` short-circuits when input is `undefined` [5]. So:

```ts
// This is the ORIGINAL BUG, re-expressed in zod.
const Bad = z.object({ decisions: z.record(K, Decision).default({}) });
Bad.parse({ "michael-gormally:0": {...} });  // => { decisions: {} }   ← success:true, verdict gone
```

That is `Object.entries(parsed.decisions || {})` with more ceremony. `.optional()` is the same hole with an extra step.

**The rule: at a read→write boundary, any field whose absence is indistinguishable from emptiness must be REQUIRED.** Defaults belong at *input* boundaries — a request body where a client legitimately omits an optional param — not on state files you will write back. The two boundaries look identical in code and have opposite correct answers.

**5. Validate the keys, not just the values.** `z.record(keySchema, valueSchema)` (zod 4 requires both args) puts the key regex *inside* the schema rather than in a separate function the loop has to remember to call. In the jarvis case the key format (`<slug>:<0-99>`) is precisely what caused records to be dropped, so it belongs in the contract.

**6. One artifact, not two.** The strongest argument for a schema over hand-rolled checks isn't correctness today — it's `type T = z.infer<typeof Schema>` [6]. Hand-rolled: the interface and the checks that enforce it are two artifacts that can drift. Add a field to the interface, forget the check, and you are silently back to `any`-shaped trust. With inference, **drift is unrepresentable** — the same argument as the whole brief, one level up.

### Read-modify-write of a whole file: three distinct hazards

**(a) Partial-drop persistence.** Covered above. Fix: count what you dropped, throw if non-zero, and have the write path independently refuse.

**(b) Lost update / TOCTOU — atomic replace does not save you.** POSIX `rename()` guarantees *"the action of the function be atomic"* and that *"a link named `new` shall remain visible to other threads throughout the renaming operation and refer either to the file referred to by `new` or `old` before the operation began"* [14]. That is **torn-write safety**: no reader ever sees half a file. It says **nothing** about two writers who both read version *N* and both write *N+1*. The second wins; the first's record vanishes with no error anywhere. Same class as the write-skew material in the 2026-06-14 brief — atomicity of the *store* is not serializability of the *transaction*.

Real fixes, cheapest first: serialize the critical section through a single in-process promise chain (~5 lines, closes intra-process only); or **compare-and-swap** — capture `file.updated` (or the file's mtime) at read, refuse the write if it changed since, return 409, client re-reads and retries. CAS is the more honest fix because it also covers a future second writer.

**(c) Append-only sidesteps both.** `fs.appendFile` never reads, so there is no window and nothing to drop — which is exactly why Ultron marked `appendDraftQueue` clean and `writeDecisions` risky [15]. **Architectural lesson: prefer append-only + fold whenever the data is a log of decisions rather than a mutable document.** `decisions.json` is literally an event log stored as a map; storing it as a map is what created the round trip.

### The counter-case: when strict at a read boundary is WRONG

Schema evolution. If another producer also writes the file — a newer deploy, a different service, or a non-deterministic LLM agent — then `strictObject()` turns **every field the other writer adds into a hard failure**, and you have baked a deployment-ordering dependency into a data format. Strict-and-throw is a *coupling*, and on a file with multiple writers it is the wrong one.

The industrial answer is **preserve unknowns rather than reject them**, and Protocol Buffers is the direct precedent. proto3 *"messages preserve unknown fields and include them during parsing and in the serialized output, which matches proto2 behavior"* [13] — Google shipped this because discarding them destroyed data on round trip through an intermediate service, which is the jarvis failure at internet scale. The protobuf docs even name the mechanism of loss: unknown fields are dropped by *"field-by-field copying instead of using message-oriented APIs"* — i.e. **the moment you rebuild the object key by key (`out.decisions[key] = norm`) you drop everything you didn't enumerate.**

So, strictness without breaking migration, three moves:

1. **Preserve, don't drop.** `looseObject` / `.catchall(z.unknown())` on the container; strict schemas on the fields you *do* claim to understand. "I validated everything I claimed to understand, and I did not destroy what I didn't."
2. **Still refuse to write on an unexplained drop.** Preserving unknown *keys* is forward-compat; silently dropping *malformed known* records is still the bug. Count and throw.
3. **Version the format explicitly.** A `version` field + `z.discriminatedUnion("version", [V1, V2])` makes migration typed and deliberate instead of implicit and lossy. Protobuf's other rule ports directly: *"Field numbers should never be reused"* [13] — the key-space equivalent is never recycling a key name for a new meaning.

**Decision rule: strict where you are the only writer and the file is your state; loose-plus-preserve where anyone else writes it.** For jarvis that maps exactly onto the two files — `decisions.json` (cockpit is the sole writer → strict) vs `contacts/*.md` (extro rewrites daily → must preserve).

### One footnote on `JSON.parse` and prototype pollution

`JSON.parse` itself creates **own data properties**, so a `"__proto__"` key becomes an ordinary own property rather than a prototype write. `(needs primary source — ECMA-262 §25.5.1 / InternalizeJSONProperty; tc39.es and 262.ecma-international.org both returned only the table of contents through the fetcher on three attempts.)` The pollution risk appears when you **merge** the parsed object — recursive merge, `Object.assign` into a shared target, lodash `merge` — which is why the CVE tail lands on parser *wrappers* (JSON5 GHSA-9c47-m6qq-7p4h, `deep-parse-json` CVE-2022-42743) and not on `JSON.parse` [18, scraped]. Ultron independently verified the concrete behavior on this exact code path and found it closed [15]. Not load-bearing here; do not cite it as spec-confirmed.

## How this applies to Kenneth's stack

### JARVIS — /network cockpit (the originating P1, and three things the ledger doesn't say)

**1. The fix is implemented — and it is not in git.** I read `lib/network.ts` this pass. Lines 162-168 carry the comment *"SHAPE, NOT JUST SYNTAX. `JSON.parse` succeeding is not evidence the data is what we expect"*, and the implementation is Ultron's proposed fix in substance: `const parsed: unknown = JSON.parse(cleanText)` (`:169`), an `isPlain` guard (`:170-171`), three shape throws for non-object root / non-object `.decisions` / populated-file-with-no-`.decisions` (`:173-186`), an `unreadable[]` accumulator (`:191-196`), and the `unreadable.length → throw` (`:202-209`). It even adds something Ultron didn't specify and should have: `if (!(e instanceof SyntaxError)) break;` (`:216`) — retry only a torn read, never a deterministic shape error. The adjacent P1-1 is done too: `isUnresolvedGateValue` and positive-assertion `blockedBy` are both live in `network-parse.mjs`.

**But:**
```
$ git status --short jarvis-ui/apps/web/lib/
?? jarvis-ui/apps/web/lib/network.ts
?? jarvis-ui/apps/web/lib/network-parse.mjs
?? jarvis-ui/apps/web/lib/network-parse.test.mjs
$ git check-ignore -v jarvis-ui/apps/web/lib/network.ts   # exit 1 — NOT ignored
$ git ls-files jarvis-ui/apps/web/lib/ | wc -l            # 45 siblings ARE tracked
```
Untracked, not gitignored — they were simply never `git add`ed. **This surface was already destroyed once for exactly this reason** (memory: `/network` rebuilt 2026-07-29 because a clone wiped it and it wasn't in git history; the 2026-07-28 restore deleted all gitignored files). A shape-validation fix that isn't in version control has a half-life. **The single highest-value action on this entire topic is `git add` those three files and commit.** Everything else in this brief is theory until that's done.

**2. Reconcile the ledger.** `areas/learning/security-ledger.md` lists the 2026-07-29 P1-2 (and P1-1) as `open`. The working tree says otherwise. A stale `open` entry costs Ultron a wasted re-audit and, worse, tells Kenneth a live gap exists where none does — which erodes trust in the ledger, and the ledger's whole value is that it's trustworthy. Move both to `fixed` **after** the commit lands, and note *"fix was untracked for N days"* — that's the durable lesson, not the fix.

**3. The lost-update race Ultron missed.** `recordDecision` runs `await readNetwork()` (`:524`) → `await readDecisions()` (`:548`) → mutate → `await writeDecisions(file)` (`:563`) with **no mutex** — grep for `mutex|lock` returns only the module comment *"One writer per file means no cross-process lock is needed."* That's true for *cross-process* and irrelevant to *intra-process*: Node is single-threaded but every `await` yields the event loop, so two concurrent POSTs interleave in that window and the second write clobbers the first record. Two fast clicks on two different contacts can drop a verdict — silently, with two 200s. Confirmed by inspection; **not reproduced with concurrent requests this pass.** Fix: serialize `recordDecision` through a tail promise, or CAS on `file.updated`. Worth sending back to Ultron as an audit-delta.

**4. Keep the hand-rolled version for now; add zod when the shape changes.** The current implementation is correct and tested (29/29). Adding a dependency to an *untracked* file is the wrong order of operations. When a second field lands on `DecisionRecord`, convert — and when you do: **`z.strictObject` for the root** (sole writer; an unknown top-level key means this isn't the file you think it is), **`z.record(DecisionKeySchema, DecisionSchema)`** so `^[a-z0-9][a-z0-9-]{0,79}:\d{1,2}$` lives in the schema, and **no `.default({})` on `decisions`** — that one call reinstates the entire original bug. Zod is already in the house: `zod 3.23.8` pinned in `jarvis-mcp-calendly`, `jarvis-mcp-linkedin`, and `jarvis-reels`; the MCP SDK wants `^3.25 || ^4.0`.

**5. The `blocked_by` gate is the same disease in a different organ.** `typeof data.blocked_by === "string"` is a *type check standing in for a shape contract* — CWE-1287 by name [11]. The producer is an LLM, and a non-deterministic writer will emit `true`, `"true"`, `[]`, and a prose section, all meaning "blocked." **Never gate on one optional, loosely-typed key written by a non-deterministic producer.** Two valid answers: make it required with an enumerated type so a bad write fails loudly at the producer, or take multiple independent signals and OR them for *blocked* / AND them for *allowed*. The shipped fix does the latter. In schema form: `blocked_by: z.union([z.string().min(1), z.literal(true)]).optional()` — and note `.optional()` **is** correct here, because absence genuinely means "not blocked" and this file has a foreign writer. Same operator, opposite verdict, one file over. That's the whole skill.

### Auctus — deals.json is the same file, one venture over

The BOM wipe is the instructive contrast, and it's the reason to distrust "it failed loud, so we're fine." That one **failed loud** — `JSON.parse` threw on `﻿` — and *still* lost `phone_verified`, because the downstream CSV rebuild treated "couldn't read" and "nothing there" as the same thing. **Fail-loud on the read is worth nothing if the write path doesn't independently refuse.** `network.ts` now has both layers (throw at `:202`, plus `snapshot.errors.length → 409` at `:527`); that redundancy is the actual fix, not either half.

The shipped deals.json remedy was BOM-strip + merge-preserve + replay — a *recovery* answer. The *structural* answer is the same one as here: shape-assert the root, count what you dropped, refuse the write on a non-empty error list. `boutique-filter.py` is logged as "atomic BOM-safe, fail-closed," so the Python side got the lesson. **I did not read `lib/deals.ts` this pass — whether the TS side has a dropped-count gate or only the BOM strip is unverified.** One grep.

Note also: `readDecisions` returns `emptyDecisions()` when the file is *absent* (`:155`) and throws when it is *present-but-unusable*. That distinction is correct and it is exactly the one deals.json collapsed. Preserve it.

### Alt. Ego — where this bites next, and it isn't a JSON file

1. **Server Actions / route handlers.** `await req.json()` is `any` by the identical mechanism. Every mutation endpoint should `safeParse` a `strictObject` and 400 on failure. **This is the input boundary where `.default()`/`.optional()` are correct** — a client omitting an optional param is not a state file missing a key.
2. **Supabase query results.** Generated types *assert* the DB shape without *checking* it. Rename a column and the type says one thing while the row says another. Schema-parsing rows at the boundary catches the drift the generated types promise but don't enforce — the runtime half of the 2026-06-12 compile-time argument.
3. **The round trip exists in Postgres, and RLS does not save you.** `SELECT` a JSONB profile blob → mutate in app code → `UPDATE` the whole column **is** `readDecisions`/`writeDecisions` with a database underneath. `[[supabase-rls]]` decides *which row* you may write; it has nothing to say about whether the JSON you write has lost half the keys you didn't understand. For Astra / Higher-Self / Brotherhood state on one profile, **this is the schema-evolution counter-case, live, in his highest-stakes product**: strict-and-drop there would destroy Brotherhood fields every time Astra saved. Use `jsonb_set` / a partial update so you only write the path you changed, or run the round trip through loose+preserve. And the lost-update problem is identical at row level, except Postgres gives you real tools a flat file doesn't — `SELECT ... FOR UPDATE`, or a `version` column with `WHERE version = $n` (see 2026-06-14 write-skew).

## How this connects to the wiki

- **Strengthens:** `[[jarvis]]` — third instance of one failure class on this surface (deals.json BOM wipe → writeDeals rename drop → decisions.json shape read). This brief is the concept those three ledger entries should cite instead of each being logged as a one-off.
- **Strengthens:** `[[auctus-systems-and-ops]]` — deals.json lineage; the "failed loud and still lost data" contrast is the sharpest teaching case in the repo.
- **Strengthens:** `[[alt-ego]]` — the JSONB profile round trip is the next instance, and it's the *loose-preserve* variant, not the strict one.
- **Strengthens:** `[[supabase-rls]]` — sharpens the boundary again: RLS is row authorization; shape validation is payload integrity. Neither substitutes for the other, same as the RLS-vs-parameterization split in the 2026-06-06 brief.
- **Strengthens:** `[[spec-code-drift]]` — the legacy contact-keyed record at `CRM-SPEC.md:136` is a clean drift instance where the **code was narrower than the spec it explicitly cited**, and the spec said "dropped on read" while the code deleted from disk.
- **Builds on:** the 2026-06-12 TypeScript brief, which named this exact follow-up as "the missing half." That brief supplies the compile-time half (discriminated unions, `never` exhaustiveness, make-illegal-states-unrepresentable); this one supplies the runtime half at the boundary where the compiler's guarantees stop.
- **Graph gap worth flagging:** only 2 of 36 Vision briefs and 2 of the Ultron briefs have source pages in `pages/sources/` — `2026-05-25-vision-supabase-row-level-security` and `2026-05-26-vision-jwt-vs-sessions-supabase-nextjs`. The 2026-07-29 network-cockpit audit that generated this topic is **not ingested**. The compounding these briefs are supposed to feed is not happening; they're a pile, not a graph.
- **New pages worth writing:** `[[parse-dont-validate]]` (the design principle, language-agnostic); `[[read-modify-write-hazards]]` (partial-drop + lost update + why atomic replace is not enough — the node Ultron can cite in every future file-writer audit); `[[schema-evolution-unknown-fields]]` (protobuf precedent, strict-vs-preserve decision rule). Plus the two still-unwritten pages proposed on 2026-06-12: `[[typescript-correctness]]` and `[[make-illegal-states-unrepresentable]]`.

## Where we're uncertain

- **ECMA-262 §25.5.1 / `InternalizeJSONProperty` raw spec text: not retrieved.** `tc39.es/ecma262/multipage/structured-data.html` (twice, incl. `#sec-json.parse`) and `262.ecma-international.org/15.0/` all returned only the table of contents through the fetcher. The `__proto__`-becomes-an-own-property claim rests on a search summary [18, scraped] plus Ultron's empirical check on this code path [15] — **not on the spec.** Flagged, not load-bearing.
- **Zod's default-strip** is confirmed from two independent official pages — `zod.dev/api` (verbatim + the `Dog.parse` example) [5] and the v4 migration guide's deprecation note [7]. `zod.dev/basics` did not repeat it. Solid.
- **Version-sensitivity is real here.** `.strict()`/`.passthrough()` are deprecated in **zod 4** only; in the `zod 3.23.8` Kenneth pins in three packages, the method form is current, not legacy. Versions checked 2026-07-30: zod 4.4.3, valibot 1.4.2, TypeScript 5.9.3 (local `jarvis-ui/node_modules`).
- **`lib/deals.ts` not read this pass** — "deals.json still lacks a dropped-count gate" is stated as a thing to check, **not a finding.**
- **The `recordDecision` lost-update race is confirmed by inspection, not by test.** No mutex exists and three `await`s sit between read and write; I did not fire concurrent requests to demonstrate a dropped verdict.
- **I read `recordDecision` only** — whether every other path into `writeDecisions` honors `snapshot.errors` is unverified.
- **Valibot docs carry no version stamp** on the objects guide; behavior stated is what's published as of 2026-07-30 against valibot 1.4.2.

## If Kenneth wants to push further

1. **Send Ultron a two-item audit delta on this surface:** the `recordDecision` intra-process lost-update window (`:524`→`:548`→`:563`), and a check of whether `readDeals` has a dropped-count gate or only the BOM strip. Both are XS, both are the same class, and one of them is in the money path.
2. **A `[[read-modify-write-hazards]]` dossier with a decision table** — append-only vs. CAS vs. mutex vs. row-level `FOR UPDATE`, keyed by *number of writers* × *is the data a log or a document*. That's the reusable artifact: every future Ultron audit of a file writer or a JSONB update could cite one table instead of re-deriving. Alt. Ego's profile-state design needs it before beta, not after.

## Sources

Accessed 2026-07-30. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **RFC 8259 — The JavaScript Object Notation (JSON) Data Interchange Format.** https://www.rfc-editor.org/rfc/rfc8259.txt — §4 duplicate-name unpredictability, §9 "MUST accept all texts that conform to the grammar," §12 security. Establishes that the format defines grammar and not semantics. Tier: **primary**.
2. **TypeScript 5.9.3 `lib/lib.es5.d.ts:1155-1163` (local install, `jarvis-ui/node_modules/typescript`).** `parse(text: string, reviver?): any` + `@throws {SyntaxError}`. The `any` lie, read from source. Tier: **primary**.
3. **TypeScript Handbook — More on Functions (`unknown` vs `any`).** https://www.typescriptlang.org/docs/handbook/2/functions.html — "safer because it's not legal to do anything with an `unknown` value"; uses `JSON.parse` as the motivating example. Tier: **primary**.
4. **Alexis King, "Parse, don't validate" (2019-11-05).** https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/ — information-preservation definition, shotgun parsing (LANGSEC), push-the-burden-upward. Tier: **trade** (canonical practitioner writing; the principle, not a security claim).
5. **Zod 4 API reference.** https://zod.dev/api — "By default, unrecognized keys are *stripped*"; `z.strictObject` / `z.looseObject` / `.catchall` / `z.discriminatedUnion` / `.optional` / `.default`. The load-bearing citation of this brief. Tier: **primary**.
6. **Zod 4 basics.** https://zod.dev/basics — `.parse()` throws `ZodError`; `.safeParse()` returns `{success:true,data}|{success:false,error}`; `z.infer`/`z.input`/`z.output`. Tier: **primary**.
7. **Zod v4 migration guide / changelog.** https://zod.dev/v4/changelog — deprecation of `.strict()`/`.passthrough()`/`.strip()` in favor of the top-level constructors; back-compat retained. Tier: **primary**.
8. **Valibot — Objects guide.** https://valibot.dev/guides/objects/ — `object()` "removes unknown entries"; `looseObject()` adds them to output; `strictObject()` forbids; `objectWithRest()`. Tier: **primary**.
9. **OWASP Input Validation Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html — syntactic vs semantic definitions verbatim; allowlist over denylist; recommends "JSON Schema and XML Schema validation" for structured data. Tier: **primary**.
10. **OWASP REST Security Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html — "Do not trust input parameters/objects"; "Reject unexpected/illegal content"; strong types over strings. Tier: **primary**.
11. **CWE-1287: Improper Validation of Specified Type of Input.** https://cwe.mitre.org/data/definitions/1287.html — the exact name for the `blocked_by: true` and wrong-shape-JSON classes; ChildOf CWE-20. Tier: **primary**.
12. **CWE-20: Improper Input Validation.** https://cwe.mitre.org/data/definitions/20.html — parent class, cited through [11]; not re-fetched this pass. Tier: **primary** (cited-through).
13. **Protocol Buffers — Language Guide (proto3), "Unknown Fields" + "Updating A Message Type".** https://protobuf.dev/programming-guides/proto3/ — proto3 preserves unknown fields in parsing and serialized output; loss via field-by-field copying; never reuse field numbers. The industrial precedent for the strictness-vs-migration counter-case. Tier: **primary**.
14. **POSIX / Open Group Base Specifications — `rename()`.** https://pubs.opengroup.org/onlinepubs/9699919799/functions/rename.html — "the action of the function be atomic"; `new` refers to either old or new, never a partial state. The basis for "atomic replace ≠ serializable." Tier: **primary**.
15. **Ultron audit — /network cockpit, 2026-07-29.** `JARVIS/wiki/raw/agents/ultron/2026-07-29-network-cockpit.md` — P1-2 live reproduction table (3 wrong-shape files, `errors=[]`), the one-click erasure, prototype-pollution check, the proposed fix. Tier: **primary** (in-repo, live-reproduced).
16. **`jarvis-ui/apps/web/lib/network.ts` and `lib/network-parse.mjs`, working tree @ 2026-07-30 (untracked).** Read this pass: `readDecisions` `:147-225`, `writeDecisions` `:253-265`, `recordDecision` `:494-579`; `isUnresolvedGateValue` and positive-assertion `blockedBy` in `network-parse.mjs`. Tier: **primary** (source).
17. **`areas/learning/security-ledger.md` @ 2026-07-30.** deals.json BOM wipe, writeDeals rename drop, the 2026-07-29 entries. Tier: **primary** (in-repo).
18. **Prototype-pollution advisories (JSON5 GHSA-9c47-m6qq-7p4h; `deep-parse-json` CVE-2022-42743) via search summary.** https://github.com/json5/json5/security/advisories/GHSA-9c47-m6qq-7p4h · https://security.snyk.io/vuln/SNYK-JS-DEEPPARSEJSON-3104597 — orientation only for the `__proto__` footnote; advisories not opened individually this pass. Tier: **scraped**. **Explicitly non-load-bearing.**

### Triangulation notes

- **"`JSON.parse` checks grammar only; shape is unchecked"**: triangulated across RFC 8259 §9 [1], the `: any` signature read from TS source [2], and the handbook's own use of `JSON.parse` as the `unknown` example [3]. Three independent primaries, full convergence, no dissent. Confirmed.
- **"Schema libraries strip unknown keys by default"**: zod.dev/api verbatim + example [5], the v4 changelog's `.strip()`-was-the-default note [7], and valibot's independent implementation making the identical choice [8]. Two vendors, three documents. **Confirmed** — and the convergence is itself the point: this is an ecosystem-wide default that is wrong for read→write boundaries, so "I used a schema" is not a defense.
- **"Atomic replace does not prevent lost updates"**: POSIX rename [14] gives only torn-write safety; protobuf's unknown-field-loss-via-field-by-field-copy [13] is the same hazard at the serialization layer; Ultron's own note that `appendDraftQueue` is safe *because* it never reads [15] converges from the third direction. Confirmed.
- **"The jarvis P1-2 fix is implemented but untracked"**: `git status --short` (`??`), `git check-ignore` (exit 1 = not ignored), `git ls-files | wc -l` (45 tracked siblings), and direct reads of the fixed code [16]. Four independent checks. Confirmed. **Refutation attempted and failed:** if it were a gitignore rule, `check-ignore` would exit 0 and name the rule — it exits 1; if the whole directory were untracked, `ls-files` would return 0 — it returns 45.
- **Could neither confirm nor refute:** that `recordDecision`'s lost-update window has ever actually dropped a verdict in practice. The window exists in the code with certainty; whether Kenneth has clicked fast enough to hit it is unknown and I did not attempt to reproduce it. Treated as a structural risk, not an incident.
