# Pattern: Menu (menu button + action menu)

> Verified 2026-10-18 · APG: https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/ (button side) + https://www.w3.org/WAI/ARIA/apg/patterns/menubar/ (the menu keyboard contract the menu-button page defers to) · recipe: recipes/menu.html (harness status filled in by JARVIS)

A menu is a short list of **verbs** attached to a button: Rename, Duplicate, Pin, Delete. It is not a form control and it does not hold a value. That one fact settles most of the "menu or something else" arguments below.

## Pick the right pattern

| You need | Use | Not a menu because |
|---|---|---|
| 2-10 commands on an object (row `⋯`, card actions, toolbar overflow) | **Menu button + `role=menu`** (this file) | n/a |
| Pick one value that stays visible after closing (sort order, world, currency) | **Select / listbox** (`role=listbox` + `option`, or native `<select>`) | A menu fires and forgets. A listbox owns a value, `aria-selected`, and its button shows the current value |
| Type to filter a long list, then pick | **Combobox** (`role=combobox` + `listbox`) | Focus stays in the input. A menu moves focus into the items |
| Many verbs (>15), searchable, keyboard-first (cockpits, WSO) | **Command palette** (cmdk, Raycast ⌘K action panel, `raycast.md`) | Search-first. A menu is scan-first. Raycast puts the long tail of verbs behind ⌘K and keeps ↵ / ⌘↵ for the first two (`raycast.md`) |
| Show/hide a block of links or content (site nav, "more filters") | **Disclosure** (`<button aria-expanded>` + region, or `<details>`) | Links and form fields inside a `role=menu` lose their normal Tab and screen-reader browsing. APG does ship a "Navigation Menu Button" example (menu items that behave as links), but a disclosure is the cheaper, safer default for site nav (the APG disclosure-navigation page was not fetched: UNVERIFIED) |
| A persistent row of commands (editor formatting) | **Toolbar** (`role=toolbar`, roving tabindex) | Always visible. No popup, no open state |
| An app-level File/Edit/View bar (desktop app UI only) | **Menubar** (`role=menubar`) | Horizontal, persistent, Left/Right between top items (APG menubar). Almost never right on the web or a phone |
| Right-click / long-press on an object | **Context menu** (same `role=menu`, opened at the pointer) | Same contract, different trigger and a virtual anchor (a point, not an element; `floating-ui.md` virtual elements). Ark opens one on a ~700 ms touch/pen long-press; React Aria uses `trigger="longPress"` with Alt+↓ as the keyboard path |
| Phone, destructive or >6 actions, thumb reach matters | **Action sheet** (bottom sheet dialog with buttons) | A dialog, not a menu. Use the dialog/sheet pattern. Fine to render the same verbs either way by breakpoint |

Rule of thumb: if the button label should change after the choice, it is a select. If the choice runs a command, it is a menu.

## The contract

From the fetched APG pages. The menu-button page covers only the button; it says "The keyboard behaviors needed after the menu is open are described in the Menu and Menubar Pattern."

**Roles, states, properties**

| Element | Role / attribute | Value | Source |
|---|---|---|---|
| Trigger | `button` (a native `<button>`) | n/a | APG menu-button: "The element that opens the menu has role button" |
| Trigger | `aria-haspopup` | `menu` (or `true`) | APG menu-button |
| Trigger | `aria-expanded` | `true` while shown, `false` when hidden | APG menu-button |
| Trigger | `aria-controls` | id of the menu (optional) | APG menu-button |
| Popup | `role=menu` | n/a | APG |
| Popup | `aria-labelledby` | the trigger's id (or `aria-label`) | APG menubar: for a menu it "refers to the menuitem or button that controls it" |
| Items | `menuitem` / `menuitemcheckbox` / `menuitemradio` | n/a | APG menubar |
| Checkable items | `aria-checked` | `true` / `false` | APG menubar |
| Disabled item | `aria-disabled="true"` | n/a | APG menubar |
| Separator | `role=separator` | not focusable, not interactive | APG menubar |
| Focus model | each item `tabindex=-1` + `element.focus()` (roving), **or** container focus + `aria-activedescendant` | n/a | APG menubar; both APG action-menu examples exist |
| Orientation | menus default to vertical | set `aria-orientation` only if it differs | APG menubar |

**Keyboard**

| Where | Key | Behavior | APG status | Recipe |
|---|---|---|---|---|
| Trigger | Enter | open, focus first item | required | yes (native click) |
| Trigger | Space | open, focus first item | required | yes (native click on keyup) |
| Trigger | ↓ | open, focus first item | optional | yes |
| Trigger | ↑ | open, focus last item | optional | yes |
| Menu | ↓ / ↑ | next / previous item, "optionally wrapping" | wrap optional | **wraps** |
| Menu | Home / End | first / last item ("If wrapping isn't supported" per the fetched summary; we bind them anyway) | | yes, plus PageUp/PageDown like Headless UI |
| Menu | Enter | activate and close (or open a submenu) | required | yes |
| Menu | Space | checkbox: toggle **without closing**; radio: check without closing; menuitem: activate and close | all optional | yes |
| Menu | printable char | focus the next item whose label starts with it; no match = focus doesn't move | optional | yes, with a 500 ms multi-char buffer and same-letter cycling |
| Menu | Escape | close, return focus to the opener | required | yes |
| Menu | Tab / Shift+Tab | do not move between items; move focus out and close all menus | required | yes (Tab = next control after the button, Shift+Tab = the button) |
| Submenu | → / ← | open submenu / close it and return to its parent item | required if submenus | not in recipe |

**Focus rules.** On open, focus goes to the first item (APG menubar: "When a `menu` opens ... keyboard focus is placed on the first item"). On close by Escape, focus returns to the opener. The menu-button page doesn't say where focus goes after an item is chosen; every library studied returns it to the trigger, and so does the recipe. **Disabled items are focusable but cannot be activated** (APG menubar notes).

**Where APG is silent and phones need more:**
- **Touch open.** APG assumes a keyboard. Moving real focus to item 1 on a finger tap paints a highlight that looks like a preselection. The recipe focuses the menu container on a touch open (arrows still work from there) and keeps APG first-item focus for keyboard, mouse and screen-reader "virtual" clicks (which carry no pointer events, the case React Aria's `usePress` names `virtual`, `react-aria.md`).
- **Android hardware back** should close an open menu before it navigates. Not covered by APG. See Phone specifics.
- **Screen-reader swipe order** follows the DOM, so the menu must sit right after its button in the DOM even when it renders in the top layer.
- **Hover** does not exist on touch. Never require hover to open or to reveal an item.

## Numbers canon

| Quantity | What the sources say | We choose | Why |
|---|---|---|---|
| Item height | Radix example `min-h-12` = 48px (`radix.md`); Headless UI replication `.tap` 48px (`headless-ui.md`); contract floor 48px | **48px** everywhere; one-file desktop tools may use 32-36px | Contract rule: every target ≥ 48×48. Linear's density comes from removing chrome, not shrinking type (15px body, `linear.md`), so don't shrink rows on a phone |
| Menu padding | Radix example `p-1` = 4px (`radix.md`); Headless UI replication 4px (`headless-ui.md`) | **6px** | Enough inset that the item highlight never touches the container border; 4px reads cramped at 48px rows |
| Container radius / item radius | Headless UI replication 12px / 8px (`headless-ui.md`); M3 shape scale extra-small 4, small 8, medium 12 (`material-3.md`) | **12px / 8px** | Matches M3 medium/small; M3's own menu corner token: UNVERIFIED (m3.material.io returned no body) |
| Min width | Headless UI replication 12rem = 192px (`headless-ui.md`); platform-overlays recipe 200px | **224px**, max `100vw − 16px` | Fits "Pin to top" + a hint column at 16px text with no wrap |
| Gap from trigger | Radix `sideOffset` 0; Base UI `sideOffset` 0; Web Awesome `distance` 0 (all fetched); Headless UI replication 8px; Floating UI tier 3 `gap` 8 | **6px** | 0 makes the border touch the trigger; 6-8 is where the hand-built recipes land |
| Viewport/collision padding | Radix `collisionPadding` 0; Base UI 5; Floating UI tier 3 `pad` 8 | **8px** (+ safe-area inset on device) | Radix's 0 lets a shadow touch the screen edge |
| Default placement | Radix `side=bottom align=center`; Base UI `bottom`/`center`; Web Awesome `bottom-start`; Headless UI example `anchor="bottom start"` | **bottom, start edges aligned** (`position-area: bottom span-right`) | Action labels are start-aligned text; centering a 224px menu under a 48px `⋯` button pushes it off a phone's edge and then the shift fights the flip |
| Wrap at ends | Radix `loop` false; Ark `loopFocus` false; Base UI `loopFocus` true; React Aria `shouldFocusWrap` opt-in; APG optional | **wrap** | Short lists: ↑ from the top reaching Delete is one key, not five. Base UI and the brief agree |
| Type-ahead reset | Headless UI replication 350 ms (its own choice; library timeout UNVERIFIED); Radix "supported", timeout not documented | **500 ms**, same-letter repeats cycle | Our number, UNVERIFIED against any library. Long enough for "de" on a phone keyboard, short enough that a second "d" a second later starts fresh |
| Hover-open delay (menubars, submenus) | Base UI Trigger `delay` 100 ms, `closeDelay` 0; React Aria submenu `delay` 200 ms (fetched) | 100-200 ms if ever used | Not used in an action menu |
| Long-press open (context menu) | Ark ~700 ms for touch/pen (fetched); React Aria `longPress` + Alt+↓ | 500-700 ms, plus a keyboard path | UNVERIFIED which number feels native on iOS; test on device |
| Enter motion | M3 durations short3 150 ms, standard easing `cubic-bezier(.2,0,0,1)` (`material-3.md`); harness wants ≤ 300 ms | **140 ms**, opacity + 4px translate + 0.98 scale, standard easing | One perceptible beat; menus are opened dozens of times a session |
| Exit motion | Web Awesome exposes `--hide-duration`; `display`/`overlay` exit tricks are Chromium/iOS 18 only (`platform-overlays.md`) | **0 ms** (instant close) | Exit animation on a menu buys nothing and needs JS presence on iOS < 18 |
| Reduced motion | contract rule | no animation at all | `@media (prefers-reduced-motion: no-preference)` wraps the keyframe |
| z-index | Linear ladder: popover 600, command-menu 650, dialog 700, context-menu 1200 (`linear.md`) | top layer when `popover` exists; **1000** in the fallback | The top layer makes z-index moot; the fallback needs one number above page chrome |
| Elevation | M3: shadows only for floating things such as menus (`material-3.md`) | 2-layer shadow (`0 16px 48px /.55`, `0 2px 8px /.4`) + 1px border | On a near-black page the border does the separating; the shadow is depth |
| Highlight fill | M3 state layers: hover .08, focus .10 (`material-3.md`) | accent at .18-.20 alpha (`--w-accent-soft`) | Dark surfaces need more alpha than M3's light-theme numbers to read; hexes per world are explicit so iOS 15 needs no `color-mix()` |

## How the best libraries do it

| Library | Close on select | Checkbox item | Disabled item | Wrap default | Type-ahead | Modal default | Positioning | Notes |
|---|---|---|---|---|---|---|---|---|
| **Radix** DropdownMenu (`radix.md`, fetched docs) | yes (`onSelect`; keep-open via `preventDefault` UNVERIFIED this session) | `CheckboxItem`, `checked` may be `'indeterminate'` | `data-disabled`; keyboard skip not stated on the docs page (UNVERIFIED) | `loop` **false** | supported, timeout undocumented | `modal` **true** (outside interaction blocked) | Floating UI via `@radix-ui/react-popper`; `--radix-dropdown-menu-content-available-height`, `-transform-origin`, `-trigger-width` | Known bug: Dialog + modal DropdownMenu unmounting mid-exit could leave `body { pointer-events:none }`; keep all `@radix-ui/*` on one version (`radix.md`) |
| **Base UI** Menu (`base-ui.md`, fetched docs) | Item `closeOnClick` **true** | CheckboxItem / RadioItem `closeOnClick` **false** | `disabled`: "ignore user interaction"; focusability not stated | `loopFocus` **true** | via `label` override | `modal` **true**; on touch it blocks outside taps but the page may still scroll | Floating UI; `collisionPadding` 5, `side` bottom, `align` center, `sideOffset` 0; `--available-height`, `--transform-origin` | `highlightItemOnHover` true; hover-open `delay` 100 ms; 1.9 preview filter input: touch/pen opens don't focus the input, so the soft keyboard stays down |
| **React Aria** Menu (`react-aria.md`, fetched docs) | `shouldCloseOnSelect` (default not stated) | `selectionMode` | `disabledKeys`: "cannot be selected, focused" (**skipped**) | `shouldFocusWrap` opt-in | `textValue` | n/a (Popover) | own engine, not Floating UI (`floating-ui.md`) | Best press semantics: ignores held-key repeats ("holding Enter can't open a menu and then select an item"), handles virtual clicks, guards iOS long-press text selection (`react-aria.md`) |
| **Headless UI** Menu (`headless-ui.md`) | yes | n/a (actions only) | "focuses the first **enabled** item" (**skipped**) | not stated | "typing letters focuses the first item whose text matches" | `modal` adds scroll lock, trap, inert | Floating UI via `anchor="bottom start"`, `--anchor-gap`, `--button-width` | 2.2.7 fixed double-invoked items and keyboard nav activating hovered items |
| **Ark / Zag** menu (`ark-zag.md`, fetched Ark docs) | `closeOnSelect` **true** (per item too) | CheckboxItem / RadioItem + `valueText` | `data-disabled`; skip not stated | `loopFocus` **false** | `typeahead` **true** | n/a | `@zag-js/popper` → `@floating-ui/dom` (`floating-ui.md`) | Context menu on right-click and ~700 ms touch/pen long-press; nested menus via `TriggerItem`. Framework-free via `@zag-js/vanilla`; zagjs.com docs returned HTTP 500 this session |
| **Web Awesome** `wa-dropdown` (`web-awesome.md`, fetched docs) | yes, **even checkable items** ("flips its checked state and closes"); keep open with `preventDefault()` on `wa-select` | `type="checkbox"` | `disabled` = unselectable | not stated | not mentioned | n/a | `wa-popup`; `placement` default `bottom-start`, `distance` 0 | `variant="danger"` for destructive; submenus via `slot="submenu"`, docs advise one level max; `--show-duration` / `--hide-duration` |
| **Platform** `popover` + anchor (`platform-overlays.md`) | your code | your code | your code | your code | none | non-modal | `position-area` + `position-try-fallbacks` (iOS 26) | Gives top layer, light dismiss, Esc, invoker focus return, implicit `aria-expanded`. Gives **no role, no roving focus, no type-ahead** |
| **Raycast** action panel (`raycast.md`) | yes | n/a | n/a | n/a | the panel has its own search | n/a | n/a | Grammar to steal for cockpits: first action = ↵, second = ⌘↵, the rest behind ⌘K with shortcuts shown inline, destructive verbs on ⌃ not ⌘, submenu labels end in `…` |

**Where they disagree, and our side:**
1. **Disabled items.** APG: focusable, not activatable. React Aria and Headless UI: skipped. Radix/Base UI/Ark: not stated on the docs pages fetched. **We take APG.** A skipped item is invisible to keyboard and screen-reader users, who then can't learn it exists or why it's off ("Archive · Pro"). The cost is one extra arrow press. The recipe proves it: ↓↓ lands on Archive, Enter does nothing, the menu stays open.
2. **Checkbox items and closing.** Web Awesome closes on every select; Base UI keeps checkbox/radio items open on click; APG makes Space toggle in place and Enter close. **We take APG for keys and Base UI for pointer**: Space and click toggle in place, Enter toggles and closes. Toggling three settings shouldn't take three opens.
3. **Wrap.** Radix and Ark default off, Base UI on, APG optional. **On.**
4. **Modal.** Radix and Base UI default `modal: true`: outside clicks are blocked and the page is locked. The platform popover is non-modal. **Non-modal** for an action menu: the first outside tap closes it and the page underneath stays usable. Radix's stuck-`pointer-events` bug lives in exactly that modal machinery.

## Phone specifics

- **48px rows**, full-width hit area (the whole row is the target, not the label).
- **Tap opens; no hover anywhere.** The recipe moves focus to items on `pointermove` only when `pointerType === 'mouse'`, so touch never gets a sticky highlight. A finger tap on the trigger focuses the menu container, not item 1 (see the contract).
- **Text selection on long press.** `user-select: none` + `-webkit-user-select: none` on items; React Aria also sets it page-wide during a touch press because iOS can select neighbouring text otherwise (`react-aria.md`). `-webkit-tap-highlight-color: transparent` and `touch-action: manipulation` on the trigger.
- **Positioning in WKWebView.** iOS < 26 has no anchor positioning, so every iPhone below 26 runs the JS flip+clamp. It listens to `visualViewport` resize, because the soft keyboard and pinch-zoom shrink the visual viewport without a window resize (`floating-ui.md`). Add `env(safe-area-inset-*)` to the 8px viewport pad in Capacitor, and remember Android WebView < 140 reads safe-area insets as 0px (`webview-ui`).
- **iOS < 17 has no top layer.** The fallback menu is `position: fixed` with a z-index, so it must not sit inside a `transform`/`filter`/`will-change` ancestor (that makes fixed relative to the ancestor) or an `overflow: hidden` card (it clips). Keep the menu a sibling of its trigger at a level with no such ancestor, or move it under `<body>` (`floating-ui.md` tier-3 limits).
- **Android hardware back.** Close an open menu on back before the app navigates. In Capacitor that is the `@capacitor/app` `backButton` listener (API name UNVERIFIED this session). Whether Android WebView routes back to a `popover="auto"` close request on its own is UNVERIFIED; don't rely on it.
- **VoiceOver / TalkBack.** The menu follows the trigger in DOM order, so a swipe goes trigger → items. The menu is non-modal, so a swipe can continue past the last item into the page. That's acceptable for a non-modal menu, and Escape or the two-finger scrub (VoiceOver's dismiss gesture; whether it reaches our Escape path is UNVERIFIED) closes it. `aria-disabled` is announced as dimmed; `aria-checked` as checked.
- **Destructive items.** On a phone, Delete in a menu should open a confirm (action sheet) or offer undo (toast). One mis-tap at 48px row spacing is likely.

## Failure modes

| Bug everyone ships | Symptom | Fix (in the recipe) |
|---|---|---|
| **Space keyup reopens the menu** | Space on an item closes the menu, focus returns to the trigger, the keyup then "clicks" the trigger and reopens it | Activate Space on **keyup** inside the menu, like a native button. Same reason the items are `div role=menuitem`, not `<button>` (`headless-ui.md`) |
| **Held Enter opens then selects** | Holding Enter on the trigger opens the menu and the auto-repeat activates item 1 | Ignore `keydown` with `e.repeat` for activation (`react-aria.md` `usePress`) |
| **Focus lost on close in WebKit** | After a click-select, focus lands on `<body>`, and the next Tab starts from the top of the page | Always `trigger.focus()` explicitly. WebKit never focused the button on click (contract engine fact) |
| **Click on the open trigger: close then reopen** | Outside-dismiss fires on pointerdown (trigger is "outside"), then the click handler sees "closed" and opens again | Popover path: `popovertarget` makes the invoker count as inside for light dismiss. Fallback: the outside handler ignores the trigger, and the click handler toggles |
| **Popover rendered as plain text on iOS 15-16** | `popover` in markup is ignored, so the menu shows inline | Add `popover` / `popovertarget` from JS only after detection; keep `hidden` in markup (`platform-overlays.md`: iOS 15-16 render `[popover]` inline) |
| **CSS gate disagrees with JS gate** | `@supports (anchor-name: …)` applies anchor CSS while JS thinks there is no anchor support (or the reverse) | Gate CSS on a class that JS sets from the same `CSS.supports()` call. Also `@supports not selector(:popover-open)` is the only safe pure-CSS gate (`platform-overlays.md`) |
| **Author `display` breaks popover hiding** | `.menu { display: grid }` overrides the UA `display: none` for a closed popover, so the menu never hides | Never set `display` on the popover element; lay out an inner wrapper |
| **UA popover centering** | Menu appears in the middle of the screen | Reset `inset: auto; margin: 0` (UA gives `inset: 0; margin: auto`; MDN via `platform-overlays.md`) |
| **Transform fight** | The enter animation's `transform` overwrites a `translate(x,y)` position, so the menu jumps to 0,0 for 140 ms | Position with `top/left` (JS) or anchor CSS; keep `transform` for motion only (`floating-ui.md` gotcha) |
| **Two highlights** | `:hover` paints one row, keyboard focus another | Mouse `pointermove` moves real focus; style `:focus` only. Base UI's `highlightItemOnHover` and Headless UI's 2.2.7 fix are the same lesson |
| **Tab into the void** | Tab from an item: the menu hides mid-keystroke, focus falls to `<body>` | `preventDefault`, close, then focus the next tabbable after the **trigger** yourself (Shift+Tab → the trigger) |
| **Stale type-ahead** | "p" then Space then "d" searches for "pd" and nothing moves | Reset the buffer on every non-character key and after 500 ms |
| **Listeners leak** | Scroll/resize handlers stay bound after close; jank grows per open | Track only while open; `stopTracking()` on every close path, including light dismiss (`floating-ui.md`: "must only run while the floating element is open") |
| **Light dismiss desyncs state** | A native light dismiss closes the popover but `aria-expanded` stays `true` | Sync state in the `toggle` event (`newState === 'closed'`), not only in your own close function |
| **Modal menu + dialog** | Page left with `pointer-events: none` (Radix #3445/#3645, `radix.md`) | One Radix version; or `modal={false}`; or open the dialog after the menu unmounts |
| **Menu for navigation** | Links in `role=menu` lose normal link browsing for screen-reader users | Use a disclosure for site nav (see Pick the right pattern) |

## The recipe

`recipes/menu.html` is the source of truth. It contains a menu button opening an action menu: Rename, Duplicate, Archive (disabled, focusable, announced as dimmed, with a "Pro" hint), a separator, Pin to top (`menuitemcheckbox`), and Delete (destructive, own colour). Plus a world switcher (violet / cyan / gold `--w-accent`), a "Next control" button for Tab, and a `role=status` line that announces what ran.

**Feature-detection ladder.** There are two independent axes, both detected in JS, never with `@supports`:

| Axis | Modern path | iOS 15.0 path | Detect |
|---|---|---|---|
| Open / close / dismiss | `popover="auto"` + `popovertarget` set from JS: top layer, light dismiss, Esc, invoker exempt from light dismiss | `[hidden]` toggle + capture-phase `pointerdown` outside-dismiss + Esc handler | `'showPopover' in HTMLElement.prototype` (iOS 17; BCD lists the `popover` IDL property at 18.3 on iOS, so never read `el.popover`, `platform-overlays.md`) |
| Position | `anchor-name` / `position-anchor` / `position-area: bottom span-right` / `position-try-fallbacks: flip-block, flip-inline` | JS flip-block, flip-inline, clamp (Floating UI tier 3), rAF-throttled, `scroll` (capture) + `resize` + `visualViewport` listeners only while open | `CSS.supports('anchor-name: --a') && CSS.supports('position-area: bottom span-right')` (iOS 26) |

So the combinations are: Chromium/Android WebView = popover + anchor; iOS 17-25 = popover + JS position; iOS 15-16 = JS + JS; and `--floor` exercises JS + JS. **Alt. Ego verdict: ships with fallback** (Popover blocked until iOS 17.0, anchor until iOS 26; the fallback is the primary path on most iPhones).

**Key code** (abridged; the file has the rest):

```js
var HAS_POPOVER = 'showPopover' in HTMLElement.prototype;
var HAS_ANCHOR = CSS.supports('anchor-name: --a') && CSS.supports('position-area: bottom span-right');
root.classList.toggle('has-anchor', HAS_ANCHOR);          // CSS keys off this class, not @supports

if (HAS_POPOVER) {
  menu.removeAttribute('hidden');
  menu.setAttribute('popover', 'auto');
  trigger.setAttribute('popovertarget', menu.id);        // invoker counts as "inside" for light dismiss
  menu.addEventListener('toggle', function (e) {
    if (e.newState === 'open') { if (!menu.contains(document.activeElement)) afterOpen('first'); }
    else afterClose();                                    // light dismiss, Esc or ours: keeps aria-expanded true to the real state
  });
} else {
  trigger.addEventListener('click', function () { if (isOpen()) close(true); else open('first'); });
  document.addEventListener('pointerdown', function (e) {
    if (isOpen() && !menu.contains(e.target) && !trigger.contains(e.target)) close(false);
  }, true);
}

trigger.addEventListener('keydown', function (e) {        // Enter/Space go through the native click
  if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); open(e.key === 'ArrowUp' ? 'last' : 'first'); }
});

function close(returnFocus) {
  if (isOpen()) { if (HAS_POPOVER) menu.hidePopover(); else menu.hidden = true; }
  afterClose();
  if (returnFocus) trigger.focus();                       // explicit: WebKit never focused the button on click
}

menu.addEventListener('keydown', function (e) {
  var list = items(), i = list.indexOf(document.activeElement), k = e.key;
  if (k === 'ArrowDown') { e.preventDefault(); resetType(); focusItem(i + 1); }          // wraps (mod n)
  else if (k === 'ArrowUp') { e.preventDefault(); resetType(); focusItem(i < 0 ? 'last' : i - 1); }
  else if (k === 'Home' || k === 'PageUp') { e.preventDefault(); resetType(); focusItem('first'); }
  else if (k === 'End' || k === 'PageDown') { e.preventDefault(); resetType(); focusItem('last'); }
  else if (k === 'Escape') { e.preventDefault(); e.stopPropagation(); close(true); }
  else if (k === 'Tab') { e.preventDefault(); close(false); (e.shiftKey ? trigger : nextTabbable(trigger)).focus(); }
  else if (k === 'Enter') { e.preventDefault(); resetType(); if (!e.repeat) activate(list[i], 'enter'); }
  else if (k === ' ') { e.preventDefault(); resetType(); spaceItem = list[i]; }          // activates on keyup
  else if (k.length === 1 && !e.ctrlKey && !e.metaKey && !e.altKey) typeahead(k, i, list);
});

function activate(el, via) {
  if (!el || el.getAttribute('aria-disabled') === 'true') return;                       // focusable, not activatable
  if (el.getAttribute('role') === 'menuitemcheckbox') {
    el.setAttribute('aria-checked', el.getAttribute('aria-checked') !== 'true' ? 'true' : 'false');
    if (via === 'space' || via === 'pointer') return;                                    // toggle in place
  }
  close(true);
}

function typeahead(ch, i, list) {                     // "d" → next d-item; "dd" cycles; "de" = prefix
  clearTimeout(typeTimer); typeTimer = setTimeout(resetType, 500);
  typeBuf += ch.toLowerCase();
  var same = typeBuf.split('').every(function (c) { return c === typeBuf[0]; });
  var q = same ? typeBuf[0] : typeBuf, start = same ? i + 1 : Math.max(i, 0);
  for (var n = 0; n < list.length; n++) {
    var el = list[(start + n) % list.length];
    if (label(el).toLowerCase().indexOf(q) === 0) { el.focus(); return; }
  }
}

function place() {                                     // only when !HAS_ANCHOR
  var r = trigger.getBoundingClientRect(), vw = document.documentElement.clientWidth, vh = innerHeight;
  menu.style.maxHeight = (vh - 16) + 'px';
  var w = menu.offsetWidth, h = menu.offsetHeight, top = r.bottom + 6, left = r.left;
  if (top + h > vh - 8 && r.top - 6 - h >= 8) top = r.top - 6 - h;                         // flip-block
  top = Math.min(Math.max(top, 8), Math.max(8, vh - h - 8));                                // clamp
  if (left + w > vw - 8) left = r.right - w;                                                // flip-inline
  left = Math.min(Math.max(left, 8), Math.max(8, vw - w - 8));                              // shift
  menu.style.top = Math.round(top) + 'px'; menu.style.left = Math.round(left) + 'px';
}
```

```css
.menu { position: fixed; inset: auto; margin: 0; /* never `display` */ }
.menu[hidden] { display: none; }
html.has-anchor .trigger { anchor-name: --actions-trigger; }
html.has-anchor .menu {
  position-anchor: --actions-trigger;
  position-area: bottom span-right;
  position-try-fallbacks: flip-block, flip-inline;
  margin: 6px 0;
}
.item { min-height: 48px; outline: 2px solid transparent; outline-offset: -2px; }  /* forced-colors shows it */
.item:focus { background: var(--w-accent-soft); }
@media (forced-colors: active) { .item:focus { outline-color: Highlight; } }
@media (prefers-reduced-motion: no-preference) {
  .menu[data-open] { animation: menu-in 140ms cubic-bezier(.2,0,0,1); }
}
```

**The test plan** (55 steps, Chromium + WebKit, normal and reduced motion, normal and `--floor`) proves: `aria-expanded` false → ↓ on the trigger opens with Rename focused and `aria-expanded="true"` → ↑ wraps to Delete → ↓ wraps to Rename → End/Home → ↓↓ reaches the disabled Archive (focusable) and Enter leaves the menu open → "p" types ahead to Pin → Space flips `aria-checked` to `true` with the menu still open → "d" goes to Delete and a second "d" cycles to Duplicate → Escape hides the menu, focuses the trigger, `aria-expanded="false"` → ↑ on the trigger opens on Delete → Tab hides the menu and focuses "Next control" → Enter on the trigger opens on Rename → ↓ Enter runs Duplicate, closes, refocuses the trigger, and the status line says so → click opens, a click outside closes and resets `aria-expanded` → click opens, a click on Rename closes and returns focus to the trigger (the WebKit focus case).

Not proven by the harness: the touch-open container focus (Playwright clicks are mouse), Shift+Tab, PageUp/PageDown, the flip when there is no room below, scroll tracking, and anything on a real iOS 15 WKWebView (`--floor` simulates API absence only).

## Per surface

| Surface | Build it with | Settings that matter |
|---|---|---|
| **Alt. Ego production** (vanilla, Capacitor, iOS 15.0 floor) | **The recipe**, copied as-is, `--w-accent` per world. If Zag is adopted for the app's hard widgets (`ark-zag.md` recommends Zag vanilla for menus), use Zag's menu instead and don't run both. Zag pulls `@floating-ui/dom` through `@zag-js/popper` (`floating-ui.md`), so its positioning cost comes with it | Floor raises: **17.0** deletes the JS open/close/dismiss branch; **26** deletes `place()` and its listeners. Destructive items open a confirm sheet. Add the Capacitor back-button close |
| **Next.js production** (Auctus portal, PropSignal, WSO) | shadcn DropdownMenu on Radix or Base UI (`radix.md`, `base-ui.md`) | Radix: `loop` (default false; set it), `align="start"`, `sideOffset={6}`, `collisionPadding={8}`, `modal` default true (consider `modal={false}` for row menus), items `min-h-12`, `max-h-(--radix-dropdown-menu-content-available-height)`, keep every `@radix-ui/*` on one version. Base UI: `loopFocus` already true, Positioner `align="start"` `sideOffset={6}` `collisionPadding={8}`, CheckboxItem already keeps open on click, `max-h-(--available-height)` |
| **One-file internal tools / cockpits** | The recipe minus the iOS branch if the audience is desktop Chromium; keep `place()` for desktop Safari < 26. Dense rows (32-36px) are fine with a mouse | For more than ~15 verbs use a command palette instead (Raycast grammar: ↵ / ⌘↵ / ⌘K, destructive on ⌃; `raycast.md`). Show each item's shortcut in a muted hint column with `aria-keyshortcuts` (`linear.md`) |
| **Prototypes** (React + TS + Tailwind v4 + Motion) | shadcn DropdownMenu (whatever primitive the shadcn install uses) | Don't hand-roll; don't add Floating UI on top (two positioning stacks) |
| **Marketing** (Auctus static site) | Usually not a menu: mobile nav is a disclosure, a language/region picker is a select | If a real action menu appears, the recipe works from a file with no build |

## Sources

Fetched this session:
- https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/
- https://www.w3.org/WAI/ARIA/apg/patterns/menubar/
- https://www.radix-ui.com/primitives/docs/components/dropdown-menu
- https://base-ui.com/react/components/menu (two reads: offset 0 and 100000)
- https://react-aria.adobe.com/Menu
- https://ark-ui.com/docs/components/menu
- https://webawesome.com/docs/components/dropdown
- https://zagjs.com/components/vanilla/menu (HTTP 500, no content)
- https://m3.material.io/components/menus/specs (empty body, no numbers)

Existing references used (verified there, not re-fetched): `platform-overlays.md`, `floating-ui.md`, `radix.md`, `base-ui.md`, `react-aria.md`, `headless-ui.md`, `ark-zag.md`, `web-awesome.md`, `linear.md`, `raycast.md`, `material-3.md`.
