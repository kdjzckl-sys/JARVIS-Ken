---
agent: vision
query: TypeScript type system as a correctness tool — narrowing, discriminated unions, modeling impossible states out
date: 2026-06-12
mode: concept
domain: stack-internals
top_finding: A discriminated union plus a `never`-typed default case turns "did I handle every case?" from a runtime hope into a compile-time error — the type checker becomes the exhaustiveness test.
applies_to: [alt-ego, jarvis, auctus]
connects_to: [supabase-auth-model, supabase-rls, propsignal-ai, alt-ego, jarvis]
---

# The TypeScript type system as a correctness tool

## Mode
**concept** — this is craft Kenneth is building for retention, not a single fact-check. The goal is the mental model (make illegal states unrepresentable) plus the exact mechanics, anchored to his Next.js/Supabase code so it sticks.

## Answer
TypeScript's value as a correctness tool is not "catch typos" — it's that you can **shape your types so that bugs become unwriteable**. Three moves do most of the work: **narrowing** (the compiler proving, inside a branch, that a wide type is actually a specific one), **discriminated unions** (a union of object types sharing a literal "tag" field, so the compiler knows which shape you have once you check the tag), and **exhaustiveness checking via `never`** (a default case that fails to compile the moment you add a case you didn't handle). Put together, they let you "make illegal states unrepresentable" — instead of an object with optional fields that can be combined into nonsense (`loading: true` with `data` and `error` both set), you model the *legal* states as a union and the compiler refuses the rest. This is the difference between TypeScript-as-linter and TypeScript-as-proof-assistant, and it's exactly the discipline that keeps Alt. Ego's async UI and JARVIS's agent-dispatch logic from rotting into `any`-typed guesswork.

## How it works

**Narrowing is control-flow analysis.** The compiler tracks the type of a variable *per code path*. A `string | number` parameter is `string | number` at the top of the function, but inside `if (typeof x === "number") { ... }` it is `number`, and after an early `return` in that branch the rest of the function sees `string` [1]. The narrowing operators the handbook recognizes [1]:
- `typeof x === "number"` — but note `typeof null === "object"` (a JS quirk the compiler knows about).
- **Truthiness**: `if (x)` filters out `0, NaN, "", 0n, null, undefined`.
- **Equality**: `===`, `!==`, and the special `== null` which catches both `null` and `undefined`.
- **`in`**: `"swim" in animal` narrows a `Fish | Bird` union by property presence. As of TS 4.9, `in` also works on `unknown`/`object` values by intersecting with `Record<"key", unknown>` — so you can safely probe a parsed-JSON blob from an API without casting [3].
- **`instanceof`**: narrows by prototype chain (`x instanceof Date`).

**User-defined type guards extend narrowing to your own predicates.** A function returning `pet is Fish` (a *type predicate*) tells the compiler "if this returns true, treat the argument as `Fish`" [1]. This is how you make `arr.filter(isFish)` return `Fish[]` instead of `(Fish | Bird)[]`. **Assertion functions** (`function assert(x): asserts x is Foo`) do the same thing but by throwing instead of returning a boolean. The cost: the compiler *trusts* your predicate — if the runtime check is wrong, you've lied to the type system and re-opened the hole. Type guards are an assertion of correctness you are responsible for, not a proof.

**Discriminated unions are the load-bearing pattern.** When every member of a union shares a property whose type is a *literal* (`kind: "circle"` vs `kind: "square"`), TypeScript treats that property as a **discriminant** and narrows the whole object when you switch on it [1]:

```ts
type Shape = { kind: "circle"; radius: number } | { kind: "square"; side: number };
// switch (shape.kind) { case "circle": shape.radius ... } — shape is Circle here
```

The discriminant must be a literal type, not `string` — that's what makes `"circle"` vs `"square"` distinguishable at compile time. This is also why literal types matter: alone they're nearly useless, but as union discriminants they carry the whole pattern [2].

**`never` turns exhaustiveness into a compile error.** `never` is the type with no values — nothing is assignable to it. In a `switch`'s `default` case, assigning the variable to a `never`-typed binding asserts "control should never reach here, because every case is handled" [1]:

```ts
default:
  const _exhaustive: never = shape;   // compiles only if `shape` is `never` here
  return _exhaustive;
```

If every `kind` is handled, the compiler has narrowed `shape` to `never` by the default branch, and the assignment is legal. The moment someone adds `{ kind: "triangle"; ... }` to the union and forgets a `case "triangle"`, `shape` is `Triangle` (not `never`) at the default, and you get `Type 'Triangle' is not assignable to type 'never'` [1]. **The new requirement fails the build at the exact site that needs updating.** That is the whole game: the type system remembers the cases for you.

**"Make illegal states unrepresentable" is the design principle that ties it together.** (inference — the phrase is Yaron Minsky/OCaml-community framing, not in the TS handbook, but the mechanics above are exactly what implement it in TS.) The anti-pattern is a "bag of optionals": `{ loading: boolean; data?: T; error?: Error }` admits 2³ = 8 combinations, most of them nonsense (`loading: true` *and* `error` set). Model the legal states as a discriminated union instead — `{ status: "loading" } | { status: "success"; data: T } | { status: "error"; error: Error }` — and the impossible combinations literally cannot be constructed. The compiler then *forces* you to check `status` before touching `data`, because `data` only exists on the `"success"` member.

**`satisfies` (TS 4.9) is the precision tool for config/literal objects.** It validates an expression against a type *without widening the inferred type* [3]. `const palette = {...} satisfies Record<Colors, string | RGB>` catches a misspelled key or wrong value shape, but `palette.green` keeps its specific inferred type (so `.toUpperCase()` still type-checks when that value is a string) [3]. Use it wherever you'd otherwise annotate an object and lose specificity — route tables, agent registries, status maps.

## How this applies to Kenneth's stack

**Alt. Ego (Next.js + Supabase) — async UI state.** Every fetch in a React component has the loading/success/error problem above. Modeling it as a discriminated union (`status: "idle" | "loading" | "success" | "error"`) and rendering via a `switch` with a `never` default means: when you later add an `"unauthenticated"` state, the compiler walks you to every component that renders this data and makes you handle it. This is the single highest-leverage TS habit for the beta — it's the difference between "the spinner sometimes shows with stale data" bugs and those bugs being uncompilable.

**Alt. Ego — Supabase return types.** Supabase's client returns `{ data, error }` where exactly one is non-null, but the generated types often type both as nullable, so you must narrow (`if (error) return ...; // data is now non-null`). Pair this with `generate_typescript_types` (the Supabase MCP verb) so your DB schema flows into the type system — then a column rename becomes a compile error in every query, not a runtime `undefined`. This is the type-safety layer *above* the [[supabase-rls]] / [[supabase-auth-model]] bricks: RLS is the runtime authorization boundary; discriminated-union narrowing on the query result is the compile-time correctness boundary. Both, not either.

**Alt. Ego — persona/EDT domain modeling.** The app's core domain (stages, personas, character states) is exactly the kind of thing that wants a discriminated union — an ego stage isn't "a record with optional fields," it's *one of* a fixed set. Model the stage set as a tagged union and exhaustiveness checking guarantees that when you add a stage, every piece of stage-dependent logic gets a compiler nudge. This is correctness as a feature of the type design, not a test suite you have to remember to write.

**JARVIS — agent dispatch.** The 15-agent roster (Mercedes, BMW, Vision, …) routing in `jarvis-voice` is a discriminated-union problem: an intent is *one of* {vault-write, agent-dispatch, shell, self-answer}, and an agent target is one of a fixed enum. A `satisfies Record<AgentName, AgentConfig>` on the agent registry catches a typo'd agent name at build time; a `never` default in the intent router guarantees a newly-added intent type can't silently fall through. Given the memory note that `--handle` text dispatch "can't complete a run," typed-out intent handling is the kind of structural fix that prevents a whole class of routing dead-ends.

**Auctus — Streamlit/Python deliverables.** This pattern is TS-specific, but the *idea* ports: Python's equivalent is `typing.Literal` + `match` statements + exhaustiveness via `assert_never` (3.11+) / mypy. For client deliverables shipped in TS (Next.js dashboards), the discriminated-union habit directly raises the quality floor on what you hand a paying client — fewer "works on my machine, breaks on their data" defects.

## How this connects to the wiki
- **Strengthens**: `[[supabase-auth-model]]` — the `{ data, error }` narrowing pattern is how you consume Supabase auth calls correctly client-side; this is the compile-time companion to that runtime-token brick.
- **Strengthens**: `[[supabase-rls]]` — clarifies the two-layer model: RLS = runtime authz, typed query results + narrowing = compile-time correctness. Neither replaces the other.
- **Strengthens**: `[[propsignal-ai]]` / `[[alt-ego]]` — both are TS + Supabase surfaces where the async-state union pattern directly applies.
- **Strengthens**: `[[jarvis]]` — agent-dispatch routing is a textbook discriminated-union + exhaustiveness use case.
- **New page worth writing**: `[[typescript-correctness]]` — a concept hub for "types as a correctness tool" (narrowing, discriminated unions, `never`, `satisfies`, make-illegal-states-unrepresentable), so future Vision/Ultron briefs on TS auth/validation hang off one node instead of scattering.
- **New page worth writing**: `[[make-illegal-states-unrepresentable]]` — the design principle as its own concept; it generalizes beyond TS (Rust enums, Python Literal) and is worth a standalone reference.

## Where we're uncertain
- **Version currency**: narrowing, discriminated unions, and `never` exhaustiveness are stable and have been since TS 2.x–3.x; `satisfies` and the `in`-on-`unknown` improvement are TS **4.9** (Nov 2022) [3]. All current as of TS 5.x. Confirmed against the live handbook 2026-06-12. Not version-fragile.
- **"Make illegal states unrepresentable"** as a named principle is community/OCaml-origin framing, not handbook text — flagged `(inference)` above. The *mechanics* that implement it are all primary-sourced.
- **Type guards are trust, not proof** — the compiler does not verify that a `pet is Fish` predicate's runtime check is actually correct. A wrong predicate silently reintroduces unsafety. This is the one place the "compile-time guarantee" framing has a real hole, and it's worth Kenneth internalizing.
- I did not pull the TS compiler source for the control-flow-analysis implementation details (e.g., how flow nodes are built) — the handbook semantics are sufficient for the craft level here; the internals are a separate dossier if he wants them.

## If Kenneth wants to push further
- **dossier: `zod` + TS inference** — runtime validation at the trust boundary (API responses, form input, parsed JSON) that *produces* the TS types via `z.infer`, so your compile-time types and runtime checks can't drift. This is the missing half: TS guarantees nothing about data crossing the network boundary; Zod (or valibot) is how you turn `unknown` into a trusted discriminated union safely. Directly relevant to Alt. Ego's Supabase edge functions and any Auctus API deliverable.
- **concept: branded/nominal types** — making `UserId` and `OrgId` non-interchangeable even though both are `string`, so you can't pass the wrong ID to a Supabase query. Cheap, high-leverage for multi-tenant correctness (ties straight back to the [[supabase-rls]] tenant-isolation footgun).

## Sources

Accessed 2026-06-12. Tiers: **primary** (official docs / spec), **trade**, **scraped**.

1. **TypeScript Handbook — Narrowing.** https://www.typescriptlang.org/docs/handbook/2/narrowing.html — canonical mechanics for typeof/truthiness/equality/`in`/instanceof guards, type predicates, assertion functions, discriminated unions, and `never`-based exhaustiveness. Load-bearing for every claim in "How it works." Tier: **primary**.
2. **TypeScript Handbook — Everyday Types (Union & Literal Types).** https://www.typescriptlang.org/docs/handbook/2/everyday-types.html — union-type definition, the "operation valid for every member" rule, literal types as union members. Tier: **primary**.
3. **TypeScript 4.9 Release Notes.** https://www.typescriptlang.org/docs/handbook/release-notes/typescript-4-9.html — the `satisfies` operator (validate without widening) and `in`-operator narrowing on `unknown`/unlisted properties. Tier: **primary**.

Save to: wiki/raw/agents/vision/2026-06-12-typescript-types-as-correctness-tool.md — ready to /ingest after save.
