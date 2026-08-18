---
agent: claude-code-main-session
provenance: authored in a main session on 2026-08-18; the vision agent type was not dispatchable. NOT vision's work.
query: when a JS motion library is actually justified over CSS in Kenneth's React surfaces, and what `motion` costs inside Next 15 App Router + React 19
date: 2026-08-18
mode: concept
domain: frontend-architecture
top_finding: "Ship no animation library. Measured locally (esbuild 0.28.2, React externalized, motion@13.1.0): the full `motion/react` import is 42,460 B gzip and `LazyMotion`+`domMax` is 42,637 B — i.e. LazyMotion saves nothing once you use layout animations, which is the only reason to reach for the library at all. Only `LazyMotion`+`domAnimation` is cheaper at 29,000 B, and it explicitly EXCLUDES layout/FLIP and drag. Against that, all three repos combined animate via 5 `@keyframes` and ~60 Tailwind `transition-*`/`animate-*` utilities — every one of which CSS already does. The decisive fact is accessibility, not bytes: `MotionConfigContext` ships `reducedMotion: \"never\"` as its default (source-read, framer-motion@13.1.0 `dist/es/context/MotionConfigContext.mjs:10`), so motion does NOT honor `prefers-reduced-motion` unless you opt in — and jarvis-ui's global `@media (prefers-reduced-motion: reduce) { * { animation-duration: .01ms !important } }` cannot reach JS-driven inline styles. Adopting motion would silently PUNCH A HOLE in an a11y guarantee the CSS-only stack currently keeps for free."
applies_to: [jarvis, wall-street-os, auctus, general]
connects_to: [2026-08-17-shadcn-radix-vs-handrolled-component-ownership, 2026-08-18-tailwind-v4-migration-css-first-config, library-drift-governance, jarvis, auctus-systems-and-ops]
---

# Motion Library vs CSS in Next 15 + React 19 — the RSC Boundary, the Bundle, and the Reduced-Motion Hole

**Ship no animation library.** Kenneth's three React surfaces animate with 5 `@keyframes` and ~60 Tailwind `transition-*`/`animate-*` utilities; not one of them needs a JS runtime. The library's only genuinely CSS-impossible capability — layout/FLIP animation — costs **42,637 B gzip** via `LazyMotion`+`domMax`, which is *larger* than just importing `motion` wholesale (42,460 B), so the celebrated `LazyMotion` optimization buys nothing for the one job you'd adopt it for. And `motion` defaults to `reducedMotion: "never"`, so it would take a codebase that currently honors `prefers-reduced-motion` globally in one CSS block and make that guarantee conditional on every future author remembering a `<MotionConfig>` wrapper. **The correct exception is narrow: if and when a drag-to-reorder pipeline board or a shared-element route transition is actually specced, adopt `motion` scoped to that one route via `next/dynamic`, exactly as `OrbStageLazy.tsx` already does for three.js — not app-wide.**

`VERIFY:` — separating what was measured/read from what was inferred.

**CONFIRMED (measured on disk, 2026-08-18, esbuild 0.28.2, `--bundle --minify --format=esm`, React/ReactDOM externalized, motion@13.1.0 / framer-motion@13.1.0):**

| Entry | min | gzip -9 | brotli |
|---|---|---|---|
| `motion/react` — `motion` + `AnimatePresence` + `layout` | 128,185 B | **42,460 B** | 38,101 B |
| `LazyMotion` + `domAnimation` + `m` + `AnimatePresence` | 81,415 B | **29,000 B** | 26,389 B |
| `LazyMotion` + `domMax` + `m` + `AnimatePresence` + `layout` | 128,674 B | **42,637 B** | 38,273 B |
| `import * as motion from "motion/react-client"` (one `motion.div`, `layout`) | 123,645 B | **40,648 B** | — |
| `motion/mini` (`animate()`, WAAPI only) | 7,874 B | **3,140 B** | 2,846 B |

**CONFIRMED (source-read, not executed):** `framer-motion@13.1.0` `dist/es/context/MotionConfigContext.mjs:10` sets `reducedMotion: "never"` as the context default. The docs confirm you must opt in via `<MotionConfig reducedMotion="user">`.

**CONFIRMED (source-read):** 65 of 164 ESM modules in `framer-motion/dist/es` carry a leading `"use client"` directive (incl. `components/AnimatePresence/index.mjs`, `components/MotionConfig/index.mjs`, all `animation/hooks/*`). The barrel entries `client.mjs`, `index.mjs`, `m.mjs`, `mini.mjs`, `dom.mjs` do **not**. `motion/dist/es/react-client.mjs` is one line: `export * from 'framer-motion/client';`.

**CONFIRMED (measured on Kenneth's build):** `jarvis-ui/apps/web/.next/static/chunks/9d78c252-*.js` = 685,364 B raw / **169,875 B gzip**, and contains `WebGLRenderer` — this is `three@0.169`. A second chunk `53a21da2-*.js` = 349,898 B raw / 90,945 B gzip contains `ort-wasm` (onnxruntime-web, via `@ricky0123/vad-web`). Both are already `next/dynamic`-split behind `OrbStageLazy.tsx`.

**CONFIRMED (webstatus.dev API, queried 2026-08-18):** View Transitions reached Baseline "newly available" **2025-10-14** (Firefox 144 was last). `@starting-style` Baseline newly available **2024-08-06**. Cross-document view transitions and scroll-driven animations are both Baseline **"limited"** — no Firefox. `prefers-reduced-motion` is Baseline **"widely available"** since 2022-07-15.

**CORRECTED — the brief's premise was wrong:** jarvis-ui does **not** poll at ~300 ms. Grepping every `setInterval` in `app/`, `components/`, `hooks/`, `lib/` yields these intervals and no others: **1000, 4000, 6000, 8000, 10000, 15000, 20000, 30000, 60000, 300000, 600000, 3600000 ms**. The fastest is `Header.tsx:11` (a wall clock, 1 s); the fastest *data* poll is 4 s (`AgentFleetPanel.tsx:48`, `dashboard/DashboardClient.tsx:84`, `dashboard/RollupClient.tsx:101`, `MissionPanel.tsx:36`). The only sub-second timer in the repo is a 220 ms `setTimeout` in `OrbitalAgents.tsx:96` (a completion flash). The real 60 fps loop is the R3F canvas (`useFrame`, 14 call sites across `Orb.tsx`, `AgentOrb.tsx`, `AgentNetwork.tsx`, `ConnectionLine.tsx`) — **that** is the frame-budget competitor, not the pollers.

**UNVERIFIED — do not treat as rules:**
- The measured numbers are **esbuild with React externalized, not Next's webpack pipeline**. Next's output will differ (shared chunking, its own minifier, module concatenation). Same caveat the companion Radix brief carries.
- Whether a Next 15 **Server** Component can import `motion/react-client` *without* itself becoming a client component. The docs recommend it; the barrel has no leading `"use client"` and re-exports from modules that do. I did not build a Next app to observe the RSC payload. The 40,648 B still lands in the client bundle either way — `react-client` reduces *authoring friction*, not shipped JS.
- Whether motion's WAAPI-backed paths would be affected by a CSS `animation-duration: .01ms !important` override. I reason they are not (WAAPI timing is set in JS, and motion's React renderer writes inline styles per frame), but I did not run a browser test. Treat "the global CSS reduced-motion block does not cover motion" as **high-confidence inference, not observation.**
- No CVE/advisory scan was run against `motion`/`framer-motion`. Repo health only: `motiondivision/motion`, MIT, 33,276 stars, 107 open issues, last push 2026-08-18.

---

## 1. What actually animates today — counted

### `jarvis-ui/apps/web` (Next 15.5 / React 19, 89 `.tsx` files, 70 with `"use client"`)

**Zero animation libraries in `package.json`.** Dependencies relevant to motion: `three@^0.169.0`, `@react-three/fiber@^9.6.1`, `@react-three/postprocessing@^3.0.4`.

Declared motion, exhaustively:

| Where | What | Mechanism |
|---|---|---|
| `tailwind.config.ts` | `ring-spin` (120 s linear infinite), `ring-spin-rev` (90 s) | Tailwind `keyframes`+`animation` |
| `app/globals.css` | `.live-dot` → `@keyframes live-blink` (2.4 s infinite) | CSS keyframes |
| `app/globals.css` | `.agent-link-pulse` → `@keyframes link-fire` (1.1 s infinite, gated on `[data-active="true"]`) | CSS keyframes + data-attribute |
| `app/globals.css` | `@keyframes agent-pulse-soft` (1.4 s infinite), gated on `[data-state="dispatched"]` | CSS keyframes + data-attribute |
| `app/globals.css` | `.agent-sat` / `.agent-sat-label` opacity+scale (600 ms / 280 ms), `.agent-link` opacity 500 ms, `.nw-row` / `.nw-btn` / `.nw-tab` 100 ms | CSS `transition` |
| 27 component files | **54** `transition-*` utilities (38 `transition-colors`, 10 `transition-opacity`, 3 `transition-transform`, 3 `transition-all`) | Tailwind |
| 6 sites | `animate-pulse` ×3 (`pipeline/ScriptPanel.tsx`, `pipeline/KpiStrip.tsx`, `pipeline/ChannelBand.tsx`), `animate-ping` ×1 (`markets/TvGrid.tsx:20`), `animate-ring-spin`/`-rev` ×2 (`CommandCore.tsx`) | Tailwind |
| `components/pipeline/KpiStrip.tsx:21-46` | `useCountUp` — hand-rolled `requestAnimationFrame` cubic ease-out over 450 ms | rAF, ~25 lines |
| `Orb.tsx`, `AgentOrb.tsx`, `AgentNetwork.tsx`, `ConnectionLine.tsx` | 14 `useFrame` call sites — shader-driven orb, agent satellites, connection lines | R3F / three.js |
| `components/OrbitalAgents.tsx:96` | 220 ms `setTimeout` flash reset | timer |

**The single most important architectural fact in this repo already answers the question.** `components/OrbStageLazy.tsx` exists precisely because three.js + onnxruntime on the critical path was unacceptable, and its docstring says so: *"Statically importing it forced that whole bundle onto the home route's critical path. Loading it via `next/dynamic` with `ssr:false` splits it into its own chunk that streams in after first paint."* That is the pattern any motion adoption must follow, and it is already written down in this codebase.

**Notable:** `next.config.ts` sets `reactStrictMode: true` and defines a custom `webpack()` function (a `CopyPlugin` lifting `ort-wasm-*` files). The custom webpack config means this app is on **webpack, not Turbopack**.

### `wall-street-os` (Next 15.5.19 / React 19.0.0, 31 `.tsx`)
Zero animation libraries. **One** keyframe: `fade-up` (`0.4s ease-out both`, opacity + `translateY(6px)`) in `tailwind.config`, used at 9 call sites. Plus `animate-pulse` ×1 and 16 `transition-*` utilities. `app/globals.css` contains a `prefers-reduced-motion` block.

### `auctus-portal` (Next 15 / React 19, 24 `.tsx`)
Zero animation libraries. **Zero** `@keyframes`, **zero** `animate-*`, **one** `transition-colors`. No `prefers-reduced-motion` block anywhere — **this is a live defect, and it is free to fix** (see §5).

**Fleet total: 5 `@keyframes`, ~60 animation utilities, 0 animation libraries, 1 hand-rolled rAF hook, 1 three.js render loop.**

---

## 2. The RSC boundary cost, stated precisely

Next 15's App Router renders every component on the server **unless** the module graph crosses a `"use client"` boundary. The rule that bites:

> `"use client"` marks a **boundary**, not a file. Once a module is on the client side of that boundary, **every module it imports is also on the client side** — transitively, whether or not those modules needed to be. Server-only code cannot be imported past it at all.

`motion` is built on React hooks (`useContext`, `useRef`, `useLayoutEffect`, rAF). Any component rendering `<motion.div>` must be a client component. Concretely, for a page that is otherwise a Server Component:

1. **Nothing that page imports can stay on the server.** In jarvis-ui, all 13 `page.tsx` files (`app/pipeline`, `app/markets`, `app/network`, `app/dash`, `app/learn`, `app/reels`, `app/studio`, `app/train`, `app/interview`, `app/page.tsx`, …) are Server Components today, plus `app/layout.tsx` and 11 presentational components (`BetCard.tsx`, `CalendarCard.tsx`, `CommandCore.tsx`, `HudFrame.tsx`, `dashboard/AgentCard.tsx`, `dashboard/KpiPanel.tsx`, `dashboard/OutboundPanel.tsx`, `pipeline/ChannelBand.tsx`, `pipeline/NeedsLine.tsx`, `pipeline/RoutedChips.tsx`, `pipeline/VerificationDots.tsx`). Adding one `<motion.div>` to `dashboard/KpiPanel.tsx` converts it and everything below it.
2. **Data-fetching secrets stop being safe.** A Server Component may hold API keys and DB handles; a client component may not. jarvis-ui's server pages sit above `googleapis` and route handlers. Motion in a server page is not just a bundle cost, it's a boundary you now have to re-audit.
3. **The hydration bill.** A client component's props are serialized into the RSC flight payload *and* its code is downloaded and hydrated. A Server Component's output is HTML only.
4. **`motion/react-client` is a friction fix, not a size fix.** Per the official installation docs, the App Router options are (a) *"convert the importing file to a client component with the `"use client"` directive"*, or (b) *"to reduce the amount of JS delivered to the client, you can replace the import with `import * as motion from "motion/react-client"`"*. Note the API shape differs: `react-client` exports **pre-bound per-element components** (`div`, `span`, `a`, …) — there is no `motion` namespace export and **no `AnimatePresence`** on that entry. `import { motion, AnimatePresence } from "motion/react-client"` is a hard build error (esbuild: *"No matching export … for import 'motion'"*, observed 2026-08-18). You must write `import * as motion from "motion/react-client"`. Measured cost of that entry with one animated div: **40,648 B gzip** — 1.8 KB less than the full import, not a different order of magnitude.

**Rule for stark:** treat `"use client"` as the unit of cost, not the file. Before adding motion anywhere, ask *"is this module currently on the server side of a boundary?"* If yes, the true cost is the whole subtree, not the 40 KB.

---

## 3. Bundle math, in context

Docs' own claims [1]: full `motion` component *"impossible for bundlers to tree shake … any smaller than 34kb"*; `LazyMotion` + `domAnimation` *"just under 4.6kb for the initial render"* with `domAnimation` a **+15kb** async chunk covering *"animations, variants, exit animations, and tap/hover/focus gestures"*; `domMax` a **+25kb** chunk adding *"pan/drag gestures and layout animations"*; `useAnimate` mini at **2.3kb**.

My measurements are total-shipped-bytes-if-everything-loads, which is the number that matters for a cockpit that stays open all day. Reconciled against the three.js that is **already in this app**:

| Thing | gzip | × vs. `motion/react` |
|---|---|---|
| `motion/mini` (`animate()`, WAAPI) | 3,140 B | 0.07× |
| Radix Dialog + Tabs (companion brief, same method) | 18,314 B | 0.43× |
| `LazyMotion` + `domAnimation` (**no layout, no drag**) | 29,000 B | 0.68× |
| Radix ×5 primitives (companion brief) | 43,240 B | 1.02× |
| **`motion/react` full** | **42,460 B** | 1.00× |
| **`LazyMotion` + `domMax`** | **42,637 B** | **1.004×** |
| `three@0.169` as built in jarvis-ui | 169,875 B | 4.00× |

Three readings:

- **`LazyMotion` is a trap for this use case.** It only pays if you never need layout animations or drag — and layout/FLIP is the *only* thing on the list that CSS cannot do. If you adopt motion for the reason that justifies adopting it, you pay full price plus the complexity of the `m` + `features` indirection. The 4.6 KB headline is the *initial render* before the feature chunk arrives; the total is what a long-open cockpit downloads.
- **Motion is a quarter of the three.js already shipping.** That is the honest framing: it is not catastrophic. But three.js buys the arc-reactor orb, which is the entire visual identity of the cockpit, and it is `next/dynamic`-split behind first paint. Motion would buy fades that `transition-opacity` already does, and — if imported normally — would land on the critical path where three.js deliberately does not.
- **`motion/mini` at 3,140 B is the interesting entry nobody talks about.** It is `animate(element, keyframes, options)` over WAAPI, no React components. If a one-off imperative animation is genuinely needed, this is the cheapest real answer — and it still costs a `"use client"` boundary on its caller.

---

## 4. Where CSS strictly wins, and the decision rule

### CSS handles, with no JS at all
- **`transition`** on any interpolatable property. Compositor-friendly on `opacity`/`transform`. This is 54 of jarvis-ui's ~60 animation utilities.
- **`@keyframes`** loops — the live dot, the ring spin, the link-fire pulse. Indefinite loops driven by JS are strictly worse: they hold the main thread and behave badly when a background tab throttles rAF.
- **Data-attribute-driven state machines.** `globals.css` already does this: `[data-state="dispatched"] .agent-sat-body { animation: agent-pulse-soft … }`, `.agent-link[data-active="true"]`, `.nw-row[aria-selected="true"]`. **This is the same mechanism Radix uses** (see §7).
- **`@starting-style`** — animate an element's *entry* from a defined starting state, including elements entering the top layer (`popover`, `dialog`) and elements newly added to the DOM. Baseline newly available **2024-08-06** (Chrome/Edge 117 in Sept 2023, Safari 17.5 in May 2024, Firefox 129 in Aug 2024). This closes what used to be motion's clearest win: enter animations.
- **`transition-behavior: allow-discrete`** — pairs with `@starting-style` to transition `display` and `overlay`, making exit animations of top-layer elements possible in pure CSS.
- **View Transitions API** (`document.startViewTransition`) — cross-fades and shared-element morphs between two DOM states, browser-computed. Baseline **newly available since 2025-10-14** (Chrome 111 Mar 2023 → Safari 18 Sep 2024 → Firefox 144 Oct 2025). *Real* support caveat: it only became cross-browser ~10 months ago, so an older-Firefox user is a live possibility; and **cross-document** view transitions (`@view-transition`) are Baseline **"limited"** — Chrome 126, Safari 18.2, **no Firefox at all**. Use same-document view transitions behind a `if (document.startViewTransition)` check with a no-op fallback; do not build a route-transition system on cross-document.
- **Scroll-driven animations** (`animation-timeline: scroll()/view()`) — Baseline **"limited"**: Chrome 115 (2023), Safari 26 (2025-09-15), **no Firefox**. Progressive enhancement only. None of Kenneth's surfaces scroll anyway — `globals.css` sets `body { overflow: hidden }` for a single fitted screen.

### Where CSS is genuinely insufficient — the decision rule
Reach for a JS motion library **only** when one of these four is true and the feature is actually specced:

1. **Layout / FLIP.** An element changes position or size because *siblings changed*, and you need it to animate from its old box to its new one. CSS cannot animate a layout it hasn't computed yet. Requires `domMax` (42,637 B). *Not present in any of Kenneth's surfaces today.*
2. **Gesture-driven, position-continuous interaction.** Drag-to-reorder, swipe-to-dismiss, pinch — where the animated value must track a pointer and then hand off to inertia. CSS has no pointer-value binding. *Nearest candidate: drag-to-reorder deals across pipeline stages. `pipeline/PipelineBoard.tsx:221` maps deals into stage columns and `pipeline/PipelineClient.tsx:199` already implements a `moveStage` mutation — today driven by click, which is fine and accessible.*
3. **Interruptible springs.** A value re-targets mid-flight and must carry its current velocity. A CSS transition re-targeted mid-flight restarts from the current *position* with zero velocity, which reads as a stutter under rapid input. Matters for cursor-followers and physical drags; irrelevant for a 150 ms hover color.
4. **Exit animation of an unmounting React element.** React removes the node before CSS can transition it. `AnimatePresence` defers unmount. **But:** for top-layer elements (dialogs, popovers), `@starting-style` + `transition-behavior: allow-discrete` now handles this natively; and for a plain list item, a ~15-line `useState` deferred-unmount hook does it. Only reach for `AnimatePresence` when exits are numerous and coordinated.

**Everything else — fade, slide, scale, color, blur, glow, stagger, marquee, count-up, loop — is CSS or ~25 lines of rAF.** `pipeline/KpiStrip.tsx` already proves the count-up case in this very repo: 25 lines, honors reduced motion, zero dependencies.

### The fast-poll / re-render concern, correctly scoped
The premise as briefed (300 ms) is not in the code; the real floor is 4 s for data and 1 s for the clock. But the *shape* of the concern is right and worth stating as a rule, because it will bite if motion is ever adopted on `/pipeline`:

**Layout animations force a synchronous read of every participating element's box before paint.** With `layout` on N list items, each commit that changes the list triggers N `getBoundingClientRect`-class reads plus N transform writes, on the main thread, inside the commit phase. At a 4 s poll this is invisible. It stops being invisible when (a) N grows past a few dozen, (b) the poll tightens, or (c) it competes with the R3F 60 fps loop — which on the home route it *would*, since `Orb.tsx` + `AgentNetwork.tsx` + `AgentOrb.tsx` + `ConnectionLine.tsx` are already spending the frame budget. **Rule: never put `layout` on a list that re-renders from a timer. If a list must animate reordering, drive it from the user's drag, not from the poll.**

---

## 5. `prefers-reduced-motion` — a hard requirement, and where motion breaks it

### What breaks
Per W3C Understanding SC 2.3.3 [4]: *"The impact of animation on people with vestibular disorders can be quite severe. Triggered reactions include nausea, migraine headaches, and potentially needing bed rest to recover."* Parallax, large-area scale/translate, spinning, and fast zoom are the worst offenders. Note that Kenneth's stated aesthetic — cinematic, dark, glowing, with a spinning arc-reactor ring and an orbiting satellite field — is *exactly* the category that triggers this. Dark grounds also raise the perceived contrast of moving glows.

### The applicable criteria, precisely
- **WCAG 2.2 SC 2.3.3 Animation from Interactions — Level AAA.** Normative text: *"Motion animation triggered by interaction can be disabled, unless the animation is essential to the functionality or the information being conveyed."* Applies to animation the *user's interaction* triggers.
- **WCAG 2.2 SC 2.2.2 Pause, Stop, Hide — Level A.** Applies to animation the page starts *automatically* and that lasts more than five seconds. **This is the one with teeth**, and it is the one jarvis-ui is exposed to: `ring-spin` (`120s linear infinite`), `ring-spin-rev` (`90s`), `live-blink` (`2.4s infinite`), `link-fire` (`1.1s infinite`), `agent-pulse-soft` (`1.4s infinite`), `animate-pulse`, `animate-ping` — all auto-starting, all infinite, all well over five seconds. **Level A, not AAA.**
- `prefers-reduced-motion` itself is Baseline **widely available** since 2022-07-15 (Safari 10.1 shipped it in 2017). There is no support excuse.

### How each approach honors it

| Approach | Honors reduced motion by default? | Mechanism |
|---|---|---|
| CSS `transition` / `@keyframes` | **Yes, in this codebase** | `globals.css` global block: `@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; scroll-behavior: auto !important } }` — one block, covers every current *and future* CSS animation in the app |
| R3F / three.js | **Yes, hand-wired** | `Orb.tsx:465` and `AgentNetwork.tsx:79` both `matchMedia("(prefers-reduced-motion: reduce)")` and skip `useFrame` |
| Hand-rolled rAF | **Yes, hand-wired** | `pipeline/KpiStrip.tsx:26-27` checks `matchMedia` and snaps to the final value |
| **`motion` / framer-motion** | **NO** | `MotionConfigContext` default is `reducedMotion: "never"` (source-read, `dist/es/context/MotionConfigContext.mjs:10`). Docs confirm you must set `<MotionConfig reducedMotion="user">`. Even then it *"automatically disable[s] transform and layout animations, while preserving the animation of other values like opacity and backgroundColor"* — i.e. partial, by design |

**This is the decisive argument, and it outranks the bundle math.** Kenneth's global CSS block is a *structural* guarantee: it applies to CSS animation nobody has written yet, by any author, forever, with no per-site discipline. Motion's is a *procedural* guarantee: it applies only if a `<MotionConfig reducedMotion="user">` wraps the tree, and it silently degrades to nothing the first time someone renders a `<motion.div>` outside that provider. The global CSS `!important` override cannot rescue it, because motion writes inline styles per frame (rAF) or drives WAAPI — neither reads `animation-duration` from the cascade. **Adopting motion converts a guarantee into a convention.** For a cinematic dark UI full of infinite glow loops, that is an accessibility regression, not a polish tradeoff.

**Immediate free win, independent of this decision:** `auctus-portal/app/globals.css` has **no** `prefers-reduced-motion` block. It has almost no animation today, so add the block *now*, while it is a six-line paste and not a retrofit. `wall-street-os` already has one.

---

## 6. React 19 / Next 15 compatibility of `motion`

**The rename:** `framer-motion` was renamed to `motion` (the project moved out from under Framer to `motiondivision/motion`). Both packages are **live and version-locked to each other**: `motion@13.1.0` (published 2026-08-10T13:47:31Z, 441 versions in the registry) declares `"dependencies": { "framer-motion": "^13.1.0", "tslib": "^2.4.0" }`, and `framer-motion@13.1.0` (published 2026-08-10T13:51:31Z) is **not deprecated**. So `motion` is a thin re-export shell over `framer-motion` at the same version. Practical consequence for stark: **`motion` and `framer-motion` are not alternatives to weigh — installing `motion` installs both.** Never install both explicitly; you get two copies and, per issue #3772, two module-registry instances with silent no-ops.

**React support:** `peerDependencies: { "react": "^18.0.0 || ^19.0.0", "react-dom": "^18.0.0 || ^19.0.0" }` on both packages. Docs state *"Motion is only compatible with React versions 18.2 and higher."* React 19 is fully in range. jarvis-ui, wall-street-os and auctus-portal all run React 19 — no peer conflict, no `--legacy-peer-deps`.

**Known open issues that would actually hit these repos** (`motiondivision/motion`, queried via GitHub API 2026-08-18 — repo has 107 open issues total, MIT, last push same day):

| # | Filed | Title | Hits Kenneth? |
|---|---|---|---|
| **#3746** | 2026-06-08 | *AnimatePresence enter/exit tracking broken inside React.StrictMode* | **YES.** `jarvis-ui/apps/web/next.config.ts` sets `reactStrictMode: true`. Exit animations are one of the four reasons to adopt motion at all. |
| #3772 | 2026-07-26 | *`unstable_animateLayout` silently no-ops in Turbopack production builds — two `visualElementStore` instances (motion-plus imports the `motion` barrel)* | Not today — the custom `webpack()` in `next.config.ts` keeps this app on webpack. Would become live on a Turbopack migration. |
| #3787 | 2026-08-06 | *`whileHover`/`whileTap` gesture state gets stuck after Fast Refresh when reordering sibling `motion.div`s* | Dev-experience only, but daily. |
| #3769 | 2026-07-15 | *`useTransform` value desyncs when source is set inside an effect under React 18 Strict Mode* | Adjacent to #3746; same StrictMode family. |
| #3658 | 2026-03-18 | *`useScroll` with `"start"/"end"` offsets broken with `position: sticky` inside a transformed parent since 12.37.0* | No — nothing scrolls (`body { overflow: hidden }`). |

**#3746 is the load-bearing one.** It sits precisely at the intersection of "the feature you'd adopt motion for" (exit animations) and "the config this repo already ships" (`reactStrictMode: true`), and it is open.

---

## 7. Interaction with the Radix decision (companion brief, 2026-08-17)

The vision brief landed on: **adopt Radix directly as a pinned npm dependency; do NOT wire the shadcn CLI.** I am **consistent with it**, and the two decisions reinforce each other rather than merely coexisting.

Radix animates by **setting data attributes** — `data-state="open" | "closed"`, `data-side`, `data-motion` — and expecting *you* to attach CSS. That is exactly the mechanism `globals.css` already uses (`[data-state="dispatched"]`, `[data-active="true"]`, `.nw-row[aria-selected="true"]`, `.nw-note[data-tone="flag"]`). Two consequences:

1. **Radix + CSS keyframes is a complete animation story for overlays**, including the hard case. Radix's `forceMount` + internal `Presence` defers unmount so an exit keyframe on `[data-state="closed"]` runs before removal — that is `AnimatePresence`'s job, already paid for inside a dependency being adopted anyway. And `@starting-style` + `allow-discrete` covers the same ground with zero JS.
2. **Adopting both would be paying twice.** Radix Dialog+Tabs = 18,314 B gzip; adding `motion/react` at 42,460 B on top means **60,774 B gzip of UI-behavior JS** — 36% of the three.js bundle — to animate a modal that Radix's `data-state` plus eight lines of CSS already animates. And every Radix primitive is *already* a `"use client"` boundary, so the RSC cost compounds rather than amortizes.

Both briefs converge on the same principle: **prefer the artifact whose guarantees are structural (a pinned dependency's accessibility engine; a global CSS media block) over the one whose guarantees are procedural (a copied file you now maintain; a provider someone must remember to wrap).**

---

## 8. Recommendation, kill condition, and the honest cost of doing nothing

### Recommendation: DO NOTHING, with two narrow exceptions and one free fix

**Default rule for stark:** do not add `motion`, `framer-motion`, `react-spring`, `gsap`, or `@formkit/auto-animate` to any of Kenneth's React surfaces. Animate with Tailwind `transition-*`, `@keyframes` keyed off `data-*` attributes, `@starting-style` for entry, `transition-behavior: allow-discrete` for top-layer exit, and capability-checked `document.startViewTransition` for state-swap crossfades. When an imperative one-off is genuinely needed, hand-roll rAF the way `pipeline/KpiStrip.tsx` does — ~25 lines, and it already honors reduced motion.

**Exception A — a real drag interaction gets specced.** If drag-to-reorder deals across `PipelineBoard` stages becomes a requirement (not a wish), adopt `motion` **scoped to `/pipeline` only**, loaded via `next/dynamic` exactly as `OrbStageLazy.tsx` loads three.js. Pin the exact version in `package.json` (no caret). Wrap the route in `<MotionConfig reducedMotion="user">` **in the same commit**, and add a grep/lint check that fails if a `motion.`/`m.` element renders outside that provider.

**Exception B — a route or shared-element transition gets specced.** Try `document.startViewTransition` first (Baseline since 2025-10-14, capability-checked with a no-op fallback). It is zero bytes and zero `"use client"` boundaries. Only if it demonstrably fails should motion enter the conversation.

**Do this regardless of the above (cost: ~6 lines plus one browser check):**
1. Add the `prefers-reduced-motion` block to `auctus-portal/app/globals.css`. It currently has none.
2. Audit jarvis-ui's infinite loops against **SC 2.2.2 (Level A)**: `ring-spin`, `ring-spin-rev`, `live-blink`, `link-fire`, `agent-pulse-soft`, `animate-pulse`, `animate-ping` are all auto-starting and >5 s. The global reduced-motion block sets `animation-iteration-count: 1`, which should satisfy the criterion — **verify in a browser with the OS flag on** that the live dot and the reactor ring actually stop, and that nothing which *conveys state* (the dispatched-agent pulse, the firing link) becomes indistinguishable from idle once its animation halts. If state is carried only by motion, that is a separate SC 1.4.1 problem and needs a static token.

### Kill condition — when to revisit this ledger entry
Revisit if **any one** of these becomes true:
1. **A drag or reorder interaction ships to users.** Requirements 2 (gesture) and 3 (springs) both turn true at once; hand-rolling pointer-tracking plus inertia is worse than 42 KB.
2. **More than ~3 hand-rolled deferred-unmount or rAF hooks accumulate in one repo.** Below that, the library is more code than it saves. Above it, you are maintaining a bad private motion library — the [[library-drift-governance]] failure shape, with no retirement signal.
3. **A layout/FLIP requirement appears on a list of more than ~30 items** and the CSS alternative measurably fails a frame-budget check.
4. **motion issue #3746 (StrictMode/AnimatePresence) closes AND `next.config.ts` migrates to Turbopack** — recheck #3772 at that point, since the two-store bug is Turbopack-specific.
5. `@starting-style` + `allow-discrete` regress, or View Transitions loses Baseline status. (Unlikely; both are moving the other way.)

### The "do nothing" option, costed honestly
It is not free. What it actually costs:

- **Enter/exit polish is manual.** Every unmount animation is a `useState` + `setTimeout` dance or a `@starting-style` block. ~15 lines per case, and each one is an opportunity to leak a timer. Today the fleet has zero of these; the cost is zero today and rises linearly with new overlays.
- **No spring physics.** Interruptible, velocity-carrying motion is off the table. For a cockpit at 4 s poll granularity with no drag surface, nothing currently wants it.
- **Layout reflow animations are simply unavailable.** If the pipeline board later wants cards to glide between stages on a status change, that needs FLIP and there is no CSS answer.
- **Consistency risk.** Five `@keyframes` and 54 utilities across three repos with no shared timing token means easing and duration drift. **Mitigate for free:** put `--dur-fast` / `--dur-base` / `--dur-slow` and `--ease-out` in `:root` alongside the color tokens already there, and reference them everywhere. That is a design-token fix, not a library fix, and it is the one real gap "do nothing" leaves open.

Against that: **zero new bytes, zero new `"use client"` boundaries, zero new lockfile surface, zero new upstream-issue exposure, and an accessibility guarantee that stays structural.** For the surfaces as they exist on 2026-08-18, that trade is clearly correct.

---

## Sources

| # | Source | Tier |
|---|---|---|
| 1 | motion.dev — *Reduce bundle size* (`/docs/react-reduce-bundle-size`), fetched 2026-08-18. 34 kb full component; LazyMotion+domAnimation "just under 4.6kb" initial; domAnimation "+15kb"; domMax "+25kb"; useAnimate mini "2.3kb". | **Tier 1 — primary vendor documentation** |
| 2 | motion.dev — *Installation* (`/docs/react-installation`), fetched 2026-08-18. React ≥18.2; App Router guidance; `import * as motion from "motion/react-client"`. | **Tier 1 — primary vendor documentation** |
| 3 | motion.dev — *Accessibility* (`/docs/react-accessibility`), fetched 2026-08-18. `reducedMotion` values `"user" / "always" / "never"`; must be opted into; disables transform+layout, preserves opacity/backgroundColor. | **Tier 1 — primary vendor documentation** |
| 4 | W3C WAI — *Understanding SC 2.3.3 Animation from Interactions* (WCAG 2.2), fetched 2026-08-18. Level AAA; vestibular-disorder impact; relation to SC 2.2.2 (auto-started animation). | **Tier 1 — normative standards body** |
| 5 | **Local measurement**, 2026-08-18: `npm i motion@13.1.0`; esbuild 0.28.2 `--bundle --minify --format=esm --external:react --external:react-dom --external:react/jsx-runtime`; `gzip -9` + node `zlib.brotliCompressSync`. Scratchpad: `…/scratchpad/motionsize/`. | **Tier 1 — first-party measurement (caveat: not Next's webpack pipeline)** |
| 6 | **Source read on disk**, `framer-motion@13.1.0` / `motion@13.1.0`: `dist/es/context/MotionConfigContext.mjs:10` → `reducedMotion: "never"`; 65/164 `dist/es/**.mjs` carry a leading `"use client"`; `motion/dist/es/react-client.mjs` → `export * from 'framer-motion/client'`; `sideEffects: false`; no `react-server` export condition. | **Tier 1 — first-party source read** |
| 7 | webstatus.dev API (WebDX Community Group / Web Platform Dashboard), queried 2026-08-18: `view-transitions` (Baseline newly, low_date 2025-10-14; Chrome 111 / Safari 18 / Firefox 144), `cross-document-view-transitions` (limited; Chrome 126, Safari 18.2, no Firefox), `starting-style` (Baseline newly, 2024-08-06), `scroll-driven-animations` (limited; Chrome 115, Safari 26, no Firefox), `prefers-reduced-motion` (Baseline widely, high_date 2022-07-15). | **Tier 1 — W3C-affiliated authoritative dataset** |
| 8 | npm registry metadata, fetched 2026-08-18: `motion@13.1.0` (2026-08-10T13:47:31Z, 441 versions, deps `framer-motion ^13.1.0` + `tslib ^2.4.0`); `framer-motion@13.1.0` (2026-08-10T13:51:31Z, not deprecated); peers `react ^18.0.0 \|\| ^19.0.0`. | **Tier 1 — primary registry** |
| 9 | GitHub API, `motiondivision/motion`, queried 2026-08-18: open issues #3746, #3769, #3772, #3787, #3658, #2364; repo MIT, 33,276 stars, 107 open issues, last push 2026-08-18T11:26:57Z. | **Tier 2 — upstream issue tracker; unresolved user reports, not vendor-confirmed** |
| 10 | **Kenneth's code**, read 2026-08-18: `jarvis-ui/apps/web/{package.json, next.config.ts, tailwind.config.ts, app/globals.css, components/OrbStageLazy.tsx, components/pipeline/KpiStrip.tsx, components/Heartbeat.tsx, components/OrbitalAgents.tsx, components/pipeline/{PipelineBoard,PipelineClient,DealCard}.tsx}`; `wall-street-os/{package.json, tailwind.config.ts, app/globals.css}`; `auctus-portal/{package.json, app/globals.css}`. Built-chunk sizes measured from `jarvis-ui/apps/web/.next/static/chunks/`. | **Tier 1 — first-party code** |
| 11 | Companion brief: `wiki/raw/agents/vision/2026-08-17-shadcn-radix-vs-handrolled-component-ownership.md` — Radix bundle measurements (Dialog+Tabs 18,314 B gzip; five primitives 43,240 B gzip; three@0.169 170,223 B gzip) and the "adopt Radix, skip the shadcn CLI" verdict. | **Tier 2 — internal prior research (same measurement method, same caveat)** |
