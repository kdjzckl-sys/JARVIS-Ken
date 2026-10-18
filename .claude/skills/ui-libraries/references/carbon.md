# IBM Carbon — the dense, flat, layer-token system built for enterprise data UIs
> Verified 2026-10-16 · Carbon v11 · `@carbon/react` 1.118.0 · `@carbon/styles` 1.117.0 · `@carbon/themes` 11.83.0 · `@carbon/type` 11.69.0 · `@carbon/motion` 11.54.0 · `@carbon/layout` 11.61.0 · `@carbon/grid` 11.64.0 · `@carbon/charts-react` 1.27.21 · license **Apache-2.0** (read from npm metadata + package LICENSE headers) · all actively published. Values below were read from the published npm tarballs, not from docs prose.

## Philosophy in 5 lines
1. Tokens are **roles, not colors**: you write `$layer-01`, never `#262626`; the theme decides the hex.
2. Depth is expressed by **layering** (each nested surface steps one gray), not by shadows. Everything is flat and square.
3. Two registers everywhere: **productive** ("efficiency and responsiveness… subtle and out of the way", for task focus) and **expressive** ("enthusiastic, vibrant, and highly visible", "for occasional, important moments"). Quotes are from the motion page and apply to type too.
4. One 8px mini-unit (`miniUnit = 8` in `@carbon/layout`) drives spacing, sizes and the 2x grid.
5. Density is a first-class setting: components take `size` (xs → xl) instead of being restyled.

## Token architecture (real names like $background, $layer-01, $text-primary, $interactive)
- **Theme tokens** (235 per theme in g100): `background`, `background-hover|active|selected|inverse|brand`, `layer-01..03`, `layer-hover-0x`, `layer-active-0x`, `layer-selected-0x`, `layer-selected-hover-0x`, `layer-accent-0x`, `layer-background-0x`, `field-01..03`, `border-subtle-00..03`, `border-strong-01..03`, `border-interactive`, `border-inverse`, `text-primary|secondary|placeholder|helper|on-color|disabled|error|inverse`, `link-primary(-hover)`, `icon-primary|secondary`, `interactive`, `focus`, `focus-inset`, `highlight`, `support-error|success|warning|info|caution-major`, `overlay`, `skeleton-background|element`, `shadow`, `toggle-off`, plus `ai-*` and `chat-*` sets.
- **Component tokens** live separately (`_button-tokens.scss`, notification, tag, status, content-switcher): `button-primary` `#0f62fe` (all 4 themes), `button-primary-hover` `#0050e6`, `button-primary-active` `#002d9c`.
- **Contextual layer tokens**: `$layer`, `$layer-hover`, `$layer-accent`, `$layer-selected`, `$field`… resolve to `-01/-02/-03` depending on nesting. CSS classes `.cds--layer-one|two|three` (the `<Layer>` React component) re-emit them; `.cds--layer__with-background` paints `$layer-background`.
- **CSS output**: prefix is `cds` (`$prefix: 'cds'` in `@carbon/styles/scss/_config.scss`), so tokens become `--cds-background`, `--cds-layer-01`, etc. Zone classes `.cds--white|g10|g90|g100` set `background-color`, `color` and `color-scheme` (`light` for white/g10, `dark` for g90/g100).

## Color (themes, layering model, real hex for g100/g90 core roles)
Four themes: **White** and **Gray 10** (light), **Gray 90** and **Gray 100** (dark). Layering rule: light themes alternate white/gray-10; dark themes step **up** one gray per layer.

| token | white | g10 | g90 | g100 |
|---|---|---|---|---|
| background | #ffffff | #f4f4f4 | #262626 | #161616 |
| layer-01 | #f4f4f4 | #ffffff | #393939 | #262626 |
| layer-02 | #ffffff | #f4f4f4 | #525252 | #393939 |
| layer-03 | #f4f4f4 | #ffffff | #6f6f6f | #525252 |
| layer-hover-01 | #e8e8e8 | #e8e8e8 | #474747 | #333333 |
| layer-selected-01 / layer-accent-01 | #e0e0e0 | #e0e0e0 | #525252 | #393939 |
| field-01 | #f4f4f4 | #ffffff | #393939 | #262626 |
| border-subtle-01 | #c6c6c6 | #e0e0e0 | #6f6f6f | #525252 |
| border-strong-01 | #8d8d8d | #8d8d8d | #8d8d8d | #6f6f6f |
| text-primary | #161616 | #161616 | #f4f4f4 | #f4f4f4 |
| text-secondary | #525252 | #525252 | #c6c6c6 | #c6c6c6 |
| text-helper | #6f6f6f | #6f6f6f | #c6c6c6 | #a8a8a8 |
| text-placeholder | rgba(22,22,22,.4) | same | rgba(244,244,244,.4) | same |
| interactive / border-interactive | #0f62fe | #0f62fe | #4589ff | #4589ff |
| link-primary | #0f62fe | #0f62fe | #78a9ff | #78a9ff |
| focus / focus-inset | #0f62fe / #fff | same | #ffffff / #161616 | #ffffff / #161616 |
| highlight | #d0e2ff | #d0e2ff | #002d9c | #001d6c |
| support-error / success / warning / info | #da1e28 / #24a148 / #f1c21b / #0043ce | same | #ff8389 / #42be65 / #f1c21b / #4589ff | #fa4d56 / #42be65 / #f1c21b / #4589ff |
| background-hover / selected | rgba(141,141,141,.12) / .2 | same | rgba(141,141,141,.16) / .24 | same |
| overlay / shadow | rgba(0,0,0,.6) / rgba(0,0,0,.3) | same | rgba(0,0,0,.6) / rgba(0,0,0,.8) | same |

Contrast I computed from these hexes (WCAG formula): g100 `#4589ff` on `#161616` = 5.41:1, on `#262626` = 4.52:1 (barely AA for text); `#ffffff` on `#0f62fe` = 5.0:1; g100 `border-strong-01` `#6f6f6f` on `#161616` = 3.6:1 (passes 3:1 non-text); g100 `text-helper` `#a8a8a8` on `#161616` = 7.61:1.

## Type scale (productive vs expressive sets, real tokens), Spacing ($spacing-01..13 values), 2x grid, Shape, Elevation
**Families** (`@carbon/type`): `'IBM Plex Sans', system-ui, -apple-system, …`, `'IBM Plex Mono', 'Menlo', …`, `'IBM Plex Serif', 'Georgia', …`, plus Plex Sans Condensed / Hebrew. Weights: light 300, regular 400, semibold 600. Base scale (23 steps, px): 12 14 16 18 20 24 28 32 36 42 48 54 60 68 76 84 92 102 112 122 132 144 156.

**Productive set** (fixed size; v11 name = legacy alias):
| token | size | weight | line-height | tracking |
|---|---|---|---|---|
| `label-01` / `helper-text-01` / `legal-01` | 12px | 400 | 1.33333 | 0.32px |
| `code-01` / `code-02` (Plex Mono) | 12 / 14px | 400 | 1.33333 / 1.42857 | 0.32px |
| `body-compact-01` (= bodyShort01) | 14px | 400 | 1.28572 | 0.16px |
| `body-01` (= bodyLong01) | 14px | 400 | 1.42857 | 0.16px |
| `body-compact-02` / `body-02` | 16px | 400 | 1.375 / 1.5 | 0 |
| `heading-compact-01` (= productiveHeading01) | 14px | 600 | 1.28572 | 0.16px |
| `heading-01` | 14px | 600 | 1.42857 | 0.16px |
| `heading-02` | 16px | 600 | 1.5 | 0 |
| `heading-03` / `04` / `05` | 20 / 28 / 32px | 400 | 1.4 / 1.28572 / 1.25 | 0 |
| `heading-06` / `07` | 42 / 54px | 300 | 1.199 | 0 |

**Expressive (fluid) set** — sizes step up at breakpoints: `fluid-heading-03` (= expressiveHeading03) 20px → 24px at `max`; `fluid-heading-04` 28px → 32px at `xlg`; `fluid-heading-05` 32px base, `fluid-heading-06` 32px/600 base (larger at md+); `fluid-paragraph-01` 24px/300/1.334; `fluid-quotation-01` Plex **Serif** 20px/1.3; `fluid-display-01` 42 → 54 (lg) → 60 (xlg) → 76px (max), weight 300; `fluid-display-04` 42 → 68 (md) → 92 (lg) → 122 (xlg) → 156px (max), tracking −0.64px from lg.

**Spacing** (`@carbon/layout`): `$spacing-01` 0.125rem (2) · `02` 0.25rem (4) · `03` 0.5rem (8) · `04` 0.75rem (12) · `05` 1rem (16) · `06` 1.5rem (24) · `07` 2rem (32) · `08` 2.5rem (40) · `09` 3rem (48) · `10` 4rem (64) · `11` 5rem (80) · `12` 6rem (96) · `13` 10rem (160). Fluid: `fluid-spacing-01..04` = 0 / 2vw / 5vw / 10vw. Component sizes: `size-xs` 1.5rem, `sm` 2rem, `md` 2.5rem, `lg` 3rem, `xl` 4rem, `2xl` 5rem. Icons: `icon-size-01` 1rem, `02` 1.25rem.

**2x grid** (`@carbon/layout` breakpoints + `@carbon/grid`): `sm` 320px/4 cols/0 margin · `md` 672px/8 cols/16px · `lg` 1056px/16 cols/16px · `xlg` 1312px/16 cols/16px · `max` 1584px/16 cols/24px. Gutter `$grid-gutter` = 32px (16px each side via `--cds-grid-gutter-start/end`); `--condensed` gutter = 1px; `--narrow` drops the start gutter to 0 (text hangs on the column edge).

**Shape**: Carbon v11 components are square by default. Radius tokens now exist in `@carbon/layout`: `border-radius-00` 0px, `-02` 0.125rem, `-04` 0.25rem, `-08` 0.5rem, `-16` 1rem, `-24` 1.5rem, `-max` 999999px. **Elevation**: no elevation scale — one `shadow` token (rgba(0,0,0,.3) light / .8 dark) for floating things (menus, modals); everything else is layer color.

## Motion (productive vs expressive easing curves + duration tokens, real values)
| easing | productive | expressive |
|---|---|---|
| standard | `cubic-bezier(0.2, 0, 0.38, 0.9)` | `cubic-bezier(0.4, 0.14, 0.3, 1)` |
| entrance | `cubic-bezier(0, 0, 0.38, 0.9)` | `cubic-bezier(0, 0, 0.3, 1)` |
| exit | `cubic-bezier(0.2, 0, 1, 0.9)` | `cubic-bezier(0.4, 0.14, 1, 1)` |

Durations (source doc-comments quoted in brief): `duration-fast-01` **70ms** (button/toggle micro-interactions) · `fast-02` **110ms** (fade in small elements) · `moderate-01` **150ms** (default transition) · `moderate-02` **240ms** (expansion, toast) · `slow-01` **400ms** (large expansion, important notifications) · `slow-02` **700ms** (background dimming, hero). Old names `fast01`… are deprecated aliases. JS: `motion('standard','productive')` returns the CSS string; `resolveEasing()` returns the numeric array for Framer/WAAPI. Duration rule from the motion page: "the larger the change in distance (traveled) or size (scaling) of the element, the longer the animation takes." Use standard for on-screen moves, entrance for appearing, exit for leaving.

## Signature patterns worth stealing (layering tokens, data table sizes xs–xl, etc.)
- **Contextual layer tokens.** Components read `--layer`, not `--layer-01`; the wrapper decides the depth. Nest a card in a card and it gets lighter automatically. This is the single best idea in Carbon.
- **Data table row sizes** (`_data-table.scss`): `xs` 24px · `sm` 32px · `md` 40px · `lg` 48px (default, `$spacing-09`) · `xl` 64px. Header = `heading-compact-01` on `$layer-accent`; cells = `body-compact-01` on `$layer`; row hover `$layer-hover`; selected-row hover `$layer-selected-hover`; dividers `$border-subtle-0x`; cell inline padding `$spacing-05`.
- **Focus ring** (`utilities/_focus-outline.scss`, type `'outline'`): `outline: 2px solid $focus; outline-offset: -2px`, switching to `outline-style: dotted` under `prefers-contrast`. `$focus` is white on g90/g100, so the ring reads on every layer. `$focus-inset` is only used by a few components (content-switcher, chat-button, slug).
- **Hover/selected as translucent gray** (`background-hover` rgba(141,141,141,.12–.16)) so one token works on every layer.
- **Productive/expressive split** applied to type AND motion: dashboards get the fast curves and fixed type, the marketing page gets fluid type and expressive easing.

## Replicate without the dependency (drop-in CSS custom-property block for g100 + white; Tailwind v4 @theme mapping; 1–2 recipes e.g. dense data table with row-size modes, layered tile. Real working code.)
```css
/* carbon-tokens.css: g100 default (dark cockpit), white via [data-theme="white"] */
:root, [data-theme="g100"] {
  color-scheme: dark;
  --background:#161616; --background-hover:rgba(141,141,141,.16); --background-selected:rgba(141,141,141,.24);
  --layer-01:#262626; --layer-02:#393939; --layer-03:#525252;
  --layer-hover-01:#333333; --layer-hover-02:#474747; --layer-hover-03:#636363;
  --layer-selected-01:#393939; --layer-selected-hover-01:#474747; --layer-accent-01:#393939; --layer-accent-02:#525252;
  --field-01:#262626; --border-subtle-01:#525252; --border-subtle-02:#6f6f6f; --border-strong-01:#6f6f6f;
  --text-primary:#f4f4f4; --text-secondary:#c6c6c6; --text-helper:#a8a8a8; --text-placeholder:rgba(244,244,244,.4);
  --text-on-color:#ffffff; --link-primary:#78a9ff; --interactive:#4589ff; --focus:#ffffff; --focus-inset:#161616;
  --support-error:#fa4d56; --support-success:#42be65; --support-warning:#f1c21b; --support-info:#4589ff;
  --button-primary:#0f62fe; --button-primary-hover:#0050e6; --button-primary-active:#002d9c; --shadow:rgba(0,0,0,.8);
}
[data-theme="white"] {
  color-scheme: light;
  --background:#ffffff; --background-hover:rgba(141,141,141,.12); --background-selected:rgba(141,141,141,.2);
  --layer-01:#f4f4f4; --layer-02:#ffffff; --layer-03:#f4f4f4;
  --layer-hover-01:#e8e8e8; --layer-hover-02:#e8e8e8; --layer-hover-03:#e8e8e8;
  --layer-selected-01:#e0e0e0; --layer-selected-hover-01:#d1d1d1; --layer-accent-01:#e0e0e0; --layer-accent-02:#e0e0e0;
  --field-01:#f4f4f4; --border-subtle-01:#c6c6c6; --border-subtle-02:#e0e0e0; --border-strong-01:#8d8d8d;
  --text-primary:#161616; --text-secondary:#525252; --text-helper:#6f6f6f; --text-placeholder:rgba(22,22,22,.4);
  --text-on-color:#ffffff; --link-primary:#0f62fe; --interactive:#0f62fe; --focus:#0f62fe; --focus-inset:#ffffff;
  --support-error:#da1e28; --support-success:#24a148; --support-warning:#f1c21b; --support-info:#0043ce;
  --button-primary:#0f62fe; --button-primary-hover:#0050e6; --button-primary-active:#002d9c; --shadow:rgba(0,0,0,.3);
}
:root {
  --motion-standard-productive:cubic-bezier(0.2,0,0.38,0.9); --motion-standard-expressive:cubic-bezier(0.4,0.14,0.3,1);
  --motion-entrance-productive:cubic-bezier(0,0,0.38,0.9); --motion-exit-productive:cubic-bezier(0.2,0,1,0.9);
  --dur-fast-01:70ms; --dur-fast-02:110ms; --dur-moderate-01:150ms; --dur-moderate-02:240ms; --dur-slow-01:400ms; --dur-slow-02:700ms;
  /* contextual layer: components read these, wrappers re-point them */
  --layer:var(--layer-01); --layer-hover:var(--layer-hover-01); --layer-accent:var(--layer-accent-01); --border-subtle:var(--border-subtle-01);
}
body { background:var(--background); color:var(--text-primary); font-family:'IBM Plex Sans',system-ui,-apple-system,sans-serif; }
.layer-two   { --layer:var(--layer-02); --layer-hover:var(--layer-hover-02); --layer-accent:var(--layer-accent-02); --border-subtle:var(--border-subtle-02); }
.layer-three { --layer:var(--layer-03); --layer-hover:var(--layer-hover-03); }
:focus-visible { outline:2px solid var(--focus); outline-offset:-2px; }
@media (prefers-contrast: more) { :focus-visible { outline-style:dotted; } }
@media (prefers-reduced-motion: reduce) { :root { --dur-fast-01:0ms; --dur-fast-02:0ms; --dur-moderate-01:0ms; --dur-moderate-02:0ms; --dur-slow-01:0ms; --dur-slow-02:0ms; } }
```
```css
/* Tailwind v4: `inline` keeps utilities pointing at the live var, so data-theme swaps work */
@import "tailwindcss";
@import "./carbon-tokens.css";
@theme inline {
  --color-bg: var(--background); --color-layer: var(--layer); --color-layer-hover: var(--layer-hover);
  --color-layer-accent: var(--layer-accent); --color-border-subtle: var(--border-subtle); --color-border-strong: var(--border-strong-01);
  --color-fg: var(--text-primary); --color-fg-muted: var(--text-secondary); --color-fg-helper: var(--text-helper);
  --color-interactive: var(--interactive); --color-link: var(--link-primary); --color-primary: var(--button-primary);
  --color-primary-hover: var(--button-primary-hover); --color-danger: var(--support-error); --color-success: var(--support-success);
  --font-sans: 'IBM Plex Sans', system-ui, -apple-system, sans-serif; --font-mono: 'IBM Plex Mono', Menlo, monospace;
  --spacing: 0.25rem; /* Tailwind's multiplier; carbon spacing-03=p-2, -05=p-4, -07=p-8, -09=p-12, -13=p-40 */
  --ease-productive: var(--motion-standard-productive); --ease-expressive: var(--motion-standard-expressive);
  /* distinct source names on purpose: `--ease-x: var(--ease-x)` would be a self-referencing cycle */
  --radius-none: 0px; --radius-xs: 0.125rem; --radius-sm: 0.25rem;
}
```
```html
<!-- Dense table with row-size modes. data-size="xs|sm|md|lg|xl" -->
<table class="cbn-table" data-size="sm">
  <thead><tr><th>Deal</th><th class="num">Value</th></tr></thead>
  <tbody><tr aria-selected="false"><td>Acme roll-up</td><td class="num">$4.2M</td></tr></tbody>
</table>
<style>
.cbn-table { --row:3rem; width:100%; border-collapse:collapse; background:var(--layer); }
.cbn-table[data-size="xs"]{--row:1.5rem} .cbn-table[data-size="sm"]{--row:2rem}
.cbn-table[data-size="md"]{--row:2.5rem} .cbn-table[data-size="xl"]{--row:4rem}
.cbn-table tr { height:var(--row); }
.cbn-table th { background:var(--layer-accent); font:600 0.875rem/1.28572 'IBM Plex Sans',sans-serif; letter-spacing:.16px; text-align:left; padding:0 1rem; }
.cbn-table td { font:400 0.875rem/1.28572 'IBM Plex Sans',sans-serif; letter-spacing:.16px; color:var(--text-secondary);
  padding:0 1rem; border-bottom:1px solid var(--border-subtle); transition:background var(--dur-fast-02) var(--motion-standard-productive); }
.cbn-table .num { text-align:right; font-variant-numeric:tabular-nums; }
.cbn-table tbody tr:hover td { background:var(--layer-hover); color:var(--text-primary); }
.cbn-table tbody tr[aria-selected="true"] td { background:var(--layer-selected-01); color:var(--text-primary); }
</style>
```
```html
<!-- Layered tile: inner tile steps up one gray with no new class names on children -->
<section style="background:var(--layer);padding:1rem">           <!-- layer-01 -->
  <h3 style="font:400 1.25rem/1.4 'IBM Plex Sans'">Pipeline</h3>
  <div class="layer-two" style="background:var(--layer);padding:1rem;margin-top:1rem;border-bottom:1px solid var(--border-subtle)">
    KPI tile on layer-02 <!-- same CSS, resolves to #393939 in g100 -->
  </div>
</section>
```

## Gotchas
- **Square + gray reads "IBM".** Copy the token *structure*, not the look, on anything brand-facing.
- **Dark layers step up, light layers alternate.** Light `layer-02` is *white* again on the white theme. Don't assume layer-N is always "lighter" in light mode.
- **`$interactive` on g100 layer-01 is 4.52:1**, which only just clears AA for text. On layer-02/03 check it before using it as link text; use `link-primary` `#78a9ff` (7.68:1 on #161616) for dark-mode links.
- **xs/sm/md rows (24/32/40px) are below Kenneth's 48px floor.** They clear WCAG 2.2 AA 2.5.8 (24px minimum) but on touch use `lg` (48px) or keep only one large hit area per row.
- **v10 → v11 renames.** `bodyShort01` → `body-compact-01`, `productiveHeading03` → `heading-03`, `expressiveHeading04` → `fluid-heading-04`, `fast01` → `duration-fast-01`. Old aliases still ship, so tutorials can mix them.
- **The real package is Sass-first.** Every token source ships as `.scss` (`@carbon/styles`), which sits awkwardly next to a Tailwind v4 pipeline. Whether a precompiled-CSS path exists is UNVERIFIED. Theme switching uses `.cds--white|g10|g90|g100` zone classes, not your `data-theme`.
- **Package source moved to TS + generated files.** Old raw GitHub paths (`packages/themes/src/g100.js`) now 404; read the npm tarball (`scss/generated/_themes.scss`) for ground truth.

## Use / don't use (for Kenneth's stack)
- **Use (steal tokens, skip the dependency):** the `/dash` cockpit, `/os` consoles, Wall Street OS, Lambo board, Trading Floor sim, Kenny `/markets`. Dense tables with size modes, the contextual-layer trick and productive motion are exactly the job. g100 as default, white for print/export.
- **Use `@carbon/react` itself** only for a standalone internal tool where you want a complete accessible DataTable/ComboBox fast and can afford the Sass build. Not inside the Tailwind v4 apps.
- **Carbon Charts** (`@carbon/charts` + `@carbon/charts-react` 1.27.21, Apache-2.0, built on `d3` ^7.9.0; README: "A component library of 26 charts for vanilla JavaScript"; `ChartTheme` enum = `white | g10 | g90 | g100`): fine for an internal dashboard that wants charts matched to Carbon themes. It pulls in d3, d3-cloud and d3-sankey, so weigh the bundle size against Recharts. The `dataviz` skill still governs color and form.
- **Don't use for Alt. Ego.** Single-document dark HTML on Capacitor with a violet/cyan/gold identity; Carbon's gray-blue flatness would erase the brand. At most borrow the layer-token pattern and the 48px `lg` sizing.
- **Don't use for the Auctus marketing site** beyond the expressive easing curves and fluid type scale as reference.

## Sources
- https://registry.npmjs.org/@carbon/react/latest, /@carbon/styles/latest, /@carbon/charts-react/latest (version + license)
- npm tarballs read locally: `@carbon/themes` 11.83.0 (`scss/generated/_themes.scss`, `_button-tokens.scss`), `@carbon/motion` 11.54.0 (`js/generated/tokens.js`, `src/tokens.ts`), `@carbon/layout` 11.61.0 (`src/index.ts`, `js/generated/layout-tokens`), `@carbon/type` 11.69.0 (`es/index.js`), `@carbon/styles` 1.117.0 (`scss/components/data-table/_data-table.scss`, `scss/_layer.scss`, `scss/layer/_layer-sets.scss`, `scss/_zone.scss`, `scss/_config.scss`), `@carbon/grid` 11.64.0 (`scss/_css-grid.scss`), `@carbon/charts` 1.27.21 (`package.json`, `README.md`, `dist` enums)
- https://carbondesignsystem.com/elements/motion/overview/ (productive vs expressive definitions, duration rule)
- https://charts.carbondesignsystem.com/ (fetched; client-rendered, returned no content)
- Contrast ratios: computed locally from the hexes above with the WCAG 2.x relative-luminance formula

**UNVERIFIED** (not read in any source this run): the Carbon site's own wording of its design principles (Philosophy lines 1, 2, 4 and 5 are inferred from the token/code structure); full fluid sizes of `fluid-heading-05/06` above `md`; data-table cell block padding; whether `@carbon/react` 1.118 needs Sass with no precompiled CSS option; Carbon's guidance on when to use `xs`/`sm` rows.
