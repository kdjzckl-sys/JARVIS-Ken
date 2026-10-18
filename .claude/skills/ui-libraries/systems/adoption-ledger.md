# Adoption ledger — every library and studied product, one table

> Synthesized 2026-10-18 from the headers and "Use / don't use" sections of every file in `references/` (44 files) plus `SKILL.md` and `areas/learning/ui-libraries/CONTRACT.md`. **No new fetches.** Every cell is traced to the reference named in column 2; `—` means that reference has nothing; `UNVERIFIED` is carried over from the reference. Versions are "as verified" on the date in the cell. Re-verify quarterly, next **2027-01-16**.
>
> **Surfaces** (CONTRACT): **Alt. Ego** = one HTML + CSS + vanilla JS document in Capacitor 8.4.1, iOS floor 15.0, Android minSdk 24, CSS-only motion, no WebGL, no bundler. **Next** = Next.js prod (Auctus portal, PropSignal, WSO; App Router, React 19, TS, Tailwind v4, shadcn). **One-file** = internal cockpits / single HTML tools.
> **Verdict vocabulary:** adopt (vendor at a pin + Ultron audit when it ships in Alt. Ego) · replicate (steal numbers/pattern, write own code) · banned (never, with the reason) · n/a (reference gives no verdict).

---

## 1. The ledger

### 1a. Headless, kits, motion (React-family)

| Name | Ref | Layer | Version (verified) | Status | License (paid tier) | Never copy | Notices to ship | Size cost | Alt. Ego verdict | Next verdict | One-file verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Radix (`radix-ui`) | radix.md | Headless | 1.8.1 (2026-10-16) | active (WorkOS) | MIT | — | — (MIT: not stated) | `react-dialog` 13.2 kB gz via bundlephobia, whole pkg, 15 deps | replicate (layer stack recipe 1, `--content-height` recipe 4; React-only) | adopt (pin `radix-ui`); no Drawer primitive | n/a |
| Base UI (`@base-ui/react`) | base-ui.md | Headless | 1.9.0 (2026-10-16) | active, stable since 2025-12 (MUI) | MIT | — | — | whole root 166.4 kB gz (bundlephobia); per-component UNVERIFIED | replicate (starting/ending-style lifecycle, sheet) | adopt (default shadcn base; Drawer/OTP/Combobox/NumberField) | n/a |
| React Aria / RAC | react-aria.md | Headless | RAC 1.22.1, hooks 3.53.1 (2026-10-16) | active, very (Adobe) | Apache-2.0 | — | — (Apache-2.0: NOTICE not discussed) | whole RAC 279.1 kB gz (bundlephobia); per-component UNVERIFIED | replicate (`press()` semantics, visual-viewport var) | adopt for form-heavy / i18n / WCAG-defensible | n/a |
| Headless UI | headless-ui.md | Headless | 2.2.10 (2026-10-16) | maintenance / fixes-only in practice; nothing since 2026-04-07 | MIT | — | — | whole 63.0 kB gz (bundlephobia) | replicate (`data-closed/enter/leave` contract, menu typeahead) | don't start new prod on it | n/a (prototype only) |
| shadcn/ui | shadcn.md | Kit / registry | CLI 4.22.0 (2026-10-16) | very active (Vercel) | MIT | — | — | — (copy-in; no runtime) | replicate (OKLCH tokens, alpha borders, 3px focus halo; raise to 48px) | adopt (explicit base) | n/a |
| HeroUI | heroui.md | Kit | 3.2.6 (2026-10-16) | active (HeroUI Inc.) | Apache-2.0 since 3.0.3 (npm `package.json` still says MIT); **HeroUI Pro paid** | **HeroUI Pro code** | — | — | replicate (`color-mix` state derivation, `--button-*` vars); don't ship React pkg | viable (RAC-grade a11y as dependency) | n/a |
| Tremor | tremor.md | Kit (dashboards) | npm 3.18.7 legacy, Tailwind v3 / React 18 only (2026-10-16) | copy-paste line in maintenance since Vercel acquisition 2025-01-22; repo quiet ~12 mo | Apache-2.0 (Blocks re-licensed MIT per Vercel) | — | — | — | replicate (tracker geometry, card elevation, 9-hue order) | copy files selectively; **never `@tremor/react`** | n/a |
| coss ui (ex Origin UI) | origin-ui.md | Kit | no version published (UNVERIFIED) (2026-10-16) | **renamed**; Origin/Radix set frozen; coss on Base UI; Cal.com | **MIT only in `apps/origin` + `apps/ui`; rest of repo AGPL-3.0** | **AGPL-3.0 folders** | — | — | replicate (alpha borders, wrapper `:has()` focus ring, loading button); controls 34–36px → 48 | adopt `@coss/ui` primitives in new App Router work; treat `@coss` registry as new supply-chain source (Ultron) | n/a |
| Motion (`motion`) | motion.md | Motion | 14.3.0 (2026-10-16) | very active | MIT; **Motion+ paid** ($399 Solo one-time) | **Motion+ code** | — | — | **banned in prod** (CSS-only motion rule); `motion/three` / `motion/vgpu` banned anywhere near Alt. Ego | adopt (prototypes; `MotionConfig reducedMotion="user"`) | prototype vanilla only (`motion/mini`) |
| GSAP | gsap.md | Motion (timelines) | 3.15.0, `@gsap/react` 2.1.2 (2026-10-17) | active (Webflow) | Webflow "no charge" Standard License: commercial OK, no attribution | **no no-code visual animation builders competing with Webflow** (license bar) | — (no attribution required) | min, not gz: core 72.9 KB, +ScrollTrigger 44.6 KB (~117 KB min) | banned for ordinary UI (use CSS `animation-timeline` + View Transitions behind `@supports`; WebKit floors UNVERIFIED) | adopt in client islands for pinned scrub scenes (Auctus site) | n/a |
| Aceternity UI | aceternity.md | Effects | no npm; shadcn `@aceternity` registry (2026-10-16) | active | **Free tier proprietary, not MIT** (no resale/redistribution as template/library); Pro paid (All-Access $169/yr, $199 lifetime, Team $1,590) | **Pro blocks/templates, GitHub mirrors** | — | — | **banned**: React+Motion; Globe/Canvas/Card Spotlight/Cloud Shader/Dither/Vortex/Wavy/Sparkles are WebGL/canvas | prototypes/marketing: CSS-or-motion-only free components only | n/a |
| Magic UI | magic-ui.md | Effects | no npm; shadcn `@magicui` registry (2026-10-16) | active | MIT; **Pro paid** ($199 lifetime) | **Pro templates/sections** | — | — | replicate numbers (Blur Fade 6px/6px/0.4s, Border Beam 6s); Globe/Particles/Flickering Grid/Icon Cloud/Confetti banned (canvas/WebGL) | adopt (safest premium-feel; prototypes, Auctus) | n/a |
| Sonner | emil-kowalski-libs.md | Micro-lib (toast) | 2.0.8 (2026-10-16) | active | MIT | — | — | — | replicate (stack math, numbers kept) | adopt (prototypes) | n/a |
| Vaul | emil-kowalski-libs.md | Micro-lib (drawer) | 1.1.2 (2026-10-16) | **unmaintained** (README says so; last publish 2024-12-14) | MIT | — | — | — | replicate (release rule v>0.4px/ms or ≥25%) | avoid; shadcn Drawer wraps it (same risk) | n/a |
| cmdk | emil-kowalski-libs.md | Micro-lib (⌘K) | 1.1.1 (2026-10-16) | slow-maintained (no release in 19 mo; repo now `dip/cmdk`) | MIT | — | — | — | replicate (`commandScore`) | adopt (prototypes; shadcn `Command`) | n/a |
| Mantine | mantine.md | Batteries-included kit | `@mantine/core` 9.7.2 (needs React 19.2+) (2026-10-16) | very active | MIT | — | — | — | banned (React-only); steal recipes + size-scale vars | adopt `@mantine/hooks`/`form` in shadcn apps; full kit for new internal tools passing ≥3-surface test; **its MCP server/skills need Ultron audit** | n/a |
| Recharts | recharts.md | Charts | 3.10.1 (avoid 3.0.1 StrictMode bug) (2026-10-16) | active, community-maintained | MIT | — | — | — | n/a (inline SVG recipes) | adopt ≤ a few thousand marks | n/a |
| visx / Observable Plot | recharts.md | Charts (alt) | `@visx/*` 4.0.0, Plot 0.6.17 (no release since 2025-02) (2026-10-16) | visx n/a; Plot stale | MIT (stated for family) | — | — | — | — | visx for custom grammars; Plot for exploration | Plot is the non-React option |
| uPlot | uplot.md | Charts (canvas) | 1.6.32 (2026-10-16) | unreleased ~19 mo on npm, master active | MIT | — | — | **~22 KB min+gz** (21,998 B) + 766 B CSS gz | n/a (canvas needs text fallback; vanilla-native) | high-rate series 10k–100k+ pts | adopt (Kenny terminal, trading-floor sim) |
| Apache ECharts | echarts.md | Charts | 6.1.0 (2026-10-16) | active (ASF) | Apache-2.0 | — | — (Apache-2.0 NOTICE not discussed) | full 396 KB gz; floor 177; finance set 211; +heatmap/sankey 235 | n/a | when the chart *type* is needed (candlestick) | CDN `common` build has no candlestick |
| TanStack Table + Virtual | data-grids.md | Tables | Table 9.3.1, Virtual 3.14.21 (2026-10-17) | active; **v9 broke API** | MIT | — | — | — | n/a | adopt (default); stale v8 snippets | n/a |
| AG Grid | data-grids.md | Tables | 36.2.0 (2026-10-17) | active | Community MIT; **Enterprise commercial $999/dev perpetual (+Charts $1,498)** | **Enterprise modules without a key** | — | Community 386 KB gz; Enterprise 786 KB gz (all-modules ceiling) | n/a | Community ok; Enterprise only for pivot/server-side/xlsx/range | n/a |
| dnd-kit / Pragmatic DnD / React Aria DnD | drag-and-drop.md | Drag and drop | `@dnd-kit/core` 6.3.1, `sortable` 10.0.0, `@dnd-kit/react` 0.5.1 (pre-1.0); Pragmatic 4.0.0; `@react-aria/dnd` 3.12.1 (2026-10-18) | all active | MIT / MIT / Apache-2.0 / Apache-2.0 | — | — | — | replicate (pointer events + handle + Move up/down + keyboard) | `@dnd-kit/react` pinned exact, or Pragmatic for virtualized | the recipe |

### 1b. Framework-agnostic, CSS, web components, mobile

| Name | Ref | Layer | Version (verified) | Status | License (paid tier) | Never copy | Notices to ship | Size cost | Alt. Ego verdict | Next verdict | One-file verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Zag.js vanilla / Ark UI | ark-zag.md | Headless (agnostic) | `@zag-js/core`/`vanilla` 1.46.0; `@ark-ui/react` 5.39.3 (2026-10-16) | active (Chakra Systems) | MIT (every package checked) | — | — | vanilla runtime 6.9 KB gz; +dialog 14.4; +tabs 6.4; +accordion 3.3. Dialog total ~21 KB gz (overcounts: each bundle inlines core) | **adopt** (hard widgets: dialog/menu/select/tabs/toast/pin/steps/tour); style by `data-scope`/`data-part`, never `#id` | viable (Ark) for machines Radix lacks; one behavior engine across Next + Alt. Ego | — |
| Web Awesome | web-awesome.md | Web components | 3.14.0 (2026-10-17); **Shoelace archived** (2.20.1 final) | active (Fonticons) | MIT for 73 components; **Pro** (17 tags incl. combobox, date-picker, data-grid, charts; 8 themes; patterns; Figma kit) subscription | **Pro components/themes/patterns/Figma kit** | MIT (© Fonticons) for vendored `dist-cdn` | dialog alone 47.0 KB gz (unminified); +drawer 48.9; 6 components 74.0; theme+palette 5.0 | **adopt** closed widgets (dialog/drawer/toast/tooltip/select/pickers) with 1ms reduced-motion patch + 48px; load `themes/default.css` only, never `webawesome.css`/`native.css`; block `wa-icon` CDN | — | — |
| Open Props | open-props.md | CSS tokens | 1.7.23 (v2 beta) (2026-10-16) | active, v1 stable; last release 2026-01-31 | MIT | — | MIT | easings 1,532 B gz + shadows 506 B gz; full bundle 7,688 B gz | **adopt** `easings` + `shadows` only, inlined; override shadow color for dark | — | — |
| Pico CSS | pico.md | Classless CSS | 2.1.1 final (2026-10-16) | **archived 2026-10-04**; no more releases | MIT (name/logo excluded) | Pico name/logo | MIT | classless 10.4 KB gz; full 11.7; conditional 12.0 | **banned** (reduced-motion `!important` kills all motion; root bg/font collisions); steal ARIA-as-styling-API | no (archived, global styles) | **adopt** vendored 2.1.1 |
| daisyUI | daisyui.md | Tailwind plugin | 5.7.50 (2026-10-18) | active | MIT; paid add-ons (templates, Charts, Figma library) | paid add-ons | MIT | full CSS 63 kB (codec UNVERIFIED); subset 13.2 kB | **don't adopt**; replicate theme contract (role radius/size vars, `-content` pairing) | don't, use shadcn | fallback to Pico |
| Tailwind v4 | tailwind-v4.md | Styling | 4.3.3 (2026-10-18) | active | MIT | — | — | — | **blocked**: output needs Safari 16.4 vs floor 15.0 (`@property` 16.4, `@layer` 15.4, `color-mix` 16.2); replicate token architecture as plain CSS | adopt (check analytics vs Safari 16.4) | adopt via standalone CLI, committed CSS |
| Floating UI | floating-ui.md | Positioning | `dom` 1.8.0, `react` 0.27.20, `react-dom` 2.1.9 (2026-10-18) | active | MIT (every package) | — | MIT | unpacked 174,208 B; **gz UNVERIFIED** | adopt-candidate, narrowly: vendored `dom`, lazy-imported, only where CSS anchor is absent (iOS < 26) | don't add if Radix/Base UI/Ark present | tier 3 snippet or vendored `dom` |
| Ionic (`@ionic/core`) | ionic.md | Capacitor UI | 9.0.8 (2026-10-17) | active (OutSystems); `v8-lts` 8.8.19 | MIT | — | MIT | `ion-modal`+`ion-content` 38.0 KB gz; +`ion-app` 42.7; initialize 2.4; core.css 2.6 | not as shell; at most `ion-modal` sheet; **v9 floor is iOS 16+ — see Contradictions** | real page stack apps (new Capacitor) | — |
| Konsta UI | konsta-ui.md | Capacitor UI | `konsta` 5.5.0 (2026-10-17) | active | MIT | — | — | — | banned (React, no-build); use as measurement reference | new Capacitor demos in React+TW4 | — |

### 1c. Design systems and tokens

| Name | Ref | Layer | Version (verified) | Status | License (paid tier) | Never copy | Notices to ship | Size cost | Alt. Ego verdict | Next verdict | One-file verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Material 3 | material-3.md | System | color-utilities 0.4.0; Compose tokens v0_103 (2026-10-16) | spec alive; **`@material/web` maintenance mode** | Apache-2.0 (color-utilities UNVERIFIED, assumed) | Don't install `@material/web` or MUI for the look | — | — | replicate selectively (dark ladder, state layers, spring split, 48dp); not TonalSpot accents | tokens for dense dashboards | tokens |
| Vercel Geist | geist.md | System | `geist` font 1.8.1 (2026-10-16) | docs public; `@vercel/geistcn` **404 on npm** | Fonts SIL OFL-1.1; components n/a | `@vercel/geistcn` dependency; no published color values (CSS is self-authored) | OFL-1.1 if the font ships | — | replicate architecture only (step = role) | marketing selectively | **highest ROI** (cockpits) |
| IBM Carbon | carbon.md | System | `@carbon/react` 1.118.0, `themes` 11.83.0 (2026-10-16) | active | Apache-2.0 | — | — | — | replicate (`--layer`, lg48) only; flat gray-blue erases brand | tokens, not package | **steal tokens** (dash, /os, WSO) |
| Fluent 2 | fluent-2.md | System | `react-components` 9.74.9, tokens 1.0.0-alpha.24 (2026-10-16) | active | MIT | — | — | — | replicate 3 things (shadow formula, focus ring, acrylic fallback); raise to 48 | tokens for dashboards; package only for Teams/M365 | tokens |
| Design tokens (DTCG + Style Dictionary) | design-tokens.md | Pipeline | DTCG 2025.10; `style-dictionary` 5.7.0 (Node ≥22) (2026-10-18) | spec not a W3C Standard; SD config **not run** (UNVERIFIED) | Apache-2.0 (SD) | — | — | build-time only | use the **output** (`tokens.css`), never ship SD | adopt (pin 5.7.0) | don't |
| Radix Colors | radix-colors.md | Color scales | `@radix-ui/colors` 3.0.0 (2026-10-18) | activity cadence UNVERIFIED; generator moved to new line (UNVERIFIED where) | MIT | — | — | 0 runtime deps | replicate 12-role contract; `--w-accent: var(--w-9)`, text on fill `#0B0B12` | adopt freely or rely on shadcn OKLCH | copy one gray + one accent hex block |

### 1d. Icons

| Name | Ref | Layer | Version (verified) | Status | License | Never copy | Notices to ship | Size cost | Alt. Ego verdict | Next verdict | One-file verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Lucide | icons.md | Icons | `lucide-react`/`lucide-static` 1.59.0 (2026-10-17) | active | **ISC (© Lucide) + MIT (© Cole Bemis) for Feather-derived icons** | — | **both ISC and Feather MIT** | ~245 B/symbol; 40-icon sprite ~10 KB raw (~3–4 KB gz, estimate); font 300 KB (don't) | **adopt** as inline `<symbol>` sprite, stroke re-weighted per world | default (shadcn) | sprite |
| Phosphor | icons.md | Icons | `@phosphor-icons/react` 2.1.10 (2026-10-17) | active | MIT (© Phosphor Icons) | — | MIT | ~3× symbols for weights | optional (weight ladder / duotone) | add to `optimizePackageImports` | — |
| Tabler | icons.md | Icons | 3.49.0 (2026-10-17) | active | MIT (© Paweł Kuna) | — | MIT | — | overflow set (same 24/2px) | overflow | sprite pipeline |
| Heroicons | icons.md | Icons | 2.2.0 (2026-10-17) | active | MIT (© Tailwind Labs) | — | MIT | — | avoid (324 icons; 1.5 stroke clashes) | only in Tailwind UI screens | — |
| Material Symbols | icons.md | Icons | `material-symbols` 0.48.0 (2026-10-17) | — | Apache-2.0 | — | Apache-2.0 | font 4 MB (don't) | banned as font | only in M3-styled apps | — |

### 1e. Studied products and platform layer (no package)

| Name | Ref | Layer | Verified | Status | License | Never copy | Notices | Size | Alt. Ego verdict | Next verdict | One-file verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Linear | linear.md | Studied product | 2026-10-16 (marketing-site CSS, not the app) | no public design system | n/a | indigo, wordmark, Berkeley Mono / Tiempos | — | — | replicate theme generator (3-input LCH) + instant-in/0.15s-out; skip keyboard layer on touch | patterns | keyboard grammar |
| Raycast | raycast.md | Studied product | `@raycast/api` 2.8.2, 2026-10-16 | n/a | n/a (API MIT per header) | brand assets | — | — | replicate search-first, tap = `actions[0]`, bottom-sheet actions | patterns | ActionPanel rule |
| Co-Star | co-star.md | Studied product | 2026-10-18 | no public library; typefaces/grid UNVERIFIED | n/a | fonts, illustrations, logo, copy | — | — | replicate (insight card, "why this", compare-with-consent) | none | none |
| Duolingo | duolingo.md | Studied product | 2026-10-18 | no public library | n/a | green, owl, fonts, names | — | — | replicate (press feel, one-rule counter, "you are here"); never guilt/pay-to-protect/leagues | none (no gamification in finance) | none |
| Stripe | stripe.md | Studied product | 2026-10-18 (docs only; Dashboard UNVERIFIED) | n/a | n/a | logo, blurple, Söhne/Camphor, copied code | — | — | empty-state copy rules, toast ≤30 chars, `onColor()`; no Stripe palette | **use** (Auctus portal pills/empty copy; WSO number formatting) | pill set + view-state order |
| platform-css | platform-css.md | Platform | BCD, 2026-10-18 | n/a | n/a | — | — | 0 | use floor-safe set; no `@layer`, nesting, `light-dark()`, `@scope`, `field-sizing` | evergreen | evergreen |
| platform-forms-input | platform-forms-input.md | Platform | BCD, 2026-10-18 | n/a | n/a | — | — | 0 | native controls; no `showPicker()`, no `navigator.virtualKeyboard` | native first | native |
| platform-motion | platform-motion.md | Platform | BCD 8.1.6, 2026-10-18 | n/a | n/a | — | — | 0 | transforms, WAAPI, `linear()` + bezier fallback, VT behind check; no scroll-driven (iOS 26), no `interpolate-size` | `@starting-style`, VT | 100–150 ms |
| platform-overlays | platform-overlays.md | Platform | BCD 8.1.6, 2026-10-18 | n/a | n/a | — | — | 0 | `<dialog>`/popover only behind fallbacks; floor 15.4 / 17.0 / 26 removes JS | native for simple; shadcn for depth | everything native |

---

## 2. Adopt shortlist for Alt. Ego

**Gate for every item (hub rule 7, CLAUDE.md §6):** vendor into `www/vendor/` at an exact pin, never a runtime CDN, and an **Ultron `/audit`** before it ships. Anything that ships inside the Capacitor bundle is a supply-chain event.

| # | Item | Pin | Scope | Size (gz) |
|---|---|---|---|---|
| 1 | Zag.js vanilla (`ark-zag.md`) | `@zag-js/*` 1.46.0 | dialog/drawer, menu, select/combobox, tabs, accordion, popover, toast, pin input, steps/tour | runtime 6.9 + dialog 14.4 = ~21 KB; +6.4 tabs, +3.3 accordion (each overcounts shared core) |
| 2 | Web Awesome (`web-awesome.md`) | `@awesome.me/webawesome` 3.14.0 `dist-cdn/` | closed widgets: dialog/drawer/toast/tooltip/select/pickers | dialog 47.0; 6-component set 74.0; theme 5.0 (unminified) |
| 3 | Open Props (`open-props.md`) | 1.7.23 | `easings.min.css` + `shadows.min.css` only | 1,532 + 506 B = ~2.0 KB |
| 4 | Lucide sprite (`icons.md`) | `lucide-static` 1.59.0 | ~40 `<symbol>`s, stroke per world | ~10 KB raw, ~3–4 KB gz (estimate in ref) |
| 5 | Floating UI `dom` (`floating-ui.md`) | 1.8.0 | lazy fallback for browsers without CSS anchor (iOS < 26) | gz UNVERIFIED (unpacked 174,208 B); measure with the esbuild one-liner in the ref |
| 6 | Ionic `ion-modal` (`ionic.md`) | 9.0.8 | only if multi-detent drag is a real need | 38.0 KB (42.7 with `ion-app`); **blocked on iOS 15.0 floor, see section 5** |
| 7 | Design-token output (`design-tokens.md`) | `style-dictionary` 5.7.0 build-time | commit generated `tokens.css`; ship no tool | 0 runtime |

**Size budget.**
- **Recommended path (one dialog engine per app, hub rule 6):** Zag (~21) + Open Props (~2.0) + Lucide sprite (~3–4) = **~26–27 KB gz**, Floating UI shared (see below).
- **Ceiling if every item were adopted** (not allowed by rule 6): 21 + 74 + 2.0 + 3.5 + 38.0 = **~138.5 KB gz**, floor-UI size UNVERIFIED and excluded. Treat as an upper bound only; Zag and WA numbers each double-count shared code.

**Shared-dependency fact (floating-ui.md lines 18, 237).** `@zag-js/popper` depends on `@floating-ui/dom ^1.7.6`, so every Zag popover/menu/tooltip/select already bundles Floating UI. **Do not vendor `@floating-ui/dom` a second time** or wrap Zag content in your own `computePosition`; adopting Zag makes tier-2 positioning free. Web Awesome also depends on `@floating-ui/dom` (web-awesome.md line 9; counted in its ~45 KB shared floor). Standalone vendoring (item 5) applies only if neither Zag nor WA is adopted.

---

## 3. License traps (one list)

1. **Aceternity free tier is proprietary, not MIT** (no resale/redistribution as a template or library); Pro paid. Never copy Pro or GitHub mirrors (aceternity.md).
2. **coss ui / Origin UI: MIT only in `apps/origin` and `apps/ui`; everything else in the repo is AGPL-3.0.** Never copy from AGPL folders (origin-ui.md).
3. **HeroUI Pro** is paid and separately licensed (heroui.md). Core is Apache-2.0 since 3.0.3 though npm `package.json` still says MIT.
4. **Motion+** paid ($399 Solo); the core `motion` is MIT. Don't buy for 40-line components (motion.md).
5. **Web Awesome Pro**: 17 tags (combobox, date-picker, data-grid, charts), 8 themes, patterns, Figma kit sit behind a subscription; core 73 components are MIT (web-awesome.md).
6. **GSAP**: free "no charge" license from Webflow, but **barred for no-code visual animation builders** that compete with Webflow (gsap.md).
7. **AG Grid Enterprise**: commercial ($999/dev); importing it into a prod build without a key is a licence breach (data-grids.md).
8. **Magic UI Pro** paid ($199 lifetime); free library MIT (magic-ui.md).
9. **Mantine's MCP server and Claude skills** need an Ultron audit and a pin before install (mantine.md; CLAUDE.md §6).
10. **Lucide**: ISC plus the MIT notice for Feather-derived icons; ship both (icons.md).
11. Not paid but equally off-limits: Geist (`@vercel/geistcn` is not on public npm; no published color values), Linear/Raycast/Co-Star/Duolingo/Stripe brand assets, Pico's name/logo (excluded from MIT).

---

## 4. Perishable status lines

**Changed owner, name or status within the last two years (per references):**

| Entry | Change | Ref |
|---|---|---|
| Radix | now WorkOS-maintained (hub rule 5 flags owner change) | radix.md |
| Tremor | acquired by Vercel 2025-01-22; `@tremor/react` frozen on Tailwind v3 | tremor.md |
| Origin UI | **renamed coss ui** (Cal.com), moved to Base UI, old set frozen | origin-ui.md |
| Shoelace | **archived**; succeeded by Web Awesome (Fonticons) | web-awesome.md |
| Pico CSS | **archived 2026-10-04** (2.1.1 final) | pico.md |
| Vaul | **unmaintained** since 2024-12-14 | emil-kowalski-libs.md |
| cmdk | slow-maintained; repo moved to `dip/cmdk` | emil-kowalski-libs.md |
| Headless UI | fixes-only; nothing since 2026-04-07 | headless-ui.md |
| `@material/web` | maintenance mode pending new maintainers | material-3.md |
| HeroUI | MIT to Apache-2.0 at 3.0.3 (2026-04-17) | heroui.md |
| GSAP | now Webflow-owned; Club plugins folded into the public package; license effective 2025-04-30 | gsap.md |
| TanStack Table | v9 GA 2026-08-04, API break; shadcn docs moved to v9 | data-grids.md |
| Ionic | OutSystems-owned; v9 on 2026-08-19 | ionic.md |
| Base UI | stable 2025-12-11 (MUI) | base-ui.md |
| React Aria | docs moved to react-aria.adobe.com; Sheet new in 1.22.0 | react-aria.md |
| Geist | `@vercel/geistcn` 404 on public npm | geist.md |
| Open Props | v2 in beta; pin exact | open-props.md |
| Radix Colors | maintainer cadence UNVERIFIED; generator moved | radix-colors.md |
| uPlot | npm 19 months behind master | uplot.md |

**Next re-verify: 2027-01-16** (quarterly, hub rule 5). Commands:

```
# version + license for any npm package (batch-able)
curl -s https://registry.npmjs.org/<pkg>/latest      # e.g. @zag-js/vanilla, @awesome.me/webawesome, open-props, lucide-static,
                                                      # @floating-ui/dom, @tanstack/react-table, gsap, @ionic/core, @picocss/pico
# repo status (archived / last push)
gh api repos/<owner>/<repo> --jq '{archived,pushed_at,license:.license.spdx_id}'
# platform features (engine versions vs the iOS 15.0 floor)
python .claude/skills/ui-libraries/tools/bcd.py <feature path>
```

Priority order for the re-check: Zag, Web Awesome, Open Props, Floating UI, Lucide (the shipping adopts), then Pico (archive), Ionic (iOS floor), Tailwind (Safari 16.4 vs floor).

---

## 5. Contradictions found between references

1. **Ionic v9 vs the iOS 15.0 floor (real).** `SKILL.md` and the Alt. Ego adopt-candidate list allow "at most `ion-modal`". But `ionic.md` line 8 records the v9 floor as **Chrome 89+, Safari 16+, iOS 16+** and only checks that Capacitor 8.4.1 clears Capacitor 7+; it never reconciles with CONTRACT's iOS deployment target 15.0. Net: Ionic 9 is **blocked until the floor is ≥ iOS 16**, or Alt. Ego must pin `v8-lts` (8.8.19), whose own floor no reference verified (UNVERIFIED). Resolution needed before item 6 is considered adoptable. (No fetch spent; the contradiction is internal to the two files.)
2. **Zag size: "7–15 KB gz per machine" (SKILL.md) vs "about 21 KB" (ark-zag.md, web-awesome.md).** 6.9 KB is the vanilla runtime and 14.4 KB is the dialog machine, measured separately; a working dialog is 6.9 + 14.4 = ~21 KB. The hub range reads as total per machine and understates the first adoption by about 6 KB. ark-zag.md also says its numbers overcount.
3. **Count drift.** `SKILL.md` says "thirty-one libraries" and lists 31 map rows; `references/` holds 44 files (adds platform-*, floating-ui, daisyui, tailwind-v4, design-tokens, radix-colors, duolingo, co-star, stripe, drag-and-drop). The hub map table does not list the 13 newer files; this ledger is the only table that does.
4. **Unmeasured but quoted size pairs.** Web Awesome's 47.0 KB is unminified source gzip while Zag's 21 KB is esbuild/esm.sh bundles, so "WA costs roughly 2x" (web-awesome.md line 95) compares unlike builds. Direction holds; ratio is soft.
5. **HeroUI license in two places:** npm `package.json` says MIT, repo LICENSE and release notes say Apache-2.0 since 3.0.3 (heroui.md header). Treat as Apache-2.0.
6. **Tailwind v4 vs Next production:** tailwind-v4.md's output needs Safari 16.4 while platform-overlays/hub treat Next as evergreen. Not a contradiction for desktop, but the "adopt" cell is conditional on each product's analytics (stated in tailwind-v4.md).
