---
agent: claude-code-main-session
provenance: authored in a main session on 2026-08-18; the vision agent type was not dispatchable. NOT vision's work.
query: every Next.js surface Kenneth owns is pinned on Tailwind 3.4.x and v4 is a rewrite — should jarvis-ui/apps/web, wall-street-os, and auctus-portal migrate, when, and what actually breaks
date: 2026-08-18
mode: dossier
domain: stack-internals
top_finding: Do not migrate any of the three. The config surface these repos would be paying to convert is mostly dead code — auctus-portal uses ZERO of its 14 configured theme colors as utilities (it styles entirely through 119 `[var(--x)]` arbitrary values and a plain-CSS kit), and jarvis-ui uses 5 of its 12. The real cost is not the config, it is that v4 emits native cascade layers (`@layer theme, base, components, utilities;`) while jarvis-ui and auctus-portal keep 538 and 165 lines of UNLAYERED CSS in globals.css respectively — unlayered CSS outranks every layered utility, so the override relationship between their hand-written kit and Tailwind utilities silently inverts, and `npx @tailwindcss/upgrade` cannot detect or fix that. wall-street-os is the only surface already immune (its whole globals.css lives inside `@layer base`/`@layer components`), which makes it the rehearsal candidate if Kenneth ever wants one. Radix goes first regardless: Radix is headless and ships zero Tailwind classes, so the two decisions are independent and the Tailwind migration buys no ordering benefit.
applies_to: [jarvis, wall-street-os, auctus, general]
connects_to: [2026-08-17-shadcn-radix-vs-handrolled-component-ownership, 2026-08-09-version-range-lockfile-node-modules-drift, 2026-06-24-mcp-npx-supply-chain-integrity, library-drift-governance, spec-code-drift]
---

# Tailwind v4 vs the Fleet's Pinned 3.4.x

## Answer

**Do not migrate any of the three surfaces. Not now, and for `auctus-portal` possibly not ever.** The measurable benefit of v4 on repos of 24–89 `.tsx` files is a build that goes from fast to slightly faster; the measurable cost is a cascade-layer reordering that `npx @tailwindcss/upgrade` demonstrably cannot see, applied to two codebases whose entire visual identity lives in hand-written unlayered CSS. **Adopt Radix first**, exactly as the companion brief concluded — Radix is unstyled and version-independent of Tailwind, so it does not wait on this. **If and when Kenneth wants a v4 rehearsal, run it on `wall-street-os`**, which is the only one of the three that already writes its custom CSS inside `@layer` and therefore cannot be bitten by the one thing the upgrade tool misses.

`VERIFY:`
- **CONFIRMED (official docs, fetched 2026-08-18):** v4 browser floor is **Chrome 111 / Safari 16.4 / Firefox 128** [2]; the upgrade guide says plainly *"If you need to support older browsers, stick with v3.4"* [1]. `npx @tailwindcss/upgrade` requires **Node.js 20+** [1]. Latest `tailwindcss` is **4.3.3**; npm carries a **`v3-lts` dist-tag pointing at `3.4.19`** [8]. `@tailwindcss/upgrade` latest is also **4.3.3** and is a normally-versioned npm package, therefore exactly pinnable [9]. v4 emits **native cascade layers** — the announcement shows `@layer theme, base, components, utilities;` verbatim [7]. `@layer base {}` and `@layer components {}` remain supported and documented in v4 [6], and `@apply` remains a documented directive [5].
- **CONFIRMED (measured on disk, 2026-08-18):** every per-repo count in §3 ("Config surface, measured") and §4 ("Breaking changes, cross-referenced against this code") below — file counts, utility-token counts, bare-`border` sites, `outline-none` sites, `space-y-*` sites, and the fact that **auctus-portal uses none of its 14 configured colors as utilities**.
- **UNVERIFIED — do not treat as a rule:**
  1. *The cascade-layer consequence.* That v4 declares native layers is confirmed [7]. That **unlayered CSS therefore outranks every Tailwind utility** is standard CSS cascade-layer semantics, not a sentence I read in Tailwind's docs, and I did not build either repo to observe it. It is the load-bearing risk in this brief. **Stark must test it before acting on it**, not assume it.
  2. *The v3.4 support window.* Search aggregators (versionlog.com, eosl.date) claim 3.4 is supported until 2027-02-28 [10]. That is **secondary, uncorroborated**, and Tailwind Labs publishes no formal LTS policy I could find. The only hard fact is the `v3-lts` npm dist-tag at 3.4.19 [8]. Do not cite a 3.4 EOL date.
  3. *shadcn `new-york-v4` class vocabulary.* I did not re-fetch the registry item this session. The claim that its reference code uses v4-only class names (`shadow-xs`, `rounded-xs`, `outline-hidden`) is inferred from the v4 rename table [1] plus the style's name, not observed.
  4. *Installing the upgrade tool as a local devDependency* rather than via `npx` is a reasoned §6-compliant recommendation; I did not execute it.

## Mode

**dossier** — a decision file on three specific repos, not a survey of Tailwind v4. The version facts came from tailwindcss.com and the npm registry; every cost figure came from reading and grepping the actual working trees. Ten web calls total, by budget.

---

## 1. What actually changed in v4

Four structural changes, all confirmed from the official upgrade guide and v4 announcement [1][7]:

**CSS-first configuration.** `tailwind.config.js|ts` is replaced by an `@theme { }` block in your stylesheet. Theme variables are namespaced — `--color-*`, `--font-*`, `--text-*`, `--tracking-*`, `--radius-*`, `--shadow-*`, `--blur-*`, `--ease-*`, `--animate-*`, `--breakpoint-*`, `--container-*`, `--spacing-*` — and defining one **both generates the utility class and emits a real CSS custom property in `:root`** [3]. So `--color-brass: #c9a86a` produces `bg-brass`/`text-brass`/`border-brass`/`fill-brass` *and* `var(--color-brass)`. `@keyframes` can live inside `@theme` paired with an `--animate-*` variable [3]. Namespaces can be wiped with `--color-*: initial` or the whole theme with `--*: initial` [3].

The escape hatch matters more than the feature: **`@config "../../tailwind.config.ts"` still loads a v3-style JS config under v4** [1]. That makes a two-phase migration possible — flip the build first, convert the theme later. `corePlugins`, `safelist`, and `separator` are not supported under `@config` [1]; none of the three repos use them.

**The new engine.** Announcement numbers: full build 378ms → 100ms, incremental-with-new-CSS 44ms → 5ms, incremental-with-no-new-CSS 35ms → 192µs [7]. Real, and irrelevant here: none of these repos is waiting on Tailwind.

**`@import "tailwindcss"` replaces the three `@tailwind` directives** [1]. All three repos open globals.css with the v3 triple. Mechanical, and the tool does it.

**Automatic content detection replaces `content:` globs.** v4 scans the project as plain text and skips: files in `.gitignore`, `node_modules`, binary files, CSS files, and lockfiles [4][7]. `@source`, `@source not`, `@source inline(...)`, and `@import "tailwindcss" source(...)` cover what heuristics miss [4]. All three repos have narrow, boring globs (`./app`, `./components`, plus one of `./hooks`+`./config`, `./config`, `./lib`) that automatic detection subsumes. The one caveat worth knowing: **anything in `.gitignore` is not scanned**, so generated or ignored source that emits classes needs an explicit `@source` [4].

## 2. The browser support floor — the hard gate

> **Chrome 111** (March 2023), **Safari 16.4** (March 2023), **Firefox 128** (July 2024) [2].
>
> *"If you need to support older browsers, stick with v3.4 until your browser support requirements change."* [1]

**Firefox 128 is the binding constraint** — July 2024 is recent enough that a real-world visitor population will have a tail below it. The floor exists because v4's core is built on `@property` registered custom properties, `color-mix()`, native cascade layers, and logical properties [7]; these are not progressive enhancements you can decline, they are how the utilities are implemented.

How this lands per surface:

| Surface | Audience | Floor is a gate? |
|---|---|---|
| `jarvis-ui/apps/web` | Kenneth's cockpit, bound to `127.0.0.1` on ports 3001 (`next dev -H 127.0.0.1`, `package.json`) | **No.** One machine, one browser, known version. |
| `wall-street-os` | Kenneth's terminal; deployed, `next-auth@5.0.0-beta.32`, `-H 127.0.0.1` in dev | **No, probably.** Small known audience. Confirm before acting. |
| `auctus-portal` | **Clients**, magic-link auth, described in its own config comment as *"clients see this surface"* | **Yes — and unresolved.** Kenneth cannot state his clients' browser distribution from anything in the repo. Until he can, the floor is an open risk, not a cleared one. |

The irony this creates is the crux of the brief: **`auctus-portal` is by far the cheapest of the three to migrate technically, and the only one where the browser floor is a genuine unknown.** Cheapest ≠ safest.

## 3. Config surface, measured

A migration's cost is the size of the config surface. So here is the actual surface, not an assumed one.

### `C:\Users\lionelke\Downloads\JARVIS\jarvis-ui\apps\web` — `tailwindcss ^3.4.15`

`tailwind.config.ts` (1,731 B) customizes: 4 content globs; `colors` with `bg.{DEFAULT,raised}`, `accent.{DEFAULT,glow,dim,deep,edge}`, `agent.{mercedes,bmw,aston,ferrari,bugatti}` = **12 color leaves**; `fontFamily.mono`; `letterSpacing.wide2`; **2 keyframes** (`ring-spin`, `ring-spin-rev`) and their 2 `animation` entries. `plugins: []`.

What is actually *used* as a utility, counted across 89 `.tsx` in `app/ components/ hooks/ config/`:

| Token | Uses |
|---|---|
| `tracking-wide2` | 182 |
| `text-accent` | 134 |
| `border-accent` | 15 |
| `font-mono` | 4 |
| `bg-accent` | 2 |
| `text-accent-dim`, `ring-accent`, `border-accent-edge`, `bg-bg-raised`, `animate-ring-spin`, `animate-ring-spin-rev` | 1 each |
| **`agent.*` (all five), `accent.glow`, `accent.deep`, `bg.DEFAULT`** | **0 — dead config** |

**5 of 12 configured colors are live.** The real styling channel is elsewhere: **933 `var(--…)` references inside `.tsx`**, resolving against ~30 custom properties declared in `app/globals.css` — which Tailwind never sees. `@theme` would let those become one system instead of two; that is the single genuine ergonomic win available in this fleet, and it is available in v3 too by just reading the CSS variables from a JS config.

`postcss.config.js`: `tailwindcss` + `autoprefixer`.

### `C:\Users\lionelke\Downloads\wall-street-os` — `tailwindcss 3.4.17` (exact)

`tailwind.config.ts` (2,095 B): 3 content globs; **15 color leaves** (`ink`, `panel`, `panel-2`, `line`, `line-soft`, `gold.{DEFAULT,dim}`, `cyan.{DEFAULT,dim}`, `rose`, `violet`, `text.{DEFAULT,muted,faint}`); `fontFamily.{display,sans,mono}` **all backed by `var(--font-*)` from next/font**; `letterSpacing.tightest`; **`boxShadow.{panel,glow}`**; 1 keyframe + 1 animation (`fade-up`). `plugins: []`.

Usage across 31 `.tsx`: `text-*` 178, `gold` 86, `line` 65, `cyan` 43, `panel` 41, `rose` 18, `violet` 5, `ink` 0 (set as raw CSS in globals.css instead), `font-mono` 27, `font-display` 10, `animate-fade-up` 9, `shadow-glow` 7, `tracking-tightest` 6, `shadow-panel` 1 (+1 via `@apply`).

**This config is genuinely used — it is the densest theme surface in the fleet and the only one that would meaningfully benefit from `@theme`.** It is also the only globals.css written correctly for a layered world: everything sits inside `@layer base` or `@layer components`, and the 7 component classes (`.panel .eyebrow .stat-num .pill .th .td .input`) are built with `@apply`.

`postcss.config.mjs`: `tailwindcss` + `autoprefixer`.

**The v4 gotcha this repo owns alone:** `--font-display: var(--font-display)` in `@theme` creates a variable chain that fails to resolve in nested contexts. The documented fix is `@theme inline { --font-sans: var(--font-inter); }` [3]. WSO uses that exact next/font pattern for three families. The upgrade tool may or may not emit `inline` here — **verify by eye, do not trust the diff.**

### `C:\Users\lionelke\Downloads\auctus-portal` — `tailwindcss ^3.4.17`

`tailwind.config.ts` (1,139 B): 3 content globs; **14 color leaves** (`ink.{DEFAULT,raised,panel,line}`, `brass.{DEFAULT,dim,deep}`, `paper.{DEFAULT,dim,faint}`, `state.{ok,warn,risk,idle}`); `fontFamily.mono`. `plugins: []`.

Usage across 24 `.tsx`:

> **Zero.** Not one `bg-ink`, `text-brass`, `text-paper`, `border-state-*` — nothing. The only live token in the entire config is `font-mono` (7 uses).

The portal styles itself with **119 `[var(--…)]` arbitrary values** (`[var(--paper-faint)]` ×31, `[var(--line)]` ×31, `[var(--paper-dim)]` ×22, `[var(--brass)]` ×11, `[var(--risk)]` ×10 …) resolving against the `:root` block in `app/globals.css`, plus a hand-written plain-CSS kit (`.panel .eyebrow .rule .pill .btn .btn-primary .field .link`). Its own config header says *"Tokens are mirrored in globals.css"* — and in practice **only the mirror is used.** The config file is a 14-color comment.

**Cost of converting auctus's config to `@theme`: near zero, because there is nothing to convert.** Delete it, keep `--font-mono`, done. All 119 `[var(--x)]` classes keep working unchanged — v4 additionally offers the shorthand `text-(--paper-dim)` [6], which is optional, not required.

`postcss.config.js`: `tailwindcss` + `autoprefixer`.

## 4. Breaking changes, cross-referenced against this code

I grepped every v4 breaking change against the three trees rather than reproducing the generic list. Most of the scary items are **not present**.

| v4 change [1] | jarvis-ui | wall-street-os | auctus-portal |
|---|---|---|---|
| Removed deprecated (`bg-opacity-*`, `flex-shrink-*`, `overflow-ellipsis`, `decoration-slice`, …) | **0** | **0** | **0** |
| Default border color `gray-200` → `currentColor` | 28 files use bare `border`; **25 of them set inline `style={{ borderColor }}`** → immune. **3 files exposed** | **0** — every `border` carries an explicit color | **0** — every `border` carries `border-[var(--line)]` |
| `ring` → `ring-3`; ring default 3px→1px, `blue-500`→`currentColor` | `ring-accent` ×1 | 0 | 0 |
| `outline-none` → `outline-hidden` | **29** | 0 | 0 |
| `shadow-sm`→`shadow-xs` / `shadow`→`shadow-sm` etc. | 0 | 0 | 0 |
| `blur-sm` → `blur-xs` | 0 | **1** | 0 |
| `rounded-sm` → `rounded-xs` | **4** | 0 | 0 |
| `space-y-*` selector change | 20 | 33 | 26 |
| `divide-*` selector change | `divide-y` ×2 | `divide-y` ×3, `divide-line-soft` ×3 | `divide-y` ×10 |
| `!important` prefix→suffix, `bg-[--v]`→`bg-(--v)`, `grid-cols-[a,b]`→`[a_b]`, variant stacking order | none found | none found | none found |
| PostCSS `tailwindcss` → `@tailwindcss/postcss`; drop `autoprefixer` | required | required | required |
| `theme()` in CSS → `var(--…)` | 0 in CSS | 0 in CSS | 0 in CSS |

**Four findings worth stark's attention.**

**(a) The default-border-color change is a near-non-event here, and that is a measured result.** The generic migration guides treat this as the scariest v4 change. In this fleet it touches **three files total** — `app/train/page.tsx`, `app/train/TrainClient.tsx`, `components/Orb.tsx` in jarvis-ui. Every other bare-`border` site pairs the utility with an inline `style={{ borderColor: "var(--accent-edge)" }}` (see `components/dashboard/AgentCard.tsx:36-44`, `components/CommandBox.tsx:84-85`), and an inline style wins over the utility either way. WSO and auctus never write a colorless border at all.

**(b) `outline-none` ×29 in jarvis-ui is the a11y-load-bearing rename.** v3's `outline-none` emitted `outline: 2px solid transparent; outline-offset: 2px` — a *transparent* outline that Windows High Contrast / forced-colors mode renders as a real focus ring. v4 renames that behavior to `outline-hidden` and repurposes `outline-none` to mean literally `outline-style: none` [1]. **A half-migrated jarvis-ui silently loses forced-colors focus indication on 29 elements.** The tool renames these; the point is that a hand-migration, or a partially-reverted one, does not.

**(c) `rounded-sm` ×4 and `blur-sm` ×1 are the silent-visual-drift class.** These do not error. `rounded-sm` unmigrated goes 2px → 4px; `blur-sm` unmigrated goes 4px → 8px. Nothing fails. You just get a slightly different UI and no signal.

**(d) `space-y-*` (79 sites fleet-wide) and `divide-*` (15 sites) change selector, not just value.** v3: `> :not([hidden]) ~ :not([hidden])` with `margin-top`. v4: `> :not(:last-child)` with `margin-bottom` [1]. Two real consequences: **conditionally-rendered children** that previously used `hidden` are now spaced anyway, and **reversed flex containers** flip. auctus-portal's 10 `divide-y` list separators are the most likely place to see it.

### The change that matters most, and that no table lists

**v4 declares native cascade layers: `@layer theme, base, components, utilities;` [7].** Under CSS cascade-layer rules, *unlayered* declarations outrank *all* layered ones regardless of specificity or order. That means:

- **`jarvis-ui/apps/web/app/globals.css` — 538 lines, and not a single `@layer`.** `.cmd-panel`, `.nw-row`, `.nw-btn`, `.agent-sat-*`, the global `:focus-visible`, `html, body`. Under v4 every one of these outranks every Tailwind utility. Where a component today writes `className="nw-row bg-something"` expecting the utility to win, it will not.
- **`auctus-portal/app/globals.css` — 165 lines, same story.** `.panel`, `.btn`, `.btn-primary`, `.field`, `.pill`, `html`, `body`, all unlayered.
- **`wall-street-os/app/globals.css` — everything inside `@layer base` / `@layer components`.** Only the trailing `@media (prefers-reduced-motion)` block is unlayered, and it uses `!important`, so it is unaffected. **WSO is structurally immune.**

`npx @tailwindcss/upgrade` rewrites class names and configs. It has no model of *your* CSS's intended override relationships, so it cannot flag this — and nothing errors, so CI cannot either. This is why the "just run the tool" framing is wrong for two of the three repos, and it is the reason the verdict below is what it is.

**Stark: this consequence is reasoned from CSS spec semantics, not read from Tailwind's docs and not observed in a build. Prove it with a two-rule test page before acting on it.**

There is a second-order version of the same problem in jarvis-ui specifically: `globals.css` lines ~330–520 carry a **deliberately measured contrast system** with in-file comments citing ratios (`--nw-dim` "~6.2:1", `--nw-mute` "~4.7:1", and an explicit note that `--text-faint` at 0.36 alpha "lands near 2.9:1 and carried real information, so it is not used here"). That is paid-for accessibility work. Any silent visual drift there destroys it invisibly.

## 5. The upgrade path, and §6

**Command:** `npx @tailwindcss/upgrade`. **Requires Node.js 20+** [1].

**What it automates** [1]: updates dependencies; migrates the JS config into CSS; rewrites template files for the renamed/removed utilities. The docs say it *"automates the entire migration process for most projects."*

**What it demonstrably cannot do.** The guide itself hedges — run on a branch, review the diff carefully, test in the browser, *"may require manual tweaks in complex projects"* [1]. Concretely, against these repos:

- It cannot re-derive the **cascade-layer override relationships** described above. Not a limitation of this tool; there is no signal to read.
- It cannot decide **`@theme` vs `@theme inline`** correctly for WSO's three `var(--font-*)` families — the failure mode is a variable chain that dies in nested contexts [3].
- It cannot verify that jarvis-ui's **933 `var(--…)`** references still resolve, because those are in `.tsx` inline styles, not CSS it parses.
- It cannot tell you your **browser floor is wrong**. That is a business fact about auctus's clients.
- It cannot know that **auctus's 14 configured colors are dead**, so it will faithfully translate all 14 into `@theme` and hand you a config as useless as the one you had, now harder to delete.

**Can it be version-pinned? Yes.** `@tailwindcss/upgrade` is a normally-versioned npm package — `latest` is `4.3.3`, with `next` at `4.0.6` [9] — so `npx @tailwindcss/upgrade@4.3.3` pins it exactly. **CLAUDE.md §6 forbids floating `@latest` in scheduled dispatches**, and the bare `npx @tailwindcss/upgrade` in the official docs resolves `latest`, so **the documented command is not §6-compliant as written.** Two notes:

1. Per [[2026-06-24-mcp-npx-supply-chain-integrity]] and the companion brief's finding on the shadcn CLI, **pinning an `npx` target pins the name, not the bytes** — npx re-resolves the tool's own transitive tree with no lockfile.
2. **Stronger, §6-aligned form (reasoned, not executed):** `npm i -D --save-exact @tailwindcss/upgrade@4.3.3` and run it from `node_modules/.bin`, so it lands in `package-lock.json` with an SRI `integrity` hash and gets `npm audit` coverage. This is the same discipline the companion brief applied to Radix, and it is the same lesson as [[2026-08-09-version-range-lockfile-node-modules-drift]].

**A migration is not a scheduled dispatch anyway** — it is a one-shot human-reviewed operation on a branch. §6's `@latest` rule bites if this ever gets wired into an automated loop. It should not be.

**The de-risked sequence, if it ever runs:** flip the build without touching the theme — `@tailwindcss/postcss` in the PostCSS config, drop `autoprefixer` (all three carry it), swap the three `@tailwind` directives for `@import "tailwindcss"`, and keep the existing `tailwind.config.ts` alive via `@config "../../tailwind.config.ts"` [1]. Convert to `@theme` as a separate, later, reviewable commit. Two small diffs beat one large one.

## 6. Ordering vs Radix

I read the companion brief at `C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\agents\vision\2026-08-17-shadcn-radix-vs-handrolled-component-ownership.md`. Its verdict: *"Take Radix on `jarvis-ui` only, as an exactly-pinned npm dependency, and never wire the shadcn CLI into any repo."*

**I do not contradict it. I reinforce it, and the reinforcement is the ordering answer.**

**Radix ships zero Tailwind classes.** It is headless — focus traps, roving tabindex, dismissable-layer stacks, `aria-hidden` management — with no stylesheet and no opinion about your CSS framework or its version. It therefore has **no dependency on Tailwind 3 vs 4 in either direction.** Migrating Tailwind first buys the Radix work nothing; adopting Radix first costs the Tailwind work nothing. They are independent, and there is no sequencing benefit to be had.

Given independence, ordering falls out of value: **Radix first, easily.** Radix closes a measured correctness gap — the companion brief found two of four jarvis-ui drawer overlays with *"no `role="dialog"`, no focus trap, and no Escape handler at all."* Tailwind v4 closes a 278ms build-time gap on a repo that builds in under a second. One of those is a defect; the other is a preference.

**The one real interaction between the two briefs, and it cuts toward staying on v3.** The companion brief endorses reading shadcn's first-party registry as a copy-by-hand reference, and cites `new-york-v4/dialog.tsx`. **The `v4` in that style name is Tailwind v4.** *(UNVERIFIED — inferred from the v4 rename table [1] and the style name; I did not re-fetch the registry item this session.)* If so, its classes are written in the v4 vocabulary — `shadow-xs`, `rounded-xs`, `outline-hidden`, `size-*` — and pasting them unchanged into a 3.4.x repo yields classes that silently do not exist. **That is an argument for translating while you copy, not an argument for migrating Tailwind.** Stark should verify the class vocabulary of any shadcn snippet before it lands, and translate through the rename table in §4 above. Given the companion brief's conclusion is "write the ~140-line wrapper yourself," this is a small, bounded, one-time translation — not a reason to move a fleet.

## 7. Per-surface verdict

### `jarvis-ui/apps/web` — **DO NOT MIGRATE.** Adopt Radix instead.

Highest cost, lowest payoff. 89 `.tsx`, 29 `outline-none` (a11y-load-bearing), 4 `rounded-sm`, 20 `space-y-*`, 3 exposed bare borders, **538 lines of unlayered CSS whose cascade position changes**, and 933 `var(--…)` references the tool never sees. It buys a faster build on a localhost cockpit and a `@theme` block replacing a 12-color config of which **7 colors are dead**.

The one honest argument *for* it: unifying the 933 `var(--…)` design tokens and the Tailwind theme into one `@theme` system. That is real, and it is also achievable in v3 by having `tailwind.config.ts` read the same CSS variables. Do the cheap version.

**"Not worth it yet," costed honestly:** staying on 3.4.15 costs one caret-ranged dependency drifting inside 3.4.x (`^3.4.15` — worth pinning exactly, per [[2026-08-09-version-range-lockfile-node-modules-drift]], and worth doing *anyway*, regardless of this brief), plus an eventual migration that grows with the codebase. On a cockpit that only Kenneth loads, that is a cheap deferral.

### `wall-street-os` — **DO NOT MIGRATE NOW. It is the rehearsal candidate when one is wanted.**

The counter-intuitive result of the measurement: WSO has the **densest live theme surface** (15 colors, ~440 utility uses, custom shadows, custom font stack) and therefore the most to gain from `@theme` — *and* the **smallest hidden risk**, because its globals.css already lives inside `@layer base`/`@layer components` and is immune to the one thing the tool can't fix. It also has zero bare borders, zero `outline-none`, zero deprecated utilities, and already practices exact pinning (`tailwindcss: "3.4.17"`, `next: "15.5.19"`).

Its total exposure is: 33 `space-y-*`, 6 `divide-*`, 1 `blur-sm`, the PostCSS swap, and the `@theme inline` decision for three next/font families. That is a genuinely small, reviewable diff. **31 `.tsx` files.**

Still not now — there is no problem it solves today. But when Kenneth wants to learn v4 on real code, this is the surface to learn it on, not the cockpit and not the client portal.

### `auctus-portal` — **DO NOT MIGRATE. Cheapest to convert, riskiest to be wrong about.**

Technically trivial: **its entire 14-color theme config is unused**, so there is nothing to translate. Zero renamed utilities, zero bare borders, zero `outline-none`, zero deprecated utilities. Exposure is 26 `space-y-*`, 10 `divide-y`, the PostCSS swap, and 165 lines of unlayered CSS subject to the cascade reorder.

But it is **the only client-facing surface in the fleet**, its own config comment says so, and Kenneth cannot state his clients' browser distribution. **Chrome 111 / Safari 16.4 / Firefox 128 [2] is an unverified assumption on this surface**, and the docs' own advice for that situation is explicit: stick with 3.4 [1].

**Free win available today, no migration required:** delete the dead `theme.extend.colors` block from `tailwind.config.ts` (keep `fontFamily.mono` and the content globs). 14 colors nothing references are exactly the monotonic accumulation [[library-drift-governance]] warns about, and exactly the [[spec-code-drift]] shape — a "spec" (the config's stated palette) that the implementation stopped honoring, with no gate that noticed.

### Kill conditions

Revisit this brief — and only then — when **any one** of these fires:

1. **Tailwind Labs publishes a real 3.4 EOL or ships a security advisory against 3.4.x.** The `v3-lts` dist-tag at `3.4.19` [8] says the line is still maintained today. Watch that tag, not a blog-aggregator date.
2. **A dependency Kenneth actually wants ships v4-only CSS** and cannot be used on 3.4. Copy-by-hand snippets do not count — those get translated.
3. **`auctus-portal` gains real browser analytics** showing ≥99% of client sessions clear Chrome 111 / Safari 16.4 / Firefox 128. Only then is the floor cleared for that surface.
4. **A rehearsal on `wall-street-os` completes clean** — verified in-browser against the pre-migration UI, not just a green build — which converts "v4 migration" from an unknown into a known ~1-hour operation. Then, and only then, re-cost jarvis-ui.

If the recommended path is the one to kill: **abandon "stay on 3.4" the moment (1) fires.** A framework with an EOL and no security patches is a different object from a framework you merely aren't upgrading.

### What to do this week instead

1. `npm i --save-exact tailwindcss@3.4.17` in `jarvis-ui/apps/web` (currently `^3.4.15`) and `auctus-portal` (currently `^3.4.17`). Matches WSO's existing discipline; removes a floating range from two surfaces. Costs minutes.
2. Delete the 14 dead colors from `auctus-portal/tailwind.config.ts`.
3. Do the Radix work in `jarvis-ui`, per the companion brief.
4. Leave Tailwind alone.

---

## Sources

1. **Tailwind CSS v4 Upgrade Guide** — https://tailwindcss.com/docs/upgrade-guide — browser floor statement, `npx @tailwindcss/upgrade` + Node 20 requirement and its caveats, full removed/renamed utility tables, default border color, ring width/color, space-between and divide selector changes, `@tailwindcss/postcss`, `@config`, `@reference`, important-modifier and arbitrary-value syntax changes. Fetched 2026-08-18. Tier: **primary**.
2. **Tailwind CSS Compatibility docs** — https://tailwindcss.com/docs/compatibility — Chrome 111 (Mar 2023) / Safari 16.4 (Mar 2023) / Firefox 128 (Jul 2024); Sass/Less/Stylus incompatibility; CSS-modules discouragement. Fetched 2026-08-18. Tier: **primary**.
3. **Tailwind CSS Theme docs** — https://tailwindcss.com/docs/theme — `@theme` syntax, full namespace table, utility generation, `@keyframes` in `@theme`, `--color-*: initial` / `--*: initial`, `@theme inline`, `:root` emission. Fetched 2026-08-18. Tier: **primary**.
4. **Detecting classes in source files** — https://tailwindcss.com/docs/detecting-classes-in-source-files — automatic detection heuristics, default ignores (`.gitignore`, `node_modules`, binaries, CSS, lockfiles), `@source` / `@source not` / `@source inline` / `source(none)`. Fetched 2026-08-18. Tier: **primary**.
5. **Functions and directives** — https://tailwindcss.com/docs/functions-and-directives — `@apply`, `@utility`, `@custom-variant`, `@variant`, `@reference`, `@source`, `@config`/`@plugin` as compatibility directives. Fetched 2026-08-18. Tier: **primary**.
6. **Adding custom styles** — https://tailwindcss.com/docs/adding-custom-styles — confirms `@layer base {}` / `@layer components {}` remain supported in v4 with examples; `bg-(--var)` CSS-variable shorthand. Fetched 2026-08-18. Tier: **primary**.
7. **Tailwind CSS v4.0 announcement** — https://tailwindcss.com/blog/tailwindcss-v4 — verbatim `@layer theme, base, components, utilities;`; engine benchmarks 378ms→100ms / 44ms→5ms / 35ms→192µs; zero-config content detection rationale; the modern-CSS list (`@property`, `color-mix()`, cascade layers, logical properties, container queries). Fetched 2026-08-18. Tier: **primary**.
8. **npm registry dist-tags, `tailwindcss`** — https://registry.npmjs.org/-/package/tailwindcss/dist-tags — `latest: 4.3.3`, **`v3-lts: 3.4.19`**, `next: 4.0.0`. Fetched 2026-08-18. Tier: **primary** (registry metadata).
9. **npm registry dist-tags, `@tailwindcss/upgrade`** — https://registry.npmjs.org/-/package/@tailwindcss/upgrade/dist-tags — `latest: 4.3.3`, `next: 4.0.6`; establishes the upgrade tool is exactly pinnable. Fetched 2026-08-18. Tier: **primary** (registry metadata).
10. **Version-aggregator search results on Tailwind 3.4 support window** — versionlog.com/tailwind-css/3.4/, eosl.date/eol/product/tailwind-css/ — claim 3.4 supported to 2027-02-28. **Tier: secondary, uncorroborated. Cited only to be discounted — do not use this date.**
11. **The three working trees, read and grepped 2026-08-18** — `C:\Users\lionelke\Downloads\JARVIS\jarvis-ui\apps\web\{tailwind.config.ts,postcss.config.js,package.json,app\globals.css}`; `C:\Users\lionelke\Downloads\wall-street-os\{tailwind.config.ts,postcss.config.mjs,package.json,app\globals.css}`; `C:\Users\lionelke\Downloads\auctus-portal\{tailwind.config.ts,postcss.config.js,package.json,app\globals.css}`. Source of every count in §3 and §4. Tier: **primary** (local source).
12. **Companion brief** — `C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\agents\vision\2026-08-17-shadcn-radix-vs-handrolled-component-ownership.md` — the Radix-direct / no-shadcn-CLI verdict this brief stays consistent with. Tier: **primary** (prior fleet work).
13. **`C:\Users\lionelke\Downloads\JARVIS\CLAUDE.md` §6, "Hard rules"** — *"pin the version (never float `@latest` in scheduled dispatches), prefer official/curated sources, and have ultron audit before it goes live."* Tier: **primary** (repo policy).
