# Pico CSS — classless semantic-HTML stylesheet: write plain tags, get a styled, dark-mode-aware page
> Verified 2026-10-16 · **v2.1.1 (final release, published 2025-03-15)** · MIT (name + logo excluded) · author Lucas Larroche · **END OF MAINTENANCE: repo archived, "no longer maintained" notice merged 2026-10-04.** npm, the jsDelivr CDN and picocss.com stay online. No new issues, PRs or releases, ever.

Status in one line: frozen, not broken. Treat 2.1.1 as a finished artifact you vendor and own, never as a dependency you expect to evolve. The maintainer's stated reason is that AI can now generate lightweight, accessible HTML with exactly the CSS it needs. That is also the case against adopting it anywhere it would sit next to a real design system.

## What it is

One stylesheet that styles native elements directly (`button`, `input`, `table`, `article`, `dialog`, `details`, `progress`, `nav`) so semantic HTML looks finished with no classes. Every number below comes from the unpacked 2.1.1 tarball (305 files).

| Build (in `css/`) | What it does | min / gzip |
|---|---|---|
| `pico.min.css` | Element styles plus a small set of classes | 83.3 KB / 11.7 KB |
| `pico.classless.min.css` | Elements only, `$enable-classes: false` | 71.0 KB / 10.4 KB |
| `pico.conditional.min.css` | Element styles apply only inside `.pico` | 87.0 KB / 12.0 KB |
| `pico.fluid.classless.min.css` | Classless, full width (no centered viewport) | — |
| `pico.colors.min.css` | Separate color-palette file (contents not inspected, UNVERIFIED) | — |

**Color themes.** Every build ships in 20 accent variants, for example `pico.jade.min.css`, `pico.classless.zinc.min.css`, `pico.conditional.violet.min.css`, `pico.classless.conditional.slate.min.css`. The list, from `_settings.scss`: amber, azure (the default, no suffix), blue, cyan, fuchsia, green, grey, indigo, jade, lime, orange, pink, pumpkin, purple, red, sand, slate, violet, yellow, zinc. In total, 239 files in `css/`.

**Class-light, not class-free.** The full build's only classes are `.container`, `.container-fluid`, `.grid`, `.overflow-auto`, `.secondary`, `.contrast`, `.outline`, `.striped`, `.dropdown`, `.close`, plus the modal state classes `.modal-is-open`, `.modal-is-opening` and `.modal-is-closing`. Everything else hangs off ARIA and data attributes: `[role=button|group|search|switch|link]`, `[aria-busy=true]`, `[aria-invalid=true|false]`, `[aria-current]`, `[aria-label=breadcrumb]`, `[data-tooltip]` and `[data-placement=top|right|bottom|left]`.

**Conditional is not isolation.** `pico.conditional.css` prefixes element rules with `.pico` (for example `.pico dialog`), but it still:
- declares all `--pico-*` variables on `:root`/`:host`;
- paints `:where(:root)` with `background-color`, `color` and `font-family` from Pico tokens;
- leaves `body { width:100%; margin:0 }` and `main { display:block }` unscoped;
- applies the dark-mode `[data-theme]` blocks globally.

The Sass `$parent-selector` comment says it outright: *"all HTML tags are wrapped with this selector; :root is not wrapped."* So a conditional build still repaints the document root and pollutes the global custom-property namespace.

## Setup

**Single-file internal tool, self-hosted (preferred: works offline and survives a CDN outage).** Copy `node_modules/@picocss/pico/css/pico.min.css`, or the file from the tarball, next to the HTML. Inline it into a `<style>` block for a true one-file artifact (adds ~12 KB gzip).
```bash
npm i @picocss/pico@2.1.1   # pin exact; there will never be a 2.1.2
```
**CDN** (jsDelivr serves the npm path, and the archive notice says it stays up):
```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@picocss/pico@2.1.1/css/pico.min.css">
```
Always pin `@2.1.1` in the URL. Swap the filename for any variant, for example `pico.classless.jade.min.css`.

**Sass customization.** `scss/` contains `pico.scss`, `pico.classless.scss`, `pico.conditional.scss`, `pico.fluid.classless.scss` and `pico.colors.scss`. Settings verified in `_settings.scss`: `$theme-color`, `$css-var-prefix` (default `"--pico-"`), `$semantic-root-element`, `$enable-semantic-container`, `$enable-viewport`, `$enable-responsive-spacings`, `$enable-responsive-typography` (default true), `$enable-classes`, `$enable-transitions`, `$enable-important` (default true), `$parent-selector` and `$breakpoints` (sm 576, md 768, lg 1024, xl 1280).
```scss
// load-path form UNVERIFIED: the docs page was not fetched; the setting names are verified
@use "pico" with ($theme-color: "jade", $enable-classes: false, $css-var-prefix: "--ops-");
```
`$css-var-prefix` is the one setting that makes coexistence possible: it renames every token so Pico's variables can't collide with yours.

## Token system

All of these names were extracted from `css/pico.css` 2.1.1 (about 150 unique `--pico-*` variables). Grouped by role:

- **Type.** `--pico-font-family` (defaults to `-sans-serif`: `system-ui, "Segoe UI", Roboto, …`), `--pico-font-family-monospace`, `--pico-font-size` (100%, stepping to 106.25%/112.5%/118.75%/125% at the sm/md/lg/xl breakpoints), `--pico-line-height` (1.5), `--pico-font-weight`, `--pico-h1-color` … `--pico-h6-color`.
- **Surface and text.** `--pico-background-color`, `--pico-color`, `--pico-muted-color`, `--pico-muted-border-color`, `--pico-card-background-color`, `--pico-card-sectioning-background-color`, `--pico-card-border-color`, `--pico-card-box-shadow`, `--pico-text-selection-color`.
- **Intent ramps.** Each of `primary`, `secondary` and `contrast` has the same ten-slot ramp: `--pico-primary`, `-background`, `-border`, `-underline`, `-hover`, `-hover-background`, `-hover-border`, `-hover-underline`, `-focus`, `-inverse`.
- **Shape and space.** `--pico-border-radius` (0.25rem), `--pico-border-width` (0.0625rem), `--pico-outline-width` (0.125rem), `--pico-spacing` (1rem), `--pico-typography-spacing-vertical`, `--pico-block-spacing-vertical`, `--pico-block-spacing-horizontal`, `--pico-grid-column-gap`, `--pico-grid-row-gap`, `--pico-transition` (0.2s ease-in-out).
- **Forms.** `--pico-form-element-spacing-vertical` (0.75rem), `--pico-form-element-spacing-horizontal` (1rem), `--pico-form-element-background-color`, `-border-color`, `-color`, `-placeholder-color`, `-active-*`, `-focus-color`, `-disabled-opacity`, `-valid-*`, `-invalid-*`, `--pico-switch-*`, `--pico-range-*`.
- **Components.** `--pico-table-border-color`, `--pico-table-row-stripped-background-color` (sic), `--pico-progress-background-color`, `--pico-progress-color`, `--pico-modal-overlay-background-color`, `--pico-modal-overlay-backdrop-filter`, `--pico-dropdown-*`, `--pico-accordion-*`, `--pico-tooltip-*`, `--pico-code-*`, `--pico-mark-*`, `--pico-ins-color`, `--pico-del-color`.
- **Icons.** Inline SVG data URIs: `--pico-icon-checkbox`, `-chevron`, `-close`, `-date`, `-time`, `-search`, `-valid`, `-invalid`, `-loading`, `-minus`.

**Dark mode is a three-state attribute on `<html>`:**
- No `data-theme`: follows `@media (prefers-color-scheme: dark)` via `:root:not([data-theme])`.
- `data-theme="dark"`: forces dark (`[data-theme=dark] { color-scheme: dark; … }`).
- `data-theme="light"`: forces light.

Verified dark values: background `rgb(19, 22.5, 30.5)`, text `#c2c7d0`, muted `#7b8495`, primary `#01aaff`, card `#181c25`, form-element background `rgb(28, 33, 43.5)`.

To override, use `:root[data-theme=dark]`. Its specificity (0,2,0) beats Pico's `[data-theme=dark]` (0,1,0) regardless of load order.

## Signature patterns worth stealing

These are worth stealing even if you never load the file.

1. **ARIA as the styling API.** `aria-invalid="true"` turns a field red and adds a valid/invalid icon. `aria-busy="true"` turns a button into a spinner. `role="switch"` on a checkbox renders a toggle (2.25em × 1.25em). `role="group"` fuses inputs and buttons into one bar. The state you must set for accessibility is the same state that drives the visuals, so the a11y markup can't drift from the look.
2. **One height formula for every control.** `height: calc(1rem * var(--pico-line-height) + var(--pico-form-element-spacing-vertical) * 2 + var(--pico-border-width) * 2)` gives 24 + 24 + 2 = **50px at a 16px root**. Inputs, selects and buttons align on a row with no per-component tuning. Change one token and every control moves together.
3. **`<dialog>` as the overlay.** `dialog` is `position:fixed; inset:0; display:flex; z-index:999` with centered content. The card is `dialog > article`, with `header` holding a `.close` or `rel=prev` button and `footer` holding the action buttons. `dialog:not([open])` hides it. Open it with native `showModal()`; the `.modal-is-open/-opening/-closing` classes on `<html>` exist for scroll-lock and animation, toggled by your own JS.
4. **`<details>` as accordion and dropdown.** A plain `details` is an accordion (`--pico-accordion-*`). `details.dropdown` inside `nav` is a menu. `summary[role=button]` makes the trigger look like a button. There's no JS and keyboard support comes for free.
5. **`<progress>` with a reduced-motion-aware indeterminate state.** The striped animation is wrapped in `@media (prefers-reduced-motion: no-preference)`, so it only runs when the user has not asked for less motion.
6. **Tooltips with zero JS.** `data-tooltip="…"` plus `data-placement`.
7. **Intent ramps.** Ten named slots per intent (base, background, border, underline, hover ×4, focus, inverse) is a cleaner contract than ad-hoc hover colors. Copy that shape into your own token sets.

## Adopt verdict per surface

| Surface | Verdict |
|---|---|
| Internal one-file tools (cockpits, reports, dashboards) | **ADOPT (vendored 2.1.1).** Fastest route to accessible, dark-aware, decent-looking semantic HTML. Being frozen doesn't hurt a tool you own. |
| Alt. Ego (Capacitor, bespoke dark/cinematic tokens, CSS-only motion) | **DON'T ADOPT. Steal patterns only.** It conflicts on root background and font, global tokens, element defaults and the motion kill-switch (see Gotchas). Not even the conditional build isolates it. |
| React + TS + Tailwind v4 prototypes | **Irrelevant.** Tailwind Preflight and Pico's element styles would fight over the same elements. Use the component library instead. |
| Next.js production | **No.** Archived dependency, global element styles, no cascade layers. |

**Working single-file internal dashboard.** Dark, dense, controls kept at ≥48px, accent retuned. Copy-paste runnable:
```html
<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Fleet Cockpit</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@picocss/pico@2.1.1/css/pico.min.css">
<style>
  :root[data-theme=dark]{                 /* 0,2,0 beats Pico's [data-theme=dark] */
    --pico-font-size:87.5%;               /* kills the 106-125% desktop upscale: dense */
    --pico-background-color:#0b0d12; --pico-card-background-color:#12151c;
    --pico-card-sectioning-background-color:#161a23;
    --pico-primary:#7dd3fc; --pico-primary-background:#0369a1; --pico-primary-hover-background:#0284c7;
    --pico-spacing:.75rem; --pico-typography-spacing-vertical:.5rem;
    --pico-border-radius:.375rem;
    --pico-font-family-monospace: ui-monospace, Consolas, monospace;
  }
  /* 14px root makes controls ~44px; floor them at 48 (min-height beats Pico's height calc) */
  button,input:not([type=checkbox],[type=radio]),select,[role=button],summary[role=button]{min-height:48px}
  label:has([type=checkbox]){min-height:48px;display:flex;align-items:center} /* whole label = target */
  .kpi{font:600 1.75rem/1 var(--pico-font-family-monospace);margin:0}
  article{margin:0} td,th{padding:.4rem .6rem;font-variant-numeric:tabular-nums}
  .grid{grid-template-columns:repeat(auto-fit,minmax(10rem,1fr))}
</style>
</head>
<body>
<header class="container-fluid">
  <nav>
    <ul><li><strong>Fleet</strong></li></ul>
    <ul>
      <li><details class="dropdown"><summary>Range</summary>
        <ul><li><a href="#">24h</a></li><li><a href="#">7d</a></li><li><a href="#">30d</a></li></ul></details></li>
      <li><button id="refresh" class="outline">Refresh</button></li>
    </ul>
  </nav>
</header>
<main class="container-fluid">
  <section class="grid">
    <article><small>Loops live</small><p class="kpi">13</p></article>
    <article><small>Spend today</small><p class="kpi">$4.20</p></article>
    <article><small>Failures 24h</small><p class="kpi" data-tooltip="2 stream stalls, 1 timeout">3</p></article>
    <article><small>Queue</small><p class="kpi">41</p><progress value="41" max="100"></progress></article>
  </section>
  <form role="search" onsubmit="return false">
    <input type="search" name="q" placeholder="Filter loops" aria-label="Filter loops">
    <input type="submit" value="Go">
  </form>
  <label><input type="checkbox" role="switch" checked> Show paused</label>
  <div class="overflow-auto">
    <table class="striped">
      <thead><tr><th scope="col">Loop</th><th scope="col">Owner</th><th scope="col">Last run</th><th scope="col">Status</th></tr></thead>
      <tbody>
        <tr><td>rev-engine</td><td>auctus</td><td>02:00</td><td>ok</td></tr>
        <tr><td>goal-runner</td><td>forge</td><td>02:00</td><td><mark>retry</mark></td></tr>
      </tbody>
    </table>
  </div>
  <button id="open">Pause loop…</button>
  <dialog id="dlg">
    <article>
      <header><button class="close" aria-label="Close" rel="prev" onclick="dlg.close()"></button>
        <p><strong>Pause rev-engine?</strong></p></header>
      <p>It skips tonight's 02:00 run. Resume any time.</p>
      <footer><button class="secondary" onclick="dlg.close()">Cancel</button>
        <button onclick="dlg.close()">Pause</button></footer>
    </article>
  </dialog>
</main>
<script>
  const dlg = document.getElementById('dlg');
  document.getElementById('open').onclick = () => dlg.showModal();
  document.getElementById('refresh').onclick = e => {
    e.target.setAttribute('aria-busy','true');
    setTimeout(()=>e.target.removeAttribute('aria-busy'),800);
  };
</script>
</body>
</html>
```

## Gotchas

- **Archived.** Bugs found from today on are yours to patch. Vendor the file, pin `2.1.1` and never float a version. An alias like `@picocss/pico@2` is harmless only because no 2.x will ever ship.
- **Text grows on wide screens.** `--pico-font-size` steps 100% → 125% between 576px and 1280px, so a dashboard on a 1440px monitor renders at a 20px root and looks airy. Pin `--pico-font-size` (see example) or build with `$enable-responsive-typography: false`.
- **Small checkboxes and radios.** They are `1.25em` square, about 20px. That passes WCAG 2.2 AA 2.5.8 (24px via spacing or label), but not Kenneth's 48px floor unless the `<label>` wraps the input and is itself 48px tall. The switch is 2.25em × 1.25em, so the same fix applies.
- **Dense means under 48.** Dropping `--pico-form-element-spacing-vertical` or the root size shrinks every control in lockstep: at a 14px root it's about 44px. Add a `min-height:48px` floor; it beats Pico's `height: calc(...)`.
- **The reduced-motion block uses `!important` on every element.** Under `prefers-reduced-motion: reduce`, `*:not([aria-busy=true])` gets `animation-duration:1ms !important; transition-duration:0s !important` and more. That flattens every animation and transition on the page, including any bespoke reduced-motion fallback that still fades. This is fatal for Alt. Ego's CSS-only motion layer, and the file contains 20 `!important` declarations in total.
- **Conditional build leaks** onto the root (background, font, `body` and `main` rules, global `--pico-*` and `[data-theme]` blocks). `$parent-selector` doesn't wrap `:root` either. The only real isolation is `$css-var-prefix` plus your own reset, or a shadow root, since `:host` selectors are present.
- **Specificity.** Pico's dark tokens sit on `[data-theme=dark]` and the auto-dark ones on `:root:not([data-theme])`. Overrides on plain `:root` lose in dark mode. Target `:root[data-theme=dark]`, or both selectors when following the OS setting.
- **No cascade layers.** Pico's element selectors compete with Tailwind Preflight and with any component CSS at equal or near-equal specificity, so load order decides the winner.
- **Modal JS is DIY.** The `.modal-is-open` classes are only styles; scroll lock and open/close animation timing are your code.
- **Focus styling** uses `--pico-*-focus` box-shadow rings, and several rules set `outline: none`. Verify visible focus on custom components before claiming AA.

## Use / don't use

| Context | Call |
|---|---|
| Internal one-file tools: cockpits, reports, `/dash`-style pages, one-off HTML | **Use.** Vendored or pinned-CDN 2.1.1, `data-theme="dark"`, override tokens on `:root[data-theme=dark]`, add the 48px floor. |
| Alt. Ego (Capacitor WebKit, bespoke dark/cinematic tokens, CSS-only motion) | **Don't use.** Steal the ARIA-as-state pattern, the single control-height formula, the `<dialog>`/`<details>` patterns and the ten-slot intent ramp, and implement them in its own token system. |
| Prototypes (React + TS + Tailwind v4) | **Don't use.** Preflight conflict, and Tailwind already covers this ground. |
| Next.js production (PropSignal, client portal, Wall Street OS) | **Don't use.** Unmaintained global stylesheet. |
| Anything you might want to fork | Fork under a new name. The MIT license covers the code but not the "Pico CSS" name or logo. |

## Sources (actually fetched 2026-10-16)

- https://registry.npmjs.org/@picocss/pico/latest (version 2.1.1, MIT, author, main `css/pico.min.css`)
- https://registry.npmjs.org/@picocss/pico (dist-tags and publish dates: 2.1.0 and 2.1.1 both 2025-03-15)
- https://registry.npmjs.org/@picocss/pico/-/pico-2.1.1.tgz (unpacked and grepped: every variable, selector, size and setting above)
- https://api.github.com/repos/picocss/pico (`archived: true`, 16,844 stars, pushed 2026-10-04)
- https://api.github.com/repos/picocss/pico/commits (2026-10-04 "docs: add end of maintenance notice")
- https://raw.githubusercontent.com/picocss/pico/main/README.md ("Pico CSS is no longer maintained", v2.1.1 is the final release)
- picocss.com documentation pages were **not** fetched. The CDN URL is derived from the npm file path plus the README's statement that jsDelivr stays online.
