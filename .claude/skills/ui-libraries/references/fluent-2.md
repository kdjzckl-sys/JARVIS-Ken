# Microsoft Fluent 2 — Microsoft's cross-platform design language: neutral-grey surfaces, one blue brand ramp, flat 1px strokes, two-part shadows, all behind one token contract (459 theme keys)

> Verified 2026-10-16 · `@fluentui/react-components` **9.74.9** (latest, published 2026-09-23) · `@fluentui/react-theme` 9.2.2 → `@fluentui/tokens` **1.0.0-alpha.24** (the canonical value source despite the "alpha" tag) · `@fluentui/react-tabster` 9.26.18 (focus) · license **MIT** (all four) · status: v9 is the active line (v8 `@fluentui/react` is the legacy line, not covered); nightly + experimental tags ship daily. Values below were read from the published npm tarball and resolved with Node, not paraphrased from docs.

## Philosophy in 5 lines
1. Tokens are the contract: components never hold a hex; they read `tokens.colorNeutralBackground1`, which is the string `var(--colorNeutralBackground1)`, and a `FluentProvider` writes the actual values.
2. Neutral-first: almost every surface is grey; brand blue is reserved for the primary action, selection, links and focus-adjacent emphasis.
3. Hierarchy comes from layered neutral backgrounds (Background1 to 6) plus small shadows, not from heavy borders or colour.
4. Materials signal context, not decoration (fluent2.microsoft.design/material): Acrylic for transient light-dismiss surfaces, Mica for window base, Smoke to dim behind a modal, Solid everywhere else.
5. Motion is short and functional: 50 to 500 ms durations and named accelerate/decelerate/easy-ease curves. The official principles are "Natural on every platform", "Built for focus" ("Less visual clutter and noise keeps people centered, calm, and confident"), "One for all, all for one" and "Unmistakably Microsoft".

## Token architecture (global vs alias tokens; real names like colorNeutralBackground1, colorBrandBackground, borderRadiusMedium)
- **Global tokens** are raw scales with no meaning: `brandWeb[10..160]`, the grey palette, `fontSizeBase100..fontSizeHero1000`, `borderRadiusNone..borderRadiusCircular`, `spacingHorizontalXXS..XXXL`, `durationUltraFast..durationUltraSlow`, `curveAccelerateMax..curveLinear`, `strokeWidthThin..Thickest`.
- **Alias tokens** are semantic and theme-dependent: `colorNeutralForeground1`, `colorNeutralBackground1`, `colorBrandBackground`, `colorNeutralStroke1`, `colorStrokeFocus2`, `colorStatusDangerForeground1`, `shadow16`, `shadow16Brand`. Light and dark themes swap alias values; component code never changes.
- Naming grammar: `color` + `Neutral|Brand|Subtle|Transparent|Compound|Status|Palette` + `Foreground|Background|Stroke` + index (1 = primary) + state suffix (`Hover`, `Pressed`, `Selected`, `Disabled`).
- Themes exported: `webLightTheme`, `webDarkTheme`, `teamsLightTheme`, `teamsDarkTheme`, `teamsHighContrastTheme`, `teamsLightV21Theme`, `teamsDarkV21Theme`, plus `createLightTheme(brand)`, `createDarkTheme(brand)`, `createHighContrastTheme()`, `createTeamsDarkTheme()`. `webLightTheme` has **459** keys.
- CSS variable names are the token names verbatim with `--` (`--colorNeutralBackground1`, `--borderRadiusMedium`, `--shadow16`): no prefix, no kebab-case.

## Color (brand ramp 10–160, neutral roles, light/dark, real values where seen)
`brandWeb` (exact): 10 `#061724` · 20 `#082338` · 30 `#0a2e4a` · 40 `#0c3b5e` · 50 `#0e4775` · 60 `#0f548c` · 70 `#115ea3` · **80 `#0f6cbd`** (the Microsoft blue) · 90 `#2886de` · 100 `#479ef5` · 110 `#62abf5` · 120 `#77b7f7` · 130 `#96c6fa` · 140 `#b4d6fa` · 150 `#cfe4fa` · 160 `#ebf3fc`.

Resolved alias values (webLightTheme → webDarkTheme):

| Token | Light | Dark |
|---|---|---|
| colorNeutralForeground1 / 2 / 3 / 4 | #242424 / #424242 / #616161 / #707070 | #ffffff / #d6d6d6 / #adadad / #999999 |
| colorNeutralForegroundDisabled | #bdbdbd | #5c5c5c |
| colorNeutralBackground1 / 1Hover / 1Pressed | #ffffff / #f5f5f5 / #e0e0e0 | #292929 / #3d3d3d / #1f1f1f |
| colorNeutralBackground2 / 3 / 4 / 5 / 6 | #fafafa / #f5f5f5 / #f0f0f0 / #ebebeb / #e6e6e6 | #1f1f1f / #141414 / #0a0a0a / #000000 / #333333 |
| colorNeutralBackgroundInverted | #292929 | #ffffff |
| colorNeutralBackgroundAlpha | rgba(255,255,255,0.5) | rgba(26,26,26,0.5) |
| colorNeutralCardBackground | #fafafa | #333333 |
| colorSubtleBackground / Hover | transparent / #f5f5f5 | transparent / #383838 |
| colorBackgroundOverlay (Smoke) | rgba(0,0,0,0.4) | rgba(0,0,0,0.5) |
| colorBrandBackground / Hover / Pressed / Selected | #0f6cbd / #115ea3 / #0c3b5e / #0f548c | #115ea3 / #0f6cbd / #0c3b5e / #0f548c |
| colorBrandBackground2 | #ebf3fc | #082338 |
| colorBrandForeground1 / 2 / Link | #0f6cbd / #115ea3 / #115ea3 | #479ef5 / #62abf5 / #479ef5 |
| colorNeutralForegroundOnBrand | #ffffff | #ffffff |
| colorNeutralStroke1 / 1Hover / 2 | #d1d1d1 / #c7c7c7 / #e0e0e0 | #666666 / #757575 / #525252 |
| colorNeutralStrokeAccessible | #616161 | #adadad |
| colorBrandStroke1 / colorCompoundBrandStroke | #0f6cbd | #479ef5 |
| colorStrokeFocus1 / colorStrokeFocus2 | #ffffff / #000000 | #000000 / #ffffff |
| colorStatusDangerForeground1 / Background1 | #b10e1c / #fdf3f4 | #dc626d / #3b0509 |
| colorStatusSuccessForeground1 | #0e700e | #54b054 |

Read the dark column carefully. Dark `colorNeutralBackground1` is **#292929** (the card or content layer), while Background3 and Background4 go darker (#141414, #0a0a0a). The page canvas is the darker one, and content sits lighter on top of it.

## Type ramp (real names/sizes), Spacing, Radius, Elevation/shadows, Materials (Mica/Acrylic — web vs native)
**Fonts:** `fontFamilyBase` = `'Segoe UI', 'Segoe UI Web (West European)', -apple-system, BlinkMacSystemFont, Roboto, 'Helvetica Neue', sans-serif`. `fontFamilyMonospace` = `Consolas, 'Courier New', Courier, monospace`. `fontFamilyNumeric` puts `Bahnschrift` first. Weights: 400 / 500 / 600 / 700 (Regular / Medium / Semibold / Bold).

**Type ramp (size/line-height, weight):** caption2 10/14 · caption1 12/16 · body1 14/20 (400) · body1Strong 14/20 (600) · body2 16/22 · subtitle2 16/22 (600) · subtitle1 20/28 (600) · title3 24/32 (600) · title2 28/36 (600) · title1 32/40 (600) · largeTitle 40/52 (600) · display 68/92 (600). The body default is **14px**, which is dense; that is deliberate for productivity UI.

**Spacing** (same scale for `spacingHorizontal*` and `spacingVertical*`): None 0 · XXS 2 · XS 4 · SNudge 6 · S 8 · MNudge 10 · M 12 · L 16 · XL 20 · XXL 24 · XXXL 32 (px).

**Radius:** None 0 · Small 2 · **Medium 4** (default control) · Large 6 · XLarge 8 · 2XLarge 12 · 3XLarge 16 · 4XLarge 24 · 5XLarge 32 · 6XLarge 40 · Circular 10000px. **Stroke:** Thin 1 · Thick 2 · Thicker 3 · Thickest 4.

**Elevation:** every shadow is an *ambient* layer plus a *key* layer (`createShadowTokens(ambient, key)`):
`shadow2` `0 0 2px A, 0 1px 2px K` · `shadow4` `0 0 2px A, 0 2px 4px K` · `shadow8` `0 0 2px A, 0 4px 8px K` · `shadow16` `0 0 2px A, 0 8px 16px K` · `shadow28` `0 0 8px A, 0 14px 28px K` · `shadow64` `0 0 8px A, 0 32px 64px K`. Light: A = `rgba(0,0,0,0.12)`, K = `rgba(0,0,0,0.14)`. Dark: A = `rgba(0,0,0,0.24)`, K = `rgba(0,0,0,0.28)`. Each also exists as a brand-tinted `shadowNBrand` variant.

**Materials:** fluent2.microsoft.design/material defines Solid, Acrylic ("semi-transparent ... frosted glass", for "transient, light-dismiss surfaces such as popovers and menus"), Mica ("subtly tinted with someone's desktop background color when used on an active window"; neutral when inactive) and Smoke (dims beneath a modal; "always translucent black"). The site publishes **no numeric blur, tint or noise values**. Mica and Acrylic are **Windows-native** (WinUI/Windows App SDK). Mica samples the desktop wallpaper, which a browser cannot read, so **Mica is not reproducible on the web**. The npm token set has **no** `acrylic*` or `mica*` tokens. The web theme only ships alpha neutrals (`colorNeutralBackgroundAlpha`, `colorNeutralBackgroundAlpha2`, `colorTransparentBackground*`, `colorSubtleBackgroundLightAlpha*`) and `colorBackgroundOverlay` (Smoke).

## Motion (durationFast…, curveEasyEase… real values)
Durations: `durationUltraFast` 50ms · `durationFaster` 100ms · `durationFast` 150ms · `durationNormal` 200ms · `durationGentle` 250ms · `durationSlow` 300ms · `durationSlower` 400ms · `durationUltraSlow` 500ms.
Curves: `curveAccelerateMax` cubic-bezier(0.9,0.1,1,0.2) · `curveAccelerateMid` (1,0,1,1) · `curveAccelerateMin` (0.8,0,0.78,1) · `curveDecelerateMax` (0.1,0.9,0.2,1) · `curveDecelerateMid` (0,0,0,1) · `curveDecelerateMin` (0.33,0,0.1,1) · `curveEasyEaseMax` (0.8,0,0.2,1) · `curveEasyEase` (0.33,0,0.67,1) · `curveLinear` (0,0,1,1).
Rule of thumb from the names: things *entering* decelerate, things *leaving* accelerate, and on-screen moves use easy-ease.

## Signature patterns worth stealing
- **The numbered neutral layer stack.** Six background layers plus `Hover/Pressed/Selected` states per layer means you never invent a grey again.
- **Two-part shadows.** A tight ambient ring (`0 0 2px`) does the edge definition, so the key shadow can stay soft. Cards read crisp at small blur in both themes, and dark mode doubles the alpha rather than going lighter.
- **Brand ramp with paired dark mapping.** Light uses 80 (#0f6cbd) for action; dark uses 70 for background but 100 (#479ef5) for foreground and links, because blue text needs a lighter step on dark.
- **Focus ring as a pseudo-element, not `outline`** (`@fluentui/react-tabster` `createFocusOutlineStyle`): `::after` with `content:""`, `position:absolute`, `pointer-events:none`, `z-index:1`, `border: 2px solid colorStrokeFocus2`, `border-radius: borderRadiusMedium`, inset `calc(2px * -1)`, and under `@media (forced-colors: active)` the border colour becomes `Highlight`. It only shows on keyboard focus (a tabster focus-visible attribute), never on mouse click.
- **Button focus is drawn inside the box, not as a halo** (`@fluentui/react-button` 9.11.1 compiled CSS): `[data-fui-focus-visible]{border-color:var(--colorStrokeFocus2); box-shadow:0 0 0 var(--strokeWidthThin) var(--colorStrokeFocus2) inset; outline:var(--strokeWidthThick) solid var(--colorTransparentStroke)}`. The transparent outline is a forced-colors trick: it is invisible normally, and Windows High Contrast paints it. The primary button stacks `var(--shadow2), 0 0 0 1px focus2 inset, 0 0 0 2px var(--colorNeutralForegroundOnBrand) inset`, which gives a white inner ring on blue. Buttons also set `transition-duration:0.01ms` under `prefers-reduced-motion: reduce` and get a full `forced-colors` restyle.
- **Status triplets** (`colorStatusDanger/Success/Warning` × `Foreground1/Background1/Border1`): a tinted chip without a colour picker.

## Replicate without the dependency (drop-in CSS custom-property block dark+light; Tailwind v4 @theme mapping; 1–2 recipes e.g. acrylic-style surface done safely in CSS, focus-ring treatment. Real working code.)
Every value below is copied from `webLightTheme` and `webDarkTheme`. The variable names match Fluent's own, so a later swap to real `FluentProvider` is a no-op. Dark is the default here (Alt. Ego), and light is opt-in with `[data-theme="light"]`.
```css
:root, [data-theme="dark"] {
  color-scheme: dark;
  --colorNeutralForeground1:#ffffff; --colorNeutralForeground2:#d6d6d6; --colorNeutralForeground3:#adadad;
  --colorNeutralForegroundDisabled:#5c5c5c; --colorNeutralForegroundOnBrand:#ffffff;
  --colorNeutralBackground1:#292929; --colorNeutralBackground1Hover:#3d3d3d; --colorNeutralBackground1Pressed:#1f1f1f;
  --colorNeutralBackground2:#1f1f1f; --colorNeutralBackground3:#141414; --colorNeutralBackground4:#0a0a0a;
  --colorNeutralBackgroundAlpha:rgba(26,26,26,0.5); --colorBackgroundOverlay:rgba(0,0,0,0.5);
  --colorBrandBackground:#115ea3; --colorBrandBackgroundHover:#0f6cbd; --colorBrandBackgroundPressed:#0c3b5e;
  --colorBrandForeground1:#479ef5; --colorBrandForegroundLink:#479ef5;
  --colorNeutralStroke1:#666666; --colorNeutralStroke1Hover:#757575; --colorNeutralStroke2:#525252;
  --colorNeutralStrokeAccessible:#adadad; --colorStrokeFocus1:#000000; --colorStrokeFocus2:#ffffff;
  --colorStatusDangerForeground1:#dc626d; --colorStatusSuccessForeground1:#54b054;
  --shadow4:0 0 2px rgba(0,0,0,0.24), 0 2px 4px rgba(0,0,0,0.28);
  --shadow16:0 0 2px rgba(0,0,0,0.24), 0 8px 16px rgba(0,0,0,0.28);
  --shadow64:0 0 8px rgba(0,0,0,0.24), 0 32px 64px rgba(0,0,0,0.28);
}
[data-theme="light"] {
  color-scheme: light;
  --colorNeutralForeground1:#242424; --colorNeutralForeground2:#424242; --colorNeutralForeground3:#616161;
  --colorNeutralForegroundDisabled:#bdbdbd; --colorNeutralForegroundOnBrand:#ffffff;
  --colorNeutralBackground1:#ffffff; --colorNeutralBackground1Hover:#f5f5f5; --colorNeutralBackground1Pressed:#e0e0e0;
  --colorNeutralBackground2:#fafafa; --colorNeutralBackground3:#f5f5f5; --colorNeutralBackground4:#f0f0f0;
  --colorNeutralBackgroundAlpha:rgba(255,255,255,0.5); --colorBackgroundOverlay:rgba(0,0,0,0.4);
  --colorBrandBackground:#0f6cbd; --colorBrandBackgroundHover:#115ea3; --colorBrandBackgroundPressed:#0c3b5e;
  --colorBrandForeground1:#0f6cbd; --colorBrandForegroundLink:#115ea3;
  --colorNeutralStroke1:#d1d1d1; --colorNeutralStroke1Hover:#c7c7c7; --colorNeutralStroke2:#e0e0e0;
  --colorNeutralStrokeAccessible:#616161; --colorStrokeFocus1:#ffffff; --colorStrokeFocus2:#000000;
  --colorStatusDangerForeground1:#b10e1c; --colorStatusSuccessForeground1:#0e700e;
  --shadow4:0 0 2px rgba(0,0,0,0.12), 0 2px 4px rgba(0,0,0,0.14);
  --shadow16:0 0 2px rgba(0,0,0,0.12), 0 8px 16px rgba(0,0,0,0.14);
  --shadow64:0 0 8px rgba(0,0,0,0.12), 0 32px 64px rgba(0,0,0,0.14);
}
:root {
  --borderRadiusSmall:2px; --borderRadiusMedium:4px; --borderRadiusLarge:6px; --borderRadiusXLarge:8px;
  --durationFaster:100ms; --durationFast:150ms; --durationNormal:200ms; --durationGentle:250ms; --durationSlow:300ms;
  --curveEasyEase:cubic-bezier(0.33,0,0.67,1); --curveDecelerateMid:cubic-bezier(0,0,0,1);
  --curveAccelerateMid:cubic-bezier(1,0,1,1);
  --fontFamilyBase:'Segoe UI','Segoe UI Web (West European)',-apple-system,BlinkMacSystemFont,Roboto,'Helvetica Neue',sans-serif;
}
body { background: var(--colorNeutralBackground3); color: var(--colorNeutralForeground1); font-family: var(--fontFamilyBase); }
```
**Tailwind v4.** Use `@theme inline` so utilities emit `var(--…)` and follow the theme switch at runtime:
```css
@import "tailwindcss";
@theme inline {
  --color-fg-1: var(--colorNeutralForeground1);   --color-fg-2: var(--colorNeutralForeground2);
  --color-fg-3: var(--colorNeutralForeground3);   --color-canvas: var(--colorNeutralBackground3);
  --color-surface: var(--colorNeutralBackground1); --color-surface-hover: var(--colorNeutralBackground1Hover);
  --color-stroke: var(--colorNeutralStroke1);     --color-stroke-subtle: var(--colorNeutralStroke2);
  --color-brand: var(--colorBrandBackground);     --color-brand-hover: var(--colorBrandBackgroundHover);
  --color-brand-fg: var(--colorBrandForeground1); --color-danger: var(--colorStatusDangerForeground1);
  --radius-sm: var(--borderRadiusSmall); --radius-md: var(--borderRadiusMedium); --radius-lg: var(--borderRadiusXLarge);
  --shadow-4: var(--shadow4); --shadow-16: var(--shadow16); --shadow-64: var(--shadow64);
  --ease-fluent: var(--curveEasyEase); --ease-fluent-in: var(--curveDecelerateMid); --ease-fluent-out: var(--curveAccelerateMid);
  --text-body1: 14px; --text-body1--line-height: 20px; --text-subtitle1: 20px; --text-subtitle1--line-height: 28px;
  --text-title1: 32px; --text-title1--line-height: 40px; --text-display: 68px; --text-display--line-height: 92px;
}
```
Usage: `bg-surface hover:bg-surface-hover border border-stroke rounded-md shadow-16 duration-150 ease-fluent`.

**Recipe 1: acrylic-style transient surface (menus and popovers only).** Fluent publishes the *layers* (background, blur, exclusion blend, tint, noise; learn.microsoft.com acrylic page) but **no web numbers**. The blur, saturation and noise values below are this file's own choices, not Fluent's. Every legibility fallback lands on a solid token.
```css
.acrylic {
  position: relative; isolation: isolate;
  background: var(--colorNeutralBackground1);          /* solid fallback = Fluent "Solid" material */
  border: 1px solid var(--colorNeutralStroke2); border-radius: var(--borderRadiusXLarge);
  box-shadow: var(--shadow16);
}
@supports ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px))) {
  .acrylic {
    background: color-mix(in srgb, var(--colorNeutralBackground1) 72%, transparent);
    -webkit-backdrop-filter: blur(30px) saturate(125%); backdrop-filter: blur(30px) saturate(125%);
  }
  .acrylic::before {                                    /* noise layer; pointer-safe */
    content: ""; position: absolute; inset: 0; z-index: -1; border-radius: inherit; pointer-events: none;
    opacity: .04; background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='120'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
  }
}
@media (prefers-reduced-transparency: reduce) {
  .acrylic { background: var(--colorNeutralBackground1); backdrop-filter: none; -webkit-backdrop-filter: none; }
  .acrylic::before { display: none; }
}
@media (forced-colors: active) { .acrylic { background: Canvas; border-color: CanvasText; backdrop-filter: none; } }
.scrim { position: fixed; inset: 0; background: var(--colorBackgroundOverlay); } /* Smoke, behind dialogs */
```
Microsoft's own rules carry over: no accent-coloured text or links on acrylic, never two acrylic panes edge to edge (seam), never on large backgrounds. On Capacitor/Android WebView, `backdrop-filter` is GPU-heavy. Test on a real low-end phone, and keep it to one open surface at a time.

**Recipe 2: Fluent focus ring (keyboard only, forced-colors safe).** This is a port of `createFocusOutlineStyle`, using `:focus-visible` in place of tabster's attribute.
```css
.fui-focus { position: relative; outline: none; }
.fui-focus:focus-visible::after {
  content: ""; position: absolute; inset: -2px; pointer-events: none; z-index: 1;
  border: 2px solid var(--colorStrokeFocus2); border-radius: var(--borderRadiusMedium);
}
@media (forced-colors: active) { .fui-focus:focus-visible::after { border-color: Highlight; } }
/* Brand button variant, from react-button: inner white ring on blue */
.btn-primary:focus-visible { outline: 2px solid transparent;
  box-shadow: var(--shadow4), 0 0 0 1px var(--colorStrokeFocus2) inset, 0 0 0 2px var(--colorNeutralForegroundOnBrand) inset; }
```
`::after` does not render on `<input>`, `<img>` or other replaced elements. Put the class on a wrapper there. WCAG 2.2 focus-appearance math: a 2px black-on-white or white-on-#292929 ring is at maximum contrast.

## Gotchas
- **Density is not 48px.** A default (medium) Button computes to **32px** tall (5px + 20px line-height + 5px padding + 2 × 1px border), and icon-only medium is 32 × 32 (`min/max-width:32px`); small icon-only is 24px. For Alt. Ego and anything touch-first, raise to `min-height:48px` yourself. The tokens transfer; the sizes do not.
- **Body text is 14px** (`body1`). Fine for dashboards; on phones, iOS zooms into inputs under 16px. Use `body2` (16/22) for inputs.
- **Segoe UI ships only on Windows**, and self-hosting it is a licensing question (UNVERIFIED; check before embedding). The stack falls back to `-apple-system`/Roboto, so a Mac and an Android device render different fonts. Pick a real webfont if brand consistency matters.
- **Dark Background1 is #292929, not black.** If you invert the light mental model (Background1 = page), dark pages come out a muddy grey. Canvas = Background3 (#141414) and card = Background1 is the working mapping.
- **`colorBrandBackground` changes value across themes** (#0f6cbd → #115ea3) while `colorNeutralForegroundOnBrand` stays #ffffff. Never hard-code the light blue into a dark UI.
- **The tokens package is versioned `1.0.0-alpha.24`** even though it is the production dependency of `react-theme` 9.2.2. Pin exact versions; do not "upgrade to stable" by guessing.
- **SSR / Next.js App Router:** v9 styles are Griffel CSS-in-JS. The umbrella exports `RendererProvider`, `SSRProvider`, `createDOMRenderer` and `renderToStyleElements` for SSR, and component packages ship `"use client"` (seen in `react-button/lib/.../Button.js`). Expect a client-boundary provider plus style extraction; skipping it gives FOUC. React peer range is `>=16.14.0 <20.0.0`.
- Mica cannot be faked honestly on the web (no access to wallpaper). Any "Mica" CSS is just a tinted solid. Call it that.

## Use / don't use (for Kenneth's stack)
- **Use the tokens, not the library, for internal dashboards (Next.js + Tailwind v4).** The neutral layer stack, two-part shadows, 4px radius and 100–200ms easy-ease are the best-documented "calm enterprise" token set available. Copy the CSS block above; there is no Griffel runtime and nothing to fight with Tailwind.
- **Use `@fluentui/react-components` only** if a dashboard must look native inside Microsoft 365 or Teams (e.g., a client deliverable embedded in Teams). Then use the real `FluentProvider` with `teamsLightTheme`/`teamsDarkTheme`, not a port.
- **Don't use for the Auctus marketing site.** Fluent reads as "Microsoft product UI"; a marketing page wearing it looks like an Office settings pane. At most, steal the shadow formula and motion curves.
- **Don't use as Alt. Ego's visual language.** The cinematic, violet/cyan/gold dark brand is ratified, and Fluent's blue ramp and grey stack would flatten it. Steal three things only: the two-part shadow formula (dark alphas), the focus-ring recipe, and the acrylic fallback discipline (`prefers-reduced-transparency`, `forced-colors`, solid fallback). Size every target to 48px.
- `createLightTheme(brandRamp)` / `createDarkTheme(brandRamp)` take a 16-step ramp. To make an Auctus-coloured Fluent theme, build your own 10–160 ramp and pass it in rather than overriding individual tokens.

## Sources (URLs actually fetched)
- https://registry.npmjs.org/@fluentui/react-components (dist-tags, publish time, license)
- https://registry.npmjs.org/@fluentui/tokens/-/tokens-1.0.0-alpha.24.tgz (all token values, resolved via Node from `lib-commonjs`)
- https://registry.npmjs.org/@fluentui/react-theme/latest (dependency on tokens 1.0.0-alpha.24)
- https://registry.npmjs.org/@fluentui/react-tabster/-/react-tabster-9.26.18.tgz (`lib/focus/createFocusOutlineStyle.js`)
- https://fluent2.microsoft.design/material
- https://fluent2.microsoft.design/design-principles (four principles: Natural on every platform · Built for focus · One for all, all for one · Unmistakably Microsoft)
- https://learn.microsoft.com/en-us/windows/apps/design/style/acrylic (acrylic layers, fallbacks, do/don't; page dated 2026-10-02)
- https://registry.npmjs.org/@fluentui/react-components/-/react-components-9.74.9.tgz (exports, React peer range)
- https://registry.npmjs.org/@fluentui/react-button/-/react-button-9.11.1.tgz (`useButtonStyles.styles.js` compiled CSS: sizing, focus, reduced-motion)
- Attempted, failed (redirect to JS-rendered Storybook): react.fluentui.dev SSR docs page.
