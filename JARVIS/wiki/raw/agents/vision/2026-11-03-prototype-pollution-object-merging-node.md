---
agent: vision
query: Prototype pollution and unsafe object merging in Node/Next.js - __proto__ and constructor.prototype in JSON bodies, deep-merge and query-string parsers, gadget chains to authz bypass or RCE, and Object.create(null)/Map as the structural fix
date: 2026-11-03
mode: concept
domain: secure-coding
top_finding: Global pollution is closed on every path audited (0 of 5 installed merge/parser cases polluted Object.prototype; Next's vendored RSC decoder carries the CVE-2025-55182 own-property guard in all 3 repos). What survives in Kenneth's code is the hand-written shape, where obj[untrustedKey] = object on a {} literal or Object.assign({}, req.body) silently swaps ONE object's prototype. It is proven on JARVIS parseFrontmatter's real export and read statically in Alt. Ego native-courses. Both are P3.
applies_to: [jarvis, alt-ego, auctus]
connects_to: [jarvis, alt-ego, auctus-systems-and-ops]
---

# Prototype pollution and unsafe object merging in Node/Next.js

## Mode
concept: this is a technique Kenneth needs to recognize on sight in his own code. The brief tests the mechanics against his installed packages and his actual sink sites instead of surveying the literature.

## Answer
Prototype pollution means writing attacker-chosen properties onto `Object.prototype` (global) or onto one object's prototype (local). After that, every read of a property the object does not own, such as `opts.shell` or `user.isAdmin`, returns the attacker's value. It needs two things: a **source**, which is a key the attacker controls (`__proto__`, or the two-step `constructor` then `prototype`), and a **sink**, which is code that resolves that key with ordinary property get/set semantics. The verdict for Kenneth's stack, measured on 2026-11-03: every library and parser path tested is closed. lodash.merge 4.6.2, lodash 4.18.1, qs 6.15.3 and JSON.parse polluted nothing in **5 of 5** cases, and Next 15.5.22/15.5.23/15.5.28 are all past the CVE-2025-55182 fix. Exposure sits in **hand-written code**. A naive recursive merge polluted the global prototype in **2 of 2** payload forms. `Object.assign({}, parsedBody)` and `obj[dynamicKey] = object` each swapped the target's prototype. Two such sinks exist in Kenneth's code, both P3. The structural fix is to stop copying untrusted keys into plain objects at all: allowlist the fields, or use `Map` / `Object.create(null)`. Key denylists and `--disable-proto` are defense in depth, and neither covers every path.

## How it works

**The accessor that makes it possible.** `Object.prototype.__proto__` is an accessor property (ECMA-262 Annex B.2.2.1) [1]. A `[[Set]]` of the key `"__proto__"` with an **object** value calls that setter and replaces the target's `[[Prototype]]`. With a **primitive** value the setter does nothing. Three common operations treat the key differently, and that difference is the whole bug class:

- `JSON.parse` defines properties (CreateDataProperty), so `{"__proto__":{...}}` becomes an **own data property named `__proto__`**. Parsing alone pollutes nothing [1]. Confirmed: test 1 below.
- Object spread `{...o}` and `structuredClone(o)` also *define* properties, so the own `__proto__` key is copied as data and no prototype changes. Confirmed: tests 2 and 3b.
- `Object.assign(target, o)` and `target[k] = o[k]` use `[[Set]]`. The own `__proto__` key from the parsed body hits the setter on `target`, and **target's prototype becomes the attacker's object**. This is local poisoning: `target.polluted === 1`, it is not an own property, and `({}).polluted` stays clean. Confirmed: tests 3 and 7b.
- A recursive merge *reads* `target["__proto__"]`, which returns the real `Object.prototype`, then recurses and writes into it. That is **global** pollution. The `constructor.prototype` path does the same through two ordinary reads (`target.constructor` gives `Object`, then `.prototype` gives `Object.prototype`) and never touches `__proto__`. Confirmed: tests 4 and 4b.

**Gadgets turn pollution into impact.** Once `Object.prototype.x` exists, any code that reads an *absent* option or field gets the attacker's value. Shcherbakov, Balliu and Staicu (USENIX Security 2023) found **11 universal gadgets in core Node.js APIs** leading to code execution, and hand-exploited **8 RCEs in NPM CLI, Parse Server and Rocket.Chat** [4]. The authz version needs no Node internals. If normal users simply lack `isAdmin`, then `if (user.isAdmin)` is true for everyone after `Object.prototype.isAdmin = true`. The DoS version pollutes `toString`, `length` or `then`.

**The read-side cousin is the one that hit Next.js.** CVE-2025-55182 (GHSA-fv66-9v8q-g76r) was published 2025-12-03 with CVSS 10.0, CWE-502, and affects `react-server-dom-webpack/turbopack/parcel` 19.0.0, 19.1.0-19.1.1 and 19.2.0 (fixed in 19.0.1 / 19.1.2 / 19.2.1) [5]. Next's advisory GHSA-9qr9-h5gf-34mp lists fixes at 15.0.5, 15.1.9, 15.2.6, 15.3.6, 15.4.8, **15.5.7** and 16.0.7 [6]. The patched vendored decoder contains `if (hasOwnProperty.call(moduleExports, metadata[2]))` [13]. (inference from that line plus the CWE: the unpatched decoder resolved client-chosen names by ordinary property lookup, so a crafted Server Action payload could reach *inherited* properties. That is the same "missing own-property check" root cause, but on reads rather than writes. I did not diff the unpatched source this run.)

**Historical library CVEs, as the class reference** (all from the GitHub Advisory API, CWE-1321) [7][8][9]:
- lodash `defaultsDeep`, CVE-2019-10744, CVSS 9.1, fixed 4.17.12.
- minimist, CVE-2021-44906, CVSS 9.8, fixed 1.2.6.
- qs, CVE-2022-24999, CVSS 7.5, fixed 6.10.3 (and per-line backports). qs matters because it is Express 4's default `extended` query parser.

### Test matrix (Node v24.13.1, Kenneth's installed packages, run 2026-11-03)

The cases come from the class definition: two payload forms (`__proto__` and `constructor.prototype`) crossed with every sink kind found in Kenneth's code (define, assign, recursive merge, dynamic-key write, query parsing, null-proto).

| # | Sink | Payload | Result |
|---|---|---|---|
| 1 | `JSON.parse` | `{"__proto__":{...}}` | own key, global clean |
| 2 | spread `{...o}` | parsed body | own key kept, prototype unchanged |
| 3 | `Object.assign({}, o)` | parsed body | **target prototype swapped** (inherited, not own); global clean |
| 3b | `structuredClone(o)` | parsed body | own key kept, prototype unchanged |
| 4 | hand-rolled `for..in` merge | `__proto__` | **GLOBAL POLLUTED** |
| 4b | hand-rolled `for..in` merge | `constructor.prototype` | **GLOBAL POLLUTED** |
| 4c | merge with key skip + `Object.hasOwn` | both | clean |
| 5 | lodash.merge 4.6.2 (Alt. Ego root, jarvis-ui, WSO) | both | clean x3 |
| 5b | lodash 4.18.1 `merge` / `set` (string + array path) / `defaultsDeep` | both | clean |
| 6 | qs 6.15.3 (Alt. Ego server) | `__proto__[admin]`, `a[__proto__][b]`, `constructor[prototype][c]` | all dropped, result `{}` |
| 7 | `out[k] = primitive` | `__proto__` | ignored, prototype unchanged |
| 7b | `out[k] = object` | `__proto__` | **out prototype swapped** |
| 8 | `Object.create(null)` | `__proto__` | plain own data property |
| 10 | Node core gadget: `Object.prototype.env` reaching `spawnSync(cmd, args, {})` | - | did NOT reach child (`"none"`) |
| 10b | Node core gadget: `Object.prototype.shell` reaching `spawnSync(..., {})` | - | did NOT fire (status 0) |

Flag behaviour, tested with the same script:
- `--disable-proto=delete`: `Object.assign` now creates an own data property named `__proto__`, with no swap and no inheritance.
- `--disable-proto=throw`: `Object.assign` throws `ERR_PROTO_ACCESS` at the assign. That fails closed, but it is a 500 or a crash if uncaught.
- (inference, not run under either flag) Neither flag affects 4b, because the `constructor.prototype` path never touches `__proto__`. OWASP says the same [3].

Scope of the gadget result: only 2 of the paper's 11 gadgets were tested, so 10/10b do not mean Node 24 is gadget-free.

## How this applies to Kenneth's stack

The security ledger already holds one prototype-pollution entry. It is a **false positive in the calendar MCP** (2026-08-04): `ics.mjs:38,82` uppercases keys, so `__proto__` becomes `__PROTO__` ("accidental but it holds"), and its caches are Maps. That is the pattern for the whole stack: Kenneth's code is safe where it uses allowlists or Maps, and exposed where it validates a key's *shape* rather than its *identity*. The ledger's standing lesson, "guards constrain the description of a thing rather than the thing", applies here verbatim.

### Finding 1 (P3, jarvis): `parseFrontmatter` lets a `__proto__:` key swap the parsed object's prototype

- **Where:** `jarvis-ui/apps/web/lib/network-parse.mjs:247` (`const data = {}`) and `:262-269`. The key regex `^([A-Za-z_][\w-]*):` admits `__proto__`, then `data[key] = []` and later `data[listKey].push(...)`.
- **Proven on the real export, not a mirror.** The input `---\nname: X\n__proto__:\n  - injected\n...` gives a `data` whose prototype is the array `["injected"]`. `Object.keys(data)` is `["name","status"]`, so the key vanishes silently, yet `data[0] === "injected"` is readable. `hasOwnProperty: true` shadows the method (`typeof` is `"boolean"`), and `constructor: oops` shadows `constructor`. Global prototype: clean, because values are only strings, booleans or arrays and are never merged recursively.
- **Who feeds it:** contact and career markdown written by extro and hunter, LLM agents that ingest LinkedIn and web text. The attack path is prompt-injected text that lands as a **column-0 frontmatter key**, which is unlikely because agents write keys from templates.
- **Callers:** `network-parse.mjs:1275`, `network.ts:646` (`classifyContact({..., data})`), `career-parse.mjs:267,423`. I grepped them for `in data` and `.hasOwnProperty(` and found 0 hits. I did not execute them.
- **Fix (XS):** skip reserved keys at the parse boundary and add the case to `network-parse.test.mjs`:
  ```js
  const RESERVED = new Set(["__proto__", "constructor", "prototype", "hasOwnProperty"]);
  // after: const key = kv[1];
  if (RESERVED.has(key)) { listKey = ""; continue; }
  ```
  A test-only fix is not enough. The test should assert `Object.getPrototypeOf(data) === Object.prototype` after parsing that exact input.

### Finding 2 (P3, alt-ego): `native-courses` `/save` uses `Object.assign({}, req.body, ...)`

- **Where:** `Alt.-Ego-/server/routes/native-courses.js:214`, `const normalized = Object.assign({}, incoming, {...})`. `incoming` is the parsed body of `POST /save` (`:173`, `adminOnly`, `express.json({limit:'512kb'})`). Next, `upsertCourse(normalized, ...)` runs at about `:241`.
- **What happens:** an own `__proto__` key in the body swaps `normalized`'s prototype (test 3 proves this sink behaviour; **I did not execute the route**). Validation ran against `incoming`, where `__proto__` was inert own data. So any course field `upsertCourse` reads by property access that the body does not set directly is supplied from the attacker's prototype object *after* validation. And `JSON.stringify(normalized)` drops inherited fields, so a JSON-persisted copy and a column-by-column write would disagree.
- **Why only P3:** the route is behind `adminOnly`, and the course-generation agent also POSTs to it. The realistic attacker is a compromised admin session or an injected generation agent. Could not check: `upsertCourse`'s field reads.
- **Fix (S):** build `normalized` from an explicit allowlist of course fields, the way the `modules` mapping on the next lines already does. That also closes mass assignment (CWE-915), the bigger issue on this route. Minimal stop-gap: `{ ...incoming, total_modules: 5, modules: ... }`, since spread never calls the setter (test 2). It does carry an own `__proto__` key into storage, though, which is why the allowlist is the real fix.

### Checked and clean (file:line, and what was confirmed)

- **Alt. Ego `server/routes/events.js:229-248` `cleanProps`:** the client-controlled key `out[key] = val` assigns only number, boolean or string, which the setter ignores (test 7). A `__proto__` prop is dropped silently but still counts toward `MAX_PROP_KEYS`, which is harmless. `cleanProps` is not exported, so test 7 exercises the *shape*, not this function (per les-00023).
- **Alt. Ego `events.js:105-110` `enumProps`:** `Object.prototype.hasOwnProperty.call` plus a `Set` allowlist. Clean by construction.
- **Alt. Ego `server/routes/credentials.js:124-128` `canonicalize`:** keys come from the server-built literal at `:267-282`, a fixed set, so the top level is clean. Side note, not a pollution bug today: `hexagonSnapshot` (`:278`) and `externalCredentials` carry **arbitrary nested client JSON** into the signed token unvalidated. An own `__proto__` key survives `JSON.stringify` and gets signed, so any later consumer that `Object.assign`s or merges it inherits the poison. I did not check the consumers.
- **Alt. Ego HTTP parsing:** express 4.22.2, body-parser 1.20.5, qs 6.15.3. Bodies go through `JSON.parse` (test 1) and queries through qs (test 6, all three payloads dropped). qs 6.15.3 is past the CVE-2022-24999 fix (6.10.3).
- **auctus-portal `app/admin/actions.ts:193-201` `toggleOnboardingStep`:** `valid.includes(key)` runs before `c.onboarding[k]`. Allowlisted, clean.
- **jarvis-ui `lib/studio/store.ts:156`:** `{ ...all[i], ...patch, ... }` is spread, so no setter call (test 2). Clean, though an own `__proto__` key can persist.
- **Next.js RSC decoder (CVE-2025-55182):** the lockfiles show auctus-portal next 15.5.23, jarvis-ui 15.5.22 and wall-street-os 15.5.28, all at or past 15.5.7. The vendored `next/dist/compiled/react-server-dom-webpack/cjs/react-server-dom-webpack-server.node.production.js:2086` carries the own-property guard in **all three** (grep count 1 each).
- **WSO caveat:** its lockfile pins `react@19.0.0` / `react-dom@19.0.0`, the same number as the vulnerable `react-server-dom-*@19.0.0`. But WSO has **no top-level `react-server-dom-*` package**, and the App Router runs Next's vendored decoder (above). Not exposed (inference, supported by the lockfile and the vendored grep). Bump react anyway so scanners stop flagging it and nobody later adds `react-server-dom-webpack` at 19.0.0 directly.
- **Merge libraries present:** lodash.merge 4.6.2 (x3 repos), lodash 4.18.1, minimist 1.2.8 (past 1.2.6), all tested or version-cleared. dot-prop 5.3.0 and deep-extend 0.6.0 sit in the Alt. Ego root tree (tooling). (unverified this run) They are past their historical pollution fixes (dot-prop 5.1.1, deep-extend 0.5.1); recalled, not re-queried.

### Could not check
PropSignal (Next :3000 version and lockfile not read), the Auctus site repo, Alt. Ego's client `alt-ego-app.html` (client-side pollution leading to DOM-XSS gadgets via URL or `localStorage` parsing is a separate surface; `test-origin-card.mjs:85-106` shows one theme lookup is already hardened), `upsertCourse` internals, consumers of the credential token's `hexagonSnapshot`, and 9 of the paper's 11 Node gadgets.

### Standing rule for Kenneth
When code copies **keys** from anything untrusted (a JSON body, a query string, agent-written markdown, a third-party API), it must do one of three things. (a) Copy a fixed allowlist of names, which is what Kenneth's clean sites all do. (b) Copy into a `Map` or an `Object.create(null)`. (c) Skip `__proto__`, `constructor` and `prototype` **and** check `Object.hasOwn` before recursing. A shape regex like `[A-Za-z_][\w-]*` is not on that list.

## How this connects to the wiki
- Strengthens: `[[jarvis]]`: Finding 1 is a fifth instance of the ledger's "guard the description, not the thing" root cause, after SUBMIT_RE, `--url-contains`, the revolver class gate and the Unicode normalization gap. Here a key-*shape* regex stands in for a key-*identity* check.
- Strengthens: `[[alt-ego]]`: the `/save` route takes `Object.assign` of the raw body. Pair it with the mass-assignment fix.
- Strengthens: `[[auctus-systems-and-ops]]`: auctus-portal's Server Actions keyed on an allowlist are the clean reference shape. The Next 15.5.23 RSC guard is confirmed in the installed bundle.
- Builds on: the 2026-05-27 Vision brief on prompt injection and tool-use authorization. Agent-written markdown is an input boundary, which is why Finding 1 counts at all.
- Builds on: the 2026-10-10 Vision brief on property-based testing. Fuzz any merge or parse helper with an alphabet built from `__proto__`, `constructor`, `prototype` and `hasOwnProperty`, not with default `fc.string()` (les-00019).
- New page worth writing: `[[prototype-pollution]]`: the define-vs-set table above is the reusable core.
- New page worth writing: `[[mass-assignment]]`: CWE-915, the sibling that `Object.assign({}, req.body)` opens even without `__proto__`.

## Where we're uncertain
- The CVE-2025-55182 mechanism is inferred from the patched guard line and CWE-502. The unpatched decoder source was not diffed.
- The gadget results (10/10b) cover 2 of 11 published gadgets, on Node v24.13.1 only. Other Node lines may differ.
- Finding 2's impact depends on `upsertCourse`, which was not read. It could range from no effect to an inherited field being written to a column.
- `Object.freeze(Object.prototype)` as a hardening step: not tested against Next or Express here. Freezing built-ins is known to break some dependencies that patch prototypes (unverified for Kenneth's trees).
- The spec citations [1] are behaviourally confirmed by tests 1-3. The spec text itself was not re-read this run.

## If Kenneth wants to push further
1. **Python "class pollution"** for jarvis-voice. A recursive `setattr` merge that walks `__class__` and `__init__.__globals__` is the Python analogue (inference: same define-vs-set lesson, different mechanism; needs a primary-source pass).
2. **Client-side prototype pollution leading to DOM XSS** on alt-ego-app.html: hash/query parsers plus sanitizer gadgets. This is a distinct surface from everything audited here.

## Sources

Accessed 2026-11-03. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **ECMA-262, Annex B.2.2.1 `Object.prototype.__proto__`; JSON.parse (CreateDataProperty); Object.assign (Set).** https://tc39.es/ecma262/ - the define-vs-set distinction. Behaviour confirmed empirically on Node v24.13.1; spec text not re-read this run. Tier: primary.
2. **Node.js v24.x docs, `--disable-proto=mode`.** https://github.com/nodejs/node/blob/v24.x/doc/api/cli.md - `delete` removes the accessor; `throw` raises `ERR_PROTO_ACCESS`; added v13.12.0 / v12.17.0. Fetched. Tier: primary.
3. **OWASP Prototype Pollution Prevention Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Prototype_Pollution_Prevention_Cheat_Sheet.html - Map/Set, `Object.create(null)`, `{__proto__:null}`, freeze/seal; states that `--disable-proto=delete` leaves `constructor.prototype` open. Fetched. Tier: primary (guidance).
4. **Shcherbakov, Balliu, Staicu, "Silent Spring: Prototype Pollution Leads to Remote Code Execution in Node.js", USENIX Security 2023.** https://arxiv.org/abs/2207.11171 - 11 universal gadgets in Node core; 8 RCEs in NPM CLI, Parse Server, Rocket.Chat. Abstract fetched. Tier: primary (paper).
5. **GHSA-fv66-9v8q-g76r / CVE-2025-55182**, React Server Components RCE. https://github.com/advisories/GHSA-fv66-9v8q-g76r - CVSS 10, CWE-502, affected and fixed ranges. GitHub Advisory API. Tier: primary.
6. **GHSA-9qr9-h5gf-34mp**, Next.js RCE in the React flight protocol. https://github.com/advisories/GHSA-9qr9-h5gf-34mp - patched Next lines including 15.5.7. GitHub Advisory API. Tier: primary.
7. **GHSA-hrpp-h998-j3pp / CVE-2022-24999**, qs prototype pollution. https://github.com/advisories/GHSA-hrpp-h998-j3pp - fixed 6.10.3. Tier: primary.
8. **GHSA-jf85-cpcp-j695 / CVE-2019-10744**, lodash `defaultsDeep`. https://github.com/advisories/GHSA-jf85-cpcp-j695 - fixed 4.17.12. Tier: primary.
9. **GHSA-xvch-5gv4-984h / CVE-2021-44906**, minimist. https://github.com/advisories/GHSA-xvch-5gv4-984h - fixed 1.2.6. Tier: primary.
10. **MITRE CWE-1321, "Improperly Controlled Modification of Object Prototype Attributes ('Prototype Pollution')".** https://cwe.mitre.org/data/definitions/1321.html - class definition; returned as the CWE on [7]-[9]. Not fetched directly. Tier: primary.
11. **Olivier Arteau, "Prototype pollution attack in NodeJS application", NorthSec 2018.** https://github.com/HoLyVieR/prototype-pollution-nsec18 - origin of the term. Not fetched this run. Tier: trade.
12. **PortSwigger Web Security Academy, Prototype pollution** (including server-side detection). https://portswigger.net/web-security/prototype-pollution - linked from [3]; not fetched. Tier: trade.
13. **Installed source:** `node_modules/next/dist/compiled/react-server-dom-webpack/cjs/react-server-dom-webpack-server.node.production.js:2086` in auctus-portal, jarvis-ui and wall-street-os - the own-property guard. Tier: primary (source).
14. **Kenneth's code at the file:line citations above, plus package-lock.json in Alt.-Ego-/server, Alt.-Ego-, auctus-portal, JARVIS/jarvis-ui, wall-street-os.** Tier: primary (source).
15. **Local experiment** (`exp.mjs` / `dp.cjs` in %TEMP%\vision-pp, not committed), Node v24.13.1. Results are reproduced in full in the test matrix. Tier: primary (own measurement).

Save to: JARVIS/wiki/raw/agents/vision/2026-11-03-prototype-pollution-object-merging-node.md - ready to /ingest after save.
