# Alt. Ego tokens v1: the four-screen pass (A14)

PRISM, 2026-10-18, for **stark (build) and ultron (gate)** via ANVIL.
- **Kenneth's order:** this pass goes ahead of account deletion (decided 10-18).
- **Spec origin:** the Taste Director (`os/altego/csuite/advisory/2026-10-17-memo.md`).
- **Colors:** ratified (violet / cyan / gold, 08-30; brand system 10-15).
- **Scope, four screens only:** the **Origin Card** (canvas), **#entry**, **#assessment** (the intake question), **#reveal**. The worlds and settings wait for the full App Store pass.
- **The measuring stick:** `node os/altego/brand-system/token-audit.mjs <base>`. It reads computed styles of everything visible on each screen. A grep can't stand in for it, because tokens resolve at runtime.

## 1. Baseline (audit run 10-18 on `feat/landing-simple` @ `605a5a0`, 390×844)

| Screen | Over the bar |
|---|---|
| **#entry** | Glow on `button.begin-btn` (`0 0 40px` violet). Off-palette: `#8E8FAB`, `#EDEAF7`, `#14162E@0.4`. |
| **#assessment** | 3 text nodes at **8px** (the `·` separators). Off-palette: `#2A2D45@0.7`, `#8E8FAB@0.95`, `#EDEAF7`. |
| **#reveal** | 4 text nodes at **11px**: the card theme picker labels "Ink / Paper / Glow". **2 blur materials**: `blur(14px) saturate(1.15)` and `blur(20px)`. **3 glows**: `.reveal-plate` (`0 0 90px -30px`), `#origin-share-btn` and `.btn-primary` (`0 0 40px`). Off-palette: `#EDEAF7`, `#EDEAF7@0.72`, `#2A2D45@0.34`, `#0E0F2A@0.42`, `#8E8FAB`, `#14162E@0.4`, `#050510`. |

Already within the bars: font-size counts (2 / 3 / 7), radii (≤3), and no ✦ glyphs on these screens. The 10 ✦ in the file sit elsewhere (lines ~14164-14862) and belong to the full pass.

Source lines on the deploy branch:
- `.begin-btn` L212
- `.reveal-plate` L657
- `.origin-share-btn` L825
- `.btn-primary` L859
- the `:root` palette L71-86

## 2. The tokens

Add this to the existing `:root` (L71) and migrate the four screens onto it. Don't rename the world-accent block (L103-107): `--w-accent` stays the single source for world hue.

```css
:root {
  /* Surfaces: brand Ink and two steps up. Replaces void/abyss/obsidian/graphite. */
  --bg: #0B0A12;
  --surface-1: #13111E;
  --surface-2: #1B1830;
  --line: rgba(242, 239, 250, 0.12);
  --line-strong: rgba(242, 239, 250, 0.22);

  /* Text: brand Paper at three emphasis levels. Replaces pearl/fog/starlight. */
  --fg: #F2EFFA;
  --fg-2: rgba(242, 239, 250, 0.72);
  --fg-3: rgba(242, 239, 250, 0.56);   /* about 5.6:1 on --bg, the floor for body text */

  /* Accents (ratified). Gold once per screen. */
  --violet: #9D7FFF;  --violet-deep: #6B4FE8;  --cyan: #6FE2FF;
  --gold: #E8B84B;    --gold-on-paper: #7E5E17;   /* 5.29:1 on paper (brand-system/src/contrast.json) */

  /* Type: 7 sizes, nothing under 12px. */
  --t-xs: 12px;  --t-sm: 14px;  --t-md: 16px;  --t-lg: 20px;
  --t-xl: 28px;  --t-2xl: 40px; --t-3xl: 56px;

  /* Radius: 3 values. 50% stays allowed for true circles (avatars, dots). */
  --r-sm: 6px;  --r-md: 16px;  --r-pill: 999px;

  /* One material, for chrome only (tab bar, app bar, modal sheet). */
  --glass-bg: rgba(19, 17, 30, 0.72);
  --glass-blur: blur(16px) saturate(1.15);

  /* Elevation replaces glow. No `0 0 Npx` decorative shadows anywhere. */
  --shadow-1: 0 1px 0 rgba(242, 239, 250, 0.04) inset, 0 8px 24px rgba(0, 0, 0, 0.32);
  --shadow-2: 0 16px 48px rgba(0, 0, 0, 0.45);
  --focus-ring: 0 0 0 3px rgba(157, 127, 255, 0.55);  /* a11y focus only, never decoration */

  /* Motion: keep the existing ease, reduce-motion respected. */
  --ease: cubic-bezier(.22, .61, .36, 1);
  --dur-1: 160ms; --dur-2: 240ms; --dur-3: 400ms;
}
```

## 3. Legacy → token map (search-and-replace on the four screens' rules)

| Legacy | Value | → Token | Note |
|---|---|---|---|
| `--void` | `#050510` | `--bg` | Base black moves to brand Ink. Re-check every gradient that fades to void. |
| `--abyss` | `#0A0A1F` | `--bg` | |
| `--obsidian` | `#0E0F2A` | `--surface-1` | |
| `--graphite` | `#14162E` | `--surface-2` | |
| `--astral` | `#2A2D45` | `--line-strong` (borders) or `--surface-2` (fills) | Decide per use |
| `--pearl` / `--brand-pearl` | `#EDEAF7` | `--fg` | |
| `--fog` | `#8E8FAB` | `--fg-3` | Muted text |
| `--starlight` | `#FFFFFF` | `--fg` | No pure white |
| `--magenta` | `#C77DFF` | retire | Not a ratified hue |
| `#7dffaa` (module_proof, L12998 / L17756) | green | `--cyan` or `--gold` | Off-palette. Worlds pass, not these four screens |
| font sizes 7-11px | | `--t-xs` (12px) | Accessibility floor. The 8px `·` separators become spacing, not glyphs. |
| 13px | | `--t-sm` | |
| 15-17px | | `--t-md` | |
| 18-22px | | `--t-lg` | |
| 24-30px | | `--t-xl` | |
| 32-40px | | `--t-2xl` | |
| clamp(…, 120px) displays | | `--t-3xl` max on app screens | |
| radius 2/3/4/6/7px | | `--r-sm` | |
| radius 8/10/12/14/16px | | `--r-md` | |
| radius 100px / 999px | | `--r-pill` | |
| any `backdrop-filter` | | `--glass-blur` on chrome only. Content cards go opaque `--surface-1`. | |
| `box-shadow: 0 0 Npx …` | | `--shadow-1` (cards) / `--shadow-2` (sheets) / nothing (buttons) | |

## 4. Per-screen fixes (from the baseline)

- **#entry:** `.begin-btn` loses its glow and takes `--r-pill` + a solid fill. Muted text → `--fg-3`, surfaces → tokens.
- **#assessment:** the `·` separators at 8px become a 12px gap or a `--line` divider, not a glyph. Colors → tokens.
- **#reveal:**
  - `.reveal-plate` drops its glow for `--shadow-2`.
  - `#origin-share-btn` and `.btn-primary` drop their glow.
  - Theme picker labels go from 11px to `--t-xs`.
  - One blur material only. The plate goes opaque `--surface-1`.
- **Origin Card (canvas, `ORIGIN_THEMES` L11457-11465 and the draw code L11624-11760):**
  - `paper.accent: '#B8862A'` → `'#7E5E17'`. The old value was never measured for contrast.
  - The `glow` theme's radial gradient (L11633: violet 0.34 → cyan 0.10) → a single violet vignette at ≤ 0.18, or retire the theme. The Taste Director: the card is the shared artifact, so every share advertises it.
  - `halo` `shadowBlur 22` (L11683) **stays**. It's functional (legibility over the sigil), not decoration.
  - Card fonts: see D1.

## 5. D1, the display face: DECIDED 10-18, KEEP FRAUNCES

Kenneth: "keep it fraunces". `--display` stays Fraunces on the reveal and the Origin Card headline and essence. Don't swap faces in this pass. The token pass systematizes size, color, radius, blur and glow only. What follows is the record of the options he weighed.

The app's `--display` is **Fraunces**: the reveal's "The Creator", the card headline and essence (L11730/L11736). The brand system (10-15) flags Fraunces as Auctus's display serif, which is a cross-brand leak. Generic AI-made UI also overuses it.

| Option | Effect |
|---|---|
| **Keep Fraunces (default if unanswered)** | No visual change on the reveal. This pass only systematizes. |
| Inter Tight 500 | Matches the deck and landing hero. Cleaner and more modern. Loses the editorial feel of "The Creator". |
| Michroma caps | Strongest brand tie (it's the wordmark face). Too wide for long archetype lines. Eyebrows only. |

PRISM's recommendation: **Inter Tight 500 for app headings, Michroma for eyebrows**, with Fraunces kept only if Kenneth loves the reveal as it is. It's his call, because he curated the reveal (MEMORY: show keep/cut before simplifying curated work).

## 6. Acceptance (run before ultron's gate)

```
node os/altego/brand-system/token-audit.mjs http://127.0.0.1:<port>
```

It must print **PASS** on all three screens:
- ≤ 7 font sizes
- 0 text under 12px
- ≤ 3 radii (circles exempt)
- ≤ 1 blur material
- 0 glows
- 0 ✦
- 0 off-palette colors

Then a **real-phone look** (iPhone + Android) at the four screens. Desktop can't stand in for mobile (`webview-ui`). Playwright WebKit on Windows renders variable fonts wrong.
