---
agent: vision
query: Tailwind v4's CSS-first configuration and the Oxide native engine on the trust axis — install-time supply chain, CSP interaction, cascade layers as an override boundary, advisories, and arbitrary-value injection — across jarvis-ui, auctus-portal, and wall-street-os
date: 2026-08-19
mode: dossier
domain: stack-internals
top_finding: The npm registry's own version history is a queryable audit log of install-time code execution, and querying it flips the premise of this brief. `@tailwindcss/oxide@4.3.3` runs no lifecycle script today (4 files, 29,502 B unpacked, `scripts` holds only dev-time entries) — but 46 stable 4.x versions were published and exactly the window **4.1.6 (2025-05-09) through 4.1.14 (2025-10-01)** shipped `postinstall: node ./scripts/install.js`, removed in **4.1.15 (2025-10-20)**. Reading that script's source; on a missed platform optional-dep it builds a hardcoded `https://registry.npmjs.org/...tgz` URL, **follows a 301/302 to an arbitrary `Location` header**, and pipes the response straight into `tar.extract()` inside `node_modules/` with no integrity hash, no signature check, no lockfile entry, and no honoring of a configured private registry or proxy — and every failure path calls `resolve()`, so it fails silently. Second correction; the package a v3-to-v4 diff would show (`tailwindcss@4.3.3`) has **zero dependencies**, the entire native tree hangs off `@tailwindcss/postcss`, a *new top-level entry* the migration adds, and it pulls **two** native-binary trees rather than one — `@tailwindcss/oxide` (12 platform packages) and `lightningcss@1.32.0` (11) via `@tailwindcss/node`. Everything else in the threat list came back negative and clean; OSV returns `{}` for tailwindcss, @tailwindcss/oxide, @tailwindcss/postcss and lightningcss, v4 forces no CSP change (auctus-portal already ships `style-src 'self' 'unsafe-inline'` and its inline code comment blames Tailwind, which is wrong), cascade layers are a cascade mechanism and never a security boundary, and there is no arbitrary-value injection path because Tailwind emits CSS only for strings found by a build-time scan — all 45 dynamic-className sites across the three repos interpolate literal constants or lookup-table values, which is the pattern Tailwind's own docs prescribe.
applies_to: [jarvis, auctus, wall-street-os, general]
connects_to: [2026-08-17-shadcn-radix-vs-handrolled-component-ownership, 2026-08-09-version-range-lockfile-node-modules-drift, 2026-07-15-dependency-supply-chain-lockfile-scanners, 2026-06-27-npm-electron-install-time-supply-chain, 2026-06-24-mcp-npx-supply-chain-integrity, library-drift-governance, spec-code-drift, jarvis, auctus-systems-and-ops]
---

# Tailwind v4 / Oxide — the trust surface

## VERIFY

The one claim worth an adversarial pass: **the `@tailwindcss/oxide` postinstall window and what the script did.** It is the only finding here that would change a decision, and it is a claim about a package Kenneth does not currently install.

### CONFIRMED — measured on disk, source-read, or API-queried

- **C1 — the postinstall window.** `@tailwindcss/oxide` has **46 stable 4.x releases**; lifecycle scripts appear in exactly one contiguous window. `4.0.0`–`4.1.5`: none. **`4.1.6`–`4.1.14`: `postinstall: node ./scripts/install.js`.** `4.1.15` onward: none. Method: `GET https://registry.npmjs.org/@tailwindcss%2Foxide`, enumerate every `versions[*].scripts` for `preinstall|install|postinstall`. Change points at `4.0.0`, `4.1.6`, `4.1.15`.
- **C2 — the dates.** `4.1.6` = **2025-05-09**, `4.1.13` = 2025-09-04, `4.1.14` = **2025-10-01**, `4.1.15` = **2025-10-20**. ~5 months of stable releases. Same document, `time` map.
- **C3 — what the script does.** Downloads from a **hardcoded** `https://registry.npmjs.org/${pkg}/-/${name}-${version}.tgz`, **follows 301/302 to `response.headers.location` unconditionally**, and pipes the body into `tar.extract({cwd, strip:1})` under `node_modules/`. **No integrity check, no signature check, no registry-config awareness.** Every error path calls `resolve()` — silent failure, zero exit code. Method: downloaded `oxide-4.1.6.tgz` (5 files) and read `package/scripts/install.js` in full — functions `downloadAndExtractBinary()`, `extractTarball()`, `main()`.
- **C4 — when it fires.** Only when `require.resolve(platformPackage)` throws, i.e. the optional dep did not install. Self-disables if `../build.rs` exists. Same source, `main()`.
- **C5 — deps.** `4.1.6` and `4.1.14` declare real runtime deps `tar` + `detect-libc`; `4.3.3` declares **none**. Registry metadata per version.
- **C6 — the named package is empty.** `tailwindcss@4.3.3` (also `4.1.0`, `4.0.0`) has **zero `dependencies` and zero `optionalDependencies`**. Registry metadata.
- **C7 — where the engine actually lives.** `@tailwindcss/postcss@4.3.3` deps = `postcss ^8.5.16`, `tailwindcss 4.3.3`, `@alloc/quick-lru ^5.2.0`, `@tailwindcss/node 4.3.3`, `@tailwindcss/oxide 4.3.3`. `@tailwindcss/node@4.3.3` deps = `jiti`, `tailwindcss`, **`lightningcss 1.32.0`**, `magic-string`, `source-map-js`, `enhanced-resolve`, `@jridgewell/remapping`. Registry metadata for both.
- **C8 — two native trees, not one.** `lightningcss@1.32.0` carries **11 platform-specific optional deps** plus one real dep (`detect-libc`). Registry metadata.
- **C9 — the platform package shape.** Oxide's 12 platform packages are pinned **exact** (`"@tailwindcss/oxide-win32-x64-msvc": "4.3.3"`), not ranged. That package has **no scripts**, declares `os:["win32"] cpu:["x64"]`, ships 4 files / 3,191,981 B, `main` = `tailwindcss-oxide.win32-x64-msvc.node`, and **carries an npm provenance attestation (SLSA provenance/v1)**.
- **C10 — signing.** `tailwindcss@4.0.0/4.1.0/4.3.3` all carry npm signatures (keyid `SHA256:DhQ8wR5APBvFHLF/+Tc+AYvPOdTpcIDqOhxsBHRwC7U`) **and** provenance attestations. Registry `dist` block.
- **C11 — advisories: none.** `POST https://api.osv.dev/v1/query` (npm ecosystem, 2026-08-19) returns literal `{}` for `tailwindcss`, `@tailwindcss/oxide`, `@tailwindcss/postcss`, and `lightningcss`.
- **C12 — the v3 baseline.** v3 `tailwindcss` has **22 direct dependencies**, all pure JS, including `sucrase`, `jiti`, `chokidar`, `fast-glob`, `resolve`, and five `postcss-*` packages. `auctus-portal/node_modules/tailwindcss/package.json`.
- **C13 — what is installed.** jarvis-ui **3.4.19** (hoisted to `jarvis-ui/node_modules`, declared `^3.4.15`); auctus-portal **3.4.19** (declared `^3.4.17`); wall-street-os **3.4.17** (declared exact `3.4.17`). All three lockfiles carry `integrity` + `resolved` for the entry. **No `@tailwindcss/*` directory exists in any repo.**
- **C14 — the only CSP in the fleet.** `auctus-portal/next.config.ts:18-33` sets `default-src 'self'`, `script-src 'self' 'unsafe-inline'`, `style-src 'self' 'unsafe-inline'`, `img-src 'self' data:`, `font-src 'self' data:`, `connect-src 'self'`, `frame-ancestors 'none'`, `base-uri 'self'`, `form-action 'self'`. **jarvis-ui and wall-street-os set no CSP at all.**
- **C15 — the layer declaration, from source.** `package/index.css` of `tailwindcss-4.3.3.tgz` opens, on line 1, with `@layer theme, base, components, utilities;` followed by `@layer theme { @theme default { --font-sans: ...; --color-red-50: oklch(...); ... } }`.
- **C16 — no third-party stylesheets.** Zero Google Fonts CSS links, zero CDN CSS, zero external `<link rel=stylesheet>` in any of the three repos. The only external-URL hits in a grep for `https?://.*\.css` were vendored comment text inside generated `.next` build output.
- **C17 — dynamic classes are safe by construction.** **45** template-literal `className` sites across the three repos. Every one interpolates a complete literal string chosen by a ternary (`${top ? "pt-6" : ""}`) or a lookup-table value (`TONE_CLASS[d.tone]`, `${s.cls}`). **Zero sites build a class prefix from a variable** — the `bg-${x}` pattern returns 0 hits.
- **C18 — where the HTML injection sites are.** 8 `dangerouslySetInnerHTML` sites exist, **all in jarvis-ui** (`brief/page.tsx:87`, `train/TrainClient.tsx:169`, `InterviewConsole.tsx:90`, `LearnClient.tsx:295`, `AskKenny.tsx:124`, `CommentaryPanel.tsx:141`, `PodcastPanel.tsx:61`, `ReelsClient.tsx:462`). **None in auctus-portal** — the only CSP'd, client-facing surface.
- **C19 — v4's scan root.** Official docs, verbatim: *"Tailwind uses the current working directory as its starting point when scanning for class names by default."* Exclusions: files in `.gitignore`, `node_modules`, binary files, CSS files, and common package-manager lock files.
- **C20 — the scan-surface delta, measured.** jarvis-ui/apps/web scans 155 `.ts/.tsx` today; v4 auto-detection would add **+31** tracked non-code files. auctus-portal **+18**. wall-street-os **+16** (including `SPEC.md` and three `docs/research/*.md`). All repo-authored; no scraped data, no agent output. Method: `git ls-files` per repo minus code/binary extensions.
- **C21 — jarvis-ui has no git root of its own.** `git rev-parse --show-toplevel` from `jarvis-ui` returns `C:/Users/lionelke/Downloads/JARVIS`. That tree holds **918** markdown files under `JARVIS/wiki/raw/` alone, plus `areas/` and `queue/clippings/`. auctus-portal and wall-street-os each have their own `.git`.
- **C22 — Kenneth already runs a postinstall.** `jarvis-ui/apps/web/package.json:16` — `"postinstall": "node scripts/copy-vad-assets.mjs"`. It is the only lifecycle script across the four package.json files, and `.gitignore` deliberately does not track the assets it copies.

### INFERRED — reasoned, not measured

- **(inference)** The redirect-following is the sharp edge, not the download. A registry response of `302 Location: https://attacker/x.tgz`, or a network position able to answer for a hop the script takes *while bypassing an operator's configured mirror*, writes arbitrary files into `node_modules/`. I did not construct this; it follows from `https.get(response.headers.location, handleResponse)` with no origin check plus `tar.extract` with no integrity gate. What settles it: `npm i @tailwindcss/oxide@4.1.6 --omit=optional` behind a logging proxy.
- **(inference)** Because `4.1.6`–`4.1.14` declared `tar` and `detect-libc` as *real* dependencies (C5), the script normally had what it needed at runtime and the path was live rather than a silent `MODULE_NOT_FOUND`. Not tested — this is the most plausible way the finding could be less severe than it reads.
- **(inference)** Under npm workspaces, `npm run build -w apps/web` sets cwd to the workspace directory, so v4's scan root for jarvis-ui would be `apps/web`, not the JARVIS git root — bounding C21's exposure to C20's +31 files. **This is the claim I most want refuted**, because if it is wrong, 918 agent-written markdown files enter the generator's input. What settles it: plant `bg-[url(https://canary.invalid/x.png)]` in `areas/`, build from both roots, grep the emitted CSS.
- **(inference)** Optional-dependency lockfile completeness — whether a lockfile generated on win32 lists all 12 platform packages so a Linux CI resolves from the lock rather than live. npm lockfile v3 records optional deps for all platforms, but I did not generate a v4 lockfile to confirm.

---

## Mode

**dossier** — a file on one concrete thing (the v4 package graph and its install-time behavior), read from package metadata, published tarball source, and the OSV API rather than from commentary. It deliberately does not revisit build cost or migration timing; `stark/2026-08-18-tailwind-v4-migration-css-first-config.md` settled that ("do not migrate"; auctus-portal's 14-color config is dead code) and this brief takes it as given. Zero WebSearch calls; one docs fetch (C19); everything else `curl` against `registry.npmjs.org` and `api.osv.dev`, plus local reads.

## Answer

**On supply chain, v4 is a real change in kind and it is currently in a good state — but its recent history is worse than its present, and only the registry knows that.** The v3-to-v4 trade is 22 pure-JavaScript dependencies whose source you can read, swapped for roughly 7 JS packages plus **two** prebuilt native-binary trees (Oxide, 12 targets; lightningcss, 11) that you cannot. Today those binaries install cleanly — exact-pinned, `os`/`cpu`-gated, no lifecycle scripts, npm-signed with SLSA provenance, fully visible to a lockfile audit. But for five months of stable releases (`4.1.6`–`4.1.14`, 2025-05-09 to 2025-10-01) `@tailwindcss/oxide` shipped a postinstall that fetched a tarball over an unpinned redirect chain and extracted it with no integrity check — an install-time code-execution path that no lockfile, SBOM, or `npm audit` run would ever have surfaced, because the artifact it wrote was never a lockfile entry.

**Every other angle came back negative.** OSV has zero advisories for the whole v4 family. v4 forces no CSP change in either direction. Cascade layers are not, and never were, a security boundary. Arbitrary-value syntax opens no injection path, because Tailwind's generator is a build-time text scan — a class injected at runtime names a rule that was never emitted.

**The transferable technique is the finding.** `GET https://registry.npmjs.org/<pkg>` returns every published version's `scripts` block and `time` map in one document. That turns "did this dependency ever have install-time code execution, and in exactly which versions" into a thirty-second deterministic query instead of a research project — and it answers a question that scanning your *installed* tree structurally cannot.

## How it works

### 1. The package you name is not the package that matters

A v3-to-v4 migration reads, in `package.json`, as roughly one line changing:

```
-  "tailwindcss": "^3.4.17",
+  "tailwindcss": "4.3.3",
+  "@tailwindcss/postcss": "4.3.3",
```

That diff is misleading. `tailwindcss@4.3.3` has **zero dependencies** (C6) — it is CSS files (`index.css`, `preflight.css`, `theme.css`, `utilities.css`) plus a small JS plugin API. The engine lives entirely under the *second* line:

```
@tailwindcss/postcss 4.3.3
├── postcss ^8.5.16
├── tailwindcss 4.3.3            (0 deps — the package you named)
├── @alloc/quick-lru ^5.2.0
├── @tailwindcss/oxide 4.3.3     → 12 exact-pinned platform pkgs, each a .node binary
└── @tailwindcss/node 4.3.3
    ├── jiti, magic-string, source-map-js, enhanced-resolve, @jridgewell/remapping
    └── lightningcss 1.32.0      → 11 platform pkgs + detect-libc   ← the second native tree
```

The prompt anticipated one native binary. There are two (C7, C8). lightningcss is the Rust CSS parser/minifier that replaces the `postcss-*` chain and `autoprefixer` from the v3 tree; it is a separate project on a separate release cadence, pinned exact by `@tailwindcss/node`. Any governance rule written as "watch `tailwindcss`" watches the one package in the graph that contains nothing.

### 2. The install-time surface, against the patterns Kenneth already runs

| | `@tailwindcss/oxide` 4.3.3 | `@next/swc` via `next@15.5.19` | `esbuild@0.28.2` |
|---|---|---|---|
| Distribution | 12 optional deps, **exact-pinned** | 8 optional deps, **exact-pinned** (+ `sharp ^0.34.3`) | 26 optional deps |
| Lifecycle script | **none** | none | **`postinstall: node install.js`** |
| Platform gating | `os`/`cpu` on each package | same | same |
| Provenance attestation | **yes** (SLSA provenance/v1) | not checked | not checked |
| Visible to a lockfile audit | yes | yes | the package yes; the script's fetch no |

Today Oxide is the *cleanest* of the three patterns — the pure optional-dependency model, which is what you want. npm resolves the single package matching `os` + `cpu`, installs it from the lock with an integrity hash, and nothing executes at install time. `esbuild`, which Kenneth already has in three JARVIS sub-projects (`jarvis-mcp`, `jarvis-office`, `jarvis-reels`), is the pattern still running a postinstall today.

Oxide `4.1.6`–`4.1.14` was the hybrid, and hybrids are where the risk lives. From the published source (C3):

```js
let tarballUrl = `https://registry.npmjs.org/${packageName}/-/${packageName.replace('@tailwindcss/','')}-${version}.tgz`
https.get(tarballUrl, (response) => {
  if (response.statusCode === 302 || response.statusCode === 301) {
    https.get(response.headers.location, handleResponse)   // no origin check
    return
  }
  ...
  await extractTarball(response, path.join(__dirname,'..','node_modules',...packageName.split('/')))
```

Four independent weaknesses, each of which alone would be a finding:

1. **No integrity verification.** npm's installer checks the lockfile `integrity` hash before unpacking. This bypasses the installer entirely, so nothing is checked at all.
2. **Unbounded redirect.** The `Location` header from the first response is fetched with no same-origin constraint and no allowlist.
3. **Registry-config blind.** The URL is hardcoded to `registry.npmjs.org`. An org on a private registry, an offline mirror, or an audited egress proxy is silently bypassed — the control most likely to be in place is the one this defeats.
4. **Silent failure.** Every `catch` and every `.on('error')` calls `resolve()`. Nothing throws, nothing sets a nonzero exit code. Whether it succeeded, failed, or fetched something unexpected is invisible unless a human reads install stdout.

And the structural point: **the artifact it wrote was never in the lockfile.** A manifest-based control — `npm audit`, an SBOM diff, a lockfile-integrity gate, the whole family described in `[[2026-07-15-dependency-supply-chain-lockfile-scanners]]` — reads the manifest. This wrote into `node_modules/` behind the manifest's back. Same failure class as the Electron install-time surface in `[[2026-06-27-npm-electron-install-time-supply-chain]]`, and it is why "the lockfile is clean" is a statement about the lockfile, not about the tree.

To be fair to Tailwind Labs: there is no advisory, no known abuse, and they removed it in 4.1.15 (C1, C11). This is a *pattern* finding, not an incident.

### 3. The technique — the registry is an audit log

None of section 2 is knowable from Kenneth's machine, because he has no v4 installed (C13). Scanning the installed tree answers "what am I running." It cannot answer "what did this dependency used to do at install time," and that second question is the one that matters when a caret range means `npm install` picks the version for you.

One request answers it:

```bash
curl -s https://registry.npmjs.org/@tailwindcss%2Foxide > ox.json
# for every published version: read versions[v].scripts for preinstall|install|postinstall,
# cross-reference time[v] to date the window, print only the change points.
```

Output for Oxide: 1,348 published versions, 230 carrying a lifecycle script; restricted to stable semver, 46 releases with change points at exactly `4.0.0` (none), `4.1.6` (added), `4.1.15` (removed). Then fetch a tarball from inside the window and read the script — `tar xzOf pkg.tgz package/scripts/install.js` — because the *existence* of a postinstall is not the finding. What it does is.

This generalizes to any npm dependency and costs one HTTP call plus one tarball. It belongs in the pre-adoption checklist directly beside the OSV check, because OSV returning `{}` (C11) told me nothing whatsoever about any of the above.

### 4. CSP — a negative finding, plus a bug in a code comment

The question was whether v4's `@theme` and CSS-variable-driven utilities force `'unsafe-inline'` that v3 did not. **They do not, in either direction.** Both v3 and v4 emit a static stylesheet served from the app's own origin; `@theme` puts custom properties in a `:root` rule *inside that file* (C15). Nothing about registered custom properties, `color-mix()`, or `@property` is inline. There is no v4 CSP delta to plan for.

Checking what the repos actually set (C14) turned up something real anyway. `auctus-portal/next.config.ts` — the fleet's only CSP, on its only client-facing surface — carries this:

```ts
// Next injects inline bootstrap scripts; styles come from Tailwind's
// emitted stylesheet plus React's inline style attributes.
"script-src 'self' 'unsafe-inline'",
"style-src 'self' 'unsafe-inline'",
```

**The comment is wrong about Tailwind.** Tailwind's emitted stylesheet is an external file already covered by `'self'`. `'unsafe-inline'` in `style-src` is there entirely for React's `style=` attributes and Next's dev-time injected `<style>` elements. Tailwind — v3 or v4 — is not why that directive is loose, and migrating will not tighten it.

The hardening that *is* available is v4-independent. `style-src 'self' 'unsafe-inline'` authorizes both `<style>` elements and `style=` attributes at once. Splitting them is strictly tighter, because `style-src-attr`, when present, takes over attribute enforcement and lets `style-src` drop the escape hatch:

```
style-src 'self';
style-src-attr 'unsafe-inline';
```

React's inline styles keep working; an injected `<style>` element no longer does. Worth doing on auctus-portal regardless of Tailwind. `script-src 'self' 'unsafe-inline'` on a portal holding client engagement documents is the larger gap and is separate work (Next.js nonce plus `strict-dynamic`).

### 5. Cascade layers are not a boundary

Confirmed from source rather than docs: `package/index.css` opens with `@layer theme, base, components, utilities;` (C15). The stark brief flagged this as an open question its reflector could not reach. Here is the verdict, and it is negative.

Layer ordering governs the **cascade**, and the cascade has three routes around it:

- **Unlayered CSS beats every layered rule**, regardless of layer position. Anything outside a `@layer` block wins by construction — which is exactly the visual-regression risk stark measured (538 unlayered lines in jarvis-ui, 165 in auctus-portal).
- **`!important` inverts layer precedence entirely.** Among `!important` declarations, *earlier* layers beat later ones, so `@layer theme` outranks `@layer utilities`.
- **Inline `style=` attributes sit outside the layer system**, above all of it.

So `@layer` gives an *authoring* guarantee — predictable ordering among cooperating stylesheets — and **zero** containment guarantee against a stylesheet that does not cooperate. It cannot sandbox third-party CSS. If hostile CSS is loading in your page you have already lost, and `@layer` is not the control that changes that; CSP `style-src` is.

For these three repos the question is moot in practice: **none loads any third-party stylesheet** (C16). The only foreign CSS is their own unlayered `globals.css`, which is a visual-regression problem, not a security one. The keeper is the general statement — layer ordering is a cooperation protocol, not an isolation mechanism — because it is the kind of thing that sounds like a boundary and will be cited as one later.

### 6. Arbitrary values and dynamic classes — no path, and the reason is the useful part

`bg-[var(--x)]`, `[&_selector]:`, `text-[13px]` look like they take input. They do not take *runtime* input. Tailwind's generator is a **build-time text scanner**: it reads source files, extracts candidate class strings, emits a rule for each. A class string produced at runtime — through `dangerouslySetInnerHTML`, an API field, an LLM-written response — names a rule that was never generated. The browser applies nothing. There is no CSS-injection path through Tailwind class names, and the reason is architectural rather than a validation step someone remembered to write.

Measured on the actual code (C17): 45 template-literal `className` sites across the three repos, every one interpolating a **complete literal class string** selected by a ternary or a lookup table —

```tsx
className={`w-28 text-right ${TONE_CLASS[d.tone]}`}                             // jarvis-ui QuotesColumn.tsx:49
className={`btn px-2 py-1 text-[11px] ${d.status === s ? "btn-primary" : ""}`}  // auctus-portal admin/[clientId]/page.tsx:248
```

Zero sites construct a class *prefix* from a variable. That is precisely the pattern Tailwind's docs prescribe, verbatim: *"As long as you always use complete class names in your code, Tailwind will generate all of your CSS perfectly every time."* The repos are already correct here, by convention rather than by enforcement — worth knowing, because convention is what erodes.

The one genuine v4 change in this area runs the opposite direction from the hypothesis, and it is on the *input* side. v3 scans an explicit allowlist — all three repos declare narrow globs (`./app`, `./components`, plus one of `./hooks`+`./config`, `./config`, `./lib`), `.ts/.tsx` only. v4 replaces that with automatic detection: scan everything under cwd except gitignored files, `node_modules`, binaries, CSS, and lockfiles (C19). **That converts source detection from an allowlist into a denylist** — a strictly weaker default, shipped as an ergonomics win. If attacker-influenced text at rest (a scraped lead CSV, an agent-written brief) sits inside the scan root and is not gitignored, its bytes become generator input, and a string shaped like `bg-[url(https://x/y.png)]` or `content-['...']` lands verbatim in a publicly served stylesheet.

**Measured, this is small for all three repos**: +31 / +18 / +16 tracked non-code files enter scope (C20), every one repo-authored — configs, `.mjs` libraries and their tests, READMEs, `SPEC.md`, `docs/research/*.md`. No scraped data. No agent output. So the finding is real as a *class* and negative as an *instance*, and stating that distinction cleanly is the honest result.

The conditional worth writing down: `jarvis-ui` has no `.git` of its own and sits inside the JARVIS repo, which holds 918 markdown files under `wiki/raw/` plus `areas/` and `queue/clippings/` (C21). Because the scan root is **cwd**, not the git root, a normal `npm run dev -w apps/web` stays bounded (inference, flagged above). But any invocation whose cwd is the repo root — a stray `npx @tailwindcss/cli`, a CI step that builds from the top, a script written at 1 a.m. — pulls the entire agent-written corpus into the generator's input. That is one `@import "tailwindcss" source("../app")` away from being impossible, and it costs nothing to write.

## How this applies to Kenneth's stack

**Nothing is exposed today.** No repo has any `@tailwindcss/*` package installed (C13). The v4 install-time surface is a *future* surface — which is exactly why to write the rule now rather than during the migration.

1. **Pin exact when v4 lands, on both new entries.** wall-street-os already does this right (`"tailwindcss": "3.4.17"`, no caret). jarvis-ui and auctus-portal float and have already drifted: `^3.4.15` → 3.4.19 and `^3.4.17` → 3.4.19 (C13). Harmless here because OSV is clean — but had those ranges been `^4.1.0` between May and October 2025, `npm install` would have pulled an install-time code-execution path with no decision, no review, and no lockfile evidence. That is the mechanism `[[2026-08-09-version-range-lockfile-node-modules-drift]]` and `[[library-drift-governance]]` describe, now with a dated instance attached. Pin `tailwindcss` **and** `@tailwindcss/postcss`; the second is the one that pulls the binaries.
2. **Add the registry-history query to the pre-adoption gate.** Before any new build-toolchain dependency enters `[[jarvis]]`, auctus-portal, or wall-street-os: `curl https://registry.npmjs.org/<pkg>`, enumerate `versions[*].scripts` for install hooks, date the windows from `time`, and if any exist, pull that tarball and read the script. Deterministic, no LLM, Class C. It sits beside the OSV check and answers what OSV structurally cannot.
3. **`--ignore-scripts` is not free for jarvis-ui.** The standard mitigation for install-time risk is `npm ci --ignore-scripts`. But `apps/web` has its own `postinstall: node scripts/copy-vad-assets.mjs` (C22), copying the VAD/ONNX assets that `.gitignore` deliberately does not track. Blanket-disabling scripts breaks the voice surface silently — the worst kind of break, because it looks like a runtime bug weeks later. The correct shape is `--ignore-scripts` plus an explicit asset step, decided once and written down rather than rediscovered mid-incident.
4. **auctus-portal CSP, independent of Tailwind.** Split `style-src 'self'` / `style-src-attr 'unsafe-inline'` at `next.config.ts:24`, and fix the comment above it — it currently attributes `'unsafe-inline'` to Tailwind, which is false and will mislead the next reader, including a future Ultron audit citing it. This is Kenneth's only client-facing surface and the only one with a CSP; it should be the one whose CSP comments are accurate.
5. **If v4 ever ships, set `source()` explicitly.** `@import "tailwindcss" source("../app")`, or `source(none)` plus explicit `@source` lines, restores v3's allowlist semantics and removes the cwd dependency entirely. For jarvis-ui that is the difference between "bounded by the luck of the working directory" and "bounded by a line in a file." For `[[auctus-systems-and-ops]]` deliverables on this stack the rule generalizes: any repo where agents write text into the tree must never let a build tool default to scanning it.
6. **Do not use `@layer` as a containment argument.** If Radix, shadcn, or any vendored CSS ever enters — see `[[2026-08-17-shadcn-radix-vs-handrolled-component-ownership]]`; Radix ships no CSS, so this is hypothetical today — the reasoning "it's in a layer so it can't override us" is wrong three separate ways.

## How this connects to the wiki

- **Strengthens:** `[[2026-07-15-dependency-supply-chain-lockfile-scanners]]` — supplies the concrete case where a lockfile scanner is structurally blind: a postinstall that fetches and extracts an artifact the lockfile never names.
- **Strengthens:** `[[2026-06-27-npm-electron-install-time-supply-chain]]` — the same failure class in a second corner of npm; the Oxide window is the cleaner teaching example because the script is ~140 readable lines.
- **Strengthens:** `[[2026-08-09-version-range-lockfile-node-modules-drift]]` and `[[library-drift-governance]]` — gives the drift argument a dated, falsifiable instance: a five-month window in which a caret range would have selected install-time code execution.
- **Strengthens:** `[[2026-06-24-mcp-npx-supply-chain-integrity]]` — the redirect-plus-extract pattern is the same shape as an unpinned `npx` fetch, one layer lower in the stack.
- **Strengthens:** `[[2026-08-17-shadcn-radix-vs-handrolled-component-ownership]]` — extends the ownership question from "how much code do you own" to "how much of your dependency's *history* can you audit"; the registry-history query is the missing half of that assessment.
- **Refines (does not contradict):** `stark/2026-08-18-tailwind-v4-migration-css-first-config` — its "do not migrate" verdict stands, and this adds a third reason (two native trees plus a fresh install-time surface) alongside its build-cost and cascade-layer reasons. It also resolves the cascade-layer question that brief left open, negatively.
- **Corrects:** the inline comment at `auctus-portal/next.config.ts:22-23` attributing `style-src 'unsafe-inline'` to Tailwind. Not a wiki page, but a load-bearing comment on a client-facing surface that a future audit would cite.
- **New page worth writing:** `[[npm-registry-history-as-audit-log]]` — one `GET` returns every published version's `scripts` and `time`, turning "did this package ever execute code at install time, and exactly when" into a deterministic query. Generalizes far past Tailwind.
- **New page worth writing:** `[[cascade-layers-are-not-a-security-boundary]]` — short corrective page: unlayered wins, `!important` inverts layer order, inline styles sit outside. Prevents a plausible-sounding wrong argument from being made later.
- **New page worth writing:** `[[build-time-scanners-allowlist-vs-denylist]]` — v4's move from explicit `content` globs to scan-everything-not-ignored, as a case study in a default weakening from allowlist to denylist while shipping as an ergonomics win.

## Where we're uncertain

- **Version-bound, and it will rot.** Every claim here is against `tailwindcss` / `@tailwindcss/oxide` / `@tailwindcss/postcss` **4.3.3** and `lightningcss` **1.32.0**, queried 2026-08-19. Oxide has already added and removed a postinstall once; nothing prevents a re-add. The exact pin plus the registry-history query is the durable control. This snapshot is not.
- **The redirect weakness is read from source, not exercised.** I did not run the 4.1.6 postinstall behind a proxy. The code path is unambiguous, but "unambiguous in source" and "demonstrated" are different tiers, and this is the brief's load-bearing claim.
- **No published rationale for the removal.** I did not read the changelog or the removal commit, so I cannot say whether 4.1.15 dropped the script for security or reliability reasons. `GET api.github.com/repos/tailwindlabs/tailwindcss/releases` settles it in one call. It does not change the finding — the code did what it did — but it changes how to characterize the maintainers' posture.
- **OSV coverage, not absence of bugs.** `{}` means no advisory is *published* in the sources OSV aggregates. It says nothing about the **Rust crates compiled into the Oxide and lightningcss binaries**, which live in RustSec and are not reachable from an npm-ecosystem query. The crate tree inside a `.node` file is unexamined and unexaminable from the npm side. **That is the largest unexamined surface in this brief**, and it is the real cost of trading 22 readable JS packages for two opaque binaries.
- **The cwd-bounding inference** is the one I most want refuted; if wrong it converts a +31-file finding into a +918-file finding for jarvis-ui. The canary test is ten minutes.
- **Provenance checked, not enforced.** Attestations exist on the packages I sampled (C9, C10). I did not verify that `npm audit signatures` passes on a v4 install, and no repo is configured to require it.

## If Kenneth wants to push further

1. **Build the registry-history check as a script and put it in the gate.** ~40 lines of Node or Python: given a package name, fetch the registry document, print every semver-stable version whose `scripts` contains an install hook, with dates and change points. Then run it against everything already in the three lockfiles — not to migrate anything, but to find out **how many dependencies Kenneth already has that executed code at install time in a version he actually ran**. That number is the real answer to "how exposed am I," and right now nobody knows it. Deterministic, Class C, no model.
2. **Run the scan-root canary before any v4 work.** Plant `bg-[url(https://canary.invalid/x.png)]` in `areas/`, build a v4 stylesheet from `apps/web` and again from the JARVIS repo root, and diff the emitted CSS for the string. Ten minutes, and it converts the single largest inference in this brief into a measurement — either confirming the cwd bound or promoting `@import "tailwindcss" source(...)` from nice-to-have to hard requirement.

## Sources

Accessed 2026-08-19. Tiers: **primary** (spec / RFC / source / official docs / registry or advisory API), **trade** (maintainer statements, established engineering journalism, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

**Tier 1 — package source, registry API, advisory API, official docs**

1. **npm registry — `@tailwindcss/oxide` packument.** `https://registry.npmjs.org/@tailwindcss%2Foxide` — 1,348 versions; enumerated `versions[*].scripts` and `time` to establish the postinstall window and its exact boundaries (C1, C2, C5, C9). Tier: primary.
2. **`@tailwindcss/oxide@4.1.6` published tarball, `package/scripts/install.js`.** `https://registry.npmjs.org/@tailwindcss/oxide/-/oxide-4.1.6.tgz` — the postinstall source, read in full: hardcoded registry URL, unchecked redirect, `tar.extract` with no integrity check, silent error handling (C3, C4). Tier: primary.
3. **`tailwindcss@4.3.3` published tarball, `package/index.css`.** `https://registry.npmjs.org/tailwindcss/-/tailwindcss-4.3.3.tgz` — line 1 is `@layer theme, base, components, utilities;` (C15). Tier: primary.
4. **npm registry — `tailwindcss` packument.** `https://registry.npmjs.org/tailwindcss` — zero dependencies on 4.0.0 / 4.1.0 / 4.3.3; dist-tags `latest: 4.3.3`, `v3-lts: 3.4.19`; signatures plus SLSA provenance (C6, C10). Tier: primary.
5. **npm registry — `@tailwindcss/postcss`, `@tailwindcss/node`, `lightningcss`, `@tailwindcss/oxide-win32-x64-msvc`.** The dependency graph, the second native tree, platform-package shape and attestations (C7, C8, C9). Tier: primary.
6. **npm registry — `next` and `esbuild` packuments.** `https://registry.npmjs.org/next`, `https://registry.npmjs.org/esbuild` — the comparison baseline: `@next/swc` exact-pinned optional deps with no lifecycle script; esbuild's `postinstall: node install.js` still present at 0.28.2. Tier: primary.
7. **OSV API.** `POST https://api.osv.dev/v1/query` for `tailwindcss`, `@tailwindcss/oxide`, `@tailwindcss/postcss`, `lightningcss` (npm) — all four return `{}` (C11). Tier: primary.
8. **Tailwind CSS docs — Detecting classes in source files.** `https://tailwindcss.com/docs/detecting-classes-in-source-files` — the cwd-rooted scan, the five exclusion categories, `@source` / `@source not` / `@source inline()` / `source(none)`, and the "always use complete class names" guidance (C19). Tier: primary.
9. **Kenneth's working trees, read on disk 2026-08-19.** `C:\Users\lionelke\Downloads\JARVIS\jarvis-ui\apps\web`, `C:\Users\lionelke\Downloads\auctus-portal`, `C:\Users\lionelke\Downloads\wall-street-os` — `package.json`, `package-lock.json`, `node_modules/tailwindcss/package.json`, `tailwind.config.ts`, `next.config.ts:18-33`, `.gitignore`, plus the className / CSP / `dangerouslySetInnerHTML` / scan-surface greps (C12–C14, C16–C18, C20–C22). Tier: primary.

**Tier 2 — maintainer signal**

10. **Tailwind Labs' release record**, read through registry `time` + `scripts` deltas rather than changelog prose: postinstall added at 4.1.6 (2025-05-09), removed at 4.1.15 (2025-10-20). The *fact* of the change is Tier 1; the *reason* is unread and flagged in Uncertainty. Tier: trade.

**Tier 3 — community**

None used. No claim in this brief rests on a blog, forum, or aggregator.

### Triangulation notes

- **"Oxide runs no install script today"**: converges across the packument `scripts` block (no `preinstall` / `install` / `postinstall`), the `dist` metadata (4 files, 29,502 B — too small to carry a downloader plus its deps), and the absence of any declared `dependencies` (4.1.6 needed `tar` and `detect-libc`; 4.3.3 declares none). Three independent signals agreeing.
- **"The postinstall window is 4.1.6–4.1.14"**: established by enumerating all 46 stable 4.x versions rather than sampling, so the boundary is exhaustive, not inferred. Cross-checked by confirming `4.1.13` and `4.1.14` both carry the script and `4.1.15` / `4.1.16` do not.
- **"v4 forces no CSP change"**: converges from the shipped `index.css` (an external stylesheet, no inline emission), the CSP actually set in auctus-portal (already `'unsafe-inline'` for React reasons predating any Tailwind decision), and the absence of any inline-style mechanism in v4's documented model. No source disagrees; the hypothesis simply does not hold.
- **"No arbitrary-value injection path"**: converges from the architectural fact (build-time scan means runtime strings name nonexistent rules), the measured code (0 of 45 dynamic-className sites build a prefix from data), and Tailwind's own docs prescribing the exact lookup-table pattern the repos already use. Three independent lines of evidence.

Save to: JARVIS/wiki/raw/agents/vision/2026-08-19-tailwind-v4-oxide-css-first-config-trust-surface.md — ready to /ingest after save.
