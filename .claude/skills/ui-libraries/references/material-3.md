# Material Design 3 — Google's token-driven design system: HCT-generated color roles, a 15-role type scale, and state layers instead of hand-picked hover colors

> Verified 2026-10-16 · token sources: Jetpack Compose `androidx.compose.material3.tokens` on `androidx-main` (`TypeScaleTokens` header `VERSION: v0_103`; `ExpressiveMotionTokens` header `VERSION: v0_14_0`) · color: `@material/material-color-utilities` **0.4.0 on npm**. GitHub `main` is already ahead of it: it delegates to `ColorSpecDelegateImpl2026`, while the npm build ships `color_spec_2025.js` · license **Apache-2.0** (Compose tokens and material-web, both checked; color-utilities license UNVERIFIED but assumed Apache-2.0) · **material-web (`@material/web`) README: "MWC is in maintenance mode pending new maintainers"**. Don't build new web work on it. The spec is alive. The official web implementation is not.

**M3 Expressive** is real in code. Compose ships `ExpressiveMotionTokens` (spring physics), `*Emphasized` type roles, and new shape steps (`CornerLargeIncreased` 20, `CornerExtraLargeIncreased` 32, `CornerExtraExtraLarge` 48). The marketing launch date and the full Expressive component set (button groups, loading indicator, shape morphing) were not fetched: UNVERIFIED.

## Philosophy in 5 lines
1. Color is **generated, not picked**: one seed color goes into HCT, which produces 5 tonal palettes, and those produce ~30 semantic roles for light and dark.
2. Components never reference a hex. They reference a **role** (`primary`, `surfaceContainerHigh`), so theming is a token swap.
3. Interaction feedback is a **state layer**: an `on-*` colored overlay at a fixed opacity, not a bespoke hover color per component.
4. Elevation in M3 is mostly **tonal** (surface container steps). Shadows are secondary.
5. Expressive adds **physics** (springs split into *spatial* vs *effects*) and **emphasis** (heavier type, bigger corners) on top of the 2021 baseline.

## Token architecture (ref → sys → comp tiers)
- **Reference (`md.ref.*`)**: raw palette tones and typefaces, e.g. `md.ref.palette.primary40`, `md.ref.typeface.brand` / `.plain`. Compose mirrors this as `TypefaceTokens.Brand` / `Plain`, which `TypeScaleTokens` references.
- **System (`md.sys.*`)**: semantic roles. `md.sys.color.primary`, `md.sys.color.on-surface`, `md.sys.typescale.body-large.size`, `md.sys.shape.corner.large`, `md.sys.motion.duration.medium2`, `md.sys.motion.easing.emphasized`, `md.sys.state.hover.state-layer-opacity`, `md.sys.elevation.level2`.
- **Component (`md.comp.*`)**: e.g. `md.comp.filled-button.container.color` → `md.sys.color.primary`. material-web exposes these as CSS vars `--md-sys-color-primary`, `--md-filled-button-container-color` (naming pattern from the repo docs I know; individual comp-token names UNVERIFIED).
- The rule: comp → sys → ref, never skip a tier. Your app touches **sys** only. (The dotted `md.*` names are the spec convention. The Compose files use PascalCase `ColorSchemeKeyTokens`-style names; m3.material.io itself was not fetched.)

## Color (HCT, tonal palettes, roles, light/dark tones, contrast levels)
**HCT** = Hue, Chroma, Tone. Tone is L* (0 = black, 100 = white), so **tone difference predicts contrast**. That is the whole trick: a 40-vs-100 pair always clears 4.5:1, whatever the hue. The seed's hue and chroma produce palettes `primary`, `secondary`, `tertiary`, `neutral`, `neutralVariant`, plus `error`. The **variant** (TonalSpot default, Fidelity, Content, Monochrome, and others) decides chroma.

Role → palette → tone, verbatim from `color_spec_2021.ts` as `isDark ? D : L`:

| Role | Palette | Light | Dark |
|---|---|---|---|
| primary / secondary / tertiary / error | own | 40 | 80 |
| on-primary | primary | 100 | 20 |
| primary-container / error-container | own | 90 | 30 |
| on-primary-container | primary | 30 | 90 |
| surface / background | neutral | 98 | 6 |
| on-surface | neutral | 10 | 90 |
| surface-variant | neutralVariant | 90 | 30 |
| on-surface-variant | neutralVariant | 30 | 80 |
| surface-container-lowest | neutral | 100 | 4 |
| surface-container-low | neutral | 96 | 10 |
| surface-container | neutral | 94 | 12 |
| surface-container-high | neutral | 92 | 17 |
| surface-container-highest | neutral | 90 | 22 |
| surface-dim / surface-bright | neutral | 87 / 98 | 6 / 24 |
| outline / outline-variant | neutralVariant | 50 / 80 | 60 / 30 |
| inverse-surface / inverse-on-surface | neutral | 20 / 95 | 90 / 20 |
| inverse-primary | primary | 80 | 40 |
| scrim / shadow | neutral | 0 | 0 |

**Contrast levels.** Surface containers use `ContrastCurve(a,b,c,d).get(contrastLevel)`, which picks one of four values as contrast rises. For example, dark `surfaceContainerHighest` = `ContrastCurve(22, 22, 26, 30)`. Text roles carry contrast *ratio* targets: `primary` `ContrastCurve(3, 4.5, 7, 7)`, `onPrimary` `(4.5, 7, 11, 21)`, `outline` `(1.5, 3, 4.5, 7)`. The contrastLevel inputs, conventionally −1, 0, 0.5, 1, were not shown in the fetched file: UNVERIFIED. Fidelity/Content variants set `primaryContainer` to the **seed's own tone**. Use these when the brand color must survive.

## Type scale, Spacing/grid, Shape, Elevation (real values)
**Type** (`TypeScaleTokens`, size/line-height in sp ≈ px on web, tracking in sp. Divide by size for em.)

| Role | Size/LH | Track | Wt | | Role | Size/LH | Track | Wt |
|---|---|---|---|---|---|---|---|---|
| display-large | 57/64 | -0.2 | 400 | | title-medium | 16/24 | 0.2 | 500 |
| display-medium | 45/52 | 0 | 400 | | title-small | 14/20 | 0.1 | 500 |
| display-small | 36/44 | 0 | 400 | | body-large | 16/24 | 0.5 | 400 |
| headline-large | 32/40 | 0 | 400 | | body-medium | 14/20 | 0.2 | 400 |
| headline-medium | 28/36 | 0 | 400 | | body-small | 12/16 | 0.4 | 400 |
| headline-small | 24/32 | 0 | 400 | | label-large | 14/20 | 0.1 | 500 |
| title-large | 22/28 | 0 | 400 | | label-medium / small | 12/16, 11/16 | 0.5 | 500 |

Display, headline and title-large use the **Brand** face. Everything else uses **Plain**. *Emphasized* (Expressive) keeps the same sizes and bumps weight: display through title-large go to Medium, title-medium/small and labels go to Bold, body goes to Medium. Compose marks that block "TODO update with the generated tokens once available", so treat it as provisional. Compose lists body-medium tracking as 0.2, but its Emphasized twin says 0.25. Pick one deliberately.

**Spacing/grid**: 4dp base / 8dp rhythm, window size classes (compact <600, medium 600–839, expanded 840+). Not re-fetched: UNVERIFIED. Touch target **48×48dp** (matches Kenneth's floor).

**Shape** (`ShapeTokens`, dp): none 0 · extra-small 4 · small 8 · medium 12 · large 16 · **large-increased 20** · extra-large 28 · **extra-large-increased 32** · **extra-extra-large 48** · full = pill. Variants: `*Top`, `LargeStart`/`LargeEnd` (only one side rounded, for sheets and drawers). Bold = Expressive additions.

**Elevation** (`ElevationTokens`, dp): level0 0 · level1 1 · level2 3 · level3 6 · level4 8 · level5 12. In M3, raise a surface by moving it **up a surface-container step**. Use a shadow only for floating things (FAB, menu).

## Motion (easing/duration and spring tokens, real values)
Durations (`MotionTokens`, ms): short1–4 = 50/100/150/200 · medium1–4 = 250/300/350/400 · long1–4 = 450/500/550/600 · extra-long1–4 = 700/800/900/1000.

Easing (cubic-bezier): standard `0.2,0,0,1` · standard-accelerate `0.3,0,1,1` · standard-decelerate `0,0,0,1` · emphasized `0.2,0,0,1`* · emphasized-decelerate `0.05,0.7,0.1,1` · emphasized-accelerate `0.3,0,0.8,0.15` · legacy `0.4,0,0.2,1` · linear. *On the web, true "emphasized" is a two-segment path that a single bezier can't express. Compose stores the bezier stand-in.

**Expressive springs** (`ExpressiveMotionTokens`, damping ratio / stiffness):

| Speed | Spatial (position, size, shape: may overshoot) | Effects (color, opacity: no overshoot) |
|---|---|---|
| fast | 0.6 / 800 | 1.0 / 3800 |
| default | 0.8 / 380 | 1.0 / 1600 |
| slow | 0.8 / 200 | 1.0 / 800 |

The design rule worth stealing: **spatial springs bounce, effect springs never do.** Alpha overshooting past 1 is a bug.

## Signature patterns worth stealing
- **State layers.** Opacity tokens (`StateTokens`): hover **0.08**, focus **0.10**, pressed **0.10**, dragged **0.16**. The layer color is the content color (`on-primary` on a primary button), so it works on every surface for free.
- **Disabled** = container on-surface at 12%, content on-surface at 38% (from memory, not in fetched files: UNVERIFIED).
- **Container / on-container pairs.** Every accent has a loud (`primary`) and a quiet (`primary-container`) form, each with a guaranteed-contrast foreground. That gives dashboards four accent emphasis levels without new colors.
- **Surface-container ladder** instead of shadows. Ideal for dark mode, where shadows are invisible anyway.
- **Tone-delta contrast reasoning**: ~50 tones apart ≈ 4.5:1 for text (rule of thumb; exact ratio UNVERIFIED). Use it to audit any palette, not just Material ones.
- **Spatial vs effects split** in motion (above).

## Replicate without the dependency
The hexes below are **real output** of `@material/material-color-utilities` 0.4.0, `SchemeTonalSpot`, seed `#7C3AED`, contrast 0. That seed is an example only; regenerate it for a real brand. Note that TonalSpot **desaturated** the seed to `#67548e`. Use `SchemeFidelity` or `SchemeContent` if the brand violet must survive.

```css
:root { /* light */
  --md-sys-color-primary:#67548e; --md-sys-color-on-primary:#ffffff;
  --md-sys-color-primary-container:#eaddff; --md-sys-color-on-primary-container:#4f3d74;
  --md-sys-color-secondary:#635b70; --md-sys-color-secondary-container:#e9def8; --md-sys-color-on-secondary-container:#4b4358;
  --md-sys-color-tertiary:#7e525e; --md-sys-color-tertiary-container:#ffd9e1;
  --md-sys-color-error:#ba1a1a; --md-sys-color-on-error:#ffffff; --md-sys-color-error-container:#ffdad6; --md-sys-color-on-error-container:#93000a;
  --md-sys-color-surface:#fef7ff; --md-sys-color-on-surface:#1d1b20; --md-sys-color-on-surface-variant:#49454e;
  --md-sys-color-surface-container-lowest:#ffffff; --md-sys-color-surface-container-low:#f8f1fa;
  --md-sys-color-surface-container:#f2ecf4; --md-sys-color-surface-container-high:#ece6ee; --md-sys-color-surface-container-highest:#e7e0e8;
  --md-sys-color-outline:#7a757f; --md-sys-color-outline-variant:#cbc4cf;
  --md-sys-color-inverse-surface:#322f35; --md-sys-color-inverse-on-surface:#f5eff7; --md-sys-color-inverse-primary:#d2bcfd;
  --md-sys-state-hover:.08; --md-sys-state-focus:.10; --md-sys-state-pressed:.10; --md-sys-state-dragged:.16;
  --md-sys-shape-corner-small:8px; --md-sys-shape-corner-medium:12px; --md-sys-shape-corner-large:16px; --md-sys-shape-corner-extra-large:28px;
  --md-sys-motion-easing-standard:cubic-bezier(.2,0,0,1); --md-sys-motion-easing-emphasized-decelerate:cubic-bezier(.05,.7,.1,1);
  --md-sys-motion-easing-emphasized-accelerate:cubic-bezier(.3,0,.8,.15);
  --md-sys-motion-duration-short4:200ms; --md-sys-motion-duration-medium2:300ms; --md-sys-motion-duration-long2:500ms;
  /* Expressive spring 0.8/380 as linear(), settles to 0.1% in ~443ms (computed, see Gotchas) */
  --md-spring-default-spatial:linear(0,.053,.176,.324,.474,.609,.723,.815,.884,.934,.969,.991,1.005,1.012,1.015,1.015,1.014,1.012,1.009,1.007,1.005,1.004,1.002,1.001,1);
  --md-spring-default-spatial-ms:443ms;
  /* 0.6/800 settles in ~407ms, peaks at 1.094 */
  --md-spring-fast-spatial:linear(0,.094,.302,.539,.752,.914,1.02,1.076,1.094,1.089,1.07,1.048,1.027,1.011,1,.993,.991,.991,.993,.995,.997,.999,1,1.001,1);
  --md-spring-fast-spatial-ms:407ms;
  color-scheme: light; background: var(--md-sys-color-surface); color: var(--md-sys-color-on-surface);
}
:root[data-theme="dark"], .dark { /* dark: same seed, isDark=true */
  --md-sys-color-primary:#d2bcfd; --md-sys-color-on-primary:#38265c;
  --md-sys-color-primary-container:#4f3d74; --md-sys-color-on-primary-container:#eaddff;
  --md-sys-color-secondary:#cdc2db; --md-sys-color-secondary-container:#4b4358; --md-sys-color-on-secondary-container:#e9def8;
  --md-sys-color-tertiary:#f0b7c5; --md-sys-color-tertiary-container:#643b46;
  --md-sys-color-error:#ffb4ab; --md-sys-color-on-error:#690005; --md-sys-color-error-container:#93000a; --md-sys-color-on-error-container:#ffdad6;
  --md-sys-color-surface:#151218; --md-sys-color-on-surface:#e7e0e8; --md-sys-color-on-surface-variant:#cbc4cf;
  --md-sys-color-surface-container-lowest:#0f0d13; --md-sys-color-surface-container-low:#1d1b20;
  --md-sys-color-surface-container:#211f24; --md-sys-color-surface-container-high:#2b292f; --md-sys-color-surface-container-highest:#36343a;
  --md-sys-color-outline:#948f99; --md-sys-color-outline-variant:#49454e;
  --md-sys-color-inverse-surface:#e7e0e8; --md-sys-color-inverse-on-surface:#322f35; --md-sys-color-inverse-primary:#67548e;
  color-scheme: dark;
}
@media (prefers-reduced-motion: reduce) { :root { --md-spring-default-spatial: linear; --md-spring-fast-spatial: linear; } }
```

**Tailwind v4 mapping** (`@theme inline` so utilities read the live vars and dark mode flips them):
```css
@import "tailwindcss";
@theme inline {
  --color-primary: var(--md-sys-color-primary);        --color-on-primary: var(--md-sys-color-on-primary);
  --color-primary-container: var(--md-sys-color-primary-container);
  --color-on-primary-container: var(--md-sys-color-on-primary-container);
  --color-surface: var(--md-sys-color-surface);        --color-on-surface: var(--md-sys-color-on-surface);
  --color-on-surface-variant: var(--md-sys-color-on-surface-variant);
  --color-surface-container-low: var(--md-sys-color-surface-container-low);
  --color-surface-container: var(--md-sys-color-surface-container);
  --color-surface-container-high: var(--md-sys-color-surface-container-high);
  --color-surface-container-highest: var(--md-sys-color-surface-container-highest);
  --color-outline: var(--md-sys-color-outline);        --color-outline-variant: var(--md-sys-color-outline-variant);
  --color-error: var(--md-sys-color-error);
  --radius-md3-sm: 8px; --radius-md3-md: 12px; --radius-md3-lg: 16px; --radius-md3-xl: 28px;
  --ease-md-standard: cubic-bezier(.2,0,0,1); --ease-md-decel: cubic-bezier(.05,.7,.1,1);
  --text-body-lg: 16px; --text-body-lg--line-height: 24px; --text-body-lg--letter-spacing: .03125em;
  --text-title-md: 16px; --text-title-md--line-height: 24px; --text-title-md--font-weight: 500;
  --text-label-lg: 14px; --text-label-lg--line-height: 20px; --text-label-lg--letter-spacing: .00714em; --text-label-lg--font-weight: 500;
}
@custom-variant dark (&:where(.dark, .dark *, [data-theme=dark], [data-theme=dark] *));
```
This gives you `bg-surface-container-high text-on-surface rounded-md3-xl ease-md-standard text-label-lg`.

**Recipe 1: state-layer filled button** (one `::before` does hover, focus and press for any color pair):
```css
.md-btn { position:relative; isolation:isolate; overflow:hidden; min-height:48px; min-width:48px; padding:0 24px;
  border:0; border-radius:9999px; background:var(--md-sys-color-primary); color:var(--md-sys-color-on-primary);
  font:500 14px/20px system-ui, sans-serif; letter-spacing:.1px; cursor:pointer; }
.md-btn::before { content:""; position:absolute; inset:0; z-index:-1; background:currentColor; opacity:0;
  transition:opacity var(--md-sys-motion-duration-short4) var(--md-sys-motion-easing-standard); }
.md-btn:hover::before { opacity:var(--md-sys-state-hover); }
.md-btn:focus-visible::before { opacity:var(--md-sys-state-focus); }
.md-btn:active::before { opacity:var(--md-sys-state-pressed); }
.md-btn:focus-visible { outline:3px solid var(--md-sys-color-secondary); outline-offset:2px; }
.md-btn--tonal { background:var(--md-sys-color-secondary-container); color:var(--md-sys-color-on-secondary-container); }
.md-btn:disabled { background:color-mix(in srgb, var(--md-sys-color-on-surface) 12%, transparent);
  color:color-mix(in srgb, var(--md-sys-color-on-surface) 38%, transparent); cursor:not-allowed; }
.md-btn:disabled::before { display:none; }
```
**Recipe 2: filled text field** (top-rounded container, active indicator, floating label, no JS):
```html
<label class="md-field"><input placeholder=" " /><span>Email</span></label>
```
```css
.md-field { position:relative; display:block; min-height:56px; border-radius:4px 4px 0 0;
  background:var(--md-sys-color-surface-container-highest); box-shadow:inset 0 -1px var(--md-sys-color-on-surface-variant); }
.md-field:focus-within { box-shadow:inset 0 -2px var(--md-sys-color-primary); }
.md-field input { all:unset; box-sizing:border-box; width:100%; padding:24px 16px 8px; font:400 16px/24px system-ui; color:var(--md-sys-color-on-surface); }
.md-field span { position:absolute; left:16px; top:16px; font:400 16px/24px system-ui; color:var(--md-sys-color-on-surface-variant);
  pointer-events:none; transform-origin:left top; transition:transform 150ms var(--md-sys-motion-easing-standard), color 150ms; }
.md-field input:focus + span, .md-field input:not(:placeholder-shown) + span { transform:translateY(-10px) scale(.75); }
.md-field:focus-within span { color:var(--md-sys-color-primary); }
.md-field:hover::before { content:""; position:absolute; inset:0; border-radius:inherit; pointer-events:none;
  background:var(--md-sys-color-on-surface); opacity:var(--md-sys-state-hover); }
```
The 56px field height and 4px top corners are the M3 filled-field spec as I remember it: UNVERIFIED. The tokens it uses are verified.

## Gotchas
- **material-web is in maintenance mode.** Don't adopt `@material/web` for Next.js. It is also Lit web components, so expect SSR/hydration friction in React. Copy the tokens and leave the library.
- **npm lags GitHub on color.** npm 0.4.0 ships `color_spec_2025`; `main` delegates to a 2026 spec. The same seed can give different hexes depending on version. Pin the version and commit the generated CSS. Never generate at runtime in production.
- **npm 0.4.0 won't run in plain Node.** Its ESM imports are extensionless (`ERR_MODULE_NOT_FOUND .../dynamic_color`). Run it through a bundler (Next/Vite are fine) or a resolve hook. Hit live on 2026-10-16.
- **TonalSpot mutes your brand.** `#7C3AED` came out as `#67548e`. For Alt. Ego's violet/cyan/gold accents use Fidelity/Content, or hand-set the accent and keep only the M3 *neutral* ladder.
- **Springs to CSS:** Compose specs a spring with no duration, and CSS needs one. The `linear()` curves above were computed from the damped-oscillator closed form (mass 1, settle = ln(1000)/(ζ·ω0)). Default and slow spatial share ζ = 0.8, so their **shape is identical**. Only the duration differs (443 vs 611 ms). Effects springs are critically damped: plain `ease-out` around 230 ms (default), 150 ms (fast) and 325 ms (slow) is a fair stand-in. These durations are derived, not official.
- **"Emphasized" easing ≠ its bezier.** Compose stores `0.2,0,0,1`, the same as standard. The real emphasized curve is a path. Use `emphasized-decelerate` for enters.
- **Type values are in sp.** Tracking is absolute sp, not em. Convert as tracking ÷ size em (0.5 / 16 = 0.03125em).
- **State-layer opacities are tiny on dark surfaces.** At 8%, hover on `#151218` is subtle, so check that it's perceivable. Focus must also have a visible outline. A 10% layer alone fails WCAG 2.4.7/2.4.11 intent.
- **Surface roles.** `background` and `surface` resolve to the same tone (98/6). Card on `surface-variant` is the older pattern; the `surface-container-*` ladder replaced it (the 2023 date is from memory: UNVERIFIED).

## Use / don't use (for Kenneth's stack)
- **Dense internal dashboards: USE the tokens.** The surface-container ladder, container/on-container pairs, the type scale and state layers are a ready-made, contrast-safe system. Map them through `@theme inline` and pair with shadcn/Radix for behavior.
- **Alt. Ego (dark, cinematic, Capacitor): STEAL selectively.** Take the dark neutral ladder (tones 4/6/10/12/17/22/24), state layers, the spatial-vs-effects spring split and the 48dp targets. **Don't** take TonalSpot-generated accents, which fight the ratified violet/cyan/gold, or M3's Android-native look. Cinematic needs more contrast range than M3 gives by default.
- **Auctus marketing site: DON'T** look Material. It reads "Google template" to execs. Borrow only the tone-delta contrast discipline and easing curves.
- **Never** install `@material/web` or MUI just for the look. Zero-dependency CSS vars cover 90% of it.

## Sources (URLs actually fetched)
- https://raw.githubusercontent.com/androidx/androidx/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/TypeScaleTokens.kt
- https://raw.githubusercontent.com/androidx/androidx/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/MotionTokens.kt
- https://raw.githubusercontent.com/androidx/androidx/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/ExpressiveMotionTokens.kt
- https://raw.githubusercontent.com/androidx/androidx/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/ShapeTokens.kt
- https://raw.githubusercontent.com/androidx/androidx/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/StateTokens.kt
- https://raw.githubusercontent.com/androidx/androidx/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/ElevationTokens.kt
- https://raw.githubusercontent.com/material-foundation/material-color-utilities/main/typescript/dynamiccolor/material_dynamic_colors.ts
- https://raw.githubusercontent.com/material-foundation/material-color-utilities/main/typescript/dynamiccolor/color_spec_2021.ts
- https://github.com/material-components/material-web (README: maintenance-mode notice, Apache-2.0)
- npm `@material/material-color-utilities@0.4.0`, installed and executed locally to generate the hex block (not a URL fetch)
