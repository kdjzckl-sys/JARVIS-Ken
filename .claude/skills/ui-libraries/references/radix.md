# Radix UI Primitives — unstyled, compound-component React primitives that state-drive styling via `data-state`

> Verified 2026-10-16 · `radix-ui` 1.8.1 (published 2026-10-12; `next` tag 1.8.2-rc on 2026-10-14) · per-primitive pkgs still ship, e.g. `@radix-ui/react-dialog` 1.3.1 · MIT ("Copyright © 2022-present WorkOS") · maintained by WorkOS — **active**: releases 2026-06-06, 06-30, 07-06, 07-20, then 1.7.0 / 1.8.0 / 1.8.1 per the package CHANGELOG. GitHub: 19.4k stars, 121 open issues, 108 open PRs at fetch time. npm maintainers include `mark-workos`, `npm-workos`, `chancestrickland`, `hadihallak`.

The "Radix is abandoned after WorkOS" story is stale. 2025 was quiet (dependency-only releases in May 2025, then fixes in Aug 2025). 2026 brought a steady fix-and-feature cadence. No new primitives shipped in 1.7/1.8. The additions were parts and props: `Popover.Title`/`Popover.Description`, `ScrollArea.Content`, Slider `preserveThumbOrder`, NavigationMenu `activationMode`/`disableToggle`. No breaking changes are labeled. The 1.8.0 renames only touch the undocumented `unstable_Collection*` APIs.

## What it is

- **Headless, compound components.** Every widget is a namespace of parts: `Dialog.Root / Trigger / Portal / Overlay / Content / Title / Description / Close`. Root owns state (`open`, `defaultOpen`, `onOpenChange`). Parts render one DOM element each.
- **No hooks API to speak of.** You compose parts. You don't call `useDialog()`. (Contrast: React Aria.)
- **`asChild`** on parts merges Radix behavior/props onto your own child element (via `Slot`) instead of rendering Radix's default element.
- **Styling attaches through attributes, not classNames-by-state:** "When components are stateful, their state will be exposed in a `data-state` attribute." Plus per-component data attrs (`data-side`, `data-align`, `data-highlighted`, `data-disabled`, `data-orientation`) and CSS custom properties (`--radix-*`).
- **Packaging:** one tree-shakable `radix-ui` package (since 2025-01-22), with per-primitive subpaths since 2026-07-20 (`radix-ui/popover`). Individual `@radix-ui/react-*` packages are still published.
- **Internals (from `@radix-ui/react-dialog` 1.3.1 deps):** `react-remove-scroll` (scroll lock), `aria-hidden` (hide siblings from AT), `react-focus-scope` (trap), `react-focus-guards`, `react-dismissable-layer` (Escape and outside-press stack), `react-presence` (unmount after exit animation), `react-portal`.

## Setup in Next.js App Router + Tailwind v4

```bash
npm install radix-ui@latest
```
```tsx
import { Dialog } from "radix-ui";           // namespaced root export
import * as Popover from "radix-ui/popover";  // subpath, better tree-shaking in some bundlers
```
- **"use client":** the dist files already begin with `"use client";` (verified in `@radix-ui/react-dialog@1.3.1/dist/index.mjs`). Parts can technically appear in a Server Component tree. In practice, anything with `open` state or event handlers lives in your own `"use client"` wrapper (`components/ui/dialog.tsx`), because Server Components can't pass functions.
- **SSR:** content inside `Portal` mounts into `document.body` on the client (`container` prop overrides). Exactly when that happens during hydration is UNVERIFIED. Treat overlay content as client-only and don't put SEO-critical text in it.
- **React:** peer range `^16.8 || ^17 || ^18 || ^19`. A React 19 infinite re-render from unstable ref callbacks was fixed on 2026-06-30, so stay ≥ that release.
- **Tailwind v4:** style values with `data-[state=open]:` and presence attrs with bare `data-highlighted:` / `data-disabled:`. Read vars with `origin-(--radix-dropdown-menu-content-transform-origin)`.

## The behavior it gets right

**Dialog / AlertDialog.** Follows the WAI-ARIA Dialog pattern. Modal by default (`modal` defaults to `true`). Focus is automatically trapped. The Overlay "covers and renders the underlying content inert". Esc closes and returns focus to `Dialog.Trigger`. Title and Description are announced on open. To drop the description, omit the part and pass `aria-describedby={undefined}` to `Content`. Escape hatches on `Content`: `onOpenAutoFocus`, `onCloseAutoFocus`, `onEscapeKeyDown`, `onPointerDownOutside`, `onInteractOutside`. A 2026 fix corrected ARIA references when Title or Description isn't rendered. Since 1.7.0, non-modal popovers inside a modal Dialog work (before that, the trap and scroll lock broke them).

**DropdownMenu / ContextMenu / Menubar.** Space or Enter on the Trigger opens and focuses the first item. ArrowDown opens. Arrows move between items. ArrowRight/Left open and close submenus by reading direction. Esc closes and refocuses the Trigger. Typeahead is supported per the features list (timeout not documented). Content has `loop`, `collisionPadding`, `sideOffset`. `modal` defaults to `true`, which means outside interaction is blocked while open.

**Tabs.** Implements the WAI-ARIA Tabs pattern. One trigger is in the tab order and arrows move between triggers (roving tabindex). `activationMode` is `"automatic"` (focus selects) or `"manual"`. `loop` defaults to `true`. Home/End jump. Tab moves from the active trigger into the active content.

**Accordion.** `type` (single/multiple, required) and `collapsible`. Arrows move between triggers (orientation-aware). Home/End supported. Exposes measured `--radix-accordion-content-height/width` so you can animate `height: auto` with keyframes.

**Dismiss layers (cross-cutting).** `DismissableLayer` keeps a stack. Escape and outside pointer-down dismiss only the top-most layer, so a Select inside a Dialog closes first.

**Presence.** "Radix will suspend unmount while your animation plays out" when you animate `[data-state=closed]` with CSS keyframes. For JS animation libraries, `forceMount` hands unmounting to you.

**Positioning (Popper-based parts).** `data-side`, `data-align`, plus `--radix-<comp>-content-transform-origin`, `-available-width/-height`, `--radix-<comp>-trigger-width/-height` (names verified for DropdownMenu).

## Styling hooks

| Part | Attributes / vars (verified on docs pages) |
|---|---|
| Dialog Trigger/Overlay/Content | `data-state="open" \| "closed"` |
| DropdownMenu Content | `data-state`, `data-side`, `data-align`, `data-orientation`; `--radix-dropdown-menu-content-transform-origin`, `--radix-dropdown-menu-content-available-width`, `--radix-dropdown-menu-content-available-height`, `--radix-dropdown-menu-trigger-width`, `--radix-dropdown-menu-trigger-height` |
| DropdownMenu Item | `data-highlighted`, `data-disabled`, `data-orientation` |
| Tabs Trigger/Content | `data-state="active" \| "inactive"`, `data-disabled`, `data-orientation` |
| Accordion Item/Header/Trigger/Content | `data-state`, `data-disabled`, `data-orientation`; Content: `--radix-accordion-content-height`, `--radix-accordion-content-width` |

```tsx
"use client";
import { DropdownMenu } from "radix-ui";

export function RowMenu() {
  return (
    <DropdownMenu.Root>
      <DropdownMenu.Trigger className="min-h-12 min-w-12 rounded-lg data-[state=open]:bg-white/10">⋯</DropdownMenu.Trigger>
      <DropdownMenu.Portal>
        <DropdownMenu.Content
          sideOffset={6}
          collisionPadding={16}
          className="max-h-(--radix-dropdown-menu-content-available-height) min-w-(--radix-dropdown-menu-trigger-width)
                     origin-(--radix-dropdown-menu-content-transform-origin) rounded-xl bg-zinc-900 p-1
                     data-[state=open]:animate-[pop-in_160ms_ease-out] data-[state=closed]:animate-[pop-out_120ms_ease-in]"
        >
          <DropdownMenu.Item className="flex min-h-12 items-center rounded-lg px-3 outline-none data-highlighted:bg-white/10 data-disabled:opacity-40">
            Rename
          </DropdownMenu.Item>
        </DropdownMenu.Content>
      </DropdownMenu.Portal>
    </DropdownMenu.Root>
  );
}
```
Define `@keyframes pop-in/pop-out` in your global CSS. Exit must be a keyframe **animation** (not a transition) for Presence to wait on it, per the animation guide's `fadeOut` example.

## Replicate without the dependency (vanilla, Alt. Ego single-file)

### 1. Dismiss-layer stack (Escape and outside-press close only the top layer)
```js
// Shared by every popover/menu/sheet in the app. Native <dialog> handles its own Escape;
// use this for non-dialog layers (menus, popovers, toasts, custom sheets).
const LAYERS = [];
function pushLayer({ el, trigger = null, onDismiss }) {
  const layer = { el, trigger, onDismiss };
  LAYERS.push(layer);
  return () => { const i = LAYERS.indexOf(layer); if (i > -1) LAYERS.splice(i, 1); };
}
document.addEventListener('keydown', (e) => {
  if (e.key !== 'Escape' || !LAYERS.length) return;
  e.preventDefault();          // keeps an enclosing <dialog> from also closing (UNVERIFIED on WebKit — test)
  e.stopPropagation();
  LAYERS[LAYERS.length - 1].onDismiss('escape-key');
}, true);
document.addEventListener('pointerdown', (e) => {
  const top = LAYERS[LAYERS.length - 1];
  if (!top) return;
  if (top.el.contains(e.target)) return;                    // inside the layer
  if (top.trigger && top.trigger.contains(e.target)) return; // trigger toggles itself
  top.onDismiss('outside-press');
}, true);
// usage: const pop = pushLayer({ el: menu, trigger: btn, onDismiss: () => { closeMenu(); pop(); } });
```

### 2. Presence: `data-state` plus wait-for-exit-animation before hiding
```css
.pop[hidden] { display: none; }
.pop[data-state="open"]   { animation: pop-in 160ms ease-out; }
.pop[data-state="closed"] { animation: pop-out 120ms ease-in forwards; }
@keyframes pop-in  { from { opacity: 0; transform: scale(.96); } }
@keyframes pop-out { to   { opacity: 0; transform: scale(.96); } }
@media (prefers-reduced-motion: reduce) { .pop { animation: none !important; } }
```
```js
function setPresence(el, open) {
  if (open) { el.hidden = false; el.dataset.state = 'open'; return Promise.resolve(); }
  el.dataset.state = 'closed';
  // getAnimations() flushes pending style, so the just-started exit animation is included.
  const done = el.getAnimations({ subtree: true }).map((a) => a.finished);
  return Promise.allSettled(done).then(() => {
    if (el.dataset.state === 'closed') el.hidden = true; // skip if reopened mid-exit
  });
}
```

### 3. Roving-tabindex tabs (automatic activation, loop, orientation)
```html
<div class="tabs">
  <div role="tablist" aria-label="Worlds" data-orientation="horizontal">
    <button role="tab" id="t-astra" aria-controls="p-astra" aria-selected="true" tabindex="0">Astra</button>
    <button role="tab" id="t-higher" aria-controls="p-higher" aria-selected="false" tabindex="-1">Higher-Self</button>
    <button role="tab" id="t-bro" aria-controls="p-bro" aria-selected="false" tabindex="-1">Brotherhood</button>
  </div>
  <section role="tabpanel" id="p-astra" aria-labelledby="t-astra" tabindex="0">…</section>
  <section role="tabpanel" id="p-higher" aria-labelledby="t-higher" tabindex="0" hidden>…</section>
  <section role="tabpanel" id="p-bro" aria-labelledby="t-bro" tabindex="0" hidden>…</section>
</div>
```
```js
function initTabs(list, { loop = true, manual = false } = {}) {
  const tabs = [...list.querySelectorAll('[role="tab"]')];
  const vertical = list.dataset.orientation === 'vertical';
  const select = (tab) => tabs.forEach((t) => {
    const on = t === tab;
    t.setAttribute('aria-selected', String(on));
    t.dataset.state = on ? 'active' : 'inactive';
    t.tabIndex = on ? 0 : -1;
    document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
  });
  list.addEventListener('click', (e) => { const t = e.target.closest('[role="tab"]'); if (t) select(t); });
  list.addEventListener('keydown', (e) => {
    const i = tabs.indexOf(document.activeElement);
    if (i < 0) return;
    const next = vertical ? 'ArrowDown' : 'ArrowRight', prev = vertical ? 'ArrowUp' : 'ArrowLeft';
    let j = null;
    if (e.key === next) j = i + 1 < tabs.length ? i + 1 : (loop ? 0 : i);
    else if (e.key === prev) j = i > 0 ? i - 1 : (loop ? tabs.length - 1 : i);
    else if (e.key === 'Home') j = 0;
    else if (e.key === 'End') j = tabs.length - 1;
    else if (manual && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); select(tabs[i]); return; }
    if (j === null) return;
    e.preventDefault();
    tabs.forEach((t, k) => (t.tabIndex = k === j ? 0 : -1));
    tabs[j].focus();
    if (!manual) select(tabs[j]);
  });
  select(tabs.find((t) => t.getAttribute('aria-selected') === 'true') || tabs[0]);
}
initTabs(document.querySelector('.tabs [role="tablist"]'));
```
Make each `[role=tab]` at least 48px tall: `min-height: 48px`.

### 4. Accordion with a measured `--content-height` (animates `height: auto` with CSS only)
```css
.acc-panel { overflow: hidden; }
.acc-panel[hidden] { display: none; }
.acc-panel[data-state="open"]   { animation: acc-down 200ms ease-out; }
.acc-panel[data-state="closed"] { animation: acc-up 200ms ease-out forwards; }
@keyframes acc-down { from { height: 0; } to { height: var(--content-height); } }
@keyframes acc-up   { from { height: var(--content-height); } to { height: 0; } }
.acc-trigger { min-height: 48px; width: 100%; text-align: start; }
```
```js
// <h3><button class="acc-trigger" aria-expanded="false" aria-controls="sec1">…</button></h3>
// <div class="acc-panel" id="sec1" role="region" aria-labelledby="…" hidden>…</div>
document.addEventListener('click', (e) => {
  const btn = e.target.closest('.acc-trigger');
  if (!btn) return;
  const panel = document.getElementById(btn.getAttribute('aria-controls'));
  const opening = btn.getAttribute('aria-expanded') !== 'true';
  btn.setAttribute('aria-expanded', String(opening));
  btn.dataset.state = opening ? 'open' : 'closed';
  if (opening) panel.hidden = false;           // must be displayed to measure
  panel.style.setProperty('--content-height', panel.scrollHeight + 'px');
  setPresence(panel, opening);                 // recipe 2
});
```

## Gotchas

- **Stuck `body { pointer-events: none }`**: a Dialog plus a modal DropdownMenu unmounting mid-exit could leave the page unclickable. Tracked in #3445, closed 2026-06-01 as a duplicate of #3645. The root cause commenters found: multiple `DismissableLayer` copies (version skew) each restoring a stale value. **Keep every `@radix-ui/*` on one version.** The unified `radix-ui` package does that for you. If it recurs: `modal={false}` on the menu, or open the dialog after the menu unmounts.
- **Scrollbar layout shift** from `react-remove-scroll` when modal parts open (discussion #1100, still reported into March 2026). Fix: `html { scrollbar-gutter: stable }` plus `body[data-scroll-locked] { margin-right: 0 !important }`, or compensate fixed elements. On iOS (overlay scrollbars) this is mostly moot.
- **Exit animation must be a keyframe `animation`.** Presence waits on animations. Per the guide, a plain `transition` on `[data-state=closed]` is not what it waits for. The exact detection mechanism is UNVERIFIED.
- **Bundle:** `@radix-ui/react-dialog@1.3.1` is 39.5 kB min / 13.2 kB gzip on bundlephobia (whole package, 15 deps). That's cheap per primitive, but it adds up across 10+ primitives.
- **Version skew on shadcn projects:** shadcn generates Radix-based code. Mixing old per-primitive packages with `radix-ui` is the main cause of the dismiss-layer bugs above.
- **Unstable APIs** (`unstable_PasswordToggleField`, `unstable_OneTimePasswordField`, `unstable_*` composition parts) can rename in a minor. 1.8.0 did exactly that to the collection APIs.
- **Capacitor/iOS:** no Radix-specific WebKit notes in the docs. Its scroll lock is `react-remove-scroll`'s. Test the iOS keyboard plus a fixed overlay on device (see the `webview-ui` skill).

## Use / don't use (Kenneth's stack)

- **Use** in Next.js App Router prod surfaces (Auctus portal, PropSignal, Wall Street OS) and in shadcn-based prototypes. It's the most battle-tested dismiss-layer and focus stack, the API is stable, and it's MIT. Pin the single `radix-ui` package.
- **Use** for prototypes (React + Tailwind v4 + Framer). With `forceMount` + `asChild`, AnimatePresence can own the exit.
- **Don't use** in Alt. Ego production. It's React-only, and Alt. Ego is vanilla single-file. Steal recipes 1–4 instead. Recipe 1 (layer stack) and recipe 4 (`--content-height`) are the highest-value steals.
- **Consider Base UI instead** for new React work that needs a Drawer/sheet, OTP field, or Combobox filtering. Radix still has no Drawer primitive (UNVERIFIED that one isn't planned).

## Sources

- https://registry.npmjs.org/radix-ui/latest
- https://registry.npmjs.org/@radix-ui/react-dialog/latest
- https://www.radix-ui.com/primitives/docs/overview/releases
- https://github.com/radix-ui/primitives/blob/main/packages/react/radix-ui/CHANGELOG.md
- https://github.com/radix-ui/primitives
- https://www.radix-ui.com/primitives/docs/overview/getting-started
- https://www.radix-ui.com/primitives/docs/guides/styling
- https://www.radix-ui.com/primitives/docs/guides/animation
- https://www.radix-ui.com/primitives/docs/components/dialog
- https://www.radix-ui.com/primitives/docs/components/dropdown-menu
- https://www.radix-ui.com/primitives/docs/components/accordion
- https://www.radix-ui.com/primitives/docs/components/tabs
- https://github.com/radix-ui/primitives/issues/3445
- https://github.com/radix-ui/primitives/discussions/1100
- https://unpkg.com/@radix-ui/react-dialog@1.3.1/dist/index.mjs (checked for `"use client"`)
- https://bundlephobia.com/api/size?package=@radix-ui/react-dialog@1.3.1
- `npm view radix-ui time` / `npm view @radix-ui/react-dialog maintainers` (npm registry)
