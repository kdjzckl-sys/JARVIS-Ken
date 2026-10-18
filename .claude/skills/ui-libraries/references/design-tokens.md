# Design tokens — the DTCG format and the Style Dictionary pipeline: one JSON source, many outputs

> Verified 2026-10-18 · spec: DTCG **2025.10 "first stable version"** (published 2025-10-28; not labelled 1.0; format + resolver modules) · `style-dictionary` **5.7.0** (npm latest, Node >=22) · license **Apache-2.0** (SD, registry) · spec text: Final Community Group Report, **not a W3C Standard / not on the W3C Standards Track** · Tokens Studio / Figma Variables: docs only, no export tested. The pipeline in "Replicate" was run on Node 24.13.1; the Style Dictionary config was **not run** this session (UNVERIFIED).

## What it is

A design token is a named value (color, dimension, duration, ...) stored in a tool-neutral file and compiled to each platform's native form. Three parts:

1. **A format**: the W3C Design Tokens Community Group (DTCG) JSON. `$value`, `$type`, aliases `{a.b}`.
2. **A compiler**: Style Dictionary (SD) reads the JSON, applies transforms (`#9D7FFF` → `UIColor`, `48px` → `48dp`), writes files (CSS, Swift, Android XML, Tailwind).
3. **An architecture**: tiers (primitive → semantic → component) so a rebrand or a world swap changes one layer. Every system already studied here does this (table below).

For Kenneth the payoff is one file feeding Alt. Ego's plain CSS, the Next.js apps' Tailwind v4, and the Capacitor native shell, so `#9D7FFF` is typed once.

### Spec status (fetched)

- designtokens.org banner: "First stable version **2025.10** now available." Living draft stays at `designtokens.org/TR/drafts`. The version is a date string, not 1.0. Status wording from the resolver page: Final Community Group Report; "is not a W3C Standard nor is it on the W3C Standards Track"; it also calls itself "stable".
- **Format module** (2025.10): a token is any object with `$value`. Optional `$type`, `$description` (plain string), `$extensions` (reverse-domain keys), `$deprecated` (`true`/`false`/string). Names must not start with `$` or contain `{`, `}`, `.`. Files are JSON, media type `application/design-tokens+json` (`application/json` also allowed), extensions `.tokens` / `.tokens.json`.
- **Groups**: object without `$value`; may carry `$description`, `$type`, `$extends`, `$deprecated`, `$extensions`. `$root` is a reserved token name for a group's base token (`color.accent.$root`). `$extends` deep-merges another group, local keys win, cycles invalid.
- **Type resolution**, in order: token's own `$type` → referenced token's type if it is an alias → nearest parent group's `$type`. None = invalid; tools must not infer type from the value.
- **Aliases**: curly `"{colors.blue}"` (whole tokens only) and JSON Pointer `{"$ref": "#/colors/blue/$value/components/0"}` (any location, tools must support it). Chains are followed; cycles are errors.
- **Value shapes (2025.10)**: color is an **object** `{"colorSpace": "srgb", "components": [r,g,b], "alpha"?, "hex"?}`, not a hex string (the spec defers to a separate Color module; only srgb shown in what I read). Dimension `{"value": 16, "unit": "px"|"rem"}` (`unit` required even at 0). Duration `{"value": 150, "unit": "ms"|"s"}`. `fontFamily`, `fontWeight` (1-1000 or names), `cubicBezier` (4 numbers), `number`.
- **Composites**: `shadow` (object or array; `color`, `offsetX`, `offsetY`, `blur`, `spread` in the examples), `border` (`color`, `width`, `style`), `transition` (`duration`, `delay`, `timingFunction`), `strokeStyle` (keyword or `{dashArray, lineCap}`). `gradient` and `typography` sections: **UNVERIFIED** (the fetch truncated before them; the last 14k chars of the format page were not read).
- **Resolver module (2025.10)**: the answer to modes/themes. A resolver file has `version: "2025.10"` (required), `sets` (named token sources, inline or `$ref`), `modifiers` (each a `contexts` map, e.g. `light`/`dark`, to arrays of sources, with optional `default`), `resolutionOrder` (required, later overrides earlier), optional `$schema`. Input `{ "theme": "dark" }` picks one context per modifier. The spec's own examples sometimes write `context` where normative text says `contexts` (fetched note).
- Not in the format itself: modes. A plain DTCG file has no light/dark switch. That lives in the resolver module, or in the tool (Tokens Studio sets, Figma modes).

## Setup (Style Dictionary 5, one JSON → CSS vars + Tailwind `@theme`)

`style-dictionary` 5.7.0: ESM only (`"type": "module"`), `engines.node >=22.0.0`, exports `.`, `./fs`, `./enums`, `./types`, `./utils` (registry). Install only in the build repo, never in Alt. Ego's `www/`.

```bash
npm i -D style-dictionary@5.7.0
```

`build-tokens.mjs`. API names `registerFormat`, `registerTransform`, `buildAllPlatforms` are from SD's long-standing API; **the config below was not executed** (UNVERIFIED), and how SD 5 exposes `$type` to a transform filter (`token.$type` vs `token.type`) was not checked. Run it once and fix the filter if the color transform does not fire:

```js
import StyleDictionary from 'style-dictionary';

// DTCG 2025.10 colors are objects; give SD a plain hex string.
StyleDictionary.registerTransform({
  name: 'altego/color-hex',
  type: 'value',
  filter: (t) => (t.$type ?? t.type) === 'color' && typeof t.$value === 'object',
  transform: (t) => t.$value.hex,
});

// Tailwind v4: bridge sys tokens into utilities without duplicating values.
StyleDictionary.registerFormat({
  name: 'tailwind/theme-inline',
  format: ({ dictionary }) =>
    '@theme inline {\n' +
    dictionary.allTokens
      .filter((t) => t.path[0] === 'sys' && (t.$type ?? t.type) === 'color')
      .map((t) => `  --color-${t.path.slice(2).join('-')}: var(--${t.path.join('-')});`)
      .join('\n') + '\n}\n',
});

const sd = new StyleDictionary({
  source: ['tokens/**/*.tokens.json'],
  platforms: {
    css: {                                   // Alt. Ego + any plain-CSS page
      transformGroup: 'css',                 // predefined; see transform table below
      transforms: ['altego/color-hex'],
      buildPath: 'dist/css/',
      files: [{ destination: 'tokens.css', format: 'css/variables',
                options: { outputReferences: true } }],   // keeps var(--ref-...) chains
    },
    tailwind: {                              // Next.js apps: import after tokens.css
      transformGroup: 'css',
      transforms: ['altego/color-hex'],
      buildPath: 'dist/tailwind/',
      files: [{ destination: 'theme.css', format: 'tailwind/theme-inline' }],
    },
    swift: {                                 // optional native
      transformGroup: 'ios-swift', transforms: ['altego/color-hex'],
      buildPath: 'dist/ios/',
      files: [{ destination: 'Tokens.swift', format: 'ios-swift/class.swift', options: { className: 'AltEgoTokens' } }],
    },
    android: {
      transformGroup: 'android', transforms: ['altego/color-hex'],
      buildPath: 'dist/android/',
      files: [{ destination: 'tokens.xml', format: 'android/resources' }],
    },
  },
});
await sd.buildAllPlatforms();
```

### Fetched SD facts

| Item | Value (styledictionary.com, 2026-10-18) |
|---|---|
| DTCG | "first-class support" since v4; **latest format 2025.10 "not yet fully supported ... work in progress in v5"** |
| Transform groups | `css`/`scss`: attribute/cti, name/kebab, time/seconds, html/icon, size/rem, color/css, asset/url, fontFamily/css, cubicBezier/css, strokeStyle/css/shorthand, border/css/shorthand, typography/css/shorthand, transition/css/shorthand, shadow/css/shorthand · `web`: size/px, color/css · `android`: name/snake, color/hex8android, size/remToSp, size/remToDp · `compose`: name/camel, color/composeColor · `ios-swift`: name/camel, color/UIColorSwift, size/swift/remToCGFloat · also `ios`, `flutter`, `react-native`, `js`, `less`, `html`, `assets` |
| Formats | `css/variables` (options `selector`, `outputReferences`, `outputReferenceFallbacks`, `sort`, `formatting`) · `ios-swift/class.swift`, `/enum.swift`, `/any.swift` · `android/resources` (docs recommend it plus a custom filter over `android/colors`, `/dimens`, ...) · `compose/object` |
| `outputReferences` | boolean or function, default `false`; keeps `var(--ref-...)` in output instead of flattening |
| Not covered by what I read | `usesDtcg` option, color-object handling, preprocessors: UNVERIFIED. Test with the 2025.10 object colors before trusting `color/css` on them |

Because SD says 2025.10 is partial, the safe path is: keep `hex` inside every color object (spec lists `hex` as optional), and register your own transform as above.

### Figma side (high level)

- **Tokens Studio** (Figma plugin; docs fetched): two JSON dialects, "legacy" (default) and **W3C DTCG** (`$value`, `$type`, `$description`; names then cannot contain `{`, `}`, `$`). Switchable any time in Settings; the plugin converts files automatically, and on a remote provider it opens a branch with the converted files. For SD, the `sd-transforms` package converts Tokens Studio-specific types to DTCG types (package name from the docs text; its version/license **not fetched**, and the registry URL I tried rejected GET: UNVERIFIED). How sets/themes are stored in the JSON: **UNVERIFIED** (not on the fetched page). Whether it emits 2025.10 object colors or hex strings: UNVERIFIED.
- **Figma Variables** (help page fetched): types include number, color, string (boolean not confirmed on the page); a **collection** holds variables and **modes** (up to 5,000 variables per collection; multiple modes need a paid/education plan); alias = a variable pointing at another of the **same type**; Dev Mode shows code syntax for CSS/SwiftUI/Compose. The page does **not** mention a native JSON/DTCG export: UNVERIFIED whether one exists. Mapping idea (not tested): collection ≈ tier, mode ≈ resolver `modifier` context, alias ≈ `{curly}` alias.
- Kenneth is a solo founder with no Figma-first workflow documented in the repo; treat Tokens Studio and Figma as optional input, the JSON file in git as the source of truth.

## Token system (a worked DTCG file for the three worlds)

Tiers: **ref** (raw values, named by what they are) → **sys** (meaning, named by role) → **comp** (one component's slots). Worlds are a fourth, tiny group `world.*` that holds only `w-accent`. Colors use the 2025.10 object form with `hex`. `ink.900` and `ink.50` are **illustrative neutrals, not ratified**; the three accents and `ink.950` (`#0B0B12`, the text-on-accent color from CONTRACT.md) are ratified.

`$extensions` carries a vendor key `com.altego.css` with the CSS selector for a group (spec: reverse-domain keys; tools that don't know the key must ignore it).

```json
{
  "ref": {
    "color": {
      "$type": "color",
      "violet": { "400": { "$value": { "colorSpace": "srgb", "components": [0.6157, 0.498, 1], "hex": "#9D7FFF" }, "$description": "Astra. Ratified." } },
      "cyan":   { "400": { "$value": { "colorSpace": "srgb", "components": [0.4353, 0.8863, 1], "hex": "#6FE2FF" }, "$description": "Higher-Self. Ratified." } },
      "gold":   { "400": { "$value": { "colorSpace": "srgb", "components": [0.9098, 0.7216, 0.2941], "hex": "#E8B84B" }, "$description": "Brotherhood. Ratified." } },
      "ink": {
        "950": { "$value": { "colorSpace": "srgb", "components": [0.0431, 0.0431, 0.0706], "hex": "#0B0B12" } },
        "900": { "$value": { "colorSpace": "srgb", "components": [0.0824, 0.0824, 0.1216], "hex": "#15151F" }, "$description": "Illustrative, not ratified." },
        "50":  { "$value": { "colorSpace": "srgb", "components": [0.949, 0.949, 0.9725], "hex": "#F2F2F8" }, "$description": "Illustrative, not ratified." }
      }
    },
    "size": { "$type": "dimension", "48": { "$value": { "value": 48, "unit": "px" } }, "16": { "$value": { "value": 16, "unit": "px" } } },
    "motion": {
      "fast": { "$type": "duration", "$value": { "value": 150, "unit": "ms" } },
      "standard": { "$type": "cubicBezier", "$value": [0.2, 0, 0.38, 0.9] }
    }
  },
  "world": {
    "$type": "color",
    "astra": {
      "$extensions": { "com.altego.css": { "selector": ":root, [data-world=\"astra\"]" } },
      "w-accent": { "$value": "{ref.color.violet.400}" }
    },
    "higher-self": {
      "$extensions": { "com.altego.css": { "selector": "[data-world=\"higher-self\"]" } },
      "w-accent": { "$value": "{ref.color.cyan.400}" }
    },
    "brotherhood": {
      "$extensions": { "com.altego.css": { "selector": "[data-world=\"brotherhood\"]" } },
      "w-accent": { "$value": "{ref.color.gold.400}" }
    }
  },
  "sys": {
    "color": {
      "$type": "color",
      "accent": { "$value": "{world.astra.w-accent}", "$description": "Alias to --w-accent; the world selector re-points it." },
      "on-accent": { "$value": "{ref.color.ink.950}" },
      "bg": { "$value": "{ref.color.ink.950}" },
      "surface": { "$value": "{ref.color.ink.900}" },
      "text": { "$value": "{ref.color.ink.50}" }
    },
    "size": { "touch-target": { "$type": "dimension", "$value": "{ref.size.48}" } },
    "motion": {
      "duration-fast": { "$type": "duration", "$value": "{ref.motion.fast}" },
      "ease-standard": { "$type": "cubicBezier", "$value": "{ref.motion.standard}" }
    }
  },
  "comp": {
    "button": {
      "bg": { "$type": "color", "$value": "{sys.color.accent}" },
      "fg": { "$type": "color", "$value": "{sys.color.on-accent}" },
      "height": { "$type": "dimension", "$value": "{sys.size.touch-target}" }
    }
  }
}
```

The `standard` easing `[0.2, 0, 0.38, 0.9]` is Carbon's productive curve from `carbon.md`, used as a placeholder, not a ratified Alt. Ego curve.

### Generated CSS (real output of the "Replicate" script below, Node 24.13.1)

```css
:root {
  --ref-color-violet-400: #9D7FFF;
  --ref-color-cyan-400: #6FE2FF;
  --ref-color-gold-400: #E8B84B;
  --ref-color-ink-50: #F2F2F8;
  --ref-color-ink-900: #15151F;
  --ref-color-ink-950: #0B0B12;
  --ref-size-16: 16px;
  --ref-size-48: 48px;
  --ref-motion-fast: 150ms;
  --ref-motion-standard: cubic-bezier(0.2, 0, 0.38, 0.9);
  --sys-color-accent: var(--w-accent);
  --sys-color-on-accent: var(--ref-color-ink-950);
  --sys-color-bg: var(--ref-color-ink-950);
  --sys-color-surface: var(--ref-color-ink-900);
  --sys-color-text: var(--ref-color-ink-50);
  --sys-size-touch-target: var(--ref-size-48);
  --sys-motion-duration-fast: var(--ref-motion-fast);
  --sys-motion-ease-standard: var(--ref-motion-standard);
  --comp-button-bg: var(--sys-color-accent);
  --comp-button-fg: var(--sys-color-on-accent);
  --comp-button-height: var(--sys-size-touch-target);
}
:root, [data-world="astra"] {
  --w-accent: var(--ref-color-violet-400);
}
[data-world="higher-self"] {
  --w-accent: var(--ref-color-cyan-400);
}
[data-world="brotherhood"] {
  --w-accent: var(--ref-color-gold-400);
}
```

The Tailwind v4 bridge (what the SD format above emits; same `@theme inline` pattern `shadcn.md` documents for `bg-primary`):

```css
@import "tailwindcss";
@theme inline {
  --color-accent: var(--sys-color-accent);
  --color-on-accent: var(--sys-color-on-accent);
  --color-bg: var(--sys-color-bg);
  --color-surface: var(--sys-color-surface);
  --color-text: var(--sys-color-text);
}
/* usage: <button class="bg-accent text-on-accent h-[var(--comp-button-height)]"> */
```

Tailwind's `@theme inline` semantics were not re-fetched this session; they come from `shadcn.md` (UNVERIFIED here beyond that).

### Naming rules (recommended)

1. **Tier prefix is the first path segment**: `ref-`, `sys-`, `comp-`. A grep for `--ref-` in component CSS must return nothing (M3's rule: "comp → sys → ref, never skip a tier", `material-3.md`).
2. **ref = what it is** (`violet-400`, `ink-950`, `size-48`). Never a role in a ref name (`primary-blue` is a bug).
3. **sys = what it is for** (`accent`, `on-accent`, `surface`, `touch-target`). The `on-` prefix pairs a foreground with its fill (M3 `on-primary`; shadcn `-foreground`).
4. **comp = component + slot** (`button-bg`). Create a comp token only when a component has a value that differs from the sys default; otherwise it is dead weight.
5. **Worlds are not a tier.** Only `--w-accent` exists per world. Do not mint `--astra-surface`; if a world needs a second variable, add it to every world group or it is not a world token.
6. Keep `--w-accent` verbatim: the ratified variable name (`areas/learning/altego-ui/principles.md` per CONTRACT.md).
7. Hyphens, lowercase, digits ok; no dots (the spec forbids `.` in names). Numeric steps (100-1000) follow Geist/Carbon.

## Signature patterns (how the studied systems tier and name tokens)

| System | Tier 1 (raw) | Tier 2 (semantic) | Tier 3 (component) | CSS name shape | Source file |
|---|---|---|---|---|---|
| Material 3 | `md.ref.palette.primary40`, `md.ref.typeface.brand` | `md.sys.color.primary`, `.on-surface`, `md.sys.state.hover.state-layer-opacity` | `md.comp.filled-button.container.color` → sys | `--md-sys-color-primary`, `--md-filled-button-container-color` | `material-3.md` (comp CSS names UNVERIFIED there) |
| Carbon | color scales (g10/g90/g100 theme source) | 235 theme tokens: `background`, `layer-01..03`, `text-primary`, `interactive`; **contextual** `$layer` resolves by nesting | separate `_button-tokens.scss`: `button-primary #0f62fe` | prefix `cds`: `--cds-layer-01` | `carbon.md` |
| Fluent 2 | **global**: `brandWeb[10..160]`, `fontSizeBase100`, `spacingHorizontalXXS` | **alias**: `colorNeutralBackground1`, `colorBrandBackground`, `shadow16` | none as a separate tier; components read alias tokens | token name verbatim: `--colorNeutralBackground1` | `fluent-2.md` |
| Geist | `--ds-<hue>-100…1000` (step = role: 100-300 bg, 400-600 border, 700-800 solid, 900-1000 text) | `--ds-background-100/200` | not published | `--ds-gray-100` | `geist.md` (non-gray scale pattern inferred there) |
| shadcn | oklch values in `:root`/`.dark` | `--background`, `--primary` + `-foreground` pairs, bridged by `@theme inline` | none; components use utilities | `--primary`, Tailwind `bg-primary` | `shadcn.md` |
| Linear (studied) | base, accent, contrast inputs (3) | theme generated in LCH (replaced 98 vars per theme) | n/a | n/a | `linear.md` |
| Open Props | numbered raw scales | none (raw only), tokens on `:where(html)` for 0 specificity | none | `--ease-spring-3`, `--shadow-color` | `open-props.md` |
| **Alt. Ego (proposed)** | `--ref-color-violet-400` | `--sys-color-accent`, `--w-accent` | `--comp-button-bg` | `--tier-category-name-step` | this file |

What the table says: M3 and Carbon enforce three tiers; Fluent has two (global + alias) and lets components read alias directly; shadcn and Open Props collapse to one. For a solo founder with three worlds, two real tiers (ref + sys) plus a thin comp layer only where a component diverges is the working point. Carbon's contextual `$layer` shows the one thing a flat file cannot do: tokens whose meaning depends on nesting. Skip it unless Alt. Ego grows stacked cards.

### How a world accent flows

```
ref.color.violet.400 (#9D7FFF)  ─┐
ref.color.cyan.400   (#6FE2FF)  ─┼─▶ world.<name>.w-accent ──▶ --w-accent (re-pointed by [data-world])
ref.color.gold.400   (#E8B84B)  ─┘                              │
                                                                ▼
                       sys.color.accent  ──▶  comp.button.bg  ──▶ .btn { background: var(--comp-button-bg) }
                       sys.color.on-accent = ink.950 (#0B0B12) ─▶ text ON the accent (dark; all three accents are light)
```

Contrast of `#0B0B12` text on the three accents (WCAG 2, measured by JARVIS 2026-10-18 and independently reproduced in `radix-colors.md`): violet `#9D7FFF` 6.46:1, cyan `#6FE2FF` 13.07:1, gold `#E8B84B` 10.64:1, all AA. White on violet is 3.04:1, so text on an accent fill is always dark.

## Replicate without the dependency

Zero dependencies, ~35 lines, tested on the JSON above (Node 24.13.1). Handles groups, `$type` inheritance, curly aliases (emitted as `var()` so the tier chain survives into CSS), `$extensions` selectors per group, the 2025.10 object colors (uses `hex`, else computes from srgb components), dimension, duration, cubicBezier. Throws on an unresolved alias or an unsupported composite (shadow, typography, border, transition): extend `fmt` for those.

```js
// node tokens-to-css.mjs tokens.json > tokens.css   (no dependencies)
import { readFileSync } from 'node:fs';
const tree = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const toks = new Map();                       // "a.b.c" -> { path, base, sel, type, value }
const hx = (n) => Math.round(n * 255).toString(16).padStart(2, '0');
function walk(node, path, type, sel, base) {
  if ('$value' in node) {
    toks.set(path.join('.'), { path, base, sel, type: node.$type ?? type, value: node.$value });
    return;
  }
  type = node.$type ?? type;
  const ext = node.$extensions?.['com.altego.css'];
  if (ext?.selector) { sel = ext.selector; base = path.length; }
  for (const [k, v] of Object.entries(node)) if (!k.startsWith('$')) walk(v, [...path, k], type, sel, base);
}
walk(tree, [], undefined, ':root', 0);
const name = (t) => '--' + t.path.slice(t.base).join('-');
function fmt(t) {
  const v = t.value;
  if (typeof v === 'string' && /^\{.+\}$/.test(v)) {
    const target = toks.get(v.slice(1, -1));
    if (!target) throw new Error(`Unresolved alias ${v} in ${t.path.join('.')}`);
    return `var(${name(target)})`;
  }
  if (t.type === 'color') return v.hex ?? '#' + v.components.slice(0, 3).map(hx).join('');
  if (t.type === 'dimension' || t.type === 'duration') return `${v.value}${v.unit}`;
  if (t.type === 'cubicBezier') return `cubic-bezier(${v.join(', ')})`;
  if (typeof v === 'string' || typeof v === 'number') return String(v);
  throw new Error(`Unsupported ${t.type} in ${t.path.join('.')}`);   // shadow/typography: extend here
}
const blocks = new Map();
for (const t of toks.values()) (blocks.get(t.sel) ?? blocks.set(t.sel, []).get(t.sel)).push(`  ${name(t)}: ${fmt(t)};`);
for (const [sel, lines] of blocks) console.log(`${sel} {\n${lines.join('\n')}\n}`);
```

How the selector trick works: a group with `com.altego.css.selector` sets the selector for everything beneath it, and the variable name drops the path up to that group (`world.astra.w-accent` → `--w-accent`). Not handled: JSON Pointer `$ref`, `$extends`, `$root`, light/dark modes (the resolver module), `alpha`. Add a second `console.log` loop to emit the Tailwind `@theme inline` file (filter `path[0] === 'sys'`).

Where the output goes:

| Output | Consumer | Wire-up |
|---|---|---|
| `dist/css/tokens.css` | Alt. Ego (vanilla CSS, iOS 15 floor) | `<link>` before app CSS; set `data-world` on `<html>` |
| `dist/tailwind/theme.css` | Next.js apps (Auctus portal, PropSignal, WSO), prototypes | `@import` after `@import "tailwindcss"`; also import `tokens.css` so the `var()`s resolve |
| resolved hexes (SD `json/flat`-style, or the `ref` map) | Capacitor native shell | see below |

**Capacitor native colors** (UNVERIFIED: the Capacitor docs were not fetched). Native config cannot read CSS variables; it needs literal hex. Generate a small JSON/TS fragment from `ref.color.*` (or `sys.color.bg`) with the build script and import it where `capacitor.config.ts` is built. The settings I believe consume it are the SplashScreen plugin `backgroundColor`, the Android `colors.xml`/launch theme background, and the StatusBar plugin style/background (iOS status bar tint is a light/dark style, not an arbitrary color): confirm each key against the Capacitor docs before wiring. Per-world native chrome (splash tinted by the last-used world) is only possible for Android resources swapped at build time; at runtime the WebView CSS already handles in-app color. Keep the native splash on `ink.950` (`#0B0B12`), which is world-independent.

## Gotchas

1. **`var()` freezes at the declaring element.** `--sys-color-accent: var(--w-accent)` declared on `:root` is substituted *at `:root`*; a descendant with `data-world="higher-self"` re-points `--w-accent` but still inherits the already-resolved violet through `--sys-color-accent` / `--comp-button-bg`. Fix: set `data-world` on `<html>` (the generated CSS works as-is), or re-declare dependents inside each world selector, or have a component read `var(--w-accent)` directly. This is standard CSS custom-property computation (not fetched this session; test it in the harness before building a per-section world switch).
2. **Same specificity, later wins.** `:root` and `[data-world]` on `<html>` are both (0,1,0). World blocks must come after the default block, which the generator guarantees by emitting `world.*` groups in file order; do not reorder them.
3. **2025.10 colors are objects.** Tools written for the older draft expect `"#9D7FFF"` strings. SD 5 says 2025.10 is only partly supported, so keep `hex` in each color and register your own transform. Tokens Studio's DTCG output shape for color: UNVERIFIED.
4. **No modes in the base format.** "dark" is a resolver `modifier`, a Tokens Studio set, or a Figma mode. Alt. Ego is dark-only, so you do not need it; the Next apps with light mode do. The resolver module is "stable" in its own words, but toolchain support is unmeasured here (UNVERIFIED).
5. **Integer-like JSON keys reorder.** JS `Object.entries` sorts `"50"`, `"900"`, `"950"` ascending regardless of file order (visible in the output: `ink-50` before `ink-900`). Harmless for CSS vars; matters if you rely on order for a scale.
6. **Names cannot contain `.`, `{`, `}` or start with `$`** (spec). `w-accent` is fine; `w.accent` is not. Tokens Studio additionally forbids `$` in DTCG mode.
7. **Aliases must be whole tokens** with curly braces; reaching into a color's `components[0]` needs `$ref` JSON Pointer, which the 30-line script does not implement.
8. **Do not alias across types.** `{ref.size.48}` into a `color` slot generates garbage CSS silently; add a type check (`target.type === t.type`) if the file grows.
9. **`outputReferences` and Tailwind.** SD `outputReferences: true` keeps `var()` chains (good for the world switch). Setting it `false` flattens to hex and the world switch stops working for sys/comp tokens. Keep it on for CSS.
10. **Native needs resolved values.** A `var(--w-accent)` is meaningless in Swift or `colors.xml`. SD's `ios-swift` / `android` transform groups resolve to concrete values; the hand-rolled script does not.
11. **48px floor is a token, not a reminder.** `sys.size.touch-target` = 48px so comps alias it; the studied systems ship 32-36px controls (`fluent-2.md`, `origin-ui.md`).
12. **Spec is not a W3C Standard.** It is a Community Group report. Good enough to adopt as a file shape, but expect churn (the version is a date) and pin both the spec version string and `style-dictionary@5.7.0`.

## Use / don't use (per surface)

| Surface | Verdict |
|---|---|
| **Alt. Ego production** (no bundler, vanilla CSS, iOS 15.0 floor) | **Use the output, not the tool.** Commit `tokens.css` (generated elsewhere or by the 35-line script) into `www/`. CSS custom properties and `var()` are far older than the iOS 15 floor (exact iOS version not fetched; UNVERIFIED), and the output needs no JS at runtime. Do **not** add `style-dictionary` to the shipped app (it is a build-time Node >=22 tool). Keep `--w-accent` exactly; set `data-world` on `<html>` (Gotcha 1). |
| **Next.js production** (Tailwind v4, shadcn) | **Use.** Import `tokens.css` plus the `@theme inline` bridge; map shadcn's `--primary` / `--accent` to `var(--sys-color-accent)` instead of keeping two color sources. Run the SD build (or the script) in a `tokens` package or a pre-build step; pin `style-dictionary@5.7.0`. |
| **Capacitor shell** | **Use for 2-3 literal values only** (splash/background color). Generate them from the same JSON so they cannot drift; verify config keys against Capacitor docs first (UNVERIFIED above). |
| **Internal one-file tools** | **Don't.** Inline the 10 variables you use. A token pipeline for a single HTML file is process for its own sake (same logic as `pico.md`). |
| **Prototypes** | **Don't build a pipeline.** Hand-write `ref/sys` CSS vars in the stylesheet; promote to JSON only if the prototype ships. |
| **Marketing (Auctus site)** | **Optional.** Use the same `sys` tokens if the site shares brand color with the portal; otherwise skip. |
| **Figma / Tokens Studio** | **Don't adopt now.** No Figma-first workflow is recorded for Kenneth; JSON in git is the source. Revisit if a designer joins. If you do: use Tokens Studio's DTCG mode and verify the color shape it exports first. |

Decision rule: one source file pays off at **two or more output formats** (CSS + Tailwind already qualifies; add native only when a splash color drifts). Below that, hand-written CSS variables are the right size.

## Sources

Fetched 2026-10-18:

- https://www.designtokens.org/ (2025.10 first stable version banner; living draft at /TR/drafts)
- https://www.designtokens.org/tr/2025.10/format/ (format module; first 100,000 of 114,216 characters read)
- https://www.designtokens.org/tr/2025.10/resolver/ (resolver module, sets/modifiers/resolutionOrder, status)
- https://registry.npmjs.org/style-dictionary/latest (5.7.0, Apache-2.0, node >=22, exports)
- https://styledictionary.com/info/dtcg/ (DTCG support level, 2025.10 not yet fully supported)
- https://styledictionary.com/reference/hooks/transform-groups/predefined/ (transform groups)
- https://styledictionary.com/reference/hooks/formats/predefined/ (formats and options)
- https://docs.tokens.studio/manage-settings/token-format (legacy vs DTCG format)
- https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections (collections, modes, aliases)

Not fetchable: https://www.designtokens.org/tr/ returned 404 (use /tr/2025.10/ paths); `registry.npmjs.org/@tokens-studio/sd-transforms/latest` URL form I tried returned "GET is not allowed" (package version/license UNVERIFIED).

In-repo evidence cited: `material-3.md`, `carbon.md`, `fluent-2.md`, `geist.md`, `shadcn.md`, `linear.md`, `open-props.md`, `pico.md`, `origin-ui.md` (in `.claude/skills/ui-libraries/references/`); `CONTRACT.md` for the ratified accents.
