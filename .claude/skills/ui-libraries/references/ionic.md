# Ionic Framework — Stencil-built web components that make a WebView feel like a native iOS/Android app
> Verified 2026-10-17 · **@ionic/core 9.0.8 (npm `latest`, published 2026-10-14)** · MIT · Ionic team, owned by OutSystems · **actively maintained**: 9.0.0 shipped 2026-08-19, eight patches since, a `nightly` tag of 9.0.9 dated 2026-10-16, and `v8-lts` at 8.8.19.

Status in one line: alive, on a fresh major. The brief guessed v8, but the current major is **9**. One of the three npm maintainers publishes from an `@outsystems.com` address, which is the concrete trace of the acquisition. Lineage tags still on npm: `v4-lts` 4.11.13, `v5-lts` 5.9.4, `v6-lts` 6.7.5, `v7-lts` 7.8.6, `v8-lts` 8.8.19.

**OutSystems context** (search summary, secondary sources). OutSystems acquired Ionic in Nov 2022 and said the open-source products would keep operating independently. In Feb 2025 Ionic stopped new sales of its commercial products (Appflow, Identity Vault, Portals) and began a multi-year support wind-down, while continuing to maintain Framework and Capacitor as open source. The paid layer is gone; the OSS layer ships. No 2026 official roadmap statement was found.

**v9 floor (from BREAKING.md):** Chrome 89+, Safari 16+, iOS 16+, Android 5.1+ with Chromium 89+, **Capacitor 7+** (Alt. Ego's 8.4.1 clears it). Also from BREAKING.md: `@ionic/core` now declares an `exports` allowlist, so deep imports outside the documented subpaths break. `ion-picker-legacy` and `pickerController` are removed. `ion-modal` `handleBehavior` now defaults to `"cycle"`. The router no longer drives `ion-nav`. Input, select and textarea internals have been restructured.

## What it is

`@ionic/core` is the framework-agnostic layer: ~90 custom elements (`ion-modal`, `ion-content`, `ion-refresher`, `ion-router-outlet`, `ion-app` ...) compiled by Stencil. Runtime deps: `@stencil/core ^4.44.2`, `ionicons ^8.1.0`, `tslib`. The tarball unpacks to 20.8 MB, of which `dist/ionic` (the lazy-loading CDN build) is 5.0 MB across 98 files and `components/` holds 265 files (one ESM module plus `.d.ts` per element, plus shared `p-*.js` chunks). The README still sells "No build or compiling required" and "Styling for both iOS and Material Design".

**Modes.** Every component ships two stylesheets, `ios` and `md`. The mode is picked per platform at boot (`ios` on iOS, `md` elsewhere) and can be forced globally with the `mode` config key. The mode is not a theme you skin: it decides toolbar heights, fonts (`html.ios{--ion-default-font: -apple-system, ...}`), animation curves and which modal presentation exists.

**Theming** is CSS custom properties at three levels: global `--ion-*` tokens on `:root`, per-component props such as `ion-modal { --background; --border-radius; --backdrop-opacity }`, and shadow parts such as `ion-modal::part(handle)`.

**Bindings.** `@ionic/angular`, `@ionic/react` and `@ionic/vue` wrap core. Alt. Ego would use core directly.

## Setup

**Lazy CDN build (what the README shows):**
```html
<script type="module" src="https://cdn.jsdelivr.net/npm/@ionic/core/dist/ionic/ionic.esm.js"></script>
<link href="https://cdn.jsdelivr.net/npm/@ionic/core/css/ionic.bundle.css" rel="stylesheet">
```
Every `ion-*` tag in the page then auto-loads. Never ship it this way inside Capacitor: the README's URL floats on `latest`, and an app with no network cannot fetch chunks. Pin `@9.0.8`, or vendor `dist/ionic/` into `www/` (5.0 MB on disk; only the chunks you touch get loaded).

**Per-component custom-elements build (the cherry-pick path):**
```js
import { initialize } from '@ionic/core/components';
import { defineCustomElement as defineModal } from '@ionic/core/components/ion-modal.js';
import { defineCustomElement as defineContent } from '@ionic/core/components/ion-content.js';
initialize({ mode: 'ios' });
defineModal(); defineContent();
```
These are bare specifiers, so a no-build HTML document cannot import them directly. The honest no-build answer is to bundle once (esbuild, measured below) into a vendored `ionic-sheet.min.js` and commit the artifact. That is a one-time vendoring step, not a build pipeline.

**Next.js:** use `@ionic/react` or the custom-elements build inside a `'use client'` component. Custom elements touch `window` at define time, so define them in an effect, never during SSR. (Pattern, not tested here.)

## The Capacitor-specific value

Measured from the 9.0.8 source in the tarball, not from docs.

**`ion-app` is the bootstrapper.** Its load hook dynamically imports and starts `startTapClick`, `startStatusTap` (config `statusTap`, default on in hybrid), `startFocusVisible`, `startKeyboardAssist`, input shims (config `inputShims`) and `startHardwareBackButton` (config `hardwareBackButton`). No `ion-app`, no back-button or keyboard plumbing. Overlays mount to `querySelector('ion-app') || doc.body`, so `ion-modal` itself works without `ion-app`.

**Hardware back button.** Listens for the document `backbutton` event, then dispatches `ionBackButton` on `document` with `ev.detail.register(priority, handler)`; the highest priority wins. Overlays register at `OVERLAY_BACK_BUTTON_PRIORITY = 100`, menus at `MENU_BACK_BUTTON_PRIORITY = 99`. A source comment says "Browsers never fire backbutton" and that hybrid apps still need it. There is an opt-in `experimentalCloseWatcher` config that maps back to the browser `CloseWatcher` API.
```js
document.addEventListener('ionBackButton', (ev) => {
  ev.detail.register(10, () => closeWorldOrExit());
});
```
On Capacitor, the `backbutton` document event comes from `@capacitor/app` (UNVERIFIED, not in the fetched source).

**Keyboard.** Fires `ionKeyboardDidShow` / `ionKeyboardDidHide` on `window`. It uses the Capacitor Keyboard native engine when present (`Keyboard.getEngine()`, listens for `keyboardDidShow`), otherwise it diffs `window.visualViewport` on `onresize`. Config knobs: `keyboardHeight`, `scrollAssist`, `scrollPadding`, `inputBlurring`, `hideCaretOnScroll`, `inputShims`. The scroll-assist shims target `ion-input` inside `ion-content`; plain `<input>` in your own scroller gets the events only.

**Safe areas: Ionic does not fix the env() bug, it gives you a seam.** From `css/core.css`:
```css
html { --ion-safe-area-top: var(--safe-area-inset-top, env(safe-area-inset-top)); /* same for bottom/left/right */ }
```
Every component reads `--ion-safe-area-*` (50 left, 48 right, 30 top, 22 bottom references in `components/`). If something sets `--safe-area-inset-*` on `<html>`, Ionic uses it ahead of `env()`. That is the right shape for the Chromium WebView <140 case where `env(safe-area-inset-*)` returns 0px, but you still have to supply the value. Whether Capacitor 8's SystemBars plugin injects exactly `--safe-area-inset-*` is UNVERIFIED. On iOS hybrid, `html.plt-ios.plt-hybrid` falls back to `--ion-statusbar-padding` where `env()` is unsupported.

**Sheet modal (`ion-modal`, from `modal.d.ts`).** Props: `breakpoints?: number[]`, `initialBreakpoint`, `backdropBreakpoint`, `handle`, `handleBehavior`, `expandToScroll`, `canDismiss` (boolean or async guard), `presentingElement` (iOS card stack), `showBackdrop`, `backdropDismiss`, `keyboardClose`, `keepContentsMounted`, `focusTrap`, `isOpen`, `trigger`, `enterAnimation`/`leaveAnimation`, `animated`. Methods: `present()`, `dismiss(data, role)`, `setCurrentBreakpoint(n)`, `getCurrentBreakpoint()`. Events: `ionBreakpointDidChange`, `ionDragStart`, `ionDragMove`, `ionDragEnd`, plus will/did present/dismiss. Parts: `backdrop`, `content`, `handle`. CSS props: `--background`, `--border-radius`, `--box-shadow`, `--backdrop-opacity`, `--width`, `--height`, `--min-height`, `--max-height`. Modal source ships a `safe-area-utils.js` and a `gestures/` folder: velocity-aware drag between detents is the piece that is genuinely expensive to rebuild by hand.

## Theming against a bespoke system

Global tokens seen in `css/palettes/dark.always.css`: `--ion-background-color`, `--ion-background-color-rgb`, `--ion-background-color-step-*`, `--ion-text-color`, `--ion-text-color-rgb`, `--ion-text-color-step-*`, `--ion-item-background`, `--ion-toolbar-background`, `--ion-toolbar-border-color`, `--ion-tab-bar-background`, `--ion-tab-bar-background-focused`. Brand colors are `--ion-color-primary` plus `-rgb`, `-contrast`, `-contrast-rgb`, `-shade`, `-tint` (default primary `#0054e9`). Dark palettes ship in four delivery modes: `dark.always.css`, `dark.system.css`, `dark.class.css`, `dark.css`, plus high-contrast variants of each.

How far it bends: for overlays and gestures, a long way. `ion-modal` is a shadow-DOM box you can paint fully through its props and parts, and its content is your own light DOM. For chrome components (`ion-toolbar`, `ion-tab-bar`, `ion-item`), not far. Their geometry, fonts and ripple come from the mode stylesheet, and you end up fighting `ios`/`md` with `!important` and parts. Mode override: `initialize({ mode: 'ios' })` makes Android render iOS geometry, which is the usual move for a single bespoke look.

Do not load `core.css` globally into Alt. Ego. It sets `body { background: var(--ion-background-color); color: var(--ion-text-color) }` and the `html` font family, and it would repaint the document root. Copy the four safe-area lines instead.

## Adopt-in-Alt.-Ego verdict

Don't adopt Ionic as the app layer. Cherry-pick at most one component, and only for a real product need. Bytes measured with esbuild 0.25.10, `--bundle --minify`, gzip -9, against 9.0.8:

| Import set | min | gzip |
|---|---|---|
| `initialize()` only | 4.8 KB | 2.4 KB |
| `ion-modal` + `ion-content` | 119 KB | **38.0 KB** |
| `ion-modal` + `ion-content` + `ion-app` | 132 KB | **42.7 KB** |
| `ion-refresher` + `ion-refresher-content` + `ion-content` | 109 KB | 34.9 KB |
| modal set + refresher set (shared runtime) | 163 KB | 48.4 KB |
| `ion-app` + `ion-router-outlet` + `ion-router` + `ion-route` | 98 KB | 35.0 KB |
| `css/core.css` / `css/structure.css` / `css/ionic.bundle.css` | 11.2 / 0.8 / 38.7 KB | 2.6 / 0.4 / 6.1 KB |

The modal number includes both `ios` and `md` styles: Stencil bundles every mode's CSS per component.

**Take, if the product needs it:** `ion-modal` as a sheet (~38 KB gz). Multi-detent drag with velocity, backdrop that fades in at `backdropBreakpoint`, `canDismiss` guards, focus trap and back-button priority 100 all come for free. That is a week of gesture work for 38 KB.

**Take the idea, not the code:** the safe-area seam (`--x: var(--safe-area-inset-*, env(...))`) in four lines of your own CSS; `ionBackButton`'s priority registry rebuilt on `@capacitor/app` directly (~20 lines); keyboard via `@capacitor/keyboard` events directly.

**Don't take:** `ion-router-outlet` (35 KB gz, and its page transitions are the iOS push / MD fade, the platform look the three-worlds design exists to avoid). `ion-app` (it adds tap-click, status-tap and input shims you don't want, and it wants to be the root). `ion-refresher` unless pull-to-refresh becomes a feature (35 KB gz for one gesture). Any `core.css`/`ionic.bundle.css`. Toolbars, tabs and items.

**Conflict with CSS-only motion.** Ionic overlays animate through its own JS animation builder (`enterAnimation`/`leaveAnimation` take an `AnimationBuilder`), and the sheet drag is a JS gesture by definition. Adopting the sheet breaks the CSS-only rule for that one surface. The defensible line is "CSS-only for ambient and transition motion; one JS gesture where a finger drives the motion". No `prefers-reduced-motion` string appears in `dist/collection/utils`; set `animated: false` yourself when the user asks for reduced motion.

**Working example: dark sheet, world-accented.** It assumes the vendored bundle from the Setup section, and the breakpoints array must be set from JS.
```html
<button id="open-sheet">Open</button>
<ion-modal id="sheet" trigger="open-sheet" initial-breakpoint="0.5" backdrop-breakpoint="0.5">
  <div class="sheet-body" data-world="astra">...</div>
</ion-modal>
<script type="module">
  import './vendor/ionic-sheet.min.js'; // initialize({mode:'ios'}) + ion-modal + ion-content
  const sheet = document.getElementById('sheet');
  sheet.breakpoints = [0, 0.25, 0.5, 0.9];
  // handleBehavior defaults to 'cycle' in v9 (focusable handle cycles detents); set 'none' to opt out
  sheet.addEventListener('ionBreakpointDidChange', (e) => console.log(e.detail));
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) sheet.animated = false;
</script>
<style>
  ion-modal#sheet {
    --background: #0b0b10;
    --border-radius: 24px;
    --box-shadow: 0 -12px 48px rgb(0 0 0 / .6);
    --backdrop-opacity: .55;
  }
  ion-modal#sheet::part(handle) { background: var(--w-accent, #8b5cf6); width: 44px; }
  ion-modal#sheet::part(backdrop) { background: #000; }
  .sheet-body { padding: 20px 20px calc(20px + var(--ion-safe-area-bottom, 0px)); color: #e8e8f0; }
</style>
```
`ModalHandleBehavior = 'none' | 'cycle'` comes from `modal-interface.d.ts`. Per the type docs, one breakpoint must equal `initialBreakpoint`, and `backdropBreakpoint` is exclusive: content under the sheet stays interactive below it. Set `breakpoints` from JS: an array cannot come from an attribute. Whether a pre-upgrade property set survives depends on Stencil's property proxying, so set it after `defineCustomElement()` runs, as above. That ordering note is reasoned, not tested on device.

## Gotchas

- The README's CDN snippet floats on `latest` with no version. A Class A app must pin `@9.0.8`.
- Custom-elements imports are bare specifiers; a no-build page needs a pre-bundled vendor file.
- Back button and keyboard events only exist once `ion-app` has loaded.
- `breakpoints` is an array prop: set it from JS. An attribute string will not parse into numbers.
- Safe-area fixes need you to supply `--safe-area-inset-*`; Ionic only reads it.
- Mode is a structural decision. Switching `ios`/`md` changes geometry, not only color.
- Most tutorials and Stack Overflow answers are v7/v8. v9 changed `handleBehavior`'s default, removed the legacy picker, unbound `ion-nav` from the router and restructured the input, select and textarea parts. Check BREAKING.md before copying.
- v9's `exports` allowlist means `@ionic/core/dist/...` deep imports may fail under bundlers. Stick to `@ionic/core/components/*`, `@ionic/core/loader`, `@ionic/core/css/*`.
- `ionicframework.com/docs/updating/9-0` returned HTTP 403 to the fetcher on 2026-10-17. GitHub's BREAKING.md is the reliable copy.
- Commercial Ionic add-ons (Identity Vault, Appflow, Portals) are in wind-down. Don't plan around them.

## Use / don't use

Use: a draggable multi-detent sheet you would otherwise hand-roll; a Capacitor app that wants the platform look; a team without native gesture experience.
Don't use: as the app shell of a bespoke, art-directed WebView app (Alt. Ego); for page transitions; anywhere you can't vendor a pinned bundle.

## Sources (actually fetched)

- https://registry.npmjs.org/@ionic/core/latest (version, license, deps, exports, unpackedSize)
- https://registry.npmjs.org/@ionic/core (dist-tags, publish times, maintainers)
- https://registry.npmjs.org/@ionic/core/-/core-9.0.8.tgz (unpacked: README, `css/core.css`, `css/palettes/`, `dist/types/components/modal/modal.d.ts`, `dist/types/utils/config.d.ts`, `dist/collection/components/app/app.js`, `utils/hardware-back-button.js`, `utils/keyboard/keyboard.js`, `utils/overlays.js`, `components/modal/*.css`)
- https://github.com/ionic-team/ionic-framework/releases/tag/v9.0.0 (date 2026-08-19; points to the migration guide)
- https://raw.githubusercontent.com/ionic-team/ionic-framework/main/BREAKING.md (Version 9.x section: minimums, exports, modal, nav, picker)
- WebSearch "Ionic Framework OutSystems acquisition maintenance future 2026" → outsystems.com/news/outsystems-acquires-ionic, en.wikipedia.org/wiki/Ionic_(mobile_app_framework) (acquisition plus the Feb 2025 commercial wind-down; secondary)
- https://ionicframework.com/docs/updating/9-0 (attempted, HTTP 403)
- Byte costs: local esbuild 0.25.10 bundle of `@ionic/core@9.0.8` from npm.
