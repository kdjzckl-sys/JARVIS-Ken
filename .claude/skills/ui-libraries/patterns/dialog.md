# Pattern: Dialog (modal) and Alert Dialog

> Verified 2026-10-18 · APG: https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/ and https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/ · recipe: recipes/dialog.html (harness status filled in by JARVIS)

Platform base: `references/platform-overlays.md` (engine versions for `<dialog>`, `inert`, `@starting-style`, `:has()`, scroll lock). This file does not repeat its floor table; it cites it.

## Pick the right pattern

A modal dialog is right when the task must finish (or be abandoned) before anything else on the page makes sense, and it is short. An alertdialog is a modal dialog that interrupts to deliver an important message and get a response (APG alertdialog: "a modal dialog that interrupts the user's workflow"; examples are action confirmations and error confirmations).

| You want | Use | Not | Why |
|---|---|---|---|
| A short form or choice that blocks the page (rename, pick a world, settings subset) | **Modal dialog** (`role=dialog`, `aria-modal=true`) | A new route | Context stays visible behind the scrim; Esc returns you exactly where you were |
| "Are you sure?" before a destructive, hard-to-reverse act | **Alertdialog**, safe button focused first | A dialog with backdrop dismiss | APG: for a hard-to-reverse step, focus "the least destructive action"; a stray tap on the scrim must not count as an answer |
| A destructive act that CAN be undone (archive, remove from list) | **Undo toast** after doing it | Alertdialog | A confirm the user clicks through on autopilot protects nothing; undo does (design judgment, not sourced) |
| Phone-first secondary task, thumb-reach actions, drag to dismiss | **Bottom sheet / drawer** (`base-ui.md` recipe 3, `ionic.md` sheet, `emil-kowalski-libs.md` Vaul) | Centered dialog | Same contract (it is a modal dialog), different geometry and a drag gesture |
| Non-blocking help or a menu anchored to a control | **Popover** / menu (`platform-overlays.md` recipe 2) | Dialog | No modality, light dismiss, anchored, no trap |
| Status that needs no answer | **Toast** / `role=status` | Alertdialog | Interrupting for information that has no decision trains users to dismiss blindly |
| Long, multi-step, or deep-linkable content | **A page / route** | Dialog | Dialogs have no URL, no history, and scroll badly on phones with the keyboard up |
| A tool panel the user keeps open while working the page | **Non-modal dialog** (`dialog.show()`, `aria-modal=false`) | Modal | Modal inerts the page, which is the opposite of what a palette needs |

## The contract

From the fetched APG pages. Alertdialog inherits the modal dialog keyboard model ("See the keyboard interaction section for the modal dialog pattern").

**Roles, states, properties**

| | Modal dialog | Alertdialog |
|---|---|---|
| Container role | `dialog` | `alertdialog` |
| `aria-modal` | `true` on the container | `true` on the container |
| Name | `aria-labelledby` → visible title, or `aria-label` | same (one of the two is required) |
| Description | `aria-describedby` **optional**; omit it when the content has structure (lists, tables, several paragraphs) that must be perceived to be understood | `aria-describedby` **required**, pointing at the alert message |
| Contents | all operating elements are descendants of the container | same |

Native `<dialog>` opened with `showModal()` supplies the dialog role and implicit `aria-modal="true"` (`platform-overlays.md`); `role="alertdialog"` goes on the `<dialog>` element itself. On the iOS 15.0-15.3 path there is no dialog element semantics at all, so the recipe sets `role="dialog"` and `aria-modal="true"` itself.

**Keyboard**

| Key | Behavior |
|---|---|
| Tab | Next tabbable inside the dialog; from the last, wraps to the first |
| Shift+Tab | Previous tabbable inside; from the first, wraps to the last |
| Escape | Closes the dialog (both variants) |

**Focus rules**

- **On open**, focus moves inside. Generally the first focusable element. For content with semantic structure or a lot of it, put `tabindex="-1"` on a static element at the top (title or first paragraph) and focus that. For a final, hard-to-reverse step, focus the least destructive action. For dialogs that only inform, focus the most-used control (OK / Continue).
- **On close**, focus returns to the element that opened it. Exceptions: the opener no longer exists (send focus somewhere that fits the workflow), or the dialog's task leads straight to a next step (APG's example: focus the first new row after "Add rows").
- APG "strongly recommends" a visible close button (an icon or Cancel) in the tab sequence.
- **`aria-modal` is a promise.** APG warns that `aria-modal="true"` can hide everything outside from some AT users; only set it when code really blocks outside interaction and the styling obscures it. Legacy approach (and the iOS 15.0-15.4 reality): `aria-hidden="true"` on each element of the inert layer, and the dialog must not sit inside any `aria-hidden` element. That is why the recipe's dialogs are direct children of `<body>`.

**Where APG is silent and phones need more**

| Gap | Our rule |
|---|---|
| Backdrop / outside tap | APG says interacting with inert content "in some implementations" closes the dialog, and the alertdialog page does not mention it. Rule: **dialog = scrim tap dismisses; alertdialog = scrim tap never dismisses, the panel nudges** (Web Awesome's default "pulse", `web-awesome.md`). |
| Touch-opened dialogs with a text field first | Focus the panel, not the field, so the iOS keyboard does not cover the dialog before it is read (Base UI's default, `base-ui.md`). Keyboard and mouse opens follow APG. |
| Android hardware back | Treat as Escape. Ionic registers overlays at back-button priority 100 (`ionic.md`). |
| Touch screen reader exit | A visible close control inside the dialog (Base UI docs rule, `base-ui.md`; APG's visible-close recommendation). VoiceOver users cannot press Escape on a phone without a keyboard; the two-finger scrub gesture is the AT equivalent (behavior with custom dialogs: UNVERIFIED, test on device). |
| Swipe order | Title first in DOM, then description, then controls, so VoiceOver swipe order matches reading order. |

## Numbers canon

| Quantity | What the references say | We choose | Why |
|---|---|---|---|
| Panel width | Konsta iOS dialog 300px, Material 312px with `max-w-[90%]` (`konsta-ui.md`); Base UI example `min(92vw,420px)` (`base-ui.md`); Web Awesome recipe `min(92vw,28rem)` (`web-awesome.md`) | `width:100%; max-width:28rem` inside a 16px-gutter frame (= 358px at a 390px phone) | Full phone width minus gutters reads as deliberate; 28rem caps line length on desktop |
| Panel radius | M3 `corner-extra-large` 28px (`material-3.md`); Konsta 32px iOS / 28px Material (`konsta-ui.md`); Fluent 2XLarge 12 / 3XLarge 16 / 4XLarge 24 (`fluent-2.md`); Carbon square by default (`carbon.md`) | **20px** | Matches the existing Alt. Ego overlay recipes (`platform-overlays.md`, `web-awesome.md`); between Fluent's 16-24 and M3's 28 |
| Scrim | Carbon `overlay` rgba(0,0,0,.6) (`carbon.md`); Fluent Smoke rgba(0,0,0,.4) light / .5 dark (`fluent-2.md`); Base UI / Headless examples black at 60% (`base-ui.md`, `headless-ui.md`); Ionic recipe `--backdrop-opacity: .55` (`ionic.md`); `platform-overlays.md` recipe .72 | `rgba(5,5,10,.72)` | On a near-black page a 40-60% black scrim barely moves luminance; separation comes from the panel surface + hairline + shadow, and the heavier scrim keeps the page clearly "off" |
| Shadow | Linear: heavy dark shadows `0 4px 24px` / `0 7px 32px` at 20-35% black reserved for popovers and dialogs (`linear.md`); Carbon one `shadow` token, .8 in dark (`carbon.md`) | `0 24px 64px rgba(0,0,0,.5)` + 1px hairline `rgba(236,234,246,.14)` | Shadows vanish on dark; the hairline does the edge work |
| Enter duration | M3 short4 200 / medium2 300 (`material-3.md`); Carbon `moderate-02` 240 (`carbon.md`); Fluent normal 200 / gentle 250 (`fluent-2.md`); Headless recipe 200 (`headless-ui.md`) | **240ms** | Mid-pack; under the harness's 300ms ceiling (CONTRACT) |
| Exit duration | Headless recipe leave 150ms (`headless-ui.md`); Fluent `durationFast` 150 (`fluent-2.md`) | **150ms** | Exits shorter than entrances; the user already decided |
| Enter easing | Decelerate for entering: M3 emphasized-decelerate `0.05,0.7,0.1,1` (`material-3.md`); Fluent `curveDecelerateMid` `0,0,0,1`; Carbon entrance-productive `0,0,0.38,0.9` | M3 emphasized-decelerate | Entering things decelerate (Fluent's naming rule, `fluent-2.md`) |
| Exit easing | Accelerate for leaving: M3 standard-accelerate `0.3,0,1,1`; Carbon exit-productive `0.2,0,1,0.9` | M3 standard-accelerate | Leaving things accelerate |
| Enter / exit transform | `translateY(12px) scale(.98)` enter, `translateY(8px) scale(.98)` exit (`platform-overlays.md`, `headless-ui.md`) | `translateY(16px) scale(.98)` in, `translateY(8px) scale(.98)` out; **none under reduced motion** | Small travel; reduced motion removes the transform entirely (task rule), and the recipe removes the fade too |
| Reduced motion | Carbon zeroes every duration token (`carbon.md`); Web Awesome needs a 1ms patch (`web-awesome.md`); Base UI sheet 1ms (`base-ui.md`) | `transition:none`; JS closes synchronously when the computed duration is 0 | No dangling transitionend wait |
| Exit safety cap | `platform-overlays.md` recipe 300ms | 320ms timer after `[data-closing]` | Fires only if `transitionend` never arrives |
| Panel top offset | none sourced | `6vh` from the frame's 16px safe-area padding (~66px at 844px tall) | Upper third: leaves room for the soft keyboard; also leaves the frame's center uncovered, which is what makes the scrim tap testable |
| Targets | CONTRACT 48×48 | every button 48px min; icon close 48×48; input 48px tall, font 16px | 48 floor; 16px font stops iOS focus zoom (UNVERIFIED this session, widely reported) |
| z-index | Linear: dialog-overlay 699, dialog 700, toasts 800, tooltip 1100 (`linear.md`); Mantine modal 200 / overlay 400 (`mantine.md`) | native path: top layer (no z-index); fallback path `z-index:1000` | Top layer beats every z-index: a toast meant to sit above a native modal must itself be top-layer (popover), see Failure modes |
| Safe area | Android WebView < 140 reads insets as 0 (CONTRACT, `webview-ui`) | frame padding `max(16px, env(safe-area-inset-*))` | The `max()` keeps a 16px gutter when insets read 0 |

## How the best libraries do it

| Library | Basis | Initial focus | Outside tap | Scroll lock | Exit motion | Focus return | Notable |
|---|---|---|---|---|---|---|---|
| **Native `<dialog>`** (`platform-overlays.md`) | `showModal()`: top layer, page inert, implicit `aria-modal` | first focusable, `autofocus` wins | nothing unless `closedby="any"` (Chrome 134, not in Safari) | none | none; `close()` removes it at once | spec'd, but WebKit lands on `<body>` because it does not focus buttons on click (CONTRACT) | iOS 15.4+ only; `cancel` on Esc |
| **Radix** (`radix.md`) | portal + Overlay + `react-focus-scope`, `aria-hidden`, `react-remove-scroll`, `react-dismissable-layer`, `react-presence` | auto, override `onOpenAutoFocus` | dismisses (escape hatch `onPointerDownOutside`); AlertDialog overlay behavior not stated on the fetched page: UNVERIFIED | `react-remove-scroll` (scrollbar shift, discussion #1100) | Presence unmounts after exit | to `Dialog.Trigger`; `onCloseAutoFocus` | DismissableLayer stack: Esc closes the top layer only; keep all `@radix-ui/*` on one version (#3445 stuck `pointer-events:none`) |
| **Base UI** (`base-ui.md`) | `modal`: `true` / `false` / `'trap-focus'` | first tabbable; **touch-opened = the popup itself** (no iOS keyboard); `initialFocus` can be a function of interaction type | dismisses; `disablePointerDismissal` stops it | locks when `modal` true | `data-starting-style` / `data-ending-style` | trigger (`finalFocus`) | nested dialogs: `data-nested`, `--nested-dialogs`; "render `Dialog.Close` inside the Popup so touch screen reader users can escape"; iOS 26 Safari backdrop must be `absolute` + `body{position:relative}` |
| **React Aria** (`react-aria.md`) | `ModalOverlay > Modal > Dialog`, `FocusScope contain restoreFocus` | first focusable, **not until the enter animation completes** | **does not dismiss by default** (`isDismissable` false) | `usePreventScroll`, ref-counted, iOS routine; open iOS 26 bug #9172 | `isEntering`/`isExiting` | `restoreFocus` | `--visual-viewport-height` keeps the modal above the iOS keyboard; Sheet has `role` dialog or alertdialog |
| **Headless UI** (`headless-ui.md`) | `Dialog` + `DialogPanel` | **the dialog root** by default; `autoFocus` / `data-autofocus` | click outside `DialogPanel` calls `onClose` | managed by `open` | `data-closed/enter/leave` | yes | `role` is `'dialog' \| 'alertdialog'`; its vanilla recipe found Chromium's double-Esc force-close |
| **Ark / Zag** (`ark-zag.md`) | state machine + `focus-trap`, `aria-hidden`, `dismissable`, `remove-scroll` | inconclusive in the live test (UNVERIFIED) | dismissable | body `overflow:hidden; pointer-events:none` (tested) | `data-state` + your CSS | to the trigger (tested) | trigger gets `aria-haspopup="dialog"`, `aria-expanded`, `aria-controls`; dialog ~14.4 KB gz, ~21 KB with the vanilla adapter |
| **Web Awesome** (`web-awesome.md`) | `<wa-dialog>` on native `showModal()` | `[autofocus]`, else the dialog | **pulses, does not close**, unless `light-dismiss` | `lockBodyScrolling` | CSS keyframes by class; **no reduced-motion rule** in 3.14.0 | `setTimeout(() => trigger.focus())` | close button under 48px by default; 47 KB gz for the first dialog |
| **Ionic** (`ionic.md`) | `ion-modal` (sheet with detents) | focus trap (`focusTrap`) | `backdropDismiss` | yes | JS animation builder; no reduced-motion handling | yes | hardware back at priority 100; v9 floor is iOS 16, so it cannot ship on Alt. Ego's 15.0 floor |
| **Mantine** (`mantine.md`) | `useFocusTrap` | first `[data-autofocus]` or tabbable | n/a here | n/a | n/a | restores on release | the `data-autofocus` convention, shared with Headless UI |

**Where they disagree, and the side we take**

1. **Does a backdrop tap close a dialog?** Radix, Base UI, Headless UI: yes. React Aria: no by default. Web Awesome: no, it pulses. APG: allowed, not required. **We split by role**: dialog yes (it costs nothing to reopen), alertdialog never (a stray tap is not an answer to "delete?"). We take Web Awesome's pulse as the feedback so the tap is not silently swallowed.
2. **Initial focus.** Headless UI focuses the dialog root, Web Awesome `[autofocus]` then the root, React Aria and Base UI the first tabbable, Base UI the popup on touch. **We take APG plus Base UI's touch rule**: `[data-autofocus]` (the safe button in the alertdialog, the field in the form), else the first tabbable, else the panel; but a touch open never lands on a text field.
3. **Trap mechanism.** Native `showModal()` inerts the page but lets Tab leave the document into browser chrome; Radix and Zag use sentinel/guard trapping; Mantine cycles Tab. **We own every Tab press inside an open modal** (preventDefault + move), on every path. It makes wrap behavior identical in Chromium and WebKit, and it is the only trap that exists on iOS 15.0-15.4.
4. **Scroll lock.** Zag and Radix lock `<body>` overflow; React Aria runs an iOS-specific routine. **We use `position:fixed` on `<body>` at `-scrollY`** and restore with `scrollTo(0, y)` (the technique in `react-aria.md` recipe 3).
5. **Exit animation.** Every library keeps the element mounted through the exit with its own state attribute (Presence, `data-ending-style`, `data-leave`, classes). Native `close()` does not. **We use `[data-closing]`**, call `close()` on `transitionend`, cap with a timer.
6. **Background hiding.** Radix and Zag `aria-hidden` siblings; native uses inert. **We use native when present, `inert` when only that is present, `aria-hidden` on iOS 15.0-15.4.**

## Phone specifics

- **iOS 15.0 floor** (`platform-overlays.md`): `<dialog>`/`showModal()` arrives in 15.4, `inert` in 15.5, `:has()` in 15.4, `@starting-style` in 17.5, `overscroll-behavior` in 16. The recipe's verdict is **ships with fallback**: iOS 15.0-15.3 run `<dialog open>` as a fixed overlay + `aria-hidden` siblings + the Tab loop; iOS 15.4 runs native `showModal()`; enter motion is a no-op below 17.5 (the panel just appears), exit motion works everywhere.
- **Unknown-element trap.** On iOS 15.0-15.3 `<dialog>` is an unknown inline element: the UA does not hide it. `dialog:not([open]){display:none}` is mandatory, and `typeof HTMLDialogElement === 'function'` must guard the prototype check.
- **Scroll lock.** `overflow:hidden` on `html`/`body` is not trusted to stop the WKWebView main scroller under a finger (status UNVERIFIED in `platform-overlays.md`, `emil-kowalski-libs.md`). Pin `<body>` with `position:fixed; top:-scrollY` and restore. If the Alt. Ego shell scrolls a container (`<main id="app">`) instead of the document, lock that element (`react-aria.md` recipe 3). `overscroll-behavior: contain` on the frame stops chaining on iOS 16+ only.
- **Soft keyboard.** A centered dialog with a field ends up under the keyboard. Place the panel in the upper third (the recipe's 6vh) and, for tall forms, size against `--visual-viewport-height` (`react-aria.md` recipe 4). React Aria's iOS 26 bug #9172 (modal shifts after a date input refocus) is the warning that this needs a device test.
- **iOS 26 Safari** draws content under browser UI; Base UI says backdrops must be `position:absolute` with `body{position:relative}` to cover the visual viewport. Whether WKWebView does the same is UNVERIFIED (`base-ui.md`). The recipe's frame is `position:fixed`; check it on an iOS 26 device.
- **Android hardware back.** Map it to the same `requestClose('cancel')`. In Capacitor that is the App plugin's back-button listener (exact Capacitor 8 API: UNVERIFIED, check `@capacitor/app` docs); Ionic dispatches `ionBackButton` with priorities and has an opt-in `experimentalCloseWatcher` (`ionic.md`). Whether Android WebView routes back to `CloseWatcher` (and so to the native `cancel` event) is UNVERIFIED.
- **VoiceOver / TalkBack.** On the fallback path `aria-hidden` siblings are what hides the page; they do not block taps or focus, so the full-viewport frame catches taps and the Tab loop plus the `focusin` guard keep focus inside (`platform-overlays.md` `inert` section). Keep the visible close button.
- **48px everywhere**, including the icon close button (Web Awesome's is smaller by default). Inputs at 16px font.
- **WebKit does not focus a `<button>` on click** (CONTRACT, proven by the harness), so native focus restore lands on `<body>`: return focus to the trigger explicitly.

## Failure modes

| Bug | Cause | Fix (in the recipe) |
|---|---|---|
| Focus lands on `<body>` after close in Safari | WebKit never focused the trigger, so there is nothing to restore | Record the trigger at open; `trigger.focus({preventScroll:true})` after close |
| Tab walks out of the modal into the URL bar, or skips buttons | Native modal only inerts the page; Safari's default Tab can skip buttons (preference-dependent, UNVERIFIED here) | Handle every Tab inside the open modal yourself and wrap |
| Page scrolls behind the dialog on iOS | WKWebView ignores `overflow:hidden` for touch scroll (UNVERIFIED but widely reported) | `position:fixed` body at `-scrollY`; restore with two-argument `scrollTo` |
| Page jumps to the top on close | Fixed-body lock without restore, or `scrollTo({behavior:'instant'})` rejected by an old engine | Two-argument `scrollTo(0, y)` |
| Desktop layout shifts when the lock applies | Scrollbar disappears (Radix discussion #1100, `radix.md`) | `padding-right` = `innerWidth - clientWidth` while locked |
| Selecting text in the panel and releasing on the scrim closes the dialog | `click` fires on the common ancestor (the frame) | Dismiss only if `pointerdown` also started on the frame |
| A scrim tap blurs the focused button (focus goes to `<body>`) | Default `mousedown` on a non-focusable area | `preventDefault()` on `mousedown` when the target is the frame |
| Second rapid Esc closes without the exit animation | Chromium only honors `cancel.preventDefault()` after fresh user activation (`headless-ui.md`) | Own Esc on `keydown`; a `close` listener runs the same cleanup for any close you did not start |
| Exit animation cut off | `close()` called before the animation; `overlay` is Chromium-only (`platform-overlays.md`) | `[data-closing]` first, `close()` on `transitionend`, 320ms cap |
| `aria-hidden` set on an ancestor of the focused trigger | Hiding the page before moving focus | Move focus into the dialog first, then hide siblings; on close unhide first, then focus the trigger |
| Dialog visible on page load on old iOS | Unknown-element `<dialog>` is not hidden by the UA | `dialog:not([open]){display:none}` |
| An `autofocus` inside a closed dialog steals focus at load on old engines | Page-load autofocus pass sees it | Use `data-autofocus` and focus it in JS |
| iOS keyboard covers the dialog the moment it opens | Initial focus on a text field after a touch | Touch-opened: focus the panel (`tabindex=-1`) instead |
| iOS zooms the page when the field takes focus | Input font under 16px | `font-size: 16px` on inputs |
| `--w-accent` missing from the backdrop before iOS 17.4 | `::backdrop` does not inherit from its dialog before Safari 17.4 (`platform-overlays.md`) | The frame paints the scrim, `::backdrop` is transparent |
| Esc during IME composition closes the dialog | `keydown` Escape while composing | Ignore `e.isComposing` |
| A menu inside the dialog: Esc closes both | Two independent Esc handlers | One layer stack (Radix DismissableLayer, Zag dismissable, WA `isTopDismissible`); one dialog engine per app (`web-awesome.md`) |
| A toast cannot sit above a native modal | Top layer beats any z-index | Render the toast region as a popover/top-layer element too, or inside the dialog |
| Page unclickable after a dialog closes | `body{pointer-events:none}` left behind by version-skewed Radix layers (#3445) or Zag's modal body style (`ark-zag.md`) | One Radix version; the recipe never touches `pointer-events` |
| Reopen during exit breaks state | Open while `[data-closing]` | `openDialog` finishes the closing one first |

## The recipe

`recipes/dialog.html` is the source of truth. One page, two dialogs: **Rename world** (`role=dialog`: close icon, text field, Cancel, Save) and **Delete world** (`role=alertdialog` with `aria-describedby`: Cancel focused first, Delete). Dark, `--w-accent` re-tints Save and the focus ring (Astra `#9D7FFF`, Higher-Self `#6FE2FF`, Brotherhood `#E8B84B`; text on any fill is `#0B0B12`, at least 6.4:1 on violet by our calculation). No network, no `oklch`/`color-mix` (keeps iOS 15 colors exact).

**Feature-detection ladder**

| Check | Path | What it adds |
|---|---|---|
| `typeof HTMLDialogElement === 'function' && 'showModal' in HTMLDialogElement.prototype` | **native** (iOS 15.4+, Chromium WebView, desktop) | `showModal()`: top layer, page inert, native Esc via `cancel` (taken over for the exit animation) |
| no `showModal`, `'inert' in HTMLElement.prototype` | **fallback + inert** (no shipping iOS hits this; kept for completeness) | `<dialog open>` as a fixed overlay, `role`/`aria-modal`, `inert` on body siblings |
| neither (iOS 15.0-15.3, and `--floor`) | **fallback + aria-hidden** | same overlay, `aria-hidden` on siblings |
| every path | | own Tab loop + Esc, `focusin` guard, frame = scrim, fixed-body scroll lock, explicit focus return, `[data-closing]` exit |

**Anatomy.** The `<dialog>` is a full-viewport transparent frame that paints the scrim; `.dlg__panel` (`tabindex=-1`) is the visible surface. A tap whose `pointerdown` and `click` both hit the frame is a backdrop tap. That works without `::backdrop` (iOS 15.0-15.3), catches taps `aria-hidden` would let through, and gives the test a clickable backdrop (`data-test="dialog-frame"`).

**Test plan** (34 steps, both dialogs): open → panel visible → focus on the field (dialog) / on Cancel (alertdialog) → Tab, Tab, Tab wraps forward to the first control → Shift+Tab wraps backward to the last → Esc closes → focus is back on the trigger; then the dialog reopens and a frame click closes it with focus back on the trigger, while a frame click on the alertdialog leaves it open with focus still on its button. Data-test names: `open-dialog`, `open-alert`, `dialog-frame`, `alert-frame`, `dialog-surface`, `alert-surface`, `dialog-close`, `dialog-input`, `dialog-cancel`, `dialog-save`, `alert-cancel`, `alert-delete`.

**Key code** (excerpt; the file has the CSS and the full wiring):

```js
var NATIVE = typeof HTMLDialogElement === 'function' && 'showModal' in HTMLDialogElement.prototype;
var HAS_INERT = 'inert' in HTMLElement.prototype;
var cur = null, lockY = 0;

function lockScroll() {                       // iOS-safe: pin <body>, remember the offset
  lockY = window.pageYOffset || root.scrollTop || 0;
  var gutter = window.innerWidth - root.clientWidth, b = document.body.style;
  b.position = 'fixed'; b.top = (-lockY) + 'px'; b.left = '0'; b.right = '0';
  if (gutter > 0) b.paddingRight = gutter + 'px';
}
function unlockScroll() {
  var b = document.body.style;
  b.position = b.top = b.left = b.right = b.paddingRight = '';
  window.scrollTo(0, lockY);
}

function openDialog(dlg, trigger) {
  if (cur) finish(cur.value);
  var s = cur = { dlg: dlg, panel: dlg.querySelector('.dlg__panel'), trigger: trigger,
                  touch: lastPointer === 'touch', marked: [], addedRole: false, closing: false };
  lockScroll();
  if (NATIVE) { dlg.showModal(); focusInitial(s); return; }
  dlg.setAttribute('open', '');
  if (!dlg.hasAttribute('role')) { dlg.setAttribute('role', 'dialog'); s.addedRole = true; }
  dlg.setAttribute('aria-modal', 'true');
  focusInitial(s);                            // focus in BEFORE hiding the page
  [].forEach.call(document.body.children, function (el) {
    if (el === dlg || el.tagName === 'SCRIPT') return;
    if (HAS_INERT) { if (!el.inert) { el.inert = true; s.marked.push(el); } }
    else if (el.getAttribute('aria-hidden') !== 'true') { el.setAttribute('aria-hidden', 'true'); s.marked.push(el); }
  });
}

function finish(value) {
  var s = cur; if (!s) return; cur = null;    // clear first so the focusin guard lets go
  clearTimeout(s.timer); s.dlg.removeAttribute('data-closing');
  if (NATIVE) { if (s.dlg.open) s.dlg.close(value || 'cancel'); }
  else {
    s.marked.forEach(function (el) { if (HAS_INERT) el.inert = false; else el.removeAttribute('aria-hidden'); });
    if (s.addedRole) s.dlg.removeAttribute('role');
    s.dlg.removeAttribute('aria-modal'); s.dlg.removeAttribute('open');
  }
  unlockScroll();
  if (s.trigger && s.trigger.isConnected) s.trigger.focus({ preventScroll: true });
}

function requestClose(value) {                // exit animation, then close
  var s = cur; if (!s || s.closing) return; s.closing = true; s.value = value;
  if (!(parseFloat(getComputedStyle(s.panel).transitionDuration) || 0)) { finish(value); return; }
  s.onEnd = function (e) { if (e && (e.target !== s.panel || e.propertyName !== 'opacity')) return; finish(value); };
  s.panel.addEventListener('transitionend', s.onEnd);
  s.timer = setTimeout(s.onEnd, 320);
  s.dlg.setAttribute('data-closing', '');
}

document.addEventListener('keydown', function (e) {   // one keyboard owner, every path
  if (!cur || e.isComposing) return;
  if (e.key === 'Escape' || e.key === 'Esc') { e.preventDefault(); requestClose('cancel'); }
  else if (e.key === 'Tab') { e.preventDefault(); moveFocus(e.shiftKey ? -1 : 1); }
}, true);

// per dialog: backdrop rule by role
dlg.addEventListener('pointerdown', function (e) { downOnFrame = e.target === dlg; });
dlg.addEventListener('mousedown', function (e) { downOnFrame = e.target === dlg; if (downOnFrame) e.preventDefault(); });
dlg.addEventListener('click', function (e) {
  if (e.target !== dlg || !downOnFrame || !cur || cur.dlg !== dlg) return;
  if (dlg.getAttribute('data-kind') === 'alert') nudge(cur.panel);   // alertdialog: never dismiss
  else requestClose('dismiss');
});
dlg.addEventListener('cancel', function (e) { e.preventDefault(); if (cur && cur.dlg === dlg) requestClose('cancel'); });
dlg.addEventListener('close', function () { if (cur && cur.dlg === dlg) finish(dlg.returnValue || 'cancel'); });
```

```css
.dlg { position: fixed; inset: 0; width: 100%; height: 100%; max-width: none; max-height: none; margin: 0; border: 0;
       padding: max(16px, env(safe-area-inset-top)) max(16px, env(safe-area-inset-right))
                max(16px, env(safe-area-inset-bottom)) max(16px, env(safe-area-inset-left));
       background: var(--scrim); overflow: auto; overscroll-behavior: contain; z-index: 1000; }
.dlg:not([open]) { display: none; }   .dlg[open] { display: block; }   .dlg::backdrop { background: transparent; }
@media (prefers-reduced-motion: no-preference) {
  .dlg { transition: opacity var(--dur-in) var(--ease-out); }
  .dlg__panel { transition: opacity var(--dur-in) var(--ease-out), transform var(--dur-in) var(--ease-out); }
  .dlg[data-closing], .dlg[data-closing] .dlg__panel { opacity: 0; transition-duration: var(--dur-out); transition-timing-function: var(--ease-in); }
  .dlg[data-closing] .dlg__panel { transform: translateY(8px) scale(.98); }
  @starting-style { .dlg[open] { opacity: 0; } .dlg[open] .dlg__panel { opacity: 0; transform: translateY(16px) scale(.98); } }
}
@media (prefers-reduced-motion: reduce) { .dlg, .dlg__panel { transition: none; animation: none; } }
```

Not covered by the recipe (by design): stacked dialogs (needs a ref-counted lock and a layer stack, `react-aria.md` recipe 3), `<form method="dialog">` result channel (works on the native path only; the recipe uses `data-close="value"` so both paths report the same value), Android back wiring, a container scroller lock. Tested only in the JARVIS harness (Playwright Chromium + WebKit, normal and `--floor`); **not run on an iOS 15 device**.

## Per surface

| Surface | Use | Settings that matter |
|---|---|---|
| **Alt. Ego production** (Capacitor, iOS 15.0 floor, vanilla) | The recipe as is, or Zag vanilla `@zag-js/dialog` if the app already vendors Zag for menus/comboboxes (`ark-zag.md` ADOPT verdict; ~21 KB gz with the adapter). Do not run both, and do not mix with `wa-dialog`: one dialog engine per app (`web-awesome.md`). | Wire Android back to `requestClose('cancel')`. Lock `<main id="app">` instead of `<body>` if that is the scroller. Raise the floor to iOS 15.4 and the whole fallback branch (aria-hidden, overlay CSS) can go; 17.5 makes the enter animation real. |
| **Next.js production** (Auctus portal, PropSignal, WSO) | shadcn `Dialog` / `AlertDialog`, on Base UI (shadcn default since July 2026, `shadcn.md`) or Radix in existing Radix code. | Base UI: keep `modal` true, `disablePointerDismissal` on confirm-style dialogs, `initialFocus` → the Cancel button ref in destructive confirms, render `Dialog.Close` inside the popup. Radix: `onOpenAutoFocus` to choose initial focus; keep every `@radix-ui/*` on one version. Wrap in a client component. |
| **One-file tools / cockpits** | Native `<dialog>.showModal()` alone (desktop evergreen): `closedby="any"` for light dismiss where Chrome 134+ is enough, `<form method="dialog">` for results. Add the recipe's explicit focus return (Safari) and the `[data-closing]` exit if you animate. | z-index ladder from `linear.md` for anything not in the top layer (command menu 650 under dialog 700). |
| **Prototypes** (React + Tailwind v4 + Motion) | shadcn Dialog, or Headless UI `Dialog` with `role="alertdialog"` for confirms (`headless-ui.md`). Animate with Motion only if the exit needs a spring; `data-closed`/`data-ending-style` transitions are enough for a fade + 8px. | Remember Headless UI focuses the dialog root by default: set `autoFocus` / `data-autofocus` on the safe button. |
| **Marketing** (Auctus site) | Native `<dialog>` for a lead form or video; keep links working with no JS. | One signature motion at most; same focus-return line. |

## Sources

Fetched this session:
- https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/
- https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/
- https://www.radix-ui.com/primitives/docs/components/alert-dialog
- https://base-ui.com/react/components/alert-dialog

Existing references cited by file name (their own sources are listed in each file): `platform-overlays.md`, `radix.md`, `base-ui.md`, `react-aria.md`, `headless-ui.md`, `ark-zag.md`, `web-awesome.md`, `ionic.md`, `material-3.md`, `carbon.md`, `fluent-2.md`, `linear.md`, `konsta-ui.md`, `mantine.md`, `shadcn.md`, `emil-kowalski-libs.md`; engine facts from `areas/learning/ui-libraries/CONTRACT.md`.

UNVERIFIED in this file (8): Radix AlertDialog overlay-click behavior; Safari's default Tab skipping buttons; WKWebView ignoring `overflow:hidden` for touch scroll; iOS 16px input zoom threshold; `:focus-visible` version on iOS; iOS 26 WKWebView backdrop coverage; the Capacitor 8 back-button API and Android WebView `CloseWatcher` routing; VoiceOver scrub behavior on custom dialogs.
