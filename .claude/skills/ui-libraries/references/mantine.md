# Mantine — batteries-included React component suite (core + hooks + form + dates + charts + notifications + spotlight + schedule) as versioned npm packages, not copy-in source
> Verified 2026-10-18 · `@mantine/core` **9.7.3** (npm `latest`, published 2026-10-17; peers `react`/`react-dom ^19.2.0` re-confirmed; other `@mantine/*` rows below last read at 9.7.2; `legacy` tag 7.17.8) · MIT · author Vitaly Rtishchev; repo `mantinedev/mantine` 31,834 stars, pushed 2026-10-16 · very active (9.0.0 shipped 2026-03-31, minors 9.1–9.7 since)

## What it is
- **Package map (all at 9.7.2, lockstep versions — mismatched `@mantine/*` versions are a peer-dep error):**
  - `@mantine/hooks` — ~80 hook pages in the docs (`useDisclosure`, `useHotkeys`, `useFocusTrap`, `useMove`, `useClickOutside`, `useDebouncedValue/State/Callback`, `useLocalStorage`, `useHeadroom`, `useScrollDirection`, …). Peer: **only `react ^19.2.0`**. No CSS. Usable standalone.
  - `@mantine/core` — ~100+ components. Deps: `clsx`, `type-fest`, `@floating-ui/react`, `react-number-format`, `react-remove-scroll`. Peers: `react`/`react-dom ^19.2.0`, `@mantine/hooks`. Unpacked 10.0 MB / 3,788 files.
  - `@mantine/form` (peer react only — works without core), `@mantine/dates` (peer `dayjs >=1.0.0`), `@mantine/charts` (peer `recharts >=3.2.1`), `@mantine/notifications`, `@mantine/spotlight`, `@mantine/modals`, `@mantine/dropzone`, `@mantine/carousel` (peer `embla-carousel(-react) >=8`), `@mantine/tiptap` (peer `@tiptap/react >=3.3.0`), `@mantine/code-highlight`, `@mantine/nprogress`, `@mantine/schedule` (new in 9.0, needs `@mantine/dates`), plus `@mantine/mcp-server` (docs over MCP).
- **9.0 floor:** React **19.2+** for every package, Tiptap 3+, Recharts 3+. If an app is pinned below React 19.2, you are on 8.x/7.x (`legacy` = 7.17.8).
- **Styling model:** prebuilt **plain CSS** shipped per package (`@mantine/core/styles.css`, also `styles.layer.css` — same rules wrapped in `@layer mantine` — and per-component files under `@mantine/core/styles/*`, e.g. `styles/Button.css`). Components are themed by **CSS variables** (`--mantine-*` globals + component-scoped vars like `--button-height-sm`), set from a JS `theme` object by `MantineProvider`. Your own overrides go in **CSS modules** (docs' recommended path), `classNames`/`styles` props (Styles API), or style props (`mt`, `p`, `c`, `mis`/`mie`/`pis`/`pie` logical props since 9.0). No CSS-in-JS runtime (Emotion was dropped in v7).
- **PostCSS preset** (`postcss-preset-mantine` + `postcss-simple-vars`) is for **your** CSS modules: it provides the `--mantine-breakpoint-*` simple vars and Mantine's mixins/functions (`rem()`, `light-dark()`, hover/breakpoint mixins). The docs call the preset "not required to use it, but highly recommended", so consuming the prebuilt `styles.css` does not need it.

## Setup in Next.js App Router
1. `npm i @mantine/core @mantine/hooks` (+ `@mantine/form @mantine/dates dayjs @mantine/notifications @mantine/spotlight @mantine/charts recharts` as needed).
2. `npm i -D postcss postcss-preset-mantine postcss-simple-vars`. Docs' `postcss.config.cjs` (merge Tailwind's plugin in alongside):
```js
module.exports = {
  plugins: {
    '@tailwindcss/postcss': {},            // house addition for Tailwind v4
    'postcss-preset-mantine': {},
    'postcss-simple-vars': { variables: {
      'mantine-breakpoint-xs': '36em', 'mantine-breakpoint-sm': '48em', 'mantine-breakpoint-md': '62em',
      'mantine-breakpoint-lg': '75em', 'mantine-breakpoint-xl': '88em' } },
  },
};
```
3. `app/layout.tsx` (verbatim shape from the docs — `ColorSchemeScript` is **required even with one scheme**):
```tsx
import '@mantine/core/styles.css';   // or the layered variant, see Tailwind below
import { ColorSchemeScript, MantineProvider, mantineHtmlProps, createTheme } from '@mantine/core';
const theme = createTheme({ primaryColor: 'blue' });
export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" {...mantineHtmlProps}>
      <head><ColorSchemeScript defaultColorScheme="auto" /></head>
      <body><MantineProvider theme={theme} defaultColorScheme="auto">{children}</MantineProvider></body>
    </html>
  );
}
```
4. `next.config.mjs`: `experimental: { optimizePackageImports: ['@mantine/core', '@mantine/hooks'] }` — docs say this is what enables tree-shaking under App Router.
- **RSC rules (docs):** every `@mantine/*` entry point already carries `'use client'`. Mantine components **cannot be server components** — they SSR, then hydrate and ship JS. You may render them from a server file, but **compound syntax (`Popover.Target`, `Tabs.Tab`) throws there** — use `PopoverTarget`/`PopoverDropdown` named exports or put `'use client'` on the file. Hooks in a server file give `useDisclosure ... is not a function`. Function-as-children (`CopyButton`) needs `'use client'`.
- **Links:** `<Button component={Link} href="/x">` (polymorphic `component` prop).
- **Tailwind v4 coexistence (house recipe — not from Mantine docs; verify in one build):** Mantine ships `styles.layer.css` (`@layer mantine {…}`, confirmed). Declare layer order so Tailwind's preflight loses to Mantine and Tailwind utilities beat Mantine:
```css
/* app/globals.css */
@layer theme, base, mantine, components, utilities;
@import "tailwindcss";
@import "@mantine/core/styles.layer.css";
@custom-variant dark (&:where([data-mantine-color-scheme=dark], [data-mantine-color-scheme=dark] *));
@theme inline {
  --color-brand: var(--mantine-primary-color-filled);
  --color-body: var(--mantine-color-body);
  --color-dimmed: var(--mantine-color-dimmed);
}
```
  Then drop the JS `import '@mantine/core/styles.css'`. One source of truth for dark mode: Mantine's `data-mantine-color-scheme` attribute; Tailwind's `dark:` keys off it via the custom variant. Don't also run shadcn's `.dark` class toggle. Use Tailwind for layout/spacing around Mantine components and `className` tweaks; use `theme`/CSS vars for the components' own look — fighting component internals with utilities is where the two systems hurt.

## Token system
- **Theme object → CSS vars.** `createTheme({ primaryColor, colors, fontFamily, headings, radius, defaultRadius, spacing, fontSizes, breakpoints, components, … })` is converted by `MantineProvider` into `--mantine-*` vars on `:root`. Colors are 10-shade tuples (`--mantine-color-blue-0..9`) plus derived semantic vars (`-filled`, `-filled-hover`, `-light`, …). "Virtual colors" let primary differ per scheme.
- **Real defaults (from the CSS-variables list, 353 distinct `--mantine-*` names):**

| Variable | Default |
|---|---|
| `--mantine-scale` | `1` (every size is `calc(x * var(--mantine-scale))`) |
| `--mantine-spacing-xs/sm/md/lg/xl` | 0.625 / 0.75 / 1 / 1.25 / 2 rem |
| `--mantine-font-size-xs/sm/md/lg/xl` | 0.75 / 0.875 / 1 / 1.125 / 1.25 rem |
| `--mantine-radius-xs/sm/md/lg/xl` | 0.125 / 0.25 / 0.5 / 1 / 2 rem; `--mantine-radius-default` = 0.5rem (`md`, changed from `sm` in 9.0) |
| `--mantine-h1..h6-font-size` | 2.125 / 1.625 / 1.375 / 1.125 / 1 / 0.875 rem; `--mantine-heading-font-weight` 700 |
| `--mantine-font-weight-medium` | `600` (was 500 before 9.0) |
| `--mantine-primary-color-filled(-hover)` | `var(--mantine-color-blue-filled(-hover))` |
| `--mantine-breakpoint-sm` | `48em` (xs 36, md 62, lg 75, xl 88 em) |
| `--mantine-z-index-app/modal/popover/overlay/max` | 100 / 200 / 300 / 400 / 9999 |
| `--mantine-color-body` / `-text` | light `#fff` / `#000`; dark `var(--mantine-color-dark-7)` / `var(--mantine-color-dark-0)` |
| `--mantine-color-error` | light `red-6`, dark `red-8` |
| `--mantine-color-dimmed` / `-default-border` | light `gray-6` / `gray-4`; dark `dark-2` / `dark-4` |
| `--mantine-cursor-type` | `default` (buttons don't get `pointer` unless you change it) |

- **Control sizes (from 9.7.2 component CSS):** Button & Input `xs 30 · sm 36 · md 42 · lg 50 · xl 60` px (`--button-height-*`, `--input-height-*`; **default is `sm` = 36px**). Compact buttons 22–40px. ActionIcon `--ai-size-*` `xs 18 · sm 22 · md 28 · lg 34 · xl 44` px, **default `md` = 28px**.
- **Color scheme mechanism:** `MantineProvider` sets `data-mantine-color-scheme="light|dark"` on `<html>`; every component's CSS keys off that attribute. `ColorSchemeScript` sets it before paint (no flash). `useMantineColorScheme()` → `{ colorScheme, setColorScheme, clearColorScheme, … }`; `useComputedColorScheme('light', { getInitialValueInEffect: true })` resolves `auto` to light/dark. Persistence is pluggable via a `colorSchemeManager` (default localStorage). `:root { color-scheme: var(--mantine-color-scheme) }` is in the base CSS, so native controls/scrollbars follow.

## Signature components & hooks worth knowing
- **Forms — `@mantine/form`:** `useForm({ mode: 'uncontrolled', initialValues, validate })` + `form.getInputProps('path')` (now incl. `type: 'radio'`). Nested objects/lists, built-in validators, **async validation** (`form.validating`; `validate()` returns a promise only when async rules exist), and **Standard Schema** via `schemaResolver(zodSchema, { sync: true })` — Zod v4/Valibot/ArkType with no resolver package. This alone replaces shadcn's react-hook-form + `@hookform/resolvers` + `<Form>` wrapper stack.
- **Dates — `@mantine/dates` (dayjs):** `DateInput`, `DatePicker`, `DatePickerInput` (single/multiple/range), `DateTimePicker`, `MonthPicker(Input)`, `YearPicker(Input)`, `TimeInput`, `TimePicker`, `TimeGrid`, `MiniCalendar`, `Calendar`, `InlineDateTimePicker`. shadcn has a calendar + popover recipe; Mantine has the whole family with keyboard support.
- **Schedule — `@mantine/schedule` (9.0):** `Schedule`, `DayView`, `WeekView`, `MonthView`, `YearView`, `MobileMonthView`; 9.7 added event overlap mode and drop validation. A calendar-of-events UI without FullCalendar.
- **Notifications — `@mantine/notifications`:** imperative `notifications` API; 9.7 added **`notifications.promise(p, { loading, success: v => ({…}), error: e => ({…}) })`** and an auto-close progress bar; since 9.0 hovering any toast pauses all timers.
- **Spotlight — `@mantine/spotlight`:** the Cmd+K command palette as a package (imperative `spotlight.open()` imported from `@mantine/spotlight`; the docs site itself opens it with Ctrl+K).
- **Charts — `@mantine/charts` (Recharts 3):** Area, Bar, BarsList, Bubble, Bullet, **Candlestick**, Composite, Donut, Funnel, Gauge, Heatmap, Line, Matrix, Pie, Radar, RadialBar, **Sankey**, Scatter, Sparkline, Sunburst, Treemap, Waffle. Wider than shadcn's chart wrappers; Candlestick/Sankey/Heatmap are directly useful for Wall Street OS / Kenny-style views.
- **Other packages:** Modals manager, Dropzone, Rich text editor (Tiptap 3, image upload in 9.7), CodeHighlight, Carousel, NavigationProgress, Lightbox.
- **Core worth knowing:** `AppShell` (static mode 9.0, **resizable sections 9.7** — the cockpit/sidebar layout in one component), `Combobox` (now virtualized), `Tree` (controlled state), `OverflowList`, `Scroller`, `FloatingWindow`, `Marquee`, 9.7's `Tour`, `Toolbar`, `Toggle`, **`JsonViewer`**; inputs got a `loading` state in 9.0.
- **Hooks package highlights:** `useHotkeys` (+ `getHotkeyHandler([...])` from `@mantine/hooks` for `onKeyDown` or `addEventListener`), `useFocusTrap`, `useMove`, `useClickOutside`, `useDebouncedValue`, `useLocalStorage` (returns real value only after mount — documented), `useHeadroom` (9.0: returns `{ pinned, scrollProgress }`), `useScrollDirection`, `useCollapse`, `useFloatingWindow`, `useScroller`.
- **Agent tooling:** `@mantine/mcp-server` (tools `list_items`, `get_item_doc`, `get_item_props`, `search_docs`) and "Mantine skills for Claude Code and Codex" (9.0). Per CLAUDE.md §6: pin the version (never `npx -y` floating) and route through **ultron** before it lands in `.mcp.json`.

## Mantine vs shadcn decision rule
Default stays **shadcn** (see `shadcn.md`). Pick **Mantine** for a *new* app when **all three** hold:
1. **Internal or operator-facing** (cockpit, admin, CRUD back office) — brand differentiation is not the point; Mantine's look is recognizably "Mantine" unless you invest in a theme.
2. **≥3 of these surfaces are needed:** nested/array forms with async or schema validation · date/range/time pickers · toasts with promise states · Cmd+K palette · modals manager · charts beyond line/bar (Candlestick, Sankey, Heatmap, Treemap) · event calendar (`schedule`) · rich text · file dropzone · resizable AppShell. In shadcn each is a separate dependency (react-hook-form, date lib, toast lib, cmdk, …) you assemble, style and keep in sync; in Mantine it's one lockstep version bump.
3. **Tailwind isn't load-bearing** for the component layer — you're fine theming via `createTheme` + CSS vars, with Tailwind only for page layout.

Stay on **shadcn** when: customer-facing/brand-forward (Auctus portal, marketing surfaces), RSC-heavy pages where static markup should ship zero JS (shadcn's Card/Badge stay server components; **every Mantine component is a client component**), you want to own and edit component source, or the codebase already has shadcn — **don't migrate a live app** (Auctus portal is live with Stripe; churn > benefit).

**Hybrid that's almost always fine:** `@mantine/hooks` (and `@mantine/form`, peer react only) inside a shadcn app. No CSS, no provider, no styling conflict. Don't mount `@mantine/core` components inside a shadcn app — two token systems, two dark-mode mechanisms, two focus styles.
Applied: **Wall Street OS** (M&A SaaS, form/date/table-heavy, internal) is the strongest Mantine candidate *if* rebuilt; **PropSignal**/**Auctus portal** stay shadcn; new JARVIS cockpits are a coin-flip decided by rule 2.

## Replicate without the dependency
For Alt. Ego (vanilla HTML on Capacitor — Mantine can't ship there). These reproduce the *behavior* of three hooks; not Mantine's code.

**1. `useHotkeys` → `hotkeys(map)`** (`mod` = Cmd on Apple, Ctrl elsewhere; ignores typing in fields by default):
```js
const IS_MAC = /Mac|iPhone|iPad/.test(navigator.platform || navigator.userAgent);
const IGNORE = new Set(['INPUT', 'TEXTAREA', 'SELECT']);
function match(combo, e) {
  const parts = combo.toLowerCase().split('+');
  const key = parts.pop();
  const want = { mod: false, ctrl: false, meta: false, alt: false, shift: false };
  parts.forEach(p => { want[p] = true; });
  const ctrl = want.ctrl || (want.mod && !IS_MAC), meta = want.meta || (want.mod && IS_MAC);
  return e.key.toLowerCase() === key && e.ctrlKey === ctrl && e.metaKey === meta &&
         e.altKey === want.alt && e.shiftKey === want.shift;
}
export function hotkeys(map, { allowInFields = [] } = {}) {
  const onKey = (e) => {
    const t = e.target;
    const inField = IGNORE.has(t.tagName) || t.isContentEditable;
    for (const [combo, fn] of Object.entries(map)) {
      if (!match(combo, e) || (inField && !allowInFields.includes(combo))) continue;
      e.preventDefault(); fn(e); return;
    }
  };
  document.addEventListener('keydown', onKey);
  return () => document.removeEventListener('keydown', onKey);
}
// const off = hotkeys({ 'mod+k': openPalette, 'escape': closePalette }, { allowInFields: ['escape'] });
```

**2. `useFocusTrap` → `trapFocus(el)`** (modal/sheet: focus first `[data-autofocus]` or tabbable, cycle Tab, restore focus on release — WCAG 2.4.3 / 2.1.2):
```js
const TABBABLE = 'a[href],area[href],button:not([disabled]),input:not([disabled]):not([type=hidden]),' +
  'select:not([disabled]),textarea:not([disabled]),[tabindex]:not([tabindex="-1"]),[contenteditable="true"]';
export function trapFocus(el, { onEscape } = {}) {
  const prev = document.activeElement;
  const items = () => [...el.querySelectorAll(TABBABLE)].filter(n => n.getClientRects().length > 0);
  (el.querySelector('[data-autofocus]') || items()[0] || (el.tabIndex = -1, el)).focus();
  const onKey = (e) => {
    if (e.key === 'Escape' && onEscape) { e.preventDefault(); onEscape(); return; }
    if (e.key !== 'Tab') return;
    const list = items(); if (!list.length) { e.preventDefault(); return; }
    const first = list[0], last = list[list.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  };
  el.addEventListener('keydown', onKey);
  return () => { el.removeEventListener('keydown', onKey); prev && prev.focus && prev.focus(); };
}
```

**3. `useMove` → `move(el, onChange)`** (normalized 0–1 x/y for sliders, color pads, scrubbers; pointer capture; **keyboard added** because a pointer-only control fails WCAG 2.1.1 — set `role="slider"` + `aria-valuenow` yourself):
```js
export function move(el, onChange, { step = 0.05 } = {}) {
  let pos = { x: 0, y: 0 };
  const clamp = v => Math.min(1, Math.max(0, v));
  const set = (p) => { pos = { x: clamp(p.x), y: clamp(p.y) }; onChange(pos); };
  const fromEvent = (e) => { const r = el.getBoundingClientRect();
    set({ x: (e.clientX - r.left) / r.width, y: (e.clientY - r.top) / r.height }); };
  const down = (e) => { el.setPointerCapture(e.pointerId); fromEvent(e); el.addEventListener('pointermove', fromEvent); };
  const up = (e) => { el.releasePointerCapture?.(e.pointerId); el.removeEventListener('pointermove', fromEvent); };
  const key = (e) => {
    const d = { ArrowLeft: [-step, 0], ArrowRight: [step, 0], ArrowUp: [0, -step], ArrowDown: [0, step] }[e.key];
    if (d) { e.preventDefault(); set({ x: pos.x + d[0], y: pos.y + d[1] }); }
  };
  el.style.touchAction = 'none';            // stop the WebView from scrolling while dragging
  el.tabIndex = 0;
  el.addEventListener('pointerdown', down); el.addEventListener('pointerup', up);
  el.addEventListener('pointercancel', up); el.addEventListener('keydown', key);
  return () => { ['pointerdown', 'pointerup', 'pointercancel', 'keydown'].forEach((t, i) =>
    el.removeEventListener(t, [down, up, up, key][i])); el.removeEventListener('pointermove', fromEvent); };
}
```
Make the element ≥48×48px (track height can be visual-only; pad the hit area).

## Gotchas
- **48px floor vs defaults:** Button/Input default `sm` = **36px**, ActionIcon default `md` = **28px**, and ActionIcon's largest named size `xl` is only **44px**. Only Button/Input `lg` (50px) clears 48. Fix globally, not per call site: set default `size: 'lg'` via theme `components` default props (`Button.extend({ defaultProps: {...} })` inside `createTheme({ components })`, per the default-props docs), or under `@media (pointer: coarse)` override the *size-scale* vars on the component root (`--button-height-sm: 48px; --input-height-sm: 48px; --ai-size-md: 48px`) — override the scale vars, not `--button-height`, because the `size` prop sets the latter inline. Static classes like `.mantine-Button-root` exist on every Styles API component (styles-api docs, "Static classes"). Do **not** raise `--mantine-scale` to 1.333 to get 48px — it inflates spacing, type and radii too.
- **Default cursor:** `--mantine-cursor-type: default` — buttons show an arrow. Set theme `cursorType: 'pointer'` (`'default' | 'pointer'`, default `'default'`, confirmed in default-theme.ts) if you want the web convention.
- **Everything is client JS.** No server-component Mantine; compound `X.Y` syntax breaks in server files. Budget the hydration cost on data pages; keep heavy tables/markup in RSC and island the Mantine bits.
- **Bundle:** `@mantine/core` is 10 MB unpacked; real cost depends on tree-shaking — set `optimizePackageImports` or App Router may pull the barrel. Global `styles.css` ships CSS for every core component; per-component `@mantine/core/styles/*.css` imports exist (base set every component needs: `styles/baseline.css`, `default-css-variables.css`, `global.css`, imported first; then dependency files before dependents, e.g. `UnstyledButton.css` before `Button.css`).
- **Every package except hooks needs its own CSS import** (docs). Forgetting `@mantine/dates`/`notifications` styles renders unstyled popovers with no error.
- **9.0 breaking changes to watch in old snippets:** `Collapse in` → `expanded`; `Text`/`Anchor` `color` prop removed (use `c`); `createPolymorphicComponent` → `polymorphic`; `TypographyStylesProvider` → `Typography`; `positionDependencies` removed; `useHeadroom` returns an object; default radius `sm`→`md`; medium weight 500→600; `light` variant now opaque (contrast). AI-generated Mantine code is often v7-era — check against 9.x.
- **`ColorSchemeScript` + `mantineHtmlProps` are mandatory** in the root layout or you get hydration warnings/flash; it's required even for a single-scheme app.
- **`useLocalStorage` returns the default on first render** (SSR-safe by design) — don't branch layout on it before mount.
- **Stale `next` dist-tag** (`9.5.1-alpha.1` while latest is 9.7.2) — never install `@mantine/core@next`.
- **Two styling systems** if you add Tailwind: preflight vs Mantine baseline and utility-vs-component specificity. Use the layer order above; keep Tailwind to layout.

## Use / don't use
- **Wall Street OS / new internal CRUD tools or cockpits:** USE when the decision rule's ≥3-surface test passes. Theme once (`createTheme`: primaryColor, fontFamily, defaultRadius, `cursorType`), fix control heights for 48px, Tailwind only for layout.
- **Auctus portal, PropSignal (existing shadcn, live):** DON'T migrate. DO add `@mantine/hooks` / `@mantine/form` (`schemaResolver` + Zod v4) where they remove hand-rolled code.
- **Alt. Ego (vanilla HTML/Capacitor):** DON'T install (React-only). DO steal recipes 1–3 above, and the idea of size-scale CSS vars (`--x-height-sm/md/lg`) multiplied by one `--scale` knob.
- **Marketing / brand surfaces:** DON'T — the default aesthetic reads as generic SaaS admin.
- **MCP server / Claude skills from Mantine:** only pinned and ultron-audited (§6).

## Sources
- https://registry.npmjs.org/@mantine/core/latest and https://registry.npmjs.org/@mantine/core (version, deps, peers, dist-tags, publish times)
- https://registry.npmjs.org/@mantine/{hooks,dates,form,charts,notifications,spotlight,modals,dropzone,tiptap,code-highlight,carousel,nprogress,schedule}/latest
- https://api.github.com/repos/mantinedev/mantine (stars, pushed_at, license)
- https://mantine.dev/llms.txt (doc index: package/component/hook names)
- https://mantine.dev/llms/guides-next.md
- https://mantine.dev/llms/q-server-components.md
- https://mantine.dev/llms/styles-css-variables-list.md
- https://mantine.dev/llms/theming-color-schemes.md
- https://mantine.dev/llms/styles-variants-sizes.md
- https://mantine.dev/llms/q-are-mantine-components-accessible.md
- https://mantine.dev/llms/changelog-9-0-0.md and https://mantine.dev/llms/changelog-9-7-0.md
- https://mantine.dev/llms/{styles-postcss-preset,x-spotlight,hooks-use-hotkeys,theming-default-props,theming-theme-object,styles-css-files-list,styles-styles-api,getting-started}.md
- https://raw.githubusercontent.com/mantinedev/mantine/master/packages/@mantine/core/src/core/MantineProvider/default-theme.ts (`cursorType: 'default'`)
- https://unpkg.com/@mantine/core@9.7.2/styles/Button.css, /Input.css, /ActionIcon.css, /styles.layer.css (control heights, `@layer mantine`)
