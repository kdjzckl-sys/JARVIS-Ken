# Pattern: App navigation (bottom bar, screen stack, Android back)

> Verified 2026-10-18 · APG: none. There is no APG pattern for an app shell; the contract below is assembled from ARIA (`aria-current`, MDN), Android's navigation principles, Apple's HIG tab-bar page and the Capacitor App plugin · recipe: recipes/navigation.html (harness status filled in by JARVIS)

This covers the three things every phone app has and no headless library ships: the **bottom navigation bar** (top-level destinations), the **screen stack** inside each destination (push a detail, pop back), and **Android hardware back**, all inside **one HTML document** (Alt. Ego: Capacitor 8.4.1, no router, no framework). Most navigation bugs come from having two sources of truth (the DOM and `history`) that disagree after the third back press. The rule this file builds on: **an in-memory model is the truth, history is a mirror, and every back source runs one ladder.**

## Pick the right pattern

The question that decides it: **does this change where the user is (a destination), or what this view shows (a selection)?**

| You are building | Pattern | Semantics | History entry? | Back does |
|---|---|---|---|---|
| 3–5 top-level sections, each a full screen with its own heading (Astra / Higher-Self / Brotherhood) | **Bottom navigation bar** | `<nav aria-label="Worlds">` + `<a>` + `aria-current="page"` | only as far as the back ladder needs (see "history as a mirror") | at a non-first root: go to the first section |
| Drill-down inside a section (list → detail → sub-detail) | **Screen stack (push/pop)** | each screen a region with its own `<h1 tabindex="-1">`; back button in the app bar | yes, one per push | pops one screen |
| Sibling panels of one screen | **Tabs** (`patterns/tabs.md`) | `tablist`/`tab`/`tabpanel` | no | leaves the screen |
| Temporary, self-contained task over the current screen (options, compose, confirm) | **Sheet / dialog** (`patterns/sheet.md`, `patterns/dialog.md`) | `dialog` | yes on Android, so back closes it first | closes the overlay, nothing else |
| Actions on the current view (share, filter) | **Toolbar / menu**, never a tab-bar item | buttons | no | n/a |
| 6+ sections, or a desktop/tablet layout | sidebar or navigation rail | `<nav>` | same as the bar | same |

Two rulings from the sources. Apple: "Use a tab bar to support navigation, not to provide actions... If you need to provide controls that act on elements in the current view, use a toolbar instead" (HIG tab bars). MDN: "Don't use `aria-current` as a substitute for `aria-selected` in `gridcell`, `option`, `row` or `tab`", and the reverse holds too: a destination is *current*, not *selected*. That is why `tabs.md` already ruled the world switcher is navigation, and this file is where it lands.

## The contract

**Roles and states.**

| Element | Markup | Rule | Source |
|---|---|---|---|
| Bottom bar | `<nav aria-label="Worlds">` | a landmark; one per app | `tabs.md` decision; ARIA landmark role UNVERIFIED this session (ARIA spec not fetched) |
| Bar item | `<a href="#/astra">` (or `<button>`) | a link, because it names a place and carries a deep-linkable URL; the router intercepts the click | MDN `aria-current` example uses links in a `<nav>` |
| Current item | `aria-current="page"` on exactly one item | allowed values: `page`, `step`, `location`, `date`, `time`, `true`, `false`; unknown values are treated as `true` | MDN `aria-current` |
| Not | `role="tab"`, `aria-selected`, arrow keys, roving tabindex | a tab announces "tab 1 of 3" for what is really a place | MDN, `tabs.md` |
| Screen | `<section>` with `hidden` when not on top | hidden screens leave the a11y tree and tab order on every engine | `tabs.md` (same rule as panels) |
| Screen heading | `<h1 tabindex="-1">` | the focus target on arrival; `-1` so it is focusable by script but not a Tab stop | — |
| Back button | `<button>` in the app bar, visible only when the stack has ≥ 2 screens; accessible name "Back to <previous title>" (visible text "Back" stays inside the name, WCAG 2.5.3) | pops one screen; never switches sections, never exits | Android: "the Up button never exits the app" |
| Overlay trigger | `aria-expanded` + `aria-controls` | standard disclosure state | `patterns/menu.md`, `patterns/dialog.md` |

**Keyboard and pointer.** Tab walks the bar items in order (no arrows). Enter on a link activates it. Escape closes the topmost overlay only and `preventDefault()`s (CONTRACT wave-1 lesson); **on the web, Escape is not back.** The one exception is a desktop keyboard-first tool: Raycast pops on Esc and enforces it ("When a user presses ESC, we automatically pop to the previous component", `raycast.md`). Browser back (button, Alt+Left, swipe) runs the same ladder as Android back, because history mirrors the model.

**The back ladder (Android hardware back, browser back, the recipe's simulated button).** One function, four rungs, in this order:

1. **Close the topmost overlay** (sheet, dialog, menu, open picker). Nothing else happens on that press. Ionic encodes the same priority as numbers: overlays register at `OVERLAY_BACK_BUTTON_PRIORITY = 100`, menus at `99`, the highest priority wins (`ionic.md`).
2. **Pop the current section's stack** if it is deeper than its root. Focus returns to the element that pushed the screen.
3. **At a non-first section's root, go to the first section** (Astra), showing whatever Astra's stack holds. Android: "Every app you build has a fixed start destination... This destination is also the last screen the user sees when they return to the launcher after pressing the Back button" (Android navigation principles).
4. **At the first section's root, leave the app.** Android: "The Back button, however, is shown and does exit the app." In Capacitor that is `App.minimizeApp()` (Android only) or `App.exitApp()` ("Force exit the app"). Prefer minimize: it keeps the process warm, matching what the launcher does for native apps (the warm-start benefit is reasoning, UNVERIFIED).

Rung 3 means section switches are **not** a ping-pong history: Astra → Higher-Self → Brotherhood → back lands on Astra, not Higher-Self. That is the Android rule (fixed start destination); it also keeps a user from paging back through every tab they ever tapped.

**Focus on every screen change.**

| Change | Focus goes to | Why |
|---|---|---|
| Section switch | the new screen's `<h1>` | announces the new place; the next Tab starts at the top of the new screen, not in the bar |
| Push | the pushed screen's `<h1>` | same |
| Pop (back button or ladder rung 2) | **the link that pushed the popped screen**, if it is still in the revealed screen; else that screen's `<h1>` | the user resumes where they left the list; a screen-reader user does not re-walk the list from the top |
| Re-tap the current section | its root's `<h1>` | the stack was cleared |
| Overlay closed by back or Escape | the overlay's trigger, explicitly | WebKit does not focus a button on click (CONTRACT engine fact), so "restore focus" cannot rely on the browser |

Announce via the heading focus plus `document.title`, **not** a live region: focusing a heading already makes VoiceOver/TalkBack read it, and a live region on top double-announces. `document.title` matters for browsers and desktop AT; inside a native WebView there is no visible title, so the heading is what speaks (on-device phrasing UNVERIFIED).

**Where the sources are silent and phones need more.** No source fetched defines what happens to section switches in history, how scroll is restored, or which element gets focus after a pop; the tables above are this file's choices, each with its reason. Apple's HIG says only that tab bars let people switch sections "while preserving the current navigation state within each section", which is the per-section-stack rule.

## Numbers canon

| Quantity | Value found | Source | We use | Reason |
|---|---|---|---|---|
| Bar row, labels only | iOS 48px, MD 56px | `konsta-ui.md` (ToolbarClasses `inner`) | — | Alt. Ego shows icon + label |
| Bar row, icons + labels | iOS **64px**, MD **80px** | `konsta-ui.md` | **64px** | the floating iOS geometry suits a dark, cinematic shell; 80px flush is the Material alternative |
| M3 navigation bar container | **80px**, active indicator **64×32**, `corner-full`, icon **24px**, label `label-medium`, elevation `level2` | material-web `_md-comp-navigation-bar.scss` (v0_192) | indicator idea, shrunk to 48×26 | a 64px row has no room for a 32px pill plus a label; 48px wide keeps the pill a 48px target visual |
| Bar position | iOS floats: bottom = safe-area + **16px**, sides 16px; MD flush, `padding-bottom` = safe-area | `konsta-ui.md` | float, `bottom: calc(var(--sa-b) + 16px)` | Konsta iOS 26 look; still clears the Android gesture bar when the inset reads 0 |
| Content bottom padding | safe-bottom + 16 + 64 + 16 | `konsta-ui.md` (same sum as the bar bg) | same | the last row must clear the floating bar |
| Bar item target | ≥ 48×48 | CONTRACT; `docs/mobile-shipping-rules.md` R7 ("48 satisfies both and removes a decision") | each item ~110×56 at 390px | 3 items in 358px |
| Number of sections | Apple: "it's generally easier to navigate among fewer tabs"; avoid overflow ("More") tabs | HIG tab bars | 3 (fixed by the product) | 5 is the practical ceiling at 390px before labels truncate (arithmetic, not a source) |
| App bar row | iOS navbar 44px, MD 64px | `konsta-ui.md` (NavbarClasses) | **56px** + top safe-area | holds 48px buttons with 4px air |
| Top inset floor | iOS navbar `pt-[max(16px, safe-top)]` | `konsta-ui.md` | `var(--sa-t)` with a seam | the seam (`--safe-area-inset-*` ahead of `env()`) lets a native shim repair Android WebView < 140 (`ionic.md`, mobile-shipping R6) |
| Push transition | KB View Transition default 380ms `cubic-bezier(0.32,0.72,0,1)` | `platform-motion.md` | **260ms** push, **220ms** pop, **140/200ms** switch, M3 standard `cubic-bezier(0.2,0,0,1)` | a running VT is an input block (keep < 400ms, `platform-motion.md`); harness settles at ~400ms and CONTRACT caps at 300ms |
| Push offset | — | — | new in from +28% x, old out to −12% x | a parallax hint of depth without a full-width slide; reduced motion: none |
| Back-priority numbers | overlay 100, menu 99 | `ionic.md` | ladder order instead of numbers | three rungs do not need a registry; adopt Ionic's registry shape if a fourth layer type appears |
| Edge-swipe keep-out | 20px left edge | `tabs.md` | no custom swipe gestures in the left 20px | iOS back-swipe territory |
| `focus({preventScroll})` | Chrome 64, Firefox 68, Safari 15, **iOS Safari 15.5** | BCD `api/HTMLElement.json` | call it, then re-assert `scrollTop` | iOS 15.0–15.4 ignores the option and would scroll the heading into view, undoing scroll restoration |
| `CloseWatcher` | Chrome 126, Android WebView 126, Firefox 149, Safari **preview** | BCD `api/CloseWatcher.json` | not used | blocked on iOS; and on Capacitor Android the native back key is intercepted by the App plugin first, so whether CloseWatcher ever sees it is UNVERIFIED |
| `history.pushState` | Baseline since July 2015; throws `SecurityError` if "called too frequently" | MDN pushState | one entry per user action | never push in a loop on scroll or per keystroke |

## How the best libraries do it

| Source | Section bar | Per-section stacks | Back | Gets right | Notes |
|---|---|---|---|---|---|
| **Ionic** (`ionic.md`, `konsta-ui.md`) | `ion-tabs` / `ion-tab-bar` | yes: "tabs that keep history" (`konsta-ui.md`) | document `backbutton` → `ionBackButton` with `register(priority, handler)`; overlays 100, menus 99 | the priority registry; iOS swipe-back; the safe-area seam | `ion-app` + `ion-router-outlet` + router = 98 KB / 35 KB gz; v9 unbound `ion-nav` from the router. Verdict in `ionic.md`: **don't take the router**, rebuild the back registry on `@capacitor/app` (~20 lines). Ionic's own tab/stack docs 403'd this session |
| **Konsta UI** (`konsta-ui.md`) | `Tabbar` / `TabbarLink`; exact bar numbers | **none**: "Swipe-back, transition stacks, and scroll restoration are on you" | none | the geometry (48/64 iOS, 56/80 MD, 16px float) | "If you find yourself building those, you picked the wrong tool; move to Ionic" |
| **Raycast** (`raycast.md`) | n/a (desktop) | one stack, host-owned: `push(component, onPop)` / `pop()` | Esc pops, host-handled | **navigation is enforced by the platform**: "Extensions that just replace the view's content when it's expected to push a new screen will be rejected" | the strongest argument for a single router module that every screen must go through |
| **Material 3** (material-web tokens) | navigation bar, 80px, 64×32 pill indicator | not specified in tokens | — | the indicator behind the icon, `on-secondary-container` icon on the pill | Material's prose spec page was client-rendered and not fetched |
| **Apple HIG** (tab bars) | tab bar | "preserving the current navigation state within each section" | no hardware back; on-screen back + edge swipe | "Make sure the tab bar is visible when people navigate to different sections... The exception is when a modal view covers the tab bar"; "Don't disable or hide tab bar buttons" | says nothing about re-tapping the selected tab (the pop-to-root convention is UNVERIFIED from this source) |
| **Android** (navigation principles) | — | back stack per task, start destination at the bottom | Back at the start destination exits; Up never exits | **synthetic back stack**: "When deep linking to a destination... any existing back stack... is replaced with the deep-linked back stack" | the recipe rebuilds `[world, detail]` from a deep-link hash on boot |
| **Capacitor App plugin** (docs v8) | — | — | `backButton` listener: "Listening for this event will disable the default back button behaviour"; event `canGoBack` ("whether the browser can go back in history"); `exitApp()`; `minimizeApp()` Android only; `disableBackButtonHandler` config (Android, since 7.1.0, default false); `toggleBackButtonHandler()` at runtime | the docs' own advice is "call `window.history.back()` manually"; we do better by asking the model | what the plugin's default does without a listener (history back if `canGoBack`, else exit) is UNVERIFIED |
| Radix / Base UI / React Aria / Zag | — | — | — | headless libraries stop at the link: none ships a screen stack or a back ladder (their NavigationMenu-style components are desktop disclosure menus, UNVERIFIED this session) | the app shell is always yours |

**Where they disagree, and our side.**
1. **What back does at a non-first section root.** Android: go to the start destination, then exit. iOS: there is no hardware back, so the question never arises. Browser default: the previous history entry, which would ping-pong through every section tapped. **We take Android's rule for every back source**, because the browser's version is the one users of an app never asked for.
2. **History ownership.** Ionic's router owns history and derives the view. Raycast owns an in-memory stack and has no URL. Capacitor's advice ("call `history.back()`") makes history the truth. **We keep an in-memory model as the truth and mirror it into history**, so the model never has to be reconstructed from entries the WebView may have dropped, and browser back still works the same as hardware back.
3. **Overlays in history.** Most web overlay libraries do not push a history entry; Android users expect back to close a sheet. **We count an open overlay as one back step and give it an entry**, so browser back closes it too.
4. **Hide the bar on push?** Some apps hide the bottom bar on detail screens. Apple says keep it visible except under a modal. **We keep it visible**; the section's stack is still there when you tap another section and come back.

## Phone specifics

- **Android hardware back.** Register `App.addListener('backButton', ...)` and run the ladder. Registering the listener is what turns off the plugin's default (Capacitor docs). At rung 4 call `App.minimizeApp()` (Android only), falling back to `App.exitApp()`. `ev.canGoBack` is not needed: the model knows the depth. Accessing the plugin without a bundler as `window.Capacitor.Plugins.App` is UNVERIFIED (the docs page does not mention it); verify by grepping Alt. Ego's `www/` for how other plugins are reached before shipping.
- **Predictive back (Android 13+ back-preview animation).** Whether Capacitor 8's backButton path participates is UNVERIFIED; the recipe does not depend on it.
- **iOS has no back key.** The on-screen back button is the only back on iOS; it pops. An edge-swipe-back gesture is a separate build (keep custom swipes out of the left 20px meanwhile). Whether Capacitor exposes WKWebView's back-forward swipe and what it would do to a same-document fragment history is UNVERIFIED; do not turn it on blind.
- **Deep links** (`appUrlOpen`, which "handles both custom URL scheme links as well as URLs your app handles", Capacitor docs): parse the target into `{ world, stack }`, synthesize the back stack (Android principle), render, reconcile. Validate the route against a fixed table (the recipe's regex); a deep link is untrusted input (`docs/mobile-shipping-rules.md` Ultron checklist item 2).
- **Safe areas.** `viewport-fit=cover` or every inset reads 0 on iOS (`konsta-ui.md`). Android WebView < 140 reads 0px even when defined (R6), so the bar floats `16px` above `var(--sa-b)` and the seam variable `--safe-area-inset-bottom` can be set by a native shim. Desktop cannot falsify this; check on a device (`webview-ui` skill).
- **Keyboard.** A fixed bottom bar rides up on top of the Android soft keyboard when the WebView resizes. Hiding the bar while the keyboard is open (via `@capacitor/keyboard` show/hide events, `ionic.md`) is the usual fix; recommended, not tested here.
- **Scroll.** Each screen is its own scroll container; its `scrollTop` is saved when you leave and restored when you return, explicitly, because a `hidden` (display:none) scroller is not guaranteed to keep its offset (behavior varies; reasoning, UNVERIFIED per engine). `history.scrollRestoration = 'manual'` stops the browser from fighting the restore. Cost of per-screen scrollers: iOS's status-bar tap scrolls only the main scroll view; Ionic re-implements it from a Capacitor `statusTap` event (`ionic.md` lists `startStatusTap`; the event name is UNVERIFIED).
- **VoiceOver / TalkBack.** Swipe order: app bar, the visible screen, then the bar (hidden screens are out of the tree). Double-tap on a bar item fires `click`. The current item reads as current via `aria-current="page"` (exact phrasing UNVERIFIED on device).
- **iOS 15.0 floor.** Everything in the recipe ships as-is except View Transitions (iOS 18, `platform-motion.md`): no API means a plain swap. `:focus-visible` is iOS 15.4, so rings live on `:focus` and are removed only where `:focus-visible` is understood. `preventScroll` is iOS 15.5, so `scrollTop` is re-asserted after focus.

## Failure modes

| Bug everyone ships | Symptom | Fix |
|---|---|---|
| Two sources of truth | after a few back presses the DOM shows a screen history disagrees with; back "does nothing" once | the model is the truth; history is reconciled to `depth()` after every change |
| Every section switch pushes history | back walks Brotherhood → Higher-Self → Astra → Brotherhood… | depth counts one step for "not on the first section", however many switches happened |
| Back closes the app while a sheet is open | user loses the screen to dismiss a menu | rung 1: overlays first, and that press does nothing else |
| Outside-press handler closes the overlay before back runs | the overlay closes *and* the stack pops on one press | the simulated hardware button is excluded from outside-press; a real key never hits pointerdown |
| Focus left on `<body>` after a screen change | screen reader silent; next Tab lands in the bar or at the top of the document | focus the new `<h1 tabindex="-1">`; after a pop, the pushing link |
| Live region plus heading focus | every navigation read twice | heading focus + `document.title` only |
| Scroll lost on return | the list is back at the top after viewing a detail | save `scrollTop` per screen key on leave, restore on show, re-assert after focus (iOS < 15.5 ignores `preventScroll`) |
| One global stack | switching sections destroys the drill-down you were in | `stacks[world]`, one per section (HIG: preserve navigation state within each section) |
| `role="tab"` on the bar | "tab 2 of 3", arrow-key expectations, `aria-selected` for a place | `<nav>` + links + `aria-current="page"` |
| Route update outside the View Transition callback, or a non-idempotent render | wrong "new" snapshot; a skipped transition leaves a stale screen | mutate the model synchronously, render only inside the callback, and make render read the model at call time (a skipped VT still runs its callback) |
| View Transition promise noise | unhandled rejection on a fast double back; on a device it is silent and can swallow state (`docs/mobile-shipping-rules.md` R10) | consume `ready`, `updateCallbackDone` and `finished` |
| Direction class removed by a skipped transition | the second, interrupting transition loses its push/pop animation | a token: only the latest transition removes the class |
| `history.go()` assumed synchronous | pushes land on the wrong entry while a traversal is in flight | a `pending` flag; `reconcile()` waits for the `popstate` and re-runs, with a 1s timeout so a lost event never wedges it |
| `popstate` assumed reliable | MDN: browsers "may not fire the `popstate` event at all unless the page has been interacted with" | the model never waits on history; history sync is best-effort, the app works with it off |
| `pushState` from a hostile context | `SecurityError` in a sandbox or opaque document | try/catch; `hist.on = false`, the model still navigates |
| Bar hidden under the home indicator on Android WebView < 140 | inset reads 0px | float 16px above `var(--sa-b)`, with the seam variable |
| Bar items under 48px | mis-taps between neighbours | `min-height: 48px` per item, measured on the box, not the icon (R7) |

## The recipe

`recipes/navigation.html` (source of truth): a three-world shell. Each world root is a list with one push row (Natal chart / Morning ritual / Weekly proof) and filler rows so it scrolls. A global app bar holds the back button, the simulated hardware back (`data-test="hw-back"`) and an options sheet trigger (the overlay stub). The bottom bar re-tints `--w-accent` per world (`#9D7FFF` / `#6FE2FF` / `#E8B84B`) through `body[data-world]`; the active item's icon sits on an accent pill with dark `#0B0B12` glyph.

**Feature ladder.**

| Condition | Path |
|---|---|
| `typeof document.startViewTransition === 'function'` and motion allowed (Chrome 111, iOS 18) | model mutates synchronously; `render()` runs inside a View Transition named `screen` on `#screens`; direction via `html.vt-push / vt-pop / vt-switch` (types would need iOS 18.2); root snapshot animation `none`, so the bars do not animate |
| API absent (iOS 15–17, the `--floor` run) or reduced motion | the same `render()` runs synchronously |
| `window.Capacitor` native with `Plugins.App` | the real `backButton` listener drives the ladder; rung 4 calls `minimizeApp()` / `exitApp()` |
| No Capacitor (browser, harness) | the `hw-back` button drives the ladder; rung 4 writes "a native app would exit or minimize here" to a `role="status"` line |
| `pushState` throws | history mirror off; navigation unaffected |
| `forced-colors: active` | current item `Highlight`, pill `Highlight`/`HighlightText` |

**Test plan** (embedded `#recipe-test`, 52 steps). Initial: Astra has `aria-current="page"`, its screen is visible, others hidden, back hidden. Click Higher-Self: it becomes current, `data-world="higher"`, the screen swaps, focus is on its `<h1>`. Push "Morning ritual": detail visible, focus on its heading, back visible. hw-back: detail hidden, **focus returns to the push link** (the stated choice). hw-back again at the Higher-Self root: Astra current, `data-world="astra"`, focus on Astra's heading. Push Astra's detail, open the sheet (visible, focus inside, `aria-expanded="true"`), hw-back: **the sheet closes and the detail screen is still visible**, focus back on the trigger. Escape also closes the sheet without navigating. Switch to Brotherhood and back: Astra's detail is still on top (per-world stack), focus on its heading. On-screen back pops with focus on the push link. Push, re-tap Astra: pops to root. hw-back at the first root: status says "exit", screen unchanged.

**Key code.**

```js
var model = { world: 'astra', stacks: { astra: ['astra'], higher: ['higher'], brother: ['brother'] } };
var layers = [];                 // open overlays, topmost last: { close(restoreFocus) }
var triggers = {}, scrollPos = {}, focusNext = null;

function render() {              // idempotent: reads the model at call time
  var key = top();
  Object.keys(screens).forEach(function (k) { screens[k].hidden = k !== key; });
  document.body.dataset.world = model.world;                       // re-tints --w-accent
  navLinks.forEach(function (a) {
    if (a.dataset.world === model.world) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
  });
  backBtn.hidden = stack().length < 2;
  document.title = titleOf(key) + ' · Alt. Ego';
  var y = scrollPos[key] || 0, sc = screens[key];
  sc.scrollTop = y;
  if (focusNext) { var el = focusNext; focusNext = null; el.focus({ preventScroll: true }); if (sc.scrollTop !== y) sc.scrollTop = y; }
}
function swap(kind) {            // platform-motion.md recipe 2, plus a direction class guarded by a token
  if (typeof document.startViewTransition !== 'function' || reduce.matches) { render(); return; }
  var token = ++vtToken; root.classList.add('vt-' + kind);
  var vt; try { vt = document.startViewTransition(render); } catch (e) { render(); return; }
  quiet(vt.ready); quiet(vt.updateCallbackDone);
  vt.finished.then(done, done);
  function done() { if (token === vtToken) root.classList.remove('vt-' + kind); }
}
function commit(kind) { closeAllLayers(false); swap(kind); reconcile(); }

function push(key, trigger) { saveScroll(); stack().push(key); triggers[key] = trigger; scrollPos[key] = 0; focusNext = headingOf(key); commit('push'); }
function pop() {
  var s = stack(); if (s.length < 2) return false;
  var t = triggers[s.pop()];
  focusNext = (t && screens[top()].contains(t)) ? t : headingOf(top());
  commit('pop'); return true;
}
function back() {                // THE ladder: hardware back, browser back, the simulated button
  if (layers.length) { layers[layers.length - 1].close(true); return 'overlay'; }
  if (pop()) return 'pop';
  if (model.world !== FIRST) { goWorld(FIRST); return 'first'; }
  return 'exit';
}

/* History mirror: entries above the base == steps the ladder can take. */
function depth() {
  var d = layers.length + stack().length - 1;
  if (model.world !== FIRST) d += stack(FIRST).length;   // one step to the first world, then its stack
  return d;
}
function reconcile() {
  if (!hist.on || hist.pending) return;                    // a traversal is in flight: popstate re-runs this
  var d = depth();
  if (d > hist.H) while (hist.H < d) history.pushState({ nav: ++hist.H }, '', '#/' + top());
  else if (d < hist.H) { hist.pending = true; var n = d - hist.H; hist.H = d; history.go(n); }
  else history.replaceState({ nav: hist.H }, '', '#/' + top());
}
window.addEventListener('popstate', function (e) {
  var i = (e.state && e.state.nav) || 0;
  if (hist.pending) { hist.pending = false; hist.H = i; reconcile(); return; }
  if (i < hist.H) { var n = hist.H - i; hist.H = i; hist.on = false; while (n-- > 0 && back() !== 'exit'); hist.on = true; }
  else hist.H = i;                                         // forward: reconcile undoes it
  reconcile();
});

if (native) CapApp.addListener('backButton', function () {   // disables the WebView's default back
  if (back() !== 'exit') return;
  if (typeof CapApp.minimizeApp === 'function') CapApp.minimizeApp(); else CapApp.exitApp();   // keep `this` bound
});
```

(The file adds the try/catch around history calls, the 1s pending timeout, the re-tap-to-root branch in `goWorld`, the outside-press exclusion for the simulated key, and the deep-link boot that synthesizes `[world, detail]` from the hash.)

Why fragment URLs: the spec lets a document rewrite only its fragment from `file:` and opaque contexts, and Capacitor serves one document, so `#/astra/chart` is enough for deep links, AT and reload. `pushState` "never causes a hashchange event" (MDN), so there is no second event path to dedupe.

## Per surface

- **Alt. Ego (vanilla, Capacitor 8.4.1, iOS 15.0 floor).** The recipe as-is, ~300 lines of JS with no dependency: replace the demo screens with the real world screens, keep `render()` / `back()` / `reconcile()` as the only code that touches screens or history (Raycast's lesson: one router everyone goes through). Wire `backButton` and `appUrlOpen`; register sheets and dialogs from `patterns/sheet.md` / `patterns/dialog.md` as layers so they get rung 1. If `ion-modal` is ever vendored for sheets (`ionic.md` take-list), its back priority 100 is a second registry: route Ionic's `ionBackButton` into the same ladder or drop the recipe's rung 1 for it, never both. Do not adopt `ion-router-outlet` (35 KB gz, platform push/fade look, `ionic.md`).
- **Next.js production (App Router, shadcn).** The router owns history; do not mirror it. Bottom bar: `<nav>` + `<Link>` with `aria-current={pathname.startsWith(href) ? 'page' : undefined}` from `usePathname()`. Per-section stacks: store the last visited path per section and link the bar item to it (re-tap: link to the section root). Focus: move focus to the page `<h1 tabindex={-1}>` in a client effect on pathname change (whether Next's built-in route announcer already covers announcement is UNVERIFIED this session; check before adding a second one). No hardware back on the web.
- **Prototypes (React + Motion).** Same model in a `useReducer`; Motion `AnimatePresence` for push/pop direction or the native View Transition (`motion.md`); never both on the same morph.
- **One-file tools / cockpits.** Desktop and keyboard-first: one stack, Raycast style, where **Esc pops** after closing any overlay, and the on-screen back button shows only when the stack is deeper than one (`raycast.md` recipe). No bottom bar; use a sidebar or ⌘K.

## Sources

- https://capacitorjs.com/docs/apis/app
- https://developer.mozilla.org/en-US/docs/Web/API/History/pushState
- https://developer.mozilla.org/en-US/docs/Web/API/Window/popstate_event
- https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-current
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/CloseWatcher.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/HTMLElement.json (focus `preventScroll`)
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/v0_192/_md-comp-navigation-bar.scss
- https://developer.android.com/guide/navigation/principles
- https://developer.apple.com/tutorials/data/design/human-interface-guidelines/tab-bars.json (HIG: Tab bars)
- Attempted, no content: https://ionicframework.com/docs/angular/navigation (HTTP 403), https://raw.githubusercontent.com/ionic-team/ionic-docs/main/docs/angular/navigation.md (HTTP 404)
- Existing references cited by file name: `ionic.md`, `konsta-ui.md`, `raycast.md`, `material-3.md`, `platform-motion.md`, `motion.md`, `patterns/tabs.md`, `docs/mobile-shipping-rules.md`, CONTRACT.md
