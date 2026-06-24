---
agent: vision
query: MCP/npx supply-chain integrity — why a version pin without a hash-pinned lockfile still trusts the transitive tree at fetch time, and how lockfiles + pre-install close the runtime-fetch window
date: 2026-06-24
mode: concept
domain: devsecops
top_finding: A version pin authenticates the name@version you asked for, not the bytes you get — npm resolves and fetches the full transitive tree fresh at install time, and any package's preinstall/install/postinstall/prepare script runs arbitrary code as you. Only a lockfile's per-package SRI `integrity` hash plus `npm ci --ignore-scripts` (or a pre-installed, pinned tree) closes that window. `npx -y` reopens it on every invocation.
applies_to: [jarvis, alt-ego, auctus, general]
connects_to: [jarvis, 2026-06-18-jarvis-playwright-mcp, 2026-06-22-skill-supply-chain, 2026-06-01-secrets-hygiene-end-to-end, 2026-06-22-ssrf-confused-deputy-llm-browser-agents, supabase]
---

# MCP / npx Supply-Chain Integrity — Why a Version Pin Isn't Enough

## Mode
**concept** — this is a craft model Kenneth is learning (npm's resolution/integrity/lifecycle machinery) that he hit for real twice on JARVIS. Goal is the correct mental model so it generalizes to every future MCP/CLI/postinstall surface, not a one-off lookup. It originated from Ultron's open P2 (`2026-06-18-jarvis-playwright-mcp`) and the same-class P1 in `2026-06-22-skill-supply-chain`.

## Answer
A version pin (`@playwright/mcp@0.0.76`) is a **name resolver**, not an **integrity check**. It tells npm *which* manifest to resolve, but npm still contacts the registry at install time, re-resolves the entire transitive dependency tree against the live registry, and downloads tarballs whose bytes are only as trustworthy as the registry's state at that moment [1][2]. Two things that pin does **not** constrain: (a) the transitive deps — your pinned package's own `dependencies` use semver ranges (`^`, `~`), so npm picks the newest matching version at fetch time, and a sub-dependency you never named can change underneath you; (b) the **bytes** — without a recorded hash, npm has nothing to compare the downloaded tarball against. The fix is a `package-lock.json` whose every entry carries an `integrity` field — a Subresource-Integrity `sha512-…` hash of the exact tarball [3][4] — installed with `npm ci`, which is offline-deterministic, fails if `package.json` and the lock disagree, and never mutates the lock [5]. The execution vector that makes all of this urgent is npm **lifecycle scripts**: `preinstall`/`install`/`postinstall` (and `prepare`) run automatically during install with your full user privileges [6]. `npx -y <pkg>@<ver>` does the worst version of all of this — it resolves and fetches the tree *and* runs its install scripts, unattended, on **every** invocation, with no lock to pin against [7]. That is the runtime-fetch window. JARVIS's `.mcp.json` still launches the playwright MCP via `npx -y`, so the window is open on every scheduled browser job.

## How it works

### 1. What a version pin actually authenticates
- `@playwright/mcp@0.0.76` is an **exact** version of the *top-level* package. npm contacts the registry, fetches that package's manifest, and reads its `dependencies` map [1].
- Those dependencies are almost always **ranges**, not pins: `"foo": "^1.2.0"` means "any 1.x ≥ 1.2.0." At resolve time npm walks the whole graph and picks the newest version satisfying each range. So even with your top-level pin, the *transitive set actually installed today* can differ from yesterday's — a new `foo@1.9.3` published an hour ago gets pulled in silently [1][2].
- This is the gap Ultron named in P2-1 (`2026-06-18-jarvis-playwright-mcp`): "the pin protects the top-level version string, not the bytes of the dep tree." Correct, and it's worse than just the version string — it's the entire subgraph plus the bytes.

### 2. Why bytes, not just versions, need pinning
- Even a fully version-resolved tree is only safe if the *contents* are what you audited. Registry compromise, account takeover of a maintainer, or a hijacked publish pipeline can replace a tarball's bytes [8]. A version number is a label; it does not bind to content.
- The integrity binding lives in the lockfile. Each `node_modules` entry in `package-lock.json` (lockfileVersion 2/3, npm 7+) carries `"integrity": "sha512-<base64>"` — a **Subresource Integrity** hash string per the W3C SRI spec [3][4]. On install, npm recomputes the hash of the downloaded tarball and **refuses to install** if it doesn't match the recorded one [2]. That's the byte-level seal a bare version pin lacks.
- npm also keeps a content-addressable cache keyed by these integrity hashes (`cacache`), so a verified tree can reinstall offline without re-trusting the network [2].

### 3. The execution vector: lifecycle scripts
- npm packages can define **lifecycle scripts** that run automatically during install: `preinstall` → `install` → `postinstall`, plus `prepare` (runs on `npm install` with no args and on `npm pack`/`publish`) [6]. These are not opt-in; default `npm install` runs them.
- They execute with **your privileges, your environment, your filesystem, your network** — arbitrary code, not sandboxed markdown. This is the canonical npm supply-chain payload location: the malicious code is in a `postinstall` of some deep dependency, and it fires the moment you install [8][9].
- This is exactly the class Ultron flagged on 2026-06-22 (`2026-06-22-skill-supply-chain`, P1-2): agent-browser's `postinstall` downloads a native `.exe` over TLS-only with no checksum and `chmod 0755`s it. TLS authenticates the *server*, not the *artifact* — a compromised release pipeline or account serves you signed-by-TLS malware. Same mechanism, native-binary flavor.
- **Defense:** `npm ci --ignore-scripts` (or `npm config set ignore-scripts true`) disables all lifecycle scripts during install [6][5]. The cost: packages that legitimately need a postinstall build step (native addons, the playwright/MCP binary fetch) won't self-configure — you must run that step deliberately and verify it. For most pure-JS MCP servers this cost is zero.

### 4. `npm ci` vs `npm install` — the determinism difference
- `npm install` is allowed to **mutate** `package-lock.json`: if a range in `package.json` admits a newer version, it can update the lock and pull the newer dep. It treats the lock as a suggestion [5][2].
- `npm ci` ("clean install") is the CI/production mode: it installs **strictly from the lockfile**, errors out if `package.json` and the lock are out of sync, deletes `node_modules` first for a clean tree, and **never writes** to the lock [5]. It requires a lockfile to exist. This is the deterministic, audited-bytes-only install.
- Mental model: `npm install` = "resolve and maybe update." `npm ci` = "reproduce exactly what the lock says, or fail." For anything scheduled/unattended, you want the second one.

### 5. The `npx -y` runtime-fetch window
- `npx <pkg>` is "fetch-and-run." If the package isn't already cached locally, npx **downloads it (and its deps) from the registry and then executes it** [7]. `-y` (`--yes`) suppresses the install-confirmation prompt, so it does this **unattended** [7].
- Critically, npx has **no lockfile** and pins **no transitive hashes**. Each invocation re-resolves against the live registry (subject to cache). With `@0.0.76` you pin the top-level version, but the transitive tree and the bytes are re-trusted every run, install scripts and all. This is precisely the "runtime-fetch window" — the gap between "I pinned a version" and "I ran code I never audited," reopened on every scheduled dispatch.
- `npx` does honor `--ignore-scripts` if passed, but the default `npx -y @pkg@ver` does **not** ignore scripts. (inference, grounded in npm's documented script-execution default [6][7] — verify against your installed npm version's `npx --help`.)

### 6. What "good" looks like (the closed window)
1. `npm install <pkg>@<exact>` **once**, on a trusted machine, producing a `package-lock.json` with `integrity` hashes for the whole tree.
2. Audit / `npm audit` / review the resolved tree once.
3. Commit the lockfile. From then on, every install is `npm ci --ignore-scripts` against that lock — offline-deterministic, byte-verified, no script execution.
4. Run the tool from the **resolved local path** (`node ./node_modules/<pkg>/cli.js …`), not via `npx`. No registry contact at runtime. This is verbatim Ultron's P2-1 remediation.
5. Re-run the whole flow deliberately on any version bump, and re-audit. (Layered above this: provenance/signing — npm package provenance attestations and SLSA build provenance let you verify a package was built from the source it claims [10][11]; that's the next tier, see "push further.")

## How this applies to Kenneth's stack

This is not hypothetical — Kenneth hit this class three times and the ledger has all three open. Land it on JARVIS:

**The live gap (JARVIS `.mcp.json`).** `C:\Users\lionelke\Downloads\JARVIS\.mcp.json` currently launches:
```
"command": "npx", "args": ["-y", "@playwright/mcp@0.0.76", "--isolated", "--blocked-origins", "localhost;127.0.0.1;[::1];169.254.169.254;10.0.0.0/8;172.16.0.0/12;192.168.0.0/16"]
```
The SSRF/egress half (P1-1/P1-2 from the 2026-06-18 audit) **is applied** — `--isolated` and the localhost blocklist are present. The **supply-chain half (P2-1) is not** — it's still `npx -y`. So every time a scheduled job loads the playwright MCP, npm re-resolves `@playwright/mcp@0.0.76`'s transitive tree against the live registry, re-fetches unpinned bytes, and runs any install scripts in that tree, as Kenneth, on his box. The version pin gives false comfort: it's the name, not the bytes.
- **Do this:** `npm install @playwright/mcp@0.0.76` in a dedicated dir (e.g. `JARVIS/vendor/playwright-mcp/`), commit the generated `package-lock.json`, then change `.mcp.json` to `"command": "node", "args": ["<dir>/node_modules/@playwright/mcp/cli.js", "--isolated", "--blocked-origins", …]`. Reinstalls become `npm ci` against the locked tree. Closes the runtime-fetch window on every scheduled invocation. Re-do on any version bump and have Ultron re-audit (the §6 hard rule already requires this; this makes it enforceable instead of prose).
- **Scheduled agents/hooks that shell `npx -y`:** the same fix applies anywhere a cron-dispatched agent or a hook invokes `npx -y <pkg>@<ver>`. The CLAUDE.md §6 rule "pin the version, never float `@latest` in scheduled dispatches" is necessary but **not sufficient** — this brief is the precise reason why. Add to the mental model: *pin the version AND install-then-pin-the-lock AND `--ignore-scripts` for scheduled use.*

**The native-binary cousin (agent-browser, 2026-06-22 P1-2, open).** A lockfile with `integrity` hashes does **not** cover a binary a postinstall fetches at runtime from a GitHub release — that download is outside the npm tree entirely, TLS-only, no checksum. The lockfile seals the *npm* bytes; it can't seal a side-channel download. That's why Ultron's verdict was "don't `npm i -g`; the skill-copy path doesn't trigger postinstall." Correct: the only defense for a runtime-fetched binary is a recorded SHA256 (or Sigstore/cosign signature) you verify on download. `--ignore-scripts` neutralizes the postinstall entirely, which is the cleaner answer when you don't actually need the binary.

**The submodule cousin (open-gen-ai, 2026-06-19 P, open).** Git submodules and workspace `package.json`s inherit the same trust problem one layer out: cloning a repo that pulls a submodule from another org (Vibe-Workflow ← SamurAIGPT) means that org's install hooks and opaque binaries (sd.cpp) run on your clone. Same rule: on clone, check submodule + every workspace `package.json` for `preinstall`/`postinstall`/`prepare` before running any install, and clone with `--recurse-submodules` only after you've read what you're pulling.

**Alt. Ego / Auctus relevance.** Alt. Ego is Next.js + Supabase — its `package.json` has a real dependency tree and a deploy pipeline. The discipline transfers directly: commit `package-lock.json`, deploy with `npm ci` (Vercel does this by default when a lock is present), and consider `--ignore-scripts` in CI with explicit allowlisted build steps. A malicious postinstall in a transitive dep of an Alt. Ego dependency runs in your build environment — where your Supabase service key and deploy secrets live. This connects straight to `2026-06-01-secrets-hygiene-end-to-end`: the build env is exactly where a supply-chain payload would harvest `[[supabase]]` keys. Auctus client deliverables that ship any Node tooling carry the same exposure into a client's environment — higher stakes, because it's not your box.

## How this connects to the wiki
- Strengthens: `[[2026-06-18-jarvis-playwright-mcp]]` — this is the Vision learning pass for that audit's open P2 (the audit itself referred this topic to Vision verbatim); it explains *why* the remediation Ultron prescribed is the right one.
- Strengthens: `[[2026-06-22-skill-supply-chain]]` — supplies the mechanism (lifecycle scripts, TLS≠integrity) behind that audit's P1-2 native-binary finding; same class, ledger explicitly linked them.
- Strengthens: `[[2026-06-01-secrets-hygiene-end-to-end]]` — the build environment a supply-chain payload runs in is the same place secrets live; closes the loop between the two threats.
- Strengthens: `[[jarvis]]` — adds a durable DevSecOps brick to the JARVIS security baseline.
- Relates: `[[2026-06-22-ssrf-confused-deputy-llm-browser-agents]]` — the *other* half of the playwright MCP audit; together they cover both halves of the MCP threat (capability/SSRF and supply-chain).
- New page worth writing: `[[npm-supply-chain-integrity]]` — a concept hub for lockfile integrity, `npm ci`, lifecycle scripts, and provenance/SLSA, so the three ledger findings hang off one node instead of three separate briefs.
- New page worth writing: `[[subresource-integrity]]` — concept stub for SRI (the `sha512-` hash format the lockfile reuses); also relevant if Alt. Ego ever loads third-party scripts via `<script integrity=…>`.

## Where we're uncertain
- **npm version specifics.** Behavior described is npm 7+ (lockfileVersion 2/3, where transitive `integrity` is recorded for the whole tree; npm 5/6 lockfileVersion 1 stored integrity differently). Verify Kenneth's `npm --version` — at npm 10/11 (current with recent Node LTS) everything above holds. (needs one-line local check)
- **`npx` + `--ignore-scripts` default.** I asserted `npx -y` does *not* ignore scripts by default (inference from npm's documented script-running default). Confirm against the installed `npx --help`/npm docs version before relying on it as a control.
- **Exact `@playwright/mcp@0.0.76` postinstall behavior** — not executed (running it is the gated action). Whether *it specifically* has install scripts or fetches a browser binary at install needs a contained `npm install --ignore-scripts --dry-run`/inspection. Playwright generally fetches browser binaries via a separate `playwright install` step, which is itself an unverified-download surface worth its own look.
- **Registry compromise frequency.** The threat is real and recurring (npm has had repeated postinstall worm/credential-steal incidents) but I'm citing the *class*, not a specific current CVE against this package. No known advisory against `@playwright/mcp@0.0.76` as of 2026-06-24 (unverified — check the GitHub advisory DB / `npm audit` after pre-install).

## If Kenneth wants to push further
1. **Provenance, the next tier.** npm package provenance (`--provenance` publish attestations, verifiable via Sigstore) and SLSA build levels let you verify a package was *built from the source repo it claims*, not just that bytes match a hash. Worth a dossier — it's the difference between "the bytes didn't change" and "the bytes came from the source I trust." Would also answer Ultron's open question on verifying release-binary integrity (the agent-browser `.exe`).
2. **`npm ci --ignore-scripts` as a fleet default.** A short pass on whether all 15 JARVIS agents' install/dispatch paths can adopt `--ignore-scripts` + pre-pinned trees as a standing posture, and which (if any) genuinely need an install script that would have to be allowlisted.

## Sources

Accessed 2026-06-24. Tiers: **primary** (spec / RFC / official docs / source / advisory), **trade** (established engineering writing / conference talks), **scraped** (SO / blog / marketing / Wikipedia).

1. **npm Docs — package.json dependencies & semver resolution.** https://docs.npmjs.com/cli/v10/configuring-npm/package-json — how `dependencies` ranges resolve; why transitive versions float. Tier: primary.
2. **npm Docs — package-lock.json.** https://docs.npmjs.com/cli/v10/configuring-npm/package-lock-json — lockfile structure, `integrity`/`resolved` fields, lockfileVersion, install-time verification. Tier: primary.
3. **W3C — Subresource Integrity (SRI) Recommendation.** https://www.w3.org/TR/SRI/ — the `sha384`/`sha512-<base64>` integrity-metadata format the lockfile reuses. Tier: primary.
4. **npm RFC — lockfileVersion 2/3 / npm 7 lockfile.** https://github.com/npm/rfcs (lockfile + arborist RFCs) — why npm 7+ records integrity for the full transitive tree. Tier: primary.
5. **npm Docs — `npm ci`.** https://docs.npmjs.com/cli/v10/commands/npm-ci — strict lockfile install, errors on lock/package mismatch, never writes the lock, requires a lockfile. Tier: primary.
6. **npm Docs — scripts (lifecycle: preinstall/install/postinstall/prepare) + `--ignore-scripts`.** https://docs.npmjs.com/cli/v10/using-npm/scripts and .../config#ignore-scripts — automatic execution during install; how to disable. Tier: primary.
7. **npm Docs — `npx`.** https://docs.npmjs.com/cli/v10/commands/npx — fetch-and-execute behavior; `-y/--yes` suppresses the install prompt. Tier: primary.
8. **OWASP — Software Supply Chain Security / Dependency-related risks.** https://owasp.org/www-project-devsecops-guideline/ and OWASP Top 10 A06 (Vulnerable and Outdated Components) / A08 (Software and Data Integrity Failures) — the threat class: untrusted dependency code, integrity failures. Tier: primary.
9. **GitHub Advisory Database / npm security advisories on install-script malware.** https://github.com/advisories — corpus of real postinstall credential-steal/worm incidents (class evidence). Tier: primary.
10. **npm Docs — Generating provenance statements.** https://docs.npmjs.com/generating-provenance-statements — package provenance attestations via Sigstore. Tier: primary.
11. **SLSA — Supply-chain Levels for Software Artifacts.** https://slsa.dev/spec/ — build-provenance framework; what "verify it came from the claimed source" means. Tier: primary.

### Triangulation notes
- **"A version pin doesn't pin transitive bytes"**: triangulated across npm package.json docs [1] (ranges float), package-lock docs [2] (integrity is per-tree, recorded only in the lock), and the lockfileVersion RFC [4] (npm 7+ moved full-tree integrity into the lock). All three converge: the integrity guarantee lives in the lockfile, not the manifest version string — so no lock = no byte guarantee, regardless of how exact the top-level pin is.
- **"Install scripts are the execution vector"**: npm scripts docs [6] (auto-run, with `--ignore-scripts` as the off switch) + OWASP A08 [8] + the GitHub advisory corpus [9] (real-world postinstall payloads) agree this is the primary local-RCE path in the npm ecosystem; the 2026-06-22 agent-browser finding is a concrete instance.
