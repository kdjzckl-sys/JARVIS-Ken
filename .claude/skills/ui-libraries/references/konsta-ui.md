# Konsta UI — Tailwind v4 mobile component kit that renders iOS 26 or Material (2025) look from one component tree
> Verified 2026-10-17 · `konsta` **5.5.0** (npm latest, published 2026-09-28) · **MIT** · by nolimits4web (Swiper/Framework7; personal name not re-checked this run); repo `konstaui/konsta` ~4.27k stars, pushed 2026-10-15, 11 open issues, not archived · roughly monthly minors (5.1.0 May → 5.5.0 Sep 2026) · **Tailwind v4 only** (v5 moved config into `@theme` CSS) · React 19 / Vue / Svelte 5 runes

Version history worth knowing: v4.0.1 was the Tailwind v3 line. **v5.0.0 (2025-08-18)** = Tailwind v4 API, React 19 API, Svelte 5 runes, "iOS 26 and Material Design 2025 look and feel", new `Glass` component, iOS hover highlight, Material "Vibrant" and "Monochrome" color schemes. A `4.0.0-next.1` tag still sits on npm `next`; ignore it. Single dependency: `tailwind-merge ^3.3.1`.

## What it is
- **One component, two skins.** Every component has `ios` and `material` class sets (see `shared/classes/*Classes.js`); the active theme picks one. `theme?: 'ios' | 'material' | 'parent'` on `<App>` / `<KonstaProvider>` (type from `react/types/App.d.ts`). **Default is `'material'`** (App.js source), so set it explicitly. `'parent'` is for nesting inside another framework (the docs ship a "Usage with Ionic" page).
- **Material You is real, not marketing.** The color plugin (`plugin-colors.js`) takes one brand hex (`--color-brand-primary`, default `#007aff`) and generates both iOS tints and a full M3 tonal token set (`md-light-primary`, `md-light-on-primary`, `md-light-primary-container`, `md-light-surface`, `md-light-outline`, ... and `md-dark-*`). Extra brands: any `--color-brand-<name>` becomes a `.k-color-brand-<name>` scope.
- **Structure (React):** `<App theme safeAreas>` → `<Page>` → `<Navbar>` + content (`<Block>`, `<BlockTitle>`, `<List strong inset>` of `<ListItem>`) + `<Tabbar>`/`<Toolbar>` with `<TabbarLink>`. Overlays: `Sheet`, `Popup`, `Dialog`, `Actions`, `Popover`, `Panel`, `Toast`, `Notification`. Inputs: `ListInput`, `Searchbar`, `Toggle`, `Checkbox`, `Radio`, `Range`, `Stepper`, `Segmented`. Also `Messages`/`Messagebar`, `Table`, `Fab`, `Chip`, `Badge`, `Card`, `MenuList`, `Breadcrumbs`, `Glass`, `Preloader`, `Progressbar` (all present in `konsta/react/components/` in 5.5.0).
- **What it is NOT:** no router, no view stack, no native page-transition engine, no native plugin layer. The 5.5.0 component list has no Router/View/Stack component. You bring React Router (or state-driven screens) and Capacitor plugins yourself.
- **Package exports:** `konsta/react`, `konsta/vue`, `konsta/svelte`, `konsta/react/theme.css`, `konsta/config`, `konsta/shared/classes`, `konsta/shared/colors`. The class files are importable, so you can read the exact geometry without running anything.

## Setup (React + Tailwind v4 + Capacitor)
Docs' own install (React page): "We assume you already have a configured project with React and Tailwind CSS", then two steps. The Vite and Capacitor lines around them are standard tooling, not taken from Konsta docs.
```bash
npm create vite@latest myapp -- --template react-ts && cd myapp
npm i -D tailwindcss @tailwindcss/vite        # add tailwindcss() to vite.config plugins
npm i konsta                                   # docs step 1
npm i @capacitor/core && npm i -D @capacitor/cli
npx cap init myapp com.example.myapp --web-dir dist
npm i @capacitor/ios @capacitor/android && npx cap add ios && npx cap add android
```
```css
/* src/index.css (docs step 2) */
@import 'tailwindcss';
@import 'konsta/react/theme.css';
@theme { --color-brand-primary: #6d28d9; }   /* one hex → iOS + M3 palettes */
```
```tsx
import { App, Page, Navbar, List, ListItem, Tabbar, TabbarLink } from 'konsta/react';
import { Capacitor } from '@capacitor/core';
const theme = Capacitor.getPlatform() === 'ios' ? 'ios' : 'material';
export default () => (
  <App theme={theme} safeAreas>
    <Page>
      <Navbar title="Clients" large transparent />
      <List strong inset><ListItem link title="Acme Co" after="Active" /></List>
      <Tabbar labels icons className="left-0 bottom-0 fixed">
        <TabbarLink active label="Home" /><TabbarLink label="Inbox" />
      </Tabbar>
    </Page>
  </App>
);
```
- Material theme needs Roboto on the web (docs give the Google Fonts link, weights 400/500/700). Inside an Android WebView, Roboto is the system font; on a Capacitor build you can skip the font link.
- Add `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">`. Without `viewport-fit=cover`, `env(safe-area-inset-*)` reads 0 on iOS and every safe-area utility collapses (standard WebKit behavior; see the `webview-ui` skill).
- Build loop: `npm run build && npx cap sync`, then `npx cap open ios|android`. Kenneth's lane pins Capacitor 8.4.1. Konsta has no Capacitor peer dependency, so nothing conflicts.

## Measurements worth stealing (read from 5.5.0 source; Tailwind v4 spacing unit = 4px)
| Surface | iOS (`ios:` classes) | Material (`material:` classes) | Source |
|---|---|---|---|
| Navbar bar row | `h-11` = **44px** | `h-16` = **64px** | NavbarClasses `inner` |
| Navbar top padding | `pt-[max(16px,var(--k-safe-area-top))]`, so at least 16px even with no notch | `pt-safe` = exactly the inset | NavbarClasses `base` |
| Navbar bg/blur height | `max(16px,safe-top) + 44px + 16px` (16px of fade below the bar; `backdrop-blur-[2px]` + `mask-b-from-50%`) | full height, `hairline-b` if `outline` | `bg`, `bgBlur` |
| Large title row | `h-13` = 52px, bold | `h-[5.5rem]` = 88px | `titleContainer` |
| Medium title row | `h-11` = 44px, semibold | `h-12` = 48px + `pb-4` | `titleContainer` |
| Subnavbar | `h-14` = 56px (bg calc adds 70px) | `h-14` = 56px | `subnavbar` |
| Navbar side padding | `pl-safe-4 pr-safe-4` = inset + 16px | `pl-safe pr-safe`, left/right slots `mx-1` | `inner` |
| Toolbar / Tabbar row | `h-12` = **48px**; icons+labels `h-16` = **64px**; `gap-4` | `h-14` = **56px**; with icons `h-20` = **80px** | ToolbarClasses `inner` |
| Toolbar bottom/sides | **floating**: `pb-safe-4` = safe-bottom + 16px, `px-safe-4`, centered (`md:w-auto`) | flush: `pb-safe`, `hairline-t` if outline | `base` |
| Toolbar bg/blur height | `safe-bottom + 16 + 64 + 16` (icons+labels) or `+48+` | `h-full` | `bg`, `bgBlur` |
| Tab icon box | `w-7 h-7` = 28×28, label `text-xs` (12px) medium, `py-1` | `w-16 h-8` = **64×32 rounded-full pill** (the M3 active indicator; inactive `scale-x-[0.5] opacity-0`), `gap-1`, `py-2` | TabbarLinkClasses |
| List block | `my-8` (32px) vertical rhythm; inset `ml/mr-safe-4`, `rounded-3xl` = **24px** | inset `rounded-2xl` = **16px** | ListClasses |
| List row | content `ps-safe-4`; inner `py-3` + title `min-h-7` (28px), so **52px min row (derived)**; media `py-2 me-4`; dividers inset (start after media) | inner `py-3`; plain rows get **full-bleed** dividers, media rows inset; menu items `min-h-[3.5rem]` = 56px pill | ListItemClasses |
| Group title | `h-8` = 32px | `h-12` = 48px | ListItemClasses (group) |
| Button small / medium / large | `h-7` 28px / `h-8.5` 34px @15px / `h-12` **48px** @17px semibold | `h-8` 32px / `h-10` **40px** / `h-12` **48px** | ButtonClasses `size` |
| Searchbar | `h-11` = 44px, 17px text, `pl-10.5` (42px) | `h-12` = 48px, `rounded-full`, `ps-12` | SearchbarClasses |
| Toggle track | `h-7 w-16` = 28×64, thumb `w-9.5 h-6` (38×24, a pill thumb), press `scale-[1.4]` | `w-13 h-8` = 52×32, `border-2` | ToggleClasses |
| Card | `rounded-3xl` 24px, `my-4 mx-safe-4` | `rounded-2xl` 16px | CardClasses |
| Dialog | `w-75` = 300px, `rounded-4xl` (32px) | `w-78` = 312px, `max-w-[90%]`, `rounded-[1.75rem]` 28px, `p-6` | DialogClasses |
| Sheet | `rounded-t-4xl` (32px), `left-safe right-safe` | — | SheetClasses |
| FAB | `h-11` 44px `rounded-full`, glass shadow | — | FabClasses |

Other tokens from `styles/`:
- **Fonts:** `--font-ios: -apple-system, SF Pro Text, SF UI Text, system-ui, Helvetica Neue, ...` and `--font-material: Roboto, system-ui, Noto, ...`.
- **Material easing:** `--ease-material-in: cubic-bezier(0, 0.8, 0.34, 1)`, popup `cubic-bezier(0, 1, 0.2, 1)`.
- **iOS glass fill:** light `rgba(255,255,255,0.75)`, dark `rgba(50,50,50,0.5)`, plus layered inset-shadow "specular" stacks (`--shadow-ios-light-glass-thumb`, `-fab`).
- **iOS thumb shadow:** `0 0.5px 4px rgba(0,0,0,.12), 0 6px 13px rgba(0,0,0,.12)`.
- **Hairlines:** a 1px pseudo-element scaled by `scaleY(1 / var(--k-device-pixel-ratio))`. The DPR variable is stepped by `min-resolution` queries from 1.25 to 3dppx. Color is `rgba(0,0,0,.2)` light and `rgba(255,255,255,.15)` dark.
- **Safe areas:** `--k-safe-area-{top,right,bottom,left}` default to **0px** and switch to `env(safe-area-inset-*)` only under the `.safe-areas` class (which `<App safeAreas>` applies), inside `@supports (left: env(safe-area-inset-left))`. Functional utilities: `pb-safe-4` = `calc(var(--k-safe-area-bottom) + var(--spacing) * 4)`. Kill switches: `no-safe-areas`, `no-safe-areas-top`, and so on, so an inset list nested in a padded parent doesn't double-count.

## Konsta vs Ionic vs shadcn for a new Capacitor app (decision rule)
- **Konsta:** pick it for a React + Tailwind **prototype/demo that must feel native on both platforms in a day**: an Auctus client mobile demo, a pitch prototype, a 3–8 screen app. It is the fastest route to correct bar heights, list geometry, and the iOS-vs-Material split from one codebase. You keep your Tailwind v4 stack and nothing hides the markup. Cost: you hand-roll routing, page transitions, swipe-back, and pull-to-refresh behavior.
- **Ionic** (`ionic.md`): pick it when the app is **real and multi-screen**: navigation stack, native-style push/pop transitions, iOS swipe-back, tabs that keep history, `ion-refresher`, keyboard handling, and Capacitor as a first-party sibling. More weight, Shadow-DOM styling, less Tailwind-native.
- **shadcn** (`shadcn.md`): pick it when the "app" is **really a responsive web app in a WebView** (dashboards, forms, admin), or when brand identity matters more than platform fidelity. It has zero platform skins, so you supply every mobile measurement yourself (use the table above).
- **Rule:** native-feel + few screens + Tailwind → Konsta. Native-feel + real navigation depth → Ionic, optionally with Konsta inside via `theme="parent"` (docs page "Usage with Ionic"). Brand-first or web-first → shadcn plus the measurements above.
- **Alt. Ego production: not adoptable.** It is a no-build vanilla HTML document. Konsta needs a React/Vue/Svelte runtime and a Tailwind v4 compile step (`theme.css` relies on `@theme`, `@utility`, `@plugin "../plugin-colors.js"`). Steal three things instead: the safe-area variable pattern, the DPR-scaled hairline, and the bar/row numbers.

## Replicate without the dependency (vanilla CSS)
Recipe 1: iOS-style inset grouped list (52px rows, inset dividers, 24px radius).
```css
:root{--sa-t:0px;--sa-b:0px;--sa-l:0px;--sa-r:0px;--hair:rgba(0,0,0,.2);--dpr:1}
@supports (left: env(safe-area-inset-left)){
  .safe-areas{--sa-t:env(safe-area-inset-top);--sa-b:env(safe-area-inset-bottom);
    --sa-l:env(safe-area-inset-left);--sa-r:env(safe-area-inset-right)}}
@media (min-resolution:2dppx){:root{--dpr:2}} @media (min-resolution:3dppx){:root{--dpr:3}}
.list{margin:32px calc(var(--sa-r) + 16px) 32px calc(var(--sa-l) + 16px);
  border-radius:24px;overflow:hidden;background:var(--surface,#fff)}
.row{display:flex;align-items:center;padding-inline-start:16px;min-height:52px}
.row>.inner{flex:1;position:relative;padding:12px 16px 12px 0;min-height:28px;
  display:flex;justify-content:space-between;align-items:center;font-size:17px}
.row:not(:last-child)>.inner::after{content:"";position:absolute;left:0;right:0;bottom:0;
  height:1px;background:var(--hair);transform:scaleY(calc(1/var(--dpr)));transform-origin:bottom}
.row:active{background:rgba(0,0,0,.06)}
```
Recipe 2: floating iOS tabbar with safe area and a 48px touch floor. The 64px row is Konsta's icons+labels height; 48px is the floor for any single target.
```css
.tabbar{position:fixed;left:0;right:0;bottom:0;z-index:20;display:flex;justify-content:center;
  padding:0 calc(var(--sa-r) + 16px) calc(var(--sa-b) + 16px) calc(var(--sa-l) + 16px)}
.tabbar>.inner{display:flex;gap:16px;width:100%;height:64px;border-radius:999px;
  background:rgba(255,255,255,.75);backdrop-filter:blur(20px) saturate(1.8);
  -webkit-backdrop-filter:blur(20px) saturate(1.8)}
.tab{flex:1;min-width:48px;min-height:48px;display:flex;flex-direction:column;
  align-items:center;justify-content:center;padding:4px 0;font:500 12px/1 -apple-system,system-ui}
.tab .icon{width:28px;height:28px}
.page{padding-bottom:calc(var(--sa-b) + 16px + 64px + 16px)} /* same sum Konsta uses for bar bg */
@media (prefers-color-scheme:dark){.tabbar>.inner{background:rgba(50,50,50,.5)}}
```
Provenance: the heights, insets, gap, glass fill, icon size and label size come from Konsta source. The pill radius and `blur(20px) saturate(1.8)` are **my choices, not Konsta's**. Konsta's own iOS bar uses a separate fade layer (`backdrop-blur-[2px]` plus a `mask-t-from-50%` gradient mask) under the bar, and the bar's own corner radius was not located in source (UNVERIFIED; it likely comes from the `Glass` component).

For a Material bottom nav, change three things: drop the float (`padding-bottom:var(--sa-b)`, flush), use an 80px row, and use a 64×32 `border-radius:999px` pill behind the active icon.

## Gotchas
- **Theme defaults to `material`.** Forget `theme` and iOS users get Material. Drive it from `Capacitor.getPlatform()`.
- **Safe areas are 0 unless `.safe-areas` is on an ancestor** (`<App safeAreas>`) **and** the viewport has `viewport-fit=cover`. Desktop preview cannot show the bug. Verify on a device or simulator (`webview-ui` rule).
- **Tailwind v4 only from v5.** Projects pinned to Tailwind v3 need Konsta 4.x (`v4.0.1`), which carries the pre-iOS-26 look.
- **iOS bars float and fade (v5 iOS 26 look):** the navbar bg extends 16px below the bar with a mask fade, and the iOS toolbar sits 16px off the bottom edge. Content needs bottom padding equal to the full bg sum, or the last row hides under the bar.
- **Material plain list dividers are full-bleed; iOS dividers are inset.** That difference is intentional, not a bug.
- **No navigation layer.** Swipe-back, transition stacks, and scroll restoration are on you. If you find yourself building those, you picked the wrong tool; move to Ionic.
- **`dark` prop defaults to `true`** in App.js. Read this as "dark variant support enabled"; you still toggle the `.dark` class (`@custom-variant dark (&:where(.dark, .dark *))`).
- **The ecosystem is one maintainer's portfolio** (Swiper, Framework7, plus the authors' newer "Cladd" React UI kit, which the docs banner advertises). Bus factor is about 1, but the cadence has held for years and MIT allows a fork.

## UNVERIFIED (not seen in source or docs this run)
- Which button size is the default when no `small`/`large` prop is passed (medium assumed).
- Material list-row min-height. No `min-h` exists on the Material title row, so height comes from `py-3` plus line-height, about 48–56px.
- The iOS tabbar's pill and glass shape at the bar level, and the exact class `<App safeAreas>` toggles. AppClasses.js references `safe-areas`, but the conditional wasn't read line by line.
- Whether `theme="parent"` is the documented Ionic integration path. The docs page exists; its body wasn't fetched.
- Any Capacitor-specific guidance from Konsta docs. None was fetched; the Capacitor steps above are standard tooling.

## Use / don't use
- **Use:** native-feeling Capacitor demos and prototypes in React+TS+Tailwind v4; client pitch apps; anywhere you want correct iOS and Android geometry without designing it. Also use the source as a measurement reference even when you never install it.
- **Don't use:** Alt. Ego production (no-build HTML); deep-navigation production apps (use Ionic); desktop/web dashboards (use shadcn); Tailwind v3 projects unless you accept 4.x.

## Sources (actually fetched 2026-10-17)
- https://registry.npmjs.org/konsta/latest and https://registry.npmjs.org/konsta (version, license, dist-tags, publish dates)
- https://registry.npmjs.org/konsta/-/konsta-5.5.0.tgz (source read: `shared/classes/{Navbar,Toolbar,TabbarLink,List,ListItem,Button,Searchbar,Toggle,Card,Dialog,Sheet,Fab}Classes.js`, `styles/{base,glass,safe-areas,hairlines,colors}.css`, `plugin-colors.js`, `react/components/App.js`, `react/types/App.d.ts`)
- https://api.github.com/repos/konstaui/konsta (stars, pushed_at, license)
- https://api.github.com/repos/konstaui/konsta/releases (v5.0.0, v5.1.0, v5.4.0, v5.5.0 notes)
- https://konstaui.com/react/installation (install steps, Roboto note, docs nav incl. "Usage with Ionic")
