# Headless UI — Tailwind Labs' small set of unstyled, accessible React (and Vue) components built to be styled with Tailwind data-variants

> Verified 2026-10-16 · `@headlessui/react` 2.2.10 (published 2026-04-07) · MIT · Tailwind Labs · **maintenance mode in practice**: 2.2.6 (Jul 24 2025), 2.2.7 (Jul 30), 2.2.8 (Sep 12), 2.2.9 (Sep 25 2025), then 2.2.10 (Apr 7 2026). Every one of those is fixes-only, and nothing has shipped in the six months since. An `insiders` dist-tag tracks `main` (README: "doesn't follow semver"). GitHub 28.8k stars, 89 open issues, 25 open PRs. `@headlessui/vue` is still listed in the README; its parity and status are UNVERIFIED.

## What it is

- **Headless compound components** for a deliberately small catalog:
  - Components: Dropdown Menu, Disclosure, Dialog, Popover, Tabs, Transition.
  - Forms: Button, Checkbox, Combobox, Fieldset, Input, Listbox, Radio Group, Select, Switch, Textarea.
- No Toast, Tooltip, Slider, Drawer, or DatePicker.
- **Named exports per part** (`Dialog`, `DialogPanel`, `DialogTitle`, `DialogBackdrop`, `Description`, `CloseButton`; `Menu`, `MenuButton`, `MenuItems`, `MenuItem`, `MenuSeparator`, `MenuSection`, `MenuHeading`). There's no namespace object.
- **Polymorphism via `as`** (e.g. `DialogTitle as="h3"`). `as={Fragment}` passes props to your child.
- **Styling attaches through boolean data attributes** designed for Tailwind v4 bare variants: `data-open`, `data-closed`, `data-enter`, `data-leave`, `data-transition`, `data-focus`, `data-hover`, `data-active`, `data-selected`, `data-disabled`, `data-autofocus`. Also **render props** (`open`, `close`, `focus`, `active`, `hover`, `disabled`, `autofocus` on Menu).
- **Built on others' primitives:** depends on `@floating-ui/react` (anchoring), `@react-aria/focus` + `@react-aria/interactions` (focus and press/hover normalization; that the `data-focus`/`data-hover` semantics come from these is an inference), `@tanstack/react-virtual` (virtualized Combobox), and `use-sync-external-store`.

## Setup in Next.js App Router + Tailwind v4

```bash
npm install @headlessui/react
```
```tsx
"use client";
import { Dialog, DialogBackdrop, DialogPanel, DialogTitle } from "@headlessui/react";
```
- **"use client":** component files ship with `"use client";` (verified in `@headlessui/react@2.2.10/dist/components/dialog/dialog.js`). State lives in your client wrapper anyway.
- **React:** peer `^18 || ^19`. React 17 isn't supported in v2.
- **SSR:** 2.2.10 fixed `<Portal>` rendering during hydration, so stay on ≥ 2.2.10 for App Router. 2.2.7 fixed an SSR memory leak.
- **Tailwind v4:** no plugin needed. `data-closed:opacity-0`, `data-focus:bg-white/10`, `data-selected:font-semibold` work as bare variants. That's the library's whole design intent.

## The behavior it gets right

**Dialog.**
- Focus stays inside while rendered, and Tab and Shift+Tab cycle.
- Initial focus goes to the dialog root by default. Override it with `autoFocus` (or `data-autofocus` on any element).
- It renders in a portal, and **elements outside are marked inert**.
- The `open` prop manages scroll locking.
- Esc calls `onClose`. A click outside `DialogPanel` calls `onClose`.
- `role` is `'dialog' | 'alertdialog'`. `static` and `unmount` (default `true`) control rendering. `transition` enables `data-closed/enter/leave`.

**Menu (Dropdown).**
- Enter or Space on the button opens and focuses the first enabled item. ArrowDown/ArrowUp on the button open to the first or last item.
- Inside: arrows move, Home/PageUp go to the first item, End/PageDown to the last. Enter or Space activates, Esc closes.
- **Typeahead:** "typing letters focuses the first item whose text matches".
- `anchor="bottom start"` (plus `anchor.gap/offset/padding` or `--anchor-gap/--anchor-offset/--anchor-padding`) positions via Floating UI and auto-enables `portal`. `MenuItems` exposes `--button-width`. `modal` adds scroll lock, focus trap, and inert.
- 2.2.7 fixed double-invoked items and keyboard nav that wrongly activated hovered items.

**Popover.**
- Clicking outside, Esc, or tabbing away closes it.
- `PopoverGroup` keeps sibling popovers coherent while you tab between them.
- It is deliberately **not** closed by clicking inside (forms live there). Use `CloseButton` or the `close` render prop instead. `close(ref)` focuses a specific element afterwards. `focus` forces focus inside and closes when focus leaves.

**Tabs.**
- Left/Right arrows (Up/Down when `vertical`) select the next or previous non-disabled tab. Home/PageUp and End/PageDown jump to the ends.
- `manual` means arrow keys only move focus, and Enter or Space activates. Mouse clicks are unaffected.
- `defaultIndex`, `selectedIndex`, `onChange`.

**Transition.**
- `data-closed` is "present before transitioning in, and when transitioning out".
- `data-enter` and `data-leave` mark the phases. `data-transition` is present during either.
- A parent "will always automatically wait for all children to finish transitioning before unmounting".
- Callbacks: `beforeEnter`, `afterEnter`, `beforeLeave`, `afterLeave`. `appear` runs on first mount.

## Styling hooks

| Component | Data attributes (verified on docs) | Vars / render props |
|---|---|---|
| Dialog / DialogPanel / DialogBackdrop | `data-open`; with `transition`: `data-closed`, `data-enter`, `data-leave` | render prop `open` |
| MenuButton / MenuItems / MenuItem | `data-open`, `data-focus`, `data-disabled`, `data-active`, `data-hover`, `data-autofocus` | `--anchor-gap`, `--anchor-offset`, `--anchor-padding`, `--button-width`; render props `open, close, focus, active, hover, disabled, autofocus` |
| PopoverButton | `data-open`, `data-focus`, `data-hover`, `data-active`, `data-autofocus` | — |
| Popover / PopoverPanel / PopoverBackdrop | `data-open` | render props `open`, `close` |
| Tab | `data-selected`, `data-hover`, `data-focus`, `data-active`, `data-autofocus` | — |
| TabPanel | `data-selected` | — |
| Transition children | `data-closed`, `data-enter`, `data-leave`, `data-transition` | — |

```tsx
"use client";
import { Menu, MenuButton, MenuItem, MenuItems } from "@headlessui/react";

export function QuestMenu() {
  return (
    <Menu>
      <MenuButton className="min-h-12 rounded-xl bg-white/10 px-4 data-active:scale-[.98] data-focus:outline-2 data-focus:outline-violet-400">Options</MenuButton>
      <MenuItems
        anchor="bottom end"
        transition
        className="w-(--button-width) min-w-48 rounded-xl bg-zinc-900 p-1 [--anchor-gap:8px] [--anchor-padding:16px]
                   origin-top transition duration-150 ease-out data-closed:scale-95 data-closed:opacity-0"
      >
        <MenuItem>
          <button className="flex min-h-12 w-full items-center rounded-lg px-3 data-focus:bg-white/10">Edit</button>
        </MenuItem>
        <MenuItem disabled>
          <span className="flex min-h-12 items-center px-3 data-disabled:opacity-40">Archive</span>
        </MenuItem>
      </MenuItems>
    </Menu>
  );
}
```

## Replicate without the dependency (vanilla, Alt. Ego single-file)

### 1. `transition()`: the `data-closed / data-enter / data-leave / data-transition` contract
```css
.fade { transition: opacity 250ms ease-out, transform 250ms ease-out; }
.fade[data-closed] { opacity: 0; transform: translateY(6px); }
.fade[data-leave] { transition-timing-function: ease-in; transition-duration: 150ms; }
.fade[hidden] { display: none; }
@media (prefers-reduced-motion: reduce) { .fade { transition-duration: 1ms; } }
```
```js
const settle = (el) => Promise.allSettled(el.getAnimations({ subtree: true }).map((a) => a.finished));
// Waits for the element's own and its descendants' transitions, like a parent <Transition>.
function transition(el, show, { hide = (n) => { n.hidden = true; } } = {}) {
  const token = (el._tt = (el._tt || 0) + 1);
  const finish = () => {
    if (el._tt !== token) return;              // superseded by a newer call (reversal)
    el.removeAttribute('data-transition'); el.removeAttribute('data-enter'); el.removeAttribute('data-leave');
    if (!show) hide(el);
  };
  el.setAttribute('data-transition', '');
  if (show) {
    el.hidden = false;
    el.removeAttribute('data-leave');
    el.setAttribute('data-enter', '');
    el.setAttribute('data-closed', '');        // starting state for the enter
    return new Promise((res) => requestAnimationFrame(() => requestAnimationFrame(() => {
      if (el._tt !== token) return res();
      el.removeAttribute('data-closed');       // transition to the open state
      settle(el).then(finish).then(res);
    })));
  }
  el.removeAttribute('data-enter');
  el.setAttribute('data-leave', '');
  el.setAttribute('data-closed', '');          // ending state for the leave
  return settle(el).then(finish);
}
```

### 2. Modal dialog: native `<dialog>` + focus trap + inert + Esc + outside-panel click + scroll lock
```html
<button type="button" class="tap" id="open-settings" aria-haspopup="dialog">Settings</button>
<dialog id="settings" class="hx-dialog" aria-labelledby="settings-title" aria-describedby="settings-desc">
  <div class="hx-panel">
    <h2 id="settings-title">Settings</h2>
    <p id="settings-desc">Changes save automatically.</p>
    <button type="button" class="tap" data-close autofocus>Close</button>
  </div>
</dialog>
```
```css
.tap { min-height: 48px; min-width: 48px; }
.hx-dialog { position: fixed; inset: 0; width: 100%; height: 100%; max-width: none; max-height: none;
             margin: 0; padding: max(16px, env(safe-area-inset-top)) 16px max(16px, env(safe-area-inset-bottom));
             border: 0; background: transparent; display: grid; place-items: center; }
.hx-dialog:not([open]) { display: none; }      /* our display:grid would otherwise beat the UA rule */
.hx-dialog::backdrop { background: rgb(0 0 0 / .6); transition: opacity 200ms ease-out; }
.hx-dialog[data-closed]::backdrop { opacity: 0; }
.hx-panel { width: min(100%, 28rem); max-height: 100%; overflow: auto; overscroll-behavior: contain;
            border-radius: 16px; background: #141414; color: #f4f4f5; padding: 24px;
            transition: opacity 200ms ease-out, transform 200ms ease-out; }
.hx-dialog[data-closed] .hx-panel { opacity: 0; transform: translateY(8px) scale(.98); }
.hx-dialog[data-leave] .hx-panel { transition-duration: 150ms; transition-timing-function: ease-in; }
```
```js
// showModal() gives the top layer, makes everything outside inert (so Tab can't leave = focus trap),
// adds implicit aria-modal, moves focus inside (autofocus wins), and fires `cancel` on Escape.
function initDialog(dialog, opener, { onClose } = {}) {
  const html = document.documentElement;
  let prevOverflow = '';
  function open() {
    if (dialog.open) return;
    prevOverflow = html.style.overflow; html.style.overflow = 'hidden';   // for iOS-hard lock see react-aria.md recipe 3
    dialog.showModal();
    transition(dialog, true, { hide: () => {} });
  }
  function close() {
    if (!dialog.open || dialog.hasAttribute('data-leave')) return;
    transition(dialog, false, { hide: () => dialog.close() });
  }
  dialog.addEventListener('cancel', (e) => { e.preventDefault(); close(); });  // animate the Escape close
  dialog.addEventListener('click', (e) => { if (e.target === dialog) close(); }); // outside the panel
  dialog.querySelectorAll('[data-close]').forEach((b) => b.addEventListener('click', close));
  dialog.addEventListener('close', () => {                                      // runs for every close path
    ['data-closed', 'data-leave', 'data-enter', 'data-transition'].forEach((a) => dialog.removeAttribute(a));
    html.style.overflow = prevOverflow;
    opener.focus();
    onClose && onClose();
  });
  opener.addEventListener('click', open);
  return { open, close };
}
initDialog(document.getElementById('settings'), document.getElementById('open-settings'));
```

### 3. Menu button: arrow nav, Home/End/PageUp/PageDown, typeahead, outside-press, Esc/Tab
```html
<div class="menu">
  <button type="button" class="tap" id="m-btn" aria-haspopup="menu" aria-expanded="false" aria-controls="m-list">Options</button>
  <div role="menu" id="m-list" aria-labelledby="m-btn" class="menu-items fade" hidden>
    <div role="menuitem" tabindex="-1" class="tap">Edit</div>
    <div role="menuitem" tabindex="-1" class="tap">Duplicate</div>
    <div role="menuitem" tabindex="-1" class="tap" aria-disabled="true">Archive</div>
    <div role="menuitem" tabindex="-1" class="tap">Delete</div>
  </div>
</div>
```
```css
.menu { position: relative; }
.menu-items { position: absolute; inset-inline-end: 0; top: calc(100% + 8px); min-width: 12rem; padding: 4px; border-radius: 12px; background: #18181b; }
[role="menuitem"] { display: flex; align-items: center; padding-inline: 12px; border-radius: 8px; outline: none; cursor: default; }
[role="menuitem"][data-focus] { background: rgb(255 255 255 / .1); }
[role="menuitem"][aria-disabled="true"] { opacity: .4; }
```
```js
// Items are non-native (div role=menuitem) on purpose. A <button> item activated by Space on keydown
// would let the keyup land on the refocused trigger and reopen the menu.
function initMenu(btn, list, onSelect) {
  const items = () => [...list.querySelectorAll('[role="menuitem"]')];
  const enabled = () => items().filter((i) => i.getAttribute('aria-disabled') !== 'true');
  let query = '', queryTimer = 0;
  const focusItem = (it) => { items().forEach((i) => i.toggleAttribute('data-focus', i === it)); if (it) it.focus(); };
  const outside = (e) => { if (!list.contains(e.target) && !btn.contains(e.target)) close(false); };
  function open(which) {
    transition(list, true);
    btn.setAttribute('aria-expanded', 'true'); btn.setAttribute('data-open', '');
    const en = enabled(); focusItem(which === 'last' ? en[en.length - 1] : en[0]);
    document.addEventListener('pointerdown', outside, true);
  }
  function close(refocus = true) {
    transition(list, false);
    btn.setAttribute('aria-expanded', 'false'); btn.removeAttribute('data-open');
    items().forEach((i) => i.removeAttribute('data-focus'));
    document.removeEventListener('pointerdown', outside, true);
    if (refocus) btn.focus();
  }
  const isOpen = () => btn.getAttribute('aria-expanded') === 'true';
  function activate(it) { if (it.getAttribute('aria-disabled') === 'true') return; close(); onSelect(it); }

  btn.addEventListener('click', () => (isOpen() ? close() : open('first')));   // Enter/Space on the button land here
  btn.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowDown') { e.preventDefault(); open('first'); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); open('last'); }
  });
  list.addEventListener('click', (e) => { const it = e.target.closest('[role="menuitem"]'); if (it) activate(it); });
  list.addEventListener('pointermove', (e) => {
    const it = e.target.closest('[role="menuitem"]');
    if (it && e.pointerType === 'mouse' && it.getAttribute('aria-disabled') !== 'true') focusItem(it);
  });
  list.addEventListener('keydown', (e) => {
    const en = enabled(), i = en.indexOf(document.activeElement);
    switch (e.key) {
      case 'ArrowDown': e.preventDefault(); focusItem(en[Math.min(i + 1, en.length - 1)]); break;
      case 'ArrowUp':   e.preventDefault(); focusItem(en[Math.max(i - 1, 0)]); break;
      case 'Home': case 'PageUp':  e.preventDefault(); focusItem(en[0]); break;
      case 'End':  case 'PageDown': e.preventDefault(); focusItem(en[en.length - 1]); break;
      case 'Escape': case 'Tab': e.preventDefault(); close(); break;
      case 'Enter': case ' ':
        e.preventDefault();
        if (document.activeElement.matches('[role="menuitem"]')) activate(document.activeElement);
        break;
      default:
        if (e.key.length !== 1 || e.ctrlKey || e.metaKey || e.altKey) return;
        clearTimeout(queryTimer);
        query += e.key.toLowerCase();
        queryTimer = setTimeout(() => { query = ''; }, 350);
        const from = i + 1, ordered = en.slice(from).concat(en.slice(0, from));  // search after current, wrap
        const match = ordered.find((it) => it.textContent.trim().toLowerCase().startsWith(query));
        if (match) focusItem(match);
    }
  });
}
initMenu(document.getElementById('m-btn'), document.getElementById('m-list'), (it) => console.log('selected', it.textContent));
```
The typeahead reset delay (350 ms) is my choice. Headless UI's actual timeout isn't documented (UNVERIFIED).

## Gotchas

- **Cadence:** one release in 2026 so far (Apr 7), fixes-only since 2.2.0. A bug you hit may sit. Check the 89 open issues first. Treat the API as frozen. That's good for stability and bad for new components.
- **Bundle:** bundlephobia measures the whole `@headlessui/react@2.2.10` at 209.4 kB min / 63.0 kB gzip. Floating UI, TanStack Virtual, and React Aria interactions come along. Tree-shaking per component is UNVERIFIED.
- **Portal + hydration:** fixed only in 2.2.10. On older 2.x, portaled Dialog/Menu could render during hydration in App Router.
- **Popover doesn't close on inside click.** That's by design. Wire `CloseButton` or `close()`, or users think it's broken.
- **Mobile Combobox:** 2.2.9 fixed accidental opens while dragging on mobile. Stay ≥ 2.2.9 for touch.
- **`transition` prop crash:** "Maximum update depth exceeded" with `transition` was fixed in 2.2.8.
- **Insiders builds aren't semver.** Never pin `@headlessui/react@insiders` in prod.
- **Native-dialog recipe gotcha (vanilla):** Chromium only lets `cancel`'s `preventDefault()` take effect when there's been user activation since the last one. A second rapid Escape can force-close without your animation (UNVERIFIED in WebKit). The recipe's `close` listener cleans up for exactly that path.

## Use / don't use (Kenneth's stack)

- **Use** for Tailwind-first prototypes that need only Menu, Dialog, Popover, Tabs, Listbox, Combobox, Switch, or Disclosure. It has the shortest path from Tailwind v4 classes to an accessible widget (bare `data-*` variants, no plugin) and is MIT.
- **Don't pick it for new prod Next.js surfaces** that will grow. The catalog is small and frozen, with no Toast, Tooltip, Slider, Drawer, or date pickers. Base UI or Radix cover more and ship more often.
- **Don't use** in Alt. Ego prod. Steal recipe 1 (the `data-closed/enter/leave` contract is the cleanest vocabulary for CSS-only motion) and recipe 3 (menu typeahead plus key map, a direct port of its documented keyboard table).

## Sources

- https://registry.npmjs.org/@headlessui/react/latest
- https://registry.npmjs.org/@headlessui/react (version publish times via curl)
- https://registry.npmjs.org/-/package/@headlessui/react/dist-tags
- https://github.com/tailwindlabs/headlessui/releases
- https://github.com/tailwindlabs/headlessui/releases/tag/%40headlessui%2Freact%40v2.2.10
- https://github.com/tailwindlabs/headlessui
- https://headlessui.com/react/dialog
- https://headlessui.com/react/menu
- https://headlessui.com/react/popover
- https://headlessui.com/react/tabs
- https://headlessui.com/react/transition
- https://unpkg.com/@headlessui/react@2.2.10/dist/components/dialog/dialog.js (checked for `"use client"`)
- https://bundlephobia.com/api/size?package=@headlessui/react@2.2.10
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dialog (showModal semantics used in recipe 2)
