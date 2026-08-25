---
agent: vision
query: Writing a regression test capable of failing — proving a new test discriminates by running it against the unfixed code, and the recurring false-green shapes
date: 2026-08-25
mode: concept
domain: secure-coding
top_finding: A passing test is evidence of nothing until you have seen it fail against the unfixed code — every false-green shape Kenneth has hit (unset secret, over-broad status assertion, skip-as-pass, empty fixture, marker in the wrong channel, wrong driver, stale `.tsbuildinfo`) is a case of *antecedent failure*: the assertion is satisfied by a state that has nothing to do with the property, and the one-mutant positive control is the only cheap check that catches all of them at once.
applies_to: [auctus, alt-ego, jarvis]
connects_to: [2026-08-17-nextjs-app-router-authorization-boundaries, 2026-08-19-structural-vs-procedural-invariants-client-boundary, 2026-07-31-fail-closed-gates-over-llm-written-data, 2026-08-24-postgres-data-modifying-ctes-and-atomic-upserts, 2026-08-20-trusted-hop-client-ip-derivation, eval-safety-gap, containment-verification, verified-code-generation, auctus-systems-and-ops, alt-ego, jarvis]
---

# Regression Tests That Are Capable of Failing

`VERIFY: (1) "pytest exits 0 when every test in the run is skipped" — if wrong, the skip-as-pass argument loses its sharpest example. (2) "Stripe webhook verification is a purely local HMAC-SHA256; an arbitrary whsec_ string arms the code path with no Stripe account contacted" — this is what makes Kenneth's Fix S free and safe. (3) "auctus-portal's `npm run typecheck` is `tsc --noEmit` against `"incremental": true`, so the stale-.tsbuildinfo false-green vector is live in that repo right now."`

## Mode

**concept** — this is a discipline Kenneth is acquiring, not a lookup. He has now hit seven distinct false-green shapes for real across two live repos, which means the failure is systematic, not incidental. Shaped for retention: the one principle, then a named taxonomy of the shapes so he can recognize them by silhouette, then the exact edits to three files.

## Answer

A test that has only ever been observed passing carries **zero bits of information**. You know it is satisfiable; you do not know it is *falsifiable by the bug it names*. The formal name for what goes wrong is **antecedent failure** — Beer, Ben-David, Eisner and Rodeh's 2001 result that a property can be "trivially valid because the pre-condition of the implication is not satisfiable," which they generalized to **vacuity** [1]. A vacuous pass and a real pass are byte-identical in the report. The only way to tell them apart is to force the antecedent false and watch the check go red.

The operational form of that is a **one-mutant mutation test where the mutant is the real bug**: delete the guard, rebuild, run the suite, see it fail with a message naming the leak, restore, run again, see it green. That is precisely what Kenneth's own 2026-08-17 remediation did — `NEGATIVE-TESTED: the guard was temporarily removed, rebuilt, and the new check FAILED with 'LEAKED: /admin/<id> -> 200, /admin/<id> [RSC] -> 200', then restored and re-verified green` [ledger:278]. That paragraph is the model. Everything else in this brief is a taxonomy of what happens when you skip it.

The literature backs the ranking hard. Mutation testing — kill the mutant or the test is not testing — dates to DeMillo, Lipton and Sayward (1978) and is surveyed by Jia and Harman [2]. Just et al. (FSE 2014) established that mutant detection is *correlated with real fault detection*, which is what licenses using mutants as a proxy at all [3]. Inozemtseva and Holmes (ICSE 2014) showed the thing people substitute for this — **coverage — is not strongly correlated with test suite effectiveness once suite size is controlled** [4]. Zhang and Mesbah (FSE 2015) showed what *is*: **assertions** — assertion count and assertion coverage correlate strongly with mutation-measured effectiveness [5]. PIT states it as plainly as anyone: *"Traditional test coverage measures only which code is executed by your tests. It does not check that your tests are actually able to detect faults"* [6].

## How it works

### The principle in one line

> A test is a claim of the form *"if the bug is present, this run goes red."* You have not tested the claim until you have put the bug back.

TDD's red step is the same idea, applied prospectively. What Kenneth needs is the retrospective version — for a regression test written *after* a finding, the unfixed code is still in `git`, so the positive control costs one `git stash` and one rebuild.

### The taxonomy — nine shapes, grouped by which link breaks

**Group A: the check never ran.**

1. **Unarmed.** The environment lacks a precondition, so the code under test short-circuits *before* the property is reachable. auctus-portal: `.env.local` had no `STRIPE_WEBHOOK_SECRET`, so `hasWebhookSecret()` was false and `route.ts:43-48` returned 500 "Webhook not configured" before `verifyWebhook` was ever called [ledger:183]. The internet-facing, money-moving endpoint had **zero exercised coverage** in the environment where 25 and 22 checks were observed green.
2. **Skip-as-pass.** A conditional guard removes checks and the harness's exit code is blind to it. `smoke-flows.mjs:287-290` wrapped the *entire* positive PAY block in a skip when the secret was unset — accepted-webhook, marked-paid, replay-is-a-no-op, unreferenced-session all skipped, "all checks passed" printed [ledger:183]. This is not a hand-rolled-harness problem: **pytest exits 0 when every test in the run is skipped** — verified directly, one `@pytest.mark.skip` test, `1 skipped in 0.05s`, `EXIT=0`. pytest's documented codes are 0 = "All tests were collected and passed successfully" and 5 = "No tests were collected" [7]; there is no code for "collected and then all skipped," so a fully-skipped suite is indistinguishable from a fully-passing one at the exit-code boundary the CI gate reads. Jest gets the adjacent case right by default — `--passWithNoTests` exists as an opt-*in*, meaning zero test files is a failure unless you ask otherwise [8].
3. **Silently-inert marker.** pytest again: an unregistered or mistyped `@pytest.mark.name` "emits a warning" rather than erroring unless `--strict-markers` is set, in which case "any unknown marks... will trigger an error" [9]. A typo turns a decorator into a no-op. Same class as a conditional that never fires.

**Group B: the check ran but could not fail.**

4. **Over-broad oracle.** The assertion admits states other than the intended one. `smoke.mjs:404-427` accepted `400 || 500` on both negative webhook tests, so both passed on the *misconfiguration* branch and the HMAC was never exercised [ledger:183]. This is textbook antecedent failure: the disjunct `|| 500` is satisfied by a state where the property under test does not exist. The remedy Beer et al. prescribe for vacuity — demand an **interesting witness**, a run in which the antecedent actually holds — is exactly "assert 400 specifically, and separately assert that the process was armed."
5. **Empty fixture.** The system holds no data the exploit could reveal, so the probe is structurally incapable of failing. auctus-portal, P0-1: an early probe on `:3042` came back clean, but *"the earlier 'clean' probe on :3042 was an EMPTY Postgres store, NOT a gate; do not read that as safety"* [ledger:271]. Stryker names this state explicitly — **`NoCoverage`: "The mutant isn't covered by one of your tests and survived as a result"** [10]. A leak probe against an empty store is a permanent `NoCoverage`.
6. **Marker in the wrong channel.** The assertion targets a signal the payload does not carry. Two directions:
   - *Asserting on the wrong channel.* The 08-17 P0 shipped **a 200 rendering a login form** while the record leaked in the flight payload. A status-code assertion would have passed. Which is why the fixed suite deliberately **does not assert status codes on the leak checks** and asserts only on the body — `smoke.mjs:509-511` matches `body.includes(canary) || body.includes(email) || body.includes("Smoke Test Co")` across 19 surfaces probed both plain and with `RSC: 1`, and records the status only as *diagnostic detail* in the failure string, never as the predicate. That inversion is the whole lesson of [[2026-08-17-nextjs-app-router-authorization-boundaries]] operationalized in a test.
   - *The marker never entered the record.* The re-audit found the canary sweep *"covered two BINARY surfaces whose responses contain none of its three markers; the canary now lives inside the PDF bytes"* [ledger:261]. Fixed at `smoke.mjs:71`: `Buffer.from('%PDF-1.7\n%${canary}\n')`. An absence proves nothing unless the presence was possible.
7. **Mutation lands outside the property.** alt-ego's "tampered token" check mutates the last 2 **signature** characters — that proves signature checking, not payload-tamper rejection, and *"degenerates to a duplicate-replay check ~1 in 4096"* [ledger:249]. The negative case can silently collide with a *different passing path*, so even the red arm is ambiguous.
8. **Wrong driver.** The test runs against an implementation that structurally cannot exhibit the failure mode. `failClosed` *"is inert on the file driver (localRateLimit has no DB to fail); it only bites on the Postgres path, which is the production path"* [ledger:283]. The inverse bit the lease tests: they were gated `if (!usingDb())` and **skipped on Postgres**, *"which had it exactly backwards since the SQL lease is a different implementation from the file one and the one that handles money"* [ledger:261]. Two drivers means two properties, not one property tested twice.
9. **Ordering.** The assertion runs before the state it depends on exists. alt-ego `smoke-auth.mjs:96-102` compares `magic/request {email}` against `{no-${email}}` for enumeration parity — but *"the user is not created until magic/verify runs 11 lines LATER, so it compares unknown-to-unknown and would pass even if the endpoint 404'd on misses"* [ledger:249]. The ledger's own verdict is the right frame: **the property does hold; the test does not establish it.** Those are different facts and only one of them is a gate.

**Group C: the checker never looked.**

10. **Stale build/test artifact.** An incremental cache lets the checker skip the changed input. JARVIS precedent: commit `f4c5f0e` in `saas-lead-gen-enterprise` shipped code with TS2304 in `localStore.ts` and TS2352 in `rev-sources-check.ts` while its message claimed **"Gate verified → EXIT:0"** — a stale `.tsbuildinfo` let `tsc` skip the changed files [[project_false_green_gate_tsbuildinfo]]. TypeScript's `--build` mode documents the escape hatch — **`--force`: "Act as if all projects are out of date"** — and warns that timestamp-based up-to-dateness can be wrong after source-control operations [11]. Note the asymmetry: `--force` is a `tsc --build` flag, and Kenneth's `typecheck` script is *not* `--build` (see below). The general vector covers Jest's `--onlyChanged`/haste cache, Next's `.next` cache, and any `pytest --lf`-style selector.

**Group D: the check's scope was wrong.**

11. **Un-audited remediation.** *"A remediation is new code and deserves the same audit as the code it replaces; this one shipped a regression that was worse than the finding on one deployment mode"* [ledger, P2-3]. Kenneth's 2026-08-22 same-day re-audit found **1 P1, 4 P2, 4 P3 inside the fixes** — including a P1 the morning's own fix had armed (a 60-second webhook rate window in front of a prune with no `bucket` predicate, which one anonymous empty POST would have used to wipe the admin brute-force lockout counters) [ledger:261]. The regression test for finding N does not cover the fix for finding N's own new failure modes.

### Flaky ≠ vacuous — do not treat them with the same reflex

A **flaky** test fails nondeterministically on unchanged code; Luo, Hariri, Eloussi and Marinov's taxonomy (201 flaky-fixing commits across 51 projects) puts async waits, concurrency and test-order dependency at the top [12]. A **vacuous** test passes deterministically for a reason unrelated to its property. The reflex for flakiness — retry, loosen the assertion, add tolerance — is the *mechanism that manufactures vacuity*. `400 || 500` looks exactly like a reasonable flake-tolerance widening. It was the bug. **When a security check is flaky, fix the determinism, never the predicate.**

### The oracle problem, and why assertion strength is the lever

Barr, Harman, McMinn, Shahbaz and Yoo define the test oracle problem as distinguishing correct from incorrect behavior for a given input [13] — and every shape above is an oracle that answers "correct" for the wrong reason. Schuler and Zeller's **checked coverage** measures the percentage of executed statements that actually *influence the computation of a test oracle*, via dynamic slicing; they report it is a *more sensitive* indicator of oracle quality than mutation testing itself [14]. That is the formal statement of "the canary must be in the payload you assert on": a statement that produced the leaked bytes but is not in the backward slice of any assertion is executed, covered, and untested.

### The tools, if Kenneth wants a number

- **Stryker** (JS/TS, official mutation runner): mutant states `Killed` / `Survived` / `NoCoverage` / `Timeout` / `CompileError` / `Ignored`; **mutation score = `detected / valid * 100`**, with a second metric `detected / covered * 100` [10]. Watch the denominator — reporting the covered-code score is itself a flattering false-green, since it excludes the `NoCoverage` mutants that are the honest signal.
- **PIT** (JVM) — same discipline, and the clearest official statement of why coverage is the wrong metric [6].
- Neither runs against an HTTP smoke suite. For Kenneth's `.mjs` suites the practical substitute is the **manual one-mutant control** — which is what he already did once and should now make procedure.

## How this applies to Kenneth's stack

### Status correction first: the ledger has a stale row

`areas/learning/security-ledger.md:183` still marks the P2-2 webhook false-green **open**. It is not. Commits `d3c2b49` and `1d3e749` ("fix(verification): two checks that reported green about the wrong thing") landed it, and I verified the code in the working tree:

- `scripts/smoke.mjs:428` — `check("webhook suite is actually armed (STRIPE_WEBHOOK_SECRET set on this process)", !!process.env.STRIPE_WEBHOOK_SECRET, ...)`
- `scripts/smoke.mjs:443` — tightened to `noSig.status === 400` (the `|| 500` is gone)
- `scripts/smoke-flows.mjs:506` — the same arming check, and the skip now sits *behind* a recorded failure
- `scripts/smoke-flows.mjs:874` — the same pattern extended to `PORTAL_NOTIFY_WEBHOOK`

Close the row. A ledger that says "open" on a fixed finding is its own false signal, in the opposite direction.

### Fix 1 — arm the HMAC, and understand why it's free

**Stripe webhook verification never contacts Stripe.** The manual-verification procedure is entirely local: split `Stripe-Signature` on `,` and `=` to get `t` and `v1`; build `signed_payload = timestamp + "." + raw_body`; "Compute an HMAC with the SHA256 hash function. Use the endpoint's signing secret as the key, and use the `signed_payload` string as the message"; then constant-time-compare and check the timestamp against a tolerance whose library default is 5 minutes [15]. The `whsec_` prefix is convention, not validation — the secret is *only* an HMAC key.

So the smoke harness can mint its own. Add to `package.json`:

```
"smoke:armed": "STRIPE_WEBHOOK_SECRET=whsec_test_local_only node scripts/smoke.mjs",
"smoke:flows:armed": "STRIPE_WEBHOOK_SECRET=whsec_test_local_only node scripts/smoke-flows.mjs"
```

and start the dev server with the same value. It must be set on **both** processes — the server verifies, the script signs. No Stripe account, no live key, no PII, nothing that violates the Class A boundary. That is the point the ledger's Fix S was making and it deserves to be a script rather than a remembered incantation.

Guard against the *opposite* mistake too: `whsec_test_local_only` must never be the production value. One line in `stripe:doctor` — refuse to start if `NODE_ENV=production` and the secret matches the test literal.

### Fix 2 — assert the check *count*, not just the failure count

This is the residual gap in both suites and it is not yet closed. Verified in source: `smoke.mjs:41-45` and `:585-586` track only `let failures = 0` and `process.exit(failures ? 1 : 0)`; `smoke-flows.mjs:43` and `:984-985` are identical. **Neither suite knows how many checks ran.** So a check that vanishes into an `else` branch (`smoke-flows.mjs:512`), an `if (port)` branch (`:881`), or an early `throw` reduces the denominator invisibly. "35/35 green" and "31/31 green" print the same shape of success.

```js
let ran = 0, failures = 0;
const EXPECTED_CHECKS = 35;           // bump deliberately when you add one
function check(name, ok, detail = "") {
  ran++;
  console.log(`${ok ? "  ok  " : "  FAIL"}  ${name}${detail ? `  — ${detail}` : ""}`);
  if (!ok) failures++;
}
// ...at the end, before the exit:
if (ran !== EXPECTED_CHECKS) {
  console.log(`  FAIL  suite ran ${ran} checks, expected ${EXPECTED_CHECKS}`);
  failures++;
}
console.log(`${ran}/${EXPECTED_CHECKS} checks ran, ${failures} failed`);
process.exit(failures ? 1 : 0);
```

Twelve lines that convert every future skip-as-pass in this repo into a red. It is the hand-rolled equivalent of `--strict-markers` + `--passWithNoTests=false`: **the suite asserts its own shape.**

### Fix 3 — close the `.tsbuildinfo` vector permanently in auctus-portal

The vector is live in that repo today, verified:

- `package.json` → `"typecheck": "tsc --noEmit"`
- `tsconfig.json:15` → `"incremental": true`
- `tsconfig.tsbuildinfo` exists at repo root, 113,239 bytes, mtime 2026-08-24

So `npm run typecheck` reads and writes a cache — the exact configuration that produced JARVIS's `EXIT:0` on non-compiling code. Because this is `tsc --noEmit` and *not* `tsc --build`, **`--force` does not apply**; the correct override is `--incremental false`. Confirmed working on the repo's TypeScript 5.9.3: `npx tsc --noEmit --incremental false` → EXIT 0, and it did not touch `tsconfig.tsbuildinfo` (mtime unchanged), which is the proof the cache was bypassed rather than refreshed.

```
"typecheck": "tsc --noEmit",
"typecheck:cold": "tsc --noEmit --incremental false"
```

`typecheck:cold` is the gate; `typecheck` stays for the fast inner loop. Keeping both is the honest split — the fast one is for feedback, the cold one is for claims. Same edit belongs in every JARVIS gate wrapper under `bin/loops/gates/` and in `/predeploy`.

### Fix 4 — alt-ego `smoke-auth.mjs`, three narrow edits

1. **Move the enumeration-parity pair after user creation.** Right now it runs 11 lines too early and compares unknown-to-unknown [ledger:249]. Then add the positive control: temporarily make `magic/request` 404 on a miss and confirm the check goes red. If it doesn't, the check still isn't a check.
2. **Split the tamper test in two.** One arm mutates the **signature**; a second, separate arm mutates a **payload claim** (flip the `sub`/user id) and re-signs nothing — that is the property "a modified payload is rejected," which the current test does not cover. And kill the 1-in-4096 degeneration: derive the mutation deterministically (flip a fixed byte to a *guaranteed different* value) instead of overwriting 2 hex chars with a random pair that can collide with the original.
3. **Add the second user.** The single most important post-RLS property — "user A cannot read or write user B's data" — has zero coverage because *there is no second user in the suite at all* [ledger:249]. Three cross-user assertions. This one is not a false-green; it is an absent green, which is at least honest, but it is the highest-value gap on that file.

Apply the check-count invariant here too. "18/18 passing" as a deploy gate means nothing without an assertion that 18 is the right number.

### Fix 5 — make the positive control a step, not a virtue

Add to the auctus-portal README, next to the smoke instructions:

> **Every new security check ships with a recorded negative test.** Break the guard (`git stash` the fix, or comment the line), **rebuild** — a Next.js check against a stale `.next` is the same false green as a stale `.tsbuildinfo` — run the suite, paste the red output into the commit message, restore, re-run green. A check whose red output you have never seen is not a check.

The rebuild step is load-bearing and easy to drop. The 08-17 entry says it explicitly: *"the guard was temporarily removed, **rebuilt**, and the new check FAILED"* [ledger:278]. Without the rebuild you are mutating source that the running server never loaded, and the "still green" you observe is shape #10, not evidence of a bad test.

### Fix 6 — the two things that are code-verified only

`ledger:283` is honest that the admin lockout is *"verified at the PRIMITIVE level... and by reading the committed diff, but never as a live 11th-attempt lockout through the real form,"* and the XFF hop-counting is code-and-build-verified only. Reading a diff is not a test — it is a review, and reviews miss the class of bug where the primitive is correct and the *wiring* is not (which is exactly what happened with `failClosed` being inert on the file driver). Two consequences:

- Drive the lockout end-to-end. The prior attempt failed on a Server Action wire-format mismatch, not a defect — solvable by driving the actual `<form>` POST rather than reconstructing the action id. 21 requests against a fresh smoke client is not a re-runnability problem if it uses its own rate-limit bucket.
- **Run the security suite on the Postgres driver**, since that is production and `failClosed` cannot fail on the file driver. The 08-22 pass already proved this matters and already rewrote the lease tests driver-agnostic. Generalize it: for any check whose property depends on the driver, the suite should assert *which driver it ran against* and fail if that's the one that can't exhibit the behavior.

### For JARVIS

The `/predeploy` gate and the `bin/loops/gates/` wrappers inherit all of this. Three standing rules, cheap to encode:

1. **Cold checkers.** `--incremental false` for `tsc --noEmit`; delete `.next` before a build that a gate reads; no `--onlyChanged` in a gate.
2. **Arity assertion.** Every gate script prints `ran N of N expected` and fails on a mismatch. This is the fail-closed principle from [[2026-07-31-fail-closed-gates-over-llm-written-data]] applied to the *gate itself* — an absent result is a failure, not a neutral.
3. **A skip is a failure.** In every harness Kenneth owns. Where he can't own it (pytest), pass `--strict-markers --strict-config -W error` and add an explicit `assert collected == expected` in `conftest.py`, because pytest's exit code will not tell him.

There is a mirror of this in the agent stack worth naming: the eval-gate loops under `bin/loops/` judge agent output against a rubric. A rubric item that *cannot be scored false* by any realistic output is exactly a vacuous assertion, and `eval-gate.ps1` will report green forever. The same positive control applies — feed it a deliberately bad artifact and confirm the rubric goes red. Connects directly to [[eval-safety-gap]]'s proxy-target divergence framing: a vacuous check is the degenerate case where the proxy has decoupled from the target entirely.

## How this connects to the wiki

- **Strengthens:** [[2026-08-17-nextjs-app-router-authorization-boundaries]] — that brief's `[les-00001]` lesson ("an HTTP status code alone is never valid evidence of an authorization gate — only absence of the sensitive data from the response body counts") is the *specific* case; this brief is the general law it instantiates, and explains why the smoke suite deliberately omits status assertions on leak checks.
- **Strengthens:** [[2026-07-31-fail-closed-gates-over-llm-written-data]] — extends fail-closed from the data path to the *verification* path. An unarmed, skipped, or vanished check is an absent result, and absent must mean fail.
- **Strengthens:** [[2026-08-19-structural-vs-procedural-invariants-client-boundary]] — a structural invariant is one a test *can* discriminate on; a procedural one usually isn't, which is a second reason to prefer them.
- **Strengthens:** [[eval-safety-gap]] — vacuous assertions are the terminal form of proxy-target divergence; the metric survives while the property it stood for is gone.
- **Adjacent:** [[containment-verification]] and [[verified-code-generation]] — both locate guarantees in something stronger than a passing test. This brief is the argument for *why* that's necessary at the bottom of the stack: an unproven test is not evidence.
- **New page worth writing:** [[test-discrimination]] — the nine-shape taxonomy plus the one-mutant positive control, as a standing checklist Ultron cites when it audits a suite rather than an app. This is currently the largest hole in the wiki: `index.md` has **no page on testing, false greens, mutation testing, or regression-test quality at all**, despite the security ledger recording six instances.
- **New page worth writing:** [[mutation-testing]] — the formal layer (mutant-kill criterion, mutation score and its two denominators, checked coverage, the coverage-vs-assertions result). Feeds the above.

## Where we're uncertain

- **Zhang & Mesbah's exact correlation coefficients** are not quoted here — the PDF would not parse through the fetch tool and the ACM DL page returned 403. The *qualitative* finding (assertion count and assertion coverage correlate strongly with mutation-measured effectiveness) is confirmed across the abstract and two independent restatements; the specific ρ values are **unverified** and should not be cited as numbers.
- **NIST SP 800-218 (SSDF) PW.7/PW.8 verbatim text** — the CSRC page confirms v1.1 is current (page last updated 2026-04-13) but does not carry task-level wording, and the PDF would not parse. `(unverified)` — do not quote PW.8 wording from memory.
- **pytest's all-skipped→0 behavior** is verified empirically on the box, but the version wasn't pinned in the test. The behavior is stable across the documented exit-code table [7] and I would be surprised by a regression, but if this becomes load-bearing in a CI config, pin the version in the assertion.
- **Line numbers in `smoke.mjs` / `smoke-flows.mjs` are from the working tree at commit `1d3e749`** and will drift. The named check strings won't.
- **Stryker/PIT are not applicable to Kenneth's HTTP smoke suites** as written — they mutate a unit under a unit-test runner. Introducing them would mean introducing a unit test layer first. That is a real decision, not a free add-on; I've deliberately not recommended it.
- I have **not read alt-ego's `smoke-auth.mjs` directly** — the repo isn't at a path I could locate from Downloads. All alt-ego line references are from the 2026-08-17 Ultron brief, single-sourced. Re-derive before editing, per `[les-00004]`.

## If Kenneth wants to push further

1. **Instrument the discrimination claim.** Write `scripts/negative-control.mjs` that takes a git ref of the *unfixed* code, checks it out into a scratch worktree, rebuilds, runs the suite, and asserts the suite goes red naming the expected check. Then every security regression test in auctus-portal has a machine-checkable proof that it discriminates, re-runnable forever instead of a one-time paragraph in the ledger. This is the highest-leverage follow-up by a distance — it converts a discipline into a gate.
2. **Measure assertion strength on the auth core.** Add a thin unit layer over `lib/auth.ts` (`verify`, `readAdmin`, `mintViewToken`) and run Stryker against just that file. It's the highest-value, most-mutable, most-testable surface in the repo, and it would give Kenneth a real mutation score on the code that decides who is who — plus a calibrated sense of what "70% mutation score" feels like versus "20/20 smoke green."

## Sources

Accessed 2026-08-25. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / peer-reviewed paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Beer, Ben-David, Eisner, Rodeh — "Efficient Detection of Vacuity in Temporal Model Checking."** *Formal Methods in System Design* 18(2):141–163, March 2001. https://www.cs.toronto.edu/~chechik/courses05/csc2108/beer01.pdf — the origin of "vacuous pass" and *antecedent failure*: a formula trivially valid because the implication's precondition is unsatisfiable. The formal name for `400 || 500`. Tier: **primary**.
2. **Jia & Harman — "An Analysis and Survey of the Development of Mutation Testing."** *IEEE TSE* 37(5):649–678, Sept 2011. https://dl.acm.org/doi/10.1109/TSE.2010.62 — canonical survey; traces mutation testing to DeMillo/Lipton/Sayward 1978 and defines the mutant-kill criterion. Tier: **primary**.
3. **Just, Jalali, Inozemtseva, Ernst, Holmes, Fraser — "Are mutants a valid substitute for real faults in software testing?"** *FSE 2014*, pp. 654–665. https://dl.acm.org/doi/10.1145/2635868.2635922 — establishes that mutant detection correlates with real-fault detection; the empirical license for using a mutant as a stand-in for the bug. Tier: **primary**.
4. **Inozemtseva & Holmes — "Coverage Is Not Strongly Correlated with Test Suite Effectiveness."** *ICSE 2014*, ACM Distinguished Paper. https://www.cs.ubc.ca/~rtholmes/papers/icse_2014_inozemtseva.pdf — 5 Java projects ~100K LOC, ≥1000 test methods each; low-to-moderate correlation once suite size is controlled. Tier: **primary**.
5. **Zhang & Mesbah — "Assertions Are Strongly Correlated with Test Suite Effectiveness."** *ESEC/FSE 2015*, pp. 214–224, DOI 10.1145/2786805.2786858. https://people.ece.ubc.ca/amesbah/resources/papers/fse15.pdf — the complement to [4]: assertion count and assertion coverage are what predict effectiveness. Exact coefficients not extracted (PDF unparseable). Tier: **primary**.
6. **PIT (pitest) official site.** https://pitest.org/ — "Traditional test coverage measures only which code is executed by your tests. It does not check that your tests are actually able to detect faults." Tier: **primary**.
7. **pytest — Exit codes reference.** https://docs.pytest.org/en/stable/reference/exit-codes.html — 0 = all collected and passed; 5 = no tests collected; no code for all-skipped. Corroborated empirically: 1 skipped test → EXIT=0. Tier: **primary**.
8. **Jest — CLI options.** https://jestjs.io/docs/cli — `--passWithNoTests`: "Allows the test suite to pass when no files are found," i.e. failure is the default. Tier: **primary**.
9. **pytest — How to mark test functions with attributes.** https://docs.pytest.org/en/stable/how-to/mark.html — `--strict-markers` / `strict_markers`: unknown marks "trigger an error"; without it they only warn. Tier: **primary**.
10. **Stryker Mutator — Mutant states and metrics.** https://stryker-mutator.io/docs/mutation-testing-elements/mutant-states-and-metrics/ — `Killed`/`Survived`/`NoCoverage`/`Timeout`/`CompileError`/`Ignored`; mutation score = `detected / valid * 100`, covered-code variant = `detected / covered * 100`. Tier: **primary**.
11. **TypeScript Handbook — Project References (`tsc --build`).** https://www.typescriptlang.org/docs/handbook/project-references.html — `--force`: "Act as if all projects are out of date"; up-to-dateness is timestamp-sensitive. Note `--force` applies to `--build`, not to a bare `tsc --noEmit`. Tier: **primary**.
12. **Luo, Hariri, Eloussi, Marinov — "An Empirical Analysis of Flaky Tests."** *FSE 2014*, pp. 643–653, DOI 10.1145/2635868.2635920. https://dl.acm.org/doi/10.1145/2635868.2635920 — 201 flaky-fixing commits across 51 projects; async wait / concurrency / order dependency dominate. The flaky-vs-vacuous distinction. Tier: **primary**.
13. **Barr, Harman, McMinn, Shahbaz, Yoo — "The Oracle Problem in Software Testing: A Survey."** *IEEE TSE* 41(5):507–525, May 2015. https://coinse.github.io/publications/pdfs/Barr2015qd.pdf — defines the oracle problem; every false-green shape here is an oracle answering "correct" for the wrong reason. Tier: **primary**.
14. **Schuler & Zeller — "Assessing Oracle Quality with Checked Coverage."** *ICST 2011*. https://www.st.cs.uni-saarland.de/publications/files/schuler-icst-2011.pdf — checked coverage = executed statements that influence an oracle's computation, via dynamic slicing; more sensitive than mutation testing across 7 projects. The formal statement of "the canary must be in the slice you assert on." Tier: **primary**.
15. **Stripe — Receive Stripe events in your webhook endpoint § Verify webhook signatures manually.** https://docs.stripe.com/webhooks#verify-manually — `signed_payload = timestamp + "." + body`; HMAC-SHA256 keyed by the endpoint signing secret; constant-time comparison; 5-minute default library tolerance; "Don't use a tolerance value of 0." Establishes verification is purely local. Tier: **primary**.
16. **Stripe — Resolve webhook signature verification errors.** https://docs.stripe.com/webhooks/signature — `constructEvent(requestBody, signature, endpointSecret)`; Dashboard and CLI secrets both `whsec_`-prefixed but distinct; Next.js App Router raw-body guidance. Tier: **primary**.
17. **NIST — Secure Software Development Framework (SP 800-218 v1.1).** https://csrc.nist.gov/projects/ssdf — confirms v1.1 current as of the 2026-04-13 page update. PW.7/PW.8 task wording not extracted; treat as unverified. Tier: **primary**.
18. **Kenneth's security ledger.** `C:\Users\lionelke\Downloads\JARVIS\areas\learning\security-ledger.md` lines 183, 249, 260, 261, 271, 278, 283 — the seven real instances this brief is built on. Tier: **primary** (own artifact).
19. **auctus-portal working tree @ `1d3e749`.** `C:\Users\lionelke\Downloads\auctus-portal\scripts\smoke.mjs` (:41-45, :55, :71, :428, :443, :465, :502-518, :585-586), `scripts\smoke-flows.mjs` (:43, :499-513, :874, :984-985), `package.json`, `tsconfig.json:15`, `tsconfig.tsbuildinfo`. Tier: **primary** (own source).
20. **JARVIS memory — `project_false_green_gate_tsbuildinfo`.** Commit `f4c5f0e` claimed "Gate verified → EXIT:0" while shipping TS2304/TS2352; fixed in `5dde893`. Tier: **primary** (own artifact).
21. **Ultron brief — `JARVIS/wiki/raw/agents/ultron/2026-08-17-alt-ego-neon-auth.md`.** Source for the alt-ego `smoke-auth.mjs` findings, referenced via the ledger; the file itself was not read this pass. Tier: **primary** (own artifact, second-hand).

Save to: JARVIS/wiki/raw/agents/vision/2026-08-25-regression-tests-that-can-fail.md — ready to /ingest after save.
