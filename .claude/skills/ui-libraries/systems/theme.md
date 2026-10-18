# System: Theme — the one token set every surface derives from

> Synthesis, 2026-10-18. Ties together `references/radix-colors.md` (12-step dark scales, measured), `references/design-tokens.md` (DTCG 2025.10, the resolves-where-declared trap, the 35-line converter), `references/platform-css.md` (FLOOR TABLE, theme engine, `:focus` pair), `references/tailwind-v4.md` (`@theme inline`), `references/shadcn.md` (semantic names), `references/stripe.md` (tiny token surface, derived on-colors, 5-level distance rule), `references/linear.md` (dark ladder, shadows, z-index ladder), `references/open-props.md` (`--shadow-color` trap), `systems/density-and-type.md`, `systems/motion.md`, `systems/accessibility.md`, `systems/ios-floor.md`, `areas/learning/altego-ui/principles.md` (ratified accents) and the `:root` blocks of 11 recipes. **No web fetch was needed.** Every contrast ratio below was measured by a script run this session (Node 24.13.1; output pasted in §8). Values are cited to a file or labeled **Choice** with the reason. Alt. Ego floor = iOS 15.0.

Layer: Systems. Answers: which colors, surfaces, borders, states, focus, spacing, radius, type, motion, elevation and z-index values exist, why those, and the exact code that delivers them to Alt. Ego (iOS 15.0), Next.js (Tailwind v4 + shadcn) and one-file tools from one DTCG source.

## 0. The five findings that change a default

1. **The theme is two inputs, not ninety-eight.** A shared neutral ladder (world-independent) plus one `--w-accent` per world. Everything else is either a fixed semantic value or a derivation of the accent (hover L+.03, active L−.05, an `rgb` triplet for alpha tints). Linear's "three inputs instead of 98 variables" (`linear.md`) and Stripe's 8-input Appearance surface (`stripe.md`) both land here.
2. **`--w-accent-rgb` makes the iOS 15.0 static block world-agnostic for tints.** `rgba(var(--w-accent-rgb), .16)` works at the floor (plain `var()` substitution into legacy `rgba()`, which Alt. Ego production already uses per `principles.md` 2026-08-30). So the static block needs only **four values per world** (accent, rgb, hover, active), not a precomputed soft/selection/glow per world as `platform-css.md`'s engine and `tailwind-v4.md`'s block do.
3. **Three shadcn defaults fail this theme's contrast bar and must be overridden, not inherited.** `ring-ring/50` puts the Astra ring at **2.42:1** (fails 1.4.11); shadcn's dark `--input` (15% white) is **1.50:1**; the destructive button's `text-white` on our danger fill is **2.37:1**. Measured below.
4. **Accent-colored text on the accent's own soft tint fails in Astra on surface-2 (4.34:1).** Selected rows keep `--text` (11.22+) and carry state with a 3px accent bar, never with accent text on the tint, and never with the tint alone (tint vs surface is 1.26–1.48:1).
5. **The recipes have drifted on the world vocabulary.** `data-world` values: `higher` in 11 recipes vs `higher-self` in 4; `brother` in 6 vs `brotherhood` in 9; set on `<html>` in most, on `<body>` in `navigation.html`. Canonical here: **`astra | higher-self | brotherhood` on `<html>`** (`design-tokens.md`, `form.html`). Production's own vocabulary is **UNVERIFIED** (Alt. Ego source is not in the JARVIS repo; grep it before adopting).

---

## 1. The token set

Three tiers (`design-tokens.md` naming rules): **ref** = what a value is (`--ref-color-ink-950`), **sys** = what it is for (`--bg`, `--text`, `--field-line`), **comp** = one component slot, created only where a component differs from the sys default. Worlds are not a tier: only `--w-*` tokens vary per world, and every world declares the same set (`design-tokens.md` rule 5). Components read **sys, comp or `--w-*`**, never `--ref-*` (grep `--ref-` in component CSS must return nothing).

**Naming against shadcn collisions (Choice).** Text tokens are `--text`, `--text-2`, `--text-muted`, `--text-disabled`, not the recipes' `--muted`: in shadcn `--muted` is a *background* and `--accent` is the neutral *hover* fill (`shadcn.md`). Using either name for our meaning breaks the Next.js bridge silently. Recipes keep `--muted` locally; when a recipe's tokens are lifted into this file, rename.

### 1.1 Neutral ladder (world-independent)

| sys token | ref | Value | Source / reason |
|---|---|---|---|
| `--bg` | `ink-950` | `#0B0B12` | page background in **every** recipe; also `--on-accent` (CONTRACT) |
| `--surface-1` | `ink-900` | `#14141F` | card, panel; `toggles.html`, `navigation.html`, `form.html`; `slider.md` track measured on it |
| `--surface-2` | `ink-850` | `#1C1C29` | nested card, hover on surface-1, input fill; `select.html` surface-2; `accessibility.md` measured on it |
| `--surface-3` | `ink-800` | `#25253A` | pressed on surface-2, hover on surface-2. **Choice**: next step of the same ladder (+1.13:1 over s2, wider than s1→s2's 1.09 so pressed reads); highest surface on which `--field-line` still clears 3:1 (3.24) |
| `--raised` | `ink-850` | `#1C1C29` | overlay panels: menu, popover, dialog, sheet, toast. **Choice**: = surface-2, so an overlay is lighter than any card it floats over (M3 tonal elevation, `sheet.md`) and every pair measured on s2 holds. Recipes drifted to `#16161F`/`#17161F`/`#171625` (they only ever float over `--bg` in a demo) |

Steps are lightness only (1.07 / 1.09 / 1.13 between neighbors, measured): **surfaces separate by lightness + hairline + shadow, never by a contrast claim**. Same shape as Linear's dark ladder (~2% L per level, `linear.md`) and `platform-css.md`'s .14/.18/.22/.26 OKLCH ladder.

**Why one neutral for all worlds (Choice).** `radix-colors.md` computes a hue-tinted gray per world (`--n-1 #111114` / `#0d1213` / `#13110d`). Not adopted: tinted neutrals triple the static fallback block (every surface becomes a world token), and `principles.md` (2026-08-25 revision) is explicit that hue separates nothing; the worlds are separated by materials, density and motion. The single ladder is faintly blue-violet (hue of `#0B0B12`), which every recipe already ships.

### 1.2 Text

| sys token | ref | Value | On bg / s1 / s2 / s3 (measured) | Use | Source |
|---|---|---|---|---|---|
| `--text` | `ink-50` | `#ECECF4` | 16.69 / 15.55 / 14.33 / 12.73 | body, titles, selected labels | `toggles.html`, `select.html`, `sheet.html`; `accessibility.md` |
| `--text-2` | `ink-200` | `#C4C4D4` | 11.39 / 10.61 / 9.77 / 8.68 | secondary copy, inactive tab labels | **Choice**: midpoint between text and muted so a 3-level hierarchy exists without dropping below AAA |
| `--text-muted` | `ink-300` | `#A3A3B8` | 7.93 / 7.38 / 6.80 / 6.04 | helper text, placeholders, metadata | `select.html`, `sheet.html`; `accessibility.md` (7.93 / 7.26 / 6.80) |
| `--text-disabled` | `ink-500` | `#6B6B80` | 3.77 / 3.51 / 3.24 / 2.88 | disabled labels only | **Choice**. Inactive controls are exempt from 1.4.3 (`accessibility.md` §4); kept ≥ 3:1 on bg–s2 as a courtesy, and below `--text-muted` so it reads inactive |

Body text (≥ 4.5:1 rule): `--text`, `--text-2` and `--text-muted` clear 4.5 on every surface, and on every soft tint (weakest: `--text-muted` on Higher-Self soft over s2, 4.61). `--text-disabled` is never body text.

### 1.3 Borders: three jobs, three tokens

| Token | Value | Measured vs bg / s1 / s2 / s3 | Job | Source |
|---|---|---|---|---|
| `--line` | `rgba(255,255,255,.10)` | 1.26 / 1.32 / 1.35 / 1.37 (composited) | **Decoration only**: card edges, dividers, overlay hairline | shadcn dark `--border` 10% white (`shadcn.md`); Linear translucent borders (`linear.md`). Fails 1.4.11 by design |
| `--field-line` | `#73738B` (`ink-450`) | **4.25 / 3.96 / 3.65 / 3.24** | Any boundary that identifies a control: input, select, checkbox box, slider track, outline button | CONTRACT ("`#73738B` gives 3.47–4.25:1 on the recipe surfaces"); `accessibility.md` proposed `#6B6B82` for the same job (3.10 on `#211F33`); the recipes converged on `#73738B` |
| `--field-line-hover` | `#8C8CA3` (`ink-400`) | 5.97 / 5.56 / 5.13 / 4.55 | Hovered control edge; toggle off-state outline | `toggles.html` `--outline` (~5.8 on bg) |
| `--ring` | `var(--w-accent)` | see §1.4 (≥ 4.92 everywhere) | Focus indicator, focused field border | §1.6 |

Rejected: Radix step 7 as a control border (2.5–2.7:1, `radix-colors.md`); `#2A2A38` (1.39 on bg); `rgba(255,255,255,.14)` (1.43). All three appear in recipes as control edges; that is the `accessibility.md` finding 2 defect.

### 1.4 World accents

Ratified (`principles.md` 2026-08-30; CONTRACT): **Astra `#9D7FFF`, Higher-Self `#6FE2FF`, Brotherhood `#E8B84B`**, applied through `--w-accent`. Derivations are computed in OKLCH and gamut-mapped by lowering chroma (the `radix-colors.md` converter). The hover values equal `radix-colors.md`'s computed step 10 exactly (`#a58dff`, `#96e8fe`, `#f2c256`), a cross-check that the two scripts agree.

| `--w-*` token | Astra | Higher-Self | Brotherhood | Rule |
|---|---|---|---|---|
| `--w-accent` (fill, ring, accent text) | `#9D7FFF` | `#6FE2FF` | `#E8B84B` | ratified; OKLCH L .683 / .856 / .806 |
| `--w-accent-rgb` | `157, 127, 255` | `111, 226, 255` | `232, 184, 75` | alpha tints at the floor; production name per `principles.md` |
| `--w-accent-hover` | `#A58DFF` | `#96E8FE` | `#F2C256` | **Choice**: OKLCH L+.03, same C and h (Radix step-10 formula, `radix-colors.md`). Lighter on hover because the text on it is dark: contrast rises |
| `--w-accent-active` | `#8E6FEE` | `#5DD1EE` | `#D7A838` | **Choice**: OKLCH L−.05. Pressed reads as "pushed in"; still ≥ 5.28 for dark text |
| `--on-accent` (sys, all worlds) | `#0B0B12` | `#0B0B12` | `#0B0B12` | CONTRACT; all three accents are light |

Measured (WCAG 2.x):

| Pair | Astra | Higher-Self | Brotherhood | Verdict |
|---|---|---|---|---|
| `--on-accent` on accent / hover / active | **6.46** / 7.33 / 5.28 | 13.07 / 14.26 / 11.04 | 10.64 / 11.79 / 8.92 | AA body text in every state; Astra active is the floor (5.28) |
| white on accent | **3.04** | 1.50 | 1.84 | **forbidden** in every world |
| accent (ring / accent text / icon) vs bg / s1 / s2 / s3 | 6.46 / 6.01 / 5.54 / 4.92 | 13.07 / 12.18 / 11.22 / 9.97 | 10.64 / 9.91 / 9.13 / 8.11 | ring ≥ 3:1 and accent text ≥ 4.5:1 on every surface |
| soft tint `rgba(accent,.16)` vs s1 / s2 (as the **only** indicator) | 1.26 / 1.28 | 1.45 / 1.48 | 1.37 / 1.40 | **fails 1.4.11**: never the only selected/focus cue |
| `--text` on soft over s1 / s2 | 12.38 / 11.22 | 10.75 / 9.70 | 11.34 / 10.23 | fine |
| `--text-muted` on soft over s1 / s2 | 5.88 / 5.33 | 5.11 / 4.61 | 5.39 / 4.86 | fine |
| accent text on soft over s1 / s2 | 4.79 / **4.34** | 8.42 / 7.60 | 7.23 / 6.52 | **Astra on s2 fails 4.5**: selected labels stay `--text` |
| shadcn `ring/50` (accent 50% over bg) vs bg | **2.42** | 3.92 | 3.38 | Astra **fails** 1.4.11: use the full-strength ring |

**Disabled accent controls (Choice):** drop the accent entirely. Fill `--surface-2`, label `--text-disabled`, border `--line`. A dimmed accent (shadcn `disabled:opacity-50`, `platform-css.md`'s `--accent-off`) still reads as the primary action at a glance.

### 1.5 Status colors (fixed, world-independent)

Status never changes with the world, never relies on hue alone (1.4.1: icon + word, `stripe.md` pill rule), and its text-on-fill is dark like the accents.

| Token | Value | OKLCH h | Source / reason |
|---|---|---|---|
| `--success` (+ `-rgb`) | `#42BE65` | 149 | Carbon dark `support-success` (`carbon.md`) |
| `--warning` (+ `-rgb`) | `#FF9E57` | 55 | **Choice**. Carbon's `#F1C21B` sits at h 90, **5°** from Brotherhood gold (85): in Brotherhood a warning would read as "accent". `#FF9E57` keeps 30° from gold and 37° from danger |
| `--danger` (+ `-rgb`) | `#FF8389` | 18 | Carbon dark `support-error` (`carbon.md`); already in `feedback-states.html` and `toast.html` |
| `--info` (+ `-rgb`) | `#8DBCFF` | 257 | Stripe's dark info pill fg (`stripe.md`); 40° from Higher-Self (217), 35° from Astra (292). Carbon `#4589FF` rejected: dark text on it is only 5.86 and white 3.35 (neither on-color is comfortable) |
| `--on-status` | `#0B0B12` | | dark ink, same rule as `--on-accent` |
| `--success-tint` / `--warning-tint` / `--danger-tint` / `--info-tint` | `#1A2C29` / `#352727` / `#35242E` / `#252C3E` | | **Choice**: `rgba(status, .14)` composited over `--surface-1`, frozen to opaque hex so the ratio below is a fixed number |

| Pair (measured) | success | warning | danger | info |
|---|---|---|---|---|
| status as text/icon vs bg / s1 / s2 | 8.20 / 7.64 / 7.04 | 9.60 / 8.94 / 8.24 | 8.27 / 7.71 / 7.10 | 10.06 / 9.37 / 8.63 |
| `--on-status` on the status fill | 8.20 | 9.60 | 8.27 | 10.06 |
| white on the status fill | 2.39 | 2.04 | 2.37 | 1.95 |
| status text on its tint | 6.12 | 6.99 | 6.14 | 7.14 |
| `--text` on its tint | 12.44 | 12.15 | 12.38 | 11.85 |
| tint vs s1 (decorative) | 1.25 | 1.28 | 1.26 | 1.31 |

So a banner is `background: var(--danger-tint)` + an icon and title in `--danger` + body in `--text`, with a 1px `--danger` left edge or border (the tint alone is 1.26:1, decorative). A destructive button is `background: var(--danger); color: var(--on-status)`, never white.

Recipe drift: `dialog.html` uses `#FF6B7A` (7.13 for dark text on it; fine but different), `form.html` `#FF8F8F` / `#7BE0A8`. Move to the tokens on next touch.

### 1.6 Focus ring

| Property | Value | Source / reason |
|---|---|---|
| Color | `--ring: var(--w-accent)` | 4.92–13.07 against every surface (§1.4). 17 of the 18 recipes that draw an outline ring use the accent; `slider.html` rings in `--text` (also valid: 12.73+ on every surface), and `toggles` (segmented control: "light ring: readable next to a light accent fill"), `select` (`.btn`) and `form` (`.summary`) use a `--text`/`--fg` ring on some elements (grep 2026-10-18). A `--text` ring is an allowed alternative wherever the accent ring would sit next to an accent fill |
| Width / style | `2px solid`, as `outline` | 16 of those 18 use 2px; `form.html` and `feedback-states.html` use 3px (drift, harmless). `outline` survives forced colors, `box-shadow` doesn't (`platform-css.md`) |
| Offset | `2px` outside | the 2px gap shows the surface, so the ring is measured against the surface, including on accent-filled buttons |
| Inset rings (tabs, accordion, date cells, offset −2 to −4px) | on a neutral fill: `--ring`; **on an accent fill: `--on-accent`** (6.46 / 13.07 / 10.64 vs the accent) | an accent ring inset on an accent fill is invisible. AAA 2.4.13 says an inset indicator "must be thicker" (`accessibility.md`): use 3px when inset |
| Selector | `:focus` ring + `:focus:not(:focus-visible) { outline: none }` | `platform-css.md`; bare `:focus-visible` shows **no ring on iOS 15.0–15.3** (`accessibility.md` finding 4) |
| Radio groups / segmented | remove the ring only under a JS-set `html.pointer` class | CONTRACT: WebKit doesn't match `:focus-visible` on an arrow-focused radio |
| Placement | on the focused element or a control-sized `:focus-within` wrapper, never `::before` | CONTRACT (the harness's 2.4.7 check reads the element and two wrapper levels) |
| Forced colors | `outline-color: Highlight` | `platform-css.md` |

### 1.7 Spacing, radius, type, motion (from the systems files; summary)

These are owned by `systems/density-and-type.md` and `systems/motion.md`; this file adopts them unchanged and only lists what the token blocks in §3 carry.

| Group | Tokens | Values | Source |
|---|---|---|---|
| Spacing | `--space-0_5 … --space-40` | 2 · 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 · 160 px (base 4, named by Tailwind multiplier) | `density-and-type.md` §2.1 |
| Hit / controls | `--hit`, `--control-xs … -2xl` | 48 · 24 / 32 / 40 / 48 / 56 / 64 | `density-and-type.md` §2.2 |
| Radius scale | `--radius-xs … -2xl`, `-full` | 4 · 8 · 12 · 16 · 20 · 28 · 9999 | `density-and-type.md` §2.3 |
| Radius roles (Alt. Ego) | `--r-control`, `--r-item`, `--r-surface`, `--r-overlay`, `--r-pill` | 12 · 8 · 16 · 20 · 9999 (product: 8 · 6 · 12 · 12; cockpit: 6 · 4 · 8 · 8) | `density-and-type.md` §2.3 |
| Type (Alt. Ego) | `--ae-caption … --ae-display` | 13 · 12 caps · 15 · **17 body /1.55** · 20 · 24 · `clamp(28px,6vw+8px,40px)` · `clamp(40px,10vw+4px,72px)` | `density-and-type.md` §2.4A |
| Fonts | `--font-display`, `--font-body`, `--font-mono` | see the note below | |
| Durations | `--dur-instant/micro/fast/base/slow/scene` | 0 · 80 · 150 · 240 · 380 · 700 ms | `motion.md` §2.1 |
| Easings | `--ease-standard/enter/exit/emphasized` | `(.2,0,0,1)` · `(.05,.7,.1,1)` · `(.3,0,1,1)` · `(.32,.72,0,1)` | `motion.md` §2.2 |
| Distance / scale | `--dist-xs … -xl`, `--scale-enter/press` | 2 · 4 · 8 · 16 · 24 px · .98 / .96 | `motion.md` §2.5 |

**Font contradiction: RESOLVED 2026-10-18.** Fraunces is the in-app display face, Inter Tight the body, Michroma the logo/wordmark/brand face (Kenneth 2026-10-18: "the display font is fraunces and for the logo and etc is michroma i think"; matches `altego-ui/principles.md` (Fraunces display + Inter Tight body). Confirm with PRISM before shipping). The original note follows for the record: `principles.md` (resolved 2026-08-22) says **Fraunces display + Inter Tight body**. `density-and-type.md` uses **Michroma** as `--font-display`, carried from `tailwind-v4.md`'s scratch block. Brand v1 (2026-10-06, memory `project_altego_brand_v1`) picked Michroma for the **wordmark** and kept Inter Tight for the tagline. So body = Inter Tight is agreed; whether in-app display headings are Fraunces or Michroma is a PRISM/Kenneth call. The blocks below use `--font-display` as a single swap point with Michroma as a placeholder value; whether either font file is bundled in the Capacitor `www/` is also UNVERIFIED.

### 1.8 Elevation (dark-UI shadows)

On `#0B0B12` a shadow carries almost no edge. Depth = **lighter surface + `--line` hairline + shadow**, in that order of importance (`dialog.md`: "Shadows vanish on dark; the hairline does the edge work"; Linear: root shadows default to none, dark shadows ~4× the light alphas, `linear.md`).

| Token | Value | Use | Source |
|---|---|---|---|
| `--shadow-card` | `none` | in-page cards (lightness carries it) | Linear root default `none` (`linear.md`) |
| `--shadow-popover` | `0 16px 48px rgba(0,0,0,.55), 0 2px 8px rgba(0,0,0,.4)` | menu, popover, select list | `menu.md` Numbers canon |
| `--shadow-dialog` | `0 24px 64px rgba(0,0,0,.5)` | dialog, sheet | `dialog.md` Numbers canon |
| `--shadow-toast` | `0 7px 32px rgba(0,0,0,.35)` | toast stack | Linear dark `--shadow-high` `#00000059` (= .35) |
| `--glow` (dependent, per world) | `0 0 0 1px rgba(var(--w-accent-rgb),.4), 0 8px 32px rgba(var(--w-accent-rgb),.18)` | a world's hero card, the active world portal | `tailwind-v4.md` `accent-glow`, rewritten from `color-mix()` (iOS 16.2) to `rgba(var())` so it ships at 15.0 |
| `--scrim` / `--scrim-sheet` | `rgba(5,5,10,.72)` / `rgba(5,5,10,.55)` | dialog / sheet backdrop | `dialog.md`, `motion.md` §1 |

Shadows and glows are decorative: they never count toward 1.4.11 and disappear in forced colors, so the hairline (which turns into a visible system color there) is what keeps the edge.

**The Open Props `--shadow-color` trap** (`open-props.md`). Open Props switches `--shadow-color`/`--shadow-strength` to dark values (`220 40% 2%` / `25%`) **only under `@media (prefers-color-scheme: dark)`**. Alt. Ego is dark regardless of the OS setting, so a phone in light mode gets 1%-strength shadows on a dark UI: invisible. If Open Props is ever imported, set both on `:root` yourself (`--shadow-color: 260 40% 2%; --shadow-strength: 25%`, the values `open-props.md` uses). Two more traps there: its tokens sit on `:where(html)` (specificity 0), so any same-named `:root` token wins silently; and `--shadow-color` is an **HSL triplet** used as `hsl(var(--shadow-color) / x)`, so feeding it `--w-accent-rgb` produces garbage. A world-tinted Open Props glow needs its own `--w-accent-hsl` per world. Whether space-separated `hsl(H S% L% / a)` parses on iOS 15.0 is UNVERIFIED in this KB (not in `platform-css.md`'s table); this file's own shadows use comma `rgba()` to avoid the question.

### 1.9 Z-index ladder

Linear's ladder (`linear.md`, "worth stealing whole"), named, plus the in-flow popup value the combobox/select patterns use. **Only the fallback path uses these**: a native `<dialog>`/popover is in the top layer, which ignores z-index, and the last-opened top-layer element wins (`dialog.md`).

| Token | Value | Holds | Source |
|---|---|---|---|
| `--z-raise-1/2/3` | 1 / 2 / 3 | local stacking inside a component (segmented thumb, slider thumbs) | Linear layer-1/2/3; `toggles.md` |
| `--z-dropdown` | 20 | combobox/select list in normal flow | `combobox.md`, `select.md` |
| `--z-footer` | 50 | sticky footers | Linear |
| `--z-sticky` | 100 | app header, tab bar | Linear header 100 |
| `--z-overlay` | 500 | non-modal overlays | Linear |
| `--z-popover` | 600 | menu, popover fallback | Linear; `menu.md` |
| `--z-command` | 650 | command palette fallback | Linear; `command-palette.md` |
| `--z-scrim` | 699 | dialog/sheet scrim | Linear dialog-overlay |
| `--z-dialog` | 700 | dialog and sheet fallback | Linear |
| `--z-toast` | 800 | toast region fallback (above a fallback modal, as `dialog.md` wants) | Linear |
| `--z-tooltip` | 1100 | tooltip fallback | Linear; `tooltip.md` (matches) |
| `--z-context-menu` | 1200 | long-press / right-click menu | Linear |
| `--z-skip` | 5000 | skip link | Linear skip-nav |
| `--z-max` | 10000 | debug only | Linear |

Drift to fix on next touch: `dialog.md`, `menu.md` and `sheet.md` fallbacks use `1000`; `toast.md` uses `2147483000` (above tooltips and the skip link). **Rule:** on the fallback path a popup opened from inside a dialog stays a DOM descendant of that dialog (its stacking context), never portaled to `<body>`, or `--z-popover` 600 lands under `--z-dialog` 700 (`menu.md` already says keep the fallback menu a sibling of its trigger).

### 1.10 Component tier (comp): only where a component differs

| comp token | Value | Why it exists |
|---|---|---|
| `--btn-primary-bg` / `-hover` / `-active` | `var(--w-accent)` / `var(--w-accent-hover)` / `var(--w-accent-active)` | dependent (declared in the `[data-world]` rule, §2) |
| `--btn-primary-fg` | `var(--on-accent)` | never white |
| `--field-border` / `-hover` / `-invalid` | `var(--field-line)` / `var(--field-line-hover)` / `var(--danger)` | the 1.4.11 boundary |
| `--sel-bg` | `rgba(var(--w-accent-rgb), .16)` | dependent; selected/active row fill (decorative) |
| `--sel-bar` | `inset 3px 0 0 var(--w-accent)` | dependent; the selected cue that passes 1.4.11 (`accessibility.md` finding 3; combobox already does it) |
| `--focus-w` / `--focus-offset` | `2px` / `2px` | §1.6 |

---

## 2. World switching

**Mechanism.** One attribute on `<html>`: `document.documentElement.setAttribute('data-world', 'higher-self')`. Absent attribute = Astra (the `:root` default). Values: `astra | higher-self | brotherhood`.

**The resolves-where-declared rule** (`design-tokens.md` Gotcha 1; `tailwind-v4.md` on why `@theme inline` exists). A custom property whose value contains `var()` is substituted **on the element that declares it**, and descendants inherit the *result*. So:

```css
:root { --w-accent: #9D7FFF; --btn-primary-bg: var(--w-accent); }   /* resolved on <html>: violet */
[data-world="higher-self"] { --w-accent: #6FE2FF; }
/* <section data-world="higher-self"><button> : the button's --w-accent is cyan,
   but --btn-primary-bg was already substituted on <html> → violet. Wrong world. */
```

This is CSS Custom Properties computed-value behavior; it was not executed in a browser this session (UNVERIFIED by test; the harness can prove it with one `attr`/style step).

Three consequences:

1. **Whole-page world: put `data-world` on `<html>`.** Then `:root` and `[data-world]` match the same element and every dependent resolves to the right world, including `--sys-*`-style aliases and shadcn's `--primary`.
2. **A section that shows another world** (the Brotherhood feed tagging items by *originating* world, `principles.md` 2026-08-30; a world-picker grid of three portals): every token that reads `--w-*` must be **redeclared in a rule that matches the section itself**. Do it once, generically, after the world blocks:

```css
/* dependents: re-resolve on ANY element that sets a world (html or a section) */
:root, [data-world] {
  --ring: var(--w-accent);
  --btn-primary-bg: var(--w-accent);  --btn-primary-hover: var(--w-accent-hover);
  --btn-primary-active: var(--w-accent-active);
  --sel-bg: rgba(var(--w-accent-rgb), .16);
  --sel-bar: inset 3px 0 0 var(--w-accent);
  --glow: 0 0 0 1px rgba(var(--w-accent-rgb), .4), 0 8px 32px rgba(var(--w-accent-rgb), .18);
}
```
   Same specificity (0,1,0) as the world blocks, and it declares only dependents, never `--w-*`, so order between them doesn't matter. The DTCG generator (§3.4) emits the equivalent by placing `ring` inside each world group; both resolve on the element that carries `data-world`.
3. **Never alias `--w-accent` in a `:root`-only rule** (`--sys-color-accent`, `--primary`, `--color-accent` in plain `@theme`). Either read `--w-*` directly, or add the alias to the dependents rule. In Tailwind, a token that references a variable goes in `@theme inline` (`tailwind-v4.md`).

**Adding a world** costs four static values (accent, rgb, hover, active, computed with the §8 script) plus a contrast re-run. On iOS 18+ the progressive block (§3.1b) derives hover/active itself; below 18 the static hexes are required, which is the real cost of the floor (`platform-css.md`).

**Animating the switch.** Transition the *resolved* properties (`background-color`, `border-color`, `color`, `box-shadow`) at `--dur-slow` with `--ease-emphasized`; resolved colors interpolate on iOS 15. Animating the custom property itself needs `@property` (iOS 16.4) and is not used. View Transitions only under `html.has-vt` (iOS 18), skipped under reduced motion (`motion.md` §4.1).

**Native chrome.** Capacitor's splash and launch background stay `#0B0B12`, world-independent (`design-tokens.md`).

---

## 3. Per-surface delivery

### 3.1 Alt. Ego (plain CSS, iOS 15.0)

**(a) The static block.** sRGB hex and `rgba()` only. No `oklch()` (15.4), no `color-mix()` (16.2), no relative color (18), no `@layer` (15.4: the whole block would be dropped), no nesting (17.2), no `:has()` (15.4), no bare `:focus-visible` (FLOOR TABLE, `platform-css.md`). `clamp()` (Safari 13.1) and `var()` inside `calc()`/`rgba()` are fine (`density-and-type.md` §2.6). Verdict: **ships as-is on iOS 15.0**.

```css
/* theme.css: Alt. Ego, iOS 15.0 floor. Generated colors from §3.4; the rest hand-kept from the systems files. */
:root {
  color-scheme: dark;

  /* ---- tier 1: primitives (components never read these) ---- */
  --ref-color-ink-950:#0B0B12; --ref-color-ink-900:#14141F; --ref-color-ink-850:#1C1C29; --ref-color-ink-800:#25253A;
  --ref-color-ink-500:#6B6B80; --ref-color-ink-450:#73738B; --ref-color-ink-400:#8C8CA3;
  --ref-color-ink-300:#A3A3B8; --ref-color-ink-200:#C4C4D4; --ref-color-ink-50:#ECECF4;
  --ref-color-violet-300:#A58DFF; --ref-color-violet-400:#9D7FFF; --ref-color-violet-500:#8E6FEE;
  --ref-color-cyan-300:#96E8FE;   --ref-color-cyan-400:#6FE2FF;   --ref-color-cyan-500:#5DD1EE;
  --ref-color-gold-300:#F2C256;   --ref-color-gold-400:#E8B84B;   --ref-color-gold-500:#D7A838;
  --ref-color-green-400:#42BE65; --ref-color-orange-400:#FF9E57; --ref-color-red-400:#FF8389; --ref-color-blue-400:#8DBCFF;

  /* ---- tier 2: semantic ---- */
  --bg:var(--ref-color-ink-950); --surface-1:var(--ref-color-ink-900); --surface-2:var(--ref-color-ink-850);
  --surface-3:var(--ref-color-ink-800); --raised:var(--ref-color-ink-850);
  --text:var(--ref-color-ink-50); --text-2:var(--ref-color-ink-200);
  --text-muted:var(--ref-color-ink-300); --text-disabled:var(--ref-color-ink-500);
  --line:rgba(255,255,255,.10);                      /* decoration only (1.26-1.37:1) */
  --field-line:var(--ref-color-ink-450);             /* control boundary, 3.24-4.25:1 */
  --field-line-hover:var(--ref-color-ink-400);
  --on-accent:var(--ref-color-ink-950);              /* text ON any accent: never white */
  --success:var(--ref-color-green-400);  --success-rgb:66, 190, 101;  --success-tint:#1A2C29;
  --warning:var(--ref-color-orange-400); --warning-rgb:255, 158, 87;  --warning-tint:#352727;
  --danger:var(--ref-color-red-400);     --danger-rgb:255, 131, 137;  --danger-tint:#35242E;
  --info:var(--ref-color-blue-400);      --info-rgb:141, 188, 255;    --info-tint:#252C3E;
  --on-status:var(--ref-color-ink-950);
  --scrim:rgba(5,5,10,.72); --scrim-sheet:rgba(5,5,10,.55);

  /* elevation */
  --shadow-card:none;
  --shadow-popover:0 16px 48px rgba(0,0,0,.55), 0 2px 8px rgba(0,0,0,.4);
  --shadow-dialog:0 24px 64px rgba(0,0,0,.5);
  --shadow-toast:0 7px 32px rgba(0,0,0,.35);

  /* z-index (fallback path only; the top layer ignores it) */
  --z-raise-1:1; --z-raise-2:2; --z-raise-3:3; --z-dropdown:20; --z-footer:50; --z-sticky:100;
  --z-overlay:500; --z-popover:600; --z-command:650; --z-scrim:699; --z-dialog:700;
  --z-toast:800; --z-tooltip:1100; --z-context-menu:1200; --z-skip:5000; --z-max:10000;

  /* focus */
  --focus-w:2px; --focus-offset:2px;

  /* spacing, hit, radius (density-and-type.md 4.1) */
  --space:4px; --space-0_5:2px; --space-1:4px; --space-2:8px; --space-3:12px; --space-4:16px;
  --space-6:24px; --space-8:32px; --space-12:48px; --space-16:64px; --space-24:96px; --space-40:160px;
  --hit:48px; --control-sm:32px; --control-md:40px; --control-lg:48px; --control-xl:56px;
  --radius-xs:4px; --radius-sm:8px; --radius-md:12px; --radius-lg:16px; --radius-xl:20px; --radius-full:9999px;
  --r-control:var(--radius-md); --r-item:var(--radius-sm); --r-surface:var(--radius-lg);
  --r-overlay:var(--radius-xl); --r-pill:var(--radius-full);

  /* type (density-and-type.md 2.4A; display face decided 2026-10-18, see 1.7) */
  --font-display:"Fraunces", ui-serif, Georgia, "Times New Roman", serif;
  --font-brand:"Michroma", ui-sans-serif, system-ui, sans-serif;   /* logo / wordmark / brand marks only */
  --font-body:"Inter Tight", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --font-mono:ui-monospace, "SF Mono", Menlo, Consolas, monospace;
  --ae-label:15px; --ae-body:17px; --ae-body-lh:1.55; --ae-title:24px;
  --ae-display:clamp(40px, 10vw + 4px, 72px);

  /* motion (motion.md 5.1) */
  --dur-instant:0ms; --dur-micro:80ms; --dur-fast:150ms; --dur-base:240ms; --dur-slow:380ms; --dur-scene:700ms;
  --ease-standard:cubic-bezier(.2,0,0,1); --ease-enter:cubic-bezier(.05,.7,.1,1);
  --ease-exit:cubic-bezier(.3,0,1,1); --ease-emphasized:cubic-bezier(.32,.72,0,1);
  --dist-sm:4px; --dist-md:8px; --dist-lg:16px; --scale-enter:.98; --scale-press:.96;

  /* comp, world-independent */
  --field-border:var(--field-line); --field-border-hover:var(--field-line-hover); --field-border-invalid:var(--danger);
  --btn-primary-fg:var(--on-accent);
}

/* ---- worlds: only --w-* varies. Default = Astra. ---- */
:root, [data-world="astra"] {
  --w-accent:var(--ref-color-violet-400); --w-accent-rgb:157, 127, 255;
  --w-accent-hover:var(--ref-color-violet-300); --w-accent-active:var(--ref-color-violet-500);
}
[data-world="higher-self"] {
  --w-accent:var(--ref-color-cyan-400); --w-accent-rgb:111, 226, 255;
  --w-accent-hover:var(--ref-color-cyan-300); --w-accent-active:var(--ref-color-cyan-500);
}
[data-world="brotherhood"] {
  --w-accent:var(--ref-color-gold-400); --w-accent-rgb:232, 184, 75;
  --w-accent-hover:var(--ref-color-gold-300); --w-accent-active:var(--ref-color-gold-500);
}

/* ---- dependents: re-resolve wherever a world is set (section 2) ---- */
:root, [data-world] {
  --ring:var(--w-accent);
  --btn-primary-bg:var(--w-accent); --btn-primary-hover:var(--w-accent-hover); --btn-primary-active:var(--w-accent-active);
  --sel-bg:rgba(var(--w-accent-rgb), .16);
  --sel-bar:inset 3px 0 0 var(--w-accent);
  --glow:0 0 0 1px rgba(var(--w-accent-rgb), .4), 0 8px 32px rgba(var(--w-accent-rgb), .18);
}

@media (prefers-reduced-motion: reduce) {
  :root { --dist-sm:0px; --dist-md:0px; --dist-lg:0px; --scale-enter:1; --scale-press:1;
          --dur-base:150ms; --dur-slow:150ms; --dur-scene:150ms; }     /* motion.md 3.3: zero movement, keep the fade */
}
@media (prefers-contrast: more) {
  :root { --line:rgba(255,255,255,.4); --text-muted:var(--text); --text-2:var(--text); }   /* platform-css.md */
}

/* ---- base + the four rules every component inherits ---- */
html { background:var(--bg); }
body { background:var(--bg); color:var(--text); font:400 var(--ae-body)/var(--ae-body-lh) var(--font-body); }
:focus { outline:var(--focus-w) solid var(--ring); outline-offset:var(--focus-offset); }
:focus:not(:focus-visible) { outline:none; }               /* dropped whole on iOS 15.0-15.3: ring stays */
html.pointer [role="radio"]:focus, html.pointer input[type="radio"]:focus { outline:none; }  /* CONTRACT: WebKit radios */
input, select, textarea { font-size:16px; min-height:var(--control-lg); color:var(--text);
  background:transparent; border:1px solid var(--field-border); border-radius:var(--r-control); }
input:hover, select:hover, textarea:hover { border-color:var(--field-border-hover); }
input:focus, select:focus, textarea:focus { border-color:var(--ring); }
[aria-invalid="true"] { border-color:var(--field-border-invalid); }
::placeholder { color:var(--text-muted); opacity:1; }
::selection { background:rgba(var(--w-accent-rgb), .32); color:var(--text); }

/* ---- the primary button, written once, correct in every world ---- */
.btn-primary { min-height:var(--hit); min-width:var(--hit); padding:0 var(--space-4); border-radius:var(--r-control);
  background:var(--btn-primary-bg); color:var(--btn-primary-fg); border:1px solid transparent;
  font:500 var(--ae-label)/1.33 var(--font-body);
  transition:background-color var(--dur-fast) var(--ease-standard), scale var(--dur-micro) var(--ease-standard); }
.btn-primary:active { background:var(--btn-primary-active); scale:var(--scale-press); }
.btn-primary:disabled { background:var(--surface-2); color:var(--text-disabled); border-color:var(--line); }
@media (hover: hover) { .btn-primary:hover:not(:disabled) { background:var(--btn-primary-hover); } }
.row[aria-selected="true"] { background:var(--sel-bg); box-shadow:var(--sel-bar); color:var(--text); }
.inset-on-accent:focus { outline-color:var(--on-accent); outline-offset:-4px; outline-width:3px; }

@media (forced-colors: active) {
  :focus { outline-color:Highlight; }
  .btn-primary, input, select, textarea { border-color:ButtonText; }   /* transparent border becomes visible */
  .row[aria-selected="true"] { outline:2px solid Highlight; outline-offset:-2px; }  /* box-shadow bar vanishes */
}
```

Notes: `scale` (individual transform) is iOS 14.5 (`motion.md` §3.4). `@media (hover: hover)` engine version is UNVERIFIED in this KB (`motion.md` UNVERIFIED 1); it is a progressive guard either way. The `html.pointer` class is set on `pointerdown` and cleared on `keydown` (CONTRACT).

**(b) The progressive block** (optional; iOS 18+, Chrome 122+, Firefox 128+). Gated by a class JS sets on `<html>`, never by `@supports` alone (CONTRACT: the harness's `--floor` patches only JS `CSS.supports`; also `platform-css.md` Gotcha 4: `@supports (color: oklch(0 0 0))` passes on 15.4–17.x and would enable a broken block).

```html
<script>/* inline in <head>, before first paint; extend motion.md 5.2's script */
(function () {
  var d = document.documentElement;
  if (window.CSS && CSS.supports && CSS.supports('color', 'oklch(from red l c h)')) d.classList.add('has-rcs');
})();
</script>
```
```css
/* after the static block. (0,1,1) / (0,2,1) beat the world blocks' (0,1,0). */
html.has-rcs, html.has-rcs [data-world] {
  --w-accent-hover:  oklch(from var(--w-accent) calc(l + .03) c h);   /* = the static formula */
  --w-accent-active: oklch(from var(--w-accent) calc(l - .05) c h);
}
```

What it buys, honestly: for the three ratified worlds it renders the same colors as the static hexes (they come from the same formulas), so **today it buys nothing visible**. It pays when a fourth world or a user-chosen accent appears: one `--w-accent` + `--w-accent-rgb` line and the states follow on iOS 18+. One drift: the static Higher-Self hover was gamut-mapped by lowering chroma (`#96E8FE`); the live value at L .886 / C .111 is outside sRGB and is mapped by the browser (method UNVERIFIED), so it may differ by a few units. Dark-text contrast only rises with L, so it stays ≥ 13. Do not put `oklch()` in the *static* block even "with a hex first": that pattern is fine per declaration, but it invites relative-color code into the floor path.

### 3.2 Next.js (Tailwind v4 + shadcn)

Tailwind's own floor is Safari 16.4 (`tailwind-v4.md`), so this path may use `color-mix()`; it still imports the **same generated `tokens.css`** so `#9D7FFF` is typed once. Dark-only: put `class="dark"` on `<html>` so shadcn's `dark:` branches (`dark:bg-input/30`, `dark:border-input`) fire. A light theme is not designed in this file (it would be a DTCG resolver `modifier` context, `design-tokens.md`).

For the Auctus portal, PropSignal and Wall Street OS, `--w-accent` is the product's brand color, set once in its own world block; those brand hexes are not in this KB (UNVERIFIED). Run the §8 script on any new accent before shipping: Stripe's rule, one brand input and every on-color derived (`stripe.md`).

```css
/* app/globals.css */
@import "tailwindcss";
@import "./tokens.css";            /* generated (section 3.4): primitives, sys, worlds */
@import "./theme-inline.css";      /* generated: --color-bg ... --color-ring */
@custom-variant dark (&:is(.dark *));

/* shadcn semantic names, aliased to the theme. Plain CSS, NOT in @layer base (tailwind-v4.md). */
:root {
  --radius: 0.5rem;                                   /* density-and-type.md: product sm 8, shadcn md 6.4 / lg 8 */
  --background: var(--bg);              --foreground: var(--text);
  --card: var(--surface-1);             --card-foreground: var(--text);
  --popover: var(--raised);             --popover-foreground: var(--text);
  --secondary: var(--surface-2);        --secondary-foreground: var(--text);
  --muted: var(--surface-2);            --muted-foreground: var(--text-muted);
  --accent: var(--surface-3);           --accent-foreground: var(--text);   /* shadcn "accent" = neutral hover fill, NOT the brand */
  --destructive: var(--danger);         --destructive-foreground: var(--on-status);
  --border: var(--line);                --input: var(--field-line);          /* 1.50:1 default -> 3.65-4.25:1 */
  --sidebar: var(--surface-1);          --sidebar-foreground: var(--text);
  --sidebar-accent: var(--surface-2);   --sidebar-accent-foreground: var(--text);
  --sidebar-border: var(--line);
}
/* world-dependent shadcn names: redeclared wherever a world is set (section 2) */
:root, [data-world] {
  --primary: var(--w-accent);           --primary-foreground: var(--on-accent);
  --ring: var(--w-accent);
  --sidebar-primary: var(--w-accent);   --sidebar-primary-foreground: var(--on-accent);
  --sidebar-ring: var(--w-accent);
}

/* shadcn bridge (shadcn.md) + the extra slot shadcn lacks */
@theme inline {
  --color-background: var(--background);   --color-foreground: var(--foreground);
  --color-card: var(--card);               --color-card-foreground: var(--card-foreground);
  --color-popover: var(--popover);         --color-popover-foreground: var(--popover-foreground);
  --color-primary: var(--primary);         --color-primary-foreground: var(--primary-foreground);
  --color-secondary: var(--secondary);     --color-secondary-foreground: var(--secondary-foreground);
  --color-muted: var(--muted);             --color-muted-foreground: var(--muted-foreground);
  --color-accent: var(--accent);           --color-accent-foreground: var(--accent-foreground);
  --color-destructive: var(--destructive); --color-destructive-foreground: var(--destructive-foreground);
  --color-border: var(--border);           --color-input: var(--input);    --color-ring: var(--ring);
  --color-sidebar: var(--sidebar);         --color-sidebar-foreground: var(--sidebar-foreground);
  --color-sidebar-primary: var(--sidebar-primary);
  --color-sidebar-primary-foreground: var(--sidebar-primary-foreground);
  --color-sidebar-accent: var(--sidebar-accent);
  --color-sidebar-accent-foreground: var(--sidebar-accent-foreground);
  --color-sidebar-border: var(--sidebar-border); --color-sidebar-ring: var(--sidebar-ring);
  --radius-sm: calc(var(--radius) * 0.6);  --radius-md: calc(var(--radius) * 0.8);
  --radius-lg: var(--radius);              --radius-xl: calc(var(--radius) * 1.4);
}
```

Motion and radius in the bridge: never write `--ease-standard: var(--ease-standard)` (or `--radius-md: var(--radius-md)`) in `@theme inline`; the alias points at itself. Put literal curves in plain `@theme` (`--ease-*` is a theme namespace, `tailwind-v4.md`), and keep raw radius roles named `--r-*` as `density-and-type.md` §4.2 does. The spacing, type and density `@theme` blocks are in `density-and-type.md` §4.2; the Motion (framer) preset is `motion.md` §5.3.

**Required shadcn component edits** (measured; these are not optional):

| shadcn default (`shadcn.md`) | Problem (measured) | Change |
|---|---|---|
| `focus-visible:ring-[3px] ring-ring/50` | Astra ring at 50% = **2.42:1** (Higher-Self 3.92, Brotherhood 3.38); `box-shadow` vanishes in forced colors | `focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring` (full strength, `outline`) |
| destructive button `text-white` | white on `#FF8389` = **2.37:1** | `text-destructive-foreground` (`#0B0B12`, 8.27) |
| dark `--input` = 15% white | **1.50:1** vs bg | `--input: var(--field-line)` (above). With `dark:bg-input/30` the fill becomes `#2A2A36`: `--text` on it 12.05, placeholder 5.72, field-line vs fill 3.07 |
| input `text-base md:text-sm` | 14px input on iPad / narrow desktop Safari zooms | `text-base` at every width (`density-and-type.md` §2.4C) |
| button `h-9`, input `h-9` (36px) | below the 48 floor on touch | `h-12` on touch surfaces, or `h-9` + `hit` extender on `pointer: fine` only (`density-and-type.md` §2.2) |
| `primary` inverts to near-white in dark | that is shadcn's neutral look | here `--primary` is the world/product accent with dark text |

### 3.3 One-file tools and cockpits: the minimal subset

Dense, keyboard-first, desktop Chromium (`platform-css.md`: everything is available there). Copy this block; no pipeline (`design-tokens.md`: one source pays off at two outputs, not one file). Keeps the same names so a recipe pastes in unchanged.

```css
:root {
  color-scheme: dark;
  --bg:#0B0B12; --surface-1:#14141F; --surface-2:#1C1C29; --surface-3:#25253A;
  --text:#ECECF4; --text-muted:#A3A3B8;
  --line:rgba(255,255,255,.10); --field-line:#73738B;
  --w-accent:#9D7FFF; --w-accent-rgb:157, 127, 255; --on-accent:#0B0B12;   /* or the OS's own accent: re-run section 8 */
  --danger:#FF8389; --success:#42BE65; --warning:#FF9E57;
  --r-control:6px; --r-surface:8px;                                         /* cockpit roles, density-and-type.md */
  --font:system-ui, -apple-system, "Segoe UI", sans-serif; --mono:ui-monospace, Menlo, Consolas, monospace;
  --ease:cubic-bezier(.25,.46,.45,.94);                                     /* Linear ease-out-quad: motion.md 4.3 */
}
body { background:var(--bg); color:var(--text); font:13px/18px var(--font); }   /* --ck-sm cells */
:focus { outline:2px solid var(--w-accent); outline-offset:2px; }
:focus:not(:focus-visible) { outline:none; }
.row:hover { background:var(--surface-2); transition:none; }                    /* instant in */
.row { transition:background-color .15s var(--ease); }                          /* fade out */
.row[aria-selected="true"] { background:rgba(var(--w-accent-rgb), .16); box-shadow:inset 3px 0 0 var(--w-accent); }
.num { font-variant-numeric:tabular-nums; text-align:end; }
```

The `:focus` pair is kept even on Chromium-only tools: one habit everywhere, and a tool opened in Safari 15.0–15.3 still rings.

### 3.4 The DTCG source (abridged, valid, and run)

DTCG 2025.10 (`design-tokens.md`): colors are objects with `hex` kept so the converter never computes; `$extensions` with the reverse-domain key `com.altego.css` carries the CSS selector of a group (and resets the name prefix) and an `rgb: true` flag that makes the converter also emit a `--x-rgb` triplet. Abridged: the full neutral, accent and status colors, plus one example each of dimension, duration, cubicBezier and number; shadows, typography and the rest of spacing/z-index stay hand-kept in §3.1 until the converter handles composites (it throws on them, by design).

```json
{
  "ref": {
    "color": {
      "$type": "color",
      "ink": {
        "950": { "$value": { "colorSpace": "srgb", "components": [0.0431, 0.0431, 0.0706], "hex": "#0B0B12" } },
        "900": { "$value": { "colorSpace": "srgb", "components": [0.0784, 0.0784, 0.1216], "hex": "#14141F" } },
        "850": { "$value": { "colorSpace": "srgb", "components": [0.1098, 0.1098, 0.1608], "hex": "#1C1C29" } },
        "800": { "$value": { "colorSpace": "srgb", "components": [0.1451, 0.1451, 0.2275], "hex": "#25253A" } },
        "500": { "$value": { "colorSpace": "srgb", "components": [0.4196, 0.4196, 0.502], "hex": "#6B6B80" } },
        "450": { "$value": { "colorSpace": "srgb", "components": [0.451, 0.451, 0.5451], "hex": "#73738B" } },
        "400": { "$value": { "colorSpace": "srgb", "components": [0.549, 0.549, 0.6392], "hex": "#8C8CA3" } },
        "300": { "$value": { "colorSpace": "srgb", "components": [0.6392, 0.6392, 0.7216], "hex": "#A3A3B8" } },
        "200": { "$value": { "colorSpace": "srgb", "components": [0.7686, 0.7686, 0.8314], "hex": "#C4C4D4" } },
        "50":  { "$value": { "colorSpace": "srgb", "components": [0.9255, 0.9255, 0.9569], "hex": "#ECECF4" } }
      },
      "violet": {
        "300": { "$value": { "colorSpace": "srgb", "components": [0.6471, 0.5529, 1], "hex": "#A58DFF" }, "$description": "hover: OKLCH L+.03" },
        "400": { "$value": { "colorSpace": "srgb", "components": [0.6157, 0.498, 1], "hex": "#9D7FFF" }, "$description": "Astra. Ratified." },
        "500": { "$value": { "colorSpace": "srgb", "components": [0.5569, 0.4353, 0.9333], "hex": "#8E6FEE" }, "$description": "active: OKLCH L-.05" }
      },
      "cyan": {
        "300": { "$value": { "colorSpace": "srgb", "components": [0.5882, 0.9098, 0.9961], "hex": "#96E8FE" } },
        "400": { "$value": { "colorSpace": "srgb", "components": [0.4353, 0.8863, 1], "hex": "#6FE2FF" }, "$description": "Higher-Self. Ratified." },
        "500": { "$value": { "colorSpace": "srgb", "components": [0.3647, 0.8196, 0.9333], "hex": "#5DD1EE" } }
      },
      "gold": {
        "300": { "$value": { "colorSpace": "srgb", "components": [0.949, 0.7608, 0.3373], "hex": "#F2C256" } },
        "400": { "$value": { "colorSpace": "srgb", "components": [0.9098, 0.7216, 0.2941], "hex": "#E8B84B" }, "$description": "Brotherhood. Ratified." },
        "500": { "$value": { "colorSpace": "srgb", "components": [0.8431, 0.6588, 0.2196], "hex": "#D7A838" } }
      },
      "green":  { "400": { "$value": { "colorSpace": "srgb", "components": [0.2588, 0.7451, 0.3961], "hex": "#42BE65" } } },
      "orange": { "400": { "$value": { "colorSpace": "srgb", "components": [1, 0.6196, 0.3412], "hex": "#FF9E57" } } },
      "red":    { "400": { "$value": { "colorSpace": "srgb", "components": [1, 0.5137, 0.5373], "hex": "#FF8389" } } },
      "blue":   { "400": { "$value": { "colorSpace": "srgb", "components": [0.5529, 0.7373, 1], "hex": "#8DBCFF" } } }
    }
  },
  "sys": {
    "$type": "color",
    "$extensions": { "com.altego.css": { "selector": ":root" } },
    "bg":               { "$value": "{ref.color.ink.950}" },
    "surface-1":        { "$value": "{ref.color.ink.900}" },
    "surface-2":        { "$value": "{ref.color.ink.850}" },
    "surface-3":        { "$value": "{ref.color.ink.800}" },
    "raised":           { "$value": "{ref.color.ink.850}" },
    "text":             { "$value": "{ref.color.ink.50}" },
    "text-2":           { "$value": "{ref.color.ink.200}" },
    "text-muted":       { "$value": "{ref.color.ink.300}" },
    "text-disabled":    { "$value": "{ref.color.ink.500}" },
    "line":             { "$value": { "colorSpace": "srgb", "components": [1, 1, 1], "alpha": 0.1, "hex": "#FFFFFF" }, "$description": "decorative hairline only" },
    "field-line":       { "$value": "{ref.color.ink.450}" },
    "field-line-hover": { "$value": "{ref.color.ink.400}" },
    "on-accent":        { "$value": "{ref.color.ink.950}" },
    "success":          { "$value": "{ref.color.green.400}",  "$extensions": { "com.altego.css": { "rgb": true } } },
    "warning":          { "$value": "{ref.color.orange.400}", "$extensions": { "com.altego.css": { "rgb": true } } },
    "danger":           { "$value": "{ref.color.red.400}",    "$extensions": { "com.altego.css": { "rgb": true } } },
    "info":             { "$value": "{ref.color.blue.400}",   "$extensions": { "com.altego.css": { "rgb": true } } },
    "on-status":        { "$value": "{ref.color.ink.950}" },
    "space": { "$type": "dimension", "1": { "$value": { "value": 4, "unit": "px" } }, "4": { "$value": { "value": 16, "unit": "px" } } },
    "hit":           { "$type": "dimension",   "$value": { "value": 48, "unit": "px" } },
    "r-control":     { "$type": "dimension",   "$value": { "value": 12, "unit": "px" } },
    "dur-base":      { "$type": "duration",    "$value": { "value": 240, "unit": "ms" } },
    "ease-standard": { "$type": "cubicBezier", "$value": [0.2, 0, 0, 1] },
    "z-dialog":      { "$type": "number",      "$value": 700 }
  },
  "world": {
    "$type": "color",
    "astra": {
      "$extensions": { "com.altego.css": { "selector": ":root, [data-world=\"astra\"]" } },
      "w-accent":        { "$value": "{ref.color.violet.400}", "$extensions": { "com.altego.css": { "rgb": true } } },
      "w-accent-hover":  { "$value": "{ref.color.violet.300}" },
      "w-accent-active": { "$value": "{ref.color.violet.500}" },
      "ring":            { "$value": "{world.astra.w-accent}", "$description": "dependent: redeclared in every world block" }
    },
    "higher-self": {
      "$extensions": { "com.altego.css": { "selector": "[data-world=\"higher-self\"]" } },
      "w-accent":        { "$value": "{ref.color.cyan.400}", "$extensions": { "com.altego.css": { "rgb": true } } },
      "w-accent-hover":  { "$value": "{ref.color.cyan.300}" },
      "w-accent-active": { "$value": "{ref.color.cyan.500}" },
      "ring":            { "$value": "{world.higher-self.w-accent}" }
    },
    "brotherhood": {
      "$extensions": { "com.altego.css": { "selector": "[data-world=\"brotherhood\"]" } },
      "w-accent":        { "$value": "{ref.color.gold.400}", "$extensions": { "com.altego.css": { "rgb": true } } },
      "w-accent-hover":  { "$value": "{ref.color.gold.300}" },
      "w-accent-active": { "$value": "{ref.color.gold.500}" },
      "ring":            { "$value": "{world.brotherhood.w-accent}" }
    }
  }
}
```

**The converter** is `design-tokens.md`'s 35-line zero-dependency script with four additions. It was run this session on Node 24.13.1 against **exactly the JSON above** (extracted from this file by script and parse-checked), producing the two outputs below unchanged except for the trimmed primitives:

```js
// 1. alpha -> rgba()     (in fmt, color branch)
const a = v.alpha ?? 1;
if (a < 1) return `rgba(${v.components.map((c) => Math.round(c * 255)).join(', ')}, ${a})`;
// 2. "rgb": true -> also emit --name-rgb, resolving aliases to the literal triplet
if (t.ext?.rgb) push(t.sel, `  ${name(t)}-rgb: ${resolve(t).value.components.map((c) => Math.round(c * 255)).join(', ')};`);
// 3. number type -> String(v); type-mismatched aliases throw (design-tokens.md Gotcha 8)
// 4. --tailwind: for every color token under a selector group, emit `--color-<name>: var(--<name>)`
//    once into an `@theme inline` block (deduped: the three world groups share names)
```

Real output (CSS mode; primitives trimmed to the first and last lines):

```css
:root {
  --ref-color-white: #FFFFFF;
  --ref-color-ink-50: #ECECF4;
  /* ... ink-200 ... ink-950, violet/cyan/gold 300-500, green/orange/red/blue-400 ... */
  --ref-color-blue-400: #8DBCFF;
  --bg: var(--ref-color-ink-950);
  --surface-1: var(--ref-color-ink-900);
  --surface-2: var(--ref-color-ink-850);
  --surface-3: var(--ref-color-ink-800);
  --raised: var(--ref-color-ink-850);
  --text: var(--ref-color-ink-50);
  --text-2: var(--ref-color-ink-200);
  --text-muted: var(--ref-color-ink-300);
  --text-disabled: var(--ref-color-ink-500);
  --line: rgba(255, 255, 255, 0.1);
  --field-line: var(--ref-color-ink-450);
  --field-line-hover: var(--ref-color-ink-400);
  --on-accent: var(--ref-color-ink-950);
  --success: var(--ref-color-green-400);
  --success-rgb: 66, 190, 101;
  --warning: var(--ref-color-orange-400);
  --warning-rgb: 255, 158, 87;
  --danger: var(--ref-color-red-400);
  --danger-rgb: 255, 131, 137;
  --info: var(--ref-color-blue-400);
  --info-rgb: 141, 188, 255;
  --on-status: var(--ref-color-ink-950);
  --space-1: 4px;
  --space-4: 16px;
  --hit: 48px;
  --r-control: 12px;
  --dur-base: 240ms;
  --ease-standard: cubic-bezier(0.2, 0, 0, 1);
  --z-dialog: 700;
}
:root, [data-world="astra"] {
  --w-accent: var(--ref-color-violet-400);
  --w-accent-rgb: 157, 127, 255;
  --w-accent-hover: var(--ref-color-violet-300);
  --w-accent-active: var(--ref-color-violet-500);
  --ring: var(--w-accent);
}
[data-world="higher-self"] {
  --w-accent: var(--ref-color-cyan-400);
  --w-accent-rgb: 111, 226, 255;
  --w-accent-hover: var(--ref-color-cyan-300);
  --w-accent-active: var(--ref-color-cyan-500);
  --ring: var(--w-accent);
}
[data-world="brotherhood"] {
  --w-accent: var(--ref-color-gold-400);
  --w-accent-rgb: 232, 184, 75;
  --w-accent-hover: var(--ref-color-gold-300);
  --w-accent-active: var(--ref-color-gold-500);
  --ring: var(--w-accent);
}
```

Real output (`--tailwind` mode), which is `theme-inline.css` in §3.2:

```css
@theme inline {
  --color-bg: var(--bg);
  --color-surface-1: var(--surface-1);
  --color-surface-2: var(--surface-2);
  --color-surface-3: var(--surface-3);
  --color-raised: var(--raised);
  --color-text: var(--text);
  --color-text-2: var(--text-2);
  --color-text-muted: var(--text-muted);
  --color-text-disabled: var(--text-disabled);
  --color-line: var(--line);
  --color-field-line: var(--field-line);
  --color-field-line-hover: var(--field-line-hover);
  --color-on-accent: var(--on-accent);
  --color-success: var(--success);
  --color-warning: var(--warning);
  --color-danger: var(--danger);
  --color-info: var(--info);
  --color-on-status: var(--on-status);
  --color-w-accent: var(--w-accent);
  --color-w-accent-hover: var(--w-accent-hover);
  --color-w-accent-active: var(--w-accent-active);
  --color-ring: var(--ring);
}
```

Utilities then read `bg-surface-1 text-text-muted border-field-line bg-w-accent text-on-accent`. Because the bridge is `inline`, `bg-w-accent` compiles to `background: var(--w-accent)` and re-tints under `[data-world]` (`tailwind-v4.md`). `--color-ring` here and shadcn's `--color-ring: var(--ring)` in §3.2 are the same line; keep one.

Wire-up: the CSS output is `tokens.css`, committed into Alt. Ego `www/` (no runtime tool; `style-dictionary` stays out of the shipped app, `design-tokens.md`) and imported by the Next apps. Style Dictionary 5.7.0 is the heavier alternative when Swift/Android outputs are needed; its config in `design-tokens.md` is still UNVERIFIED (not run).

---

## 4. Rules

1. **Two inputs.** A surface's theme is the shared neutral ladder plus one `--w-accent` (+ its `-rgb`, hover, active). Adding anything per world means adding it to every world block, or it isn't a world token (`design-tokens.md` rule 5).
2. **Text on any accent or status fill is `#0B0B12`.** White fails on all seven fills (1.50–3.04:1).
3. **Three border jobs, three tokens.** `--line` decorates; `--field-line` identifies a control (≥ 3.24:1 everywhere); `--ring` marks focus.
4. **State is never a tint alone.** Soft tints measure 1.25–1.48:1 against their surface. Selected = tint + 3px bar (or check icon); status = tint + icon + word; focus = 2px outline.
5. **Selected labels stay `--text`.** Accent text on its own tint fails in Astra on surface-2 (4.34).
6. **The ring is an `outline`, 2px, offset 2px, in `--ring`, written with the `:focus` pair.** Inset on an accent fill → `--on-accent`, 3px.
7. **`data-world` lives on `<html>`.** Sections that show another world rely on the dependents rule; nothing aliases `--w-accent` in a `:root`-only rule.
8. **The iOS 15.0 path is hex + `rgba(var(--x-rgb), a)`.** Modern color syntax only behind a JS-set `<html>` class, and only in a block whose absence changes nothing visible.
9. **Status hues stay clear of world hues.** Warning is orange (h 55), not Carbon's yellow (h 90, 5° from gold). Info, success, danger are fixed across worlds.
10. **Depth on dark = lighter surface, then hairline, then shadow.** Overlays use `--raised` (= surface-2) so they always out-light a card.
11. **Layered UI uses the z ladder tokens** on the fallback path; popups opened inside a fallback dialog stay its descendants.
12. **A new color is measured before it ships.** Re-run the §8 script; record the ratio next to the token. Stripe's 5-level distance rule is the unit test for any generated scale (`stripe.md`).

## 5. Theme audit checklist (12 items)

Run on any screen, in each world (toggle `data-world` on `<html>`), at 390px, from the stylesheet colors (not screenshots, `accessibility.md` §3c step 6).

1. **No literal hue in a world-scoped rule.** Grep the component CSS for `#9D7FFF|#6FE2FF|#E8B84B|157, ?127|111, ?226|232, ?184` outside the token file. A hit is the defect `principles.md` (2026-08-30) found twelve of.
2. **No `--ref-` in components.** `grep -- '--ref-'` over component CSS returns nothing.
3. **Nothing white on an accent, danger, warning, success or info fill.** Grep `color:\s*(#fff|#ffffff|white)` near those backgrounds; shadcn `text-white` on destructive.
4. **Every control edge is `--field-line` (or stronger).** No `--line`, `#2A2A38`, `rgba(255,255,255,.1x)` or Radix step 7 as the only boundary of an input, select, checkbox, track or outline button.
5. **Focus: no bare `:focus-visible` ring rule** (grep `focus-visible\s*\{` and confirm the `:focus` pair or the `@supports not selector(:focus-visible)` block). Ring is `outline`, ≥ 2px, full-strength `--ring` (no `/50`), never on `::before`.
6. **Inset rings on accent fills use `--on-accent`.** Check tabs, segmented controls and date cells that fill with the accent.
7. **Selected / current / checked states carry a non-tint cue** (bar, outline, icon or text) and the label is `--text`, not accent-on-tint.
8. **Status uses icon + word + the token**, with `--on-status` text on fills; no hex outside the token file.
9. **World switch re-tints everything.** With `data-world` on `<html>`, switch all three worlds: every accent surface changes (tab bar included: `principles.md` found `.mobile-tab.active` hardcoded). For any section with its own `data-world`, its ring, primary button and selection follow the section, not the page.
10. **iOS 15.0 static path is clean.** The base stylesheet has no `oklch(`, `color-mix(`, `from var(`, `@layer`, `:has(`, nesting `&`, or `light-dark(` outside a block gated by an `html.has-*` class. `recipes/run.mjs --floor` green.
11. **Elevation reads without shadows.** Emulate forced colors (`page.emulateMedia({ forcedColors: 'active' })`, `accessibility.md` §3e): overlays still have an edge, selected rows still show (outline fallback), focus is `Highlight`.
12. **Z-index uses the ladder tokens** on the fallback path (no `1000`, no `2147483000`, no `9999` literals), and a menu opened inside a fallback dialog renders above it.

## 6. What not to do

| Don't | Why (measured or cited) | Do instead |
|---|---|---|
| White text on a world accent | 3.04 / 1.50 / 1.84:1 | `--on-accent` `#0B0B12` (6.46 / 13.07 / 10.64) |
| Radix step 7 (or any hairline) as an input border or focus ring | step 7 2.5–2.7:1 (`radix-colors.md`); `--line` 1.26–1.37 | `--field-line` (3.24–4.25) or step 8 |
| Focus ring on `::before` / a child | the harness's 2.4.7 check reads the focused element and two wrapper levels (CONTRACT); pseudo-elements don't render on `<input>` | `outline` on the element, or a control-sized `:focus-within` wrapper |
| A ring rule written only with `:focus-visible` | no ring at all on iOS 15.0–15.3 (`platform-css.md`) | `:focus` ring + `:focus:not(:focus-visible){outline:none}` |
| Relative color gated by `@supports (color: oklch(0 0 0))` | passes on iOS 15.4–17.x, where `oklch(from …)` is invalid, so the block enables broken declarations (`platform-css.md` Gotcha 4) | gate on `oklch(from red l c h)` itself, via a JS-set `html.has-rcs` |
| `@supports` alone for any modern-color block | the harness's `--floor` patches only JS `CSS.supports` (CONTRACT) | the JS class |
| `var(--w-accent)` aliased in a `:root`-only rule | freezes at `<html>`; a nested `data-world` section keeps the page's world (`design-tokens.md`) | dependents rule `:root, [data-world] { … }` |
| Tint-only selected or focus state | 1.25–1.48:1 | tint + 3px inset bar |
| shadcn `ring-ring/50`, `text-white` destructive, default dark `--input` | 2.42 / 2.37 / 1.50:1 | §3.2 table |
| Carbon yellow `#F1C21B` for warning | 5° from Brotherhood gold | `#FF9E57` |
| Open Props shadows on an always-dark UI without setting `--shadow-color`/`--shadow-strength` | they flip only under `prefers-color-scheme: dark` (`open-props.md`) | set both on `:root`, or use this file's `rgba()` shadows |
| `@layer`-wrapped theme CSS in Alt. Ego | dropped whole on iOS 15.0–15.3 (`platform-css.md`) | unlayered, source-ordered |

## 7. Recipe drift (fix on next touch; this file doesn't edit recipes)

| Token | Canonical | Seen in recipes |
|---|---|---|
| `data-world` values | `astra`, `higher-self`, `brotherhood` on `<html>` | `higher` ×11, `higher-self` ×4, `brother` ×6, `brotherhood` ×9; `navigation.html` on `<body>` |
| surface-1 / raised | `#14141F` / `#1C1C29` | `#15151F`, `#16161F`, `#17161F`, `#171625`, `#14131C`; dialog surface-2 `#211F33` (field-line on it 3.48, still passes) |
| text / muted | `#ECECF4` / `#A3A3B8` | `#ECEAF6`, `#EDEBF5`; `#A9A6BF`, `#A9A9B8`, `#A7A3BD`, `#A9A6BD` |
| hairline | `rgba(255,255,255,.10)` | `.12`, `.14`, `#2A2A38`, `#2A2A3A` (decorative only in every case) |
| danger | `#FF8389` | `#FF6B7A` (dialog), `#FF8F8F` (form) |
| ring width | 2px | 3px in `form.html`, `feedback-states.html` |
| bare `:focus-visible` | never | `sheet`, `menu`, `combobox`, `select` (`accessibility.md` finding 4) |

## 8. Measurement log

Method: WCAG 2.x relative luminance and `(L1+.05)/(L2+.05)`, the same formula as `radix-colors.md` and `accessibility.md`. Alpha tokens are composited over the named surface first, the way a browser paints them: `over = (fg, a, bg) => fg*a + bg*(1-a)` per sRGB channel, rounded. OKLCH derivations use `radix-colors.md`'s converter, gamut-mapped by lowering chroma. Script: `theme-measure.mjs` (scratchpad, not in the repo; it is `radix-colors.md`'s generator plus `over()`). Output, verbatim:

```
== 1. NEUTRAL LADDER: text tokens on every surface
--text on --bg                                             #ECECF4 on #0B0B12   16.69
--text on --s1                                             #ECECF4 on #14141F   15.55
--text on --s2                                             #ECECF4 on #1C1C29   14.33
--text on --s3                                             #ECECF4 on #25253A   12.73
--text2 on --bg                                            #C4C4D4 on #0B0B12   11.39
--text2 on --s1                                            #C4C4D4 on #14141F   10.61
--text2 on --s2                                            #C4C4D4 on #1C1C29    9.77
--text2 on --s3                                            #C4C4D4 on #25253A    8.68
--muted on --bg                                            #A3A3B8 on #0B0B12    7.93
--muted on --s1                                            #A3A3B8 on #14141F    7.38
--muted on --s2                                            #A3A3B8 on #1C1C29    6.80
--muted on --s3                                            #A3A3B8 on #25253A    6.04
--disabled on --bg                                         #6B6B80 on #0B0B12    3.77
--disabled on --s1                                         #6B6B80 on #14141F    3.51
--disabled on --s2                                         #6B6B80 on #1C1C29    3.24
--disabled on --s3                                         #6B6B80 on #25253A    2.88

== 2. BORDERS
--line rgba(255,255,255,.10) composited on --bg (=#23232A) vs bg #23232A on #0B0B12    1.26
--line rgba(255,255,255,.10) composited on --s1 (=#2C2C35) vs s1 #2C2C35 on #14141F    1.32
--line rgba(255,255,255,.10) composited on --s2 (=#33333E) vs s2 #33333E on #1C1C29    1.35
--line rgba(255,255,255,.10) composited on --s3 (=#3B3B4E) vs s3 #3B3B4E on #25253A    1.37
--field-line #73738B vs --bg                               #73738B on #0B0B12    4.25
--field-line #73738B vs --s1                               #73738B on #14141F    3.96
--field-line #73738B vs --s2                               #73738B on #1C1C29    3.65
--field-line #73738B vs --s3                               #73738B on #25253A    3.24
--field-line-hover #8C8CA3 vs --bg                         #8C8CA3 on #0B0B12    5.97
--field-line-hover #8C8CA3 vs --s1                         #8C8CA3 on #14141F    5.56
--field-line-hover #8C8CA3 vs --s2                         #8C8CA3 on #1C1C29    5.13
--field-line-hover #8C8CA3 vs --s3                         #8C8CA3 on #25253A    4.55
surface step: --s1 vs --bg (lightness only, decorative)    #14141F on #0B0B12    1.07
surface step: --s2 vs --s1                                 #1C1C29 on #14141F    1.09
surface step: --s3 vs --s2                                 #25253A on #1C1C29    1.13

== 3. WORLD ACCENTS (static derivations: hover L+.03, active L-.05, same C,h; gamut-mapped by lowering C)
-- astra: #9D7FFF = oklch(0.683 0.183 291.6)  hover #A58DFF  active #8E6FEE  rgb(157, 127, 255)
  on-accent #0B0B12 on accent                              #0B0B12 on #9D7FFF    6.46
  on-accent on hover                                       #0B0B12 on #A58DFF    7.33
  on-accent on active                                      #0B0B12 on #8E6FEE    5.28
  white on accent (forbidden)                              #FFFFFF on #9D7FFF    3.04
  accent as ring/text vs --bg                              #9D7FFF on #0B0B12    6.46
  accent as ring/text vs --s1                              #9D7FFF on #14141F    6.01
  accent as ring/text vs --s2                              #9D7FFF on #1C1C29    5.54
  accent as ring/text vs --s3                              #9D7FFF on #25253A    4.92
  soft rgba(accent,.16) over --s1 = #2A2543
    soft tint vs --s1 (as the ONLY indicator)              #2A2543 on #14141F    1.26
    --text on soft                                         #ECECF4 on #2A2543   12.38
    --muted on soft                                        #A3A3B8 on #2A2543    5.88
    accent text on soft                                    #9D7FFF on #2A2543    4.79
  soft rgba(accent,.16) over --s2 = #312C4B
    soft tint vs --s2 (as the ONLY indicator)              #312C4B on #1C1C29    1.28
    --text on soft                                         #ECECF4 on #312C4B   11.22
    --muted on soft                                        #A3A3B8 on #312C4B    5.33
    accent text on soft                                    #9D7FFF on #312C4B    4.34
  shadcn ring/50: accent 50% over bg (=#544589) vs bg      #544589 on #0B0B12    2.42
-- higher-self: #6FE2FF = oklch(0.856 0.111 216.6)  hover #96E8FE  active #5DD1EE  rgb(111, 226, 255)
  on-accent #0B0B12 on accent                              #0B0B12 on #6FE2FF   13.07
  on-accent on hover                                       #0B0B12 on #96E8FE   14.26
  on-accent on active                                      #0B0B12 on #5DD1EE   11.04
  white on accent (forbidden)                              #FFFFFF on #6FE2FF    1.50
  accent as ring/text vs --bg                              #6FE2FF on #0B0B12   13.07
  accent as ring/text vs --s1                              #6FE2FF on #14141F   12.18
  accent as ring/text vs --s2                              #6FE2FF on #1C1C29   11.22
  accent as ring/text vs --s3                              #6FE2FF on #25253A    9.97
  soft rgba(accent,.16) over --s1 = #233543
    soft tint vs --s1 (as the ONLY indicator)              #233543 on #14141F    1.45
    --text on soft                                         #ECECF4 on #233543   10.75
    --muted on soft                                        #A3A3B8 on #233543    5.11
    accent text on soft                                    #6FE2FF on #233543    8.42
  soft rgba(accent,.16) over --s2 = #293C4B
    soft tint vs --s2 (as the ONLY indicator)              #293C4B on #1C1C29    1.48
    --text on soft                                         #ECECF4 on #293C4B    9.70
    --muted on soft                                        #A3A3B8 on #293C4B    4.61
    accent text on soft                                    #6FE2FF on #293C4B    7.60
  shadcn ring/50: accent 50% over bg (=#3D7789) vs bg      #3D7789 on #0B0B12    3.92
-- brotherhood: #E8B84B = oklch(0.806 0.136 84.7)  hover #F2C256  active #D7A838  rgb(232, 184, 75)
  on-accent #0B0B12 on accent                              #0B0B12 on #E8B84B   10.64
  on-accent on hover                                       #0B0B12 on #F2C256   11.79
  on-accent on active                                      #0B0B12 on #D7A838    8.92
  white on accent (forbidden)                              #FFFFFF on #E8B84B    1.84
  accent as ring/text vs --bg                              #E8B84B on #0B0B12   10.64
  accent as ring/text vs --s1                              #E8B84B on #14141F    9.91
  accent as ring/text vs --s2                              #E8B84B on #1C1C29    9.13
  accent as ring/text vs --s3                              #E8B84B on #25253A    8.11
  soft rgba(accent,.16) over --s1 = #362E26
    soft tint vs --s1 (as the ONLY indicator)              #362E26 on #14141F    1.37
    --text on soft                                         #ECECF4 on #362E26   11.34
    --muted on soft                                        #A3A3B8 on #362E26    5.39
    accent text on soft                                    #E8B84B on #362E26    7.23
  soft rgba(accent,.16) over --s2 = #3D352E
    soft tint vs --s2 (as the ONLY indicator)              #3D352E on #1C1C29    1.40
    --text on soft                                         #ECECF4 on #3D352E   10.23
    --muted on soft                                        #A3A3B8 on #3D352E    4.86
    accent text on soft                                    #E8B84B on #3D352E    6.52
  shadcn ring/50: accent 50% over bg (=#7A622F) vs bg      #7A622F on #0B0B12    3.38

== 4. STATUS (fixed, world-independent). tint = rgba(status,.14) over --s1
-- success: #42BE65 = oklch(0.712 0.168 149.3)
  success as text/icon vs --bg                             #42BE65 on #0B0B12    8.20
  success as text/icon vs --s1                             #42BE65 on #14141F    7.64
  success as text/icon vs --s2                             #42BE65 on #1C1C29    7.04
  on-color #0B0B12 on success fill                         #0B0B12 on #42BE65    8.20
  white on success fill                                    #FFFFFF on #42BE65    2.39
  tint over --s1 = #1A2C29
    success text on its tint                               #42BE65 on #1A2C29    6.12
    --text on its tint                                     #ECECF4 on #1A2C29   12.44
    tint vs --s1 (decorative)                              #1A2C29 on #14141F    1.25
-- warning: #FF9E57 = oklch(0.785 0.144 54.9)
  warning as text/icon vs --bg                             #FF9E57 on #0B0B12    9.60
  warning as text/icon vs --s1                             #FF9E57 on #14141F    8.94
  warning as text/icon vs --s2                             #FF9E57 on #1C1C29    8.24
  on-color #0B0B12 on warning fill                         #0B0B12 on #FF9E57    9.60
  white on warning fill                                    #FFFFFF on #FF9E57    2.04
  tint over --s1 = #352727
    warning text on its tint                               #FF9E57 on #352727    6.99
    --text on its tint                                     #ECECF4 on #352727   12.15
    tint vs --s1 (decorative)                              #352727 on #14141F    1.28
-- danger: #FF8389 = oklch(0.751 0.151 18.4)
  danger as text/icon vs --bg                              #FF8389 on #0B0B12    8.27
  danger as text/icon vs --s1                              #FF8389 on #14141F    7.71
  danger as text/icon vs --s2                              #FF8389 on #1C1C29    7.10
  on-color #0B0B12 on danger fill                          #0B0B12 on #FF8389    8.27
  white on danger fill                                     #FFFFFF on #FF8389    2.37
  tint over --s1 = #35242E
    danger text on its tint                                #FF8389 on #35242E    6.14
    --text on its tint                                     #ECECF4 on #35242E   12.38
    tint vs --s1 (decorative)                              #35242E on #14141F    1.26
-- info: #8DBCFF = oklch(0.788 0.108 257.3)
  info as text/icon vs --bg                                #8DBCFF on #0B0B12   10.06
  info as text/icon vs --s1                                #8DBCFF on #14141F    9.37
  info as text/icon vs --s2                                #8DBCFF on #1C1C29    8.63
  on-color #0B0B12 on info fill                            #0B0B12 on #8DBCFF   10.06
  white on info fill                                       #FFFFFF on #8DBCFF    1.95
  tint over --s1 = #252C3E
    info text on its tint                                  #8DBCFF on #252C3E    7.14
    --text on its tint                                     #ECECF4 on #252C3E   11.85
    tint vs --s1 (decorative)                              #252C3E on #14141F    1.31
-- warning(carbon #F1C21B): #F1C21B = oklch(0.832 0.166 90.4)
  warning(carbon #F1C21B) as text/icon vs --bg             #F1C21B on #0B0B12   11.65
  warning(carbon #F1C21B) as text/icon vs --s1             #F1C21B on #14141F   10.85
  warning(carbon #F1C21B) as text/icon vs --s2             #F1C21B on #1C1C29   10.00
  on-color #0B0B12 on warning(carbon #F1C21B) fill         #0B0B12 on #F1C21B   11.65
  white on warning(carbon #F1C21B) fill                    #FFFFFF on #F1C21B    1.68
  tint over --s1 = #332C1E
    warning(carbon #F1C21B) text on its tint               #F1C21B on #332C1E    8.21
    --text on its tint                                     #ECECF4 on #332C1E   11.76
    tint vs --s1 (decorative)                              #332C1E on #14141F    1.32
-- info(carbon #4589FF): #4589FF = oklch(0.647 0.189 260.6)
  info(carbon #4589FF) as text/icon vs --bg                #4589FF on #0B0B12    5.86
  info(carbon #4589FF) as text/icon vs --s1                #4589FF on #14141F    5.46
  info(carbon #4589FF) as text/icon vs --s2                #4589FF on #1C1C29    5.03
  on-color #0B0B12 on info(carbon #4589FF) fill            #0B0B12 on #4589FF    5.86
  white on info(carbon #4589FF) fill                       #FFFFFF on #4589FF    3.35
  tint over --s1 = #1B243E
    info(carbon #4589FF) text on its tint                  #4589FF on #1B243E    4.59
    --text on its tint                                     #ECECF4 on #1B243E   13.06
    tint vs --s1 (decorative)                              #1B243E on #14141F    1.19
-- danger(dialog #FF6B7A): #FF6B7A = oklch(0.715 0.180 16.8)
  danger(dialog #FF6B7A) as text/icon vs --bg              #FF6B7A on #0B0B12    7.13
  danger(dialog #FF6B7A) as text/icon vs --s1              #FF6B7A on #14141F    6.64
  danger(dialog #FF6B7A) as text/icon vs --s2              #FF6B7A on #1C1C29    6.12
  on-color #0B0B12 on danger(dialog #FF6B7A) fill          #0B0B12 on #FF6B7A    7.13
  white on danger(dialog #FF6B7A) fill                     #FFFFFF on #FF6B7A    2.75
  tint over --s1 = #35202C
    danger(dialog #FF6B7A) text on its tint                #FF6B7A on #35202C    5.48
    --text on its tint                                     #ECECF4 on #35202C   12.82
    tint vs --s1 (decorative)                              #35202C on #14141F    1.21

-- hue separation (OKLCH h): accents astra 292, higher-self 217, brotherhood 85 | status success 149, warning 55, danger 18, info 257, warning(carbon #F1C21B) 90, info(carbon #4589FF) 261, danger(dialog #FF6B7A) 17

== 5. SHADCN DEFAULTS vs THIS THEME
shadcn dark --input oklch(1 0 0/15%) over bg (=#303036) vs bg #303036 on #0B0B12    1.50
shadcn dark --border 10% white over s1 vs s1               #2C2C35 on #14141F    1.32
dark:bg-input/30 with --input=#73738B over bg (=#2A2A36): --text on it #ECECF4 on #2A2A36   12.05
  --muted (placeholder) on it                              #A3A3B8 on #2A2A36    5.72
  --field-line vs that fill                                #73738B on #2A2A36    3.07
white on --danger #FF8389 (shadcn destructive text-white)  #FFFFFF on #FF8389    2.37

== 6. RECIPE DRIFT VALUES (for the drift table)
--field-line vs #171625 dialog surface                     #73738B on #171625    3.87
--field-line vs #211F33 dialog surface-2                   #73738B on #211F33    3.48
--field-line vs #16161F sheet/menu                         #73738B on #16161F    3.90
--field-line vs #15151F select                             #73738B on #15151F    3.93
--field-line vs #14131C feedback                           #73738B on #14131C    4.00
#2A2A38 hairline vs bg                                     #2A2A38 on #0B0B12    1.39
rgba(255,255,255,.14) over bg                              #2D2D33 on #0B0B12    1.43
```

(The script's section 7, DTCG `components` arrays, is already inlined in §3.4. In the log, `--muted`/`--disabled` are the script's labels for `--text-muted`/`--text-disabled`.) Cross-checks against earlier measurements: `#0B0B12` on the accents (6.46 / 13.07 / 10.64), white on the accents (3.04 / 1.50 / 1.84), `--text` on bg (16.69), `--muted` on bg/s2 (7.93 / 6.80) and `--field-line` on bg (4.25) all match `radix-colors.md`, `accessibility.md` and CONTRACT exactly.

## UNVERIFIED in this file

1. Production Alt. Ego's `data-world` value vocabulary and the presence of `--w-accent-rgb` beyond what `principles.md` states (source not in the repo).
2. ~~The in-app display face~~ Resolved 2026-10-18: Fraunces display, Michroma brand (Kenneth, pending PRISM confirmation). Still open: whether Fraunces and Inter Tight are bundled in `www/` (offline Capacitor app: no web fonts).
3. The resolves-where-declared rule and the dependents fix, as browser behavior: spec reasoning, not executed this session (one harness step would prove it).
4. How WebKit/Chromium map the out-of-sRGB relative-color hover for Higher-Self (§3.1b).
5. `@media (hover: hover)` engine versions (carried from `motion.md`).
6. Space-separated `hsl(H S% L% / a)` on iOS 15.0 (only relevant if Open Props is imported).
7. Brand accents for the Auctus portal, PropSignal and Wall Street OS (not in the KB).
8. The Tailwind build output of §3.2 (not compiled); the `--ease-*` self-reference note is reasoning from `tailwind-v4.md`, not a build.
9. APCA was not run; all ratios are WCAG 2.x (the conformance math, `accessibility.md` §4).

## Sources

No URLs fetched this session (budget unused; no contradiction needed one).

Repo files read in full: `areas/learning/ui-libraries/CONTRACT.md`; `areas/learning/altego-ui/principles.md`; under `.claude/skills/ui-libraries/`: `references/radix-colors.md`, `design-tokens.md`, `platform-css.md`, `tailwind-v4.md`, `stripe.md`, `linear.md`; `systems/density-and-type.md`, `motion.md`, `accessibility.md`, `ios-floor.md`. Read in part (grep or sections): `references/shadcn.md` (token table, bridge, components), `open-props.md` (shadow and naming lines), `carbon.md` (support colors); `patterns/{dialog,menu,sheet,combobox,select,command-palette,toast,tooltip,toggles,slider}.md` (z-index, shadow, scrim rows); the `:root` blocks and `data-world` rules of `recipes/{dialog,toggles,form,navigation,select,feedback-states,toast,sheet}.html`, plus `data-world` selectors and focus rules grepped across all 21 recipes. Memory file `project_altego_brand_v1.md` (font choice, 2026-10-06).

Computed this session (Node 24.13.1, scratchpad, outside the repo): `theme-measure.mjs` (every ratio above), `theme.tokens.json` + `tokens-to-css.mjs` (the §3.4 outputs, CSS and `--tailwind` modes; JSON parse-checked).
