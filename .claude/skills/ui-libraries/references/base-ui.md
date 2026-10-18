# Base UI — MUI's unstyled React component library, from the Radix + Floating UI + Material UI people

> Verified 2026-10-16 · `@base-ui/react` 1.9.0 (published 2026-10-09) · **stable since v1.0.0 on 2025-12-11** · MIT · maintained by MUI (README team: Colm Tuite, Marija Najdova, Flavien Delangle, James Nelson, Jenna Smith, Michał Dudak, Aarón García) · roughly monthly minors in 2026: 1.5.0 May 19, 1.6.0 Jun 18, 1.7.0 Aug 4, 1.8.0 Sep 4, 1.9.0 Oct 9 · GitHub 11.2k stars, 333 open issues, 134 open PRs.

The old package `@base-ui-components/react` is deprecated on npm with "Package was renamed to @base-ui/react". 1.0 shipped 35 unstyled components. Notable since then: `OTPField` became stable (1.6.0), Accordion keyboard nav was aligned to APG (1.6.0), `Drawer.VirtualKeyboardProvider` arrived (1.6.0), `ScrollArea.Thumb` got overscroll feedback on WebKit (1.7.0), Combobox got `createItems` (1.8.0), and Menu got filtering in preview (1.9.0). The only rename flagged recently is `OTPField.Root` `sanitizeValue` → `normalizeValue` (1.5.0).

## What it is

- **Headless compound components**, same shape as Radix (`Dialog.Root / Trigger / Portal / Backdrop / Viewport / Popup / Title / Description / Close`), but with **explicit Positioner and Popup layers** for floating parts (`Popover.Portal > Popover.Positioner > Popover.Popup`).
- **`render` prop instead of `asChild`.** Element form: `<Menu.Trigger render={<MyButton size="md" />}>`. Function form: `render={(props, state) => <span {...props}>…</span>}`. The custom component "must forward the `ref`, and spread all the received props on its underlying DOM node."
- **State-aware `className` and `style`:** both accept a function of `state` (`className={(state) => state.checked ? 'on' : 'off'}`).
- **Boolean data attributes, not a `data-state` enum:** `data-open`, `data-closed`, `data-checked`, `data-highlighted`, `data-starting-style`, `data-ending-style`, `data-side`, `data-align`. CSS vars like `--available-height`, `--anchor-width`, `--transform-origin`.
- **Rich change events:** `onOpenChange(open, eventDetails)`, where `eventDetails.reason` is one of `trigger-press | outside-press | escape-key | close-press | focus-out | imperative-action | none`. Also `cancel()`, `allowPropagation()`, `preventUnmountOnClose()`.
- **Deps:** `@floating-ui/react-dom`, `@floating-ui/utils`, `@base-ui/utils`, `use-sync-external-store`, `@babel/runtime`. Optional peers `date-fns` and `@date-fns/tz` for date parts.

## Setup in Next.js App Router + Tailwind v4

```bash
npm install @base-ui/react
```
```tsx
import { Dialog } from "@base-ui/react/dialog";   // per-component subpath (docs style)
```
```css
/* globals.css: required for portaled popups to stack correctly */
.root { isolation: isolate; }          /* put className="root" on the wrapper inside <body> */
body { position: relative; }           /* iOS 26+ Safari backdrop fix, see Gotchas */
```
- **"use client":** module files ship with `'use client';` (verified in `@base-ui/react@1.9.0/dialog/root/DialogRoot.mjs`). Same practical rule as Radix: stateful usage goes in your own client component.
- **React:** peer `^17 || ^18 || ^19`.
- **Tailwind v4:** presence attributes map straight to bare variants: `data-highlighted:bg-neutral-950`, `data-open:`, `data-starting-style:opacity-0`. Read vars with `max-h-(--available-height)` and `origin-(--transform-origin)`.

## The behavior it gets right

**Dialog / AlertDialog.**
- `modal` has three settings. `true` traps focus, locks page scroll, and disables outside pointer interaction. `false` leaves the page interactive. `'trap-focus'` traps focus but leaves scroll and outside pointer interaction alone.
- `disablePointerDismissal` stops outside presses from closing it.
- `initialFocus` / `finalFocus` accept a boolean, a ref, or a function of interaction type (`mouse | touch | pen | keyboard`).
- **By default, a touch-opened dialog focuses the popup itself, not the first tabbable.** That keeps the iOS keyboard from popping up for an input. Final focus returns to the trigger.
- Nested dialogs: the parent gets `data-nested-dialog-open`, the child `data-nested`, and `--nested-dialogs` holds the count. Child backdrops don't render.
- Docs rule: with `modal` true or `'trap-focus'`, render `Dialog.Close` inside the Popup "so touch screen reader users can escape".

**Menu.**
- `loopFocus` (default true), `highlightItemOnHover` (default true), `orientation`, `modal` (default true).
- The Trigger has `openOnHover` and `delay` (default 100 ms). Submenus via `SubmenuRoot/SubmenuTrigger`. Radio/checkbox items.
- 1.9.0 preview: `FilterProvider`, `Input`, `Clear`, `Empty`. Opening by click or keyboard focuses `Menu.Input`. Hover/touch/pen opens don't. Arrows move the highlight while the input keeps focus. Tab closes. Shift+Tab returns to the trigger. Item `label` overrides filter-match text.

**Drawer** (Radix has no equivalent).
- `swipeDirection` (`up | down | left | right`, default `down`). `snapPoints` (numbers or strings), `snapToSequentialPoints`.
- `SwipeArea` for edge-swipe-to-open. Indent parts for the iOS "page recedes" effect (`Drawer.Indent`, `IndentBackground`).
- `Drawer.VirtualKeyboardProvider` "scrolls the body to keep the focused field visible" and sets `--drawer-keyboard-inset` on the Viewport. The docs recommend `var(--drawer-keyboard-inset, 0px)` because it isn't always set.

**Animation lifecycle.** Base UI keeps the popup mounted in a closing phase until its animation finishes, then removes it (or hides it with `keepMounted`) and fires `onOpenChangeComplete(false)`.
- CSS animations are always detected. Motion animations are detected when they animate `opacity`.
- The docs recommend **transitions over keyframes** because a transition "can be cancelled midway and reverse smoothly". Keyframes jump.

**Perf work worth knowing.** 1.5.0 cut closed-popup mount time by up to 50% and unmount by up to 85%. 1.9.0 improved large-list mount in Combobox, Menu, and Select.

## Styling hooks

| Part | Data attributes | CSS vars |
|---|---|---|
| Dialog.Popup | `data-open`, `data-closed`, `data-nested`, `data-nested-dialog-open`, `data-starting-style`, `data-ending-style` | `--nested-dialogs` |
| Dialog.Backdrop | `data-open`, `data-closed`, `data-starting-style`, `data-ending-style` | — |
| Menu.Positioner | `data-open`, `data-closed`, `data-anchor-hidden`, `data-align`, `data-side` | `--anchor-width`, `--anchor-height`, `--available-width`, `--available-height`, `--transform-origin`, `--positioner-width`, `--positioner-height` |
| Menu.Item | `data-highlighted` | — |
| Drawer.Popup | `data-open`, `data-closed`, `data-expanded`, `data-swiping`, `data-swipe-direction`, `data-swipe-dismiss`, `data-nested-drawer-open`, `data-nested-drawer-swiping`, `data-starting-style`, `data-ending-style` | `--drawer-height`, `--drawer-frontmost-height`, `--drawer-snap-point-offset`, `--drawer-swipe-movement-x`, `--drawer-swipe-movement-y`, `--drawer-swipe-strength`, `--nested-drawers` |
| Drawer.Backdrop | open/closed/starting/ending | `--drawer-swipe-progress` |
| Drawer.Viewport | `data-open`, `data-closed`, `data-nested`, starting/ending | `--drawer-keyboard-inset` (inside VirtualKeyboardProvider) |
| Select.Trigger | `data-popup-side` (1.5.0) | — |

```tsx
"use client";
import { Dialog } from "@base-ui/react/dialog";

export function Confirm({ open, onOpenChange }: { open: boolean; onOpenChange: (o: boolean) => void }) {
  return (
    <Dialog.Root open={open} onOpenChange={onOpenChange}>
      <Dialog.Portal>
        <Dialog.Backdrop className="absolute inset-0 bg-black/60 transition-opacity duration-200 data-starting-style:opacity-0 data-ending-style:opacity-0" />
        <Dialog.Popup className="fixed left-1/2 top-1/2 w-[min(92vw,420px)] -translate-x-1/2 -translate-y-1/2 rounded-2xl bg-zinc-900 p-6
                                 transition-[opacity,scale] duration-200 data-starting-style:scale-95 data-starting-style:opacity-0
                                 data-ending-style:scale-95 data-ending-style:opacity-0">
          <Dialog.Title className="text-lg font-semibold">Leave the Brotherhood?</Dialog.Title>
          <Dialog.Description className="mt-2 text-zinc-400">Your streak resets.</Dialog.Description>
          <Dialog.Close className="mt-6 min-h-12 w-full rounded-xl bg-white/10">Cancel</Dialog.Close>
        </Dialog.Popup>
      </Dialog.Portal>
    </Dialog.Root>
  );
}
```
The backdrop uses `absolute`, not `fixed`, per the iOS 26 note.

## Replicate without the dependency (vanilla, Alt. Ego single-file)

### 1. `data-starting-style` / `data-ending-style` lifecycle (interruptible CSS transitions)
```css
.popup { transition: opacity 180ms ease, transform 180ms ease; transform-origin: var(--transform-origin, center); }
.popup[hidden] { display: none; }
.popup[data-starting-style], .popup[data-ending-style] { opacity: 0; transform: scale(.95); }
@media (prefers-reduced-motion: reduce) { .popup { transition-duration: 1ms; } }
```
```js
// Reopen mid-close and the CSS transition reverses from where it is. That's the point of
// transitions over keyframes. The token guards against a stale close hiding a reopened popup.
function openPopup(el) {
  el._t = (el._t || 0) + 1;
  el.hidden = false;
  el.removeAttribute('data-ending-style');
  el.removeAttribute('data-closed');
  el.setAttribute('data-open', '');
  if (!el._shown) {                          // only on a fresh open, not on a mid-close reversal
    el.setAttribute('data-starting-style', '');
    requestAnimationFrame(() => requestAnimationFrame(() => el.removeAttribute('data-starting-style')));
  }
  el._shown = true;
}
function closePopup(el, onDone) {
  const token = (el._t = (el._t || 0) + 1);
  el.removeAttribute('data-open');
  el.setAttribute('data-closed', '');
  el.setAttribute('data-ending-style', '');
  // getAnimations() flushes style; CSS transitions show up as CSSTransition objects.
  Promise.allSettled(el.getAnimations().map((a) => a.finished)).then(() => {
    if (el._t !== token) return;             // reopened meanwhile
    el.hidden = true; el._shown = false;
    el.removeAttribute('data-ending-style');
    onDone && onDone();                      // = onOpenChangeComplete(false)
  });
}
```

### 2. Positioner that exposes `--available-height`, `--anchor-width`, `--transform-origin`, `data-side`
```js
function positionPopup(anchor, popup, { sideOffset = 8, padding = 16 } = {}) {
  function update() {
    const r = anchor.getBoundingClientRect();
    const vv = window.visualViewport;
    const vTop = vv ? vv.offsetTop : 0, vH = vv ? vv.height : innerHeight, vW = vv ? vv.width : innerWidth;
    const below = vTop + vH - r.bottom - sideOffset - padding;
    const above = r.top - vTop - sideOffset - padding;
    const h = popup.scrollHeight;
    const side = (below >= h || below >= above) ? 'bottom' : 'top';
    const avail = Math.max(0, side === 'bottom' ? below : above);
    const w = popup.offsetWidth;
    const left = Math.min(Math.max(r.left, padding), vW - w - padding);
    popup.style.position = 'fixed';
    popup.style.left = left + 'px';
    if (side === 'bottom') { popup.style.top = r.bottom + sideOffset + 'px'; popup.style.bottom = 'auto'; }
    else { popup.style.top = 'auto'; popup.style.bottom = (innerHeight - r.top + sideOffset) + 'px'; }
    popup.dataset.side = side;
    popup.style.setProperty('--available-height', avail + 'px');
    popup.style.setProperty('--anchor-width', r.width + 'px');
    popup.style.setProperty('--transform-origin', `${r.left + r.width / 2 - left}px ${side === 'bottom' ? 'top' : 'bottom'}`);
  }
  update();
  const opts = { capture: true, passive: true };
  addEventListener('scroll', update, opts);
  addEventListener('resize', update);
  window.visualViewport && visualViewport.addEventListener('resize', update);
  return () => {
    removeEventListener('scroll', update, opts);
    removeEventListener('resize', update);
    window.visualViewport && visualViewport.removeEventListener('resize', update);
  };
}
// CSS: .popup { max-height: var(--available-height); min-width: var(--anchor-width); overflow: auto; }
// Call after openPopup() (it must be displayed to measure); call the returned cleanup on close.
```

### 3. Bottom sheet: native `<dialog>` + swipe-to-dismiss + keyboard inset (Drawer behavior)
```html
<button type="button" id="open-filters" class="tap">Filters</button>
<dialog id="filters" class="sheet" aria-labelledby="filters-title">
  <div class="sheet-handle" aria-hidden="true"><span></span></div>
  <h2 id="filters-title">Filters</h2>
  <label>Search <input type="search"></label>
  <button type="button" class="tap" data-close>Done</button>
</dialog>
```
```css
.tap { min-height: 48px; min-width: 48px; }
dialog.sheet {
  margin: 0; inset: auto 0 var(--keyboard-inset, 0px) 0; width: 100%; max-width: none;
  max-height: 85dvh; overflow: auto; overscroll-behavior: contain; border: 0;
  border-radius: 20px 20px 0 0; padding: 0 16px calc(16px + env(safe-area-inset-bottom));
  background: #111; color: #f5f5f5;
  transform: translateY(var(--drawer-swipe-movement-y, 0px));
  transition: transform 280ms cubic-bezier(.32,.72,0,1);
}
dialog.sheet[data-starting-style], dialog.sheet[data-ending-style] { transform: translateY(100%); }
dialog.sheet[data-swiping] { transition: none; }
dialog.sheet::backdrop { background: rgb(0 0 0 / .55); transition: opacity 280ms; }
dialog.sheet[data-starting-style]::backdrop, dialog.sheet[data-ending-style]::backdrop { opacity: 0; }
.sheet-handle { height: 32px; display: grid; place-items: center; touch-action: none; cursor: grab; }
.sheet-handle span { width: 40px; height: 5px; border-radius: 3px; background: #555; }
@media (prefers-reduced-motion: reduce) { dialog.sheet { transition-duration: 1ms; } }
```
```js
function initSheet(d, opener) {
  const handle = d.querySelector('.sheet-handle');
  const setY = (px) => d.style.setProperty('--drawer-swipe-movement-y', px + 'px');
  function open() {
    setY(0);
    d.setAttribute('data-starting-style', '');
    d.showModal();                               // top layer, page inert, focus moves in
    requestAnimationFrame(() => requestAnimationFrame(() => d.removeAttribute('data-starting-style')));
  }
  function close() {
    if (!d.open || d.hasAttribute('data-ending-style')) return;
    d.setAttribute('data-ending-style', '');
    Promise.allSettled(d.getAnimations().map((a) => a.finished)).then(() => {
      d.close(); d.removeAttribute('data-ending-style'); setY(0);
      opener.focus();
    });
  }
  d.addEventListener('cancel', (e) => { e.preventDefault(); close(); });      // Escape, animated
  d.addEventListener('click', (e) => {                                        // ::backdrop clicks target the dialog
    const r = d.getBoundingClientRect();
    if (e.clientY < r.top || e.clientY > r.bottom || e.clientX < r.left || e.clientX > r.right) close();
  });
  d.querySelectorAll('[data-close]').forEach((b) => b.addEventListener('click', close));
  opener.addEventListener('click', open);

  let startY = 0, lastY = 0, lastT = 0, vel = 0, dragging = false;
  handle.addEventListener('pointerdown', (e) => {
    dragging = true; startY = lastY = e.clientY; lastT = e.timeStamp; vel = 0;
    handle.setPointerCapture(e.pointerId); d.setAttribute('data-swiping', '');
  });
  handle.addEventListener('pointermove', (e) => {
    if (!dragging) return;
    vel = (e.clientY - lastY) / Math.max(1, e.timeStamp - lastT);            // px/ms, + = downward
    lastY = e.clientY; lastT = e.timeStamp;
    setY(Math.max(0, e.clientY - startY));
  });
  const end = () => {
    if (!dragging) return;
    dragging = false; d.removeAttribute('data-swiping');
    const dy = Math.max(0, lastY - startY);
    if (dy > d.offsetHeight * 0.3 || vel > 0.5) close(); else setY(0);        // flick or 30% = dismiss
  };
  handle.addEventListener('pointerup', end);
  handle.addEventListener('pointercancel', end);
}
// Keyboard inset, same idea as --drawer-keyboard-inset:
if (window.visualViewport) {
  const vv = visualViewport;
  const sync = () => document.documentElement.style.setProperty(
    '--keyboard-inset', Math.max(0, innerHeight - vv.height - vv.offsetTop) + 'px');
  vv.addEventListener('resize', sync); vv.addEventListener('scroll', sync); sync();
}
initSheet(document.getElementById('filters'), document.getElementById('open-filters'));
```
Keep the handle at least 48px tall in the hit area. The 32px visual plus padding above should reach it. Swiping only from the handle avoids fighting inner scroll.

## Gotchas

- **iOS 26+ Safari:** content can now draw beneath browser UI. Docs: backdrops must be `position: absolute` (not `fixed`) to cover the visual viewport, and that only holds after scrolling if `body { position: relative }`. This is documented for Safari. Whether Capacitor's WKWebView shows the same behavior is UNVERIFIED. Test on device.
- **`isolation: isolate` on the app root** is required, or portaled popups fight your z-index.
- **Bundle:** bundlephobia measures the whole `@base-ui/react@1.9.0` root at 522.8 kB min / 166.4 kB gzip. Always import per-component subpaths (`@base-ui/react/dialog`). Per-component gzip cost is UNVERIFIED.
- **Animation detection:** Motion (Framer) exits are only auto-detected if they animate `opacity`. Otherwise use `preventUnmountOnClose()` + `actionsRef.current.unmount()`.
- **`render` components must forward `ref` and spread props**, or focus management and positioning silently break.
- **Preview APIs** (Menu filtering in 1.9.0) can change in a minor.
- **Open issue count is high** (333). The issue tracker is the place to check before adopting a component on a critical path.
- **Rename history:** any code or tutorial importing `@base-ui-components/react` is pre-1.0. Migrate the import and re-check the API.

## Use / don't use (Kenneth's stack)

- **Use** for new Next.js App Router work that needs **mobile-grade overlays**: Drawer with snap points, swipe, and keyboard inset, plus OTPField, Combobox, and NumberField. It's the strongest fit for a phone-first product in React. It's stable, MIT, and actively released.
- **Use** in prototypes with Framer Motion via the `render` prop + `keepMounted` + AnimatePresence pattern from the docs.
- **Prefer Radix** when the project is already shadcn/Radix. Mixing two primitive libraries doubles the focus and dismiss stacks.
- **Don't use** in Alt. Ego prod (vanilla, Capacitor). Steal recipe 1 (interruptible starting/ending-style lifecycle) and recipe 3 (sheet). Those are exactly the patterns Alt. Ego's CSS-only motion needs.

## Sources

- https://registry.npmjs.org/@base-ui/react/latest
- https://base-ui.com/react/overview/releases
- https://base-ui.com/react/overview/quick-start
- https://base-ui.com/react/handbook/styling
- https://base-ui.com/react/handbook/animation
- https://base-ui.com/react/handbook/composition
- https://base-ui.com/react/components/dialog
- https://base-ui.com/react/components/menu
- https://base-ui.com/react/components/drawer
- https://github.com/mui/base-ui
- https://unpkg.com/@base-ui/react@1.9.0/dialog/root/DialogRoot.mjs (checked for `'use client'`)
- https://bundlephobia.com/api/size?package=@base-ui/react@1.9.0
- npm registry: `@base-ui/react` time/dist-tags; `@base-ui-components/react` deprecation message
