---
name: ui-libraries
description: "Use when choosing, adopting, or replicating a third-party UI/UX library or design system — headless primitives (Radix, Base UI, React Aria, Headless UI), Tailwind kits (shadcn/ui, HeroUI, Tremor, coss ui / Origin UI), motion and effects (Motion / Framer Motion, Aceternity, Magic UI, Sonner, Vaul, cmdk), and reference design systems (Material 3, Vercel Geist, IBM Carbon, Fluent 2), framework-agnostic and CSS-only options (Ark UI / Zag.js vanilla state machines, Open Props tokens, Pico CSS classless), Mantine, charts (Recharts, uPlot, Apache ECharts, visx, Observable Plot), studied products with no public system (Linear, Raycast), vanilla web components (Web Awesome / Shoelace), Capacitor mobile UI (Ionic, Konsta UI), data grids (TanStack Table v9 + Virtual, AG Grid), GSAP, and icon sets (Lucide, Phosphor, Tabler, Heroicons). Each library has a reference with verified version and license, its token and behavior model, and clean-room vanilla recipes for Alt. Ego's no-React, CSS-only app. Keywords: web awesome, shoelace, web components, ionic, ion-modal, konsta, capacitor ui, ios style, material you mobile, tanstack table, data table, data grid, ag grid, virtualization, gsap, scrolltrigger, splittext, icons, lucide, phosphor, tabler icons, heroicons, svg sprite, uplot, echarts, candlestick, time series chart, streaming chart, linear app, linear style, raycast, launcher, keyboard shortcuts, command bar, action panel, oklch theme generator, ark ui, zag, zag.js, vanilla headless, open props, pico css, classless css, mantine, recharts, visx, observable plot, charts library, ui library, component library, design system, shadcn, radix, base ui, react aria, headless ui, heroui, nextui, tremor, origin ui, coss ui, framer motion, motion, aceternity, magic ui, sonner, vaul, cmdk, command palette, toast, bottom sheet, drawer, material 3, material you, geist, carbon, fluent, design tokens, replicate component, which library should I use."
---

# UI Libraries (family hub)

Thirty-one libraries, design systems and studied products (batch 1: 16, batch 2: 5, batch 3: 4, batch 4: 6), each studied once so it can be **adopted**
where the stack allows it and **replicated** where it doesn't. Everything below
is in `references/<file>.md`. Read the one you need. Don't load the whole set.

Lane state, queue and principles: `areas/learning/ui-libraries/`. Apple HIG is
**not** here. Use the `apple-design` family for that.

## Step 1: which surface are you building?

| Surface | Rule | Default picks |
|---|---|---|
| **Alt. Ego production** (single-document HTML/CSS/vanilla JS, Capacitor/WebKit, CSS-only motion, **no WebGL**) | **Replicate by default; two vetted adopts.** No React library can ship here. **Adopt candidates:** `ark-zag` (official `@zag-js/vanilla` adapter, dialog tested working in a single HTML file, ~7–15 KB gz per machine), `web-awesome` (vendored `dist-cdn/`, no import map needed; ~47 KB gz for a dialog; patch reduced-motion + 43px controls), `open-props` (only `easings` + `shadows`, inlined), and at most `ionic`'s `ion-modal` sheet if multi-stop drag is a real need (~38 KB gz, JS motion = one exception to CSS-only). **One dialog engine per app:** Web Awesome for closed widgets (dialog/drawer/toast/tooltip/select/pickers), Zag where your own markup and cinematic CSS must carry it (tabs/accordion/menu/popover). Icons: `icons` (Lucide via a ~10 KB inline `<symbol>` sprite, stroke re-weighted per world). Adopting means **vendoring into `www/vendor/`, never a runtime CDN, plus an Ultron audit first** (new third-party code in a shipping product). Everything else: the "Replicate without the dependency" recipes, re-tinted to the ratified violet/cyan/gold `--w-accent`. | Behavior: `ark-zag` (adopt) or replicate from `headless-ui` (data-closed/enter/leave), `react-aria` (`press()`, visual-viewport var), `base-ui` (starting/ending-style, sheet). Feel: `emil-kowalski-libs` (toast stack, drag sheet, ⌘K), `open-props` springs. Surfaces: `material-3` (state layers, dark surface ladder). Charts: `recharts.md` inline-SVG recipes. |
| **New Capacitor app** (not Alt. Ego: a client mobile app or a native-feeling demo) | Pick by navigation depth. | A few screens in React + Tailwind → `konsta-ui` (set `theme` from `Capacitor.getPlatform()`, or iOS gets Material). Real page stack / swipe-back → `ionic` 9. Brand-first web app → `shadcn`. |
| **Internal one-file tools** (cockpits, reports, single HTML pages) | **Adopt a classless base.** | `pico` 2.1.1, pinned to a local copy. The repo was **archived 2026-10-04**, so this is its final version. Override to `data-theme="dark"`, pin `--pico-font-size`, add a 48px floor. Never put it in Alt. Ego: its reduced-motion rule `!important`-kills all motion. |
| **Prototype** (React + TS + Tailwind v4 + Framer, one dark page) | **Adopt.** | `shadcn` + `motion` (with `MotionConfig reducedMotion="user"`). Effects from `magic-ui` (MIT) before `aceternity` (free tier not MIT). |
| **Next.js production** (Auctus portal, PropSignal, WSO) | **Adopt the primitives, own the styling.** | `shadcn` with an explicit base. Base UI is the default; use Radix when extending an existing Radix codebase, `--base aria` for form-heavy/i18n/date work. |
| **Dense internal dashboards / cockpits** | Borrow **token architecture** and density modes. | `carbon` (layering + table sizes), `fluent-2` (neutral layers, dense tokens), `geist` (step-role scale), `tremor` (copy files for KPI/tracker; never the npm package). **Charts, three tiers:** `recharts` under ~10k marks (shadcn chart wraps it) → `uplot` for high-rate time series, 10k–100k+ points (Kenny's terminal, the trading-floor sim; ~22 KB gz) → `echarts` when you need the chart *type* (candlestick + volume + linked dataZoom, heatmap, sankey; ≥177 KB gz tree-shaken). **Interaction:** `linear` (pick item, then one-letter action; 3-input theme generation; instant-in/0.15s-out hover) and `raycast` (actions[0] = ↵, actions[1] = ⌘↵, shared shortcut table, a footer that teaches the keys). A new operator app needing 3+ of forms/dates/toasts/⌘K/advanced charts → `mantine` (decision rule in its file). **Tables:** `data-grids`. TanStack Table **v9** + Virtual + shadcn by default (deal book, the 1,371-deal pipeline, virtualized not paginated). AG Grid Enterprise ($999/dev) only for pivot, server-side rows, real .xlsx, or range/fill/clipboard. |
| **Marketing / landing** (Auctus site, personal) | One signature effect, not five. | `magic-ui` / `aceternity` free CSS-or-motion effects; `geist` restraint. Scene choreography (pinned scroll scrub, SplitText, timelines across 3+ elements) → `gsap` (free under Webflow's license; **no no-code animation builders**); component-state motion → `motion`. Cross-check `apple-design-web`. Reels: GSAP timelines run deterministically in Remotion via `@remotion/gsap` (no plugins yet). |

## Step 2: the map

| Ref file | Layer | Status (verified 2026-10-16) | License | Steal this |
|---|---|---|---|---|
| `radix.md` | Headless | `radix-ui` 1.8.1, WorkOS, active | MIT | Dismiss-layer stack; `--radix-*-content-height` vars. No Drawer primitive. |
| `base-ui.md` | Headless | `@base-ui/react` 1.9.0, stable since 2025-12, MUI | MIT | Drawer with snap/swipe/keyboard inset; OTP, Combobox, NumberField. shadcn's default base since 2026-07. |
| `react-aria.md` | Headless | RAC 1.22.1 / hooks 3.53.1, Adobe, very active | Apache-2.0 | `press()` semantics (no sticky hover, scroll cancels press); most rigorous ARIA. New Sheet. |
| `headless-ui.md` | Headless | 2.2.10, **fixes-only / maintenance in practice** | MIT | `data-closed/enter/leave` contract. Small, frozen catalog. Don't start new prod on it. |
| `shadcn.md` | Kit | CLI 4.22.0, very active | MIT | OKLCH semantic token set; registry model; 8 styles (Rhea/Mira/Nova dense, Luma/Maia calm, Sera editorial). `cn` is now its own package. |
| `heroui.md` | Kit | 3.2.6 on React Aria | **Apache-2.0 since 3.0.3**; Pro is paid | `color-mix` state derivation from one accent; `--button-*` variant vars. |
| `tremor.md` | Kit (dashboards) | npm 3.18.7 is **Tailwind v3 / React 18 only**; copy-paste line in maintenance since Vercel acquisition | Apache-2.0 | Tracker geometry, card elevation by lightness, 9-hue chart order. Copy files, own them. |
| `origin-ui.md` | Kit | **Renamed coss ui** (Cal.com), now on Base UI; old 600+ Radix set frozen | MIT **only** in `apps/origin` + `apps/ui`; rest of repo is AGPL-3.0 | Alpha borders, wrapper `:has()` focus ring, width-stable loading button, CSS-only timeline fill. Controls are 34–36px: raise to 48. |
| `motion.md` | Motion | `motion` 14.3.0, very active | MIT; Motion+ paid | Explicit springs, `layout`/`layoutId`, AnimatePresence. Port to `linear()` springs, FLIP, `@starting-style`, View Transitions. |
| `aceternity.md` | Effects | Active, shadcn registry, no npm | **Free tier proprietary (not MIT)**; Pro paid | Spotlight, Aurora, Moving Border, Text Generate. Globe/Canvas/Vortex/Sparkles are WebGL/canvas and banned for Alt. Ego. |
| `magic-ui.md` | Effects | Active, shadcn registry | MIT; Pro paid | Blur Fade (6px/6px/0.4s), Border Beam (6s lap), Number Ticker, Marquee. Safest premium-feel adopt. |
| `emil-kowalski-libs.md` | Micro-libs | Sonner 2.0.8 active · **Vaul 1.1.2 unmaintained** · cmdk 1.1.1 slow | MIT | Sonner stack math (14px lift, −0.05 scale, interruptible transitions); Vaul release (v>0.4px/ms or ≥25%, `cubic-bezier(.32,.72,0,1)` 500ms); cmdk `commandScore`. |
| `material-3.md` | System | Tokens from Compose; color utils 0.4.0; **`@material/web` maintenance mode** | Apache-2.0 | State layers (0.08/0.10/0.10/0.16); dark surface-container ladder; springs as CSS curves. Hexes generated, not guessed. |
| `geist.md` | System | Docs public; `@vercel/geistcn` **not on public npm**; `geist` font 1.8.1 | Fonts OFL-1.1 | Step-role scale (100–300 bg, 400–600 border, 700–800 solid, 900–1000 text); Label vs Copy type. **No published color values.** The CSS block is self-authored on Geist names. |
| `carbon.md` | System | v11 · `@carbon/react` 1.118.0 · `@carbon/themes` 11.83.0 | Apache-2.0 | Contextual `--layer` tokens (a nested card steps up one gray on its own; g100 #161616→#262626→#393939→#525252); table rows xs24/sm32/md40/**lg48 default**/xl64; productive easing `cubic-bezier(.2,0,.38,.9)`. g100 accent #4589ff is only 4.52:1 on layer 1. |
| `fluent-2.md` | System | `@fluentui/react-components` 9.74.9 | MIT | Six neutral background layers, 2-layer shadow formula, HCM-safe focus ring. Mica can't be done on the web. Controls 32px: raise to 48. |

| `ark-zag.md` | Headless (framework-agnostic) | `@zag-js/core` + `@zag-js/vanilla` 1.46.0 · `@ark-ui/react` 5.39.3, Chakra Systems, active | MIT | **The only headless lib Alt. Ego can adopt.** Same machines in Next (Ark) and vanilla (Zag) = one behavior engine. Extra machines: Steps, Tour, Pin Input, Rating, Timer. Zag rewrites ids (`dialog:astra:trigger`), so style by `data-scope`/`data-part`, never `#id`. |
| `open-props.md` | CSS tokens | `open-props` 1.7.23 (v2 in beta, so pin exact), active | MIT | `--ease-spring-3` `linear()` spring; parametric 6-layer shadows tinted by one `--shadow-color`. Tokens on `:where(html)` (0 specificity), no `--w-` collisions. **Trap:** shadows only go dark under OS dark mode, so override `--shadow-color/-strength`. |
| `pico.md` | Classless CSS | `@picocss/pico` 2.1.1, **repo archived 2026-10-04 (final)** | MIT (name/logo excluded) | ARIA attributes as the styling API (`aria-invalid`, `aria-busy`, `role=switch`), so state and visuals can't drift. One control-height formula. |
| `mantine.md` | Batteries-included kit | `@mantine/core` 9.7.2, needs React 19.2+, all client components | MIT | `@mantine/form` + Zod v4 `schemaResolver`; `@mantine/hooks` drops into any shadcn app. Controls 36px (ActionIcon 28px): raise globally. Its MCP server and Claude skills need an Ultron audit before install (§6). |
| `recharts.md` | Charts | `recharts` 3.10.1 (avoid 3.0.1 StrictMode bug) · alt: `@visx/*` 4.0.0, `@observablehq/plot` 0.6.17 (no release since 2025-02) | MIT | shadcn `ChartContainer` → scoped `--color-<key>` vars. v3: `var(--chart-1)` not `hsl(var(...))`, and the container needs a height or it renders blank. Form/color choice stays in the built-in `dataviz` skill. |

| `uplot.md` | Charts (canvas) | `uplot` 1.6.32 (2025-03; GitHub master far ahead, so pin and trust the shipped `.d.ts`, not master docs) | MIT | ~22 KB gz, no deps, vanilla-native. Own bench: 166k points cold in 25 ms; streaming 3.6k pts @60fps at 10% CPU (2023, v1.6.24, not re-run). Canvas needs a text/table fallback. |
| `echarts.md` | Charts (canvas/SVG) | `echarts` 6.1.0 (v6 since 2025-07) · `echarts-for-react` 3.0.6 | Apache-2.0 | Chart breadth for finance: candlestick + volume + dataZoom, heatmap, sankey, built-in `aria` + decal, server-side SVG. Measured: full 396 KB gz; floor 177 KB tree-shaken; finance set 211 KB. CDN `common` build has **no candlestick**. |
| `linear.md` | Studied product | no public system; tokens from 48 marketing-site stylesheets + redesign post | n/a, clean-room only (never its indigo, wordmark, Berkeley Mono/Tiempos) | Theme = f(base, accent, contrast) in LCH (replaced 98 vars/theme); hover in 0s / out .15s; depth from ~1–2% lightness steps, shadows off by default; z-ladder (command menu 650 < dialog 700). Tested OKLCH `generateTheme()` + key-sequence layer in the file. |
| `raycast.md` | Studied product | `@raycast/api` 2.8.2; conventions from dev docs + store review | n/a, clean-room only | ActionPanel rule: first action ↵, second ⌘↵ (Form: ⌘↵ / ⌘⇧↵); one shared shortcut table, destructive actions on ⌃ not ⌘; push/pop navigation enforced in store review; loading state, never a "No results" flash. Touch: tap = first action, sheet replaces ⌘K. |

| `web-awesome.md` | Web components | `@awesome.me/webawesome` 3.14.0 · **Shoelace archived** (2.20.1 final) | MIT for 73 components; **Pro** (17 tags incl. combobox, date-picker, data-grid, charts; 8 themes) paid | No-build adopt via vendored `dist-cdn/`. Theme by mapping `--w-accent` onto **semantic** `--wa-color-brand-fill-loud` etc. (overriding the `-50…` scale does nothing). Load `themes/default.css` only, never `webawesome.css`. Dialog/drawer lack reduced-motion → `--show/--hide-duration: 1ms`. |
| `ionic.md` | Capacitor UI | `@ionic/core` **9.0.8** (v9 2026-08-19; needs Capacitor 7+, iOS 16+), OutSystems | MIT | Don't adopt as shell. Steal the safe-area pattern `--ion-safe-area-*: var(--safe-area-inset-*, env(...))` (it does NOT fix the WebView<140 0px bug, it gives you a variable to fill). Back/keyboard events need `ion-app`, so call `@capacitor/app` / `@capacitor/keyboard` directly. |
| `konsta-ui.md` | Capacitor UI (React/Tailwind) | `konsta` 5.5.0 (Tailwind v4 + React 19 since 5.0; 4.x for TW3), active | MIT | Source-measured: iOS navbar 44px (+≥16px top pad), MD 64; tabbar iOS 48/64, MD 56/80; iOS bars float 16px above bottom safe area; iOS list row 52px; inset radius iOS 24 / MD 16; large button 48. Safe areas are 0px without `<App safeAreas>` + `viewport-fit=cover`. |
| `data-grids.md` | Tables | `@tanstack/react-table` **9.3.1** (v9 GA 2026-08-04) · react-virtual 3.14.21 · AG Grid 36.2.0 | MIT; AG Enterprise commercial ($999/dev perpetual, +Charts $1,498) | **v9 broke the API**: `useReactTable`→`useTable`, explicit `tableFeatures`, `sortingFn`→`sortFn`, `pin('left')`→`pin('start')`, so most v8 snippets are stale. shadcn's Data Table docs moved to v9 (verified 2026-10-18), so a fresh shadcn snippet breaks a v8 codebase. A shadcn/Radix Checkbox passes no event, so Shift-range selection needs a native checkbox. Deal-book recipe **type-checks** against v9.3.1. |
| `gsap.md` | Motion (timelines) | `gsap` 3.15.0 (ex-Club plugins now in the public package) · `@gsap/react` 2.1.2 | Webflow "no charge" Standard License: commercial OK, no attribution; **barred: no-code visual animation builders competing with Webflow** | Rule: motion that follows component state → Motion; motion that follows time or scroll position across a scene → GSAP. Remotion: `useGsapTimeline` (deterministic, no plugins/ScrollTrigger). Alt. Ego: CSS `animation-timeline: view()` + View Transitions behind `@supports` (WebKit floors UNVERIFIED). |
| `icons.md` | Icons | lucide-react 1.59.0 (2,159) · Phosphor 2.1.10 (1,512 × 6 weights) · Tabler 3.49.0 (5,184 + 1,054 filled) · Heroicons 2.2.0 (324/set) | Lucide ISC **+ MIT notice for Feather-derived icons (ship both)**; Phosphor/Tabler/Heroicons MIT; Material Symbols Apache-2.0 | Default Lucide everywhere (shadcn's), Tabler as overflow. No-build: inline `<symbol>` sprite + `<use>` (~245 B/icon, ~10 KB for 40), never icon fonts (Lucide font 300 KB, Material Symbols 4 MB). Add `@phosphor-icons/react` and `@heroicons/react/16/solid` to `optimizePackageImports`. |

## Step 3: rules that outrank any single reference

1. **License before code.** Never copy Pro/paid source (Aceternity Pro, Magic UI
   Pro, HeroUI Pro, Motion+), and never copy from coss's AGPL folders. Effects
   reproduced from a paid tier are written clean-room from the visual idea.
2. **`UNVERIFIED` means unverified.** Every reference marks the claims its author
   could not fetch. Don't promote one into code as fact. Geist's color values
   and Fluent's acrylic numbers are self-authored, and their files say so.
3. **48px floor everywhere.** Most kits ship 32–36px controls (Fluent, coss,
   shadcn dense styles). Raising them is part of adopting them. Read
   `webview-ui` for the Capacitor traps.
4. **Desktop Chromium does not verify a recipe.** `linear()`, scroll-driven
   animations, View Transitions and `:has()` need a named WebKit version
   before they ship to Alt. Ego. Recipes were syntax-checked, not run on a device.
5. **A status line is perishable.** Radix, Tremor and Origin UI have each changed
   owner or name in two years. Re-verify the header before recommending a
   dependency (quarterly; next 2027-01-16).
6. **Don't stack primitive libraries.** One of Radix / Base UI / React Aria / Ark per
   app. Two means two focus and dismiss stacks fighting each other. In vanilla, the
   same applies to Web Awesome vs Zag: one dialog engine per app.
7. **An adopt into a packaged app is a supply-chain event.** Anything that ships
   inside Alt. Ego's Capacitor bundle (Zag, Open Props) is vendored at a pinned
   version and passes an Ultron `/audit` first, the same gate as a new MCP
   server (CLAUDE.md §6).
8. **Studied products are learned, never cloned.** Linear and Raycast references
   carry patterns and numbers. A recipe uses its own hue, open-license fonts and
   no brand assets, and nothing should be mistakable for the original.

## Adding a library (the learning loop)

1. Take the top line of `areas/learning/ui-libraries/queue.md`.
2. Write `references/<slug>.md` with these sections: title + `> Verified <date> ·
   version · license · status` · What it is · Setup (Next App Router + Tailwind
   v4) · Token system / behavior · Signature patterns · **Replicate without the
   dependency** (real code, reduced-motion fallback) · Gotchas · Use / don't use
   (per surface above) · Sources (fetched URLs only).
3. Add a row to the map above, and log the run in `areas/learning/ui-libraries/state.md`.
4. When a recipe ships in a real surface, record where it shipped and what broke
   in the lane's `state.md`. That outcome is the evidence. The reference alone is
   only research.
