---
agent: vision
query: Allowlist vs denylist in security gates, and choosing the fail direction deliberately — why `if (x === 'DANGEROUS') deny; else allow` is a different control from `if (ALLOWED.has(x)) allow; else deny`, and how to spot the inverted-default pattern in review
date: 2026-09-18
mode: concept
domain: secure-coding
top_finding: The two forms differ on the input that is *absent or unparseable*, not on the input that is dangerous — and that is where the fail direction is actually chosen. Saltzer & Schroeder named the asymmetry verbatim in 1975: a permission-based (allowlist) bug "tends to fail by refusing permission, a safe situation, since it will be quickly detected," while an exclusion-based (denylist) bug "tends to fail by allowing access, a failure which may go unnoticed in normal use." Kenneth's revolver P0-1 is the textbook instance and is now **fixed and measured green today** (27/27 selftest, 2026-09-18) — `normalizeClass()` maps `undefined`/`null`/`''`/`0`/`{}`/`['B']`/`'SECRET'`/`'TRUE'`/`'B​'`/Greek `'Β'` all to `'A'`. But `areas/learning/security-ledger.md:42` still reads `open`, and **one inverted default of the same shape is still live**: `guard.mjs:94` `isAllowlistable()` is a denylist over rule ids, so any rule added tomorrow is downgradeable-by-`--allow` by default.
applies_to: [jarvis, auctus, alt-ego, general]
connects_to: [2026-09-08-fail-closed-configuration-design, 2026-07-31-fail-closed-gates-over-llm-written-data, 2026-07-30-shape-validation-at-trust-boundaries, 2026-08-04-unicode-security-human-review-controls, 2026-08-25-regression-tests-that-can-fail, 2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution, 2026-08-20-trusted-hop-client-ip-derivation, 2026-06-06-input-validation-vs-output-encoding, jarvis, auctus-systems-and-ops, alt-ego]
---

# Allowlist vs denylist in security gates, and choosing the fail direction deliberately

`VERIFY:` (1) `guard.mjs:94` `isAllowlistable()` is an inverted default — new rules are allowlistable unless someone remembers to add them to the exclusion expression. (2) `security-ledger.md` per-finding `status` fields are stale: revolver P0-1, the guard identity P1 and the `state.mjs` P3 all still read `open` while the source shows them closed since commit `e892c3d1` (2026-08-17 23:00 ET). The ledger over-reports open risk and cannot be used as a work queue.

## Mode

**concept** — this is a technique Kenneth is learning after paying for it with a P0, so the brief is shaped for retention: the mechanism, the four ways the wrong form breaks, the review heuristic, and a walk through his own code where it both failed and held.

## Answer

`if (x === 'DANGEROUS') deny; else allow` and `if (ALLOWED.has(x)) allow; else deny` agree on exactly two inputs — the one known-bad value and the known-good values. They disagree on **everything else in the universe of possible values**, which is the set that actually contains your bugs: `undefined`, `''`, `0`, `{}`, `'dangerous'`, `'DANGEROUS​'`, and every synonym, encoding view and alternate path you did not enumerate. The denylist is the complement of a finite set over an infinite domain; the allowlist is a finite set. That is the whole difference, and it is not a matter of degree.

The decisive property is **which direction each form fails when the check itself is wrong or the value is unreadable**. Saltzer & Schroeder stated it in 1975 and nothing since has improved on the wording: a mistake in an allowlist fails by refusing, which is safe and *loud* — someone files a bug the same day. A mistake in a denylist fails by allowing, which is silent and can sit in production for years [1]. CWE encodes the same asymmetry structurally: CWE-183 (permissive allowlist) and CWE-184 (incomplete denylist) are both children of CWE-697 Incorrect Comparison, but only CWE-184 carries the blanket mitigation "Do not rely exclusively on detecting disallowed inputs" [2][3].

So the rule is not "allowlists are nicer." It is: **the fail direction is chosen at the point where the value is absent or unparseable, not at the point where it is wrong** — and a denylist has no branch there at all.

## How it works

### 1. The absent-value branch is the control

Write the two gates out with their implicit branches made explicit:

```js
// denylist
function ceilingCarries(ceiling, cls) {
  if (cls === 'A') return ceiling === 'A';   // the ONLY restricted case
  return true;                               // <- everything else, incl. undefined
}

// allowlist
function normalizeClass(cls) {
  if (cls === undefined || cls === null) return 'A';                 // absent -> most restrictive
  if (typeof cls !== 'string' && typeof cls !== 'number') return 'A'; // unparseable -> most restrictive
  const s = String(cls).trim().toUpperCase();
  return CLASSES.has(s) ? s : 'A';                                    // unknown -> most restrictive
}
```

The second one contains three explicit decisions about *failure*. The first contains zero — its `return true` is a fallthrough nobody wrote on purpose. When a reviewer says "this is a denylist," what they mean operationally is "the author never decided what happens when the input is missing."

The corollary matters for API design: the **default parameter value of a security argument is part of the control surface**. `function select(cfg, route, { cls = 'B' })` is a policy statement — "unclassified means Class B" — written in a place nobody reads as policy. That single character was Kenneth's P0.

### 2. Four ways an equality-based denylist is unsound

**Type coercion / truthiness.** `x === 'DANGEROUS'` is false for `undefined`, `null`, `0`, `''`, `{}`, `['DANGEROUS']`, and `new String('DANGEROUS')`. JS `===` is the *right* comparison operator here (`==` would be worse) and it still lets every one of these through, because the bug is the fallthrough, not the operator. CWE-1024 Comparison of Incompatible Types and CWE-1023 Incomplete Comparison with Missing Factors are both under CWE-697 for this reason [3].

**Case and whitespace.** `'a'`, `' A '`, `'A\n'`. Trivial and endlessly recurring.

**Unicode and encoding views.** This is where denylists become structurally unfixable. NFKC normalization does **not** fold Cyrillic `А` (U+0410) into Latin `A` — they are distinct letters, not compatibility variants — so one substituted codepoint defeats every literal rule while rendering identically to a human. Zero-width joiners (U+200B–U+200F, U+FEFF, U+00AD) split a word so no pattern matches. OWASP's guidance is to normalize *first* and then allowlist, in that order [4]. CWE-184's mitigation text is blunt about why the denylist side can't win: "There are too many variants to encode a character, especially when different environments are used, so there is a high likelihood of missing some variants" [2].

**CVE-2024-4577 (CVSS 9.8, PHP < 8.1.29 / 8.2.20 / 8.3.8, published 2024-06-09)** is the canonical proof that this failure mode reaches all the way down to the OS. The CVE-2012-1823 fix filtered arguments beginning with `-`. Apache escapes U+002D. It does not escape U+00AD (soft hyphen), and Windows "Best-Fit" codepage conversion maps U+00AD → `-` *after* the check ran, re-materializing the exact byte the denylist was written to stop [5]. Then it happened **again**: CVE-2024-8926 (PHP < 8.1.30 / 8.2.24 / 8.3.12) bypassed the 2024 fix using codepage 437's mapping of `0xA8` → `"`, so `%a8-s%a8` became `"-s"` and the quotes were stripped by command-line parsing [6]. Two fixes, two bypasses, same weakness class — because each fix enumerated one more bad thing.

**Alternate paths to the same object.** The one people miss, because it isn't an encoding trick. Spring Framework blocked `Class.getClassLoader()` for CVE-2010-1622 with a literal name comparison. Verbatim from the pre-fix source:

```java
if (Class.class == beanClass &&
        ("classLoader".equals(pd.getName()) || "protectionDomain".equals(pd.getName()))) {
    continue;
}
```

Twelve years later, JDK 9's module system added a second route — `class.module.classLoader` — reaching the identical object under a name the denylist had never heard of. That is **CVE-2022-22965 (Spring4Shell, CVSS 9.8, Spring Framework 5.3.0–5.3.17 and ≤5.2.19)** [7]. Spring's fix, commit `002546b` by Brian Clozel, 2022-03-31, inverts the form:

```java
if (Class.class == beanClass && (!"name".equals(pd.getName()) && !pd.getName().endsWith("Name"))) {
    continue;   // only NAME variants of Class properties are allowed; everything else is dropped
}
if (pd.getPropertyType() != null && (ClassLoader.class.isAssignableFrom(pd.getPropertyType())
        || ProtectionDomain.class.isAssignableFrom(pd.getPropertyType()))) {
    continue;   // and a TYPE-based rule, so a new name can't route around it
}
```

Two lessons in one diff. First, the denylist was replaced by a name allowlist. Second, the residual denylist was re-expressed over the *type* rather than the *identifier*, because types are the thing an attacker can't rename. When you genuinely cannot enumerate the good set, move the denylist to a dimension the attacker doesn't control.

### 3. Front door closed, library open

Kenneth's revolver had `[ValidateSet('A','B','C')]` on `revolver.ps1` and `String(args.class || 'A').toUpperCase()` in `cli.mjs`. Both correct. Both irrelevant, because `select()` and `fire()` are **exported functions** and every future integration imports the library, not the CLI.

Saltzer & Schroeder's third principle covers this exactly: *complete mediation* — "Every access to every object must be checked for authority" [1]. A validated entry point is not a control on the object; it is a control on that entry point. The test is mechanical: **find the sink, then enumerate every path that reaches it.** If any path skips the check, the check is advisory. This is the same structure as CWE-602 (enforcement at the wrong layer) and the same structure as putting validation in a React form and not in the server action.

The fix is placement, not diligence: normalization+membership belongs in the *smallest function every path must call*, and the wrapper validations become redundant defense, not the control.

### 4. When a denylist is legitimate

Three cases, and only three:

1. **Behind an enforcement gate.** A denylist that predicts danger is fine if something downstream *prevents* it. Kenneth's `attach.py` is the model: gate 1 structural (control type), gate 2 textual (`SUBMIT_RE`, a denylist), gate 3 network-layer abort of any non-GET navigation during the click. Gates 1 and 2 are predictions; gate 3 is enforcement.
2. **Over a dimension the attacker can't rename** — Spring's `ClassLoader.class.isAssignableFrom(...)` type check, or `secret.*` regexes over payload bytes.
3. **Detection, not prevention.** Alerting on known-bad is cheap and useful; it just can't be the gate.

What is never legitimate is a denylist as the *only* control over an attacker-influenced string.

### 5. The review heuristic — five questions per diff hunk

Grep any security-relevant diff for `=== '`, `!== '`, `.includes(`, `.startsWith(`, `.indexOf(`, `in (` inside a function whose name or return value contains `allow|deny|block|permit|ok|valid|safe|can|is`. For each hit, ask:

1. **The three-value test.** What does this return for `undefined`, for `''`, and for the dangerous value in a different case/encoding? Any answer of "allow" = inverted default. (Type this into a REPL — don't reason about it.)
2. **What is the default parameter?** A security argument's default must be the *most restrictive* value, not the *most common* one. `{ cls = 'B' }` is a policy written in a place no policy reviewer reads.
3. **What does the `catch` block return?** `catch { return emptyState() }` / `catch { return [] }` / `catch { return true }` is CWE-636 Failing Open [8]. "File is absent" and "file is corrupt" are different facts and must not share a branch.
4. **Is the regex anchored?** An unanchored pattern is a substring match, which is a permissive comparison (CWE-625) — `/^…$/`, and for hostnames `host === n || host.endsWith('.' + n)`, never `needle in url` [9].
5. **Is there a second door?** Does an exported function reach the same sink without passing the validated wrapper?

And one test-suite question, from the same family as `[[2026-08-25-regression-tests-that-can-fail]]`: **does the fixture set contain absent and malformed inputs, or only wrong ones?** A gate test suite whose cases are all `'A'`, `'B'`, `'C'` and `'D'` has tested the enumeration, not the gate.

## How this applies to Kenneth's stack

### JARVIS — bin/revolver: the P0 that named the class (verified fixed today)

The originating finding, 2026-08-17: `ceilingCarries` restricted only the literal `'A'`; `select()` and `fire()` both defaulted `cls='B'`. Ultron measured `'a'`, `undefined`, `null`, `''`, `0`, `{}`, `['A']`, `'SECRET'` and bare `--class` (→ `'TRUE'`) all firing to cerebras and mistral, and `fire({route, prompt})` with no class at all returning exit 0 with two hosted picks. Against a council rule that says the opposite — COUNCIL.md §2, "Class A is the default; a workload with no explicit class is Class A."

**Status now, measured 2026-09-18, not inherited:** fixed. Commit `e892c3d1` "fix(revolver): close Ultron P0-1 + five blocking findings," 2026-08-17 23:00 ET — same day. `revolver.mjs:86` is a `normalizeClass()` allowlist over `{A,B,C}`; `select()` (`:161`) and `fire()` (`:338`) both default `'A'`; Class C returns `false` from every chamber. I ran it directly:

| input | → | input | → |
|---|---|---|---|
| `'A'` `'B'` `'C'` | A B C | `0` `1` | **A** |
| `'a'` `'b'` `' b '` | A B B | `{}` `['A']` `['B']` | **A** |
| `undefined` `null` `''` | **A** | `'SECRET'` `'TRUE'` | **A** |
| `'B​'` (zero-width) | **A** | `'Β'` (Greek Beta U+0392) | **A** |

`node bin/revolver/cli.mjs selftest` → **27/27 passed**, including nine named class-gate fixtures and one positive control (`class gate still admits an explicit B`).

The last two rows are the payoff and worth internalizing: **nobody wrote a zero-width or homoglyph rule for the class gate.** The allowlist absorbed both for free, because "not in `{A,B,C}`" is a complete predicate while "not equal to `'A'`" never can be. Contrast `[[2026-08-04-unicode-security-human-review-controls]]`, where the guard's *denylist* of identity terms needed an explicit `CONFUSABLES` map of 40+ codepoints and a separate `ZERO_WIDTH` strip, hand-maintained forever. Same repo, same author, same week — one control needed a Unicode research project and the other needed a `Set`.

Two disciplines to keep from this: the fix landed in **one function every path calls**, not in the two callers; and the fix shipped **with fixtures for the absent inputs**, which is what makes it hold when someone refactors `select()` in six months.

### JARVIS — bin/revolver/guard.mjs: one inverted default is still live

`guard.mjs:94`:

```js
function isAllowlistable(ruleId) {
  return !ruleId.startsWith('secret.') && ruleId !== 'identity.term';
}
```

This is the *allowlist-of-exemptions* problem the task names — and read carefully, it is itself a **denylist over rule ids**. Today it is correct: `identity.term` was added after Ultron measured that it was the rule doing all the real blocking on repo content, so `--allow identity.term` (the one-flag defeat) is now refused, confirmed by the selftest line `identity.term is not allowlistable → block`. But the *shape* is wrong: add a `pii.ssn` rule tomorrow and it is silently downgradeable by `--allow` unless someone remembers to extend this boolean expression. The exemption list defaults to permitting.

Fix (XS, same shape as `normalizeClass`): put the property on the rule, not on the exclusion expression —

```js
// in each RULES entry, only where intended:  allowlistable: true
function isAllowlistable(ruleId) {
  return RULES.find((r) => r.id === ruleId)?.allowlistable === true;
}
```

Now a new rule is non-downgradeable by default, an unknown/typo'd `--allow` id is refused rather than silently ignored, and the permission is declared next to the thing it permits. Same three-question test: unknown rule id → refuse; absent field → refuse; new rule → refuse.

The `refusedAllows` logging and the `--allow` ledger write are already right — and note that the related P3 (warnings recorded only on the success path) is the observability half of the same principle: **an allowance that isn't recorded on the failure path is an exemption with no audit trail.**

### JARVIS — the ledger itself is stale, and that's an operational finding

`areas/learning/security-ledger.md` line 42 (revolver P0-1), line 43 (guard identity P1) and line 51 (`state.mjs` fails open) all still read `| open |`. All three are closed in source:

- `state.mjs:29-49` now distinguishes `ENOENT` (genuinely first run → `emptyState()`) from unreadable (`throw`) from present-but-unparseable (`throw` with "refusing to run with no quota or cooldown memory"). That is exactly the branch-splitting from question 3 above, and its comment names the correct neighbours (`keys.loadKeys` fails closed, `loadChambers` throws) as the intended discipline.
- `bin/career/attach.py` is fixed on both P1s: `page_matches()` is now a **structural host comparison** (`host == n or host.endswith('.' + n)`, https-only, `file://` carve-out for the local fixture), which closes the unanchored-substring P2 — its docstring records that `needle in url` accepted `greenhouse.io.attacker.tld`, `attacker.tld/greenhouse`, and `attacker.tld/?ref=greenhouse.io`. `pick_page()` now **refuses on multiple matches** rather than taking `hits[0]`, with the right one-line justification: "Taking hits[0] meant page-enumeration order chose which tab got the resume — an arbitrary decision dressed up as a default." And `describe()` now raises on an `inner_text()` timeout instead of swallowing it into `""`, because `SUBMIT_RE.search("")` is `None` — an unreadable control read as safe.

The ledger's write pattern is: fixes get appended as new summary lines (e.g. line 320 for the career lane), the original line's `status` field is never touched. That means **the `status` column is not load-bearing and the ledger over-reports open risk**. Two options — reconcile statuses in the weekly pass, or drop the column and treat every line as an append-only event. Either is fine; the current half-state is the worst one, because it trains you to ignore `open`.

### Auctus — the two allowlists that held, and why

Both counterexamples are worth reading as the positive pattern:

- `saas-lead-gen-enterprise/lib/leads/neon-sql.ts:84-90` — every identifier interpolated into SQL text comes from a `Record` keyed by the union type (`SORT_COLUMNS[q.sort] ?? "score"`) and direction is `q.dir === "asc" ? "ASC" : "DESC"` — a two-element enumeration producing a **literal**, never the user's bytes. There is no input that reaches the query string; there is only a lookup. That is why it verified clean without anyone auditing for quoting or escaping: the injection sink was never handed attacker-derived text at all. Note the `?? "score"` — the absent-value branch is written, and it resolves to a safe constant.
- `wall-street-os/lib/net/safeFetch.ts:39` — `ALLOWED_PORTS = new Set(["", "80", "443", "8080", "8443"])`, with the empty string explicitly included and explicitly commented ("An empty port… means the scheme default (80/443), which is allowed"). That is the absent-value branch handled *as a decision* rather than a fallthrough. The comment also names why the allowlist beats the IP-based SSRF check it sits next to: "Denying everything else closes the 'public host, unexpected port' surface… that IP-based SSRF checks alone don't cover."

Applied forward: the Auctus deliverables that take a client-supplied sort field, filename, webhook URL, tenant id or export column need the neon-sql treatment — a `Record<Union, string>` lookup with a constant fallback, not a sanitizer.

### Alt. Ego — same shape, config layer

`[[2026-09-08-fail-closed-configuration-design]]` found `AUTH_MODE` defaulting to `'dev'` with `assertAuthConfig()` wrapped in `if (NODE_ENV === 'production')`. That is this brief's pattern at the configuration layer: the security-relevant default is the *convenient* value, and the check only runs when one specific string matches. It is `cls = 'B'` in a different file. The same fix applies — one `resolveAuthMode()` that returns the strict mode for `undefined`, `''`, and anything not in the known set, called by every path, with fixtures for the absent inputs. Before the beta, that function is the single highest-leverage twenty lines in the auth surface, and it's the one an attacker reaches without credentials.

## How this connects to the wiki

- **Strengthens:** `[[2026-09-08-fail-closed-configuration-design]]` — this is the code-level sibling of that config-level brief; the "nine `NODE_ENV` gates reading one variable" finding is the same single-normalizer principle stated from the failure side.
- **Strengthens:** `[[2026-07-30-shape-validation-at-trust-boundaries]]` — supplies the missing half: shape validation says *what* to check, fail direction says *what to do when the shape can't be determined*.
- **Strengthens:** `[[2026-08-04-unicode-security-human-review-controls]]` — measured proof that an allowlist over a normalized value gets confusable- and zero-width-resistance for free (`'B​'` → `A`), where the guard's denylist needed a hand-maintained 40-codepoint map.
- **Strengthens:** `[[2026-07-31-fail-closed-gates-over-llm-written-data]]`, `[[2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution]]`, `[[2026-08-20-trusted-hop-client-ip-derivation]]` — the null-tenant-to-shared-default and `Math.max(0, len - N)`-clamps-to-index-0 findings are both "the absent-value branch resolves to the attacker-favourable value."
- **Strengthens:** `[[2026-08-25-regression-tests-that-can-fail]]` — the revolver selftest's nine absent/malformed fixtures plus one positive control is the concrete template.
- **Strengthens:** `[[2026-06-06-input-validation-vs-output-encoding]]` — adds the fail-direction axis to the validation side.
- **New page worth writing:** `[[fail-direction-as-a-design-decision]]` — the pillar concept: every gate has an absent-value branch; name it, test it, and put it in one function. Should absorb the five-question review heuristic and become the page Ultron cites on every future gate audit.
- **New page worth writing:** `[[denylist-recurrence-cves]]` — Spring CVE-2010-1622 → CVE-2022-22965 and PHP CVE-2012-1823 → CVE-2024-4577 → CVE-2024-8926, as the standing evidence that a patched denylist is a denylist that will be bypassed again.

## Where we're uncertain

- **The revolver fix is verified in source and by selftest, not by a live fire.** Every hosted chamber requires a key and `chambers.json` ratification; the class gate is proven at `select()`, which is the correct choke point, but nobody has watched a Class A workload get refused end-to-end against a live endpoint. The gate is proven; the integration is inferred. *(inference)*
- **`isAllowlistable` is a finding about shape, not a live exploit.** Rule ids come from `guard.mjs`'s own `RULES` array and `--allow` is operator-supplied, so there is no attacker path today. It is a latent inverted default of exactly the kind that produced the P0 — which is the reason to fix it, not evidence that it's currently being abused.
- **The ledger-staleness claim is about the three revolver lines and the one career line I checked.** I did not audit all ~330 ledger entries for status accuracy, so "the status column is unreliable" is generalized from four confirmed cases plus the observed append-only write pattern. *(inference — worth a full reconciliation pass to confirm.)*
- **NIST SP 800-53 SC-7(5)** ("Deny network communications traffic by default and allow network communications traffic by exception") is the deny-all/permit-by-exception anchor, but its scope is network boundary protection, not application-level value comparison. SI-10 (Information Input Validation) and AC-3 (Access Enforcement) are the closer application-layer controls, and neither states the fail direction as explicitly as Saltzer & Schroeder does. Don't over-cite SC-7(5) for a code-level gate.
- **ASVS v5.0 requirement 2.2.1** mandates "positive validation against an allow list of values, patterns, and ranges" at L1 for security-decision input, L2+ for all input — but ASVS has no explicit "choose the fail direction at the absent-value branch" requirement that I could find across V1/V8/V15/V16. The strongest normative statement on the fail direction remains CWE-636 and the 1975 paper.
- **CVE-2024-8926's real-world reach is small** — it needs a non-standard ACP-set-to-OEM-codepage registry configuration, which PHP's own advisory calls "unlikely to occur in a real environment." It's cited here as a clean demonstration of denylist recurrence, not as a live threat.

## If Kenneth wants to push further

1. **Sweep the fleet for inverted defaults mechanically.** `rg "===\s*['\"]" ` and `rg "catch\s*\{?\s*return"` across `bin/`, `jarvis-ui/`, `alt-ego/`, `saas-lead-gen-enterprise/`, `wall-street-os/`, filtered to functions whose names match `/allow|deny|block|permit|valid|safe|can|is|check|guard/`, then run the three-value test on each hit. The revolver and Alt. Ego occurrences say the base rate is not low, and this is the exact sweep Vision's `[[2026-09-08-fail-closed-configuration-design]]` brief argued for at the config layer — extended to the code layer. Worth pairing with Ultron as an audit lane.
2. **Make the absent-value branch a gate in the pre-deploy checklist.** One line: *every security-relevant comparison must have an explicit branch for absent/unparseable input, and a test fixture exercising it.* That converts this brief from knowledge into enforcement, which is the only form that survives a deadline. `/predeploy` already hard-gates the production stack checklist — this belongs there.

## Sources

Accessed 2026-09-18. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Saltzer, J.H. & Schroeder, M.D., "The Protection of Information in Computer Systems," Proc. IEEE 63(9), 1975 — §I.A.3(b) Fail-safe defaults, §I.A.3(c) Complete mediation.** https://web.mit.edu/Saltzer/www/publications/protection/Basic.html — the load-bearing primary: "Base access decisions on permission rather than exclusion… A design or implementation mistake in a mechanism that gives explicit permission tends to fail by refusing permission, a safe situation, since it will be quickly detected. On the other hand, a design or implementation mistake in a mechanism that explicitly excludes access tends to fail by allowing access, a failure which may go unnoticed in normal use." Complete mediation supplies the front-door-vs-library argument. Tier: **primary**.
2. **CWE-184: Incomplete List of Disallowed Inputs.** https://cwe.mitre.org/data/definitions/184.html — "Do not rely exclusively on detecting disallowed inputs… too many variants to encode a character… high likelihood of missing some variants." Parents CWE-693, CWE-1023. Tier: **primary**.
3. **CWE-697: Incorrect Comparison** (pillar) and **CWE-183: Permissive List of Allowed Inputs.** https://cwe.mitre.org/data/definitions/697.html · https://cwe.mitre.org/data/definitions/183.html — CWE-183 and CWE-1023/1024 are children of CWE-697; CWE-183 maps to OWASP A04:2021 Insecure Design. Establishes that both list types are comparison failures, not validation failures. Tier: **primary**.
4. **OWASP Input Validation Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html — "Allowlist validation involves defining exactly what IS authorized, and by definition, everything else is not authorized"; denylist filters are "massively flawed"; normalization is listed before character allowlisting for free-form Unicode. Tier: **primary**.
5. **NVD CVE-2024-4577** (published 2024-06-09, CVSS 3.1 base 9.8, `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`; PHP 8.1.<29 / 8.2.<20 / 8.3.<8). https://nvd.nist.gov/vuln/detail/CVE-2024-4577 (retrieved via the NVD 2.0 REST API) — "Windows may use 'Best-Fit' behavior to replace characters in command line given to Win32 API functions. PHP CGI module may misinterpret those characters as PHP options." The encoding-view bypass of the CVE-2012-1823 denylist. Tier: **primary**.
6. **php/php-src security advisory GHSA-p99j-rfp4-xqvq — CVE-2024-8926** (PHP < 8.1.30 / 8.2.24 / 8.3.12). https://github.com/php/php-src/security/advisories/GHSA-p99j-rfp4-xqvq — bypass of the CVE-2024-4577 fix via codepage 437 mapping `0xA8` → `"`. Second-order denylist recurrence; the advisory itself notes the required registry configuration is "unlikely to occur in a real environment." Tier: **primary**.
7. **NVD CVE-2022-22965** (published 2022-04-01, CVSS 3.1 base 9.8; Spring Framework 5.3.0–5.3.17, ≤5.2.19; fixed 5.3.18 / 5.2.20) + **spring-projects/spring-framework commit `002546b3e4b8d791ea6acccb81eb3168f51abb15`, "Refine PropertyDescriptor filtering," Brian Clozel, 2022-03-31.** https://nvd.nist.gov/vuln/detail/CVE-2022-22965 · https://github.com/spring-projects/spring-framework/commit/002546b3e4b8d791ea6acccb81eb3168f51abb15.patch — the diff read verbatim from the `.patch`: literal-name denylist (`"classLoader".equals(...)`) replaced by a name allowlist on `Class` plus a type-based rule. The canonical denylist-recurrence case. Tier: **primary**.
8. **CWE-636: Not Failing Securely ('Failing Open').** https://cwe.mitre.org/data/definitions/636.html — "its design requires it to fall back to a state that is less secure than other options that are available"; cites Saltzer & Schroeder 1975. Parents CWE-657, CWE-755. The `catch { return permissive }` heuristic. Tier: **primary**.
9. **CWE-625: Permissive Regular Expression.** https://cwe.mitre.org/data/definitions/625.html — missing `^`/`$` anchors turn validation into substring matching; peer of CWE-183 under CWE-697. Covers the `--url-contains` and `SUBMIT_RE` cases. Tier: **primary**.
10. **OWASP ASVS v5.0, V2 Validation and Business Logic, req. 2.2.1.** https://github.com/OWASP/ASVS/blob/master/5.0/en/0x11-V2-Validation-and-Business-Logic.md — "positive validation against an allow list of values, patterns, and ranges"; L1 for security-decision input, L2+ for all input. Also V8.2.1: function-level access "restricted to consumers with explicit permissions." Tier: **primary**.
11. **NIST SP 800-53 Rev. 5 — SC-7(5) Deny by Default — Allow by Exception; SI-10 Information Input Validation; AC-3 Access Enforcement.** OSCAL catalog, https://github.com/usnistgov/oscal-content (`NIST_SP-800-53_rev5_catalog.json`) — SC-7(5): "Deny network communications traffic by default and allow network communications traffic by exception… ensures that only those system connections that are essential and approved are allowed." Scoped to network boundaries; SI-10/AC-3 are the application-layer neighbours. Tier: **primary**.
12. **Kenneth's own source, read and executed 2026-09-18:** `bin/revolver/lib/revolver.mjs:86-99` (`normalizeClass`, `ceilingCarries`), `:161`, `:338`; `bin/revolver/lib/guard.mjs:44-58, 88-95, 242-244`; `bin/revolver/lib/state.mjs:28-49`; `bin/revolver/cli.mjs:104-106, 364-379`; `bin/revolver/revolver.ps1:31`; `bin/career/attach.py:100, 220-266, 348-356`; `saas-lead-gen-enterprise/lib/leads/neon-sql.ts:37, 84-90, 252`; `wall-street-os/lib/net/safeFetch.ts:35-39`; `areas/learning/security-ledger.md:42-52, 204, 320`; git commit `e892c3d1` (2026-08-17 23:00:26 -0400). Measured: `normalizeClass` over 18 inputs; `node bin/revolver/cli.mjs selftest` → 27/27. Tier: **primary**.
