# Radix Colors: 12-step role-numbered color scales, light/dark pairs, alpha twins

> Verified 2026-10-18 · `@radix-ui/colors` **3.0.0** (npm latest) · license **MIT** · status: published by 6 npm maintainers (registry record has no `repository` field; activity cadence UNVERIFIED, check the publish date before betting on updates) · the docs site shows "Please upgrade to the new version" on `/colors/custom`, meaning the generator moved to the Radix Themes/new-site line (UNVERIFIED where). Radix Themes' own generator algorithm is **not documented**.

## What it is

A set of **31 hand-tuned color scales** (plus black/white alpha "Overlays"), each with **12 steps where the step number is the job**. Every scale ships four flavors: light, light-alpha, dark, dark-alpha. It is only CSS custom properties (or JS objects), no runtime, no components. The thing worth stealing is the *role contract per step*, because it makes light/dark and any accent swappable without re-deciding colors.

Scales (docs `/scales`): Gray, Mauve, Slate, Sage, Olive, Sand | Gold, Bronze, Brown, Yellow, Amber, Orange | Tomato, Red, Ruby, Crimson, Pink, Plum | Purple, Violet, Iris, Indigo, Blue, Cyan, Teal | Jade, Green, Grass, Lime, Mint, Sky.

## Setup

**Next.js App Router + Tailwind v4** (verified commands; file names verified in the jsDelivr listing for 3.0.0):

```bash
npm install @radix-ui/colors
```
```css
/* app/globals.css: import only the scales you use */
@import "@radix-ui/colors/violet.css";        /* light  -> :root, .light, .light-theme */
@import "@radix-ui/colors/violet-dark.css";   /* dark   -> .dark, .dark-theme */
@import "@radix-ui/colors/violet-alpha.css";
@import "@radix-ui/colors/violet-dark-alpha.css";
@import "@radix-ui/colors/mauve.css";
@import "@radix-ui/colors/mauve-dark.css";
/* dark mode = put class="dark" on <body> or a parent (docs: Usage) */
```
Tailwind v4 mapping (not from Radix docs, standard v4): `@theme inline { --color-accent-9: var(--violet-9); }`.

**Static HTML / Alt. Ego (no bundler):** copy the variables into your own stylesheet instead of linking a CDN. Pin if you ever do link: `https://cdn.jsdelivr.net/npm/@radix-ui/colors@3.0.0/violet-dark.css` (never `@latest` in a shipping app). Variable names: `--violet-1…12`, alpha `--violet-a1…a12`. Verified file shape (violet-dark.css, 3.0.0):

```css
.dark, .dark-theme { --violet-1: #14121f; /* … */ --violet-12: #e2ddfe; }
@supports (color: color(display-p3 1 1 1)) {
  @media (color-gamut: p3) { .dark, .dark-theme { --violet-1: color(display-p3 0.077 0.071 0.118); /* … */ } }
}
```
**P3 is not a separate file in v3.** The sRGB hex and the `color(display-p3 …)` override live in the same file behind `@supports` + `@media (color-gamut: p3)` (no `p3` file names in the 3.0.0 listing; the `/overview/p3` docs URL 404'd). iOS 15.0 floor: `color(display-p3 …)` has been in Safari since 10 (UNVERIFIED here, check BCD `css/types/color.json` before relying), and the `@supports` guard makes it fall back to the hex either way.

## Token system

### The 12 roles (docs `/palette-composition/understanding-the-scale`, verbatim use-cases) against Geist and M3

| Radix step | Radix use case | Geist (10-step, from geist.md) | M3 dark (tone, from material-3.md) |
|---|---|---|---|
| 1 | App background | 100 default background (and `background-100`) | surface/background, neutral tone 6 |
| 2 | Subtle background (cards, sidebars, code blocks) | `background-200` secondary | surface-container-low/container, neutral 10-12 |
| 3 | UI element background | 100 default bg | surface-container-high, neutral 17 |
| 4 | Hovered UI element background | 200 hover bg | surface-container-highest, neutral 22 (M3 hover is a state layer, not a tone) |
| 5 | Active / selected element background | 300 active bg | primary-container, tone 30 (selected) |
| 6 | Subtle borders and separators | 400 default border | outline-variant, neutralVariant 30 |
| 7 | Element border and focus rings | 500 hover border | (outline 60 is nearer step 8) |
| 8 | Hovered element border | 600 active border | outline, neutralVariant 60 |
| 9 | Solid backgrounds (highest chroma) | 700 high-contrast bg | primary tone 80 (solid accent) |
| 10 | Hovered solid backgrounds | 800 hover high-contrast bg | state layer on primary (+0.08/0.10) |
| 11 | Low-contrast text | 900 secondary text/icons | on-surface-variant, neutralVariant 80 |
| 12 | High-contrast text | 1000 primary text/icons | on-surface, neutral 90 |

Rows are role alignment, not value equality. Differences that matter: Radix spends **three steps (3/4/5) on component background states** and **three (6/7/8) on borders**, same as Geist's 100-300 / 400-600 but with a separate "subtle bg" pair (1-2) Geist keeps in `background-100/200`. M3 gets its ladder from *tone* in HCT and uses state-layer overlays for hover, Radix bakes hover into the next step number.

Documented guarantees: steps 11 and 12 are "guaranteed to Lc 60 and Lc 90 APCA contrast ratio on top of a step 2 background" of the same scale. Step 9 "has the highest chroma of all steps". "Most step 9 colors are designed for white foreground text." **Sky, Mint, Lime, Yellow and Amber are designed for dark foreground text and steps 9 and 10.** Those are the "bright" scales (see Gotchas).

### Light/dark pairs
Each scale has a `-dark` file with the same variable names, so components reference `--violet-9` and the class on `<body>` flips the meaning. Do not mix: step N in dark is the same *role*, not the same lightness.

### Alpha scales: why they matter
Each color has a transparent twin (`--violet-a1…a12`) that composites to the solid step **on the scale's intended background** and keeps the hue over anything else. Verified from `violet-dark-alpha.css`: `--violet-a3: #8354fe36`, `--violet-a9: #8668ffcc`, and `a11`/`a12` are **opaque** (`#baa7ff`, `#e3defffe`), because text must not show what's behind it. Use alpha for tinted fills, hovers and borders over images, gradients, or cards that sit on different surfaces (a solid step 4 over a colored card turns muddy; `a4` takes the card's color). Cost: contrast is no longer a fixed number, it depends on what's behind.

### The gray-pairing rule
Docs (`/palette-composition/composing-a-palette`, "natural pairing"): pick the gray whose hue is nearest the accent. The page has no labeled table; the grouping it implies:

| Gray | Hue family | Pairs with |
|---|---|---|
| Mauve | purple | tomato, red, ruby, crimson, pink, plum, purple, violet |
| Slate | blue | iris, indigo, blue, sky, cyan |
| Sage | green | mint, teal, jade, green |
| Olive | lime | grass, lime |
| Sand | yellow | yellow, amber, orange, brown |
| Gray | none | anything ("neutral pairing") |

Docs caution: with many colorful components (Badges), a saturated gray may clash, especially in dark. Docs also say Radix Colors "aren't meant to be customized" (changing them can break accessibility and balance); add custom scales alongside.

### The "contrast" color for step 9
Radix Themes ships a per-scale foreground (white for most, dark for the five bright scales). The Colors docs I fetched do not name a variable for it (UNVERIFIED: a `--<scale>-contrast` variable exists in Themes, not confirmed). In your own CSS, define it yourself: `--on-accent` = white for dark violet-like step 9, near-black for bright ones.

### The custom palette generator (what is documented)
`/colors/docs/overview/custom-palettes` + `/colors/custom`. **Inputs:** "a couple of reference colors" (accent + gray) in any CSS color format incl. `color(display-p3 …)`, plus a light/dark appearance toggle. **Output:** steps 1-12, alpha variants, wide-gamut definitions, the closest sRGB fallback, and, for Radix Themes only, extra surface / indicator / track colors. Not documented: the algorithm, how steps are picked, a background input (contrast stays "similar as long as you use a reasonable background"). So the generator is a black box you paste from; this file's script below is my own clean-room substitute, not a copy.

## Signature patterns

1. **Role = number.** `bg: 3, hover: 4, active: 5, border: 6/7/8, solid: 9, solid hover: 10, text: 11/12`. A button is `bg-3 border-7 text-11`, hover `bg-4 border-8`, pressed `bg-5`.
2. **One component, any hue.** Docs example: `background-color: var(--blue-4); color: var(--blue-11); border-color: var(--blue-7);` (swap `blue` for `violet` and the contrast promise holds).
3. **Dark text on bright solids.** Amber/yellow/sky step 9 are light (measured below), foreground is near-black.
4. **Alpha over images and mixed surfaces**, solid over a known flat surface.

### Measured shape of the real dark scales (my conversion of the shipped hex to OKLCH, `@radix-ui/colors@3.0.0`)

| step | violet L / C | cyan L / C | amber L / C | sky L / C | gray L |
|---|---|---|---|---|---|
| 1 | .191 / .026 | .192 / .018 | .185 / .013 | .190 / .025 | .178 |
| 2 | .211 / .032 | .214 / .019 | .212 / .018 | .216 / .029 | .213 |
| 3 | .271 / .065 | .273 / .043 | .258 / .044 | .271 / .054 | .252 |
| 5 | .349 / .099 | .363 / .068 | .336 / .072 | .373 / .078 | .313 |
| 7 | .445 / .110 | .478 / .083 | .454 / .082 | .488 / .098 | .402 |
| 8 | .518 / .131 | .557 / .099 | .536 / .096 | .557 / .115 | .489 |
| 9 | .542 / .179 | .660 / .122 | **.854** / .157 | **.861** / .103 | .538 |
| 10 | .589 / .169 | .699 / .119 | .885 / .181 | .908 / .073 | .583 |
| 11 | .778 / .125 | .785 / .116 | .862 / .173 | .793 / .099 | .770 |
| 12 | .912 / .045 | .910 / .057 | .935 / .072 | .934 / .053 | .949 |

Takeaways: steps 1-8 lightness is nearly identical across hues (0.18-0.56), only chroma and hue differ; chroma peaks at step 9; step 12 is L≈0.91-0.95 with low chroma; hue drifts a few degrees across steps (cyan 223→211, amber 78→96), it is not locked. Bright scales jump to L≈0.85-0.92 at step 9 and put 11 *near* 9.

## Replicate without the dependency

### The math (stated explicitly)

For accent hex A, convert to OKLCH (L9, C9, h). For each world, dark scale:

| Step | L (OKLCH) | C | h |
|---|---|---|---|
| 1-8 | fixed ramp .185 .212 .265 .305 .345 .395 .455 .535 (rounded from the measured Radix dark scales above) | C9 × [.10 .15 .30 .42 .50 .55 .60 .68] | h |
| 9 | L9 (the accent itself, hex forced exact) | C9 | h |
| 10 | min(L9+.03, .93) | C9 | h |
| 11 | clamp(L9+.01, .80, .90) | C9 × .85 | h |
| 12 | .93 | max(.03, C9 × .30) | h |

Fixed hue (no drift, simpler than Radix), fixed L ramp, chroma curve proportional to the accent's own chroma, gamut-mapped to sRGB by lowering C until inside the gamut. The paired neutral uses Radix gray-dark's measured L (.178 .213 .252 .285 .313 .348 .402 .489 .538 .583 .770 .949) with C ≈ .004-.014 at the accent hue, i.e. a self-built Mauve/Slate/Sand. **These values are mine, not Radix's.**

### Result: three computed dark scales (all via the script below, sRGB hex)

```css
/* Astra #9D7FFF = OKLCH L .683 C .183 h 291.6. Radix-natural gray: Mauve */
.world-astra {
  --w-1:#13111a; --w-2:#191624; --w-3:#26203e; --w-4:#302652; --w-5:#3b2e64; --w-6:#483a77;
  --w-7:#58498e; --w-8:#6f5eaf; --w-9:#9d7fff; --w-10:#a58dff; --w-11:#beb1ff; --w-12:#e8e4fe;
  --n-1:#111114; --n-2:#19181c; --n-3:#222126; --n-4:#2a292f; --n-5:#313036; --n-6:#3a393f;
  --n-7:#48474e; --n-8:#605f68; --n-9:#6e6d76; --n-10:#7b7a83; --n-11:#b4b3bb; --n-12:#eeeef1;
}
/* Higher-Self #6FE2FF = OKLCH L .856 C .111 h 216.6. Radix-natural gray: Slate */
.world-higher {
  --w-1:#0d1416; --w-2:#101b1e; --w-3:#102930; --w-4:#0c353e; --w-5:#0c404c; --w-6:#154e5c;
  --w-7:#21606f; --w-8:#30788a; --w-9:#6fe2ff; --w-10:#96e8fe; --w-11:#86e3fb; --w-12:#d0eef6;
  --n-1:#0d1213; --n-2:#151a1b; --n-3:#1d2325; --n-4:#252b2d; --n-5:#2c3234; --n-6:#343c3e;
  --n-7:#414a4c; --n-8:#586265; --n-9:#657073; --n-10:#727d81; --n-11:#acb6b9; --n-12:#ebeff0;
}
/* Brotherhood #E8B84B = OKLCH L .806 C .136 h 84.7. Radix-natural gray: Sand */
.world-brother {
  --w-1:#15120c; --w-2:#1d180e; --w-3:#2e240c; --w-4:#3c2c06; --w-5:#493604; --w-6:#59430b;
  --w-7:#6c5217; --w-8:#866825; --w-9:#e8b84b; --w-10:#f2c256; --w-11:#e5bd66; --w-12:#f5e6ca;
  --n-1:#13110d; --n-2:#1b1915; --n-3:#24221d; --n-4:#2c2a25; --n-5:#33312b; --n-6:#3d3a34;
  --n-7:#4b4841; --n-8:#646057; --n-9:#726e65; --n-10:#7f7b72; --n-11:#b8b4ac; --n-12:#efeeeb;
}
:root { --on-accent: #0B0B12; --w-accent: var(--w-9); } /* all three step 9s are light: dark text */
```

Use as `.btn{background:var(--w-3);border:1px solid var(--w-7);color:var(--w-11)} .btn:hover{background:var(--w-4);border-color:var(--w-8)} .btn:active{background:var(--w-5)} .solid{background:var(--w-9);color:var(--on-accent)} .solid:hover{background:var(--w-10)}`, page background `var(--n-1)`, card `var(--n-2)`. Reduced motion: any transition on these is `@media (prefers-reduced-motion: reduce){*{transition:none}}`; the scale itself has no motion.

### Measured WCAG 2.x contrast (script output, 2026-10-18)

| World | step 11 on n-1 / n-2 | step 12 on n-1 / n-2 | step 11 on own s1 / s2 | step 12 on own s1 / s2 | step 9 on n-1 | #0B0B12 on step 9 / 10 | white on step 9 |
|---|---|---|---|---|---|---|---|
| Astra | 9.80 / 9.19 | 15.22 / 14.27 | 9.73 / 9.24 | 15.11 / 14.35 | 6.21 | **6.46** / 7.33 | 3.04 |
| Higher-Self | 12.93 / 12.04 | 15.49 / 14.42 | 12.75 / 12.02 | 15.28 / 14.40 | 12.58 | **13.07** / 14.26 | 1.50 |
| Brotherhood | 10.60 / 9.86 | 15.31 / 14.25 | 10.50 / 9.92 | 15.18 / 14.34 | 10.23 | **10.64** / 11.79 | 1.84 |

Every step 11 and 12 pairing clears 7:1 (AAA); the weakest text pairing is Astra step 11 on n-2 at 9.19. Dark text on step 9 clears AA for all three; Astra is the tightest at 6.46 (fine for body text, below AAA 7). **White on step 9 fails 4.5 in every world, so the "most step 9s take white text" Radix default must be inverted for these accents.** Borders: step 7 is 2.5-2.7:1 and step 8 is 3.5-3.8:1 against n-1, so only step 8 meets the 3:1 non-text bar for an input border or focus ring; use step 8 (or 9) for focus, not 7. These are WCAG 2.x ratios; APCA (which Radix cites) was not run.

Caveat: step 11 sits at or below step 9 lightness for cyan/gold (11 < 10 in lightness order), the same bright-scale behavior Radix shows for amber. If you need step 11 strictly distinguishable from 9 as text on a step-9 fill, it is not (and shouldn't be used there).

### The generator script (Node, ESM, no dependencies)

```js
// radix-scale.mjs: 12-step DARK scale from one accent hex. Clean-room, NOT Radix's algorithm.
const toLin = (c) => { c /= 255; return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4; };
const fromLin = (c) => 255 * (c <= 0.0031308 ? 12.92 * c : 1.055 * c ** (1 / 2.4) - 0.055);
function hexToOklch(hex) {
  const [r, g, b] = [1, 3, 5].map((i) => toLin(parseInt(hex.slice(i, i + 2), 16)));
  const l = Math.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b);
  const m = Math.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b);
  const s = Math.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b);
  const L = 0.2104542553 * l + 0.793617785 * m - 0.0040720468 * s;
  const A = 1.9779984951 * l - 2.428592205 * m + 0.4505937099 * s;
  const B = 0.0259040371 * l + 0.7827717662 * m - 0.808675766 * s;
  return { L, C: Math.hypot(A, B), h: ((Math.atan2(B, A) * 180) / Math.PI + 360) % 360 };
}
function oklchToLinear({ L, C, h }) {
  const a = C * Math.cos((h * Math.PI) / 180), b = C * Math.sin((h * Math.PI) / 180);
  const l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3;
  const m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3;
  const s = (L - 0.0894841775 * a - 1.291485548 * b) ** 3;
  return [4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
    -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
    -0.0041960863 * l - 0.7034186147 * m + 1.707614701 * s];
}
const inGamut = (rgb) => rgb.every((v) => v >= -0.0005 && v <= 1.0005);
function oklchToHex(c) { // gamut-map: lower chroma until it fits sRGB
  let { L, C, h } = c;
  while (C > 0 && !inGamut(oklchToLinear({ L, C, h }))) C -= 0.002;
  const rgb = oklchToLinear({ L, C: Math.max(C, 0), h }).map((v) => Math.round(Math.min(255, Math.max(0, fromLin(Math.min(1, Math.max(0, v)))))));
  return "#" + rgb.map((v) => v.toString(16).padStart(2, "0")).join("");
}
const lum = (hex) => { const [r, g, b] = [1, 3, 5].map((i) => toLin(parseInt(hex.slice(i, i + 2), 16))); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
export const contrast = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
const L_LOW = [0.185, 0.212, 0.265, 0.305, 0.345, 0.395, 0.455, 0.535]; // steps 1-8
const C_LOW = [0.10, 0.15, 0.30, 0.42, 0.50, 0.55, 0.60, 0.68];          // share of accent chroma
export function scale(accentHex) {
  const a = hexToOklch(accentHex), s = [];
  for (let i = 0; i < 8; i++) s.push({ L: L_LOW[i], C: a.C * C_LOW[i], h: a.h });
  s.push({ L: a.L, C: a.C, h: a.h });                                                  // 9 = accent
  s.push({ L: Math.min(a.L + 0.03, 0.93), C: a.C, h: a.h });                           // 10
  s.push({ L: Math.max(0.80, Math.min(a.L + 0.01, 0.90)), C: a.C * 0.85, h: a.h });    // 11
  s.push({ L: 0.93, C: Math.max(0.03, a.C * 0.30), h: a.h });                          // 12
  const hex = s.map(oklchToHex); hex[8] = accentHex.toLowerCase();
  return hex;
}
export function gray(accentHex) { // tinted neutral at the accent hue
  const a = hexToOklch(accentHex);
  const L = [0.178, 0.213, 0.252, 0.285, 0.313, 0.348, 0.402, 0.489, 0.538, 0.583, 0.770, 0.949];
  const C = [0.008, 0.008, 0.009, 0.010, 0.010, 0.011, 0.012, 0.014, 0.014, 0.014, 0.012, 0.004];
  return L.map((l, i) => oklchToHex({ L: l, C: C[i], h: a.h }));
}
// usage: node radix-scale.mjs -> prints scale("#9D7FFF"), gray(...), contrast(scale[10], gray[0]) ...
```

To change a world accent, re-run with the new hex and re-check the contrast table; never hand-edit a single step. An accent that is **mid-lightness** (L ≈ 0.55-0.65, like Radix violet/indigo) needs the white-text branch and a lower L9, which this script does not handle.

## Gotchas

- **Don't expect hex equality with Radix.** The script's steps are not Radix's. Real Radix hexes come only from the package files.
- **Bright scales invert the rule.** Amber/yellow/sky/lime/mint step 9 are light with dark text. All three world accents behave this way; do not put white on step 9.
- **Step 10 vs 11 ordering is hue-dependent** on bright scales; don't assume 10 < 11 in lightness.
- **Alpha steps 11 and 12 are opaque** by design; `a1…a10` are the transparent ones.
- **Alpha contrast is not fixed.** Re-measure over the real backdrop (image, gradient).
- **Dark mode is a class** (`.dark`/`.dark-theme`), not `prefers-color-scheme`. For Alt. Ego (always dark) put the dark vars on `:root` yourself.
- **P3 override needs the guard** (`@supports` + `@media (color-gamut: p3)`); also color(display-p3) in `color-mix`/alpha is separate territory (UNVERIFIED on iOS 15).
- **Don't customize shipped scales**; docs say it breaks accessibility and balance. Add custom scales next to them.
- **Radix Colors ≠ Radix Primitives/Themes.** Colors is independent MIT CSS; it does not conflict with using Base UI (see `radix.md`, `base-ui.md`).
- **The generator page says "upgrade to the new version"**; treat its output as a one-time paste, not a pinned dependency.

## Use / don't use (per surface)

| Surface | Verdict |
|---|---|
| **Alt. Ego production** | **Replicate, don't import.** Use the 12-role contract with the three computed world scales above through `--w-accent: var(--w-9)`. Text on accent fill is `--on-accent: #0B0B12`. ships as-is on iOS 15.0 (plain hex + custom properties). Wide-gamut upgrade is optional behind the P3 guard. Run the dark-first rule: scales live on `:root`, no `.dark` class. |
| **Next.js production** | Adopt `@radix-ui/colors` freely (MIT, 0 runtime deps), or rely on shadcn's OKLCH tokens (`shadcn.md`). Pick it when you want light+dark+alpha off the shelf and role-numbered states; skip it if shadcn's token set is already in place. |
| **Prototypes** | Adopt: `@import` two scales (accent + paired gray), build a button in 3 lines. |
| **Internal one-file tools** | Copy the hex block for one gray + one accent into the file. No CDN. |
| **Marketing (Auctus)** | Borrow the gray-pairing rule (a tinted gray beats `#111`) and step-9 contrast discipline; the brand hue stays Auctus's own. |
| **Compare to** | Geist (10 steps, no published values), M3 (generated by HCT tone, state layers), Linear (3-input LCH generator, `linear.md`). Radix is the only one of the four that publishes the full numeric values **and** a role per step; use it as the reference for how to document your own scale. |

## Sources

- https://registry.npmjs.org/@radix-ui/colors/latest (3.0.0, MIT, deps, maintainers)
- https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale (12 step roles, APCA Lc 60/90, bright scales)
- https://www.radix-ui.com/colors/docs/palette-composition/scales (31 scales, alpha, dark variants)
- https://www.radix-ui.com/colors/docs/palette-composition/composing-a-palette (gray pairing, customization warning)
- https://www.radix-ui.com/colors/docs/overview/installation (npm + CDN imports)
- https://www.radix-ui.com/colors/docs/overview/usage (CSS vars, `.dark` class, class selectors)
- https://www.radix-ui.com/colors/docs/overview/custom-palettes (generator inputs/outputs; algorithm not documented)
- https://www.radix-ui.com/colors/custom (generator UI)
- https://cdn.jsdelivr.net/npm/@radix-ui/colors@3.0.0/{violet-dark,violet-dark-alpha,cyan-dark,amber-dark,sky-dark,yellow-dark,gray-dark,mauve-dark,slate-dark}.css (hex values, P3 block shape)
- https://data.jsdelivr.com/v1/package/npm/@radix-ui/colors@3.0.0/flat (file names)
- Local: `references/geist.md`, `references/material-3.md`, `references/linear.md` (comparison rows)
- Not fetched / 404: https://www.radix-ui.com/colors/docs/overview/p3 (404)
