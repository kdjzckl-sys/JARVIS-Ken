# coss ui (formerly Origin UI) — Cal.com's Base UI design system; Origin UI's 600+ shadcn-style components survive as a legacy snapshot

> Verified 2026-10-16 · no version number published anywhere fetched (UNVERIFIED) · MIT for `apps/origin/` + `apps/ui/`, AGPL-3.0 for the rest of the repo · Cal.com (`cosscom` org) maintains it, active; the Origin UI set is frozen with "limited support and maintenance"

## What it is

**Origin UI is renamed.** `github.com/origin-space/originui` now resolves to `github.com/cosscom/ui`. The README: "coss.com/ui is the official Cal.com Design System. This repository also includes the **Origin UI** components as a legacy snapshot. Active development now focuses on the new Particles components built on the coss ui primitives." The roadmap says Origin UI was "acquired by Cal.com". Its creators were Pasquale Vitiello and Davide Pacilio, and Pasquale still works on the new UI. No rename date is given on any page fetched (UNVERIFIED).

That leaves two different products:

| | Origin UI (legacy) | coss ui (current) |
|---|---|---|
| Primitives | Radix (`Slot`, Radix-based shadcn style) | **Base UI** (`@base-ui/react`, re-exported via `@coss/ui/base-ui/*`) |
| Size | 600+ copy-paste components | 50+ primitives plus a growing set of "particles" |
| Where | coss.com/origin (kept "during the transition"), `apps/origin/` | coss.com/ui, `apps/ui/` |
| License | MIT | MIT (`apps/ui/`) |
| Status | frozen snapshot | active |

The layer model: **primitives** (Base UI wrappers) → **particles** (higher-level patterns, which is where the Origin components are meant to "evolve into") → **atoms** (planned: components with external integrations built in). The repo is a Bun + Turborepo monorepo with `www`, `ui` and `origin` Next.js apps, 10.7k stars, 1,157 commits.

**What it adds over plain shadcn:** a much more opinionated finish. Every control has an inset top highlight, translucent-alpha borders, `shadow-xs/5` depth, and a 3px focus ring on the wrapper rather than the input. It adds `info`, `success` and `warning` semantic tokens, a `loading` prop on Button, sizes that are larger on touch screens and denser from `sm:` up, and (in the legacy set) a deep catalogue of compound patterns such as timeline, stepper, inputs with addons, and range or OTP variants.

## Setup in Next.js App Router + Tailwind v4

Tailwind v4 is required: "Our components are built with Tailwind CSS v4." It is distributed through the shadcn CLI under the `@coss` namespace. No registry URL was given; the namespace resolves through the CLI.

```bash
npx shadcn@latest init @coss/style                     # new project: all UI components, neutral color system, sidebar vars, base styles
npx shadcn@latest add @coss/ui                         # existing project: primitives only
npx shadcn@latest add @coss/style                      # existing project: full theme
npx shadcn@latest add @coss/ui @coss/colors-neutral    # existing project: primitives + color tokens only
```

To install by hand, copy a component from the Code tab into `components/ui/<name>.tsx` and install the deps listed on its page. Import `useRender`, `mergeProps`, `CSPProvider` and `DirectionProvider` from `@coss/ui/base-ui/*` instead of adding `@base-ui/react` directly. Pin `shadcn@<exact>` in scripts. The `@latest` in the docs drifts (CLAUDE.md §6 pinning rule).

There are three font variables: `--font-sans`, `--font-mono` and `--font-heading` (heading aliases sans by default). `@coss/style` uses Inter for sans and heading and Geist Mono for mono. coss.com itself uses Cal Sans 2.0 from `@coss/ui/fonts`. Wiring in Next.js:

```tsx
const inter = Inter({ variable: "--font-sans", subsets: ["latin"] });
const interDisplay = Inter({ variable: "--font-heading", subsets: ["latin"], weight: "700" });
<body className={`${inter.variable} ${interDisplay.variable} font-sans`}>
```
```css
@theme inline { --font-heading: var(--font-heading); }
```
create-next-app emits `--font-geist-sans`, which matches nothing here, so fonts silently fall back. Rename the variable.

## Token system

The token names are shadcn's (edit them in `app/globals.css`), plus these extras that a manual install must add itself: `--destructive-foreground`, `--info`/`--info-foreground`, `--success`/`--success-foreground`, `--warning`/`--warning-foreground`. The values below are quoted from coss.com/ui/docs/styling:

| token | light `:root` | dark `.dark` |
|---|---|---|
| `--radius` | `0.625rem` | — |
| `--background` | `var(--color-white)` | `color-mix(in srgb, var(--color-neutral-950) 95%, var(--color-white))` |
| `--foreground` | `var(--color-neutral-800)` | `var(--color-neutral-100)` |
| `--primary` / `-foreground` | `neutral-800` / `neutral-50` | `neutral-100` / (not quoted) |
| `--destructive` | `var(--color-red-500)` | `color-mix(in srgb, var(--color-red-500) 90%, var(--color-white))` |
| `--info` / `--success` / `--warning` | blue-500 / emerald-500 / amber-500 | same |
| `--border` | `--alpha(var(--color-black) / 8%)` | `--alpha(var(--color-white) / 6%)` |
| `--input` | `--alpha(var(--color-black) / 10%)` | `--alpha(var(--color-white) / 8%)` |
| `--ring` | `var(--color-neutral-400)` | `var(--color-neutral-500)` |

Three ideas to take from this. (1) **Borders are alpha, not grey.** A black or white line at 6–10% picks up whatever surface it sits on, so one border token works on cards, popovers and the page. (2) **Dark background is neutral-950 lifted 5% toward white**, not pure #0a0a0a, which is a cheap way to keep dark mode off true black. (3) **Opacity steps are odd on purpose:** `/4`, `/5`, `/24`, `/32`, `/36`, `/64`, `/72` recur across components, giving a consistent "translucent material" scale. `--alpha()`, `--theme()` and `--spacing()` are Tailwind v4 CSS functions. Outside Tailwind, replace them with `color-mix()` or `calc()`.

## Signature components & patterns worth replicating (concrete values)

**Input** (`apps/ui/registry/default/ui/input.tsx`). A `<span data-slot="input-control">` wrapper holds `<input data-slot="input">`, and `className` lands on the **wrapper**.
- Height `h-8.5` (34px) on mobile, `sm:h-7.5`. Size `sm` is `h-7.5`/`sm:h-6.5` and size `lg` is `h-9.5`/`sm:h-8.5`. Padding `px-[calc(--spacing(3)-1px)]`, which is 12px minus the 1px border so the text lines up with buttons.
- Wrapper: `rounded-lg border-input bg-background dark:bg-input/32 shadow-xs/5 ring-ring/24`, plus a `before:` pseudo-element for an inner highlight.
- Focus: `has-focus-visible:border-ring has-focus-visible:ring-[3px]`, so the ring is drawn by the parent through `:has()`.
- Invalid: `has-aria-invalid:border-destructive/36`, stronger on focus. Disabled: `has-disabled:opacity-64`. Shadows drop when disabled, focused or invalid.
- Autofill: `has-autofill:bg-foreground/4` plus `autofill:[-webkit-text-fill-color:var(--foreground)]`, which removes the yellow Chrome autofill box.
- Placeholder: `placeholder:text-muted-foreground/72`. `type=search` hides the WebKit cancel/decoration buttons.
- Props: `size: "sm"|"default"|"lg"|number`, `unstyled`, `nativeInput` (a plain `<input>` with no Base UI).

**Button** (`apps/ui/.../button.tsx`) has 7 variants: default, destructive, destructive-outline, outline, secondary, ghost, link.
- Sizes go mobile→`sm:`: default `h-9`→`h-8`, lg `h-10`→`h-9`, xl `h-11`→`h-10`, sm `h-8`→`h-7`, xs `h-7`→`h-6`, plus icon sizes `size-9`→`size-8` and so on.
- `rounded-lg` (xs sizes `rounded-md`). Default gets `shadow-xs shadow-primary/24` plus a `before:absolute before:inset-0` overlay with `inset-shadow-[0_1px_--theme(--color-white/16%)]`, a 1px white top highlight at 16%.
- Focus `focus-visible:ring-2 ring-ring ring-offset-1`. Pressed `data-pressed:bg-primary/90`. Disabled `opacity-64 pointer-events-none`, and shadows are removed on `:disabled,:active,[data-pressed]`.
- `loading` sets `disabled` + `aria-disabled="true"` + `data-loading`, makes the label `text-transparent` (so the width is unchanged), and centers an absolutely positioned `Spinner`.

**Timeline** (legacy, `apps/origin/registry/default/ui/timeline.tsx`, Radix `Slot`, MIT).
- Context holds `activeStep` (controlled `value`/`onValueChange` or `defaultValue` = 1). `TimelineItem step={n}` gets `data-completed` when `step <= activeStep`.
- Indicator `absolute size-4 rounded-full border-2 border-primary/20`, at `-left-6` when vertical, which becomes `border-primary` when completed.
- Separator `w-0.5` with `h-[calc(100%-1rem-0.25rem)]` when vertical (`h-0.5` when horizontal), hidden on the last item.
- The trick is that an item colors its own separator when the **next** item is completed: `has-[+[data-completed]]:[&_[data-slot=timeline-separator]]:bg-primary`. Done with CSS only, no JS.
- Named groups `group/timeline` and `group/timeline-item` drive orientation via `group-data-[orientation=…]/timeline:`.

## Replicate without the dependency

All four recipes below are plain CSS and target WebKit (Capacitor) and Alt. Ego. They are sized to the 48px floor, not coss's 34–36px. The tokens convert `--alpha()` to `color-mix()`.

**1. Tokens + translucent-material input**
```css
:root{--bg:#fff;--fg:#262626;--ring:#a3a3a3;--input:rgb(0 0 0/.10);--border:rgb(0 0 0/.08);--danger:#ef4444;--r:.625rem}
:root[data-theme=dark]{--bg:color-mix(in srgb,#0a0a0a 95%,#fff);--fg:#f5f5f5;--ring:#737373;--input:rgb(255 255 255/.08);--border:rgb(255 255 255/.06);--danger:color-mix(in srgb,#ef4444 90%,#fff)}
.field{position:relative;display:inline-flex;width:100%;border:1px solid var(--input);border-radius:var(--r);
  background:var(--bg);box-shadow:0 1px 2px rgb(0 0 0/.05);transition:box-shadow .15s,border-color .15s}
:root[data-theme=dark] .field{background:color-mix(in srgb,var(--input) 32%,var(--bg))}
.field input{all:unset;box-sizing:border-box;width:100%;min-height:48px;padding:0 calc(.75rem - 1px);color:var(--fg);font:inherit}
.field input::placeholder{color:color-mix(in srgb,var(--fg) 50%,transparent)}
.field input:-webkit-autofill{-webkit-text-fill-color:var(--fg);-webkit-box-shadow:0 0 0 100px var(--bg) inset}
.field:has(:focus-visible){border-color:var(--ring);box-shadow:0 0 0 3px color-mix(in srgb,var(--ring) 24%,transparent)}
.field:has([aria-invalid=true]){border-color:color-mix(in srgb,var(--danger) 36%,transparent)}
.field:has([aria-invalid=true]:focus-visible){border-color:var(--danger);box-shadow:0 0 0 3px color-mix(in srgb,var(--danger) 24%,transparent)}
.field:has(:disabled){opacity:.64;box-shadow:none}
```
`:has()` works in WebKit from Safari 15.4. Check the Capacitor floor in `webview-ui` before relying on it. The fallback is a `.is-focus` class toggled on focusin/focusout. `all:unset` also clears `outline`, which is fine here only because the wrapper draws the ring.

**2. Highlighted primary button with width-stable loading**
```css
.btn{position:relative;isolation:isolate;min-height:48px;padding:0 calc(1rem - 1px);border:1px solid var(--fg);border-radius:var(--r);
  background:var(--fg);color:var(--bg);font:500 1rem/1 inherit;box-shadow:0 1px 2px color-mix(in srgb,var(--fg) 24%,transparent)}
.btn::before{content:"";position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 1px rgb(255 255 255/.16);pointer-events:none}
.btn:active,.btn[data-pressed]{background:color-mix(in srgb,var(--fg) 90%,var(--bg));box-shadow:none}
.btn:focus-visible{outline:2px solid var(--ring);outline-offset:1px}
.btn:disabled{opacity:.64;pointer-events:none;box-shadow:none}
.btn[data-loading]{color:transparent}
.btn[data-loading]::after{content:"";position:absolute;inset:0;margin:auto;width:1rem;height:1rem;border-radius:50%;
  border:2px solid var(--bg);border-right-color:transparent;animation:spin .7s linear infinite}
@keyframes spin{to{transform:rotate(1turn)}}
@media (prefers-reduced-motion:reduce){.btn[data-loading]::after{animation-duration:2.4s}}
```
In JS, set `disabled`, `aria-disabled="true"`, `data-loading` and `aria-busy="true"` together, and announce completion with a polite live region.

**3. Timeline / stepper with CSS-only "connector fills up to the active step"**
```html
<ol class="tl" aria-label="Progress">
  <li data-completed><span class="tl-dot"></span><h3>Know yourself</h3><p>…</p><span class="tl-sep"></span></li>
  <li data-completed aria-current="step">…</li>
  <li>…</li>
</ol>
```
```css
.tl{list-style:none;margin:0;padding:0 0 0 1.5rem}
.tl li{position:relative;padding-bottom:1.5rem}
.tl-dot{position:absolute;left:-1.5rem;top:.25rem;width:1rem;height:1rem;border-radius:50%;
  border:2px solid color-mix(in srgb,var(--fg) 20%,transparent);box-sizing:border-box}
.tl li[data-completed] .tl-dot{border-color:var(--fg)}
.tl-sep{position:absolute;left:calc(-1.5rem + .4375rem);top:1.5rem;width:2px;height:calc(100% - 1rem - .25rem);
  background:color-mix(in srgb,var(--fg) 12%,transparent)}
.tl li:last-child .tl-sep{display:none}
.tl li:has(+ li[data-completed]) .tl-sep{background:var(--fg)}   /* the coss trick */
```
State is just the `data-completed` attribute on each step. Mark the active one with `aria-current="step"`, because color alone fails WCAG 1.4.1, so add a ✓ glyph or visible "Done" text as well. If the dots become clickable, give each a 48×48 hit area via `::after{inset:-16px}`.

**4. Status tokens (info/success/warning) as tinted chips**
```css
:root{--info:#3b82f6;--success:#10b981;--warning:#f59e0b}
.chip{display:inline-flex;align-items:center;gap:.375rem;padding:.25rem .625rem;border-radius:999px;font-size:.875rem;
  color:var(--fg);background:color-mix(in srgb,var(--tone) 12%,transparent);border:1px solid color-mix(in srgb,var(--tone) 32%,transparent)}
.chip[data-tone=info]{--tone:var(--info)} .chip[data-tone=success]{--tone:var(--success)} .chip[data-tone=warning]{--tone:var(--warning)}
```
Keep the text on `--fg`, not the tone. Amber-500 text on white fails 4.5:1. The hex values are Tailwind's classic 500s and are close approximations of v4's OKLCH palette (approximation, not quoted from coss).

## Gotchas

- **Two libraries, one name.** Blog posts and 21st.dev listings saying "Origin UI" mean the **Radix** legacy set. New coss ui is **Base UI**. The APIs differ (`asChild`/`Slot` vs `render`/`useRender`, `data-state` vs `data-pressed`/`data-disabled`), so don't mix the two in one app.
- **Legacy is frozen.** The Origin snapshot gets "limited support and maintenance" and stays at /origin only "during the transition". Copy the source you want and own it. Don't build on links that may 404.
- **License split.** `apps/origin/` and `apps/ui/` are MIT. The rest of the monorepo (the `www` site, etc.) is AGPL-3.0. Copy only from the MIT directories. Lifting docs-site code into Auctus client work drags in AGPL obligations.
- **Densities are below Kenneth's floor.** Controls are 34–36px on mobile and 28–32px from `sm:`, which is fine for WCAG 2.5.8 (24px) but below the 48px house rule. Override the size classes. Don't trust the defaults on Alt. Ego.
- **Mobile is larger than desktop** (`h-9 sm:h-8`). Anyone used to desktop-first shadcn will read it backwards.
- **Ring lives on the wrapper** (`has-focus-visible:`). If you strip the wrapper with `unstyled`, you lose the visible focus indicator and must restore it yourself (WCAG 2.4.7/2.4.11).
- **`--alpha()`, `--theme()` and `--spacing()` are Tailwind v4-only**. They are copy-paste traps in plain CSS.
- **Fonts silently fall back** when the Next starter's `--font-geist-sans` isn't renamed to `--font-sans`.
- `shadcn@latest` in the docs is a floating alias. Pin it.

## Use / don't use (for Kenneth's stack)

**Use** coss ui primitives (`npx shadcn add @coss/ui`) in new Next.js App Router + Tailwind v4 surfaces where you want a more finished look than stock shadcn: Auctus client portal additions, Wall Street OS, internal dashboards. Base UI is where shadcn-adjacent work is heading, and the tokens drop straight into `globals.css`. **Steal** the alpha-border tokens, the wrapper `:has()` focus ring, the inset highlight and the loading-button pattern everywhere, which costs nothing.

**Don't use** the package in Alt. Ego. It is a single HTML file on Capacitor with no React, so take recipes 1–4 instead. **Don't** start new work on the legacy Origin/Radix set. Mine it for patterns (timeline, stepper, input addons) and port them to Base UI or plain CSS. **Don't** mix coss and stock shadcn Radix components in one app: token names collide but the state attributes differ. Treat the `@coss` registry as a new supply-chain source and send it through **ultron** before it lands in a production repo.

## Sources (URLs actually fetched)

- https://github.com/origin-space/originui (resolved to cosscom/ui; README, license, stars)
- https://coss.com/ui/docs/roadmap.md
- https://coss.com/ui/docs/get-started.md
- https://coss.com/ui/docs/styling.md
- https://raw.githubusercontent.com/cosscom/ui/main/apps/ui/registry/default/ui/input.tsx
- https://raw.githubusercontent.com/cosscom/ui/main/apps/ui/registry/default/ui/button.tsx
- https://raw.githubusercontent.com/cosscom/ui/main/apps/origin/registry/default/ui/timeline.tsx
- Web search "Origin UI renamed coss ui coss.com" (third-party listings, used for corroboration only)
