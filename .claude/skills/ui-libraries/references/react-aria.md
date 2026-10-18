# React Aria — Adobe's behavior-and-accessibility layer: hooks (`react-aria`) plus unstyled components (`react-aria-components`)

> Verified 2026-10-16 · `react-aria-components` (RAC) 1.22.1 (published 2026-10-09) · `react-aria` hooks 3.53.1 (2026-10-09) · **Apache-2.0** · maintained by Adobe in `adobe/react-spectrum` (same monorepo as React Spectrum S2, which released S2 1.8.0 on Oct 9) · very active: RAC 1.21.0 on Sep 4 (NavigationTree, Menu async loading and empty states) and 1.22.0 on Oct 8–9 (new **Sheet**, Turbopack support in the locales plugin, overlay placement that accounts for the virtual keyboard). Docs moved to **react-aria.adobe.com** (old `react-spectrum.adobe.com/react-aria/*` URLs 301 there).

npm also carries `3.0.0-nightly-*` tags on both `react-aria` and `react-aria-components` (latest 2026-10-08). What they mean, such as a coming unified major, is UNVERIFIED. The GitHub releases page doesn't mention it.

## What it is

Two layers over the same engine:
- **Hooks (`react-aria`, plus `@react-aria/*` packages):** `usePress`, `useFocusRing`, `FocusScope`, `useButton`, `useDialog`, `usePreventScroll`, and more. Each returns props you spread onto your own DOM, so you own the markup completely. This is the layer other libraries build on: **Headless UI 2.2.10 depends on `@react-aria/focus` and `@react-aria/interactions`** (from its package.json).
- **Components (RAC):** compound components (`DialogTrigger > Button + ModalOverlay > Modal > Dialog > Heading`). Each renders a default class `react-aria-<Name>` (e.g. `react-aria-ListBoxItem`) and exposes state as data attributes plus render props.
- **Styling attaches through:** `data-*` state attributes (`data-hovered`, `data-pressed`, `data-focused`, `data-focus-visible`, `data-selected`, `data-disabled`, `data-entering`, `data-exiting`, `data-placement`). `className`/`style` can be functions of state (`className={({isSelected}) => …}`). Some components expose CSS vars (`--trigger-width` on Popover). Passing a custom `className` replaces the default class.
- **What sets it apart:** i18n and RTL are first-class (locale-aware dates, numbers, and collation; `start`/`end` placement mirrors in RTL), and **interactions are normalized across mouse, touch, keyboard, and screen-reader virtual clicks**.

## Setup in Next.js App Router + Tailwind v4

```bash
npm install react-aria-components
npm install tailwindcss-react-aria-components        # optional Tailwind plugin
npm install -D @react-aria/optimize-locales-plugin   # trims locale data
```
```css
/* globals.css (Tailwind v4) */
@import "tailwindcss";
@plugin "tailwindcss-react-aria-components";   /* enables selected:, pressed:, focus-visible: etc. without data- prefix */
```
- **"use client" is on you.** No `'use client'` directive was found in RAC's dist (checked `react-aria-components@1.22.1/dist/private/Dialog.js`). The docs' example files start with `'use client'` themselves. Wrap every RAC usage in your own client component.
- **Locale / SSR (docs' Next.js section):** in `app/layout.tsx`, read `accept-language` via `headers()` and set `lang` and `dir` on `<html>` (use `isRTL` from `react-aria-components/I18nProvider`). Pass the locale into a `"use client"` `app/provider.tsx` that renders `<I18nProvider locale={…}>`. The server and client locale must match, or you get hydration mismatches.
- **Bundle:** on Next ≥ 15.4, spread `optimizeLocales.turbopack({ locales: ['en-US'] })` into `turbopack.rules` in `next.config.ts`.
- **CSP:** if you use a nonce, add `<meta property="csp-nonce">`. React Aria reads it.
- **Client routers:** use the `render` prop described in the Link docs.
- Tailwind v3 needs plugin 1.x registered in `tailwind.config.js`.

## The behavior it gets right

**Press normalization (`usePress`, used by every RAC button-like part).** From the "Building a button" post:
- It clears the sticky `:active` look when a finger drags off the target.
- It ignores the duplicate emulated mouse events after touch.
- It doesn't wait for the double-tap click delay.
- It cancels the press on drag-off and restarts it on drag-back. Scroll or interruptions cancel touches.
- It double-checks iOS `pointerup` events that fire off-target.
- During a touch press it applies `user-select: none` to the page, because iOS long-press can select nearby text even with `user-select: none` on the button.
- It ignores held-key `keydown` repeats, so holding Enter can't open a menu and then select an item.
- It handles screen-reader virtual clicks (a `click` with no preceding pointer or key events) with a `virtual` pointerType.
- API: `onPressStart`, `onPressEnd`, `onPress`, returns `{ pressProps, isPressed }`.

**Hover that ignores touch.** `data-hovered`, `data-pressed`, and `data-focused` "behave consistently across mouse, touch, and keyboard". No sticky hover after a tap.

**Focus ring.** `data-focus-visible` only shows for keyboard-style focus.

**FocusScope.** `contain` keeps focus inside (modal). `restoreFocus` returns focus to the element focused at mount. `autoFocus` focuses the first focusable element. `useFocusManager()` supports e.g. `focusNext({wrap: true})` / `focusPrevious` (shown in the Toolbar example).

**Modal.**
- `isDismissable` closes on outside interaction (default false). `isKeyboardDismissDisabled` (default false). `shouldCloseOnInteractOutside(el)` filters outside interactions.
- "Focus is not moved into the dialog until the animation completes" (Dialog `isEntering`).
- Example sizing uses `--visual-viewport-height` (Modal max-height and position) and `--page-height` (overlay height).

**Menu.** `MenuTrigger trigger="longPress"` opens on long press, with Alt+▼ as the keyboard equivalent. Item `textValue` is "used for features like typeahead". `selectionMode` and `onAction` cover selection and actions.

**Sheet (new in 1.22.0).**
- `position`: `bottom` (default), `top`, `left`, `right`, `start`, `end`, `center`. `start`/`end` mirror in RTL.
- `swipeDirection`, `swipeAnimation`, `swipeAnimationRange`, `snapPoints` (px or CSS lengths; opens at the first), `preventDismissal` (blocks Escape, outside, and swipe), `stackAnimation`.
- `SheetContent` has role `dialog` or `alertdialog`.

**Overlays + virtual keyboard.** 1.22.0 added overlay placement that accounts for the on-screen keyboard (per the release notes).

## Styling hooks

| Hook | What it is (verified on the styling page unless noted) |
|---|---|
| `data-hovered` / `data-pressed` / `data-focused` | normalized interaction states |
| `data-focus-visible` | keyboard-modality focus |
| `data-selected` / `data-disabled` | collection and item state |
| `data-entering` / `data-exiting` | animation phases. `data-entering` applies **for one frame** as the starting state. Put the transition in the default state. |
| `data-placement` | popover side: `top \| bottom \| left \| right` |
| `--trigger-width` | on Popover, to match the trigger width |
| `react-aria-<Name>` | default class, replaced by a custom `className` |
| Sheet (from page CSS, no API table) | `data-position`, `data-swipe-direction`, `data-has-descendants`, `data-stack-index` (backdrop), `data-expanded` (overlay) |
| Menu item (from page CSS) | `data-focused`, `data-pressed`, `data-open`, `data-disabled`, `data-selection-mode` |

```tsx
"use client";
import { Button, ListBox, ListBoxItem, Popover, Select, SelectValue } from "react-aria-components";

export function WorldSelect() {
  return (
    <Select aria-label="World">
      <Button className="min-h-12 rounded-xl bg-white/10 px-4 pressed:scale-[.98] focus-visible:outline-2 focus-visible:outline-violet-400">
        <SelectValue />
      </Button>
      <Popover className="w-(--trigger-width) rounded-xl bg-zinc-900 transition duration-200 entering:opacity-0 entering:scale-95 exiting:opacity-0">
        <ListBox className="p-1 outline-none">
          <ListBoxItem className="min-h-12 rounded-lg px-3 py-3 hovered:bg-white/5 selected:bg-violet-500/20 disabled:opacity-40">Astra</ListBoxItem>
          <ListBoxItem className="min-h-12 rounded-lg px-3 py-3 hovered:bg-white/5 selected:bg-violet-500/20">Higher-Self</ListBoxItem>
        </ListBox>
      </Popover>
    </Select>
  );
}
```
The bare variants (`pressed:`, `entering:`, `selected:`) need the plugin. Without it, write `data-[pressed]:`.

## Replicate without the dependency (vanilla, Alt. Ego single-file)

### 1. `press()`: usePress semantics for a native `<button>`
```css
.btn { touch-action: manipulation; -webkit-tap-highlight-color: transparent; min-height: 48px; min-width: 48px; }
.btn[data-pressed] { transform: scale(.97); }
.btn[data-hovered] { background: rgb(255 255 255 / .08); }   /* mouse only, never sticky on touch */
```
```js
function press(el, onPress) {
  let active = null, suppressUntil = 0, restoreSelect = null, kb = false;
  const flag = (n, on) => (on ? el.setAttribute(n, '') : el.removeAttribute(n));
  const inside = (e) => { const r = el.getBoundingClientRect();
    return e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom; };

  el.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') flag('data-hovered', true); });
  el.addEventListener('pointerleave', (e) => { if (e.pointerType === 'mouse') flag('data-hovered', false); });

  el.addEventListener('pointerdown', (e) => {
    if (e.button !== 0 || active || el.disabled) return;
    active = { id: e.pointerId, type: e.pointerType, over: true };
    flag('data-pressed', true);
    if (e.pointerType === 'touch') {                  // iOS long-press text-selection guard
      const s = document.documentElement.style, prev = s.webkitUserSelect;
      s.webkitUserSelect = 'none'; restoreSelect = () => { s.webkitUserSelect = prev; };
    }
    document.addEventListener('pointermove', onMove);
    document.addEventListener('pointerup', onUp);
    document.addEventListener('pointercancel', onCancel);
  });
  // Touch pointers are implicitly captured to the target, so pointerleave won't tell you the finger
  // left. Hit-test the rect instead.
  function onMove(e) {
    if (!active || e.pointerId !== active.id) return;
    const over = inside(e);
    if (over !== active.over) { active.over = over; flag('data-pressed', over); }
  }
  function finish() {
    flag('data-pressed', false);
    document.removeEventListener('pointermove', onMove);
    document.removeEventListener('pointerup', onUp);
    document.removeEventListener('pointercancel', onCancel);
    if (restoreSelect) { const r = restoreSelect; restoreSelect = null; setTimeout(r, 300); }
    active = null;
  }
  function onUp(e) {
    if (!active || e.pointerId !== active.id) return;
    const hit = inside(e), type = active.type;
    finish();
    if (hit) { suppressUntil = performance.now() + 600; onPress({ pointerType: type, target: el }); }
  }
  function onCancel(e) { if (active && e.pointerId === active.id) finish(); } // browser took over (scroll)

  el.addEventListener('keydown', (e) => {
    if (e.key !== 'Enter' && e.key !== ' ') return;
    if (e.repeat) { e.preventDefault(); return; }    // held key must not re-fire
    kb = true; flag('data-pressed', true);
  });
  el.addEventListener('keyup', (e) => { if (e.key === 'Enter' || e.key === ' ') flag('data-pressed', false); });
  // Pointer clicks have detail >= 1 and were handled on pointerup. detail === 0 means keyboard
  // activation of a <button>, or a screen-reader virtual click.
  el.addEventListener('click', (e) => {
    if (e.detail !== 0 || performance.now() < suppressUntil) return;
    onPress({ pointerType: kb ? 'keyboard' : 'virtual', target: el });
    kb = false;
  });
}
// press(document.querySelector('#start-quest'), (e) => console.log('pressed via', e.pointerType));
```

### 2. Global input modality → `data-focus-visible` (works for programmatic focus too)
```js
// Native :focus-visible is fine for plain tabbing. This version also marks programmatic focus moves
// (e.g. focus returned to a trigger after Escape) as keyboard focus, the way React Aria tracks modality.
(() => {
  let modality = 'pointer';
  addEventListener('keydown', (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey || e.key === 'Shift' || e.key === 'Meta' || e.key === 'Control' || e.key === 'Alt') return;
    modality = 'keyboard';
  }, true);
  addEventListener('pointerdown', () => { modality = 'pointer'; }, true);
  document.addEventListener('focusin', (e) => {
    e.target.setAttribute('data-focused', '');
    if (modality === 'keyboard') e.target.setAttribute('data-focus-visible', '');
  });
  document.addEventListener('focusout', (e) => {
    e.target.removeAttribute('data-focused');
    e.target.removeAttribute('data-focus-visible');
  });
})();
/* CSS: [data-focus-visible] { outline: 2px solid #a78bfa; outline-offset: 2px; } */
```

### 3. Ref-counted, iOS-safe scroll lock (for stacked overlays)
```js
// The document technique: position:fixed on body with a negative top preserves the scroll position,
// and iOS can't scroll a fixed body. For Alt. Ego, if the app scrolls inside a container
// (e.g. <main id="app">) rather than the document, pass that element instead.
// React Aria's usePreventScroll also ref-counts and runs an iOS-specific routine. Its exact technique
// differs and is UNVERIFIED here (source not fetched).
let lockCount = 0, unlockFn = null;
function lockScroll(scroller = document.scrollingElement) {
  if (lockCount++ > 0) return;
  if (scroller === document.scrollingElement) {
    const y = scrollY, b = document.body.style, h = document.documentElement.style;
    const prev = { pos: b.position, top: b.top, w: b.width, of: h.overflow };
    b.position = 'fixed'; b.top = `-${y}px`; b.width = '100%'; h.overflow = 'hidden';
    unlockFn = () => { b.position = prev.pos; b.top = prev.top; b.width = prev.w; h.overflow = prev.of; scrollTo(0, y); };
  } else {
    const prev = scroller.style.overflow;
    scroller.style.overflow = 'hidden';
    unlockFn = () => { scroller.style.overflow = prev; };
  }
}
function unlockScroll() {
  if (lockCount === 0 || --lockCount > 0) return;
  unlockFn && unlockFn(); unlockFn = null;
}
/* CSS for scrollable regions inside overlays (stops scroll chaining; iOS Safari 16+ per caniuse):
   .overlay-scroll { overflow: auto; overscroll-behavior: contain; } */
```

### 4. `--visual-viewport-height`: keep modals above the iOS keyboard
```js
(() => {
  const root = document.documentElement, vv = window.visualViewport;
  const sync = () => {
    root.style.setProperty('--visual-viewport-height', (vv ? vv.height : innerHeight) + 'px');
    root.style.setProperty('--page-height', document.documentElement.scrollHeight + 'px');
  };
  if (vv) { vv.addEventListener('resize', sync); vv.addEventListener('scroll', sync); }
  addEventListener('resize', sync); sync();
})();
```
```css
.modal {
  position: fixed; left: 50%; top: calc(var(--visual-viewport-height, 100dvh) / 2);
  transform: translate(-50%, -50%);
  max-height: calc(var(--visual-viewport-height, 100dvh) * .9); overflow: auto;
}
```
RAC's Modal example uses these two variable names but doesn't show how they're set. This recipe sets equivalents itself.

## Gotchas

- **Bundle weight:** bundlephobia measures the whole `react-aria-components@1.22.1` at 990.7 kB min / 279.1 kB gzip. You only pay for what you import, but RAC is the heaviest of the four per component. Exact per-component cost is UNVERIFIED. Locale data is the classic bloat; use `@react-aria/optimize-locales-plugin`.
- **No `'use client'` in dist.** Import RAC directly in a Server Component file and the build breaks. Always wrap.
- **iOS 26 scroll-lock bug, open:** #9172 "Bug in usePreventScroll hook" (opened 2025-11-12, label "needs investigation"). On iOS 26 Safari the modal shifts up after focusing a date input, dismissing the keyboard, and refocusing. iOS 18 isn't affected. A 2026-07-01 comment says "Likely fixed by" PR #10102 (UNVERIFIED). The reporter's workaround: scroll the document back to top on debounced `visualViewport` scroll.
- **`data-entering` lasts one frame.** Put the transition on the base state. Keyframes on entering/exiting can't be interrupted and jump on a fast open/close (docs).
- **Custom `className` drops the default `react-aria-*` class.** Vanilla CSS targeting `.react-aria-Select` silently stops matching.
- **Custom triggers** (`<Pressable>`) must forward `ref`, spread props, and have an interactive role.
- **Apache-2.0**, not MIT. Commercial use is fine, but keep the license/NOTICE text when you vendor code. Any copied snippet carries the obligation.

## Use / don't use (Kenneth's stack)

- **Use** for Next.js prod surfaces that need **complex, form-heavy, i18n widgets**: DatePicker, ComboBox, NumberField, Table, Tree, drag-and-drop. Also when WCAG 2.2 AA must be defensible in an audit, since it's the most rigorous of the four. Good for the Auctus portal and Wall Street OS data tables.
- **Use the hooks layer** (`react-aria`) when you already own the markup and just want press, focus, or overlay behavior. It's lighter than RAC.
- **Skip** for quick dark-page prototypes. Radix or Base UI are faster to style, and RAC's plugin variants are one more thing to learn.
- **Don't use** in Alt. Ego prod. Steal recipe 1 (`press()`, the single most valuable behavior for a Capacitor app: no sticky hover, no ghost activations, scroll cancels the press) and recipe 4 (visual-viewport var for keyboard-safe modals).

## Sources

- https://registry.npmjs.org/react-aria-components/latest
- https://registry.npmjs.org/-/package/react-aria/dist-tags and https://registry.npmjs.org/-/package/react-aria-components/dist-tags
- https://github.com/adobe/react-spectrum/releases
- https://react-aria.adobe.com/getting-started
- https://react-aria.adobe.com/styling
- https://react-aria.adobe.com/frameworks
- https://react-aria.adobe.com/Modal
- https://react-aria.adobe.com/Menu
- https://react-aria.adobe.com/Sheet
- https://react-aria.adobe.com/FocusScope
- https://react-aria.adobe.com/usePress
- https://react-aria.adobe.com/blog/building-a-button-part-1
- https://github.com/adobe/react-spectrum/issues/9172
- https://registry.npmjs.org/@headlessui/react/latest (shows the `@react-aria/*` dependency)
- https://unpkg.com/react-aria-components@1.22.1/dist/private/Dialog.js (checked for `'use client'`)
- https://bundlephobia.com/api/size?package=react-aria-components@1.22.1
