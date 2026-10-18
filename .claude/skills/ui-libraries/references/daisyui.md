# daisyUI — Tailwind plugin that turns `btn`, `card`, `modal`, `drawer` into class names, with a semantic theme palette
> Verified 2026-10-18 · **daisyui 5.7.50** (npm `latest`) · MIT, copyright Pouya Saadeghi (registry + LICENSE file) · active (GitHub 42,622 stars, not archived, last push 2026-10-17). Paid add-ons exist (templates, Charts, Figma library) but the core is free.

Status in one line: healthy, MIT, Tailwind v4 plugin. Its real value is the **theme contract** (a 20-name semantic palette plus three radius and two size knobs), not the components. For Kenneth it is a prototype/one-file-tool option, not a production base: the component CSS ships no `prefers-reduced-motion` handling and default controls are 40px.

## What it is

A Tailwind CSS plugin (plus a standalone CSS build) that adds **component class names** on top of Tailwind utilities. You write `<button class="btn btn-primary">` and get a styled button; you still use Tailwind utilities for layout (`w-52`, `p-2`, `shadow-sm`). npm package unpacked size is 2,817,693 bytes (all themes and component files; not what ships to the browser).

| | daisyUI | shadcn/ui (see `shadcn.md`) |
|---|---|---|
| Delivery | Plugin: class names resolve inside Tailwind's build | Copy the component source into your repo, you own it |
| Markup | Plain HTML + classes, framework-agnostic | React components with variants (cva) and a headless base (Radix/Base UI) |
| Behavior | **Almost none**: CSS state tricks plus native elements (`<dialog>`, `<details>`, popover) | Full behavior from the headless layer (focus trap, roving tabindex, typeahead) |
| Theming | One semantic palette via CSS variables, `data-theme` switch, 35 built-in themes | OKLCH token set in `:root` / `.dark`, you edit the file |
| Customize | Override variables or add utilities on the element (`btn px-8`) | Edit the component source |
| Needs React | No | Yes |

Consequence: daisyUI gives you looks, shadcn gives you behavior. They do not stack well (two sets of button styles). Pick one per surface.

## Setup

### Next.js App Router + Tailwind v4 (docs-verified part: the two CSS lines)

```bash
npm i -D daisyui@latest      # pin the exact version in prod, e.g. daisyui@5.7.50
```
```css
/* app/globals.css */
@import "tailwindcss";
@plugin "daisyui";
```
Choose themes with plugin options (verified):
```css
@plugin "daisyui" {
  themes: light --default, dark --prefersdark, cupcake;
}
```
`themes: all` enables all 35; `themes: false` disables every theme and removes daisyUI's colors. Default if you pass nothing: `light` and `dark`. Set `data-theme` on `<html>` (or any element; nesting works).

The install page itself has no Next.js steps; it links to a separate Next.js tutorial that was not fetched. UNVERIFIED: whether it needs anything beyond the two CSS lines (Tailwind v4's own Next setup is `@tailwindcss/postcss`, covered in `shadcn.md`).

### Without Tailwind: prebuilt CSS (CDN page fetched)

```html
<link href="https://cdn.jsdelivr.net/npm/daisyui@5" rel="stylesheet" type="text/css" />
<script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
```
- `daisyui.css` full build: **63 kB compressed** (the page says "compressed", not which codec; UNVERIFIED gzip vs brotli). Includes `light` and `dark`. Other themes: `https://cdn.jsdelivr.net/npm/daisyui@5/themes.css`.
- A pre-combined subset URL exists (base + input, select, toggle, button, checkbox, menu + light theme) at **13.2 kB**, 79% smaller than the full file. Other components are not in it.
- Every part is a separate file under `https://cdn.jsdelivr.net/npm/daisyui@5/` (verified paths: `components/button.css`, `theme/dark.css`).
- **The daisyUI CSS alone works without Tailwind** for component classes (`btn`, `modal`, `dropdown`). The docs' recommended snippet still adds the Tailwind browser script for the utilities you put next to them (`w-52`, `p-2`, `z-1`); whether components render correctly with the CSS file only is UNVERIFIED for any class that relies on Tailwind utilities inside the markup. Variant classes like `is-drawer-open:` / `is-drawer-close:` are **not in the CDN files** (docs, verbatim).
- `@tailwindcss/browser` compiles in the browser at runtime. UNVERIFIED: its size, and whether it is acceptable inside a Capacitor bundle (it is a JS compiler on every page load; do not ship it in Alt. Ego).
- The CDN example loads from the network. Per repo rules, vendor the files for anything that must run from a file or offline.

## Token system / behavior

### Palette (names verified from the themes doc)

`base-100`, `base-200`, `base-300`, `base-content`; and `primary`, `secondary`, `accent`, `neutral`, `info`, `success`, `warning`, `error`, each with a `-content` partner. All are CSS variables `--color-<name>` holding OKLCH. Tailwind utilities are generated from them (`bg-base-100`, `text-primary-content`, `border-base-300`; the `bg-`/`text-` pattern is standard Tailwind v4 theme behavior, UNVERIFIED for daisyUI specifically beyond the colors doc not fetched).

Rule baked into the contract: every surface color has a `-content` color that is the readable text on it. `base-100` is the page, `base-200` and `base-300` are progressively darker (light themes) or different steps for nested surfaces (cards, menus, wells).

### Custom theme block (verbatim structure and doc example values)

```css
@plugin "daisyui/theme" {
  name: "mytheme";
  default: true;
  prefersdark: false;
  color-scheme: light;
  --color-base-100: oklch(98% 0.02 240);
  --color-base-200: oklch(95% 0.03 240);
  --color-base-300: oklch(92% 0.04 240);
  --color-base-content: oklch(20% 0.05 240);
  --color-primary: oklch(55% 0.3 240);
  --color-primary-content: oklch(98% 0.01 240);
  /* secondary, accent, neutral, info, success, warning, error: same pairs */
  --radius-selector: 1rem;   /* checkbox, toggle, badge */
  --radius-field: 0.25rem;   /* button, input, select, tab */
  --radius-box: 0.5rem;      /* card, modal, alert */
  --size-selector: 0.25rem;
  --size-field: 0.25rem;
  --border: 1px;
  --depth: 1;                /* 0 or 1: the 3D-ish button shadow */
  --noise: 0;                /* 0 or 1: grain overlay */
}
```
Same block with a built-in name (`name: "light";`) edits that theme; unset values inherit. The values above are the docs' *example* values, not the defaults of `light`. Built-in `dark` (fetched): `--color-base-100: oklch(25.33% 0.016 252.42)`, `--color-primary: oklch(58% 0.233 277.117)`; rest of that file not retrievable verbatim (UNVERIFIED).

### Built-in themes (35, verbatim list)

light, dark, cupcake, bumblebee, emerald, corporate, synthwave, retro, cyberpunk, valentine, halloween, garden, forest, aqua, lofi, pastel, fantasy, wireframe, black, luxury, dracula, cmyk, autumn, business, acid, lemonade, night, coffee, winter, dim, nord, sunset, caramellatte, abyss, silk. Dark candidates for a cinematic look: `black`, `night`, `dim`, `abyss`, `luxury`, `dracula`. Not evaluated visually.

### Sizing: one knob drives every control (from `components/button.css`)

`.btn { --size: calc(var(--size-field, .25rem) * 10); height: var(--size); }`

| Class | `--size` multiplier | Height at default `--size-field` (.25rem, 16px root) | font-size | padding-inline |
|---|---|---|---|---|
| `btn-xs` | 6 | 24px | .6875rem | .5rem |
| `btn-sm` | 8 | 32px | .75rem | .75rem |
| `btn-md` (default) | 10 | **40px** | .875rem | 1rem |
| `btn-lg` | 12 | 48px | 1.125rem | 1.25rem |
| `btn-xl` | 14 | 56px | 1.375rem | 1.5rem |

Arithmetic is mine from the verified formula. **Default is 40px, below Kenneth's 48px floor.** Two fixes: `btn-lg` per element (48px, 18px font), or set `--size-field: 0.3rem` in the theme block (0.3 × 10 × 16 = 48px; it also scales inputs/selects built on the same variable, UNVERIFIED for input.css, not fetched). The button has **no `min-height`** and `touch-action: manipulation`; the `:active` state applies `translate: 0 .5px`.

Other verified button facts: `font-weight: 600`; `transition-duration: .2s` with `cubic-bezier(0,0,.2,1)`; hover effects are inside `@media (hover:hover)` (good for touch); focus ring is `outline-width: 2px; outline-style: solid; outline-offset: 2px` with the button's own color (`:focus-visible` and `:has(:focus-visible)`); **the stylesheet contains no `prefers-reduced-motion` query**. Default radius for buttons is `var(--radius-field)`.

## Signature patterns

1. **Semantic palette with a `-content` pair for every role.** 20 names cover every UI. A theme is ~25 variables; switching is one attribute. Steal the contract, not the hues.
2. **Three radius roles (`selector`, `field`, `box`) and two size roles (`selector`, `field`).** Component radius is chosen by role, so one edit re-shapes the whole kit. Better than per-component radii.
3. **`--depth` and `--noise` as 0/1 switches** for the physical feel (button bevel shadow, grain). Dark/cinematic: `--depth: 0`.
4. **Modifier-class grammar**: `btn` (component) + `btn-primary` (color) + `btn-outline` (style) + `btn-lg` (size) + `btn-wide` / `btn-block` (layout). Learnable in an hour; the whole kit follows it.
5. **`--btn-*` variables as the override surface** (`--btn-bg`, `--btn-fg`, `--btn-color`, `--btn-border`, `--btn-shadow`). Restyle one button without fighting specificity.
6. **Native-element-first overlays** (`<dialog>`, `<details>`, `popover`), with the older CSS-only hacks kept as legacy. See the table below.
7. **Nested `data-theme`**: any subtree can be a different theme (`<html data-theme="dark"><div data-theme="light">`), which maps directly to "one accent per world" in Alt. Ego.

### Pure CSS vs needs JS, and what each trick costs (docs fetched)

| Component | Method | JS? | Accessibility cost (as stated by the docs unless marked) |
|---|---|---|---|
| Modal | `<dialog class="modal">` + `ID.showModal()` / `form method="dialog"` | one inline call to open | Docs' recommended method, called accessible. Esc closes, background interaction locked. |
| Modal | `popover` attribute + `popovertarget` | none | Esc closes, **background not locked**. |
| Modal | hidden `modal-toggle` checkbox + `<label for>` | none | **Legacy.** Esc does not close, background not locked. Focus trap/return: not provided (UNVERIFIED, docs silent but nothing implements it). |
| Modal | `<a href="#id">` | none | **Legacy.** No Esc, no lock, closing scrolls the page to top, "may not work well in some SPA frameworks". |
| Dropdown | `<details class="dropdown"><summary>` | none | Native disclosure semantics; keyboard works. Does not auto-close on outside click or Esc (UNVERIFIED, standard `<details>` behavior; daisyUI adds none). |
| Dropdown | `popover` + CSS anchor positioning (`anchor-name`, `position-anchor`) | none | Top layer, no z-index or clipping problems. Anchor positioning needs a browser version check (UNVERIFIED; see BCD, not fetched). |
| Dropdown | `.dropdown` with `tabindex="0" role="button"` trigger, content shows via `:focus-within` | none | Hides when focus leaves; **do not put a `<dialog>` or anything that steals focus inside**. Trigger is a `div` because "Safari has a long-standing CSS bug that stops button elements from receiving focus" (docs). Closing after a click needs `document.activeElement.blur()`. Not a real menu: no arrow-key roving, no typeahead (UNVERIFIED but nothing in the markup provides it). |
| Drawer | hidden `drawer-toggle` checkbox + `<label for>` overlay | none | Docs add `aria-label="close sidebar"` on the overlay label. A checkbox is exposed to assistive tech as a checkbox, not a dialog; no focus trap, no Esc, no `inert` on the page (UNVERIFIED: docs silent; the markup has none of these). |
| Tabs, collapse, toggle, swap | radio/checkbox state | none | Native radio keyboard (arrows) is real behavior; collapse/swap are checkbox tricks (UNVERIFIED for ARIA). |

The docs do not state an accessibility policy or WCAG target on the pages fetched. Their stance is implicit: native elements recommended, legacy hacks labelled "legacy", `aria-label` on icon/overlay controls. Treat everything beyond that as DIY.

## Replicate without the dependency

### Theme block mapped onto Alt. Ego's `--w-accent`

daisyUI's roles as plain CSS variables, one accent per world. Paste into the single document; no Tailwind. `--w-accent` default is violet; set `data-world="astra|higher|brother"` to swap it.

```css
:root{
  --w-accent: #9D7FFF;                           /* Astra violet (ratified) */
  color-scheme: dark;
  /* daisyUI roles -> our names */
  --d-base-100: oklch(16% 0.012 270);            /* page            (daisy base-100)  */
  --d-base-200: oklch(20% 0.014 270);            /* card / well     (base-200)        */
  --d-base-300: oklch(26% 0.016 270);            /* border / nested (base-300)        */
  --d-content:  oklch(95% 0.01 270);             /* text on base    (base-content)    */
  --d-primary:  var(--w-accent);                 /* primary                           */
  --d-primary-content: #0B0B12;                  /* dark text on every accent fill, see note */
  --d-radius-selector: 999px;                    /* radius-selector */
  --d-radius-field: 12px;                        /* radius-field    */
  --d-radius-box: 20px;                          /* radius-box      */
  --d-field: 48px;                               /* size-field x 10 -> our 48px floor   */
  --d-border: 1px;
}
[data-world="higher"]   { --w-accent: #6FE2FF; }  /* Higher-Self cyan (ratified) */
[data-world="brother"]  { --w-accent: #E8B84B; }  /* Brotherhood gold (ratified) */
```
Note: accent hexes are the ratified ones from `areas/learning/altego-ui/principles.md`. Measured WCAG 2 contrast of `#0B0B12` text on each fill (JARVIS, 2026-10-18): violet 6.46:1, cyan 13.07:1, gold 10.64:1, so all pass AA. White text on violet is only 3.04:1, so never put white on an accent fill. The `--d-*` prefix avoids colliding with `--w-*`. Gold and cyan at this lightness want dark content text; violet at 68% also does (daisyUI itself pairs light primaries with `oklch(98% ...)` content only on mid-lightness fills).

### One CSS-only component, done accessibly: disclosure menu on `<details>`

Why this one: it is daisyUI's cleanest no-JS pattern, works on iOS 15 (`<details>` has no version risk; I did not fetch BCD, so the iOS 15 verdict is **UNVERIFIED but low risk**), and avoids the checkbox and focus-hack traps. It is a *disclosure*, not an ARIA menu: do not add `role="menu"`.

```html
<details class="d-disc" data-test="disc">
  <summary data-test="trigger">Account</summary>
  <ul class="d-panel" data-test="panel">
    <li><a href="#profile">Profile</a></li>
    <li><a href="#billing">Billing</a></li>
    <li><a href="#out">Sign out</a></li>
  </ul>
</details>
<style>
.d-disc{position:relative;display:inline-block}
.d-disc>summary{
  list-style:none;display:inline-flex;align-items:center;
  min-height:var(--d-field);min-width:48px;padding-inline:1.25rem;
  background:var(--d-base-200);color:var(--d-content);
  border:var(--d-border) solid var(--d-base-300);border-radius:var(--d-radius-field);
  font:600 .9375rem/1 system-ui,sans-serif;cursor:pointer;touch-action:manipulation;
}
.d-disc>summary::-webkit-details-marker{display:none}      /* old WebKit marker */
.d-disc>summary:focus-visible{
  outline:2px solid var(--w-accent);outline-offset:2px;
}
@media (forced-colors:active){ .d-disc>summary:focus-visible{outline-color:Highlight} }
.d-panel{
  position:absolute;inset-block-start:calc(100% + 6px);inset-inline-start:0;z-index:10;
  min-width:13rem;margin:0;padding:6px;list-style:none;
  background:var(--d-base-200);border:var(--d-border) solid var(--d-base-300);
  border-radius:var(--d-radius-box);
}
.d-panel a{
  display:flex;align-items:center;min-height:48px;padding-inline:14px;
  color:var(--d-content);text-decoration:none;border-radius:var(--d-radius-field);
}
.d-panel a:hover{background:var(--d-base-300)}
.d-panel a:focus-visible{outline:2px solid var(--w-accent);outline-offset:-2px}
@media (forced-colors:active){ .d-panel{border-color:CanvasText} }
.d-disc[open]>.d-panel{animation:d-in .16s cubic-bezier(0,0,.2,1)}
@keyframes d-in{from{opacity:0;transform:translateY(-4px)}}
@media (prefers-reduced-motion:reduce){ .d-disc[open]>.d-panel{animation:none} }
</style>
<script>
/* optional, ~6 lines: Esc closes and returns focus; outside click closes. Without it the menu still works. */
document.addEventListener('keydown',e=>{
  const d=document.querySelector('.d-disc[open]');
  if(e.key==='Escape'&&d){d.open=false;d.querySelector('summary').focus();}
});
document.addEventListener('click',e=>{
  const d=document.querySelector('.d-disc[open]');
  if(d&&!d.contains(e.target))d.open=false;
});
</script>
```
What this fixes relative to daisyUI's three dropdown methods: real `<summary>` (no `div role=button` Safari workaround), no `:focus-within` dependency so `<dialog>` content inside works, 48px floor, reduced motion, forced-colors ring. What it still lacks: arrow-key navigation (it is links in a list, tab order is correct), which is fine for disclosure and wrong for an ARIA menu. For the full APG menu use the pattern files, not this.

## Gotchas

- **Checkbox/anchor hacks are legacy by the docs' own label.** Modal-by-checkbox has no Esc and no scroll lock; modal-by-anchor jumps to top on close. The drawer is *still* the checkbox hack in the current docs (no `<dialog>` or popover variant was shown), so the drawer inherits all of that. For any drawer that overlays content, hand-roll on `<dialog>` instead.
- **No reduced-motion handling in `button.css`** (verified: zero `prefers-reduced-motion` rules; transitions `.2s`, `:active` translate). Other component files not scanned. Add a global rule, unlike Pico's `!important` version, this one is yours to scope.
- **Default control height is 40px, `btn-sm` is 32px, `btn-xs` is 24px.** All under 48. Do not use `-sm` or `-xs` on touch surfaces.
- **Focus-hack dropdown breaks with focus-stealing children** (docs: "Don't place elements inside it that take focus away, such as a `<dialog>`"), and the trigger is a `div role="button"`, so keyboard activation (Enter and Space) depends on you adding it (UNVERIFIED that a bare `div tabindex=0` activates on keypress; native `div` does not).
- **Scrollbar gutter on Firefox.** Opening a modal or drawer adds a gutter to avoid layout shift; Firefox needs `scrollbar-gutter: stable` or `unset` on `:root` set manually (docs).
- **CDN build omits daisyUI variant classes** (`is-drawer-open:`, `is-drawer-close:`) and runs the Tailwind compiler in the browser. Fine for a one-file prototype, not for a shipping bundle.
- **Class soup in markup.** Utilities and component classes mix (`menu dropdown-content bg-base-100 rounded-box z-1 w-52 p-2 shadow-sm`). Harder to restyle globally than a token-only kit.
- **Dev-time mismatch with shadcn.** Both define `--color-*`-style variables in Tailwind v4; running both leaves two palettes. Do not mix on one page.
- **Component CSS is global** (class names like `.btn`, `.card`, `.modal`, `.menu`). Collisions with any existing stylesheet using those names, including Alt. Ego's. UNVERIFIED whether the plugin offers a prefix option; not on the pages fetched.
- **Paid tier is separate and not needed.** Store (fetched) lists templates ($19 to "from $69"), daisyUI Charts ("from $39"), Official Figma Library ("from $49"). License terms for those were not on the page. Do not copy paid template source into repos.

## Use / don't use

| Surface | Call | Why |
|---|---|---|
| **Alt. Ego production** (single HTML + CSS + vanilla JS, Capacitor, iOS 15 floor, CSS-only motion) | **Don't adopt. Replicate the theme contract** (block above). | The full CSS is 63 kB for classes you will restyle anyway, the CDN path needs the Tailwind browser compiler, the drawer/modal-by-checkbox are inaccessible, no reduced-motion, 40px controls, global class names. Steal: role-based radius/size variables, `-content` pairing, nested `data-theme` for per-world accents. |
| **Next.js production** (Auctus portal, PropSignal, WSO) | **Don't, use shadcn.** | No headless behavior layer (no focus trap, no menu keyboard model), and two palettes clash with shadcn. If a client demands daisyUI, scope it to marketing pages only. |
| **Prototype** (React + TS + Tailwind v4 + Motion) | **Optional; shadcn + motion stays the default.** | daisyUI is the fastest way to get a themed, plausible-looking page with zero JS and 35 themes for exploring palettes. Use `btn-lg`, `dark` or `black`, and a custom theme block. Switch to shadcn before it becomes real. |
| **Internal one-file tools** (cockpits) | **Pico (`pico.md`) first.** daisyUI is the fallback if you need richer pieces (stats, badges, tabs, steps) and accept the CDN pair, vendored. | Pico styles semantic HTML with no classes and ships ~11.7 kB gz classless (from `pico.md`); daisyUI needs 63 kB plus the Tailwind browser script, or the 13.2 kB subset with a fixed component list. For a dense cockpit, set `--size-field` to taste and use `btn-lg`/default as the floor. |
| **Marketing** (Auctus static site) | **Not needed.** | One signature effect beats a kit. |

Decision rule: if the page must work offline from a file and stay small, use Pico or hand-written tokens; if it already runs Tailwind and the page is disposable, daisyUI; if it ships and a user will rely on it, shadcn/Base UI for behavior.

## Sources (actually fetched 2026-10-18)

- https://registry.npmjs.org/daisyui/latest (5.7.50, MIT, unpackedSize 2,817,693)
- https://raw.githubusercontent.com/saadeghi/daisyui/master/LICENSE (MIT, Pouya Saadeghi, 2020)
- https://api.github.com/repos/saadeghi/daisyui (42,622 stars, not archived, pushed 2026-10-17, MIT)
- https://daisyui.com/docs/install/ (`@import "tailwindcss"; @plugin "daisyui";`)
- https://daisyui.com/docs/themes/ (35 themes, plugin options, custom theme block, color names)
- https://daisyui.com/docs/cdn/ (CDN tags, 63 kB / 13.2 kB, themes.css, variant-class exclusion)
- https://daisyui.com/components/modal/ (four modal methods, Esc/lock behavior, recommendation)
- https://daisyui.com/components/dropdown/ (details, popover + anchor, focus/tabindex, Safari note)
- https://daisyui.com/components/drawer/ (checkbox drawer, aria-label, scrollbar-gutter note)
- https://cdn.jsdelivr.net/npm/daisyui@5/components/button.css (sizes, focus ring, no reduced-motion)
- https://cdn.jsdelivr.net/npm/daisyui@5/theme/dark.css (two values only; the tool would not quote the full file)
- https://daisyui.com/store/ (paid products and prices)
- Not fetched: the Next.js install tutorial, the colors doc, input/select/tabs/collapse component CSS, MDN BCD for `<details>`, popover and anchor positioning.
