---
agent: vision
query: npm/Electron install-time supply-chain attack surface — install hooks (pre/post/prepare), git-submodule trust inheritance, lockfile pinning (npm ci vs npm install)
date: 2026-06-27
mode: concept
domain: devsecops
top_finding: Install-time is the npm ecosystem's primary local-RCE surface. Three trust delegations chain — lifecycle scripts run arbitrary code as you during `npm install`; submodules silently inherit a third org's supply chain on `--recurse-submodules`; and only a committed lockfile's per-package SHA-512 `integrity` (installed via `npm ci --ignore-scripts`) pins the bytes a version pin leaves floating. JARVIS has all three open in its live `.mcp.json`/npx paths, not just the evaluated third-party repo.
applies_to: [jarvis, alt-ego, auctus, general]
connects_to: [2026-06-24-mcp-npx-supply-chain-integrity, 2026-06-26-repo-provenance-vs-typosquat-identity, 2026-06-22-skill-supply-chain, 2026-06-18-jarvis-playwright-mcp, 2026-06-01-secrets-hygiene-end-to-end, jarvis]
---

# npm / Electron Install-Time Supply-Chain Attack Surface

## Mode
**concept** — this is the second of the two topics Ultron's 2026-06-19 open-gen-ai audit referred to Vision verbatim ("npm/Electron supply-chain attack surface at install time — install hooks, git-submodule trust inheritance, lockfile pinning"). The first (`2026-06-26-repo-provenance-vs-typosquat-identity`) covered *which repo* to trust; this one covers *what runs the moment you install it*. Concept mode because Kenneth needs the durable mental model — install-time is a distinct, often-skipped phase of the threat surface, and he hit all three sub-mechanisms for real (ledger: 2026-06-18, -06-19, -06-22).

## Answer
Most developers picture "running malicious code" as something that happens when they *run the app*. In the npm ecosystem the dangerous moment is earlier: **`npm install` itself executes arbitrary code.** Three distinct trust delegations all fire before you've run a single line of your own program:

1. **Lifecycle scripts.** Any package in the resolved tree can define `preinstall` / `install` / `postinstall` / `prepare`, which npm runs automatically with your full user privileges during install [1][6]. This is the delivery vector for nearly every real npm supply-chain attack (ua-parser-js Oct 2021 shipped a postinstall that fetched a cryptominer + password-stealer [9]).
2. **Submodule trust inheritance.** `git clone --recurse-submodules` checks out code from *whatever URL the parent repo points its `.gitmodules` at* — possibly a different org you never vetted (Vibe-Workflow → SamurAIGPT). The pinned commit SHA stops the *version* from floating, but it doesn't stop that org's `package.json` install hooks from running when you build [4].
3. **Lockfile pinning.** A version pin (`@playwright/mcp@0.0.76`) authenticates the *name*, not the *bytes*. Only a committed `package-lock.json` carries the per-package SHA-512 `integrity` hash that seals the exact tarball [2][3], and only `npm ci` installs strictly from it (failing on drift, never mutating it) [5]. `npm install` treats the lock as advisory; `npx -y` has no lock at all and re-resolves + re-runs scripts on every invocation [7].

The single defense that neutralizes the execution vector across all three: **`npm ci --ignore-scripts` against a committed lockfile, plus reading every `package.json` (root + workspaces + submodules) for install hooks before the first install.** `--ignore-scripts` is the off switch for lifecycle scripts [6][8]; the lockfile is the byte seal; reading-before-running is the only thing that catches the submodule/opaque-binary cases that no flag covers.

## How it works

### 1. Lifecycle scripts — the execution vector
- npm runs a fixed sequence of scripts automatically during install, **without opt-in**: `preinstall` (before deps install) → `install` → `postinstall` (after deps land), plus `prepare` (runs on a no-args `npm install`, and — critically — when installing a **git dependency**, where npm installs that package's devDependencies and runs `prepare` before packing it) [1]. `prepublish` also runs during `npm install`/`npm ci` [1].
- These run as **your user**: your filesystem, env vars, SSH keys, cloud creds, network. Not sandboxed. The malicious payload in a supply-chain attack almost always lives in a `postinstall` of some deep, unaudited dependency — it fires the instant you install, before you ever execute your own code [6][9].
- **Real incidents anchor the class:**
  - **ua-parser-js (Oct 2021)** — a hijacked-maintainer publish pushed malicious versions whose **install script** downloaded and ran a cryptominer and a credential/password-stealer on install. ~7M weekly downloads at the time; the canonical postinstall-hook compromise [9]. (Version specifics not re-verified here — CISA page 403'd; cited at class level.)
  - **event-stream (2018)** — a new maintainer added a malicious transitive dep (`flatmap-stream`) targeting Copay Bitcoin wallets; the payload activated in the victim's **build pipeline**, draining ~8M downloads' worth of reach before npm seized the package Nov 2018 [10]. This one is the canonical *transitive-trust* compromise — it shows even a clean top-level package is only as safe as the deepest dep in its tree.
- **Defense:** `ignore-scripts=true` (in `.npmrc` or `--ignore-scripts`) makes npm skip all lifecycle scripts during install [6][8]. Documented gap: it stops lifecycle scripts but does **not** neutralize a malicious `bin` entry that fires when you later invoke the command [8], and it does not stop the package from installing [8]. So `--ignore-scripts` closes the install-time window; it does not make an untrusted package safe to *run*.

### 2. Submodule trust inheritance
- A submodule is pinned two ways in the parent repo: the **`.gitmodules`** URL mapping and a recorded **gitlink** (mode `160000`, the "Subproject commit" SHA) [4]. `git clone --recurse-submodules` checks out *exactly that pinned SHA* — so cloning does **not** float to latest, and cloning alone does **not** execute code [4].
- The trust problem is one layer out: the pinned URL can point at **a different org** (Vibe-Workflow's `.gitmodules` → `SamurAIGPT/...`). Trusting `Anil-matcha` does not transitively mean trusting `SamurAIGPT` — you inherit that org's supply chain, and the moment you `npm run build`/`setup`, that org's `package.json` install hooks run on your box [4]. The SHA pin is good (it stops version drift); it does nothing about the *code at that SHA* being from an org you never vetted.
- `git submodule update --remote` is the dangerous escalation — it floats submodules to the branch tip, abandoning the parent's pinned SHA [4]. And a parent-repo commit can *change* a submodule's URL in `.gitmodules`, redirecting a future update to an attacker's remote [4].
- **Defense:** clone `--no-recurse-submodules` first, read `.gitmodules`, vet each target org as a fresh identity check (Gate 0 from the provenance brief), grep each submodule's `package.json` for install hooks, *then* `git submodule update --init` deliberately. Never `--remote`.

### 3. Lockfile pinning — `npm ci` vs `npm install`
- **Version pin ≠ byte pin.** `@pkg@1.2.3` resolves the top-level manifest, but that package's own deps are usually semver *ranges* (`^`, `~`), so npm picks the newest matching version at fetch time — a transitive dep can change underneath a fully-pinned top level [referenced in 2026-06-24 brief]. And nothing checks the *bytes* without a recorded hash.
- **The integrity seal lives in the lockfile.** Each entry in `package-lock.json` (lockfileVersion 2/3, npm 7+) carries `"integrity": "sha512-…"` — a W3C Subresource-Integrity string [2][3]. On install npm recomputes the downloaded tarball's hash and **refuses to install on mismatch** [2]. That's the byte-level seal a bare version pin lacks.
- **`npm install` vs `npm ci`:**
  - `npm install` *may mutate* the lock — if a range admits a newer version it can update the lock and pull it. The lock is advisory [5].
  - `npm ci` installs **strictly from the lock**, errors if `package.json` and the lock disagree, **deletes `node_modules` first** for a clean tree, **never writes** the lock, and **requires** a lockfile to exist [5]. Read-only, deterministic, byte-verified. This is the install mode for anything scheduled/unattended/CI.
- **`npx -y` is the worst case:** fetch-and-run with **no lockfile** — re-resolves the whole transitive tree against the live registry on *every* invocation, runs install scripts, `-y` suppresses the confirm prompt so it's unattended [7]. Every scheduled job that loads an MCP via `npx -y` reopens all of the above on each run.

### 4. The Electron wrinkle
- Electron monorepos (the open-gen-ai case) widen the surface three ways: (a) **more native build steps** — `electron-builder`, native addons — that legitimately need postinstall, so `--ignore-scripts` has a real cost and teams disable it; (b) **opaque native binaries** staged into the app (sd.cpp `.exe`) that no lockfile integrity hash covers — a binary fetched by a postinstall from a GitHub release is *outside* the npm tree, TLS-only, no checksum [2026-06-22 finding]; (c) **auto-updaters** (`electron-updater`) that phone home and can pull new code post-install. TLS authenticates the *server*, not the *artifact* — a compromised release pipeline serves you TLS-valid malware.

## How this applies to Kenneth's stack

This is not the third-party repo's problem alone — the same install-time class is **open on Kenneth's live JARVIS box** in three ledger entries. Land it there first:

**JARVIS `.mcp.json` — the live `npx -y` window (ledger 2026-06-18, open).**
`C:\Users\lionelke\Downloads\JARVIS\.mcp.json` launches the playwright MCP via `npx -y @playwright/mcp@0.0.76 …`. The SSRF/egress half of that audit is applied (`--isolated` + the localhost blocklist), but the **supply-chain half is not**: every scheduled browser job re-resolves the unpinned transitive tree against the live registry and runs any install scripts in it, as Kenneth, on the box holding Supabase service creds and the still-live GROQ key. The fix (from the 2026-06-24 brief, still the right one): `npm install @playwright/mcp@0.0.76` once into `JARVIS/vendor/playwright-mcp/`, commit the lockfile, switch `.mcp.json` to `"command": "node", "args": ["…/node_modules/@playwright/mcp/cli.js", …]`, reinstall via `npm ci --ignore-scripts`. Closes the window on every dispatch. CLAUDE.md §6's "pin the version, never float `@latest`" is necessary but **not sufficient** — pinning the version doesn't pin the tree; this brief is the precise why.

**The native-binary cousin — agent-browser (ledger 2026-06-22, open).** A postinstall fetches a native binary over TLS, no checksum/signature, then `chmod 0755`. A lockfile's `integrity` hashes seal the *npm* bytes — they cannot seal a side-channel GitHub-release download. The only defenses are a recorded SHA-256 you verify on download (or a Sigstore/cosign signature), or `--ignore-scripts` to kill the postinstall entirely when you don't actually need the binary. Ultron's verdict (don't `npm i -g`; the skill-copy path doesn't trigger postinstall) is correct because it *avoids the hook firing* — same logic as `--ignore-scripts`.

**The submodule cousin — open-gen-ai (ledger 2026-06-19, the audit that spawned this brief, open).** Vibe-Workflow's `.gitmodules` pulls `SamurAIGPT/...` and the repo ships an opaque sd.cpp binary. The remediation Ultron tracked — "check 3 submodule + 3 workspace `package.json` for install hooks on clone; prefer source build over `.exe`" — *is* the §2 defense above, made concrete. The pinned SHAs stop version drift; reading the hooks before `npm run setup` is what stops a different org's code from running silently on the daemon box. Pair with the isolation finding (P2-3): run it in WSL2 or a non-admin account so an install-time payload can't read the Windows-profile `.env`s.

**Alt. Ego (Next.js + Supabase) — the build-pipeline angle.** Alt. Ego has a real dependency tree and a Vercel deploy. A malicious postinstall in any transitive dep runs **in the build environment, where the Supabase service key and deploy secrets live** — exactly the harvest target in `2026-06-01-secrets-hygiene-end-to-end`. Discipline: commit `package-lock.json`, deploy with `npm ci` (Vercel does this by default when a lock is present), and consider `--ignore-scripts` in CI with an explicit allowlist of needed build steps. This is the same event-stream lesson — your clean top-level package is only as safe as the deepest dep.

**Auctus deliverables — higher stakes, not your box.** Any Node tooling Auctus ships into a *client's* environment carries this exposure into their build/runtime. A postinstall in a deliverable's dep tree runs as the client, harvesting *their* secrets — a far worse incident than your own box. `npm ci --ignore-scripts` + a reviewed, committed lockfile should be a standing requirement on anything shipped to a client.

## How this connects to the wiki
- Strengthens: `[[2026-06-24-mcp-npx-supply-chain-integrity]]` — this is the sibling brief; that one is "version pin ≠ byte pin," this one widens it to the full install-time surface (hooks + submodules + lockfile) and adds the real-incident anchors (ua-parser-js, event-stream) the first brief only gestured at.
- Strengthens: `[[2026-06-26-repo-provenance-vs-typosquat-identity]]` — that brief answers *which repo* (Gate 0–1); this one is Gate 2 (read the install surface before anything executes), made into a standalone mental model.
- Strengthens: `[[2026-06-22-skill-supply-chain]]` — supplies the mechanism behind that audit's native-binary P1; lifecycle-script + TLS≠integrity reasoning is shared.
- Strengthens: `[[2026-06-18-jarvis-playwright-mcp]]` — the still-open P2 this brief gives the deployable fix for.
- Strengthens: `[[2026-06-01-secrets-hygiene-end-to-end]]` — the build env a payload runs in is where secrets live; closes that loop.
- Strengthens: `[[jarvis]]` — another durable DevSecOps brick on the security baseline.
- New page worth writing: `[[npm-lifecycle-scripts]]` — concept hub: preinstall/install/postinstall/prepare, the `prepare`-on-git-dep behavior, `--ignore-scripts` + its `bin`-field gap, the ua-parser-js/event-stream anchors. (Proposed in two prior briefs — three findings now hang off it; worth writing.)
- New page worth writing: `[[supply-chain-security]]` — umbrella that the 2026-06-26 brief already proposed; this brief is a second strong anchor (the install-time half).

## Where we're uncertain
- **npm version specifics.** All behavior is npm 7+ (lockfileVersion 2/3, full-tree integrity in the lock). At npm 10/11 (current Node LTS) everything above holds. The 2026-06-26 brief flags npm v12 will default install-scripts *off* — forward-looking; don't drop `ignore-scripts=true` on the strength of a future default. Verify Kenneth's `npm --version` once.
- **ua-parser-js version/payload specifics** — not re-verified (CISA advisory 403'd; the JSON5 GHSA I tried was the wrong advisory). Cited at class level: confirmed npm install-hook compromise, Oct 2021, hijacked-maintainer publish, cryptominer + credential-stealer payload. Pull the npm/GitHub advisory directly if writing the `[[npm-lifecycle-scripts]]` page.
- **event-stream framing** — precisely: it was a *transitive-dependency* injection that activated in the victim's *build pipeline* (Copay), not a generic install-time postinstall. I've framed it as the canonical transitive-trust case rather than a postinstall case to stay accurate.
- **`prepare` on git installs** — confirmed from npm docs that installing a git dependency with a `prepare` script installs its devDeps and runs `prepare` before packing [1]. This is an underappreciated execution path (git-URL deps, not just registry deps) — worth a one-line test if Kenneth ever installs an MCP/tool directly from a `git+https://` URL.

## If Kenneth wants to push further
1. **`npm ci --ignore-scripts` as a fleet default.** A short pass on whether all 15 JARVIS agents' install/dispatch paths can adopt `--ignore-scripts` + pre-pinned trees as standing posture, and which (if any) genuinely need an allowlisted install script. Turns three open ledger items into one enforced policy.
2. **Wire Gates 0–3 + the install-hook grep into `/integrate` or `/audit`.** The `git rev-parse HEAD`, the `package.json` hook grep, and the `npm ci --ignore-scripts` swap are all scriptable; only the canonical-identity step needs a human prompt. Make the runbook enforced workflow, not prose — this is the third brief to ask for it.

## Sources

Accessed 2026-06-27. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **npm Docs — scripts (lifecycle: preinstall/install/postinstall/prepare/prepublish).** https://docs.npmjs.com/cli/v10/using-npm/scripts — auto-execution during install; `prepare` runs for git deps before packing; which scripts fire on `npm install`/`npm ci`. Tier: **primary**.
2. **npm Docs — package-lock.json.** https://docs.npmjs.com/cli/v10/configuring-npm/package-lock-json — lockfileVersion 1/2/3, the `integrity` (sha512 SRI) and `resolved` fields, install-time hash verification. Tier: **primary**.
3. **W3C — Subresource Integrity (SRI).** https://www.w3.org/TR/SRI/ — the `sha512-<base64>` integrity-metadata format the lockfile reuses. Tier: **primary**.
4. **Pro Git — Git Tools: Submodules (git-scm).** https://git-scm.com/book/en/v2/Git-Tools-Submodules — `.gitmodules` URL + gitlink SHA pinning, `--recurse-submodules` checks out the pinned SHA (no auto-execution), `--remote` floats to branch tip, `.gitmodules` URL-change risk. Tier: **primary**.
5. **npm Docs — `npm ci`.** https://docs.npmjs.com/cli/v10/commands/npm-ci — strict lockfile install, errors on lock/package mismatch, deletes node_modules, never writes the lock, requires a lockfile. Tier: **primary**.
6. **npm Docs — scripts + lifecycle behavior / install-script execution.** https://docs.npmjs.com/cli/v10/using-npm/scripts — scripts run with user privileges during install; the supply-chain payload location. Tier: **primary**.
7. **npm Docs — `npx`.** https://docs.npmjs.com/cli/v10/commands/npx — fetch-and-execute, no lockfile, `-y/--yes` suppresses the install prompt. Tier: **primary**.
8. **npm Docs — config (`ignore-scripts`).** https://docs.npmjs.com/cli/v10/using-npm/config#ignore-scripts — default false; skips lifecycle scripts but explicitly still runs an *intended* script (npm start/test/run) and does not block install; the documented `bin`-field gap. Tier: **primary**.
9. **ua-parser-js compromise (Oct 2021) — npm/GitHub security advisory + CISA alert (class anchor).** https://www.cisa.gov/news-events/alerts/2021/10/22/malware-discovered-popular-npm-package-ua-parser-js — hijacked-maintainer publish; install script fetched cryptominer + credential-stealer. (Page 403'd at fetch; cited at class level, specifics to re-verify.) Tier: **primary**.
10. **event-stream / flatmap-stream backdoor post-mortem (Snyk + npm blog).** https://snyk.io/blog/a-post-mortem-of-the-malicious-event-stream-backdoor/ and https://blog.npmjs.org/post/180565383195/details-about-the-event-stream-incident — maintainer-handoff → malicious transitive dep targeting Copay wallets in the build pipeline; ~8M downloads; npm seized the package Nov 2018. Tier: **trade** (Snyk) / **primary** (npm blog).

### Triangulation notes
- **"Install scripts are the primary local-RCE surface in npm"**: triangulated across npm scripts docs [1][6] (auto-run with user privileges), the ua-parser-js advisory class [9] (real postinstall payload), and the event-stream post-mortem [10] (transitive-trust compromise activating before app run). All converge: the dangerous moment is install, not run; the deepest dep is the weakest link.
- **"Version pin ≠ byte pin; the lockfile is the seal"**: package-lock docs [2] (integrity recorded only in the lock) + SRI spec [3] (the hash format) + `npm ci` docs [5] (strict, read-only, fails on drift) converge — the byte guarantee lives in the committed lockfile installed via `npm ci`, nowhere else.
- **"Submodules inherit a third org's trust silently"**: git submodules docs [4] confirm `--recurse-submodules` checks out the pinned SHA from whatever URL `.gitmodules` names (no execution on clone, but the code is from that org), and `--remote` is the escalation that floats it. Mechanism matches the open-gen-ai/Vibe-Workflow→SamurAIGPT finding exactly.

Save to: JARVIS/wiki/raw/agents/vision/2026-06-27-npm-electron-install-time-supply-chain.md — ready to /ingest after save.
