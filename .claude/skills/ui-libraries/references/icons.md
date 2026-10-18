# Icon libraries — Lucide · Phosphor · Tabler · Heroicons (+ Material Symbols)

> Verified 2026-10-18 · versions: npm registry `latest` re-read 2026-10-18 (unchanged from 2026-10-17) · licenses: LICENSE files + registry `license` fields · status: 1 UNVERIFIED left (external sprite on WKWebView; needs a device).
> First verified 2026-10-17 against the npm registry, unpkg file listings and the GitHub LICENSE files; the 2026-10-18 sweep resolved 6 of 7 marks and measured the sprite sizes.
> Versions: `lucide-react` / `lucide-static` **1.59.0** · `@phosphor-icons/react` **2.1.10**, `@phosphor-icons/core` **2.1.1**, `@phosphor-icons/web` **2.1.2** · `@tabler/icons` / `@tabler/icons-react` **3.49.0** · `@heroicons/react` / `heroicons` **2.2.0** · `material-symbols` (npm) **0.48.0**.
> Counts are SVG files I counted in the package folders, not marketing numbers. Anything not seen in a fetched source is marked UNVERIFIED.
> Siblings: `shadcn.md` (shadcn/ui defaults to Lucide), `material-3.md` (Material Symbols is its native set).

## Comparison table

| | Lucide | Phosphor | Tabler | Heroicons | Material Symbols |
|---|---|---|---|---|---|
| License | **ISC** (© 2026 Lucide Icons and Contributors), plus **MIT** (© 2013-present Cole Bemis) for the Feather-derived icons listed in LICENSE | **MIT** (© 2020 Phosphor Icons) | **MIT** (© 2020-2026 Paweł Kuna) | **MIT** (© Tailwind Labs, Inc.) | **Apache-2.0** (npm `license` field; art is Google's) |
| Count (seen) | 2,159 SVGs in `lucide-static@1.59.0/icons/` | 1,512 SVGs in `core/assets/regular/` (× 6 weights) | 5,184 outline + 1,054 filled | 324 per set (24 outline, 24 solid, 20 solid), 316 in 16 solid | 3,929 unique names in `material-symbols@0.48.0/index.d.ts` (names, not glyph variants) |
| Grid / viewBox | 24 × 24 | **256 × 256** | 24 × 24 | 24 (outline, solid), 20 (mini), 16 (micro) | font, `opsz` axis |
| Stroke | 2, round cap + join, set on the root `<svg>` | none: weights are baked-in **filled paths** (`fill="currentColor"`) | 2, round cap + join, set on the root `<svg>` | 1.5 on 24 outline; solid/mini/micro are fills | font `wght` 100–700 |
| Styles | one outline style; `strokeWidth` is adjustable | **thin · light · regular · bold · fill · duotone** | outline + filled | outline, solid, mini (20), micro (16) | Outlined / Rounded / Sharp × FILL, wght, GRAD, opsz |
| React | `lucide-react` | `@phosphor-icons/react` (exports `.`, `./ssr`, `./dist/icons/*`) | `@tabler/icons-react` | `@heroicons/react/{24/outline,24/solid,20/solid,16/solid}` | none official; font + ligature |
| Plain SVG / sprite / font | `lucide-static`: per-icon SVG, `sprite.svg` (528,864 B, every icon), `font/lucide.woff2` (299,576 B) | `@phosphor-icons/core` SVGs; `@phosphor-icons/web` woff2 per weight (131,744–164,420 B) | `@tabler/icons` SVGs (`icons/outline`, `icons/filled`) | `heroicons` SVGs (they ship `aria-hidden="true"`) | `material-symbols-{outlined,rounded,sharp}.woff2` = 4.00 / 5.40 / 3.53 MB |

## Next.js / React usage

```tsx
import { House, Search } from 'lucide-react';                 // Lucide
import { HomeIcon } from '@heroicons/react/24/outline';         // Heroicons: the path picks the set
import { IconHome } from '@tabler/icons-react';                // Tabler
import { HouseIcon } from '@phosphor-icons/react';             // Phosphor (Icon-suffix verified in 2.1.10: `dist/csr/House.es.js` exports both `House` and `HouseIcon`)
import { HouseIcon as HouseSSR } from '@phosphor-icons/react/ssr'; // Phosphor in a Server Component

<House size={20} strokeWidth={1.75} className="text-zinc-400" aria-hidden />
<HomeIcon className="size-6" aria-hidden />                     // Heroicons has no size prop; size it with CSS
<HouseIcon size={20} weight="thin" />
```

- **Named imports only.** `import * as Icons from 'lucide-react'`, the `icons` map, or any dynamic-by-name loader (Lucide's `DynamicIcon`, entry `lucide-react/dynamic`, exists in 1.59.0: `dynamic.d.ts`, `dist/esm/DynamicIcon.mjs`, `dynamicIconImports.mjs`) pull in the whole set, and lookup-by-string defeats tree-shaking. If names come from data (a CMS), build a small explicit map: `const map = { home: House, search: Search }`.
- **`optimizePackageImports`.** Next's docs say these are optimized by default: `lucide-react`, `@heroicons/react/20/solid`, `@heroicons/react/24/solid`, `@heroicons/react/24/outline`, `@tabler/icons-react`, `react-icons/*`, `@mui/icons-material`. **`@phosphor-icons/react` and `@heroicons/react/16/solid` are not on that list.** Add them yourself:
  ```js
  // next.config.js
  module.exports = { experimental: { optimizePackageImports: ['@phosphor-icons/react', '@heroicons/react/16/solid'] } };
  ```
  Without that, dev compiles crawl the barrel (thousands of modules). Prod builds usually tree-shake anyway because every package sets `sideEffects: false`, but dev cold-start is where it hurts.
- **Phosphor + RSC.** The default entry uses React context (`IconContext`), so it needs a client boundary. Use `@phosphor-icons/react/ssr` in Server Components (verified in 2.1.10: `dist/lib/SSRBase.es.js` never calls `useContext`, so it ignores `IconContext`. It defaults to `size="1em"`, `weight="regular"`, `color="currentColor"`, so pass `size`/`weight` explicitly. The client `IconBase` does read the context).
- **Lucide 1.x props.** `LucideProps` has `size`, `color`, `strokeWidth` and `absoluteStrokeWidth`. A `LucideProvider` (also accepting `nonScalingStroke`) sets defaults for a whole tree. `absoluteStrokeWidth` keeps the stroke at N px whatever the size, so a 16px icon doesn't thin to 1.33px.
- **Color = `currentColor`.** Every set here paints with `currentColor`, so `text-*` / `color:` sets the icon color. Don't pass hex values into `color` per icon; let the parent's type color drive it.
- **Bundle reality.** The unpacked sizes are big (`lucide-react` 36 MB, `@phosphor-icons/react` 33 MB, `@tabler/icons-react` 17.5 MB, `@heroicons/react` 3.7 MB), but that's install weight, not bundle weight. Shipped cost is about 0.3–0.6 KB per icon used (estimate, not measured; the measured sprite figure is ~0.2 KB per icon, see below).

## No-build single-file usage (Alt. Ego, Capacitor)

**Verdict: an inline SVG `<symbol>` sprite plus `<use>`, generated once on the dev box and pasted into the HTML.** No runtime CDN, no font request, CSS-tunable stroke, and the cost scales with the icons you use, not the library size.

Byte math, measured 2026-10-18 (42 real icons from `lucide-static@1.59.0` built with the script below: house, search, x, chevrons, check, settings, user, bell, mail, calendar, sparkles, brain, dumbbell, trophy, badge-check and others): **8,588 B raw, 2,392 B gzip -9, 2,129 B brotli** including the license comment and wrapper. Per symbol: **199 B average** (min 71, max 450). The upstream full `sprite.svg` is 528,864 B raw / 90,315 B gzip for 2,159 icons (~245 B per symbol raw, because it is indented), so don't extrapolate from it. Each `<use>` line costs **81 B** of markup (`<svg class="i" aria-hidden="true" focusable="false"><use href="#i-search"/></svg>`). One minified inline `search` SVG is 298 B, so on raw bytes a symbol plus its `<use>` beats inline from about the first reuse (199 + 81n vs 298n for an average icon); gzip narrows the gap because repeated inline markup compresses well. The sprite's real win is one source of truth for stroke and color, not bytes. A web font is the worst fit: the whole Lucide woff2 is 299,576 B, a single Phosphor weight is ~147 KB, and Material Symbols Outlined is 4.0 MB. Subsetting needs pyftsubset plus ligature or codepoint bookkeeping. Ligature fonts also flash the icon name as text, and screen readers may read it aloud.

**Build once** (Node, no dependencies). `npm i -D lucide-static@1.59.0` in a scratch folder, then `node build-sprite.mjs house search x chevron-right > sprite.html`:

```js
// build-sprite.mjs — paste stdout right after <body>. ICON_DIR points at any 24px stroke set.
import { readFileSync } from 'node:fs';
const dir = process.env.ICON_DIR || 'node_modules/lucide-static/icons/'; // Tabler: node_modules/@tabler/icons/icons/outline/
const symbols = process.argv.slice(2).map((name) => {
  const svg = readFileSync(`${dir}${name}.svg`, 'utf8').replace(/<!--[\s\S]*?-->/g, '');
  const viewBox = svg.match(/viewBox="([^"]+)"/)[1];
  const body = svg
    .replace(/^[\s\S]*?<svg[^>]*>/, '').replace(/<\/svg>\s*$/, '')            // drop the root <svg> and its stroke attrs
    .replace(/<path stroke="none" d="M0 0h24v24H0z" fill="none"\s*\/>/g, '')  // Tabler's bounding-box path
    .replace(/>\s+</g, '><').trim();
  return `<symbol id="i-${name}" viewBox="${viewBox}">${body}</symbol>`;
});
process.stdout.write(
  // Swap this notice when ICON_DIR is Tabler: "Tabler Icons 3.49.0, MIT (c) 2020-2026 Pawel Kuna"
  `<!-- Icons: Lucide 1.59.0, ISC (c) Lucide Icons and Contributors; Feather-derived icons MIT (c) 2013-present Cole Bemis -->\n` +
  `<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" style="position:absolute" aria-hidden="true">${symbols.join('')}</svg>\n`
);
```

Tested 2026-10-17 on Lucide `house` and `search` and Tabler `home`: the output is valid `<symbol>` markup, and Tabler's bounding path is stripped. That's 432 B for one Tabler symbol including the wrapper and notice. Re-run 2026-10-18 on 42 Lucide icons fetched from unpkg: same pipeline, sizes above. Lucide SVGs carry a leading `<!-- @license lucide-static v1.59.0 - ISC -->` comment; the script strips it, so the sprite's own notice is what satisfies the license.

**Use it.** Stroke attributes moved to CSS on purpose: `fill`, `stroke` and the `stroke-*` properties inherit into the `<use>` shadow tree, so one variable can re-weight every icon in a world.

```html
<style>
  .i { width: var(--i-size, 24px); height: var(--i-size, 24px); flex: none;
       fill: none; stroke: currentColor; stroke-width: var(--i-stroke, 2);
       stroke-linecap: var(--i-cap, round); stroke-linejoin: var(--i-join, round); }
  .icon-btn { min-width: 48px; min-height: 48px; display: inline-grid; place-items: center; } /* hit area, not icon size */
</style>

<!-- Decorative or labelled by its control: the svg is hidden and the button carries the name -->
<button class="icon-btn" type="button" aria-label="Search">
  <svg class="i" aria-hidden="true" focusable="false"><use href="#i-search"/></svg>
</button>

<!-- Standalone meaningful icon (no visible text): name it on the outer svg -->
<svg class="i" role="img" aria-label="Verified"><use href="#i-badge-check"/></svg>
```

Accessibility rules: use `aria-hidden="true"` whenever visible text or the control's `aria-label` already says what the icon means (that's 90% of cases). Use `role="img"` plus `aria-label` on the *outer* `<svg>` for a standalone icon. Don't rely on a `<title>` inside a `<symbol>`, because it isn't reliably exposed through `<use>`. `focusable="false"` is legacy-IE hygiene and harmless. Keep the sprite inline: an external `icons.svg#x` should work same-origin under `capacitor://localhost` / `https://localhost`, but that's UNVERIFIED on WKWebView (2026-10-18: no primary source states it, and it can only be settled by loading `icons.svg#x` on a device or simulator under Capacitor's `capacitor://localhost` scheme), and inline removes the question. Use `href`, not `xlink:href`. Avoid `display:none` on the sprite container; `width=0`/`height=0` is the safe hide.

Phosphor in the same pipeline: point `ICON_DIR` at `@phosphor-icons/core/assets/<weight>/` (file names carry the weight suffix, e.g. `house-thin.svg`; regular has none). Style it with `.i-ph { fill: currentColor; stroke: none; }`, because its viewBox is 256 and its weights are fills, so CSS stroke does nothing.

## Carrying three visual registers

**Recommendation: one stroke family (Lucide, or Tabler for breadth) and three CSS registers.** Don't mix families.

```css
[data-world="astra"]       { --i-stroke: 1.25; --i-cap: round;  --i-join: round; } /* hairline, pairs with serif italic */
[data-world="higher-self"] { --i-stroke: 1.75; --i-cap: round;  --i-join: round; } /* neutral working weight */
[data-world="brotherhood"] { --i-stroke: 2.25; --i-cap: square; --i-join: miter; } /* heavy, squared, tabular */
```

- **Why this works:** the 40-icon sprite is shipped once and all three worlds share it, so the register costs 0 extra bytes. The drawing language (metaphors, proportions) stays consistent, so a user moving between worlds reads "same product, different mood", not "three apps".
- **Its limit:** Lucide bakes rounded corners into the path geometry itself (its `house` uses `a2 2 0 0 1` arcs). `square`/`miter` sharpens line ends and straight joins but can't square an arc. Brotherhood becomes *squarer*, not square. If Brotherhood needs truly hard corners, the honest options are hand-redrawing its ~10 signature icons, or Tabler's outline set, whose geometry is more rectilinear (judge visually; I didn't measure that).
- **Phosphor alternative:** thin, regular and bold give a real designed-weight ladder (not just a thicker stroke), and `fill`/`duotone` add emphasis states. The cost is roughly 3× symbols for three weights, because each weight is separate geometry. Phosphor's shapes are also rounder and friendlier, which suits Astra and fights Brotherhood. Pick it only if per-weight optical correction matters more than bytes.
- **Material Symbols** is the only set with a true variable axis (`'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 48` per the package README; the CSS declares `font-weight: 100 700`). It would carry the registers in one file, but at 3.5–5.4 MB per style before subsetting, and with the ligature a11y problems above. Fine for an M3-styled Next app (see `material-3.md`), wrong for a single-file Capacitor document.

## Gotchas

- **Attribution is not optional under MIT/ISC/Apache.** The notice must ship with "copies or substantial portions". In a bundled app, put it in an About/Licenses screen or keep the comment in the sprite (the script above does). Lucide needs **both** notices (ISC and the Feather MIT), per its LICENSE (read 2026-10-18): ISC requires "the above copyright notice and this permission notice appear in all copies" (so the comment should carry the year, `Copyright (c) 2026 Lucide Icons and Contributors`, and the permission sentence, or a Licenses screen must); the MIT block for the Feather-derived list (`search`, `check`, `x`, `chevron-*`, `plus`, `calendar`, `clock`, `lock`, `info`, `trash-2` and ~130 more; `house` is not on it) requires "The above copyright notice and this permission notice shall be included in all copies or substantial portions". Because the sprite mixes both kinds, ship both. The sprite comment above is shorter than that; put the full text of both in a Licenses screen or a `LICENSES` block. Apache-2.0 (Material) also requires keeping the license and any NOTICE text.
- **Icon license ≠ trademark license.** Brand glyphs (Tabler ships `brand-*` icons; Lucide has none: `lucide-static@1.59.0/icons/` contains no github, twitter, facebook, instagram, linkedin, youtube, chrome, figma, slack or google entries, and `apple` is the fruit) are MIT-licensed artwork of someone else's trademark. Using a bank's or a platform's logo is governed by their brand terms, not the icon repo.
- **Mixed stroke widths look broken.** Heroicons outline is 1.5 and Lucide/Tabler are 2. Dropping a Heroicon into a Lucide UI reads as a rendering bug. If you must mix, normalize `stroke-width` in CSS (only possible for stroke sets, not Phosphor or Heroicons solid).
- **Optical size.** A 24-grid icon with stroke 2 at 16px renders a 1.33px stroke, often blurry on 1× screens. Options: `absoluteStrokeWidth` (Lucide React), `vector-effect: non-scaling-stroke` on the paths, or a set drawn for small sizes (Heroicons 20 mini / 16 micro, Material `opsz`). Keep icons at multiples of the grid (16/20/24/32) so 1px strokes stay on the pixel grid.
- **Touch target ≠ icon size.** The icon is 20–24px and the hit area is **≥ 48×48** (Android 48dp; Apple's floor is 44pt). Pad the button, don't scale the glyph. On Capacitor, also respect safe areas for bottom-bar icons (see the `webview-ui` skill).
- **`currentColor` + duotone.** Phosphor duotone's secondary layer uses reduced opacity, so it inherits color too. Check contrast of the faint layer on the dark/cinematic backgrounds; it can vanish below 3:1.
- **Per-icon naming drift.** Lucide renames icons (aliases like `home` → `house`). Pin exact versions in prototypes and the sprite script so a rebuild doesn't 404 a name.

## Use / don't use

- **Use Lucide** as the default everywhere React touches: shadcn/ui expects it, it's optimized by default in Next, and it's the source for the Alt. Ego sprite.
- **Use Tabler** when Lucide lacks a glyph (5,184 outline icons vs 2,159) and you need the same 24/2px convention; it drops into the same sprite pipeline.
- **Use Heroicons** only in Tailwind-UI-derived screens that already use it. 324 icons will run out, and its 1.5 stroke clashes with Lucide.
- **Use Phosphor** when a surface needs a designed weight ladder or duotone and can afford ~3× symbols. Add it to `optimizePackageImports`.
- **Use Material Symbols** only inside an M3-styled app. **Don't** ship any icon *web font* in the Alt. Ego single-file document. **Don't** load icons from a runtime CDN in Capacitor (it fails offline, and adds a third-party request to a Class A surface).

## Sources (fetched 2026-10-17)

- npm registry `latest`: https://registry.npmjs.org/lucide-react/latest · `lucide-static` · `@phosphor-icons/react` · `@phosphor-icons/web` · `@phosphor-icons/core` · `@tabler/icons` · `@tabler/icons-react` · `@heroicons/react` · `material-symbols`
- LICENSE files: https://raw.githubusercontent.com/lucide-icons/lucide/main/LICENSE · https://raw.githubusercontent.com/phosphor-icons/homepage/master/LICENSE · https://raw.githubusercontent.com/tabler/tabler-icons/main/LICENSE · https://raw.githubusercontent.com/tailwindlabs/heroicons/master/LICENSE
- Sample SVGs and folder listings (unpkg `?meta`): `lucide-static@1.59.0/icons/`, `@tabler/icons@3.49.0/icons/{outline,filled}/`, `heroicons@2.2.0/{24/outline,24/solid,20/solid,16/solid}/`, `@phosphor-icons/core/assets/{regular,thin}/`, `@phosphor-icons/web@2.1.2/`, `material-symbols@0.48.0/` (README, `outlined.css`)
- Type defs: https://unpkg.com/lucide-react@1.59.0/dist/lucide-react.d.ts
- 2026-10-18 sweep: npm registry `latest` for `lucide`, `lucide-react`, `lucide-static`, `@phosphor-icons/core`, `@phosphor-icons/react`, `@tabler/icons`, `heroicons` · https://raw.githubusercontent.com/lucide-icons/lucide/main/LICENSE · unpkg `?meta` listings of `lucide-static@1.59.0`, `lucide-react@1.59.0`, `material-symbols@0.48.0`, `@phosphor-icons/web@2.1.2`, `@phosphor-icons/core@2.1.1` · `@phosphor-icons/react@2.1.10/dist/{csr,ssr,lib}/*.es.js` · `lucide-react@1.59.0/dynamic.d.ts` · `material-symbols@0.48.0/index.d.ts` · 42 SVGs from `lucide-static@1.59.0/icons/` and `lucide-static@1.59.0/sprite.svg` (sprite built and gzipped locally in a temp folder)
- Next.js docs: https://raw.githubusercontent.com/vercel/next.js/canary/docs/01-app/03-api-reference/05-config/01-next-config-js/optimizePackageImports.mdx
- Not fetched (no claims sourced from them): lucide.dev, phosphoricons.com, tabler.io/icons, heroicons.com, fonts.google.com/icons.
