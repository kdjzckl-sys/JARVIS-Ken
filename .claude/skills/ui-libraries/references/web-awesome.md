# Web Awesome (formerly Shoelace): Font Awesome's framework-agnostic web-component library (Lit, shadow DOM, CSS-token themes), MIT core plus a paid Pro tier

> Verified 2026-10-17 · `@awesome.me/webawesome` **3.14.0** (npm `latest`, published 2026-09-24, monthly 3.x minors since at least 3.10.0 on 2026-06-30) · **MIT** core (`LICENSE.md`: "Copyright (c) 2025 Fonticons, Inc."), with **Pro** components, themes, patterns and the Figma kit behind a subscription · **Shoelace is sunset**: `@shoelace-style/shoelace` stays at 2.20.1 (MIT, not npm-deprecated), and the GitHub repo is `archived: true` (last push 2026-05-14). README: "Shoelace is sunset. There is no active development on this codebase."

Versioning: Web Awesome went straight to **3.x**. It continues Shoelace's 2.x line, so there is no "Web Awesome 1.0". The docs badge components "Stable Since 2.0", which is Shoelace lineage. The repo `shoelace-style/webawesome` is active (pushed 2026-10-16, MIT, GitHub description "...Upgrade to Pro and ship websites faster!").

## What it is

- **Custom elements built on Lit 3.** Every component is `<wa-*>` with shadow DOM. Its dependencies (read from `package.json`) are `lit`, `@floating-ui/dom`, `@lit/react`, `@lit-labs/ssr`, `@shoelace-style/animations`, `@shoelace-style/localize`, `@ctrl/tinycolor`, `marked`, `nanoid` and `qr-creator`. Form controls are form-associated custom elements and follow native constraint validation (`llms.txt`).
- **Two builds ship in the tarball.** `dist/` (npm ESM, bare specifiers, for bundlers) and **`dist-cdn/`** (12 MB, relative-import chunks with Lit inlined, ready to self-host). Both also ship `custom-elements.json`, `web-types.json`, `vscode.html-custom-data.json`, `custom-elements-jsx.d.ts`, `dist/react/*` wrappers and `dist/ssr`.
- **Free components: 73 directories** in `dist/components` @3.14.0. Among them: accordion, button, button-group, callout, card, carousel, checkbox, color-picker, details, **dialog**, **drawer**, dropdown, icon, input, number-input, otp-input, page, popover, popup, progress-bar/ring, qr-code, radio-group, rating, scroller, select, skeleton, slider, split-panel, stepper, switch, tab-group, tag-input, textarea, time-input, toast, tooltip, tree, zoomable-frame, plus the observer and format helpers.
- **Pro components, badged "This requires access to Web Awesome Pro" on webawesome.com/docs/components and absent from the free tarball:** `wa-combobox`, `wa-date-input`, `wa-date-picker`, `wa-file-input`, `wa-video`, `wa-video-playlist`, `wa-data-grid`, `wa-chart` (a Chart.js wrapper), and `wa-bar-chart`, `wa-bubble-chart`, `wa-doughnut-chart`, `wa-line-chart`, `wa-pie-chart`, `wa-polar-area-chart`, `wa-radar-chart`, `wa-scatter-chart`, `wa-sparkline`. That is 17 tags; the page header says "90 Components".
- **Themes.** Free: **Default, Awesome, Shoelace** (`dist/styles/themes/{default,awesome,shoelace}.css`). Pro: **Active, Brutalist, Glossy, Matter, Mellow, Playful, Premium, Tailspin**. Free palettes: `base`, `bright`, `default`, `shoelace`. Docs: "Subscribing to Web Awesome Pro unlocks every theme, plus premium color palettes, the visual Theme Builder, and more". Patterns and the Figma Design Kit are also Pro. Pro pricing and Pro license terms: UNVERIFIED, not fetched.
- **Icons.** `wa-icon` defaults to Font Awesome. Free icons are fetched at runtime from `https://ka-f.fontawesome.com/releases/v…/svgs/…`; Pro icons need a kit code (`<html data-fa-kit-code>`) and `ka-p.fontawesome.com`. Internal chrome (dialog close, arrows) uses `library="system"`, which is **inline SVG data URIs**: no network.

## Setup

**No-build single HTML, self-hosted (the Alt. Ego path).** Copy `node_modules/@awesome.me/webawesome/dist-cdn/` into `www/vendor/webawesome/` and import **only the components you use**:
```html
<link rel="stylesheet" href="./vendor/webawesome/styles/themes/default.css">
<script type="module">
  import './vendor/webawesome/components/dialog/dialog.js';  // self-registers <wa-dialog>
  import './vendor/webawesome/components/button/button.js';
</script>
```
- `dist-cdn/components/dialog/dialog.js` imports only `../../chunks/chunk.*.js`, so there are no bare specifiers and no import map or esm.sh. That beats Zag, which needed esm.sh or an import map (see `ark-zag.md`).
- `webawesome.css` is just `@import`s of `layers.css`, `native.css` (37 KB, restyles native elements), `utilities.css` and `themes/default.css`. **Import `themes/default.css` alone** so you don't restyle Alt. Ego's own native elements.
- The autoloader (`webawesome.loader.js`, exports `discover`) lazy-registers tags as they appear. Skip it in a packaged app: explicit imports are auditable and need no base-path resolution. If you do use it, the base path comes from an element with a `data-webawesome="<path>"` attribute (read from `getBasePath`).
- Don't use `wa-icon` with the default library offline. Register your own with `registerIconLibrary(name, options)` (exported from a chunk), pointing at vendored SVGs, or keep icons out of WA.

**Next.js / React 19.** React 19 handles custom elements natively: props map to properties, and `on<event>` props attach listeners. The exact casing for `wa-after-hide`-style names is UNVERIFIED, so test it or use a ref with `addEventListener`. The package also ships `@awesome.me/webawesome/dist/react/*` wrappers built with `@lit/react`. Import WA modules from a `"use client"` file, because `customElements.define` needs `window`. `dist/ssr` and `webawesome.ssr-loader.js` exist for Lit SSR (Next.js integration: UNVERIFIED).

## Theming against an existing token system

Theme tokens live in `@layer wa-theme` on `:where(:root), .wa-theme-default, .wa-light, .wa-dark, …`. **Dark mode = class `wa-dark`** (sets `color-scheme: dark`). Unlayered author CSS beats every WA layer.

Real names from `themes/default.css` @3.14.0:
- Brand: `--wa-color-brand-{fill,border,on}-{quiet,normal,loud}` and the scale `--wa-color-brand-05…95`.
- Surfaces: `--wa-color-surface-{default,raised,lowered,border}`.
- Text: `--wa-color-text-{normal,quiet,link}`.
- Focus: `--wa-color-focus` (default `var(--wa-color-brand-60)`), `--wa-focus-ring`, `--wa-focus-ring-{width,style,offset}`.
- Shape and type: `--wa-border-radius-{s,m,l,pill,circle,square,scale}`, `--wa-form-control-height`, `--wa-form-control-padding-{block,inline}`, `--wa-font-family-{body,heading,code,longform}`, `--wa-space-m`.
- Motion: `--wa-transition-{fast,normal,slow}` = 75 / 150 / 300 ms, `--wa-transition-easing: ease`.

Per-component hooks (from `custom-elements.json`):
- `wa-dialog`: CSS props `--spacing --width --backdrop-filter --show-duration --hide-duration`; parts `dialog header header-actions title close-button close-button__base body footer`; events `wa-show wa-after-show wa-hide wa-after-hide`.
- `wa-drawer`: same, with `--size` instead of `--width`, plus `placement`.
- `wa-button`: parts `base button start label end caret spinner`; custom states `disabled icon-button link loading`.
- `wa-switch`: `--width --height --thumb-size`; parts `base switch control thumb label hint`.

**Mapping recipe from `--w-accent`.** Override the *semantic* tokens on the same `[data-world]` element that sets `--w-accent`. Never override the scale: `--wa-color-brand-fill-loud: var(--wa-color-brand-50)` is resolved where the theme declares it (the root) and inherited as a finished value, so setting `--wa-color-brand-50` on a descendant changes nothing. This one rule is why most "my theme didn't apply" bugs happen.
```css
[data-world] {
  --wa-color-brand-fill-loud: var(--w-accent);
  --wa-color-brand-border-loud: var(--w-accent);
  --wa-color-brand-on-loud: #0b0b10;
  --wa-color-brand-fill-normal: color-mix(in oklab, var(--w-accent) 28%, transparent);
  --wa-color-brand-fill-quiet:  color-mix(in oklab, var(--w-accent) 14%, transparent);
  --wa-color-brand-on-quiet: var(--w-accent);
  --wa-color-focus: var(--w-accent);
  --wa-color-surface-default: var(--bg);  --wa-color-surface-raised: var(--bg-2);
  --wa-color-surface-border: var(--line); --wa-color-text-normal: var(--ink); --wa-color-text-quiet: var(--ink-2);
}
wa-dialog::part(dialog) { border: 1px solid var(--line); box-shadow: 0 0 60px -20px var(--w-accent); }
```
`::part()` reaches one level only. Nested parts are re-exported by name (`close-button__base`), so check `custom-elements.json` before you assume a part exists.

## Accessibility + motion

- **Dialog is built on native `<dialog>.showModal()`** (read from the component chunk). That gives top-layer rendering, native inert background and native focus containment. On open, focus goes to `[autofocus]` inside the slot, falling back to the dialog itself. On close, focus returns to the trigger (`setTimeout(() => trigger.focus())`). Escape closes it, guarded by `isTopDismissible` for stacked overlays. `aria-labelledby="title"` when there is a header, `aria-label=label` when `without-header` is set. Body scroll is locked via `lockBodyScrolling`. Clicking the backdrop **pulses** the dialog instead of closing it, unless `light-dismiss` is set.
- **Shadow-DOM focus.** The focus ring comes from `--wa-focus-ring*` tokens inside the shadow root, so restyle it through tokens, not through your own `:focus-visible` on the host. Cross-root ARIA (a `<label for>` outside pointing in) doesn't work. Use the components' own `label`/`hint` attributes.
- **Reduced motion is uneven. This is the main finding.** The motion itself is CSS keyframes toggled by class (`animateWithClass` adds `show`/`hide`/`pulse` and resolves on `animationend`, with a rAF fallback when `getAnimations()` is empty). That matches a CSS-only motion rule: no JS tweening. But `animateWithClass` does **not** check `prefersReducedMotion()`, even though that helper exists in the same chunk. And the **dialog and drawer style chunks contain no `prefers-reduced-motion` rule** (0 matches @3.14.0). Button hover/active transforms, toast-item, copy-button, time-input, carousel, tag-input shake, badge and icon animations *are* guarded. Fix it yourself:
  ```css
  @media (prefers-reduced-motion: reduce) {
    wa-dialog, wa-drawer { --show-duration: 1ms; --hide-duration: 1ms; }
  }
  ```
  Use 1ms, the value WA's own copy-button uses, not 0. A real `animationend` still fires, so the show/hide promise resolves. The pulse keyframe is hard-coded `250ms`, so suppress it by keeping `light-dismiss` on, or accept it.
- **Touch targets are below a 48px floor by default.** `--wa-form-control-height = round(2 × 0.75em + 1em × 1.2, 1px)` = **43px at 16px** (padding-block `0.75em`, `--wa-line-height-condensed: 1.2`). Small-size and icon buttons such as the dialog close button are smaller (exact px UNVERIFIED, not rendered). Set `--wa-form-control-height: 48px` (or raise padding-block) at the root, and give the close button `wa-dialog::part(close-button__base) { min-width: 48px; min-height: 48px; }`. Verify that on a device, per `webview-ui`.
- **Mobile.** The dialog has a built-in `@media (max-width: 420px) { .dialog { max-height: 80vh } }`. Safe-area insets are your job (`::part(body)` padding with `env(safe-area-inset-bottom)` on a bottom drawer).

## Adopt-in-Alt.-Ego verdict

**Verdict: ADOPTABLE for overlays and complex form controls, on four conditions: vendored `dist-cdn`, explicit per-component imports, the `[data-world]` semantic-token map above, and the reduced-motion and 48px patches.** Don't adopt it as Alt. Ego's design system: its free themes are generic, and its value here is behavior plus a11y.

**Bytes (measured on `dist-cdn` @3.14.0 by walking each entry's import graph; gzip -9 of the concatenated files, unminified source with comments, so a minifier would cut it further):**

| Import | files | raw | gzip |
|---|---|---|---|
| `wa-dialog` alone | 44 | 204 KB | 47.0 KB |
| dialog + drawer | 47 | 221 KB | 48.9 KB |
| dialog + drawer + button + switch + tooltip + tab-group | 70 | 346 KB | 74.0 KB |
| `themes/default.css` + `color/palettes/default.css` | 2 | 25 KB | 5.0 KB |

About 45 KB of that is the shared floor (Lit, localize, base element, system icons, floating-ui once a popup appears), paid once. After that a component costs single-digit KB: drawer added 1.9 KB. Zag's vanilla adapter plus dialog was about 21 KB gzip (`ark-zag.md`), so WA costs roughly 2x for the first overlay and wins on the 5th or 6th component.

**Conflicts.** Shadow DOM means Alt. Ego's global CSS can't reach inside, so tokens and `::part` are the only entry points. That's a feature for isolation and a cost for one-off tweaks. `native.css` would fight the existing stylesheet: don't load it. `wa-icon` defaults to a CDN: block it. Capacitor CSP must allow `img-src data:` for system icons.

```html
<!doctype html>
<html lang="en" class="wa-dark">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>World dialog</title>
<link rel="stylesheet" href="./vendor/webawesome/styles/themes/default.css">
<style>
  :root { --bg:#07070b; --bg-2:#11111a; --ink:#ece9f5; --ink-2:#9f9cb3; --line:#24232f;
          --wa-form-control-height:48px; --wa-font-family-body:inherit; }
  body { margin:0; min-height:100dvh; background:var(--bg); color:var(--ink); font:16px/1.5 system-ui,sans-serif;
         display:grid; place-items:center; }
  [data-world="astra"]       { --w-accent:#8b5cf6; }
  [data-world="higher-self"] { --w-accent:#22d3ee; }
  [data-world="brotherhood"] { --w-accent:#e3b341; }
  [data-world] {
    --wa-color-brand-fill-loud:var(--w-accent); --wa-color-brand-border-loud:var(--w-accent);
    --wa-color-brand-on-loud:#0b0b10; --wa-color-focus:var(--w-accent);
    --wa-color-brand-fill-quiet:color-mix(in oklab,var(--w-accent) 14%,transparent);
    --wa-color-brand-on-quiet:var(--w-accent);
    --wa-color-surface-default:var(--bg); --wa-color-surface-raised:var(--bg-2);
    --wa-color-surface-border:var(--line); --wa-color-text-normal:var(--ink); --wa-color-text-quiet:var(--ink-2);
  }
  wa-dialog { --width:min(92vw,28rem); --backdrop-filter:blur(6px); }
  wa-dialog::part(dialog) { background:var(--bg-2); border:1px solid var(--line); border-radius:20px;
                            box-shadow:0 0 80px -24px var(--w-accent); }
  wa-dialog::part(title) { letter-spacing:.02em; }
  wa-dialog::part(close-button__base) { min-width:48px; min-height:48px; }
  wa-dialog::part(body) { padding-bottom:max(1rem, env(safe-area-inset-bottom)); }
  @media (prefers-reduced-motion: reduce) { wa-dialog { --show-duration:1ms; --hide-duration:1ms; } }
</style>
</head>
<body>
  <main data-world="astra">
    <wa-button variant="brand" id="open">Reveal reading</wa-button>
    <wa-dialog label="Your Astra reading" id="dlg" light-dismiss>
      <p>Three traits surfaced this week. Open the full profile to see what drives them.</p>
      <wa-button slot="footer" variant="brand" autofocus data-dialog="close">Got it</wa-button>
    </wa-dialog>
  </main>
  <script type="module">
    import './vendor/webawesome/components/button/button.js';
    import './vendor/webawesome/components/dialog/dialog.js';
    const dlg = document.getElementById('dlg');
    document.getElementById('open').addEventListener('click', () => { dlg.open = true; });
    dlg.addEventListener('wa-after-hide', () => console.log('closed'));
  </script>
</body>
</html>
```
`data-dialog="close"` is verified in source: the click handler runs `target.closest('[data-dialog="close"]')`. A document-level handler also parses `data-dialog="<command> <id>"`, so `<wa-button data-dialog="open dlg">` can replace the JS click listener. The command token `open` is inferred from that parser; only `close` was seen literally. `variant="brand"` was not checked against `custom-elements.json` (`variant` itself is a verified attribute), so treat it as UNVERIFIED.

## Web Awesome vs Zag

The rule: **WA when the component is a whole, closed widget whose shape you accept; Zag when the markup is yours and the motion must be choreographed by your own CSS.**
- **Web Awesome:** dialog, drawer (native `showModal`, top layer, focus return out of the box), toast, tooltip, select, slider, color-picker, otp-input, time-input, tree, carousel. These are widgets where rebuilding the DOM is the cost and the shadow boundary is fine.
- **Zag:** tabs, accordion, menus, popover, and anything that is part of a world's cinematic surface: staggered reveals, layout that must share Alt. Ego's own classes, `data-state` hooks your CSS animates. Zag puts ARIA and handlers on *your* light-DOM nodes, so the token system and CSS-only motion apply directly, with no `::part` ceiling.
- **Don't mix the same widget kind.** One dialog engine per app, or focus-return and Escape stacking will fight (`isTopDismissible` only knows WA overlays).

## Gotchas

- Overriding `--wa-color-brand-50` (scale) on a subtree does nothing to components. Override the `fill/on/border` semantic tokens.
- No reduced-motion handling on dialog and drawer as of 3.14.0. Patch it with 1ms durations.
- The default `wa-icon` library is a Font Awesome CDN. Offline, those icons render blank.
- `webawesome.css` drags in `native.css` and utilities. Import the theme file only.
- Pro tags (combobox, date-picker, data-grid, charts, file-input, video) aren't in the npm tarball. A docs example using one silently renders an undefined element.
- The `dist/` build has bare specifiers. Only `dist-cdn/` runs unbundled.
- Shoelace's `sl-*` and `--sl-*` names don't carry over. Migration guide: webawesome.com/docs/resources/migrating-from-shoelace.

## Use / don't use

- **Alt. Ego (Capacitor, no-build):** use it for overlays and heavy form controls with the vendored dist-cdn plus the token map. Don't use its themes, `native.css` or `wa-icon` (default library).
- **Prototypes:** yes. One `<link>`, a few imports, the Default theme plus `wa-dark`, and you have accessible widgets in minutes.
- **Next.js prod (Alt. Ego web / PropSignal):** only if you want the same widgets across the web and the Capacitor shell. Otherwise a React-native headless lib (Radix/Base UI/React Aria) integrates better with SSR and Tailwind.
- **Internal tools:** strong fit. Free tier coverage is broad. Budget for Pro only if you need data-grid or charts, and even then compare against ECharts/uPlot (siblings) first.

## Sources (fetched 2026-10-17)

- https://registry.npmjs.org/@awesome.me/webawesome/latest and the full packument (version, license, exports, publish dates)
- https://registry.npmjs.org/@awesome.me/webawesome/-/webawesome-3.14.0.tgz, read locally: `LICENSE.md`, `package.json`, `dist/custom-elements.json`, `dist/llms.txt`, `dist/styles/**`, `dist-cdn/chunks/*` (dialog, drawer, animation, system-icon, icon-library chunks)
- https://registry.npmjs.org/@shoelace-style/shoelace/latest
- https://raw.githubusercontent.com/shoelace-style/shoelace/next/README.md
- https://api.github.com/repos/shoelace-style/shoelace · https://api.github.com/repos/shoelace-style/webawesome
- https://webawesome.com/docs/components · https://webawesome.com/docs/themes (Pro badges, theme list)
