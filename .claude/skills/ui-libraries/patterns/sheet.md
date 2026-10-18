# Pattern: Sheet (bottom sheet / side drawer)

> Verified 2026-10-18 · APG: https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/ · recipe: recipes/sheet.html (harness status filled in by JARVIS)

A modal sheet is a modal dialog with a different entrance: it rises from an edge, can rest at more than one height (detents / snap points), and can be dragged away. Everything in the APG dialog contract still applies. The sheet adds a gesture, a resting-height state, and phone geometry (safe areas, keyboard, hardware back).

## Pick the right pattern

| You need | Use | Not |
|---|---|---|
| A task that blocks the page, thumb-reachable, phone-first (filters, share, pickers, a short form) | **Modal bottom sheet** (this file) | centered dialog: hard to reach one-handed on a 6.7" phone |
| A blocking decision or a destructive confirm | **Alert dialog** (centered) | a sheet: a swipe-to-dismiss on "Delete account?" makes the dismiss path ambiguous |
| Navigation or settings that slide in from the side on tablet/desktop | **Side drawer** (same contract, `swipeDirection` left/right, no snap points) | a bottom sheet stretched to 1200px wide (M3 caps it at 640dp, `material-components-android` BottomSheet.md) |
| Content that coexists with the page (map + results list) | **Standard (non-modal) sheet**: no scrim, no inert, no focus trap; M3 "standard" variant is not hideable by default | `aria-modal="true"` on something the user can still tap around (APG: never claim modal unless it is) |
| A small anchored choice (3 to 8 actions next to a button) | **Menu / popover** (`platform-overlays.md`) | a sheet: far from the trigger on desktop |
| Transient confirmation ("Saved") | **Toast** (`emil-kowalski-libs.md`, Sonner) | a sheet |
| A full screen flow with its own back stack | **A page / route push** | a full-height sheet with nested navigation inside |

Rule of thumb: one level of sheet. A sheet that opens a sheet is a navigation stack wearing a costume; Base UI and Vaul both support nesting (`--nested-drawers`, `NESTED_DISPLACEMENT = 16`), but every nested layer multiplies the dismiss-path bugs below.

## The contract

From the fetched APG Dialog (Modal) pattern; a sheet adds nothing to the roles, it adds keyboard parity for the gesture.

**Roles, states, properties**

| Item | Rule |
|---|---|
| Container | `role="dialog"` (native `<dialog>` + `showModal()` gives it implicitly) |
| Modality | `aria-modal="true"` only when code blocks interaction outside AND visuals obscure it (APG). `showModal()` sets it implicitly. A non-modal sheet must not carry it. |
| Name | `aria-labelledby` the visible title (or `aria-label`) |
| Description | `aria-describedby` optional; omit when the body is structured (lists, chips) |
| Containment | every control that operates the sheet is a descendant of the container, including the drag handle |
| Legacy inert | where `aria-modal`/`inert` are missing, `aria-hidden="true"` on each element of the inert layer, and never put the dialog inside an `aria-hidden` element (APG). Hence: the sheet is a direct child of `<body>`. |
| Handle (sheet-specific) | a real `<button>`, ≥ 48×48, whose accessible name states the current snap and the action ("Sheet at half height. Expand to full"). M3's `BottomSheetDragHandleView` does the same job for TalkBack/Switch Access: activation cycles expanded/collapsed. Ionic `handleBehavior: 'cycle'` (v9 default, `ionic.md`). React Aria's handle is a plain `div` (not focusable); Vaul's `Drawer.Handle` is not documented as keyboard-operable either. We side with M3 and Ionic. |

**Keyboard**

| Key | Behavior |
|---|---|
| Tab | next tabbable inside; from the last, wraps to the first (APG) |
| Shift+Tab | previous; from the first, wraps to the last (APG) |
| Escape | closes (APG). Runs the same exit motion as a swipe-down. |
| Enter / Space on the handle | toggles half ↔ full (sheet-specific; the keyboard equivalent of the drag) |

**Focus**

- On open, move focus inside. APG: usually the first focusable; for structured or long content, a static element at the top with `tabindex="-1"` (the title) so the start does not scroll out of view. The recipe focuses the handle: it is first in order and its name announces the snap, so a screen-reader user learns the state and the control in one stop. For a sheet whose body is long prose, focus the title instead.
- On close, return focus to the opener unless it no longer exists (APG). Do it by hand: WebKit does not focus a `<button>` on click, so native `<dialog>` restores to `<body>` there (CONTRACT engine fact).
- APG asks for a visible close button in the tab sequence. On a sheet this is not optional: swipe-down is invisible to VoiceOver/TalkBack users. Base UI's docs say the same ("so touch screen readers users can escape", `base-ui.md`), and its action-sheet example adds a visually hidden close button.

**Where APG is silent and phones need more**

- **Focus below the fold of a partial snap.** At half height the lower half of the sheet is off-screen. If Tab or a VoiceOver swipe lands there, expand to full. M3 ships this as `autoExpandOnRequestChildRectangleOffscreen = true` (BottomSheet.md). The recipe does it on `focusin`.
- **Android hardware back** closes the top sheet (M3: modal sheets get predictive back automatically). In Capacitor, `App.addListener('backButton', …)`.
- **Screen-reader swipe order** follows DOM order: handle → title → close → body → footer. Keep the footer last in DOM even though it is pinned visually.
- **Touch dismissal** must have a non-gesture twin (close button, scrim tap) because a VoiceOver user cannot perform the drag.

## Numbers canon

| Thing | Values seen (source file) | We choose | Why |
|---|---|---|---|
| Release: velocity threshold | Vaul `VELOCITY_THRESHOLD = 0.4` px/ms, gesture-average (`emil-kowalski-libs.md`); M3 `significantVelocityThreshold` 500 px/s = 0.5 px/ms (BottomSheet.md); Sonner 0.11 (toasts) | **0.4 px/ms** | two independent sources agree within 25%; Vaul's is average over the gesture, not instantaneous, which is stable without a velocity tracker |
| Release: distance threshold | Vaul `closeThreshold = 0.25` of visible height | **25% of the visible height** at the lowest snap | sourced |
| Snap flick step | Vaul `use-snap-points.ts`: velocity > 0.4 AND drag < 40% of viewport → one snap step; velocity > 2 → skip straight to close/last; else closest snap | one step if v > 0.4 and drag < 40% of panel height; else close past 25%, else nearest | only two snaps, so "skip" and "step" coincide except from full; a hard flick from full lands at half, not closed (deliberate: one gesture never discards a full sheet) |
| Rubber band past the top | Vaul `dampenValue(v) = 8 * (ln(v + 1) − 2)`, clamped `min(−d, 0)`: ~0px for the first 6px, ~21px at 100px pull | **same** | logarithmic resistance reads as iOS |
| Scroll-then-drag lock | Vaul `SCROLL_LOCK_TIMEOUT = 100` ms | **100 ms** | prevents a scroll's tail turning into a dismiss |
| Snap points | Vaul: numbers = fraction, strings = px; Base UI: 0–1 = fraction of viewport, > 1 = px, strings px/rem; React Aria: visible amount, opens at the first; Ionic `breakpoints` fractions e.g. `[0, .25, .5, .9]`; M3 `halfExpandedRatio` 0.5 | **half (50% of panel) and full** | M3's default ratio; two snaps keep the release rule explainable |
| Full-height top gap | Vaul `WINDOW_TOP_OFFSET = 26`; Vaul recipe `100dvh − 40px` (`emil-kowalski-libs.md`) | **max(40px, safe-area-top + 12px)** | the status bar / Dynamic Island is never under the sheet; a visible strip of page says "this is a layer" |
| Duration + curve | Vaul 500 ms `cubic-bezier(.32,.72,0,1)` (the Ionic/iOS curve); KB motion canon: sheets 400–500 ms (`platform-motion.md`) | **300 ms, same curve** | KB cap (harness settles ≤ 400 ms); a drag release starts mid-motion so 300 reads as native. Raise to 500 ms in Alt. Ego if the harness allows. |
| Reduced motion | Vaul recipe: opacity fade 150 ms; Web Awesome: no handling, patch `--show-duration: 1ms` (`web-awesome.md`) | **transition: none** (instant snap, no curve); the drag itself still tracks the finger | direct manipulation is not decorative motion; the snap afterward is |
| Handle | M3 drag handle min 48dp × 48dp; Vaul/Base UI visual pill ~40 × 5 px, radius 3 (`base-ui.md`, `emil-kowalski-libs.md`) | **full-width × 48px button, 40 × 5 pill** | 48 target, sourced pill |
| Corner radius | Vaul recipe 16px; Base UI recipe 20px; Konsta `rounded-t-4xl` 32px (`konsta-ui.md`); M3 `shapeAppearanceCornerExtraLarge` = 28dp (`material-3.md` shape tokens) | **20px** top only | between iOS-ish 16 and M3 28; one-sided (`*Top` variant in M3) |
| Max width | M3 640dp | **640px**, centered | sourced |
| Scrim | Vaul recipe `rgb(0 0 0 / .4)`; Base UI recipe `.55` | **.55** | dark cinematic UI needs more separation on near-black |
| Elevation | M3 modal sheet 1dp, tonal | tonal surface `#16161F` on `#0B0B12` + one soft shadow | M3 says elevation is tonal; the shadow helps at the drag edge |
| Overscroll filler | Vaul `::after` `top:100%; height:200%; background:inherit` | **same** | rubber band never shows a gap |
| Tap slop | not in sources | **4 px** (mine) | separates a tap on the handle from a drag |
| z-index | top layer (native); Mantine modal 200 (`mantine.md`) | top layer; fallback `z-index: 1000` | the fallback has no top layer |

## How the best libraries do it

| Library | Primitive | Gets right | Gaps / where it disagrees | Source |
|---|---|---|---|---|
| **Vaul 1.1.2** (MIT, **unmaintained**) | `Drawer.*` on Radix Dialog | the release math above; scroll-then-drag guard; ignores drags in the first 500 ms and while text is selected; writes `transform` directly (a CSS var caused style recalc lag past ~20 children); background scale `(innerWidth − 26)/innerWidth` | frozen on React-19-RC peers; injects runtime CSS (CSP); handle keyboard story undocumented | `emil-kowalski-libs.md`, `use-snap-points.ts` |
| **shadcn Drawer** | wraps Vaul | the Next.js default people reach for | inherits Vaul's maintenance risk | `emil-kowalski-libs.md` |
| **Base UI Drawer** | `Drawer.*`, `swipeDirection`, `snapPoints`, `snapToSequentialPoints` (off by default = velocity may skip points), `SwipeArea` edge-open, `VirtualKeyboardProvider` → `--drawer-keyboard-inset`, `data-expanded` at full, `--drawer-snap-point-offset`, `--drawer-swipe-strength` (0.1–1, scales the release duration), `data-base-ui-swipe-ignore="x"` for carousels | the most complete React sheet in 2026; keyboard inset is a first-class API; recommends transitions over keyframes (interruptible) | thresholds not published; docs show close buttons for touch screen readers but don't state handle keyboard behavior | `base-ui.md`, base-ui.com drawer page |
| **React Aria Sheet** (1.22.0) | `Sheet` + `SheetContent` (role dialog/alertdialog), `snapPoints` (visible amount, opens at the first), `preventDismissal`, `stackAnimation` | "Only scroll the inner content once the sheet is fully expanded": at a partial snap, a swipe on the content moves the sheet. We adopt this. | handle is a non-focusable `div`; no reduced-motion handling stated; keyboard beyond Esc not documented | `react-aria.md`, react-aria.adobe.com/Sheet |
| **Ionic `ion-modal` sheet** | `breakpoints`, `initialBreakpoint`, `backdropBreakpoint` (page stays interactive below it), `handleBehavior: 'cycle'`, `expandToScroll`, `canDismiss` guard, back-button priority 100 | detents + velocity + focus trap + Android back in one component (~38 KB gz) | JS animation builder (breaks CSS-only), no `prefers-reduced-motion` in source: set `animated = false` yourself; `breakpoints` must be set from JS | `ionic.md` |
| **Material 3 (Android)** | `BottomSheetBehavior`, modal vs standard, `halfExpandedRatio 0.5`, `significantVelocityThreshold 500 px/s`, 640dp max width, 48dp handle that cycles states for TalkBack, auto-expand when a child requests an off-screen rect, predictive back | the accessibility of the handle and the off-screen-focus rule | native, not web; reference numbers only | BottomSheet.md |
| **Konsta UI 5.5** | `Sheet` (React/Vue/Svelte + Tailwind v4) | 32px top radius, `left-safe right-safe` safe-area utilities | no drag/snap documented in the reference (UNVERIFIED whether it ships a swipe) | `konsta-ui.md` |
| **Web Awesome 3.14** | `wa-drawer` (`placement`, `--size`), native `showModal`, focus return | free, framework-free, top layer; +1.9 KB over dialog | no swipe or snap points in the reference (UNVERIFIED), no reduced motion; safe-area is on you via `::part(body)` | `web-awesome.md` |
| **Radix** | none | — | no Drawer primitive; use Vaul (on Radix) or Base UI | `radix.md` |
| **Zag / Ark** | separate Drawer machine; dialog deps = focus-trap, aria-hidden, dismissable, remove-scroll | framework-free, vendorable; KB verdict ADOPT for Alt. Ego hard widgets | sets `pointer-events: none` on `<body>` (toasts need `auto`) | `ark-zag.md` |

Disagreements and our side:

1. **Is the handle a control?** M3 and Ionic: yes, it cycles detents. React Aria and Vaul: decoration. We take the control side: a drag with no keyboard/switch equivalent fails WCAG 2.2 SC 2.5.7 Dragging Movements (needs a single-pointer, non-drag alternative) and 2.1.1 Keyboard.
2. **Does a flick skip snap points?** Vaul and Base UI: yes by default (Vaul at > 2 px/ms). With two snaps the question is only "can one flick from full close it". We say no.
3. **Content scroll at a partial snap.** React Aria: content does not scroll until full. Ionic: `expandToScroll` toggles the same choice. We follow React Aria; it also makes the lower half reachable (pull up expands first).
4. **Backdrop at low snaps.** Ionic's `backdropBreakpoint` and Vaul's `fadeFromIndex` let the page stay interactive at the lowest snap (a map + results sheet). That is a standard (non-modal) sheet at that snap and must drop `aria-modal`/inert there. The recipe stays modal at every snap.

## Phone specifics

- **iOS 15.0 floor.** `<dialog>`/`showModal()` arrive in iOS 15.4, `inert` in 15.5, `dvh` in 15.4, `overscroll-behavior` in 16, `@starting-style` in 17.5 (`platform-overlays.md`, `platform-motion.md`). Below 15.4 `<dialog>` is an unknown element, so `.sheet:not([open]) { display: none }` must be your own CSS. Verdict for Alt. Ego: **ships with fallback** (role=dialog + aria-modal + aria-hidden siblings + Tab loop + scrim-catches-taps + `vh` height + reflow-before-state-change entrance).
- **Safe areas.** `viewport-fit=cover` in the viewport meta or every `env()` reads 0 (`konsta-ui.md`). Footer `padding-bottom: calc(12px + env(safe-area-inset-bottom))`; full-height top gap `max(40px, env(safe-area-inset-top) + 12px)`. Android WebView < 140 reads insets as 0px: supply `--safe-area-inset-*` from native and read `var(--safe-area-inset-bottom, env(safe-area-inset-bottom))` (Ionic's seam, `ionic.md`).
- **`env()` and `var()` in a fallback cascade.** `height: calc(100vh - 40px); height: calc(100dvh - env(...))` does not fall back on iOS 15.0: a declaration containing `env()`/`var()` is accepted at parse time and becomes invalid at computed-value time, which resolves to `unset`, not to the previous line. Put the `dvh` line inside `@supports (height: 100dvh)`. (This is standard CSS substitution behavior; not re-verified on a device this session, UNVERIFIED on WKWebView 15.0 specifically.)
- **Keyboard.** `visualViewport` (iOS 13, Chrome/WebView 61; BCD) `resize` → `innerHeight − vv.height − vv.offsetTop` → `--kb` as panel `padding-bottom`, the same idea as Base UI's `--drawer-keyboard-inset`. With Capacitor's Keyboard plugin in native-resize mode the WebView shrinks and `--kb` stays 0 (UNVERIFIED for Capacitor 8.4.1's default resize mode). Keep header and footer outside the scroller (Base UI guidance).
- **Android hardware back** → `close()` through Capacitor `App` `backButton`; give the top sheet priority over route back (Ionic uses priority 100).
- **VoiceOver / TalkBack.** The handle's name changes with the snap; the close button exists in DOM order; swipe-down has a tap twin.
- **48px.** Handle full width × 48; close, chips, footer buttons, search input all ≥ 48 (`targets48` in the test plan checks them).
- **Scroll lock.** `html[data-sheet-open] { overflow: hidden }` + `overscroll-behavior: contain` on the body; iOS WKWebView honoring `overflow:hidden` on the root for touch scroll is UNVERIFIED (`platform-overlays.md`). If the page scrolls behind on device, lock the app's own scroll container instead of `html`.

## Failure modes

| Bug | Cause | Fix |
|---|---|---|
| Focus returns to `<body>` on close (iOS) | WebKit doesn't focus a clicked `<button>`, native restore targets nothing | record the opener, `opener.focus()` in `finish()` |
| Exit motion skipped on Escape | native Esc closes the dialog immediately | listen for `cancel`, `preventDefault()`, run the animated close, then `close()` |
| Tab escapes the modal | Chromium can move focus from the last element of a `showModal()` dialog to browser chrome (UNVERIFIED in headless, so the recipe does not rely on it) | explicit Tab/Shift+Tab loop on both paths |
| Drag dismisses while the user is scrolling the list | body drag starts mid-scroll | drag the sheet from the body only at `scrollTop ≤ 0` pulling down, or pulling up while not full; plus Vaul's 100 ms scroll lock |
| The tap that ends a drag toggles the snap | `click` fires after `pointerup` on the captured handle | suppress clicks for 300 ms after a drag ≥ 4px |
| Body drag works with a mouse but not a finger | pointer events on a scroller get `pointercancel` once native pan starts | non-passive `touchmove` + `preventDefault()` for the body; pointer events only on the `touch-action: none` handle |
| Gap under the sheet on over-drag | panel moved up past the viewport bottom | `::after` filler (Vaul) |
| Laggy drag on long content | writing a CSS variable restyles every child | write `transform` on the panel directly (Vaul) |
| Keyboard user tabs into invisible controls at half height | lower half is off-screen | `focusin` below the visible half → expand to full (M3 auto-expand) |
| Frame scrolls when a translated control is focused | `dialog:modal` UA style is `overflow: auto`, so `focus()` scrolls the frame | `.sheet { overflow: visible }`: the frame is not a scroll container |
| Sheet invisible on iOS 15.0, or always visible | `<dialog>` is an unknown element there | own `display` rules on `[open]` / `:not([open])` |
| Entrance doesn't animate on iOS < 17.5 | no `@starting-style` | set `data-state="closed"`, read `getBoundingClientRect()` (forces style), then set `open` |
| No transitionend, sheet stuck open | panel already at the closed transform after a long drag | 350 ms timeout cap on the close |
| Height collapses to `auto` on iOS 15.0 | `dvh` line with `env()` outside `@supports` | see Phone specifics |
| Swipe-only dismissal | no non-gesture path for AT users | visible close button + scrim tap + Esc + Android back |
| `aria-modal` on a sheet whose page is still tappable at a low snap | backdropBreakpoint-style design | drop modality at that snap or keep the scrim |

## The recipe

`recipes/sheet.html` (330 lines, the source of truth). Ladder:

| Check | Modern path | iOS 15.0 path |
|---|---|---|
| `'showModal' in HTMLDialogElement.prototype` | `showModal()`: top layer, inert page, implicit `aria-modal`, Esc → `cancel` | `open` attribute + `role="dialog"` + `aria-modal="true"`, own `display` rules, own Escape on `keydown` |
| `'inert' in HTMLElement.prototype` | (not needed: `showModal` inerts) | `inert` on body siblings if present, else `aria-hidden="true"`; the full-screen scrim catches taps `aria-hidden` doesn't block |
| `@supports (height: 100dvh)` | `calc(100dvh − max(40px, safe-top + 12px))` | `calc(100vh − 40px)` |
| `prefers-reduced-motion: reduce` | `transition: none`, close finishes synchronously | same |
| `visualViewport` | `--kb` keyboard inset | same (iOS 13+) |

Both paths share the DOM (scrim + panel inside the dialog frame), the Tab loop, focus-in/focus-return, the handle toggle and the drag. `data-snap` (`half`|`full`) and `data-state` (`open`|`closed`) on the dialog drive all resting transforms in CSS (`translate3d(0,50%,0)` / `0` / `100%`); JS writes an inline transform only during a drag and clears it on release, so the transition carries the release to the target.

Key code (excerpt):

```js
const VEL = 0.4, CLOSE = 0.25, LOCK_MS = 100, TAP = 4;  // Vaul, Vaul, Vaul, mine
function decide(snap, dy, ms, H) {                     // dy > 0 = down, H = panel height
  const y = (snap === 'full' ? 0 : H / 2) + dy;
  if (Math.abs(dy) / Math.max(ms, 1) > VEL && Math.abs(dy) < H * 0.4)
    return dy > 0 ? (snap === 'full' ? 'half' : 'closed') : 'full';
  if (y >= (H / 2) * (1 + CLOSE)) return 'closed';
  return y < H / 4 ? 'full' : 'half';
}
const damp = (v) => 8 * (Math.log(v + 1) - 2);

function open(from) {
  opener = from; dlg.dataset.state = 'closed'; setSnap('half');
  if (NATIVE) dlg.showModal();
  else {
    dlg.setAttribute('open', ''); dlg.setAttribute('role', 'dialog'); dlg.setAttribute('aria-modal', 'true');
    hidden = [...document.body.children].filter((el) => el !== dlg && !el.contains(dlg) && el.tagName !== 'SCRIPT');
    hidden.forEach((el) => (HAS_INERT ? (el.inert = true) : el.setAttribute('aria-hidden', 'true')));
  }
  panel.getBoundingClientRect();          // commit the off-screen start
  dlg.dataset.state = 'open';
  handle.focus({ preventScroll: true });
}
function close() {                         // Esc, scrim, close button, back, drag release
  if (!dlg.hasAttribute('open') || closing) return;
  closing = true; panel.style.transform = ''; dlg.dataset.state = 'closed';
  if (reduce.matches) return finish();
  /* transitionend on transform, or a 350 ms cap, then finish(): close()/un-hide, opener.focus() */
}

function start(y) {
  if (closing || Date.now() - lastScroll < LOCK_MS) return false;
  drag = { y0: y, t0: Date.now(), dy: 0, snap: dlg.dataset.snap, H: panel.offsetHeight };
  panel.classList.add('is-dragging'); return true;
}
function move(y) {
  drag.dy = y - drag.y0;
  let t = (drag.snap === 'full' ? 0 : drag.H / 2) + drag.dy;
  if (t < 0) t = Math.min(-damp(-t), 0);  // rubber band past full
  panel.style.transform = 'translate3d(0,' + t + 'px,0)';
}
function end() {
  const d = drag; drag = null;
  panel.classList.remove('is-dragging'); panel.style.transform = '';
  if (Math.abs(d.dy) < TAP) return;
  const to = decide(d.snap, d.dy, Date.now() - d.t0, d.H);
  to === 'closed' ? close() : setSnap(to);
}
// handle: pointerdown → setPointerCapture → start; pointermove → move; pointerup/cancel → end
// handle click (Enter/Space/tap): setSnap(half <-> full), name = "Sheet at half height. Expand to full"
// body: non-passive touchmove; sheet drags only if (down && scrollTop <= 0) || (up && snap === 'half')
// dialog keydown: Tab loop (both paths) + Escape (fallback); `cancel` → preventDefault + close() (native)
// focusin below panel.offsetHeight / 2 while half → setSnap('full')
```

**Test plan** (embedded `#recipe-test`, 19 steps): open via the trigger → visible → focus inside → `data-snap=half` → Enter on the handle → `data-snap=full` and the handle's `aria-label` reads "Sheet at full height. Collapse to half" → Enter → `half` → Shift+Tab from the handle wraps to the last control (Apply) and, because Apply is below the visible half, the sheet expands (`data-snap=full`) → Tab wraps back to the handle → Escape → hidden → focus is on the trigger. Same plan on both paths.

**How the drag math was verified** (the DSL can't drag). `decide()` is a pure function between `/* decide:start */` and `/* decide:end */` markers. It was extracted from the HTML with Node and run on these cases (H = 800px, so half shows 400px, close line at y ≥ 500):

| from | dy (px) | ms | v (px/ms) | result | rule that fired |
|---|---|---|---|---|---|
| half | 10 | 100 | 0.10 | half | nearest |
| half | 30 | 50 | 0.60 | closed | flick down from half |
| half | 90 | 400 | 0.23 | half | < 25% of 400 |
| half | 110 | 400 | 0.28 | closed | ≥ 25% of visible height |
| half | −150 | 600 | 0.25 | half | nearest (y 250 > H/4) |
| half | −250 | 600 | 0.42 | full | flick up |
| full | −40 | 300 | 0.13 | full | rubber band, nearest |
| full | 150 | 600 | 0.25 | full | nearest (y 150 < 200) |
| full | 250 | 600 | 0.42 | half | flick down one step |
| full | 300 | 1200 | 0.25 | half | nearest |
| full | 500 | 1000 | 0.50 | closed | flick too long (≥ 40%) → distance rule, y ≥ 500 |
| full | 700 | 3000 | 0.23 | closed | distance |
| full | 60 | 100 | 0.60 | half | flick down one step |

The whole recipe script also passed a `new Function()` parse in Node, and the test-plan JSON parses. The pointer/touch wiring itself is unexecuted until it runs on a device: try it on an iPhone (iOS 15.x and current) and an Android phone before shipping.

## Per surface

- **Alt. Ego (vanilla, Capacitor, iOS 15.0 floor, CSS-only motion).** Use the recipe. The drag is the one allowed JS motion ("one JS gesture where a finger drives the motion", `ionic.md`); resting states and snaps are CSS transitions. Wire `backButton` to `close()`. Re-tint with `data-world` on `<html>` or an ancestor: `--w-accent` #9D7FFF / #6FE2FF / #E8B84B, text on the accent stays `#0B0B12`. Alternative if more drawers appear: Zag's Drawer machine (KB verdict ADOPT, vendored, `ark-zag.md`), keeping these numbers. Don't ship Ionic's sheet (38 KB gz + JS animation builder) unless you need 3+ detents and a `canDismiss` guard.
- **Next.js prod (React 19, Tailwind v4, shadcn).** Base UI `Drawer`: `swipeDirection="down"`, `snapPoints={[0.5, 1]}`, leave `snapToSequentialPoints` false only if a flick should skip; wrap forms in `Drawer.VirtualKeyboardProvider` and use `var(--drawer-keyboard-inset, 0px)`; style with `data-expanded`, `data-swiping`; put a `Drawer.Close` in the popup. Add a handle `<button>` that sets the controlled `snapPoint` (Base UI docs don't show a keyboard handle). shadcn's `Drawer` is Vaul: acceptable, but Vaul is unmaintained; prefer Base UI for anything that lives. Desktop: render a side `Drawer` or a `Dialog` above `md`.
- **One-file tools / cockpits.** Desktop-first: a side drawer (`swipeDirection` right) with no snap points. Take the recipe, delete the snap and touch code, keep `<dialog>`, the Tab loop, Esc, focus return.
- **Prototypes (React + Motion).** shadcn Drawer (Vaul) for a throwaway; or a Base UI Drawer. If hand-rolled with Motion, `drag="y"` + `dragElastic` and implement `decide()` in `onDragEnd` using `info.velocity.y / 1000` (Motion reports px/s; UNVERIFIED that Motion's velocity is instantaneous vs averaged).

## Sources

- https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/
- https://raw.githubusercontent.com/emilkowalski/vaul/main/src/use-snap-points.ts
- https://base-ui.com/react/components/drawer
- https://react-aria.adobe.com/Sheet
- https://raw.githubusercontent.com/material-components/material-components-android/master/docs/components/BottomSheet.md
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/VisualViewport.json
- (attempted, HTTP 403: https://ionicframework.com/docs/api/modal; Ionic facts come from `ionic.md`)
- KB references cited by file name: `platform-overlays.md`, `platform-motion.md`, `emil-kowalski-libs.md`, `base-ui.md`, `react-aria.md`, `ionic.md`, `konsta-ui.md`, `material-3.md`, `radix.md`, `web-awesome.md`, `ark-zag.md`, `mantine.md`
