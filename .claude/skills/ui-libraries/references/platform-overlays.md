# Platform overlays: dialog, popover, invokers, anchor positioning, top-layer motion

> Verified 2026-10-18 · sources: MDN browser-compat-data 8.1.6 (resolved `data.json` from unpkg, plus the per-feature source JSON on raw.githubusercontent.com) and MDN pages for `<dialog>`, the Popover API and the Invoker Commands API · Alt. Ego floor = iOS 15.0 (WKWebView = device Safari engine; Android = evergreen Chromium WebView, minSdk 24)

What the browser gives you for free so you do not ship a dialog/popover/tooltip/menu library. Read this before `radix.md`, `base-ui.md`, `headless-ui.md`, `ark-zag.md`, `web-awesome.md`: those libraries are, among other things, a polyfill for the platform pieces below that are missing or half-done on a given engine.

How to read the version numbers: BCD stores `safari_ios` and `webview_android` as mirrors of Safari and Chrome. The resolved 8.1.6 package gives the numbers in the table. iOS Safari number = the iOS version the engine ships in. WebView number = the Chrome version the WebView tracks (Alt. Ego's WebView auto-updates, so Android is never the blocker). Where iOS differs from desktop Safari, the cell says so.

## Floor table

| Feature | Chrome | Firefox | Safari | iOS Safari | Android WebView | Alt. Ego verdict vs iOS 15.0 |
|---|---|---|---|---|---|---|
| `<dialog>`, `showModal()`, `close()`, `returnValue`, `cancel`/`close` events, `::backdrop` (dialog) | 37 | 98 | 15.4 | 15.4 | 37 | **blocked until iOS 15.4**; iOS 15.0-15.3 get the fallback in recipe 1 (div + `open` attribute + manual trap) |
| `:modal` | 105 | 103 | 15.6 | 15.6 | 105 | ships with fallback: style `dialog[open]` instead |
| `inert` (HTML attribute and `HTMLElement.inert`) | 102 | 112 | 15.5 | 15.5 | 102 | ships with fallback: `aria-hidden` on siblings plus a Tab loop (iOS 15.0-15.4) |
| `<dialog closedby>` / `closedBy` | 134 | 141 | preview (not shipped) | false | 134 | ships with fallback: `click` on `event.target === dialog` plus `cancel` |
| `dialog.requestClose()` | 134 | 139 | 18.4 | 18.4 | 134 | ships with fallback: dispatch your own close path; `close()` skips `cancel` |
| `beforetoggle`/`toggle` events on `<dialog>` | 132 | 133 | 26 | 26 | 132 | blocked until iOS 26 for dialogs; do not rely on them |
| Popover API: `popover` attr, `popovertarget`, `popovertargetaction`, `showPopover`/`hidePopover`/`togglePopover`, `:popover-open`, `beforetoggle`/`toggle` | 114 | 125 | 17 | 17 (the `popover` IDL property is listed at 18.3 on iOS; see Gotchas) | 114 | **blocked until iOS 17.0**; fallback = `.is-open` class + JS (recipe 2) |
| `popover="hint"` | 151 | 153 | preview (not shipped) | false | 151 | blocked; treat as `manual` (it falls back to `manual` in unsupporting engines per MDN) |
| `togglePopover({force})` options form | 130 | 141 | 18.4 | 18.4 | 130 | ships with fallback: call `showPopover()`/`hidePopover()` |
| Invoker commands: `command`/`commandfor`, `CommandEvent` | 135 | 144 | 26.2 | 26.2 | 135 | **blocked until iOS 26.2**; use `popovertarget` (iOS 17) or a 5-line click handler |
| `command="request-close"` | 139 | 144 | 26.2 | 26.2 | 139 | blocked until iOS 26.2 |
| `ToggleEvent.source` | 140 | 145 | 26.5 | 26.5 | 140 | blocked until iOS 26.5 (BCD value) |
| `anchor-name`, `anchor()` | 125 | 147 | 26 | 26 | 125 | **blocked until iOS 26**; JS positioning fallback in recipe 2 |
| `position-area` | 129 | 147 | 26 | 26 | 129 | blocked until iOS 26 (same fallback) |
| `position-try-fallbacks` | 128 | 147 | 26 | 26 | 128 | blocked until iOS 26 (JS flip in fallback) |
| `position-anchor` (property, `normal` value) | 151 | 151 | 27 | 27 | 151 | the `auto` value is 127 / 147 / 26; use `anchor-name` + explicit `position-anchor: --name` and you need only 26 |
| Implicit anchor from `popovertarget` | 133 | 147 | 26 | 26 | 133 | blocked until iOS 26 |
| `@starting-style` | 117 | 129 | 17.5 | 17.5 | 117 | ships as-is, enhancement only: below 17.5 the overlay just appears |
| `transition-behavior: allow-discrete` | 117 | 129 (partial) | 17.4 | 17.4 | 117 | ships as-is, enhancement only |
| `display` transitions (`transitionable_display`) | 117 | not supported | 18 | 18 | 117 | exit animation via CSS alone needs iOS 18; recipe 1 drives exit with a JS state instead |
| `overlay` property (hold element in top layer through exit) | 117 | not supported | not supported | not supported | 117 | **Chromium only**; never depend on it |
| `overscroll-behavior: contain` | 63 | 59 | 16 | 16 | 63 | ships with fallback: nothing on 15.x (scroll chains), harmless |
| `:has()` (used for `html:has(dialog[open])`) | 105 | 121 | 15.4 | 15.4 | 105 | iOS 15.0-15.3: toggle a class on `<html>` instead |
| `@supports selector()` | 83 | 69 | 14.1 | 14.1 | 83 | ships as-is (this is the feature-test) |

Verdict summary for iOS 15.0: **nothing in this table except `@starting-style`/`allow-discrete` (as no-ops) and `@supports selector()` is usable as-is.** The whole native overlay stack needs a fallback or a floor raise. See "What raising the iOS floor buys".

## `<dialog>`

**What it is.** A top-layer element. `showModal()` makes the rest of the page inert and gives the dialog `aria-modal="true"`; `show()` and the bare `open` attribute give a non-modal dialog with `aria-modal="false"` (MDN dialog page). `::backdrop` styles the layer behind a modal. Cross-browser on Safari/iOS from 15.4.

**API facts (MDN, fetched).**
- `showModal()` dismisses on Esc by default; the dialog behaves as `closedby="closerequest"`. A non-modal dialog does not dismiss on Esc and behaves as `closedby="none"`.
- `closedby` values: `any` (light dismiss, platform action, developer mechanism), `closerequest` (platform action or developer mechanism), `none` (developer mechanism only). Light dismiss equals an `auto` popover's. Chrome 134 / Firefox 141 / Safari not shipped.
- Esc or `requestClose()` fires a `cancel` event first; it is the chance to prevent closure. With several modals open, Esc closes only the last one.
- `<form method="dialog">` (or `formmethod="dialog"` on a button) closes the dialog, saves control state without submitting, and sets `returnValue` to the activated button's value. `requestClose("x")` overwrites `returnValue` before `close` fires, so a `cancel` handler's value is observable only with Esc.
- Initial focus: with `showModal()`, "focus is set on the first nested focusable element". Put `autofocus` on the element you want (MDN recommends the close button, or the dialog itself if it is activated to dismiss). Do not put `tabindex` on `<dialog>`.
- `::backdrop` can blur or darken the inert page. In keyframe animations the backdrop vanishes immediately on close (MDN), so a backdrop fade-out needs the transition route.
- Focus return to the opener on close: UNVERIFIED in this session (the MDN dialog page did not state it; the Popover page states it for popovers). The recipe restores it by hand anyway.

**Replaces from Radix/Base UI/Zag:** top layer (no portal, no z-index war), sibling inerting (`react-remove-scroll`'s sibling hiding, `aria-hidden` package), Esc handling, focus containment (Tab cannot leave a modal), `::backdrop` instead of an overlay div, `form method=dialog` as a result channel.

**Still does NOT do (the libraries do):**
- No scroll lock. The page behind still scrolls on some engines (see Scroll locking).
- No presence/unmount-after-exit: `close()` removes it at once. Exit animation is your job (recipe 1).
- No dismiss-layer stack across non-dialog layers (a menu inside a dialog, a toast over both): Radix's `react-dismissable-layer` and Zag's `dismissable` coordinate that; native gives you Esc-closes-last-modal only.
- No `cancel` on outside click for engines without `closedby`: you write the backdrop-click handler.
- No `data-state` / `data-starting-style` contract. You choose attributes; use `[open]` and a `data-closing` you set (Base UI's `data-starting-style`/`data-ending-style` model, see `base-ui.md`; Headless UI's `data-closed/enter/leave`, see `headless-ui.md`).
- No iOS 15.0-15.3 support at all.
- Nested scroll containers and the soft keyboard: not addressed. Test on device (`webview-ui` skill).

**Minimal code.**
```html
<button data-open-dialog="d1">Open</button>
<dialog id="d1" closedby="any" aria-labelledby="d1t">
  <form method="dialog">
    <h2 id="d1t">Title</h2>
    <button value="cancel" autofocus>Close</button>
    <button value="ok">Confirm</button>
  </form>
</dialog>
<script>
  document.querySelector('[data-open-dialog]').addEventListener('click', e => {
    document.getElementById(e.currentTarget.dataset.openDialog).showModal();
  });
</script>
```

**WebKit-specific.**
- `dialog` ships in 15.4. iOS 15.0-15.3 have no `HTMLDialogElement.showModal`; feature-test `typeof HTMLDialogElement === 'function' && 'showModal' in HTMLDialogElement.prototype` (the repo already does similar tests; see `headless-ui.md` recipe 2).
- `inert` arrives in 15.5, `:modal` in 15.6, `requestClose()` in 18.4, `beforetoggle`/`toggle` on dialog in 26 (BCD).
- `closedby` is "preview" in Safari: do not assume it on any shipping iOS.
- `::backdrop` inheriting from the originating element: Chrome 122 / Firefox 120 / Safari 17.4 (BCD `css.selectors.backdrop.inherit_from_originating_element`). Before iOS 17.4, custom properties set on the dialog do not reach `::backdrop`; set them on `:root` (this matters for `--w-accent` backdrops).
- Scroll lock under WKWebView with the keyboard open: UNVERIFIED. Test on device.

## `inert`

**What it is.** Attribute/property that removes a subtree from hit-testing, focus order and the accessibility tree. Chrome 102 / Firefox 112 / Safari and iOS 15.5. `showModal()` applies it to everything outside the dialog for you.

**Replaces:** `aria-hidden` sibling hiding + `pointer-events:none` + focus guards (Radix `react-focus-guards`, `aria-hidden` package) when you build non-dialog modal surfaces (a custom bottom sheet).

**Does NOT do:** find-in-page: Chrome 124 and Firefox 120 stop `inert` content being found; Safari does not (BCD `ignores_find_in_page`: Safari `false`). Not a visual style: inert content looks normal, add your own dimming. It does not trap focus inside another element, it only removes the rest.

**Minimal code.** `document.querySelector('main').inert = true;` on open, `= false` on close.

**WebKit-specific.** 15.5. For iOS 15.0-15.4, the fallback is `aria-hidden="true"` on siblings plus a manual Tab loop (recipe 1). Unlike `inert`, `aria-hidden` does not block taps or tab stops, so you also need the Tab loop and a full-screen backdrop that catches taps.

## Popover API

**What it is.** `popover` attribute marks an element as a top-layer, toggleable surface with UA default styles. Chrome 114 / Firefox 125 / Safari 17 / iOS 17 / WebView 114.

**Types (MDN, fetched).**
- `popover` or `popover="auto"`: light dismiss (click outside), Esc, usually only one open (showing another hides the first); also dismissed by `showModal()` / `requestFullscreen()` on other elements.
- `popover="manual"`: no light dismiss, multiple may be open; declarative buttons still work.
- `popover="hint"`: light-dismissible, closes other hints but not `auto` popovers; falls back to `manual` in unsupporting engines. Chrome 151 / Firefox 153 / Safari preview: not usable on iOS.
- Two independent stacks (auto and hint); `manual` joins neither.

**Declarative control.** `<button popovertarget="id" popovertargetaction="show|hide|toggle">` (default toggle). Imperative: `showPopover()`, `hidePopover()`, `togglePopover()`. State test: `el.matches(':popover-open')` (calling show on an open popover throws, MDN).

**Events.** `beforetoggle` is cancelable and fires before show/hide; `toggle` fires after. Both are `ToggleEvent` with `oldState`, `newState` (Chrome 114 / Firefox 120 / Safari 17). Calling `showPopover()`/`hidePopover()`/`togglePopover()` inside a `beforetoggle` handler while another popover is mid-transition throws `InvalidStateError`.

**Nesting.** Three ways to make a child not close its parent: DOM descendant; the invoker for the child sits inside the parent; child has `anchor="parentId"`. An `auto` popover cannot have a `hint` parent in the auto stack; if it is nested in a hint, it is downgraded to `hint` (MDN).

**UA styles.** `[popover]` gets `position: fixed; inset: 0; width/height: fit-content; margin: auto; border: solid; padding: .25em; overflow: auto; color: CanvasText; background: Canvas;` and `display: none` when closed. Reset `margin` and `inset` before positioning it yourself (MDN says they conflict).

**Focus (MDN).** The popover is next in tab order after its invoker; closing with the keyboard returns focus to the invoker; an implicit `aria-details` and `aria-expanded` relationship is set. MDN does not cover `autofocus` or trapping on that page: there is **no focus trap**, and focus does not move into the popover on open unless you do it (`autofocus` handling on popovers: UNVERIFIED).

**Replaces from Radix/Base UI/Zag/Headless UI:** portal + z-index, outside-click dismissal, Esc dismissal, invoker focus return, `aria-expanded` wiring, single-open-at-a-time among `auto` popovers.

**Still does NOT do:**
- No role. `popover` adds no ARIA role; menus need `role="menu"`, `menuitem`, roving focus, arrow/Home/End/typeahead (Radix DropdownMenu, Zag menu do all of that).
- No focus move into the content and no trap (menu first-item focus, listbox active-descendant).
- No collision logic below Safari 26: positioning is your job (Floating UI is what Headless UI and Base UI use; see `headless-ui.md`, `base-ui.md` Positioner and `--available-height`).
- No hover-open with delay, grace area/safe polygon (tooltips, hover cards). `popover="hint"` is the intended primitive, not shipped on iOS.
- No submenu logic, no modal blocking of the page (a popover is non-modal, outside is not inert), no scroll lock.
- No exit-animation presence: `display:none` is applied on hide unless you transition `display` (Safari 18+).
- Light dismiss cancels on the next `click`/`pointerup`; drag-out-of-popover edge cases: UNVERIFIED.

**Minimal code.**
```html
<button popovertarget="p1" aria-haspopup="menu">Menu</button>
<div id="p1" popover>
  <button>Rename</button><button>Delete</button>
</div>
```

**WebKit-specific.**
- Attribute and methods at 17.0; BCD lists `HTMLElement.popover` (the IDL property) at **18.3** on iOS while desktop Safari is 17. Treat `el.popover` reads as unavailable before 18.3 and feature-test `typeof HTMLElement.prototype.showPopover === 'function'` instead.
- `togglePopover({force})`/options form: 18.4. Plain `togglePopover(force)` boolean form: 17.
- `popovertarget` implicit anchor reference: Safari 26.
- `::backdrop` on popovers: 17.
- iOS 15-16: attribute ignored, `[popover]` renders as a normal inline element. You **must** hide it (see CSS in recipe 2).

## Invoker commands (`command` / `commandfor`)

**What it is.** Declarative buttons that act on another element without JS. MDN fetched: `commandfor` turns a `<button>` into an invoker; `command` values `toggle-popover`, `hide-popover`, `show-modal`, `close` appear in MDN examples (`show-popover` and `request-close` are not described on the fetched page; BCD lists `request-close`: Chrome 139 / Firefox 144 / Safari 26.2). Custom commands start with `--` and arrive in a `command` event on the target (`event.command`). BCD: Chrome 135 / Firefox 144 / Safari 26.2.

**Replaces:** the 5-line "open button -> `showModal()`" handler and `popovertarget` for dialogs. `popovertarget` only targets popovers; `commandfor` also targets dialogs.

**Does NOT do:** anything the target element does not already do; `CommandEvent` field details (`source`, cancelability) were not stated on the fetched MDN page (BCD confirms `CommandEvent.command` and `.source` exist). Accessibility notes: none on the fetched page, so UNVERIFIED.

**Minimal code.**
```html
<button commandfor="d1" command="show-modal">Open</button>
<dialog id="d1"><button commandfor="d1" command="close">Close</button></dialog>
```

**WebKit-specific.** iOS 26.2. For Alt. Ego use a delegated click handler on `[data-command]` (recipe 1), which you can swap for `command`/`commandfor` after the floor reaches 26.2.

## CSS anchor positioning

**What it is.** Position one element relative to another in CSS, with automatic fallback when it overflows the viewport.

**Properties (BCD 8.1.6).**
- `anchor-name: --name` on the anchor: Chrome 125 / Firefox 147 / Safari and iOS 26.
- `position-anchor: --name` on the positioned element; its `auto` value is 127 / 147 / 26; the `normal` value and the top-level entry read 151 / 151 / 27.
- `position-area: bottom span-right` (grid-of-9 around the anchor): Chrome 129 / Firefox 147 / Safari 26. Many keyword combinations (`top`, `bottom`, `left`, `right`, `block-end`, `self-*`, `span-all`) are Chrome 144 / Firefox 148 / Safari 26; the `span-*` forms and `center` are Chrome 129 / Firefox 147 / Safari 26. The `x-*`/`y-*`/`self-x-*` forms: Safari 26-26.2. If you only use `bottom`, `top`, `span-left`, `span-right`, check the exact keyword in BCD before shipping (the `top`/`bottom` single keywords are the 144/148/26 group).
- `anchor()` function (`top: anchor(bottom)`): Chrome 125 / Firefox 147 / Safari 26. `anchor-size()`: UNVERIFIED (not fetched).
- `position-try-fallbacks: flip-block, flip-inline`: Chrome 128 / Firefox 147 / Safari 26; `flip-x`/`flip-y`: 144 / 147 / 26.2.
- Anchor position container queries (`@container anchored(fallback: ...)`): Chrome 143 only.
- Implicit anchor: `popovertarget` and `commandfor` reference an anchor automatically (Chrome 133 / Firefox 147 / Safari 26). No `anchor-name` needed, but you still write the positioning CSS and reset `margin`/`inset` (MDN).
- `anchor-name` position-after-layout (anchor moves with transformed ancestors): Chrome 144, Firefox no, Safari 27.

**Replaces:** Floating UI's `computePosition` / Radix Popper / Base UI Positioner for the common case (side + align + flip), and `autoUpdate` scroll/resize listeners.

**Does NOT do (they do):** `shift` with padding is partial (`position-area` plus `max-*` and `inset-area` clamping do most, not exactly equal); arrow placement; `size` middleware equivalents (`--available-height` vars from Base UI): you write `max-height: calc(100dvh - ...)` yourself; virtual anchors (context menu at the pointer: no anchor element, fall back to JS coordinates); `hide` when anchor scrolls out (`data-anchor-hidden`): UNVERIFIED native equivalent (`position-visibility` not fetched); RTL and writing-mode handled by logical keywords, which helps.

**Minimal code.**
```css
.trigger { anchor-name: --menu; }
.menu {
  position: fixed; margin: 0; inset: auto;
  position-anchor: --menu;
  position-area: bottom span-right;
  position-try-fallbacks: flip-block, flip-inline;
}
```

**WebKit-specific.** iOS 26 (Safari 26). Nothing earlier. Safari 26 supports the properties above; `position-anchor: normal` and anchor position-after-layout arrive in 27 (BCD). Always gate with `@supports (position-area: bottom)`; keep the JS fallback for the whole 15-25 range.

## Top-layer enter/exit animation

**Facts (MDN dialog and popover pages, fetched).**
- `display` flips `none` to a visible value at 0% on show and at 100% on hide in a transition if `display` is in the transition list with `allow-discrete`.
- `@starting-style` supplies the starting values each time the element opens.
- `overlay` in the transition list defers removal from the top layer until the transition ends (Chromium only).
- Keyframe animations avoid the discrete machinery: no `@starting-style`, no `allow-discrete`, no `overlay`; put `display` in the keyframes.
- A keyframe fade-out of `::backdrop` does not work (backdrop removed at once).

**Engine reality (BCD).** `@starting-style` Chrome 117 / Firefox 129 / Safari+iOS 17.5. `transition-behavior: allow-discrete` Chrome 117 / Firefox 129 (partial) / Safari 17.4. Transitioning `display` itself: Chrome 117 / Firefox no / Safari 18. `overlay`: Chrome 117 only, absent in Firefox and Safari.

**Consequence.** The MDN pattern gives a clean enter on iOS 17.5+ and a clean exit only on Chromium and iOS 18+ minus the top-layer hold (Safari has no `overlay`, so on exit the element drops out of the top layer immediately; whether the exit is visibly cut or clipped on Safari 18: UNVERIFIED, test on device). The portable pattern is: enter with `@starting-style` (pure enhancement, no-op below 17.5), exit with a JS `data-closing` state, then call `close()`/`hidePopover()` on `transitionend` with a timeout safety. That is what recipe 1 does, and it works on iOS 15.4+.

**Replaces:** Radix Presence, Headless UI `<Transition>`, Base UI `data-starting-style`/`data-ending-style` bookkeeping, Motion `AnimatePresence` for simple fades.

**Does NOT do:** interruptible exit (reopen mid-exit) without your own state; exit stacking order guarantees without `overlay`.

## Scroll locking

There is **no native API**. The dialog and popover specs do not lock page scroll (the Zag dialog sets `overflow: hidden` on `body` itself, per `ark-zag.md` line 72). Options, with what is sourced:

| Technique | Works where | Costs | Status |
|---|---|---|---|
| `html:has(dialog[open]) { overflow: hidden; }` | `:has` Safari 15.4 / Chrome 105 / Firefox 121 (BCD) | scrollbar-gutter shift on desktop (`scrollbar-gutter: stable` fixes; Radix notes the same, `radix.md`) | Selector support sourced; whether iOS WKWebView honors `overflow:hidden` on `html` for the main scroller: **UNVERIFIED** (historically weak on iOS Safari; test on device) |
| `overscroll-behavior: contain` on the dialog's scroller | Chrome 63 / Firefox 59 / Safari+iOS 16 (BCD) | stops chaining from the dialog's own scroll to the page; does not stop touches that start on the backdrop | Support sourced; backdrop-gesture behavior UNVERIFIED |
| iOS `position: fixed` body trick (record `scrollY`, `body { position: fixed; top: -scrollY; width: 100% }`, restore `scrollTo` on close) | all engines | loses scroll position if you forget the restore; breaks `100dvh` quirks and the keyboard | Pattern is widely used; **UNVERIFIED** here (no source fetched, not tested on iOS 15 WKWebView) |
| JS `touchmove` preventDefault on the backdrop | all | passive-listener rules, blocks legitimate scroll inside the dialog | UNVERIFIED |

Recommendation: lock with the class on `<html>` + `overflow:hidden` + `overscroll-behavior: contain` on the dialog body, verify on an iOS 15.x and a current iOS device; fall back to the `position: fixed` trick only if the page scrolls behind the dialog on device. Alt. Ego's shell is one document (`webview-ui`), so the page that scrolls is usually a single container: lock that element, not `body`.

## What raising the iOS floor buys

Cumulative. Each step includes everything above it.

| Floor | Unlocks (overlay primitives) | Fallback you can delete |
|---|---|---|
| **15.0** (today) | Nothing native. `@supports selector()`, `:focus-visible`, `prefers-reduced-motion` (Safari 10.1 per BCD) work. `@starting-style`/`allow-discrete` are ignored harmlessly. | n/a |
| **15.4** | `<dialog>` + `showModal()` + `close()` + `returnValue` + `cancel`/`close` events + dialog `::backdrop`; `:has()`; `dvh`/`dvi` units | The div-based modal fallback for 15.0-15.3 (recipe 1) |
| **15.5 / 15.6** | `inert` (15.5), `:modal` (15.6) | `aria-hidden` sibling hiding for custom sheets; `dialog[open]` styling |
| **16.0** | `overscroll-behavior: contain` (Safari 16 per BCD) | Chaining scroll from the dialog body |
| **17.0** | Popover API (`popover`, `popovertarget`, `popovertargetaction`, show/hide/toggle, `:popover-open`, `beforetoggle`/`toggle`, popover `::backdrop`) | `.is-open` class + outside-click + Esc JS for menus/popovers (keep the JS positioning) |
| **17.4 -> 17.5** | `transition-behavior: allow-discrete` (17.4), `@starting-style` (17.5): CSS-only enter animation; `::backdrop` inherits custom properties (17.4) | The "no enter animation" degrade; `--w-accent` on `:root` workaround for backdrops |
| **18.x** | `display` transitions (18), `dialog.requestClose()` (18.4), `togglePopover({force})` (18.4), `HTMLElement.popover` property on iOS (18.3) | `requestClose` shim; JS exit state becomes optional on iOS (still needed for Firefox, which lacks `display` transitions) |
| **26.0** | `anchor-name`, `anchor()`, `position-area`, `position-try-fallbacks`, implicit anchor for `popovertarget`, `beforetoggle`/`toggle` on dialog | The JS popover positioning for Safari/iOS; Floating-UI-style collision for the simple cases |
| **26.2** | `command`/`commandfor`, `CommandEvent`, `command="request-close"`, `flip-x`/`flip-y` | The `[data-command]` click handler |
| **26.5** | `ToggleEvent.source` | Tracking which invoker opened a popover yourself |
| **27** (not shipped as of BCD 8.1.6 data; listed values only) | `position-anchor: normal`, anchor position-after-layout | n/a |
| **Never in WebKit as of BCD 8.1.6** | `popover="hint"`, `closedby` (both "preview"), `overlay` | Keep JS hover delay/grace logic; keep your own backdrop-click handler; keep the JS exit state |

Practical cut points for Alt. Ego: **15.4** deletes the biggest fallback (the modal). **17.0** deletes the menu/popover JS. **26** is where Floating-UI-style code goes away. 18 is the floor if you want enter+exit with no JS state on iOS. Android WebView already has all of it (Chrome 134+ covers everything except `popover="hint"`, `position-anchor: normal`, and some Chrome-only items per table).

## Replicate / progressive-enhancement recipes

Both are vanilla, 48px targets, `--w-accent`, reduced motion handled. Neither loads anything from the network.

### Recipe 1: modal dialog with enter/exit motion, reduced motion, and an iOS 15.0-15.3 fallback

```html
<button class="btn" data-dialog-open="sheet">Open</button>

<dialog id="sheet" class="modal" aria-labelledby="sheet-t" closedby="any">
  <div class="modal__panel" role="document">
    <h2 id="sheet-t">Choose a world</h2>
    <p>Dialog body.</p>
    <div class="modal__actions">
      <button class="btn" data-dialog-close autofocus>Close</button>
      <button class="btn btn--accent" data-dialog-close value="ok">Confirm</button>
    </div>
  </div>
</dialog>

<style>
:root { --w-accent: oklch(0.68 0.19 295); --dur: 220ms; --ease: cubic-bezier(.2,0,.2,1); }

.btn {
  min-width: 48px; min-height: 48px; padding: 0 20px;
  font: inherit; color: inherit; background: transparent;
  border: 1px solid color-mix(in oklab, currentColor 30%, transparent);
  border-radius: 12px; cursor: pointer;
}
.btn--accent { background: var(--w-accent); border-color: transparent; color: #0b0b10; }
.btn:focus-visible, .modal:focus-visible {
  outline: 2px solid var(--w-accent); outline-offset: 2px;
}
@media (forced-colors: active) {
  .btn:focus-visible { outline-color: Highlight; }
}

/* the dialog element is a transparent frame; the panel is the visible surface */
.modal {
  padding: 0; border: 0; background: transparent; color: #eee;
  max-width: min(32rem, calc(100vw - 32px)); width: 100%;
  overscroll-behavior: contain;
}
.modal::backdrop { background: oklch(0.12 0.02 280 / 0.72); }
.modal__panel {
  background: oklch(0.2 0.03 280); border-radius: 20px; padding: 24px;
  box-shadow: 0 24px 64px oklch(0 0 0 / 0.5);
}
.modal__actions { display: flex; gap: 12px; justify-content: flex-end; margin-top: 24px; }

/* motion: enter via transition + @starting-style (no-op below iOS 17.5), exit via data-closing */
@media (prefers-reduced-motion: no-preference) {
  .modal__panel {
    transition: opacity var(--dur) var(--ease), transform var(--dur) var(--ease);
    opacity: 1; transform: none;
  }
  .modal::backdrop { transition: opacity var(--dur) var(--ease); opacity: 1; }
  @starting-style {
    .modal[open] .modal__panel { opacity: 0; transform: translateY(12px) scale(.98); }
    .modal[open]::backdrop { opacity: 0; }
  }
  .modal[data-closing] .modal__panel { opacity: 0; transform: translateY(8px) scale(.98); }
  .modal[data-closing]::backdrop { opacity: 0; }
}

/* fallback for engines without showModal (iOS 15.0-15.3): the JS adds data-fallback */
.modal[data-fallback][open] {
  position: fixed; inset: 0; margin: auto; z-index: 1000; height: fit-content;
  box-shadow: 0 0 0 100vmax oklch(0.12 0.02 280 / 0.72);
}
html[data-scroll-locked] { overflow: hidden; }
</style>

<script>
(() => {
  const NATIVE = typeof HTMLDialogElement === 'function' && 'showModal' in HTMLDialogElement.prototype;
  const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
  const FOCUSABLE = 'a[href],button:not([disabled]),input:not([disabled]),select,textarea,[tabindex]:not([tabindex="-1"])';
  const state = new WeakMap(); // dialog -> { opener, hidden, onKey }

  function open(dlg, opener) {
    const s = { opener, hidden: [], onKey: null };
    state.set(dlg, s);
    document.documentElement.setAttribute('data-scroll-locked', '');
    if (NATIVE) { dlg.showModal(); return; }
    // iOS 15.0-15.3 path: no dialog, no inert.
    dlg.setAttribute('data-fallback', ''); dlg.setAttribute('open', '');
    dlg.setAttribute('role', 'dialog'); dlg.setAttribute('aria-modal', 'true');
    for (const el of document.body.children) {
      if (el !== dlg && !el.contains(dlg)) { el.setAttribute('aria-hidden', 'true'); s.hidden.push(el); }
    }
    s.onKey = (e) => {
      if (e.key === 'Escape') { e.preventDefault(); requestClose(dlg); return; }
      if (e.key !== 'Tab') return;
      const f = [...dlg.querySelectorAll(FOCUSABLE)]; if (!f.length) return;
      const first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    };
    document.addEventListener('keydown', s.onKey);
    (dlg.querySelector('[autofocus]') || dlg.querySelector(FOCUSABLE) || dlg).focus();
  }

  function finish(dlg, value) {
    const s = state.get(dlg); if (!s) return;
    dlg.removeAttribute('data-closing');
    if (value !== undefined) dlg.returnValue = value;
    if (NATIVE) dlg.close(dlg.returnValue);
    else {
      dlg.removeAttribute('open'); dlg.removeAttribute('data-fallback');
      s.hidden.forEach(el => el.removeAttribute('aria-hidden'));
      document.removeEventListener('keydown', s.onKey);
      dlg.dispatchEvent(new Event('close'));
    }
    document.documentElement.removeAttribute('data-scroll-locked');
    if (s.opener && s.opener.isConnected) s.opener.focus();
    state.delete(dlg);
  }

  // animated close: set data-closing, wait for the transition (or a 300 ms cap), then finish
  function requestClose(dlg, value) {
    if (!dlg.hasAttribute('open') || dlg.hasAttribute('data-closing')) return;
    if (reduce()) { finish(dlg, value); return; }
    dlg.setAttribute('data-closing', '');
    const panel = dlg.querySelector('.modal__panel');
    let done = false;
    const go = () => { if (!done) { done = true; finish(dlg, value); } };
    panel.addEventListener('transitionend', go, { once: true });
    setTimeout(go, 300);
  }

  document.addEventListener('click', (e) => {
    const o = e.target.closest('[data-dialog-open]');
    if (o) { open(document.getElementById(o.dataset.dialogOpen), o); return; }
    const c = e.target.closest('[data-dialog-close]');
    if (c) { requestClose(c.closest('dialog'), c.value || 'cancel'); return; }
    // backdrop click: the click target is the <dialog> frame itself (padding is 0)
    if (e.target instanceof HTMLDialogElement && e.target.hasAttribute('open')) requestClose(e.target, 'dismiss');
  });

  // native Esc: intercept cancel so the exit animation runs
  document.addEventListener('cancel', (e) => {
    if (e.target instanceof HTMLDialogElement) { e.preventDefault(); requestClose(e.target, 'cancel'); }
  }, true);
})();
</script>
```

Notes: `closedby="any"` is ignored where unsupported and the click handler covers backdrop dismissal; on engines that do support it, a native light dismiss fires `cancel` first, which this handler routes through the animated path. `finish()` calls `close()` only after `data-closing` has played, so the dialog stays in the top layer for the whole exit (no `overlay` needed). Keep `--dur` at or under 300 ms. Tested syntax only; **not run on a device** (contract rule 4).

### Recipe 2: popover menu with anchor positioning and a JS fallback

```html
<button id="mbtn" class="btn" popovertarget="menu" aria-haspopup="menu" aria-expanded="false">Actions</button>
<div id="menu" class="menu" popover role="menu" aria-labelledby="mbtn">
  <button role="menuitem" class="menu__item" tabindex="-1">Rename</button>
  <button role="menuitem" class="menu__item" tabindex="-1">Duplicate</button>
  <button role="menuitem" class="menu__item" tabindex="-1">Delete</button>
</div>

<style>
:root { --w-accent: oklch(0.68 0.19 295); }
.btn, .menu__item { min-height: 48px; min-width: 48px; font: inherit; color: inherit; cursor: pointer; }
.btn { padding: 0 20px; background: transparent; border: 1px solid color-mix(in oklab, currentColor 30%, transparent); border-radius: 12px; }
.menu {
  margin: 0; padding: 6px; min-width: 200px; border: 1px solid oklch(0.4 0.03 280);
  border-radius: 14px; background: oklch(0.22 0.03 280); color: #eee;
  position: fixed; inset: auto;               /* reset UA inset:0 / margin:auto (MDN) */
  overscroll-behavior: contain;
}
.menu__item {
  display: block; width: 100%; padding: 0 14px; text-align: left;
  background: transparent; border: 0; border-radius: 10px;
}
.menu__item:hover { background: color-mix(in oklab, var(--w-accent) 18%, transparent); }
.menu__item:focus-visible, .btn:focus-visible { outline: 2px solid var(--w-accent); outline-offset: 2px; }
@media (forced-colors: active) { .menu__item:focus-visible, .btn:focus-visible { outline-color: Highlight; } }

/* Engines with the Popover API: UA hides it. Engines without (iOS < 17): hide it ourselves. */
@supports not selector(:popover-open) {
  .menu { display: none; }
  .menu.is-open { display: block; }
}

/* Engines with anchor positioning (Safari/iOS 26, Chrome 125+, Firefox 147+) */
@supports (anchor-name: --a) and (position-area: bottom) {
  #mbtn { anchor-name: --mbtn; }
  .menu {
    position-anchor: --mbtn;
    position-area: bottom span-right;         /* below the button, left edges aligned */
    position-try-fallbacks: flip-block, flip-inline;
    margin-block: 6px;
    max-block-size: calc(100dvh - 24px);
    overflow: auto;
  }
}

/* enter/exit: enhancement only (iOS 17.5+ enter; display transition 18+/Chromium) */
@media (prefers-reduced-motion: no-preference) {
  .menu { transition: opacity 160ms, transform 160ms, display 160ms allow-discrete, overlay 160ms allow-discrete; }
  .menu:popover-open { opacity: 1; transform: none; }
  .menu:not(:popover-open) { opacity: 0; transform: translateY(-4px); }
  @starting-style { .menu:popover-open { opacity: 0; transform: translateY(-4px); } }
}
</style>

<script>
(() => {
  const btn = document.getElementById('mbtn'), menu = document.getElementById('menu');
  const HAS_POPOVER = typeof menu.showPopover === 'function';
  const HAS_ANCHOR = CSS.supports('position-area: bottom') && CSS.supports('anchor-name: --a');
  const items = () => [...menu.querySelectorAll('[role=menuitem]')];
  const isOpen = () => HAS_POPOVER ? menu.matches(':popover-open') : menu.classList.contains('is-open');

  function place() {                    // JS fallback for engines without anchor positioning
    if (HAS_ANCHOR) return;
    const r = btn.getBoundingClientRect(), m = menu.getBoundingClientRect();
    const vw = innerWidth, vh = innerHeight, gap = 6, pad = 12;
    let top = r.bottom + gap;
    if (top + m.height > vh - pad && r.top - gap - m.height >= pad) top = r.top - gap - m.height; // flip-block
    let left = r.left;
    if (left + m.width > vw - pad) left = Math.max(pad, r.right - m.width);                        // flip-inline
    menu.style.top = Math.max(pad, top) + 'px';
    menu.style.left = left + 'px';
    menu.style.maxHeight = (vh - 2 * pad) + 'px';
  }

  function onOpen() {
    btn.setAttribute('aria-expanded', 'true');
    place();
    (items()[0]).focus();               // popover does NOT move focus in; menus must
  }
  function onClose(returnFocus) {
    btn.setAttribute('aria-expanded', 'false');
    if (returnFocus) btn.focus();
  }

  if (HAS_POPOVER) {
    menu.addEventListener('beforetoggle', e => { if (e.newState === 'open') { requestAnimationFrame(place); } });
    menu.addEventListener('toggle', e => { e.newState === 'open' ? onOpen() : onClose(false); });
  } else {
    btn.addEventListener('click', () => {            // popovertarget is ignored on iOS < 17
      if (isOpen()) { menu.classList.remove('is-open'); onClose(true); }
      else { menu.classList.add('is-open'); onOpen(); }
    });
    document.addEventListener('pointerdown', e => {  // light dismiss
      if (isOpen() && !menu.contains(e.target) && !btn.contains(e.target)) { menu.classList.remove('is-open'); onClose(false); }
    });
  }

  menu.addEventListener('keydown', e => {            // roving focus: popover gives none of this
    const list = items(), i = list.indexOf(document.activeElement);
    const go = n => { e.preventDefault(); list[(n + list.length) % list.length].focus(); };
    if (e.key === 'ArrowDown') go(i + 1);
    else if (e.key === 'ArrowUp') go(i - 1);
    else if (e.key === 'Home') go(0);
    else if (e.key === 'End') go(list.length - 1);
    else if (e.key === 'Escape') {
      e.preventDefault();
      if (HAS_POPOVER) menu.hidePopover(); else { menu.classList.remove('is-open'); }
      onClose(true);
    } else if (e.key === 'Tab') {                    // menus close on Tab
      if (HAS_POPOVER) menu.hidePopover(); else menu.classList.remove('is-open');
      onClose(false);
    }
  });
  menu.addEventListener('click', e => {
    if (!e.target.closest('[role=menuitem]')) return;
    if (HAS_POPOVER) menu.hidePopover(); else menu.classList.remove('is-open');
    onClose(true);
  });
})();
</script>
```

Notes: the `place()` fallback is sized for the one menu case; it repositions only on open (no scroll/resize tracking; add a `resize` listener if the menu stays open). Native light dismiss and Esc come with `popover="auto"` where supported; on iOS 17-25 the native Esc also closes it, and focus returns to the invoker natively. Typeahead is omitted. Not run on a device.

## Gotchas

- **`@supports not selector(:popover-open)` is the safe fallback gate.** Writing `.menu:not(:popover-open) { display:none }` directly drops the whole rule on iOS < 17 because the selector list is invalid, which leaves the menu visible.
- **iOS 15.0-15.3 has no `<dialog>` at all.** It parses as an unknown inline element; `showModal` is undefined and throws. Feature-test, don't UA-sniff.
- **BCD `HTMLElement.popover` = 18.3 on iOS vs 17 on desktop Safari** is an explicit override in the data. The attribute (`html.global_attributes.popover`) is 17 on both. Do not read `el.popover` in code for feature detection.
- **`popover` has no role and no keyboard model.** Radix/Zag menus give arrow keys, typeahead, first-item focus; you must write them (recipe 2).
- **`display: none` on hide kills an exit animation** unless `display` is transitioned (Safari 18+, Chromium, not Firefox). Do not rely on it for Alt. Ego; drive exit from JS state.
- **`overlay` is Chromium-only.** Anything written as "MDN pattern" (`overlay ... allow-discrete`) will visually cut off the exit on Safari and Firefox (the cut itself on Safari: UNVERIFIED, test on device).
- **Backdrop custom properties.** Before iOS 17.4 `::backdrop` does not inherit from its originating element; set tokens on `:root`.
- **`closedby` and `popover="hint"` are "preview" in Safari.** Not shippable on iOS today.
- **Default UA popover `inset:0; margin:auto`** centers it; positioning CSS must reset both (MDN).
- **Show during a toggle throws.** Calling `showPopover()` from `beforetoggle` of another popover mid-transition raises `InvalidStateError` (MDN). Use `:popover-open` guards.
- **Light dismiss + dialogs.** A successful `showModal()` closes open `auto` popovers (MDN), so a popover cannot stay open behind a dialog it launched. A popover *inside* a dialog works (it is in the dialog's top-layer subtree; combination behavior on WebKit: UNVERIFIED).
- **Forced-colors.** Use `outline` (not `box-shadow`) for focus; box-shadow is removed in forced-colors mode (general platform behavior; not sourced this session).
- **Android WebView safe-area 0px bug (WebView < 140)** affects dialogs that pad by `env(safe-area-inset-*)`; see `webview-ui`.
- **Scroll lock on WKWebView + keyboard** is untested here (see Scroll locking).

## Use / don't use per surface

| Surface | Use native | Keep a library |
|---|---|---|
| **Alt. Ego production** (floor 15.0) | Today: native `<dialog>` only behind the recipe 1 fallback; `popover` only behind the recipe 2 fallback. Motion via `@starting-style` as pure enhancement. Plan the floor raise: **15.4** removes the modal fallback, **17.0** removes the popover JS, **26** removes the positioning JS. | For the widgets with real behavior depth (combobox, menu with submenus, tooltip with grace area, nested dismiss layers, drawer drag) adopt `ark-zag.md` (vanilla Zag) or Web Awesome (`web-awesome.md`), one engine per app. Zag handles scroll lock and the iOS 15 gaps for you. |
| **Next.js production** (Auctus portal, PropSignal, WSO) | Desktop and current-mobile browsers: native `<dialog>` for confirmations/alerts is viable (Chrome/Firefox/Safari 15.4+). `popovertarget` for simple disclosures and tooltips-as-popovers where Safari 17+ is acceptable. | shadcn on Base UI or Radix for anything with menus, selects, comboboxes, nested layers, or focus rules (`radix.md`, `base-ui.md`). Don't mix with raw `popover`: two dismiss stacks. |
| **One-file internal tools / cockpits** | Yes, everything. Targets are modern desktop Chromium/Safari/Firefox; use `<dialog>`, `popover`, `commandfor` (Chrome 135/Firefox 144/Safari 26.2 or add the 5-line handler), `position-area` with `@supports` guard. Zero dependencies. | None needed. Add the roving-focus snippet from recipe 2 for menus. |
| **Marketing** (Auctus site, static HTML) | Yes for modals/menus/mobile nav: `<dialog>` + `popover` with a graceful no-JS state (content visible, links work). One signature motion at most. | None. |

## Sources

Fetched this session:
- https://unpkg.com/@mdn/browser-compat-data@latest/data.json (resolved to @mdn/browser-compat-data 8.1.6; all engine versions in the table, including `safari_ios` and `webview_android`)
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/html/elements/dialog.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/html/elements/button.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/HTMLDialogElement.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/HTMLElement.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/CommandEvent.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/ToggleEvent.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/selectors/popover-open.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/selectors/backdrop.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/selectors/modal.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/anchor-name.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/position-anchor.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/position-area.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/position-try-fallbacks.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/types/anchor.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/at-rules/starting-style.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/transition-behavior.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/overlay.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/overscroll-behavior.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/at-rules/supports.json and .../css/selectors/has.json (versions for `@supports selector()` and `:has()`)
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dialog
- https://developer.mozilla.org/en-US/docs/Web/API/Popover_API/Using
- https://developer.mozilla.org/en-US/docs/Web/API/Invoker_Commands_API

Not fetched, so UNVERIFIED: `html/global_attributes/inert.json` and `popover.json` source files (404; resolved package used instead), iOS scroll-lock techniques, `anchor-size()`, `position-visibility`, dialog focus-return behavior, popover `autofocus` handling, dialog-inside-popover interactions on WebKit, device behavior of every recipe.
