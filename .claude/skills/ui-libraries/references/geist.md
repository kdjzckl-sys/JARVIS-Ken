# Vercel Geist — monochrome, role-numbered tokens for dense developer UI

> Verified 2026-10-18 · fonts: npm `geist@1.8.1` (registry `latest` re-checked 2026-10-18; peer `next >=13.2.0`) · fonts: SIL Open Font License 1.1 (repo + registry both say so) · **Public:** the docs at vercel.com/geist (token names, step roles, type class names, material names + radii) and the font family (github.com/vercel/geist-font, npm `geist`). **Not publicly installable:** the intro page says components "are published as `@vercel/geistcn`" and assets as `@vercel/geistcn-assets`, but `unpkg.com/@vercel/geistcn/package.json` returned **404** on 2026-10-16 (not re-fetched; the Grid docs page, re-read 2026-10-18, still imports from `@vercel/geistcn/components`). **Color values are NOT published in the docs text** (no hex/hsl/oklch on the colors page), but they ARE observed in the site's shipped CSS (the three stylesheets linked from vercel.com/geist/colors; see Color). Those are labelled "observed-from-site-CSS": real, current as of 2026-10-18, not a documented contract, can change without notice. The `text-*` / `material-*` implementations are not published.

## Philosophy in 5 lines
1. Gray does almost all the work; color is reserved for meaning (status, links, focus), never decoration.
2. Every token step has a job (100 = default background … 1000 = primary text), so you pick by role, not by eyeballing.
3. Type is a fixed menu of pre-tuned classes split by intent: Heading, Button, Label, Copy — not a free size ramp.
4. Elevation is a small named set of "materials" (radius + shadow + border), split into on-page surfaces and floating layers.
5. One typeface family (Geist Sans + Mono) carries the brand; Pixel is a display accent, not body text.

## Token architecture (real names, e.g. gray-100…1000 scale, background-100/200)
Scales listed on vercel.com/geist/colors: `backgrounds`, `gray`, `gray-alpha`, `blue`, `red`, `amber`, `green`, `teal`, `purple`, `pink`.
CSS variable naming seen on the page: `var(--ds-gray-100)` … `var(--ds-gray-1000)`, `var(--ds-background-100)`, `var(--ds-background-200)`. The rendered docs text only names gray and backgrounds, but the page HTML (fetched 2026-10-18) references `--ds-blue-100…1000`, `--ds-amber-100…1000`, `--ds-gray-alpha-100…1000`, plus `--ds-focus-color`, `--ds-focus-ring`, `--ds-contrast-fg`, `--ds-shadow-border`, `--ds-shadow-border-small`. So the `--ds-<scale>-<step>` pattern is verified for blue and amber (observed-from-site-CSS/HTML); red/green/teal/purple/pink follow by the same pattern but were not individually grepped.
Three layers, in practice:
- **Primitive ramp** — `--ds-<hue>-100…1000` (10 steps per hue, step = role).
- **Surface** — `--ds-background-100` (Background 1, "Default element background") and `--ds-background-200` (Background 2, "Secondary background").
- **Classes** — `text-heading-*`, `text-label-*`, `text-copy-*`, `text-button-*`, `material-*`. Names are public; implementations are not.

## Color (scale structure, roles of each step, light/dark, real values where published)
Step roles, quoted from the colors page (applies to every 10-step scale):

| Step | Role (verbatim) | Group |
|---|---|---|
| 100 | Default background | component fills |
| 200 | Hover background | component fills |
| 300 | Active background | component fills |
| 400 | Default border | borders |
| 500 | Hover border | borders |
| 600 | Active border | borders |
| 700 | High contrast background | solid fills |
| 800 | Hover high contrast background | solid fills |
| 900 | Secondary text and icons | text |
| 1000 | Primary text and icons | text |

The trick: interaction states are +100 on the same scale. Button rests on 100, hovers on 200, presses on 300; its border goes 400 → 500 → 600. A solid primary button is 700 → 800. Text is only ever 900 or 1000.

Usage rules quoted from the page:
- Gray is for "text, icons, fills, borders, and dividers by default." Gray-alpha only when the background should show through.
- Use Background 1 in most cases, "especially when placing color on top of the background." Background 2 sparingly.
- Borders: solid gray by default; the matching gray-alpha step only when the edge must blend with its surface.
- "P3 colors are used on supported browsers and displays."

Light/dark: the colors page text does not mention themes, but the shipped CSS does: values are re-declared per theme under `.dark, .dark-theme, .invert-theme` (dark) and the default/`.light-theme` block (light), and each solid step is stored as `--ds-<scale>-<step>-value: H, S%, L%` consumed as `hsla(var(--ds-gray-100-value), 1)`. Gray is pure neutral (hue 0, sat 0%). **Observed-from-site-CSS (not published docs), 2026-10-18** (hex = this file's conversion of the lightness):

| Step | Light L% (hex) | Dark L% (hex) |
|---|---|---|
| background-100 | 100 (#ffffff) | 4 (#0a0a0a) |
| background-200 | 98 (#fafafa) | 0 (#000000) |
| gray-100 | 95 (#f2f2f2) | 10 (#1a1a1a) |
| gray-200 | 92 (#ebebeb) | 12 (#1f1f1f) |
| gray-300 | 90 (#e6e6e6) | 16 (#292929) |
| gray-400 | 92 (#ebebeb) | 18 (#2e2e2e) |
| gray-500 | 79 (#c9c9c9) | 27 (#454545) |
| gray-600 | 66 (#a8a8a8) | 53 (#878787) |
| gray-700 | 56 (#8f8f8f) | 56 (#8f8f8f) |
| gray-800 | 49 (#7d7d7d) | 49 (#7d7d7d) |
| gray-900 | 30 (#4d4d4d) | 63 (#a1a1a1) |
| gray-1000 | 9 (#171717) | 93 (#ededed) |

Gray-alpha is stored as literal 8-digit hex: light `#0000000d / 14 / 1a / 14 / 36 / 57 / 70 / 82 / b3 / e8` (steps 100-1000), dark `#ffffff0f / 17 / 21 / 24 / 3d / 82 / 8a / 78 / 9c / eb`. Blue-700 appears as `#0070f7`/`#0071f6` with `oklch(57.61% .2321 258.23)` / `.2508` (P3) and `lab()` variants in the P3 `@media` blocks; `--ds-focus-color` is blue-700 (blue-900 in the other theme) and `--ds-focus-ring` is `0 0 0 2px var(--ds-background-100), 0 0 0 4px var(--ds-focus-color)`. Other hues' ramps were not extracted. Note: the approximate token block below pre-dates this and differs slightly (e.g. gray-300 light, gray-400, gray-600/900 dark); prefer the table above if you want Geist-exact grays.

## Type scale (real classes/sizes like text-heading-*/text-label-*/text-copy-*), Spacing/grid, Radius, Materials/elevation
Class names quoted from vercel.com/geist/typography. The number is the font size in px (inferred from naming; the page gives no explicit size, line-height, weight or tracking: it says the classes pre-set those "based on the Geist Core Figma system").
- **Heading** ("Used to introduce pages or sections"): `text-heading-72`, `-64`, `-56`, `-48`, `-40`, `-32`, `-24`, `-20`, `-16`, `-14`.
- **Button** ("Only to be used within components that render buttons"): `text-button-16` (largest), `text-button-14` (default), `text-button-12` (tiny button inside an input).
- **Label** ("Designed for single-lines, and given ample line-height for highlighting & marrying up with icons"): `text-label-20`, `-18`, `-16`, `-14`, `-14-mono`, `-13`, `-13-mono`, `-12`, `-12-mono`.
- **Copy** ("Designed for multiple lines of text, having a higher line height than Label"): `text-copy-24`, `-20`, `-18`, `-16`, `-14`, `-13`, `-13-mono`.
- Modifiers: **Strong** / **Subtle**, applied by nesting `<strong>` inside the class element.

Label vs Copy is the idea worth keeping: same size, two line-heights, chosen by whether the text wraps.

Radius and materials, quoted from vercel.com/geist/materials:

| Material | Group | Description | Radius |
|---|---|---|---|
| `material-base` | Surface ("On the page.") | Everyday use | 6px |
| `material-small` | Surface | Slightly raised | 6px |
| `material-medium` | Surface | Further raised | 12px |
| `material-large` | Surface | Further raised | 12px |
| `material-tooltip` | Floating ("Above the page.") | Lightest shadow; the only floating element with a triangular stem | 6px |
| `material-menu` | Floating | Lift from page | 12px |
| `material-modal` | Floating | Further lift | 12px |
| `material-fullscreen` | Floating | Biggest lift | 16px |

Radius therefore collapses to three values: **6 / 12 / 16**. Shadow and border values are not in the materials docs page (re-read 2026-10-18: radii and qualitative descriptions only). They are observable in site CSS (observed-from-site-CSS, 2026-10-18): `--ds-shadow-border-base: 0 0 0 1px #00000014` (light) / `#ffffff25` (dark); `--ds-shadow-small: 0px 1px 2px #00000029` (one theme) / `0px 2px 2px #0000000a` (other); `--ds-shadow-menu: border-base, 0px 1px 1px #00000005, 0px 4px 8px -4px #0000000a, 0px 16px 24px -8px #0000000f, background-border`; `--ds-shadow-modal: border-base, 0px 1px 1px #00000005, 0px 8px 16px -4px #0000000a, 0px 24px 32px -8px #0000000f, background-border`; `--ds-shadow-background-border: 0 0 0 1px var(--ds-background-200)`. Borders are done as 1px box-shadow rings, not `border`. Which small-shadow value belongs to light vs dark was not resolved.
Spacing: no spacing page exists (intro page foundation list: Colors, Typography, Materials, Grid, Icons, Typeface; verified 2026-10-18). Grid (vercel.com/geist/grid) documents the `GridSystem`/`GridCell` component from `@vercel/geistcn/components` (responsive `sm`/`md`/`lg` column props, `guideWidth={1}`), and publishes no gutter values or CSS variables. There is no published spacing scale.

## Motion
No motion page exists in the Geist docs (intro foundation list, 2026-10-18), and the materials and grid pages carry no durations or easings. No durations, easings or springs are verified. Treat any "Geist motion token" you see quoted elsewhere as UNVERIFIED (tried: intro, materials, grid pages; did not scan the site CSS for transition tokens). House default for a Geist-style UI: short (150–200ms), ease-out, color/opacity/shadow only, and nothing at all under `prefers-reduced-motion`. That is a recommendation, not Geist.

## Signature patterns worth stealing (monochrome restraint, etc.)
- **Step = role, state = +100.** The most valuable idea. A component never invents a color; it walks its scale (100/200/300 fill, 400/500/600 border, 900/1000 text). Hover and active fall out for free; theming is one remap.
- **Monochrome first.** Gray for every fill, border, divider and text; one accent (blue) for focus/links; red/amber/green only for status. A cockpit full of numbers reads calm and anomalies pop.
- **Label vs Copy.** Single-line UI text (cells, chips, nav) uses tight Label line-height; prose uses Copy. Fixes "rows too tall / paragraphs too cramped" in one move.
- **Mono labels for data.** `text-label-12-mono` / `-13-mono` / `-14-mono` exist on purpose: IDs, hashes, timestamps, figures in Geist Mono.
- **Two backgrounds, not five.** Background 1 everywhere, Background 2 sparingly (sidebars, wells). Depth comes from materials, not tinted panels.
- **Named elevation with a hard split** between on-page surfaces (6/12px) and floating layers (12/16px). Only tooltips get a stem.
- **Alpha only when the background must show through** (overlays on charts/images); solid gray elsewhere keeps borders crisp.

## Replicate without the dependency (drop-in CSS custom-property block dark+light; Tailwind v4 @theme mapping; next/font Geist setup; 1–2 component recipes. Real working code.)
**Token block.** Names follow Geist (`--ds-*`). **Values are this file's approximations, not Vercel's** (Vercel publishes none). Uses CSS `light-dark()`: follows the OS by default, `data-theme` on `<html>` forces either. Contrast vs background-100: gray-900 ≈ 5.7:1 light / ≈ 7.6:1 dark; gray-1000 > 15:1 both.
```css
:root { color-scheme: light dark; }
:root[data-theme="light"] { color-scheme: light; }
:root[data-theme="dark"]  { color-scheme: dark; }
:root {
  --ds-background-100: light-dark(#ffffff, #0a0a0a);
  --ds-background-200: light-dark(#fafafa, #000000);
  --ds-gray-100:  light-dark(#f2f2f2, #1a1a1a);  /* default bg */
  --ds-gray-200:  light-dark(#ebebeb, #1f1f1f);  /* hover bg */
  --ds-gray-300:  light-dark(#e3e3e3, #292929);  /* active bg */
  --ds-gray-400:  light-dark(#d6d6d6, #2e2e2e);  /* default border */
  --ds-gray-500:  light-dark(#c2c2c2, #454545);  /* hover border */
  --ds-gray-600:  light-dark(#a3a3a3, #5e5e5e);  /* active border */
  --ds-gray-700:  light-dark(#8a8a8a, #707070);  /* high-contrast bg */
  --ds-gray-800:  light-dark(#737373, #7c7c7c);  /* hover high-contrast bg */
  --ds-gray-900:  light-dark(#666666, #a1a1a1);  /* secondary text */
  --ds-gray-1000: light-dark(#171717, #ededed);  /* primary text */
  --ds-gray-alpha-100: light-dark(rgb(0 0 0 / .05), rgb(255 255 255 / .06));
  --ds-gray-alpha-400: light-dark(rgb(0 0 0 / .16), rgb(255 255 255 / .14));
  --ds-blue-100: light-dark(#eaf3ff, #0b1d36);  --ds-blue-700: light-dark(#0a64d1, #0a72ef);
  --ds-blue-900: light-dark(#0a58c2, #52a8ff);
  --ds-red-100:  light-dark(#ffecec, #2a0d0f);  --ds-red-700:  light-dark(#d0202b, #e5484d);
  --ds-red-900:  light-dark(#b3141e, #ff6166);
  --ds-green-100: light-dark(#eafbee, #0b2414); --ds-green-900: light-dark(#0f7a32, #3fd07a);
  --ds-amber-100: light-dark(#fff6e0, #2a1e05); --ds-amber-900: light-dark(#8a5a00, #f2a60d);
  --ds-shadow-small: 0 1px 2px light-dark(rgb(0 0 0 / .06), rgb(0 0 0 / .5));
  --ds-shadow-menu:  0 4px 12px light-dark(rgb(0 0 0 / .08), rgb(0 0 0 / .5)), 0 0 0 1px var(--ds-gray-alpha-400);
  --ds-shadow-modal: 0 16px 48px light-dark(rgb(0 0 0 / .14), rgb(0 0 0 / .6)), 0 0 0 1px var(--ds-gray-alpha-400);
  --ds-focus-ring: 0 0 0 2px var(--ds-background-100), 0 0 0 4px var(--ds-blue-700);
}
body { background: var(--ds-background-100); color: var(--ds-gray-1000); }
```

**Tailwind v4 mapping** (`app/globals.css`, after `@import "tailwindcss";`). `inline` makes utilities emit `var(--ds-…)` so the theme switch works at runtime; `--color-gray-*: initial` stops Tailwind's own gray-50/950 mixing into the ramp.
```css
@theme inline {
  --color-gray-*: initial;
  --color-gray-100: var(--ds-gray-100); --color-gray-200: var(--ds-gray-200);
  --color-gray-300: var(--ds-gray-300); --color-gray-400: var(--ds-gray-400);
  --color-gray-500: var(--ds-gray-500); --color-gray-600: var(--ds-gray-600);
  --color-gray-700: var(--ds-gray-700); --color-gray-800: var(--ds-gray-800);
  --color-gray-900: var(--ds-gray-900); --color-gray-1000: var(--ds-gray-1000);
  --color-bg-100: var(--ds-background-100); --color-bg-200: var(--ds-background-200);
  --color-blue-700: var(--ds-blue-700); --color-red-700: var(--ds-red-700);
  --font-sans: var(--font-geist-sans), ui-sans-serif, system-ui, sans-serif;
  --font-mono: var(--font-geist-mono), ui-monospace, monospace;
  --radius-sm: 6px; --radius-md: 12px; --radius-lg: 16px;
}
/* Geist-named type utilities. Size from the class name; line-height/weight/tracking APPROX. */
@utility text-label-12 { font-size: 12px; line-height: 16px; }
@utility text-label-13-mono { font-family: var(--font-mono); font-size: 13px; line-height: 20px; }
@utility text-label-14 { font-size: 14px; line-height: 20px; }
@utility text-copy-14 { font-size: 14px; line-height: 22px; }
@utility text-copy-16 { font-size: 16px; line-height: 24px; }
@utility text-heading-24 { font-size: 24px; line-height: 32px; font-weight: 600; letter-spacing: -0.02em; }
@utility text-heading-32 { font-size: 32px; line-height: 40px; font-weight: 600; letter-spacing: -0.03em; }
```
Usage: `bg-bg-100 text-gray-1000 border-gray-400 hover:bg-gray-100 rounded-sm text-label-14`.

**next/font** (`npm i geist`; export paths verified in package.json: `geist/font/sans`, `geist/font/mono`, `geist/font/pixel`, plus `sans-non-variable` / `mono-non-variable`):
```tsx
// app/layout.tsx
import { GeistSans } from "geist/font/sans";
import { GeistMono } from "geist/font/mono";
import "./globals.css";

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={`${GeistSans.variable} ${GeistMono.variable}`}>
      <body className="font-sans antialiased">{children}</body>
    </html>
  );
}
// Pixel accent (display only): import { GeistPixelSquare } from "geist/font/pixel";
// -> --font-geist-pixel-square. Also GeistPixelGrid / Circle / Triangle / Line.
```
Next < 15: add `transpilePackages: ["geist"]` to `next.config` (README).

**Recipe 1 — Button** (states walk the scale; 40px on a desktop cockpit, 48px on touch):
```css
.btn { display:inline-flex; align-items:center; gap:8px; min-height:40px; padding:0 14px;
  border-radius:6px; font:500 14px/20px var(--font-geist-sans), system-ui, sans-serif;
  background:var(--ds-background-100); color:var(--ds-gray-1000);
  border:1px solid var(--ds-gray-400); transition:background-color .15s ease-out, border-color .15s ease-out; }
.btn:hover  { background:var(--ds-gray-100); border-color:var(--ds-gray-500); }
.btn:active { background:var(--ds-gray-200); border-color:var(--ds-gray-600); }
.btn:focus-visible { outline:none; box-shadow:var(--ds-focus-ring); }
.btn[data-variant="primary"] { background:var(--ds-gray-1000); color:var(--ds-background-100); border-color:transparent; }
.btn[data-variant="primary"]:hover { opacity:.9; }
.btn:disabled { background:var(--ds-gray-100); color:var(--ds-gray-700); border-color:var(--ds-gray-300); cursor:not-allowed; }
@media (pointer: coarse) { .btn { min-height:48px; } }
@media (prefers-reduced-motion: reduce) { .btn { transition:none; } }
```
Primary = gray-1000 fill is this file's choice: gray-700 ("high contrast background") fails 4.5:1 against white text in a light ramp.

**Recipe 2 — Materials** (names + radii are Geist's; borders/shadows APPROX):
```css
.material-base   { background:var(--ds-background-100); border:1px solid var(--ds-gray-alpha-400); border-radius:6px; }
.material-small  { background:var(--ds-background-100); border:1px solid var(--ds-gray-alpha-400); border-radius:6px; box-shadow:var(--ds-shadow-small); }
.material-medium, .material-menu { background:var(--ds-background-100); border-radius:12px; box-shadow:var(--ds-shadow-menu); }
.material-modal  { background:var(--ds-background-100); border-radius:12px; box-shadow:var(--ds-shadow-modal); }
.material-fullscreen { background:var(--ds-background-100); border-radius:16px; box-shadow:var(--ds-shadow-modal); }
```

## Gotchas
- **No documented values.** The docs publish names and roles, not values. Geist hex codes come from Vercel's shipped CSS (this file's tables were scraped 2026-10-18) or are guesses; a scrape can change without notice, so re-scrape before relying on exact values.
- **`@vercel/geistcn` is not installable from public npm** (404 on unpkg, 2026-10-16). Don't plan a build around it; replicate.
- **Step 700 is not "the brand color".** It is "high contrast background"; on gray it is mid-gray. Check contrast before putting text on it.
- **Tailwind gray collision.** Defining `--color-gray-100…1000` without the `--color-gray-*: initial` reset leaves Tailwind's gray-50/950 live beside yours.
- **`light-dark()` needs a modern engine** (roughly Chrome/Android WebView 123+, Safari 17.5+). On an older Capacitor WebView it silently yields nothing; there, write two plain blocks (`:root` + `[data-theme="dark"]`, the latter repeated under `@media (prefers-color-scheme: dark)`).
- **The `geist` npm package is Next-coupled** (peer `next >=13.2.0`; exports are `next/font` objects). Alt. Ego's single-document Capacitor app can't import it; self-host the woff2 from the geist-font releases (OFL permits it).
- **Pixel is display-only.** Five decorative variants; never body text, never in data tables.
- **Geist UI (geist-ui.dev) is a different, community project**, not Vercel's system. Don't confuse them in npm searches.
- **Dense defaults vs the 48px floor.** Geist's look is desktop-dense; use the `pointer: coarse` bump or invisible hit padding. WCAG 2.2 AA itself only requires 24×24 (SC 2.5.8); 48 is house policy.

## Use / don't use (for Kenneth's stack)
- **Use** for internal dashboards/cockpits (`/dash`, `/os`, `/markets`, `/network`): step-role tokens, the Label/Copy split and mono labels solve the dense-data problem directly. Highest ROI.
- **Use selectively** on the Auctus marketing site: Geist Sans/Mono, monochrome palette and heading scale read as "serious infra vendor". Add one accent and real imagery or it reads as a Vercel clone.
- **Don't use as Alt. Ego's identity**: its ratified look is dark/cinematic with violet/cyan/gold accents, Fraunces display type and a Michroma wordmark. Steal the architecture (step = role, state = +100, named materials), keep Alt. Ego's own values and type.
- **Don't** pull the `geist` package into a non-Next project, and don't take a dependency on `@vercel/geistcn`.

## Sources (URLs actually fetched)
- https://vercel.com/geist/colors — scales, step roles, `--ds-gray-*` / `--ds-background-*`, P3 note, usage rules
- https://vercel.com/geist/typography — class names and group guidance (no sizes/line-heights given)
- https://vercel.com/geist/materials — material names, descriptions, radii
- https://vercel.com/geist/introduction — "Vercel's design system…", `@vercel/geistcn` / `@vercel/geistcn-assets`, foundation page list
- https://github.com/vercel/geist-font — OFL 1.1; Sans/Mono/Pixel; five Pixel variants
- https://unpkg.com/geist/README.md — import paths, exported names, CSS variables, Tailwind v4/v3 notes, transpilePackages
- https://unpkg.com/geist/package.json — version 1.8.1, license, peer next >=13.2.0, exports map
- https://unpkg.com/@vercel/geistcn/package.json — 404 (not on the public registry)
- https://registry.npmjs.org/geist/latest — re-fetched 2026-10-18: 1.8.1, OFL, peer next >=13.2.0, exports ./font, ./font/{sans,mono,pixel,sans-non-variable,mono-non-variable}
- https://vercel.com/geist/grid — Grid component docs; no gutters/CSS vars; imports from `@vercel/geistcn/components`
- https://vercel.com/geist/colors (raw HTML) and its three linked stylesheets under https://vercel.com/vc-ap-b3331f/_next/static/immutable/chunks/ (26m9pll27sgli.css, 2w5uwfm252rr8.css, 39s0xqqmdc-71.css) — source of every "observed-from-site-CSS" value, 2026-10-18
- Attempted, failed: https://www.npmjs.com/package/geist (403)
