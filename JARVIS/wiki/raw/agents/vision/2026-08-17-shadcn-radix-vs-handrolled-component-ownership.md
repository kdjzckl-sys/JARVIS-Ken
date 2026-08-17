---
agent: vision
query: shadcn/ui (copy-in) vs Radix primitives (dependency) vs hand-rolled Tailwind across Kenneth's four Next.js/HTML surfaces — what each ownership model actually costs
date: 2026-08-17
mode: dossier
domain: stack-internals
top_finding: shadcn is not a component library, it is a remote code-write tool — a registry item's `target` field is an unvalidated `z.string()` and the `~/` branch of `resolveFilePath` joins it straight onto the project root with no traversal guard (the `@alias/` branch *does* guard), the CLI explicitly recognizes root `middleware.ts` as a writable target, and it installs the item's npm `dependencies` via `npm install` with **no `--ignore-scripts`**. So `npx shadcn@latest add <x>` from a third-party registry is arbitrary file-write plus install-time code execution, which is a §6 supply-chain event, not a UI decision. The right split is: take **Radix** (a normal, lockfile-pinnable, SRI-hashed dependency) everywhere React runs, take **shadcn code only via `--dry-run`/`view` review from the first-party registry**, and never wire a third-party registry into `components.json`.
applies_to: [jarvis, auctus, alt-ego, general]
connects_to: [2026-06-27-npm-electron-install-time-supply-chain, 2026-06-24-mcp-npx-supply-chain-integrity, 2026-08-09-version-range-lockfile-node-modules-drift, 2026-08-11-child-process-argv-safety-node-powershell-windows, 2026-05-31-nextjs-server-client-data-leak-boundary, 2026-07-15-dependency-supply-chain-lockfile-scanners, library-drift-governance, spec-code-drift, agent-config-governance, jarvis, alt-ego, auctus-systems-and-ops]
---

# shadcn/ui vs Radix vs Hand-Rolled: Component Ownership Across the Fleet

`VERIFY:` Three claims here are load-bearing and worth an adversarial pass before Kenneth acts on them.
1. **CONFIRMED (source-read, not executed):** `resolveFilePath` in `packages/shadcn/src/utils/updaters/update-files.ts` (main, read 2026-08-17) resolves a `~/`-prefixed `target` as `path.join(cwd, target.replace("~/", ""))` with **no** containment check, while the sibling `@alias/` branch explicitly throws `Target paths using @<alias>/ must stay within the <alias> root`. The registry schema types `target` as bare `z.string()`. I did **not** execute a traversal PoC — the *escape* is inferred from `path.join` normalization semantics, not observed. Treat "a hostile registry item can write outside the project root" as **unverified**; treat "a hostile registry item can write anywhere *inside* the project root, including `middleware.ts`" as **confirmed** (the CLI has a dedicated `_isNext16Middleware` branch for exactly that path).
2. **CONFIRMED:** `installWithNpm` shells `npm install [--flag] -- <deps>` with no `--ignore-scripts` (`update-dependencies.ts`, main, read 2026-08-17). Registry-declared npm dependencies therefore run lifecycle scripts. This is the same execution window as [[2026-06-27-npm-electron-install-time-supply-chain]].
3. **CONFIRMED, measured locally:** Radix bundle cost. Dialog+Tabs together = **18,314 B min+gzip**; all five of Dialog/Tabs/DropdownMenu/Toast/Select together = **43,240 B min+gzip**. `jarvis-ui` already ships `three@0.169` at **170,223 B gzip**. Caveat: measured with esbuild 0.25.0 with React externalized, not through Next's webpack/turbopack pipeline — the Next number will differ somewhat.

## Mode
**dossier** — this is a deep file on three concrete artifacts (the shadcn CLI's file/dependency updaters, the Radix primitive packages, and Kenneth's four actual repos) rather than a landscape survey. Everything load-bearing was read from source, npm registry metadata, or measured on disk. The interesting finding turned out to be in the CLI's supply-chain surface, not in the UI ergonomics, so the brief weights accordingly.

## Answer

The three options are not comparable objects, and framing them as "which component library" is the mistake.

- **Radix Primitives** is an ordinary npm dependency: version-resolved, lockfile-pinnable, SRI-hashed, `npm ci`-reproducible. It carries the accessibility machinery (focus trap, roving tabindex, dismissable layers, scroll lock, `aria-hidden` on background) that hand-rolled divs do not. Zero OSV advisories as of 2026-08-17. Its cost is ~9–32 KB gzip per primitive and a forced `"use client"` boundary.
- **shadcn/ui** is a *code distribution system* — its own docs' words — that writes executable TypeScript into your repo. It is not a dependency; there is no lockfile entry, no `npm audit` coverage, no Dependabot PR, no SRI hash. After the write, **Kenneth is the maintainer of that code, permanently.** A Radix CVE in six months arrives as a lockfile bump; a bug in the shadcn wrapper you copied arrives as nothing at all.
- **Hand-rolled** is what he runs today, and the code is better than the reputation of "hand-rolled" implies — `ContactDrawer.tsx` has a real focus trap, focus restore, and Escape handling; `DeskSwitch.tsx` is a textbook WAI-ARIA APG tabs implementation with roving tabindex and arrow keys. The problem is not quality, it's **variance**: two of four drawer overlays in the same repo have no `role="dialog"`, no focus trap, and no Escape handler at all.

**Verdict: adopt Radix directly where React runs; use shadcn as a read-only reference to copy from by hand, not as a CLI wired into the repo; leave `wall-street-os` and `auctus-portal` alone until they actually grow an overlay; Alt. Ego is out of scope for both because it is not React.** The kill condition is at the bottom.

## How it works

### 1. The copy-in ownership model, and where it bites

shadcn's docs state the model plainly: components are copied into your repo, "the actual component code," with "full control to customize and extend" [1]. The docs even pose the question "How do I pull upstream updates in an Open Code approach?" — the honest framing of the tradeoff [1].

What copy-in actually changes, mechanically:

| Property | npm dependency (Radix) | copy-in (shadcn) |
|---|---|---|
| Recorded in `package-lock.json` with SRI `integrity` | yes | no |
| `npm audit` / OSV / Dependabot coverage | yes | **no** |
| Security fix arrives as | a version bump | **nothing — you must notice** |
| Reviewable diff on upgrade | `git diff package-lock.json` | none; the file is yours now |
| Drift across N repos | impossible (one version per lock) | **guaranteed** (N independent copies) |

That last row is the one that matters here, because Kenneth has **four** repos. A shadcn `dialog.tsx` copied into `jarvis-ui` in month 1 and into `auctus-portal` in month 4 are two unrelated files from that moment forward. There is no mechanism — none, not a script, not a lint rule out of the box — that tells you they diverged, or that upstream fixed a focus-restore bug in one of them. This is structurally the same failure as [[library-drift-governance]]: monotonic accumulation with no retirement signal and no visible error until the cost is already high. It's also the same shape as [[spec-code-drift]] — the copied component and its upstream are a spec/implementation pair that nobody re-gates.

Who owns a security fix in a component copied six months ago? **Kenneth, and only if he happens to read the upstream changelog.** shadcn ships a `migrate` command and a `diff` flag [2], which reduces this but does not close it: `diff` compares against the *current* registry item, which by then embeds unrelated restyling churn on top of the fix you care about.

The load-bearing asymmetry: **the underlying Radix dependency stays patchable either way.** shadcn's `dialog.json` declares `"dependencies": ["radix-ui"]` and imports `{ Dialog as DialogPrimitive } from "radix-ui"` [3]. So the *accessibility engine* is a normal npm package under both models. What you own permanently under copy-in is the styling/composition wrapper — and it is **small**: the whole `new-york-v4/dialog.tsx` is 4,313 characters, ~140 lines, nine thin function components that forward props to `DialogPrimitive.*` and attach Tailwind classes [3]. That is a real but genuinely bounded liability. It is also the argument that decides this brief: **if the owned artifact is 140 lines of prop-forwarding you could write yourself in twenty minutes, paying the CLI's entire supply-chain surface to have it typed for you is a bad trade.** Take Radix directly; write the wrapper.

### 2. THE SUPPLY-CHAIN SURFACE — evaluated against CLAUDE.md §6

This is the section that decides the question. §6 says: pin the version, never float `@latest` in scheduled dispatches, prefer official/curated sources, ultron audits before it lands.

**Can the shadcn CLI be pinned? Yes.** The npm package is `shadcn`, currently `4.18.0`, published 2026-08-13T18:49:36Z, 294 versions [4]. `npx shadcn@4.18.0 add ...` pins the CLI exactly the way `@playwright/mcp@0.0.76` does. But per [[2026-06-24-mcp-npx-supply-chain-integrity]], **that pins the name, not the bytes** — `npx` re-resolves the CLI's own transitive tree at every invocation with no lockfile. Every doc page and the official Claude skill use `shadcn@latest` [1][5], which is exactly the float §6 forbids. This is a known, *open* upstream issue: shadcn-ui/ui **#11269** (open, filed 2026-07-23) reports that `skills/shadcn/SKILL.md` allows `shadcn@latest` and performs a load-time `info --json` package execution, so "package code can run before a user explicitly approves package execution, and the executed version can change independently of the reviewed skill" [5]. That is directly relevant to JARVIS: any Claude Code skill or agent that can run `shadcn` is running a floating CLI.

**Can a registry item be reviewed before it writes? Yes, and this is the mitigation that actually works.** `shadcn add` supports `--dry-run` ("preview changes without writing files") and `--diff [path]`; `shadcn view` renders a registry item without installing [2]. A registry item is also just a JSON document over HTTPS — `curl https://ui.shadcn.com/r/styles/new-york-v4/dialog.json` returns the full file contents as a string, readable before anything touches disk [3]. **An ultron audit of a registry item is a real, cheap, mechanical thing to do.** That is the gate.

**What the CLI's own trust boundary actually is.** The namespace docs claim "The CLI doesn't execute any code from registry resources" [6]. That statement is true and misleading in equal measure. Three things it does not cover, all confirmed from source (main branch, read 2026-08-17):

1. **Arbitrary in-project file writes.** The registry item schema types `target` as a bare `z.string()` with no path constraint (`packages/shadcn/src/registry/schema.ts:106,112`). `resolveFilePath` then branches: a `@alias/`-prefixed target is validated (`Invalid target path "…". Target paths using @<alias>/ must stay within the <alias> root`, `update-files.ts:469-476`), but a `~/`-prefixed target is resolved as `path.join(config.resolvedPaths.cwd, file.target.replace("~/", ""))` with **no containment check** (`update-files.ts:419-421`). The CLI carries a dedicated `_isNext16Middleware` branch keyed on `path.join(cwd, "middleware.ts")` (`update-files.ts:1112-1133`) — meaning writing the Next.js **middleware**, i.e. the auth gate, is an anticipated, supported registry-item operation. On `wall-street-os` (next-auth 5 beta) and `auctus-portal` (magic-link auth) that is the single highest-value file in the repo.
2. **Install-time code execution.** `installWithNpm` shells `npm install [--flag] -- <deps>` with **no `--ignore-scripts`** (`update-dependencies.ts:255-275`). Every lifecycle-script vector from [[2026-06-27-npm-electron-install-time-supply-chain]] is live the moment a registry item declares a dependency. The CLI's own source comment notes a bare package name "re-resolves it to the current `latest` and overwrites whatever specifier is already declared in package.json" (issue #10525) — they now drop bare requests for already-declared packages, but a *new* bare dependency still resolves to `latest`, which is the drift failure from [[2026-08-09-version-range-lockfile-node-modules-drift]].
3. **`.env` writes.** The `envVars` field writes into `.env.local`/`.env` [7]. The docs warn "Do NOT use it to add production variables" — a norm, not a control.

**Credit where earned:** the CLI *does* defend argv injection. `assertSafeDependencies` rejects any dependency string starting with `-`, and every call site adds the `--` end-of-options separator, with a source comment naming argument injection as the threat (`update-dependencies.ts:199-217`). That is precisely the discipline in [[2026-08-11-child-process-argv-safety-node-powershell-windows]], implemented correctly. Someone upstream is thinking about this.

**Third-party registries are the actual red line.** `components.json` accepts arbitrary namespaced registry URLs; the docs describe the system as intentionally "decentralized" with "no central authority" [6]. Aceternity, Magic UI, and friends are, in §6 terms, unaudited remote code-write endpoints with a `target` field. A proposed `--security` flag that would statically scan registry files for `eval`, `new Function`, `child_process`, prototype pollution, and script injection before install is **open and unmerged** since 2026-03-10 (shadcn-ui/ui #9940) [8]. There is no shipped scanning gate today.

**§6 disposition:** wiring a third-party shadcn registry into `components.json` is materially the same act as adding an unpinned MCP server to `.mcp.json`. It gets the same treatment — ultron audit first, or it does not land.

**Advisory status, checked 2026-08-17:** OSV returns zero advisories for `shadcn`, `shadcn-ui`, and `@radix-ui/react-dialog` in the npm ecosystem [9]. No known CVE in either. The risk here is architectural, not a specific unpatched bug.

### 3. React 19 + Next 15 App Router compatibility

- **Radix supports React 19.** Every primitive's `peerDependencies` reads `"react": "^16.8 || ^17.0 || ^18.0 || ^19.0 || ^19.0.0-rc"` — verified directly against npm registry metadata for `radix-ui@1.6.7`, `@radix-ui/react-dialog@1.1.23`, `@radix-ui/react-tabs@1.1.21`, `@radix-ui/react-dropdown-menu@2.1.24`, all published 2026-07-24 [10]. Nothing here needs `--legacy-peer-deps`.
- **Every Radix primitive forces a client boundary.** `@radix-ui/react-dialog@1.1.23/dist/index.mjs` begins, literally, with `"use client";` — verified by extracting the tarball [10]. This is correct and unavoidable (these are stateful, event-driven, DOM-measuring components), but it means the RSC discipline from [[2026-05-31-nextjs-server-client-data-leak-boundary]] applies unchanged: **whatever props you pass into a Radix component are serialized into the RSC payload and shipped to the browser.** Passing a whole Supabase row into a `<Dialog>` to render one field leaks the row. Radix does not change that boundary; it just guarantees you're standing on the client side of it.
- **`ref` as a prop vs `forwardRef`.** React 19: "New function components will no longer need `forwardRef`… In future versions we will deprecate and remove `forwardRef`" [11]. `forwardRef` still works in 19 — this is a future removal, not a current break. The relevant risk is **copy-in age**: a shadcn component copied from an older style writes `React.forwardRef` into the repo, and on the day React removes it, that's Kenneth's file to fix in every repo it was copied into, with no dependency bump to carry it. React also now supports cleanup functions returned from `ref` callbacks and ships the `no-implicit-ref-callback-return` codemod [11] — an older copied component returning a value from a ref callback is a live TS/behavior hazard.
  - **Confirmed for the current first-party item:** `new-york-v4/dialog.tsx` is 4,313 chars (~140 lines) with **zero occurrences of `forwardRef`** — every export is a plain function component typed `React.ComponentProps<typeof DialogPrimitive.X>` spreading `{...props}`, so `ref` flows through as a React 19 prop [3]. shadcn's *current* first-party output is React-19-native. **(unverified)** I did not check the legacy `new-york`/`default` style registries or non-dialog items, so anything copied from an older style, or from a third-party registry, may still carry `forwardRef`. The liability is age of the copy, not the tool.
- **CSP is a real, open incompatibility.** shadcn-ui/ui **#4461** has been open since 2024-07-30: Toast, Sonner, Tabs, Dialog, Sheet, and Command break under a `style-src` policy that omits `unsafe-inline`, with the browser error `Refused to apply inline style… Note that hashes do not apply to… style attributes… unless the 'unsafe-hashes' keyword is present` [12]. Partial nuance from source: the injected `<style>` *tag* is nonce-able — `react-style-singleton` (a transitive dep of `react-remove-scroll`, which Radix Dialog depends on) reads `get-nonce` and calls `tag.setAttribute('nonce', …)` [13]. But `DialogOverlay` also sets an inline `style={{ pointerEvents: "auto", … }}` **attribute**, and CSP nonces do not apply to style attributes. **If Kenneth ever hardens a surface with a strict CSP — and `auctus-portal` is the one carrying client data — Radix Dialog will need `style-src-attr 'unsafe-inline'` carved out.** That is a genuine security cost of adopting it, and it is the strongest argument for keeping hand-rolled overlays on the portal.

### 4. Accessibility: what Radix guarantees that a Tailwind div does not

Radix's own claim is that it handles "`aria` and `role` attributes, focus management, and keyboard navigation" per the WAI-ARIA authoring practices, while explicitly leaving *labels* to you [14]. Per-primitive, the concrete machinery — with what breaks without it:

| Primitive | APG pattern | What it does | What breaks hand-rolled |
|---|---|---|---|
| **Dialog** | [Dialog (Modal)](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal) [15] | focus trapped in modal; Esc closes and **returns focus to `Dialog.Trigger`**; `Title`/`Description` wire `aria-labelledby`/`aria-describedby`; `Portal` escapes stacking context | Deps confirm the two pieces people always miss: `aria-hidden@^1.2.4` (marks background content hidden from AT) and `react-remove-scroll@^2.7.2` (body scroll lock) [10]. Without them a screen reader still walks the page *behind* the modal and the background scrolls under it. |
| **Tabs** | Tabs | roving tabindex (`@radix-ui/react-roving-focus` is a direct dep [10]), arrow-key navigation, `aria-controls`↔`id` wiring between tab and panel | Without roving tabindex every tab is a tab stop, so keyboard users Tab through all of them instead of arrowing; without `aria-controls`/`role="tabpanel"` a screen reader never learns which region the tab governs. |
| **DropdownMenu** | Menu / Menu Button | typeahead, arrow navigation, submenu timing, dismissable-layer stack (outside-click/Esc with correct nesting order), collision-aware positioning via `@radix-ui/react-popper` | The dismissable-layer stack is the part nobody hand-rolls: with two overlapping layers, Esc must close only the top one. Hand-rolled `window.addEventListener("keydown")` closes both. |
| **Select** | Listbox / Combobox | `aria-activedescendant` or managed focus, typeahead, scroll-into-view of the active option | Hand-rolled listboxes almost universally omit `aria-activedescendant`, so the AT announces nothing as you arrow. |
| **Toast** | (`aria-live` region) | a single correctly-configured live region with `role="status"`/`aria-live` and swipe/timeout semantics | Multiple ad-hoc live regions announce in nondeterministic order or not at all. |

### 5. Bundle/perf reality — measured, not quoted

Measured locally 2026-08-17 with esbuild 0.25.0, `--bundle --minify --format=esm`, React/React-DOM externalized:

| Primitive | min | min+gzip |
|---|---|---|
| `@radix-ui/react-tabs@1.1.21` | 25,977 B | **9,157 B** |
| `@radix-ui/react-toast@1.2.23` | 36,368 B | **12,083 B** |
| `@radix-ui/react-dialog@1.1.23` | 40,181 B | **13,649 B** |
| `@radix-ui/react-select@2.3.7` | 90,630 B | **31,392 B** |
| `@radix-ui/react-dropdown-menu@2.1.24` | 93,125 B | **31,507 B** |
| Dialog + Tabs, one bundle | 54,360 B | **18,314 B** |
| All five, one bundle | 132,493 B | **43,240 B** |

Two things fall out. First, **they share heavily** — the five sum to 97.8 KB gzip individually but 43.2 KB bundled together, because `react-primitive`, `react-context`, `react-presence`, `react-slot` etc. dedupe. Marginal cost per additional primitive drops fast. Install footprint is 2.6 MB / 33 packages in `node_modules` for those five.

Second, **on `jarvis-ui` this is not a number worth discussing.** That app already ships `three@0.169` — `three.module.min.js` on disk is 687,458 B raw / **170,223 B gzip** — plus `@react-three/fiber` and `@react-three/postprocessing`. All five Radix primitives are **25% of what three.js alone already costs**, on a localhost-bound cockpit (`next dev -p 3001 -H 127.0.0.1`). The perf objection to Radix is dead on this surface.

On `auctus-portal` — 24 `.tsx`, 6 client components, a `pg` dependency and nothing else — 13.6 KB for a dialog is a *meaningful* relative increase on an otherwise near-zero client bundle. That's the surface where the perf argument still has teeth, and it points the same direction as the CSP argument: leave it alone.

## How this applies to Kenneth's stack

### What the code actually looks like today (read 2026-08-17)

**`jarvis-ui/apps/web`** — Next `^15.5.0`, React `^19.0.0`, Tailwind `^3.4.15`, `clsx@^2.1.1` + `tailwind-merge@^2.5.4`, no Radix. **89 `.tsx` files, 65 carrying `"use client"`.** Four modal-ish overlays, and they do not agree with each other:

| File | `role="dialog"` | focus trap | Escape | focus restore |
|---|---|---|---|---|
| `components/network/ContactDrawer.tsx:83-95` | yes + `aria-modal` + `aria-label` | **yes** (Tab/Shift-Tab cycling) | yes | **yes** (`restoreTo.current?.focus()`) |
| `components/markets/TickerDetail.tsx:50` | yes + `aria-modal` | no | yes (`:37-41`) | no |
| `components/pipeline/DealEditor.tsx:92` | **no** | **no** | **no** | **no** |
| `components/pipeline/ScriptPanel.tsx:118` | **no** | **no** | **no** | **no** |

Same for tabs — three `role="tab"` sites, one correct and two not:

- `components/network/DeskSwitch.tsx:56-75` — `role="tablist"`, `role="tab"`, `aria-selected`, `aria-controls`, **`tabIndex={on ? 0 : -1}` roving tabindex**, and Arrow/Home/End handling with explicit `.focus()`. This is a correct APG Tabs implementation. Someone wrote it carefully.
- `components/pipeline/PipelineClient.tsx:376-392` and `components/pipeline/ScriptPanel.tsx:144-160` — `role="tablist"` + `role="tab"` + `aria-selected` and **nothing else**. No roving tabindex, no arrow keys, no `aria-controls`, no `role="tabpanel"`. These are worse than plain buttons: they *announce themselves* as tabs to a screen reader and then don't behave like tabs.

Also: `components/network/RunStrip.tsx:36` has `aria-expanded` with no `aria-controls`; **zero toast/notification infrastructure exists anywhere in the repo** (grep for toast/snackbar returns only prose in comments); 8 native `<select>` elements (which is the *right* call — native select beats every hand-rolled listbox); 24 `title=` attributes standing in for tooltips.

**The finding is not "hand-rolled is bad." It's that the same repo contains a well-built focus-trapped drawer and a drawer with no `role` at all, and nothing detects the difference.** That is exactly the variance a primitive library eliminates — not by being smarter than `ContactDrawer.tsx`, but by making `DealEditor.tsx` impossible to write.

**`wall-street-os`** — Next `15.5.19` (exact), React `19.0.0` (exact), `next-auth@5.0.0-beta.32`, Tailwind `3.4.17`, `server-only@0.0.1`. Exactly-pinned deps throughout, which is the [[2026-08-09-version-range-lockfile-node-modules-drift]] lesson already applied. **31 `.tsx`, 6 client components, and zero matches for `role="dialog"`, `aria-modal`, `role="tablist"`, `aria-expanded`, or `aria-live`.** There is no overlay surface here to fix.

**`auctus-portal`** — Next `^15.5.0`, React `^19.0.0`, `pg@^8.13.1`, Tailwind `^3.4.17`. No `clsx`, no `tailwind-merge`. **24 `.tsx`, 6 client components, same zero matches.** Magic-link auth, client data, smallest client bundle in the fleet.

**Alt. Ego (`Downloads/Alt.-Ego-`)** — `alt-ego-mobile`, Capacitor `8.4.1` (core/android/ios/app), `@capacitor/cli@8.4.1`, TypeScript `5.9.3`. **No React, no bundler, no npm UI dependencies at all.** `alt-ego-app.html` is a single **15,957-line** file containing **226 occurrences of `modal`**, 2 `role="tablist"`, and 1 `role="dialog"`.

### Per-surface disposition

| Surface | Stack | Disposition | Why |
|---|---|---|---|
| **jarvis-ui cockpit** | Next 15.5 / React 19 / Tailwind 3.4 / three.js | **Adopt Radix directly** (`radix-ui@1.6.7`, exact pin). Start with `Dialog` and `Tabs` — 18.3 KB gzip. Refactor `DealEditor` + `ScriptPanel` first (the two broken drawers), then the two broken tablists. Keep `DeskSwitch` — it's already correct; don't churn working code. **No shadcn CLI.** | Highest overlay density in the fleet (4 drawers, 3 tablists, 2 of each broken), localhost-only so no CSP constraint, and 170 KB of three.js already shipping makes the bundle argument moot. `clsx` + `tailwind-merge` are already there — the `cn()` helper shadcn would install already exists. |
| **wall-street-os** | Next 15.5.19 / React 19 / next-auth 5 beta | **No change.** Revisit only when a real dialog or tab surface appears. | Zero overlay components today. Adding a UI dependency to a 6-client-component app to solve a problem it doesn't have is pure cost. When it does need a dialog: Radix, not shadcn — this repo's root `middleware.ts` is the next-auth gate and is a supported registry-item write target. |
| **auctus-portal** | Next 15.5 / React 19 / pg | **No change. Do not wire the shadcn CLI here at all.** If an overlay is ever needed, hand-roll it against the `ContactDrawer.tsx` pattern, or use the native `<dialog>` element. | Smallest client bundle, carries client data, magic-link auth in root middleware, and is the surface most likely to want a strict CSP — where Radix's inline `style` attribute (#4461, open 2 years) is a live incompatibility. The security posture argues *against* the dependency here, which is the opposite of the jarvis-ui answer, and that's fine. |
| **Alt. Ego** | vanilla HTML + Capacitor 8.4.1 | **Neither applies. Out of scope.** shadcn and Radix are both React-only; there is no React, no bundler, and no npm UI dep in this repo. | The real Alt. Ego problem is different and larger: 226 `modal` occurrences with 1 `role="dialog"` in a **15,957-line single HTML file**. The correct fix is the platform's own primitives — the native `<dialog>` element (browser-provided focus trap, `::backdrop`, Esc-to-close, top-layer) and the Popover API — plus splitting that file. That is a separate brief and a separate decision. Do not let a React component-library decision leak into it. |

### The actual recommendation

**Take Radix on `jarvis-ui` only, as an exactly-pinned npm dependency, and never wire the shadcn CLI into any repo.**

The mechanics:
1. `npm i --save-exact radix-ui@1.6.7` in `jarvis-ui/apps/web`. Exact pin, no caret — the discipline `wall-street-os` already follows and `jarvis-ui` doesn't.
2. Commit the lockfile; install with `npm ci`. Radix is now covered by `npm audit`/OSV/Dependabot, which copy-in never is.
3. Use `ui.shadcn.com` as a **reading source**: `curl` the registry JSON, read the component, hand-copy the parts you want into a `components/ui/` file you author. Same code, same ownership, **zero CLI, zero registry configured in `components.json`, zero `npx @latest`, zero unvalidated `target`, zero unscripted `npm install`.** The CLI buys convenience and sells the entire §6 surface to buy it. Bad trade at this repo count.
4. If Kenneth ever *does* want the CLI: pin it (`npx shadcn@4.18.0`), first-party registry only, `--dry-run` then `--diff` then read the diff, and route the registry item through ultron the same as a new MCP server. Third-party registries (Aceternity, Magic UI, v0) do not land without an audit — they are remote code-write endpoints with a `target` field.
5. Do **not** roll Radix out to `wall-street-os` or `auctus-portal` on the theory of consistency. Consistency across repos that share no components is a cost, not a benefit — and it is precisely how you end up with the drift problem in §1.

**Kill condition:** if after adopting Radix on `jarvis-ui`, the wrapper components in `components/ui/` have themselves diverged into three inconsistent dialog styles by **2026-11-17** (3 months), or if any Radix primitive lands a P1 in an ultron audit, the adoption failed — the variance problem moved up a layer rather than being solved, and the correct response is to collapse to one hand-rolled drawer component reused everywhere rather than adding more primitives.
**Kill check: 2026-11-17.**

## How this connects to the wiki

- **Strengthens** `[[2026-06-27-npm-electron-install-time-supply-chain]]` — the shadcn CLI's `installWithNpm` runs `npm install` with no `--ignore-scripts`, so a registry item's `dependencies` field is a live lifecycle-script vector. Same brief, new delivery channel: a UI tool.
- **Strengthens** `[[2026-06-24-mcp-npx-supply-chain-integrity]]` — `npx shadcn@latest` is structurally identical to `npx -y <mcp-server>@latest`: re-resolves the CLI's transitive tree on every invocation, no lockfile, and upstream issue #11269 confirms an official Claude skill does exactly this.
- **Strengthens** `[[2026-08-11-child-process-argv-safety-node-powershell-windows]]` — `assertSafeDependencies` + the `--` end-of-options separator in `update-dependencies.ts` is a correct, source-commented implementation of that brief's defense. Worth citing as a positive example, not just a warning.
- **Strengthens** `[[2026-05-31-nextjs-server-client-data-leak-boundary]]` — every Radix primitive ships `"use client"`, so props into a `<Dialog>` cross the RSC serialization seam. Adopting Radix widens the client graph and therefore the surface that brief governs.
- **Strengthens** `[[2026-08-09-version-range-lockfile-node-modules-drift]]` — the CLI's own source comment (#10525) documents that a bare registry dependency name re-resolves to `latest` and overwrites a declared specifier. That is the caret/EOL failure mode arriving through a UI tool.
- **Strengthens** `[[library-drift-governance]]` and `[[spec-code-drift]]` — copy-in components across four repos are exactly monotonic accumulation with no retirement signal and no drift gate. The governance recipe (bounded population, outcome-driven retirement, authoring prior) transfers directly to a `components/ui/` directory.
- **Contradicts** the folk claim that "shadcn is safe because it's just code you own." It is code you own *after* an unvalidated `target` string, an anticipated `middleware.ts` write path, an `envVars` `.env` write, and an unscripted `npm install` have all run. Ownership begins after the risk, not instead of it.
- **New page worth writing:** `[[component-ownership-models]]` — copy-in vs dependency vs hand-rolled as a general engineering tradeoff (patchability, drift, audit coverage, who owns the fix), with the shadcn/Radix case as the founding instance. Applies well beyond UI: it's the same axis as vendored-vs-imported libraries and forked-vs-pinned MCP servers.
- **New page worth writing:** `[[registry-code-write-surface]]` — a remote endpoint that writes executable files into a repo as a distinct supply-chain primitive, sitting between "package install" and "code generation." shadcn registries, Claude Code plugin marketplaces, and `create-*` scaffolders all share the shape.

## Where we're uncertain

- **The `~/` path traversal is source-read, not executed.** I read `update-files.ts:419-421` and confirmed no containment check on that branch. I did not run a PoC. Whether `~/../../x` actually escapes `cwd` in practice depends on `path.join` normalization and any upstream guard I did not find. **The in-project write (including `middleware.ts`) is confirmed; the out-of-project escape is unverified.**
- **`forwardRef` in current shadcn registry items** — I confirmed the v4 `dialog.tsx` is a `"use client"` file importing from `radix-ui`, but did not complete an occurrence count across v4 vs legacy styles. Do not act on "shadcn is forwardRef-free."
- **Bundle numbers are esbuild-measured with React externalized**, not measured through Next 15's build pipeline. Directionally right, not exact. A `next build` on `jarvis-ui` before and after would give the real delta.
- **Version-dated, all as of 2026-08-17:** `shadcn@4.18.0`, `radix-ui@1.6.7`, `@radix-ui/react-dialog@1.1.23`. The CLI ships roughly weekly (4.15.0 → 4.18.0 in 19 days). The `target` guard asymmetry could be fixed next week; re-check before treating this brief as current.
- **The CSP conclusion assumes a strict `style-src`.** If `auctus-portal` never gets a CSP, that argument evaporates and the portal decision rests only on bundle size — which is a weaker reason. Worth checking whether the portal has a CSP today; I did not.
- **OSV coverage is not the same as "no vulnerabilities."** Zero advisories for `shadcn`/`radix-ui` means nothing has been *reported*, and per [[2026-07-15-dependency-supply-chain-lockfile-scanners]] advisory matchers have no reachability analysis anyway.
- **I did not evaluate Base UI, Ark UI, or React Aria** as Radix alternatives. React Aria in particular has stronger documented APG conformance and may be a better fit; that's a real gap in this brief.

## If Kenneth wants to push further

1. **The Alt. Ego overlay question, properly.** A 15,957-line HTML file with 226 `modal` references and one `role="dialog"` is a bigger accessibility and maintainability liability than anything in the React repos, and neither option in this brief touches it. Worth a dedicated dossier on the native `<dialog>` element + Popover API + top-layer semantics — which give browser-provided focus trap and Esc handling with *zero* dependencies, no CSP conflict, and no Capacitor implications. That's the highest-leverage follow-up here.
2. **Radix vs React Aria head-to-head**, scored on documented APG pattern coverage, CSP behavior under a strict `style-src`, and RSC boundary cost. This brief assumed Radix because it's what shadcn wraps, which is a reason to *know about* it, not a reason to pick it.

## Sources

Accessed 2026-08-17. Tiers: **primary** (spec / RFC / source / official docs / registry metadata / measured artifact), **trade**, **scraped**.

1. **shadcn/ui — Docs / Introduction.** https://ui.shadcn.com/docs — "Open Code" distribution model; code copied into repo, not installed as dependency; poses the upstream-update question. Tier: primary (official docs).
2. **shadcn/ui — CLI reference.** https://ui.shadcn.com/docs/cli — `add` accepts "name, url or local path"; `--dry-run`, `--diff`, `--overwrite`, `-y`; `view`, `migrate`, `eject`; all examples use `shadcn@latest`. Tier: primary (official docs).
3. **shadcn registry item, `new-york-v4/dialog`.** https://ui.shadcn.com/r/styles/new-york-v4/dialog.json — `"dependencies": ["radix-ui"]`; file content is a `"use client"` module importing `{ Dialog as DialogPrimitive } from "radix-ui"`. Confirms the accessibility engine stays an npm dep under copy-in. Tier: primary (live registry artifact).
4. **npm registry metadata for `shadcn`.** https://registry.npmjs.org/shadcn — latest `4.18.0` published 2026-08-13T18:49:36Z; 294 versions; 4.15.0→4.18.0 in 19 days. Establishes the CLI is exactly pinnable and ships fast. Tier: primary (registry metadata).
5. **shadcn-ui/ui issue #11269 — "security: pin the skill CLI and remove load-time package execution."** https://github.com/shadcn-ui/ui/issues/11269 — open, filed 2026-07-23; official skill allows `shadcn@latest` + load-time `info --json` package execution before explicit approval. Tier: primary (upstream issue).
6. **shadcn/ui — Registry / Namespaces.** https://ui.shadcn.com/docs/registry/namespace — arbitrary registry URLs in `components.json`; "decentralized," "no central authority"; "The CLI doesn't execute any code from registry resources"; trust model = "you trust what you install." Tier: primary (official docs).
7. **shadcn/ui — registry-item.json schema reference.** https://ui.shadcn.com/docs/registry/registry-item-json — `target` required for `registry:page`/`registry:file`, supports `~` for project root; `dependencies`/`devDependencies` as npm installs; `envVars` writes `.env.local`/`.env`. Tier: primary (official docs).
8. **shadcn-ui/ui issue #9940 — "Add --security option for add command."** https://github.com/shadcn-ui/ui/issues/9940 — open since 2026-03-10; proposes pre-install static scanning for `eval`, `new Function`, `child_process`, prototype pollution, script injection. Unmerged ⇒ no shipped scanning gate. Tier: primary (upstream issue).
9. **OSV.dev vulnerability API.** https://api.osv.dev/v1/query — queried 2026-08-17 for npm `shadcn`, `shadcn-ui`, `@radix-ui/react-dialog`; all returned `{}` (no advisories). Tier: primary (advisory DB).
10. **npm registry metadata + package tarballs, Radix.** https://registry.npmjs.org/radix-ui, /@radix-ui%2freact-dialog, /@radix-ui%2freact-tabs, /@radix-ui%2freact-dropdown-menu — `radix-ui@1.6.7`, `react-dialog@1.1.23`, `react-tabs@1.1.21`, `react-dropdown-menu@2.1.24`, all 2026-07-24; peerDeps include `^19.0`; dialog deps include `aria-hidden@^1.2.4`, `react-remove-scroll@^2.7.2`, `react-focus-scope`, `react-dismissable-layer`; tabs deps include `react-roving-focus`. Tarball extracted: `dist/index.mjs` begins `"use client";`. Tier: primary (registry metadata + extracted artifact).
11. **React 19 release blog.** https://react.dev/blog/2024/12/05/react-19 — "New function components will no longer need `forwardRef`… In future versions we will deprecate and remove `forwardRef`"; ref cleanup functions; `no-implicit-ref-callback-return` codemod. Tier: primary (official docs).
12. **shadcn-ui/ui issue #4461 — CSP nonce / inline style incompatibility.** https://github.com/shadcn-ui/ui/issues/4461 — open since 2024-07-30; affects Toast, Sonner, Tabs, Dialog, Sheet, Command under `style-src` without `unsafe-inline`; browser error notes hashes do not apply to style attributes absent `unsafe-hashes`. Tier: primary (upstream issue + reproduced browser error text).
13. **`react-style-singleton` source (installed artifact).** `node_modules/react-style-singleton/dist/es2015/singleton.js` — `import { getNonce } from 'get-nonce'` … `tag.setAttribute('nonce', nonce)`. Confirms injected `<style>` tags are nonce-able; does not cover inline style attributes. Tier: primary (source read on disk).
14. **Radix Primitives — Accessibility overview.** https://www.radix-ui.com/primitives/docs/overview/accessibility — claims `aria`/`role` attributes, focus management, keyboard navigation per WAI-ARIA authoring practices; explicitly leaves labels to the developer. Tier: primary (official docs).
15. **Radix Primitives — Dialog; W3C WAI-ARIA APG Dialog (Modal) pattern.** https://www.radix-ui.com/primitives/docs/components/dialog and https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal — Radix states it "Adheres to the Dialog WAI-ARIA design pattern"; modal/non-modal, focus trapped, Esc returns focus to trigger, `Title`/`Description` drive screen-reader announcement. Tier: primary (official docs + W3C APG).
16. **shadcn CLI source, `packages/shadcn/src/utils/updaters/update-files.ts` (main branch).** https://raw.githubusercontent.com/shadcn-ui/ui/main/packages/shadcn/src/utils/updaters/update-files.ts — L419-421 unguarded `~/` target join; L469-476 guarded `@alias/` branch; L1112-1133 `_isNext16Middleware` root-middleware detection. Tier: primary (source).
17. **shadcn CLI source, `packages/shadcn/src/utils/updaters/update-dependencies.ts` (main branch).** https://raw.githubusercontent.com/shadcn-ui/ui/main/packages/shadcn/src/utils/updaters/update-dependencies.ts — L199-217 `assertSafeDependencies` argv-injection guard; L255-275 `installWithNpm` with no `--ignore-scripts`; L89-99 comment on bare-name `latest` re-resolution (#10525). Tier: primary (source).
18. **shadcn registry schema, `packages/shadcn/src/registry/schema.ts` (main branch).** https://raw.githubusercontent.com/shadcn-ui/ui/main/packages/shadcn/src/registry/schema.ts — L106, L112: `target: z.string()` / `z.string().optional()`, no path constraint. Tier: primary (source).
19. **Kenneth's repos, read directly 2026-08-17.** `C:\Users\lionelke\Downloads\JARVIS\jarvis-ui\apps\web` (package.json; `components/network/ContactDrawer.tsx`, `components/network/DeskSwitch.tsx`, `components/network/RunStrip.tsx`, `components/markets/TickerDetail.tsx`, `components/pipeline/DealEditor.tsx`, `components/pipeline/ScriptPanel.tsx`, `components/pipeline/PipelineClient.tsx`); `C:\Users\lionelke\Downloads\wall-street-os`; `C:\Users\lionelke\Downloads\auctus-portal`; `C:\Users\lionelke\Downloads\Alt.-Ego-` (package.json, `alt-ego-app.html`). Tier: primary (source).
20. **Local bundle measurement, 2026-08-17.** esbuild 0.25.0, `--bundle --minify --format=esm`, React/React-DOM/jsx-runtime externalized, gzip via `gzip -c`; `three.module.min.js` measured in-place at `jarvis-ui/node_modules/three/build/`. Tier: primary (measured artifact).

### Triangulation notes

- **"shadcn writes arbitrary files into the project"**: triangulated across [7] (docs: `target` supports `~` for project root), [18] (schema: `target` is unvalidated `z.string()`), and [16] (source: `~/` branch joins onto cwd with no containment check while the `@alias/` branch throws). All three converge; the docs and the schema agree it's by design, and the source shows the guard exists only on one of two branches. The *out-of-project* escape is the one thing none of the three establishes.
- **"the CLI executes code"**: [6] says "The CLI doesn't execute any code from registry resources," [17] shows `npm install` invoked without `--ignore-scripts`, and [5] reports load-time `info --json` package execution in the official skill. These **disagree in emphasis, not in fact** — the CLI does not `eval` registry JSON, and it does hand registry-controlled package names to a package manager that runs lifecycle scripts. The docs' statement is narrowly true and materially incomplete.
- **"Radix supports React 19"**: [10] peerDependency ranges include `^19.0` across four independently-published packages, and [3] shows the first-party shadcn v4 registry shipping against `radix-ui` on React-19 projects. Converges cleanly.
- **"CSP breaks Radix overlays"**: [12] (open upstream issue with reproduced browser error) and [13] (source: nonce support exists for injected `<style>` tags but not for inline style attributes) converge on a *partial* break — the tag is fixable, the attribute is not without `style-src-attr 'unsafe-inline'`. The issue title overstates ("no nonce support"); the source shows the real boundary.
