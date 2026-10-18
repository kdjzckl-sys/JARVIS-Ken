# Systems: density and type (sizing)

> Verified 2026-10-18 · synthesis of 20+ references in this skill plus 4 fetches (WCAG 2.2 SC 2.5.8 and 2.5.5 Understanding pages, MDN BCD `clamp()` and `font-variant-numeric`) · layer: Systems (CONTRACT.md) · scope: control heights, touch targets, spacing, radii, type scales, density modes.

Every number below is either cited to a file in this skill (`references/<x>.md`, `patterns/<x>.md`), to `areas/learning/app-ui/principles.md`, or to a URL in Sources. Lines labeled **Choice** are Kenneth's scales, with the reason. **UNVERIFIED** means no source this session.

---

## 0. The answer in eight lines

1. **Base unit 4px.** Every spacing step and control height is a multiple of it: `--spacing: 0.25rem`, so `h-12` = 48px (`tailwind-v4.md`).
2. **Touch floor 48×48 CSS px** on anything a finger can reach. It is house policy, twice the WCAG AA minimum (24, SC 2.5.8) and 4px above WCAG AAA (44, SC 2.5.5).
3. **Control heights run 24 / 32 / 40 / 48 / 56 / 64.** That is Carbon's size ladder plus 56. Touch surfaces start at 48.
4. **Compact density shrinks the visible box, never the hit area.** A `::before` hit-extender keeps 48. Compact changes row height and padding. It does not change font size (Carbon keeps 14px cells at every row size; Linear's density comes from removing chrome).
5. **Touch never goes compact.** `@media (any-pointer: coarse)` forces comfortable whatever `data-density` says.
6. **Radius by role:** control 8–12, surface 16, overlay 20, pill 9999.
7. **Three type scales, one grammar.** Label line-height (one line, ~1.2–1.33) vs Copy line-height (wrapping text, ~1.45–1.6), tracking that tightens as size grows, `tabular-nums` on every number that changes.
8. **Inputs are at least 16px** (to stop iOS focus zoom: vendor-documented, not device-tested here). `clamp()` fluid type is fine on iOS 15.0, but only for display and headline sizes. Body text and controls stay fixed.

---

## 1. The sizing canon

### 1.1 Control heights (default visual height of a button or input)

| System | xs | sm | **default** | lg | xl | Other heights | Source |
|---|---|---|---|---|---|---|---|
| shadcn/ui | — | 32 | **36** (`h-9`) | — | — | input `h-9`, `text-base md:text-sm` | `shadcn.md` |
| HeroUI v3 | — | 36 mobile / 32 md+ | **40 mobile / 36 md+** | 44 / 40 | — | pill buttons, radius 24 at 40 | `heroui.md` |
| coss ui (Origin) | 28 / 24 | 32 / 28 | **36 mobile / 32 sm+** buttons; inputs **34 / 30** | 40 / 36 | 44 / 40 | **mobile is larger than desktop** | `origin-ui.md` |
| daisyUI 5 | 24 | 32 | **40** (`--size-field` .25rem × 10) | **48** | 56 | `--size-field: .3rem` puts the default at 48 | `daisyui.md` |
| Fluent 2 | — | icon-only 24 | **32** (5 + 20 lh + 5 + 2×1 border) | — | — | icon-only medium 32×32 | `fluent-2.md` |
| Carbon v11 | 24 | 32 | **40** (`md`) | **48** | 64 | `2xl` 80; **table default row is `lg` 48** | `carbon.md` |
| Material 3 | — | — | target **48×48dp** | — | — | tabs 48 (text) / 64 (icon+label); filled field 56 (UNVERIFIED in the file) | `material-3.md`, `patterns/tabs.md` |
| Mantine 9 | 30 | **36** (default `sm`) | 42 (`md`) | 50 | 60 | ActionIcon 18/22/**28**/34/44 | `mantine.md` |
| Konsta iOS | — | 28 | **34** @15px | **48** @17px | — | navbar 44, searchbar 44, FAB 44, list row 52 | `konsta-ui.md` |
| Konsta Material | — | 32 | **40** | **48** | — | navbar 64, searchbar 48, menu item 56 | `konsta-ui.md` |
| Pico 2.1.1 | — | — | **50** at a 16px root (24 lh + 2×12 pad + 2×1 border) | — | — | ~44 at a 14px root | `pico.md` |
| Web Awesome 3 | — | — | **43** at 16px (`2×0.75em + 1.2em`, rounded) | — | — | close button smaller (px UNVERIFIED) | `web-awesome.md` |
| Geist (recipe) | — | — | **40** desktop, 48 under `pointer: coarse` | — | — | self-authored recipe, not a published Geist value | `geist.md` |
| Raycast (recipe) | — | — | rows **48**; touch `⋯` 44 | — | — | navbar 58/76 INFERRED | `raycast.md` |
| Linear | — | — | not published | — | — | header 57 | `linear.md` |

**Finding.** Only daisyUI's `btn-lg`, Carbon's `lg`, Konsta's large button and Pico's default reach 48 or more. Every desktop-first kit defaults to 32–40. Adopting any of them means raising the default. That is part of adopting it, not a later fix (hub Step 3, rule 3).

### 1.2 Navigation and list geometry (phone)

| Element | iOS | Material | Source |
|---|---|---|---|
| Navbar row | 44 (+ ≥16 top pad) | 64 | `konsta-ui.md` |
| Large title row | 52 | 88 | `konsta-ui.md` |
| Tab bar | 48; icons + labels 64; floats 16 above the bottom safe area | 56; icons 80 | `konsta-ui.md` |
| Tab icon / label | 28×28 / 12px | 64×32 active pill | `konsta-ui.md` |
| List row | **52** min (derived: `py-3` + 28px title) | ~48–56 (UNVERIFIED) | `konsta-ui.md` |
| Group title | 32 | 48 | `konsta-ui.md` |
| Tabs (in-page tablist) | — | 48 text, 64 icon+label, indicator 3px | `patterns/tabs.md` |
| Sheet handle | — | 48dp target, pill ~40×5 | `patterns/sheet.md` |

### 1.3 Touch-target rules: WCAG vs platforms vs Kenneth

| Rule | Number | Level / owner | What it actually says | Source |
|---|---|---|---|---|
| **WCAG 2.2 SC 2.5.8 Target Size (Minimum)** | **24×24 CSS px** | **AA** | Exceptions: *Spacing* (an undersized target passes if a 24px-diameter circle centered on its bounding box intersects no other target or other circle), *Equivalent*, *Inline*, *User agent control*, *Essential*. The Understanding page advises "for important links/controls, consider aiming for the stricter 2.5.5." | fetched |
| **WCAG 2.2 SC 2.5.5 Target Size (Enhanced)** | **44×44 CSS px** | **AAA** | Exceptions: Equivalent, Inline, User agent control, Essential. **No spacing exception.** Rationale: "Some people cannot tap small objects"; touch has coarse precision; the finger hides what it touches. The page does not say why 44 was chosen. | fetched |
| Apple HIG | 44×44 **pt** | platform | Points, not CSS px | `principles.md` §2, `webview-ui` |
| Material 3 | 48×48 **dp** (≈ 9mm) | platform | Independent of screen density | `principles.md` §2, `material-3.md` |
| Spacing between targets | ≥ 8dp / 16px | platform guidance | | `principles.md` §2 |
| **Kenneth** | **48×48 CSS px, everywhere a finger can reach** | house rule | "Design to 48, not 44. It satisfies both, and the cost of the extra 4px is almost always nothing." "Prefer the stricter platform number." | `areas/learning/app-ui/principles.md` §2 and §4 rule 4; `CONTRACT.md` recipe rules; hub rule 3 |

**Why 48 and not 24 or 44.** 24 is the legal floor for a desktop pointer. It is not a usable size for a thumb. 44 satisfies iOS and WCAG AAA but not Material, and Alt. Ego ships to Android. 48 is the smallest number that satisfies all three (AAA 44, HIG 44pt, M3 48dp). The physical basis: a fingertip is 8–10mm, the recommended target is 7–10mm, and 48dp ≈ 9mm (`principles.md` §2). A CSS px in a WKWebView or Android WebView maps to a pt/dp at the default zoom (assumed; device-pixel mapping not measured here, UNVERIFIED).

**The target is the box, not the ink** (`principles.md` §2). A 22px icon in a 48px hit area passes; a 48px glyph in a 20px button fails (`patterns/tooltip.md`: "Visible size and hit size are different numbers"). Measure with `areas/learning/app-ui/touch-target-audit.js` v2. It probes the effective hit area with `elementFromPoint`, so it credits `::before` hit extenders. v1 measured `getBoundingClientRect()` and flagged fixed controls as defects.

### 1.4 Spacing scales

| System | Base | Steps (px) | Source |
|---|---|---|---|
| Tailwind v4 | `--spacing: 0.25rem` multiplier | any integer × 4 (`mt-8` = 32, `w-17` works) | `tailwind-v4.md` |
| Carbon | 8px mini-unit | 2 · 4 · 8 · 12 · 16 · 24 · 32 · 40 · 48 · 64 · 80 · 96 · 160; fluid 0 / 2vw / 5vw / 10vw | `carbon.md` |
| Fluent 2 | 4 (with 2px nudges) | 0 · 2 · 4 · 6 · 8 · 10 · 12 · 16 · 20 · 24 · 32 | `fluent-2.md` |
| Material 3 | 4dp base / 8dp rhythm | (not re-fetched: UNVERIFIED) | `material-3.md` |
| Stripe | — | 0 · 2 · 4 · 8 · 16 · 24 · 32 · 48; Appearance `spacingUnit` is the single density knob ("all other spacing is derived from" it) | `stripe.md` |
| Mantine | rem × `--mantine-scale` | 10 · 12 · 16 · 20 · 32 | `mantine.md` |
| Pico | `--pico-spacing` 1rem | form padding 12 / 16 | `pico.md` |
| Konsta | Tailwind 4px | list rhythm 32; side inset safe + 16 | `konsta-ui.md` |
| Linear | — | page padding 24 inline / 64 block | `linear.md` |

Everyone except Mantine sits on 4 with an 8 rhythm. Mantine's 10/12/20 steps are the outlier.

### 1.5 Radius scales

| System | Scale (px) | Default control | Source |
|---|---|---|---|
| shadcn | one `--radius` 10 (0.625rem); sm 6 · md 8 · lg 10 · xl 14 · 2xl 18 · 3xl 22 · 4xl 26 | md 8 | `shadcn.md` |
| HeroUI | `--radius` 8; field 12; card 24 (`min(32px, 3xl)`); buttons pill | field 12 | `heroui.md` |
| daisyUI | roles: selector 16 · **field 4** · box 8 | field 4 | `daisyui.md` |
| Fluent 2 | 0 · 2 · **4** · 6 · 8 · 12 · 16 · 24 · 32 · 40 · circular | 4 | `fluent-2.md` |
| Carbon | 0 · 2 · 4 · 8 · 16 · 24 · max; **components square by default** | 0 | `carbon.md` |
| Material 3 | 0 · 4 · 8 · 12 · 16 · 20 · 28 · 32 · 48 · full | (per component) | `material-3.md` |
| Geist | 6 (surface, tooltip) · 12 (medium, menu, modal) · 16 (fullscreen) | 6 | `geist.md` |
| Mantine | 2 · 4 · 8 · 16 · 32; default 8 (`md`, was `sm` before 9.0) | 8 | `mantine.md` |
| Konsta | iOS inset list / card 24, dialog / sheet 32; MD 16, dialog 28 | — | `konsta-ui.md` |
| Linear | 4 · 6 · 8 · 12 · 16 · 24 · 32 · 9999 | UNVERIFIED | `linear.md` |
| Raycast | 6 · 8; macOS window mock 26 | 6 | `raycast.md` |
| Pico | 4 (0.25rem) | 4 | `pico.md` |
| Patterns (ours) | dialog 20 · sheet 20 top · menu 12 / item 8 | — | `patterns/dialog.md`, `sheet.md`, `menu.md` |

Two approaches exist. **Derived** (shadcn: one `--radius`, every step a multiplier) and **role-based** (daisyUI: selector / field / box). Role-based is the better idea: you change a role, and every component that uses it follows.

### 1.6 Type scales

| System | Steps (size/line-height px) | Body default | Tracking rule | Source |
|---|---|---|---|---|
| Carbon productive | label 12/16 · body-compact 14/18 · body 14/20 · body-02 16/24 · headings 14, 16, 20, 28, 32, 42, 54 | 14 | +0.32px at 12, +0.16px at 14, 0 at 16+ (IBM Plex) | `carbon.md` |
| Carbon expressive | fluid: display-01 42 → 54 → 60 → 76; display-04 42 → 156 | — | −0.64px from `lg` on display | `carbon.md` |
| Fluent 2 | 10/14 · 12/16 · 14/20 · 16/22 · 20/28 · 24/32 · 28/36 · 32/40 · 40/52 · 68/92 | **14** | — | `fluent-2.md` |
| Material 3 | 11/16 · 12/16 · 14/20 · 16/24 · 22/28 · 24/32 · 28/36 · 32/40 · 36/44 · 45/52 · 57/64 | 16 (body-large) | sp: −0.2 at 57, 0 for headlines, +0.5 at 16 body, +0.4 at 12 | `material-3.md` |
| Geist | Heading 14–72, Label 12–20 (+ mono), Copy 13–24 | — | not published | `geist.md` |
| Linear | 10 · 12 · 13 · 14 · **15** · 17; titles 17 · 20 · 24 · 32 · 40 · 48 · 56 · 64 · 72 at weight 590 | **15** | −0.012em up to 24px, −0.022em from 32px; line-height 1.4 → 1.0 as size grows | `linear.md` |
| Mantine | 12 · 14 · 16 · 18 · 20; h1–h6 34 · 26 · 22 · 18 · 16 · 14 | 16 | — | `mantine.md` |
| shadcn | UI text 14 (`text-sm`); inputs 16 below `md` | 14 | — | `shadcn.md` |
| Konsta iOS | list / search / large button 17 | 17 | — | `konsta-ui.md` |
| Pico | root 100% → 125% between 576 and 1280px (trap for dashboards); line-height 1.5 | 16 | — | `pico.md` |
| Stripe | `fontSizeBase` floor **16px** for mobile inputs | — | — | `stripe.md` |

**Line-height splits two ways, and the systems agree.** Carbon pairs `body-compact` (1.286) with `body` (1.429). Geist pairs Label ("single-lines… marrying up with icons") with Copy ("multiple lines… higher line height"). The same font size gets two line-heights, chosen by whether the text wraps. That fixes "rows too tall" and "paragraphs too cramped" with one rule (`geist.md`).

**Tracking depends on the font.** Carbon adds positive tracking at small sizes (Plex). Linear uses negative tracking at every size (its sans). Both agree that tracking should tighten as size grows. So tracking is a property of the face, not of the scale. Re-derive it when the font changes.

---

## 2. Kenneth's scales

### 2.1 Spacing: base 4, eleven steps

**Choice:** `--space: 4px` (Tailwind `--spacing: 0.25rem`). Steps:

| Token | px | Tailwind | Typical use |
|---|---|---|---|
| `--space-0_5` | 2 | `*-0.5` | hairline nudges, icon optical offset |
| `--space-1` | 4 | `*-1` | icon ↔ label gap, menu inset (Radix) |
| `--space-2` | 8 | `*-2` | inline gaps, tooltip/menu gap, viewport collision padding |
| `--space-3` | 12 | `*-3` | control inline padding, compact cell padding |
| `--space-4` | 16 | `*-4` | **phone gutter**, card padding (phone), target spacing floor |
| `--space-6` | 24 | `*-6` | card padding (desktop, shadcn), page inline padding (Linear) |
| `--space-8` | 32 | `*-8` | section gap within a screen, list block rhythm (Konsta) |
| `--space-12` | 48 | `*-12` | between sections; also the touch floor as a size |
| `--space-16` | 64 | `*-16` | page block padding (Linear) |
| `--space-24` | 96 | `*-24` | cinematic section breaks (Alt. Ego, marketing) |
| `--space-40` | 160 | `*-40` | hero breathing room (Carbon `spacing-13`) |

Reason: 4 is the base that Tailwind, Fluent, Konsta and M3 use, and Carbon's 8 with its 2 and 4 half-steps lands on the same grid. Naming tokens by their Tailwind multiplier means `--space-4` and `p-4` are the same 16px, so Alt. Ego's vanilla CSS and the Next.js apps share one vocabulary. Skipping 5, 7, 10 and 20 is deliberate: fewer steps means fewer near-duplicate gaps. Fluent's 6/10 nudges are available through `calc(var(--space) * 1.5)` when an optical fix needs them.

### 2.2 Control heights and the hit-area rule

**Choice:** the ladder is Carbon's, plus 56.

| Token | Visual height | Hit area | Allowed on |
|---|---|---|---|
| `--control-xs` | 24 | **not interactive** (or hit-extended to 48) | read-only pills and badges (`stripe.md` pill: 24, "read-only: not interactive, so no 48px target"); Carbon xs rows with no control in them |
| `--control-sm` | 32 | 48 via `::before`, or ≥ 24 + spacing on fine pointers only | compact desktop toolbars and table rows (`pointer: fine` surfaces) |
| `--control-md` | 40 | 48 via `::before` | desktop default (cockpit, Next.js desktop); Geist's 40 desktop recipe |
| `--control-lg` | **48** | 48 | **touch floor. Default for Alt. Ego, every phone surface, every recipe** |
| `--control-xl` | 56 | 56 | phone primary CTA, Material menu item (Konsta 56), sticky submit bar |
| `--control-2xl` | 64 | 64 | tab bar with icon + label (M3 / Konsta 64), Carbon `xl` two-line rows |

**Shrink the visible box, keep the hit area.** A 32px or 40px visual control gets an invisible, absolutely positioned `::before` that is 48×48 and centered on it. Fluent uses the same pseudo-element technique for its focus ring, and `origin-ui.md` uses it for clickable timeline dots (`::after{inset:-16px}`). The math: `top/bottom: calc((100% - 48px) / 2)` against the control's own height, and the same for left/right against its width. A 32px control gets −8px on each side; a 48px control gets 0. No `min()` is needed, so nothing new is required at the iOS 15 floor.

Three constraints make the extender honest:

1. **Neighbors must not overlap.** Two 32px buttons whose extenders each reach 8px out need a **≥ 16px gap**, which is the same 16px spacing floor as `principles.md` §2. If the gap is smaller, the later DOM sibling steals the overlap and taps land on the wrong control. WCAG 2.5.8's spacing exception is the AA version of the same idea (24px circles must not intersect).
2. **Stacked rows cannot extend vertically.** A 32px table row next to another 32px row has no room for a 48px target. That is why compact rows are **`pointer: fine` only** (§3). Under touch they flip to 48.
3. **Pseudo-elements don't render on replaced elements** (`<input>`, `<img>`: `fluent-2.md`). Inputs carry the visual height themselves (48 on touch), or the `::before` goes on a wrapper `<label>` that focuses the input.

**Input rule:** inputs never use the extender trick on touch. They are 48 tall with 16px text (§2.6).

### 2.3 Radius scale

**Choice:** a 4-based scale plus roles. Roles are what components reference.

| Scale token | px | | Role token | Alt. Ego | Next.js product | Dense cockpit |
|---|---|---|---|---|---|---|
| `--radius-xs` | 4 | | `--r-control` (button, input, tab) | 12 (`md`) | 8 (`sm`) | 6 |
| `--radius-sm` | 8 | | `--r-item` (menu item, list highlight) | 8 | 6 | 4 |
| `--radius-md` | 12 | | `--r-surface` (card, tile) | 16 | 12 | 8 |
| `--radius-lg` | 16 | | `--r-overlay` (dialog, sheet top, popover) | 20 | 12 | 8 |
| `--radius-xl` | 20 | | `--r-pill` (chip, toggle, avatar) | 9999 | 9999 | 9999 |
| `--radius-2xl` | 28 | | | | | |
| `--radius-full` | 9999 | | | | | |

Reasons: 4/8/12/16/20/28 is M3's shape scale minus the rarely used 32 and 48, and it contains Geist's 12/16, Linear's 4/8/12/16 and the patterns' 20. The roles follow daisyUI's selector/field/box idea. Alt. Ego is softer (12 controls, 20 overlays, matching `patterns/dialog.md` and `sheet.md`). Next.js product sits at shadcn's 8. The cockpit stays near Fluent's and Geist's 4–6, because large radii waste corners in a dense grid.

**This supersedes the scratch value in `tailwind-v4.md`'s Alt. Ego block** (`--radius: 14px; md 11; sm 8`). Those were multiplier outputs, not a decision. Use 12/8 when that block is turned into real tokens.

**Nesting rule (arithmetic, not a sourced value):** inner radius = outer radius − padding between them, floored at `--radius-xs`. For example, a 20px dialog with 12px padding holds 8px controls. Otherwise the inner corners look pinched.

### 2.4 Type scales, per surface

All three share one grammar: **Label** line-heights for single lines, **Copy** line-heights for wrapping text, **Display** for big text. Sizes are px; `rem` in the tokens is px ÷ 16.

**A. Alt. Ego: cinematic display + reading (phone-first, dark).** Display face **Fraunces** (variable, optical size), body **Inter Tight**, and **Michroma only for the logo, wordmark and brand marks** (Kenneth 2026-10-18: "the display font is fraunces and for the logo and etc is michroma i think"; matches `altego-ui/principles.md` (Fraunces display + Inter Tight body). Confirm with PRISM before shipping). Fall back to the system stack if a face isn't bundled in `www/`.

| Token | Size | Line-height | Tracking | Weight | Use |
|---|---|---|---|---|---|
| `--ae-caption` | 13 | 1.4 | +0.01em | 400 | meta, timestamps |
| `--ae-eyebrow` | 12, uppercase | 1.33 | **+0.08em** | 600 | section eyebrows, world labels |
| `--ae-label` | 15 | 1.33 | 0 | 500 | buttons, tabs, list titles (one line) |
| `--ae-body` | **17** | **1.55** | 0 | 400 | reading copy; input text |
| `--ae-lead` | 20 | 1.45 | −0.005em | 400 | intro paragraphs |
| `--ae-title` | 24 | 1.25 | −0.01em | 600 | card and screen titles |
| `--ae-headline` | `clamp(28px, 6vw + 8px, 40px)` | 1.15 | −0.01em (Fraunces) | 500 | section headlines |
| `--ae-display` | `clamp(40px, 10vw + 4px, 72px)` | 1.05 | −0.02em (Fraunces, opsz high) | 400 | world names, hero lines |

Reasons: 17 is the iOS body size in Konsta's source (list, searchbar and large button are all 17px), so Alt. Ego reads like a native app, and input text at 17 clears the 16px zoom rule. 15px labels match Linear's body size and `patterns/tabs.md`. Fraunces is a high-contrast optical-size serif, so the "tighten as size grows" rule (Linear, Carbon, M3) applies at display sizes (−0.01 to −0.02em). Michroma, an extended face used only for the logo and brand marks, is the exception: there tracking stays at 0 or goes slightly positive. Negative tracking on a wide face collides glyphs. That is a judgment call, not measured (**UNVERIFIED**; check it on the device at 72px). Uppercase eyebrows get +0.08em. That is also a choice, near M3's +0.5sp ÷ 12 ≈ +0.04em for labels and doubled because the text is uppercase.

**B. Dense cockpit** (`/dash`, `/os`, WSO tables, Kenny `/markets`). The font is the system stack or Inter; for Plex, use Carbon's positive tracking instead.

| Token | Size | Label LH | Copy LH | Tracking | Use |
|---|---|---|---|---|---|
| `--ck-micro` | 11 mono | 16 | — | 0 | IDs, hashes, kbd hints (Geist mono labels) |
| `--ck-xs` | 12 | 16 | 18 | 0 | column headers, footers |
| `--ck-sm` | **13** | **18** | 20 | −0.005em | **table cells, sidebar, chips** (Linear `mini`) |
| `--ck-base` | 14 | 20 | 22 | −0.01em | panel body (Carbon `body-01` 14/20, Geist `copy-14` 22) |
| `--ck-md` | 16 | 24 | 24 | −0.011em | section titles |
| `--ck-lg` | 20 | 28 | — | −0.012em | page title |
| `--ck-kpi` | 28 tabular | 32 | — | −0.02em | KPI tile value |
| `--ck-kpi-hero` | 40 tabular | 44 | — | −0.022em | the one number on a board |

Reasons: Linear runs a dense product at 13–15 by removing chrome rather than shrinking text, and Carbon keeps cells at 14 in every row size. So the cockpit's smallest working size is 13 for cells and 12 for headers, never 10 for content (Linear's 10 is `tiny`, for marks only). The fixed px scale doesn't change at breakpoints. That avoids Pico's trap of a 125% root on a 1440px monitor.

**C. Next.js product** (Auctus portal, PropSignal, WSO front end). These are shadcn sizes on a reading-friendly ladder whose steps all appear in M3 or Fluent.

| Token (`--text-*`) | Size / LH | Tracking | Sourced as |
|---|---|---|---|
| `xs` | 12 / 16 | +0.01em | M3 body-small, Fluent caption1 |
| `sm` | 14 / 20 | 0 | shadcn UI text, Fluent body1, M3 body-medium |
| `base` | 16 / 24 | 0 | M3 body-large, Carbon body-02; **all inputs, all screen widths** |
| `lg` | 20 / 28 | −0.01em | Fluent subtitle1 |
| `xl` | 24 / 32 | −0.012em | Fluent title3, M3 headline-small |
| `2xl` | 32 / 40 | −0.02em | Fluent title1, M3 headline-large |
| `3xl` | 40 / 48 | −0.022em | Fluent largeTitle 40 (LH 52 tightened to 48: choice) |
| `display` | `clamp(40px, 4vw + 24px, 64px)` / 1.05 | −0.022em | marketing hero; Linear titles reach 64–72 |

Reasons: shadcn's own 14px UI text stays (`sm`). The one change: **inputs stay at 16px at every width**, not only below `md` as shadcn does. A desktop Safari window narrowed past `md`, or an iPad, is still WebKit. 16px text in a 14px UI costs nothing visible. Tracking follows Linear's sign and magnitudes: −0.012em through 24, −0.022em from 32.

### 2.5 Line-height and tracking rules (all surfaces)

1. **Label vs Copy.** Text that never wraps (buttons, cells, tabs, nav) uses line-height 1.2–1.33 (Carbon compact 1.286, Konsta and M3 labels 16/12 = 1.33). Text that wraps uses 1.45–1.6 (Carbon body 1.43, M3 body 1.5, Linear regular 1.6, Pico 1.5). Same size, two line-heights (Geist).
2. **Line-height falls as size rises.** 1.6 at 15–17 body, ~1.25 at 24, ~1.15 at 32–40, ~1.0–1.05 for display (Linear: "Line-height tightens from 1.4 down to 1.0").
3. **Use unitless line-heights** in tokens (`1.55`, not `26px`), so a user font-size change scales them. Tailwind's `--text-*--line-height` companions accept either; use unitless for Copy and px for single-line Labels where icon alignment matters (Geist: Label is tuned for "marrying up with icons").
4. **Tracking tightens as size grows, and the face decides the sign.** Defaults for a neutral grotesk: 0 at ≤16, −0.01 to −0.012em from 17 to 24, −0.022em at ≥32 (Linear). For IBM Plex: Carbon's +0.32px at 12 and +0.16px at 14. For Fraunces (display) and Michroma (brand marks only), see 2.4A. Uppercase text: +0.06 to +0.1em.
5. **Tracking in `em`, never px**, so it scales with the size. Convert M3's sp tracking as sp ÷ size (0.5 / 16 = 0.03125em, `material-3.md`).
6. **Measure (line length):** cap Copy at about 65ch. That is a choice. The repo's anchors are `patterns/dialog.md`'s `max-width: 28rem` and Linear's `--page-max-width: 1024px` for whole pages; no source in the repo states a ch value.

### 2.6 Numerals, inputs, fluid type

**Tabular numerals for data.** Use `font-variant-numeric: tabular-nums` on every number that changes or lines up in a column: table cells, KPIs, prices, P&L, timers, countdowns, OTP digits (`platform-forms-input.md` uses it on `.otp`). Right-align numeric columns, and left-align IDs. Engine support (BCD, fetched): Chrome 52, Firefox 34, **Safari 9.1**, iOS = mirror of desktop Safari, Android WebView = mirror of Chrome. Verdict against iOS 15.0: **ships as-is.** For IDs and hashes, use a mono Label (Geist `label-13-mono`) instead, because tabular figures don't fix letters. Use `tabular-nums` on the KPI tiles that tick, and `proportional-nums` on large static display numbers, where the default proportional figures look better. That split is a choice.

**The 16px input minimum.** Every `input`, `select` and `textarea` has a computed font-size ≥ 16px on every surface. Status: **vendor-documented, not WebKit-documented and not device-tested in this repo.** `platform-forms-input.md` §13 marks the zoom behavior UNVERIFIED (no WebKit source). Stripe's Appearance API docs tell integrators to "choose a font size of at least 16px for input fields on mobile" (`stripe.md`), and shadcn ships `text-base` inputs below `md` for the same reason (`shadcn.md`). That makes it a standing rule. What would close it: a device test of 15px vs 16px in the Capacitor shell. **Never** hide the zoom with `maximum-scale=1` or `user-scalable=no`; that fails WCAG 1.4.4 (`platform-forms-input.md`).

**Fluid type with `clamp()`.** BCD (fetched): Chrome 79, Firefox 75, **Safari 13.1**, `safari_ios: "mirror"` and `webview_android: "mirror"` (they follow desktop Safari and Chrome). Mapping 13.1 to the iOS version is BCD's mirror rule; the iOS number was not quoted in the file. Either way it predates the 15.0 floor. Verdict: **ships as-is on iOS 15.0 and Android minSdk 24 (evergreen WebView).** Rules:

1. **Only display and headline sizes are fluid.** Body, labels and controls are fixed. Carbon puts it the same way: the productive set is fixed and the expressive set is fluid.
2. **Every fluid value is `clamp(min-px, Nvw + rem-or-px, max-px)`.** It needs a non-vw term and a px floor. A pure `vw` size ignores the user's text-size setting and goes microscopic on a narrow split view.
3. **The minimum is the phone value, the maximum is the desktop value.** Use one clamp, not breakpoint steps (Carbon steps at breakpoints because it predates broad `clamp()`; Pico steps the root and inflates everything).
4. **iOS Dynamic Type** (`font: -apple-system-body` in WKWebView honoring the OS text-size setting) is **UNVERIFIED** here. Don't build on it until a device test confirms it.

---

## 3. Density modes

**The model is Carbon's row ladder:** xs 24 · sm 32 · md 40 · **lg 48 (default)** · xl 64 (`carbon.md`, `_data-table.scss`). Carbon sets density with a `size` prop, not a restyle. Stripe does it with `inputs: 'spaced' | 'condensed'` plus one `spacingUnit` knob (`stripe.md`), Mantine with `--mantine-scale`, daisyUI with `--size-field`, and Pico with one control-height formula. The pattern is always the same: **one knob, everything derived.**

**Choice: three modes on a `data-density` attribute, defaulting to comfortable.**

| Mode | Row | Control (visual / hit) | Cell padding (inline / block) | Font size | When |
|---|---|---|---|---|---|
| `compact` | **32** | 32 / 48 (extender) | 12 / 0 | **unchanged** | desktop-only, `pointer: fine`, data-heavy: WSO deal book, trading floor, Kenny `/markets`, `/dash` tables. Opt-in per view |
| `comfortable` (default) | **48** | 48 / 48 | 16 / 0 | unchanged | everything else: Next.js product, cockpit forms, every recipe, Alt. Ego |
| `spacious` | **64** | 56 / 56 | 16 / 8 | unchanged | two-line list rows, Alt. Ego feeds and settings lists, onboarding |

Rules:

1. **Density changes height and padding, never type size.** Carbon cells are `body-compact-01` 14px at every row size. Linear's density is "by subtraction, not by shrinking." If compact needs smaller text to fit, the column set is wrong.
2. **Touch never goes compact.** `@media (any-pointer: coarse)` overrides `data-density="compact"` to comfortable. `any-pointer` rather than `pointer` catches a touchscreen laptop whose primary pointer is a trackpad. That is the safer reading. The BCD engine version of `any-pointer` was not fetched (**UNVERIFIED**; Alt. Ego never offers compact, so the floor case can't arise there).
3. **Alt. Ego has no compact mode.** Its lists are comfortable or spacious only (Konsta's iOS list row is 52; spacious 64 covers two-line rows).
4. **Carbon's xs (24) and md (40) are not offered.** xs is only for read-only rows with no control, using the `--control-xs` token directly. md 40 sits in a gap where it is neither touch-safe nor much denser than 32, so two modes plus spacious keep the decision simple.
5. **The density toggle is per view, and it persists per viewer** (localStorage, wrapped in try/catch). It is a convenience, not a setting that must survive.
6. **Compact controls keep a 48 hit area** where geometry allows (isolated toolbar buttons, with a ≥16px gap). Stacked compact rows are their own 32px target, which is legal under WCAG 2.5.8 (≥ 24) on a fine pointer and is the only place the house 48 floor yields.

---

## 4. Tokens block

### 4.1 Plain CSS: Alt. Ego and one-file tools (iOS 15.0-safe)

There is no `@layer`, no `@property`, no `color-mix`. `clamp()` (Safari 13.1) and custom properties in `calc()` are fine at the floor (`tailwind-v4.md`).

```css
:root {
  /* spacing: base 4 */
  --space: 4px;
  --space-0_5: 2px;  --space-1: 4px;   --space-2: 8px;   --space-3: 12px;
  --space-4: 16px;   --space-6: 24px;  --space-8: 32px;  --space-12: 48px;
  --space-16: 64px;  --space-24: 96px; --space-40: 160px;

  /* control heights + the hit floor */
  --control-xs: 24px; --control-sm: 32px; --control-md: 40px;
  --control-lg: 48px; --control-xl: 56px; --control-2xl: 64px;
  --hit: 48px;                         /* house floor, CONTRACT.md */

  /* radius scale */
  --radius-xs: 4px;  --radius-sm: 8px;  --radius-md: 12px; --radius-lg: 16px;
  --radius-xl: 20px; --radius-2xl: 28px; --radius-full: 9999px;
  /* radius roles (Alt. Ego values; Next.js and cockpit override below) */
  --r-control: var(--radius-md);
  --r-item:    var(--radius-sm);
  --r-surface: var(--radius-lg);
  --r-overlay: var(--radius-xl);
  --r-pill:    var(--radius-full);

  /* density (comfortable default) */
  --row: 48px; --control: var(--control-lg);
  --cell-px: var(--space-4); --cell-py: 0px;

  /* Alt. Ego type: size / line-height / tracking */
  --font-display: "Fraunces", ui-serif, Georgia, "Times New Roman", serif;   /* in-app display (2026-10-18) */
  --font-body: "Inter Tight", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --font-brand: "Michroma", ui-sans-serif, system-ui, sans-serif;   /* logo, wordmark, brand marks only */
  --font-mono: ui-monospace, "SF Mono", Menlo, Consolas, monospace;
  --ae-caption: 13px;  --ae-caption-lh: 1.4;   --ae-caption-tr: .01em;
  --ae-eyebrow: 12px;  --ae-eyebrow-lh: 1.33;  --ae-eyebrow-tr: .08em;
  --ae-label: 15px;    --ae-label-lh: 1.33;    --ae-label-tr: 0;
  --ae-body: 17px;     --ae-body-lh: 1.55;     --ae-body-tr: 0;
  --ae-lead: 20px;     --ae-lead-lh: 1.45;     --ae-lead-tr: -.005em;
  --ae-title: 24px;    --ae-title-lh: 1.25;    --ae-title-tr: -.01em;
  --ae-headline: clamp(28px, 6vw + 8px, 40px);  --ae-headline-lh: 1.15;
  --ae-display:  clamp(40px, 10vw + 4px, 72px); --ae-display-lh: 1.05;
}

/* density modes */
[data-density="compact"]  { --row: 32px; --control: var(--control-sm); --cell-px: var(--space-3); --cell-py: 0px; }
[data-density="spacious"] { --row: 64px; --control: var(--control-xl); --cell-px: var(--space-4); --cell-py: var(--space-2); }
/* touch never goes compact */
@media (any-pointer: coarse) {
  [data-density="compact"] { --row: 48px; --control: var(--control-lg); --cell-px: var(--space-4); }
}

/* surface overrides for radius roles */
[data-surface="product"] { --r-control: var(--radius-sm); --r-item: 6px; --r-surface: var(--radius-md); --r-overlay: var(--radius-md); }
[data-surface="cockpit"] { --r-control: 6px; --r-item: var(--radius-xs); --r-surface: var(--radius-sm); --r-overlay: var(--radius-sm); }

/* the hit extender: visual can shrink, the tappable box stays >= --hit */
.hit { position: relative; }
.hit::before {
  content: ""; position: absolute;
  top: calc((100% - var(--hit)) / 2);  bottom: calc((100% - var(--hit)) / 2);
  left: calc((100% - var(--hit)) / 2); right: calc((100% - var(--hit)) / 2);
}                                       /* 32px control -> -8px each side; 48px -> 0 */
.hit-row > .hit + .hit { margin-inline-start: var(--space-4); }  /* 16px gap: extenders never overlap */

/* controls, inputs, rows */
.btn   { min-height: var(--control); min-width: var(--control); padding: 0 var(--space-4);
         border-radius: var(--r-control); font: 500 var(--ae-label)/var(--ae-label-lh) var(--font-body);
         touch-action: manipulation; }
input, select, textarea { font-size: 16px; min-height: var(--control-lg); }   /* 16px: iOS zoom rule */
.table tr { height: var(--row); }
.table td, .table th { padding: var(--cell-py) var(--cell-px); }
.num  { font-variant-numeric: tabular-nums; text-align: end; }               /* Safari 9.1+ */

/* type roles: Label vs Copy */
.t-label   { font-size: var(--ae-label); line-height: var(--ae-label-lh); }
.t-body    { font-size: var(--ae-body);  line-height: var(--ae-body-lh); max-width: 65ch; }
.t-eyebrow { font-size: var(--ae-eyebrow); line-height: var(--ae-eyebrow-lh); letter-spacing: var(--ae-eyebrow-tr); text-transform: uppercase; font-weight: 600; }
.t-display { font-family: var(--font-display); font-size: var(--ae-display); line-height: var(--ae-display-lh); letter-spacing: 0; }
```

Notes. The `input` rule uses a literal `16px`, not `max()`, because `max()` was not BCD-checked this session. `.btn` uses `min-height: var(--control)`, so a compact `.btn` inside a phone layout still becomes 48 through the coarse-pointer override. Pair any compact `.btn` with `.hit`. Inputs are excluded from `.hit` (replaced element) and stay at 48.

### 4.2 Tailwind v4 `@theme` mapping (Next.js product, prototypes)

This follows `tailwind-v4.md`: literals go in plain `@theme`; anything that references a variable that changes per scope (`data-density`, `data-surface`) goes in `@theme inline`, or it resolves at `:root` and ignores the scope.

```css
@import "tailwindcss";

/* raw, scope-varying tokens live in plain CSS (block 4.1, minus the Alt. Ego type), NOT in @layer base */

@theme {
  --spacing: 0.25rem;                      /* p-4 = 16px, h-12 = 48px: the touch floor */

  /* radius scale: rounded-xs .. rounded-2xl */
  --radius-xs: 4px; --radius-sm: 8px; --radius-md: 12px; --radius-lg: 16px;
  --radius-xl: 20px; --radius-2xl: 28px;

  /* Next.js product type: text-xs .. text-display, with line-height + tracking companions */
  --text-xs: 0.75rem;   --text-xs--line-height: 1rem;      --text-xs--letter-spacing: 0.01em;
  --text-sm: 0.875rem;  --text-sm--line-height: 1.25rem;
  --text-base: 1rem;    --text-base--line-height: 1.5rem;
  --text-lg: 1.25rem;   --text-lg--line-height: 1.75rem;   --text-lg--letter-spacing: -0.01em;
  --text-xl: 1.5rem;    --text-xl--line-height: 2rem;      --text-xl--letter-spacing: -0.012em;
  --text-2xl: 2rem;     --text-2xl--line-height: 2.5rem;   --text-2xl--letter-spacing: -0.02em;
  --text-3xl: 2.5rem;   --text-3xl--line-height: 3rem;     --text-3xl--letter-spacing: -0.022em;
  --text-display: clamp(2.5rem, 4vw + 1.5rem, 4rem);
  --text-display--line-height: 1.05;       --text-display--letter-spacing: -0.022em;

  /* cockpit sizes as extra steps: text-cell, text-kpi */
  --text-cell: 0.8125rem; --text-cell--line-height: 1.125rem; --text-cell--letter-spacing: -0.005em;
  --text-kpi: 1.75rem;    --text-kpi--line-height: 2rem;      --text-kpi--letter-spacing: -0.02em;

  /* line-height and tracking roles */
  --leading-label: 1.33; --leading-copy: 1.55; --leading-display: 1.05;
  --tracking-eyebrow: 0.08em; --tracking-tight: -0.012em; --tracking-tighter: -0.022em;
}

@theme inline {
  /* scope-varying: h-control, h-row, px-cell, rounded-control ... */
  --spacing-control: var(--control);
  --spacing-row: var(--row);
  --spacing-cell: var(--cell-px);
  --spacing-hit: var(--hit);
  --radius-control: var(--r-control);   /* raw role tokens are --r-*, so no self-reference */
  --radius-item: var(--r-item);
  --radius-surface: var(--r-surface);
  --radius-overlay: var(--r-overlay);
  --radius-pill: var(--r-pill);
}

/* hit extender as a utility so variants work: pointer-fine:h-8 hit */
@utility hit {
  position: relative;
  &::before { content: ""; position: absolute;
    inset-block: calc((100% - var(--hit)) / 2); inset-inline: calc((100% - var(--hit)) / 2); }
}
```

Usage: `<button class="h-control min-w-control rounded-control px-4 text-sm hit">` · `<tr class="h-row">` · `<td class="px-cell text-cell tabular-nums text-right">` · `<input class="h-12 text-base rounded-control">` (never `md:text-sm`). For shadcn, set `--radius: 0.5rem` so its `--radius-md` (× 0.8 = 6.4px) and `--radius-lg` (8px) land near the product role values, or override shadcn's `--radius-*` aliases directly with the scale above. Mixing both scales in one app makes `rounded-md` mean two things. Pick one.

Raw role tokens are named `--r-*` (block 4.1) and the Tailwind aliases `--radius-*`, so a utility can never point at itself. The `@utility hit` block uses `inset-block`/`inset-inline` and CSS nesting, which is fine on Tailwind's own Safari 16.4 floor and **not** for Alt. Ego (block 4.1 uses physical `top/left` instead). **UNVERIFIED:** the exact build output of this block; it has not been compiled. The `--text-*--letter-spacing` companion is shown in `material-3.md`'s mapping; the `--spacing-*` named namespace in `tailwind-v4.md`. Run the build once.

---

## 5. Audit checklist (run on any screen)

Run it at 390px width on a phone-class viewport, and again at 1440 for desktop surfaces. Measure; don't eyeball (`principles.md` §4 rule 1).

1. **Hit areas:** run `areas/learning/app-ui/touch-target-audit.js` v2. Every interactive element reachable by touch has an effective hit area ≥ 48×48. Anything under 24 fails WCAG 2.5.8 outright.
2. **Extender spacing:** for every `::before`-extended control, neighbors are ≥ 16px apart, so the 48px areas don't overlap (tap the gap between them; the right one must win).
3. **Compact under touch:** with touch emulation on, a `data-density="compact"` view renders 48px rows. If it renders 32, the `any-pointer: coarse` override is missing.
4. **Density didn't touch type:** toggling compact ↔ comfortable changes `height` and `padding` only. Computed `font-size` in cells is identical.
5. **Inputs ≥ 16px computed** at every breakpoint, including desktop (`getComputedStyle(input).fontSize`). No `maximum-scale` or `user-scalable=no` in the viewport meta.
6. **Off-scale values:** grep the stylesheet for spacing, heights and radii that aren't on the scales (e.g. `13px` padding, `10px` radius in Alt. Ego). Each one is a bug or needs a stated reason.
7. **Radius roles:** each component uses a role token (`--r-control`, `-surface`, `-overlay`), not a raw scale step. Nested corners follow inner = outer − padding.
8. **Label vs Copy:** single-line UI text uses the Label line-height (≤ 1.33); any text that can wrap uses Copy (≥ 1.45). Check a two-line button label and a one-line paragraph: both are bugs.
9. **Numbers:** every column of figures, KPI, price, timer and countdown has `tabular-nums` and doesn't jitter when it ticks. Numeric columns are right-aligned.
10. **Fluid type bounds:** at 320px and at 1920px, each `clamp()` hits its min and max. No body or control text uses `vw`. Zoom the page text to 200% (WCAG 1.4.4) and the display text still grows.
11. **Smallest text:** no content text below 12px (cockpit headers) or 13px (Alt. Ego). 11px mono is only for IDs and kbd hints.
12. **Tracking:** display sizes ≥ 32px are tightened (Fraunces −0.01 to −0.02em; Michroma, brand marks only, held at 0); uppercase eyebrows are loosened; nothing uses px tracking.
13. **Kit defaults raised:** if the screen uses shadcn, HeroUI, coss, Fluent, Mantine, Web Awesome or daisyUI controls, confirm the 32–43px defaults were raised on touch (§1.1). The ActionIcon at 28 and Web Awesome's close button are the usual misses.
14. **Bottom bars:** tab bars and sticky CTAs are ≥ 48 (64 with labels), and they sit above the safe area with the `max(16px, env(...))` pattern, verified on a device, not desktop (`principles.md` §1).
15. **Line length:** reading copy is ≤ ~65ch; dialogs cap at 28rem (`patterns/dialog.md`).

---

## Sources

Fetched this session:
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (SC 2.5.8, AA, 24×24 CSS px, five exceptions, 24px-circle spacing test, "consider aiming for the stricter 2.5.5")
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html (SC 2.5.5, AAA, 44×44 CSS px, four exceptions, no spacing exception, no stated rationale for 44)
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/types/clamp.json (Chrome 79, Firefox 75, Safari 13.1, iOS/WebView "mirror")
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/font-variant-numeric.json (Chrome 52, Firefox 34, Safari 9.1, iOS/WebView "mirror"; `tabular-nums` same)

Cited repo files (evidence, not fetched): `areas/learning/app-ui/principles.md`, `areas/learning/app-ui/touch-target-audit.js`, `areas/learning/ui-libraries/CONTRACT.md`, and under `.claude/skills/ui-libraries/`: `references/{shadcn,heroui,origin-ui,daisyui,fluent-2,carbon,material-3,geist,mantine,konsta-ui,pico,web-awesome,tailwind-v4,linear,raycast,stripe,platform-forms-input,platform-css}.md`, `patterns/{accordion,combobox,dialog,menu,sheet,tabs,toast,tooltip}.md`. `ionic.md` (grepped: only a 44px sheet-handle width, no control scale; its sizes live in its mode stylesheets) and `radix-colors.md` (grepped: one px value, a color reference with no sizing scale) contributed nothing to the tables.
