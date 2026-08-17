---
agent: vision
query: Version-range resolution vs lockfile vs node_modules drift — caret→EOL silent resolution, what `npm ci` actually guarantees, and how to audit "what's pinned" against "what actually runs"
date: 2026-08-09
mode: concept
domain: devsecops
top_finding: There are FOUR states of a dependency, not two — the declared range, `package-lock.json`, the hidden lockfile `node_modules/.package-lock.json`, and the bytes on disk — and `npm ci` only binds states 1→2→3. It guarantees *reproduction*, never *currency*, never *correctness against your source*, and it silently tolerates platform-pruned optionalDependencies. The only test that closes the loop is a hash diff of installed bytes against the registry tarball (npm) or against the wheel's `RECORD` sha256 (pip) — which Kenneth has already done exactly once, on graphifyy 0.9.4.
applies_to: [jarvis, alt-ego, auctus, general]
connects_to: [2026-07-15-dependency-supply-chain-lockfile-scanners, 2026-06-24-mcp-npx-supply-chain-integrity, 2026-06-27-npm-electron-install-time-supply-chain, 2026-06-26-repo-provenance-vs-typosquat-identity, 2026-07-08-jarvis-web-cockpit, 2026-07-01-graphifyy-supply-chain, jarvis, alt-ego, auctus-systems-and-ops]
---

# Version-Range Resolution vs Lockfile vs node_modules Drift

`VERIFY:` (1) The 2026-07-08 P1 on `jarvis-ui` is **no longer reproducible on disk** — `next` is declared `^15.5.0` and resolves to 15.5.22 in both lockfile and `node_modules`. If the ledger still says OPEN/deploy-gating, the ledger is stale, not the tree. (2) `overrides` in `jarvis-ui/package.json` are honored *only* because they sit in the workspace **root** — npm docs state overrides in workspaces are ignored. Both drove a deploy decision; both were checked against the working tree on 2026-08-09.

## Mode
**concept** — Kenneth has hit this class five separate times (jarvis-ui caret-EOL, three `audit fix --force` blowups, `npx -y` transitive drift) and the prior litreview ([[2026-07-15-dependency-supply-chain-lockfile-scanners]]) mapped the landscape. What's missing is the *mechanical model* and a **reusable procedure**. This brief deliberately does not re-derive lifecycle scripts, typosquat, or dependency confusion — those are owned by three prior briefs.

## Answer
The mental model most people carry — "`package.json` declares, the lockfile pins, `node_modules` matches" — has three errors. First, **`^` and `~` are resolution rules, not maintenance policy**: `^9.3.3` desugars to `>=9.3.3 <10.0.0-0` [3], so a caret can *never* cross a major and will happily hold you on an EOL line forever while looking like "stay current." Second, **`npm ci` guarantees reproduction, not correctness** — it will faithfully, deterministically, byte-verifiably install Next 9 into a repo whose source is App Router + `"use server"`, and exit 0 [1]. `npm ci` is a *consistency* check between `package.json` and the lock; it has no opinion on whether the pinned thing can compile your code, or whether it's supported. Third, there are **four states, not three**: npm maintains a *hidden lockfile* at `node_modules/.package-lock.json` (always lockfileVersion 3) as a resolution cache, and it is valid only while folder timestamps suggest nothing external touched the tree [2] — meaning a hand-edited `node_modules`, a partial install, or a crashed install can leave state 3 and state 4 disagreeing with no error anywhere.

The load-bearing consequence: **`npm ci` exit 0 is not evidence that what runs is what you reviewed.** The only thing that produces that evidence is a hash comparison of the installed bytes against an independently-fetched artifact. Kenneth has done this correctly exactly once — the graphifyy 0.9.4 `--no-cache-dir` byte-identical recursive diff — and that procedure, not `npm ci`, is the thing worth generalizing.

## How it works

### 1. The four states of a dependency

| # | State | Where | What it binds | Who writes it |
|---|---|---|---|---|
| 1 | **Declared range** | `package.json` `dependencies` | a *set* of acceptable versions | you |
| 2 | **Resolved tree** | `package-lock.json` | exact version + `resolved` URL + `integrity` sha512 per package [2] | `npm install`, `npm update`, `npm audit fix` |
| 3 | **Resolution cache** | `node_modules/.package-lock.json` (hidden, always lfv3) | what npm *believes* is installed [2] | any install |
| 4 | **Bytes on disk** | `node_modules/<pkg>/**` | the code the runtime actually executes | installs, and anything else with write access |

`npm ci` enforces 1↔2 and rewrites 3 and 4 from 2. Nothing in npm routinely re-verifies 4 against 2 after the install completes.

### 2. node-semver desugaring — the exact rules [3]

Caret does not modify the leftmost non-zero element:
- `^1.2.3` → `>=1.2.3 <2.0.0-0`
- `^0.2.3` → `>=0.2.3 <0.3.0-0`  ← on 0.x, caret behaves like tilde
- `^0.0.3` → `>=0.0.3 <0.0.4-0`  ← on 0.0.x, caret is effectively an exact pin

Tilde: `~1.2.3` → `>=1.2.3 <1.3.0-0`. The `-0` upper bounds exist because **prereleases are excluded from range matching** unless a comparator with the same `[major,minor,patch]` tuple itself carries a prerelease tag [3]. So `^15.5.0` will not pick up `16.0.0-canary.1`, which is correct, and also will not pick up `15.6.0-rc.1`, which occasionally surprises people mid-upgrade.

Applied to Kenneth's live `jarvis-ui/apps/web/package.json` (read 2026-08-09), the ranges sort into three risk tiers that look identical in the file:
- `"@ricky0123/vad-web": "^0.0.30"` → `>=0.0.30 <0.0.31-0`. **Effectively exact.** No drift possible.
- `"three": "^0.169.0"`, `"@types/three": "^0.169.0"` → `>=0.169.0 <0.170.0-0`. Patch-only float. Low risk, but the *two must be bumped together* and the caret does not enforce that.
- `"next": "^15.5.0"`, `"react": "^19.0.0"`, `"googleapis": "^171.4.0"` → full minor float inside the major. **This is the security-lifecycle tier.** A caret here is a standing bet that the maintainer never ships a breaking change in a minor, and it is the exact shape that produced the 2026-07-08 incident one major earlier.

The 2026-07-08 failure was not that the caret drifted. It's the opposite: **the caret refused to drift.** `^9.3.3` has a hard ceiling below 10.0.0, so no amount of `npm install`, `npm update`, or Dependabot minor-bumping could ever reach 15. The range was doing precisely what it was specified to do, and what it was specified to do was pin a March-2020 EOL major forever.

### 3. What `npm ci` actually guarantees — quoted, then bounded

From the npm CLI docs [1], verbatim:
- "The project **must** have an existing `package-lock.json` or `npm-shrinkwrap.json`."
- "If dependencies in the package lock do not match those in `package.json`, `npm ci` will exit with an error, instead of updating the package lock."
- "If a `node_modules` is already present, it will be automatically removed before `npm ci` begins its install."
- "It will never write to `package.json` or any of the package-locks: installs are essentially frozen."
- "`npm ci` can only install entire projects at a time."

So the guarantee set is: **(a) a lockfile exists, (b) it is consistent with the declared ranges, (c) state 4 is rebuilt from scratch from state 2, (d) nothing mutates the lock.** Combined with the per-package `integrity` sha512 (a W3C SRI string [2][4]), you get byte-verified reproduction.

Now the boundaries, which matter more than the guarantees:

1. **No currency check.** Nothing in `npm ci` knows or cares that a pinned version is EOL, unsupported, or incapable of compiling your source. Next 9.3.3 + App Router source = `npm ci` exit 0, `next build` fail. The gate that catches this is the *build*, not the installer.
2. **Lifecycle scripts still run** unless you pass `--ignore-scripts`. `npm ci` is not a sandbox. (Covered in [[2026-06-24-mcp-npx-supply-chain-integrity]].)
3. **`optionalDependencies` are platform-pruned, and this is indistinguishable from drift by naive diffing.** Measured on `jarvis-ui` today: the committed lock has 613 `packages` entries; the hidden lockfile has 529. The 84-entry gap is **entirely** `[dev] [opt]` platform binaries — `@esbuild/darwin-arm64`, `@esbuild/linux-*`, `@emnapi/*`, etc. Zero version mismatches, zero extraneous. That is a *clean* tree. Any audit script that flags raw entry-count deltas will cry wolf on every single npm project; it must filter on `optional`/`os`/`cpu` before reporting.
4. **`overrides` are root-only.** Docs, verbatim: "Overrides are only considered in the root `package.json` file for a project. Overrides in installed dependencies (including workspaces) are not considered in dependency tree resolution." [5] `jarvis-ui` pins `postcss: ^8.5.24`, `sharp: ^0.35.3`, `brace-expansion: ^5.0.8` at the **workspace root** — correct placement. If those had been moved into `apps/web/package.json` "where the dependency lives," they'd be silently ignored and the advisory would quietly return. There is no warning for this.
5. **`package-lock.json` is not published and is ignored anywhere but the root project** [2]. A dependency's own lockfile has zero effect on your tree. (`npm-shrinkwrap.json` *is* publishable and takes precedence — the escape hatch if Kenneth ever ships an Auctus CLI to a client and wants the client's install byte-pinned.)

### 4. Why `npm audit fix --force` is a range-rewriter, not a patcher

`npm audit fix` "runs a full-fledged `npm install` under the hood" [6]. Plain, it stays inside your declared ranges. With `--force` the documented behavior is: "Allow `npm audit fix` to install modules **outside your stated dependency range** (including SemVer-major changes)." [6]

Read that as what it is: **`--force` edits `package.json`.** It is an automated range rewriter whose objective function is "make the advisory count go to zero," and it has exactly one input — the GitHub Advisory Database. It has no model of:
- whether your source compiles against the version it picks,
- whether the advisory is reachable from production code,
- whether "downgrade" satisfies the constraint (it does — a lower version outside the vulnerable range clears the advisory just as well as a higher one).

That last point is the mechanism behind the leadsignal incident. Jumping `@supabase/auth-js` to 2.110 while **downgrading Next to 9** is not a bug; it's the solver finding a cheap satisfying assignment in a version space you never told it to respect. PropSignal's `next@16` and wow-cockpit's `next@9` are the same solver, different local minimum. Three incidents, one root cause: *a constraint solver was given the wrong objective and unrestricted write access to the constraints.*

**Triaging a build-tooling advisory (the wow-cockpit `postcss<8.5.10` case).** The question is never "is the advisory real" — it usually is. The question is **is the vulnerable code path reachable in the artifact you ship.** Procedure:

1. `npm audit --omit=dev` — drops devDependencies from the payload [6]. If the finding disappears, it is build-time-only. `postcss`, `esbuild`, `vite`, `vitest`, `eslint-config-next` all vanish here.
2. `npm explain postcss` — prints "the chain of dependencies causing a given package to be installed" [7]. If every chain terminates in a devDependency or a build plugin, it never enters the bundle.
3. Ask what the attacker controls. A `postcss` parser advisory is triggered by *malicious CSS input*. Your CSS is your own source in your own repo. There is no untrusted input, therefore no reachable exploit path — it is a false positive *for this deployment*, and it would be a true positive for a hosted service that compiles user-submitted CSS. **Reachability is a property of the deployment, not the package.**
4. If you still want it gone: use `overrides` in the **root** `package.json` to force the fixed version into the transitive tree without touching your direct declared ranges [5]. That is exactly what `jarvis-ui`'s `"postcss": "^8.5.24"` override does — surgical, no range rewrite, no framework downgrade. **This is the correct tool that `--force` is a bad substitute for.**

Standing rule: **`npm audit fix --force` is banned. `overrides` is the sanctioned instrument.**

### 5. Version pin ≠ pinned tree (the `npx -y` case) — and its current status

The 2026-06-18 finding was that `npx -y @playwright/mcp@0.0.76` pins the top-level name@version but re-resolves the transitive tree against the live registry on every invocation, with no lockfile and no hashes.

**Checked on disk 2026-08-09: this is remediated.** `.mcp.json` now launches every server by absolute path into a pre-installed tree — `node C:/.../mcp-servers/node_modules/@playwright/mcp/cli.js`. `mcp-servers/package.json` declares exact pins with no ranges (`"@playwright/mcp": "0.0.76"`, `"@stripe/mcp": "0.3.3"`, `"@supabase/mcp-server-supabase": "0.8.2"`) against a lockfileVersion-3 lock with 111 entries and sha512 integrity on `@playwright/mcp@0.0.76`. Zero `npx` remaining in `.mcp.json`. The remediation on file was executed. The ledger should be closed.

### 6. The Python side: `RECORD` is the primitive, and Kenneth already used it

pip has no lockfile by default and `>=` gives you *unbounded* forward drift — strictly worse than a caret, which at least has a ceiling. But Python has one thing npm lacks: **every installed distribution ships a `RECORD` file** in its `.dist-info`, a CSV of `path, hash, size` for every installed file, where the hash is `<algorithm>=<urlsafe-base64-nopad digest>` from `hashlib.algorithms_guaranteed` [8]. `RECORD` "enables tools to verify package integrity by comparing recorded hashes against actual file contents" [8].

That is the spec-level name for what the graphifyy 0.9.4 verification did by hand: fetch the artifact fresh with `--no-cache-dir`, hash it, and recursively diff against installed `site-packages` for byte-identity. The conclusion that verification licenses — *the source I reviewed is the source that runs* — is the strongest statement available in either ecosystem, and it is the only one that covers state 4.

Companions: `direct_url.json` records when a package came from a URL/VCS rather than the index, and `INSTALLER` names the installing tool [8]. Both are provenance signals for "how did this get here."

### 7. What the standards actually say (and one common misreading)

- **SLSA v1.1 does not cover dependency pinning.** The build track is about provenance authenticity and build isolation; for resolved dependencies the spec says only that "completeness of resolved dependencies is best effort" at L2 and L3 [9]. Treating a SLSA badge as a pinning guarantee is a category error. (This is the same boundary [[2026-06-26-repo-provenance-vs-typosquat-identity]] found on naming confusion — SLSA answers "built from the claimed source," not "you chose the right dependency at the right version.")
- **NIST SSDF SP 800-218 is where the pinning guidance lives.** PW.4.1 examples direct you to "establish one or more software repositories to host sanctioned and vetted open-source components," "maintain a list of organization-approved commercial software components **and component versions along with their provenance data**," and "implement processes to update deployed software components to newer versions" [10]. PS.3.1: "securely archive the necessary files and supporting data (e.g., integrity verification information, provenance data) to be retained for each software release." PS.3.2: "collect, safeguard, maintain, and share provenance data for all components of each software release (e.g., in an SBOM)... **update the provenance data every time any of the software's components are updated**" [10]. Approved-version list + integrity data + a refresh cadence — the standard names all three legs. Exact pins alone satisfy one of three.
- **`npm audit signatures`** is the one npm command that reaches for provenance rather than advisories: it "will also verify the provenance attestations of downloaded packages," with `--include-attestations` emitting DSSE envelopes and transparency-log entries [6]. Free, fast, and nobody runs it.

## How this applies to Kenneth's stack

### The reusable procedure — "audit what actually runs"

Four questions, in order. Each one closes a state boundary from §1. Stop at the depth the surface deserves.

**Q1 — Do the declared ranges permit anything I don't want? (state 1)**
```
node -e "const p=require('./package.json');for(const [k,v] of Object.entries({...p.dependencies,...p.devDependencies})) if(/^[\^~]/.test(v)) console.log(k,v)"
```
Then hand-classify: framework/runtime/auth deps (`next`, `react`, `@supabase/*`) must be **exact**. Leaf utilities can keep the caret. Remember the 0.x rule — `^0.0.30` is already exact, `^0.169.0` is patch-only. Don't waste effort pinning what semver already pinned.

**Q2 — Does the lockfile agree with the ranges, and is every entry integrity-bearing? (1↔2)**
```
npm ci --dry-run          # exits non-zero on lock/package.json divergence
npm ls --package-lock-only --all
```
`--package-lock-only` makes `npm ls` report "the tree described by the `package-lock.json`, rather than the contents of `node_modules`" [7] — that is the state-2 view. Then assert every `packages` entry with a `resolved` has an `integrity` and that `resolved` points at `registry.npmjs.org`.

**Q3 — Does `node_modules` agree with the lockfile? (2↔3↔4)**
```
npm ls --all              # default reads the installed tree; prints extraneous / missing / invalid [7]
```
Plus the direct hidden-lockfile diff, which is the one that catches partial and crashed installs. This is the script I ran on `jarvis-ui`:
```js
const L=require('./package-lock.json').packages, H=require('./node_modules/.package-lock.json').packages;
// report: in-lock-not-installed (EXCLUDING .optional), version mismatch, installed-not-in-lock
```
**Filter `optional` before reporting** or you get 84 false positives on a clean tree. Non-zero mismatch or extraneous is the real signal.

**Q4 — Are the installed bytes the bytes I reviewed? (state 4, ground truth)**
- npm: `npm pack <name>@<exact-version>` from the registry, `sha512` it, compare against the lock's `integrity`; or diff the extracted tarball against `node_modules/<name>`.
- pip: `pip download --no-cache-dir --no-deps <pkg>==<ver>`, sha256 it, and recursively diff against `site-packages` — the graphifyy procedure — or verify installed files against their `.dist-info/RECORD` hashes [8].
- Provenance layer: `npm audit signatures --include-attestations` [6].

Q4 is expensive. Run it for anything that gets an Ultron audit, anything shipping to a client, and anything holding a credential.

### The three surfaces

**JARVIS.** All three originating findings are remediated on disk and the ledger is behind. Verified 2026-08-09: `jarvis-ui` next 15.5.22 (lock + `node_modules`, matched), `web/` exact-pinned `15.5.20`, `jarvis-ui-legacy` 15.5.18, `.mcp.json` fully de-`npx`'d against a pinned 111-entry lock. Two things remain:
1. **The caret survived the fix in two of three.** `jarvis-ui` and `jarvis-ui-legacy` are `^15.5.0`; only `web/` is exact. The 2026-07-08 remediation said *pin exact 15.5.x* — the major moved, the range discipline didn't. Since Next 15 is Maintenance-LTS to ~Oct 2026, this is a dated pin with a known expiry, not a live incident. Convert to exact and put the EOL date somewhere a human reads.
2. **Three Next patch levels across three trees** (.18/.20/.22). Not a vulnerability; a fleet-consistency and reproducibility smell. If `jarvis-ui-legacy` and `web/` are dead, delete them — a stale `package.json` with a stale lock is a future `audit fix --force` blast radius, and it inflates the surface Ultron has to audit.
3. **Python is the real gap.** `jarvis-voice/requirements.txt` has 12 `>=` constraints, `jarvis-tts` has 2, and **neither has a single hash**. `>=` is worse than a caret: no ceiling at all. `numpy>=1.26` will happily install numpy 3.0 the day it exists, into the process that holds ElevenLabs and STT credentials. This is the least-defended surface in the repo and the cheapest to fix: `pip-compile --generate-hashes` → `pip install --require-hashes`.

**Alt. Ego (Next.js + Supabase).** This is the surface where Q1–Q4 must be a pre-beta gate, because the build environment holds the Supabase service-role key ([[2026-07-02-supabase-service-role-vs-rls-client-split]], [[2026-06-01-secrets-hygiene-end-to-end]]). Concretely: exact-pin `next`/`react`/`react-dom`/`@supabase/*`; commit the lock; let Vercel deploy with `npm ci` (it does automatically when a lock is present); handle every advisory with a **root** `overrides` entry, never `--force`; and record the Next EOL date next to the pin so "pinned" doesn't quietly become "abandoned" the way `^9.3.3` did.

**Auctus deliverables.** Two asymmetries against Kenneth on client work. (1) The Python deliverables are the weak leg — a bare `requirements.txt` gives a client zero byte-integrity. Ship `pip-compile --generate-hashes` output and instruct `--require-hashes`; that is a demonstrable, sellable security property, and it maps to SSDF PS.3.1/PS.3.2 [10] if a client ever asks for a framework citation. (2) If any deliverable ships as an installable Node package, `package-lock.json` **will be ignored on the client's machine** [2] — you need `npm-shrinkwrap.json` to make the pin travel.

**Rev Engine is the reference implementation.** `openai@5.12.2` and `@neondatabase/serverless@1.0.2`, exact, official registry tarballs, sha512 integrity, no ranges, no lookalikes. `mcp-servers/package.json` now matches that pattern. Those two are the diff baseline: **any new repo that doesn't look like them is a regression from a standard Kenneth already meets.**

## How this connects to the wiki
- **Strengthens** `[[2026-07-15-dependency-supply-chain-lockfile-scanners]]` — that brief established "bytes ≠ currency" across two ecosystems. This one supplies the state machine underneath it (four states, not two — the hidden lockfile is new), the exact `npm ci` guarantee boundary, and the executable Q1–Q4 procedure it gestured at.
- **Strengthens** `[[2026-06-24-mcp-npx-supply-chain-integrity]]` — and **closes it**: `.mcp.json` is verified fully de-`npx`'d against a pinned lock as of 2026-08-09. That brief's prescribed remediation is done.
- **Strengthens** `[[2026-06-27-npm-electron-install-time-supply-chain]]` — `npm ci` rebuilds state 4 from scratch and still runs lifecycle scripts; that's the adjacent surface, unchanged.
- **Refines** `[[2026-06-26-repo-provenance-vs-typosquat-identity]]` — adds the hard boundary that **SLSA v1.1 treats resolved dependencies as best-effort and does not cover pinning** [9]. Pinning guidance is SSDF's job, not SLSA's. Worth correcting anywhere the two are conflated.
- **Updates** `[[2026-07-08-jarvis-web-cockpit]]` (Ultron) — the P1 is not reproducible on the working tree; the ledger entry needs closing or re-scoping to "caret remains, exact-pin outstanding."
- **Updates** `[[2026-07-01-graphifyy-supply-chain]]` (Ultron) — names the spec primitive behind that verification: `RECORD` sha256 per PyPA's recording-installed-packages spec [8]. It was the right procedure and now it has a citation.
- **New page worth writing:** `[[dependency-state-machine]]` (concept) — the four-state table, what each tool binds, and the Q1–Q4 audit ladder. The natural parent for `[[dependency-currency-vs-integrity]]` proposed on 2026-07-15.
- **New page worth writing:** `[[npm-overrides-vs-audit-fix]]` (concept) — overrides as the sanctioned surgical instrument, `--force` as a banned range-rewriter, with the leadsignal / PropSignal / wow-cockpit trio as the three case studies.

## Where we're uncertain
- **Environment-specific.** All npm behavior verified against **npm 11.8.0 / Node v24.13.1** (this box, 2026-08-09) and the npm CLI v11 docs. Lockfile behavior differs materially at npm 5/6 (lockfileVersion 1). A client machine on an older npm is a different set of guarantees.
- **The 84-entry gap on `jarvis-ui`** was classified as platform-optional by reading the `dev`/`optional` flags in the lock. I did not enumerate all 84 by `os`/`cpu` field. Zero version mismatches and zero extraneous is the stronger, unambiguous signal.
- **`--omit=dev` and the lock.** The docs note omitted deps "are still resolved and added to the `package-lock.json`" but not installed [6]. So `--omit=dev` filters the *audit payload*, not the lockfile — the dev entries remain in the committed lock and any scanner reading the lock directly (not via `npm audit`) will still see them. Verify this against whatever scanner CI ends up using.
- **`npm audit signatures` coverage** depends on the publisher having used `--provenance`. I did not measure what fraction of Kenneth's actual trees carry attestations — likely low, since provenance publishing is still opt-in and uneven.
- **SSDF quotes** were extracted from the SP 800-218 PDF's text streams and are lightly reflowed (ligature/encoding artifacts). Wording is faithful; if a quote ever goes into a client-facing document, re-read it from the official PDF.
- **`npm ci --dry-run` as a divergence check** is inference from the documented error-on-mismatch behavior [1], not a separately documented use. It's cheap to confirm empirically; do that before wiring it into a gate.

## If Kenneth wants to push further
1. **Write `audit-deps.mjs` and make it a `/predeploy` gate.** Q1–Q4 automated: caret-on-runtime-dep detector with the 0.x rule, lock↔hidden-lock diff with optional filtering, integrity+registry-host assertion on every lock entry, and `npm audit --omit=dev` with a no-`--force` guard. Add the pip half (`RECORD` verify + `--require-hashes` presence). This is a couple hundred lines and it converts five one-off incidents into a standing check — same shape as the `production-stack-checklist` gate.
2. **Dossier on `npm-shrinkwrap.json` + `npm audit signatures` for Auctus deliverables.** Shrinkwrap is the only mechanism that makes a pin survive into a client's install, and signature/attestation verification is the provenance layer above integrity. Together they're a concrete, demonstrable security property to put in a deliverable spec — and the pip mirror (`--require-hashes`) makes it a matched pair across both ecosystems.

## Sources

Accessed 2026-08-09. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **npm CLI v11 Docs — `npm ci`.** https://docs.npmjs.com/cli/v11/commands/npm-ci — lockfile required; errors instead of updating on package.json/lock divergence; removes `node_modules` first; "installs are essentially frozen"; whole-project only. Tier: primary.
2. **npm CLI v11 Docs — `package-lock.json`.** https://docs.npmjs.com/cli/v11/configuring-npm/package-lock-json — lockfileVersion 1/2/3 semantics; `resolved`/`integrity`/`version`/`dev`/`optional`/`link` fields; the hidden lockfile at `node_modules/.package-lock.json` (always v3, timestamp-validity-bound); lock not published and ignored outside the root project; shrinkwrap precedence. Tier: primary.
3. **npm/node-semver — range grammar.** https://github.com/npm/node-semver — caret/tilde/x-range desugaring incl. the `^0.2.3`→`>=0.2.3 <0.3.0-0` and `^0.0.3`→`>=0.0.3 <0.0.4-0` special cases; prerelease exclusion rule and the `-0` upper bounds. Tier: primary (reference implementation + spec).
4. **W3C — Subresource Integrity.** https://www.w3.org/TR/SRI/ — the `sha512-<base64>` integrity-metadata format the lockfile reuses. Tier: primary.
5. **npm CLI v11 Docs — `package.json` (`overrides`).** https://docs.npmjs.com/cli/v11/configuring-npm/package-json — replace a package in the tree; cannot override a direct dependency unless specs match exactly; `$` reference syntax; "Overrides are only considered in the root `package.json`... Overrides in installed dependencies (including workspaces) are not considered." Tier: primary.
6. **npm CLI v11 Docs — `npm audit`.** https://docs.npmjs.com/cli/v11/commands/npm-audit — `audit fix` runs a full `npm install` underneath; `--force` "allow[s] `npm audit fix` to install modules outside your stated dependency range (including SemVer-major changes)"; `--audit-level`; `--omit=dev` filters the payload but omitted deps still land in the lock; `audit signatures` verifies provenance attestations (`--include-attestations` → DSSE + transparency log). Tier: primary.
7. **npm CLI v11 Docs — `npm ls` and `npm explain`.** https://docs.npmjs.com/cli/v11/commands/npm-ls · https://docs.npmjs.com/cli/v11/commands/npm-explain — `ls` prints extraneous/missing/invalid from the installed tree, `--package-lock-only` switches to the lock's tree, `--all` for the full graph; `explain` "print[s] the chain of dependencies causing a given package to be installed." Tier: primary.
8. **PyPA — Recording Installed Projects (`RECORD`, `INSTALLER`, `direct_url.json`).** https://packaging.python.org/en/latest/specifications/recording-installed-packages/ — CSV of path/hash/size; hash is `<hashlib algorithm>=<urlsafe-base64-nopad digest>`; enables verifying installed files against distribution contents; hash/size may be empty for `.pyc` and RECORD itself. Tier: primary.
9. **SLSA v1.1 — Requirements.** https://slsa.dev/spec/v1.1/requirements — build-track focus on provenance authenticity and build isolation; "Completeness of resolved dependencies is best effort" at L2/L3; dependency pinning is not a build-track requirement. Tier: primary.
10. **NIST SP 800-218 — Secure Software Development Framework v1.1.** https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf — PW.4.1 (vetted component repositories; approved component *and version* list with provenance data; update processes; integrity/provenance verification of acquired components); PS.3.1 (archive integrity-verification and provenance data per release); PS.3.2 (collect/safeguard/share provenance for all components, e.g. SBOM; update it whenever a component changes). Tier: primary. *(Quotes reflowed from PDF text-stream extraction — re-read from source before client-facing use.)*
11. **First-party working-tree measurements, 2026-08-09.** `C:\Users\lionelke\Downloads\JARVIS\jarvis-ui\{package.json, apps/web/package.json, package-lock.json, node_modules/.package-lock.json}`, `web/package.json`, `jarvis-ui-legacy/package.json`, `.mcp.json`, `mcp-servers/{package.json,package-lock.json}`, `jarvis-voice/requirements.txt`, `jarvis-tts/requirements.txt`; `npm 11.8.0`, `node v24.13.1`. Tier: primary (direct observation).
12. **Prior Vision/Ultron ledger entries.** `[[2026-07-15-dependency-supply-chain-lockfile-scanners]]`, `[[2026-06-24-mcp-npx-supply-chain-integrity]]`, `[[2026-07-08-jarvis-web-cockpit]]`, `[[2026-07-01-graphifyy-supply-chain]]` — the five originating incidents. Tier: primary (first-party).

### Triangulation notes
- **"`npm ci` guarantees reproduction, not correctness"**: converges from npm-ci docs [1] (consistency + frozen install, no currency/build assertion), package-lock docs [2] (integrity binds bytes only), and the 2026-07-08 incident [12] where lock and `node_modules` agreed perfectly on a version that could not compile the source. Three independent lines, one conclusion: installer exit 0 is orthogonal to buildability and to support status.
- **"`--force` is a range rewriter with the wrong objective"**: npm audit docs [6] state explicitly that it installs *outside stated ranges including SemVer-major*, and that fix runs a full install underneath; the three first-party incidents [12] produced two different directions of travel (down to 9, up to 16) from the same command — consistent with a solver satisfying advisory constraints over an unconstrained version space, not with a targeted patch. Docs and observed behavior agree; no contradicting source found.
- **"Four states, not three"**: package-lock docs [2] are the only source that documents the hidden lockfile and its timestamp-bound validity; `npm ls` docs [7] independently confirm the installed tree is a *distinct* view from the lock (hence the existence of `--package-lock-only` and the extraneous/missing/invalid vocabulary). Confirmed empirically on `jarvis-ui` [11] — 613 lock entries vs 529 hidden entries, differing by exactly the platform-optional set. Two docs + one measurement.
- **"SLSA doesn't cover pinning; SSDF does"**: SLSA v1.1 requirements [9] state resolved-dependency completeness is best-effort and impose no pinning requirement; SSDF PW.4.1/PS.3.1/PS.3.2 [10] name approved-version lists, integrity-verification data, and provenance refresh explicitly. The two standards are complementary, not redundant — a claim I tried and failed to refute by searching the SLSA requirements for any dependency-control language.
