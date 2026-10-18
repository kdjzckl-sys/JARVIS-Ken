# Pattern: Toast (notifications, snackbar, and the inline-status neighbor)

> Verified 2026-10-18 · APG: https://www.w3.org/WAI/ARIA/apg/patterns/alert/ (APG has **no** toast pattern; alert is the closest, plus WCAG 4.1.3 `role=status`) · recipe: recipes/toast.html (harness status filled in by JARVIS)

A toast is two things glued together: an **announcement** (a live region, read without moving focus) and a **visible, timed, dismissible card** in a landmark you can reach by keyboard. Most bugs come from treating it as one thing. In the recipe they are separate DOM: two persistent live regions, plus a non-live `region` landmark that holds the cards.

## Pick the right pattern

| You need | Use | Why not a toast |
|---|---|---|
| Result of an action the user just took, next to the control ("Saved 14:02", "18 results") | **Inline status**: a `role="status"` element beside the control | Nothing times out, nothing to reach with F8. Magnifier users see it where they are looking. React Aria: "screen zoom users may miss [toasts] entirely". Web Awesome says the same about screen magnifiers. The cheapest correct answer, and the default. |
| Transient confirmation not tied to one spot ("Link copied", "Draft saved" from a shortcut) | **Toast** (polite) | n/a. This is the toast's job. |
| Reversible action with an undo window ("Archived. Undo") | **Toast with one action**. The same undo must also exist somewhere permanent | WCAG 2.2.1 intent: a timed message is fine only if "users are able to identify [the information] through other means". Carbon: "ensure there are alternative routes". Radix requires `altText` on every Action. |
| Error the user must notice and fix ("Couldn't sync") | **Persistent error toast** (`role=alert`, no timer), or inline error at the field | APG alert: "avoid designing alerts that disappear automatically". Carbon error may "block the user from proceeding". |
| A decision is required ("Discard changes?") | **Alertdialog** | Radix: don't use Action "for tasks that need a user response. Use an AlertDialog". |
| Page-level state that loads with the page and stays (trial ending, maintenance) | **Banner / callout** (static, not live) | APG: "screen readers do not inform users of alerts that are present on the page before page load completes." Carbon callouts "cannot be dismissed". |
| History of past notifications | **Notification center** (a list page or panel) | Toasts are ephemeral by definition; they are the alert, the center is the record. |
| Android-native feel, one message at a time | **Snackbar** = a toast with ≤ 1 action and stack size 1 | M3 Android: "Only one snackbar will be shown at a time. Showing a new snackbar will dismiss any previous ones first." |

Rule of thumb: **if you can point at where the user is looking, put the status there. Use a toast only when there's no such spot.**

## The contract

There is no APG toast pattern. The contract below is assembled from the APG alert pattern, WCAG 2.2 SC 4.1.3 and 2.2.1, and the keyboard models Radix, Base UI and React Aria agree on.

**Roles, states, properties**

| Element | Markup | Source |
|---|---|---|
| Polite announcer | `<div role="status" aria-live="polite">`, in the DOM and empty from load | WCAG 4.1.3 recommends ARIA22 (`role=status`) for success/state messages |
| Assertive announcer (errors only) | `<div role="alert" aria-live="assertive">`, in the DOM and empty from load | APG alert: "The widget has a role of alert." 4.1.3 warns against `alert`/`assertive` "on content which is not important and time-sensitive" |
| Region | `<section aria-label="Notifications (F8)" tabindex="-1">`: a named `section` is a `region` landmark | Radix Viewport label default `"Notifications ({hotkey})"`. React Aria and Base UI: the region is a landmark |
| Toast list | `<ol>` of `<li>`, **not live** | Our choice (see Failure modes: double announce) |
| Toast | `<li tabindex="0" aria-labelledby=title aria-describedby=desc>` | Our choice; it lets keyboard users land on and dismiss a toast that has no action |
| Action | `<button>` with visible text, at most one | Carbon: "Each notification allows only one action". Android: singular `setAction` |
| Close | `<button aria-label="Dismiss notification">`, glyph `aria-hidden` | Radix: label icon-only Close buttons. React Aria: place close as a sibling *after* the content "so screen readers announce the content without the close button first" |

**Keyboard**

| Key | Where | Does | Source |
|---|---|---|---|
| `F8` | anywhere | Focus moves to the newest toast (or the empty region). The element that had focus is remembered | Radix Viewport `hotkey` default `["F8"]`. Base UI and React Aria use **F6** landmark cycling instead (see disagreements) |
| `Tab` / `Shift+Tab` | in region | Toast → its action → close → next toast | Radix, Carbon ("the action gets focus first") |
| `Enter` / `Space` | action or close | Runs the action and closes the toast | Radix, Carbon |
| `Escape` | on a toast or inside it | Closes **that** toast | Radix "Esc: on a toast, closes it". Carbon |
| After a close | n/a | Focus goes to the next toast. After the last one, focus returns to where it was before F8 | React Aria, verbatim behavior |

**Focus rules.** A toast **never takes focus on arrival**. 4.1.3 exists so that status messages reach AT "without receiving focus". Carbon admits its actionable notifications "come into focus when triggered", which "can disrupt screen reader and keyboard users". Don't copy that. Focus enters only when the user asks (F8, Tab, a tap).

**Timing (WCAG 2.2.1).** "Any process that happens without user initiation after a set time … is a time limit," and the Understanding doc uses the exact toast case: "the message disappears after 5 seconds" passes only because "users are able to identify the arrival of email through other means". So:
1. Auto-dismiss only what is non-critical **or findable elsewhere**. React Aria says the same thing in its own words: "Only auto-dismiss toasts when the information is not critical, or may be found elsewhere."
2. A toast's action must also live somewhere permanent. A 10 s Undo with no other route fails 2.2.1's "turn off / adjust ×10 / extend with 20 s warning" options.
3. Pause on hover and focus. This helps; it is **not** one of 2.2.1's three options on its own, so rules 1 and 2 still apply.
4. Errors don't time out (APG alert, and APG ties fast-vanishing alerts to failing 2.2.3).

**Why the live region must exist before its content.** A screen reader announces *changes* to a live region it already knows about. A container inserted with its text in one mutation often goes unannounced, because there was no "before" for the AT to diff against. The fetched APG page says only the two ends of this: "Dynamically rendered alerts are automatically announced by most screen readers" and "screen readers do not inform users of alerts that are present on the page before page load completes". The general live-region rule (create first, fill later) is **UNVERIFIED** in this session's fetches: 4.1.3 Understanding doesn't state it. It is widely documented AT behavior; verify with VoiceOver iOS and TalkBack on device. The recipe therefore ships both announcers in the HTML, empty. Each message is appended as a new `<p>` (an addition), which also re-announces an identical repeat.

**Where APG is silent and phones need more.** No F8 on a phone keyboard, so touch screen-reader users rely on the announcement plus the region's swipe-order position: keep the region last in the DOM and the close button reachable. Touch users need swipe-to-dismiss and 48 px targets. Android hardware back should not be consumed by a toast (it is non-modal; nothing to close first). Convention, UNVERIFIED: no source fetched.

## Numbers canon

| Quantity | Sources | We choose | Why |
|---|---|---|---|
| Visible at once | Sonner `VISIBLE_TOASTS_AMOUNT=3` (`emil-kowalski-libs.md`); Base UI `limit` 3; Android snackbar 1 | **3** | Two libraries agree; 1 loses undo windows when toasts arrive fast |
| Over the cap | Sonner `data-visible=false` (opacity 0, pointer-events none); Base UI keeps them mounted as `data-limited` + `inert`; Android dismisses the previous one | **Keep mounted, `visibility:hidden`, timer paused** until it re-enters the visible 3 | A pending Undo is not silently lost; `visibility` works on iOS 15 where `inert` needs 15.5 |
| Default lifetime | Sonner 4000 ms; Radix 5000; Base UI 5000; Web Awesome 5000 (and "5000 ms or longer"); React Aria minimum **5 s**; Carbon example "after five seconds" | **5000 ms** | Five sources say 5 s; React Aria states it as an accessibility floor |
| With an action | Carbon: actionable toasts "should remain on screen until the user dismisses it"; Radix: "use `foreground` type and a longer duration" | **2× = 10 000 ms**, plus the action exists elsewhere | Carbon's persist-forever turns the stack into a backlog; 2× keeps the undo window and still clears |
| Errors | APG: avoid auto-disappearing alerts | **No timer** (`data-duration="none"`) | n/a |
| Resume after pause | none sourced | **≥ 1500 ms left** (our choice) | Otherwise a toast at 200 ms remaining vanishes the instant the pointer leaves |
| Stack gap / lift | Sonner `GAP=14` | **14 px** | n/a |
| Depth scale | Sonner −0.05 per older toast | **1, 0.95, 0.90** | n/a |
| Width | Sonner `TOAST_WIDTH=356`; Web Awesome `--width` 28rem | **max 356 px**, full width minus gutters on phones | n/a |
| Edge offset | Sonner `VIEWPORT_OFFSET` 24 px, `MOBILE_VIEWPORT_OFFSET` 16 px | **16 px + `env(safe-area-inset-*)`** | Alt. Ego is phone-first |
| Enter / move duration | Sonner 400 ms; React Aria example 400 ms slide; Carbon `moderate-02` **240 ms** "expansion, toast" (`carbon.md`); harness cap 300 ms | **240 ms**, `cubic-bezier(0.2,0,0,1)` (M3 standard, `material-3.md`) | Carbon names this exact use |
| Exit | Sonner front `translateY(±100%)`, collapsed non-front `translateY(40%)` (transform 500, opacity 200); swipe-out 200 ms ease-out; `TIME_BEFORE_UNMOUNT=200` | **front 100%, others 40%, fade 240 ms, unmount at 320 ms** | n/a |
| Reduced motion | Sonner: `transition: none !important; animation: none !important` (kills opacity too) | **opacity 120 ms linear; no movement** | `emil-kowalski-libs.md`: "keep short opacity fades" |
| Swipe distance | Sonner `SWIPE_THRESHOLD=45`; Radix `swipeThreshold` 50 | **45 px** | n/a |
| Swipe velocity | Sonner 0.11 px/ms over the whole gesture | **0.11** | n/a |
| Off-axis drag | Sonner `1 / (1.5 + |d|/20)` dampening | same | Rubber band, not a wall |
| Swipe directions | Radix `right`; Base UI `['down','right']`; Sonner derives from position | **down + left + right** (bottom stack) | Down = back toward the edge; sideways is what Android users try |
| Axis lock | none sourced | **6 px** (our choice) | n/a |
| Hotkey | Radix F8; Base UI / React Aria F6 | **F8** | See disagreements |
| Layer | Sonner `z-index: 999999999`; Web Awesome "top layer" | **top layer** via `popover="manual"`; fallback `z-index: 2147483000` | n/a |
| Targets | Contract | **48 × 48** action and close | n/a |
| Announcement prune | none sourced | **7 s, keep last 3** (our choice) | Stale sr-only text stops cluttering virtual-cursor reading |

## How the best libraries do it

| Library | Announce | Region / hotkey | Overflow | Pause | Swipe | Actions | Gets right | Gets wrong (for us) |
|---|---|---|---|---|---|---|---|---|
| **Sonner 2.0.8** (MIT, `emil-kowalski-libs.md`) | `aria-live` on the toaster list (our reference recipe mirrors this) | `section aria-label`. Hotkey: UNVERIFIED (not in fetched source) | `data-visible=false` | hover/interaction + `visibilitychange` | distance 45 or velocity 0.11, dampened off-axis, `::before` swipe filler | 1 action + cancel | Stack math, interruptible transitions, gap filler | Reduced motion kills even opacity; a live list re-reads button labels |
| **Radix Toast** | separate announcer, `announcerContainer` default `document.body`; `type` foreground (immediate) / background (next graceful opportunity) | Viewport, **F8**, label `"Notifications ({hotkey})"` | none stated | "hover, focus and window blur" | `swipeDirection` right, threshold 50; `--radix-toast-swipe-move-x/y`, `--…-end-x/y`, `data-swipe` | Action requires `altText` | Announcer split, keyboard table, altText discipline | Default label prop `"Notification"` is required boilerplate |
| **Base UI Toast** | `priority` low (polite, default) / high (urgent; uses title+description strings) | Viewport landmark, **F6** | `limit` 3; extras stay mounted, `data-limited` + `inert` | not stated on the fetched page (expands on hover/focus) | `['down','right']`; `--toast-swipe-movement-x/y` | `actionProps` | `limit` semantics, `--toast-index`, `--toast-offset-y`, `--toast-frontmost-height`, promise API, `id` upsert restarts timer | n/a |
| **React Aria Toast** | not described on the fetched page | ToastRegion landmark; **F6 / Shift+F6** | not stated (`maxVisibleToasts` absent from fetched page) | focus or hover | none | allowed | Focus-after-close rule, **5 s minimum**, close button after content, `startViewTransition` with fallback | View Transitions need iOS 18 (`platform-motion.md`) |
| **Web Awesome 3.x** `<wa-toast>` | not specified on the page | top layer, `placement` default `top-end` | not stated | hover, or focus on the close button; "timer restarts" on leave | none | free-form | Top layer, `duration` 5000 (0 = sticky), "make any toast action available elsewhere" | Restart (not resume) on leave; `allowHtml` is an XSS footgun |
| **Carbon** | page doesn't mention roles | top-right, newest on top, `$spacing-03` gap | n/a | n/a | n/a | one action; actionable persists | Inline vs toast vs callout taxonomy; four statuses | Toasts persist by default, and actionable ones grab focus |
| **M3 / Android Snackbar** | "automatically provided to accessibility services" | anchored to bottom; `setAnchorView` above a FAB or `BottomNavigationView` | **1 at a time** | n/a | swipe (needs CoordinatorLayout) | singular action; action click dismisses | Sits above bottom nav | m3.material.io guidelines page rendered empty: the 4–10 s timing is UNVERIFIED |
| **Fluent 2** | n/a | n/a | n/a | n/a | n/a | n/a | n/a | `fluent-2.md` has no Toast data. UNVERIFIED, not fetched |

**Where they disagree, and our side:**
- **F8 vs F6.** Radix binds F8 to the toaster. Base UI and React Aria fold toasts into F6 landmark cycling. We take **F8**: one key that always means "the notifications". F6 is also the browser's own focus-cycling key in Chrome and Firefox (address bar ↔ page), so in-page F6 handling competes with the UA. That conflict claim is UNVERIFIED this session. A one-file cockpit that already does F6 landmark cycling can add the region to that cycle too.
- **One announcer or many.** Sonner's live list re-reads its buttons ("Undo, Dismiss notification"). Radix and Base UI announce strings through a separate channel. We separate, with polite for everything except errors. Base UI's "high" priority equals our `role=alert` path.
- **Over-cap toasts.** Android drops the old one. Sonner and Base UI keep it mounted and hidden. We keep it, and we **also pause its timer** so it gets its full time once visible again (Sonner's timer handling for hidden toasts is UNVERIFIED).
- **Actions.** Carbon persists, Radix demands altText, React Aria says auto-dismiss only non-critical info. We double the time *and* require a permanent second route. The toast is the shortcut, never the only door.
- **Pause then resume.** Web Awesome restarts the timer, Sonner/Radix resume (remaining-time bookkeeping in `emil-kowalski-libs.md`). We resume with a 1.5 s floor.

## Phone specifics

- **Safe areas.** Offsets are `16px + env(safe-area-inset-*)` on all three edges. On Android WebView < 140 the insets read 0 px (CONTRACT / `webview-ui`), and the 16 px floor keeps toasts off the gesture bar anyway.
- **Bottom navigation.** Sit above the tab bar, not over it (Android's `setAnchorView` exists for exactly this). In Alt. Ego, set `bottom: calc(var(--tabbar-h) + 16px + env(safe-area-inset-bottom))`.
- **Soft keyboard.** A `position: fixed; bottom` toast in WKWebView can end up behind the keyboard while an input is focused. Mitigations: move the stack to `top` while `visualViewport.height` is shrunk, or offset by `innerHeight - visualViewport.height`. UNVERIFIED on device; test with the `webview-ui` skill.
- **`touch-action: none`** on toasts (Sonner does the same) means a scroll that starts on a toast does not scroll the page. That's acceptable at 356 px wide. Don't make the region full-screen.
- **VoiceOver / TalkBack.** They hear the announcement; they cannot press F8. The region is last in the DOM, so a right-swipe through the page ends on the toasts. Each toast is one focusable `li` with an `aria-labelledby` name, so it reads as one stop, then Undo, then Dismiss. Whether VoiceOver iOS reads appended `<p>` additions in a `role=status` with `aria-atomic=false` without re-reading older siblings is UNVERIFIED. Test on device.
- **Android back.** Don't intercept it for toasts.
- **48 px.** Action and close are both 48×48. Collapsed cards hide their content (`opacity:0`, `pointer-events:none`), so no undersized scaled button is ever hit-testable.
- **Haptics.** None. A toast is not a gesture result (a swipe-dismiss could tick, but there's no web haptics on iOS WKWebView anyway).

## Failure modes

| Bug | Cause | Fix |
|---|---|---|
| First toast never announced | live region created together with its text | Ship empty announcers in the HTML; only append content |
| Same message twice is silent the second time | `textContent` set to an identical string = no change | Append a new node per message (recipe) |
| Everything read twice, plus "Undo, button, Dismiss notification, button" | the visible list is `aria-live` *and* there's an announcer | Exactly one live channel; the visible list is a plain landmark |
| Toast steals focus | `focus()` on insert (Carbon's actionable behavior) | Never. F8/Tab only (4.1.3 "without receiving focus") |
| Undo gone before a slow reader reaches it | 4 s lifetime, pause only on hover | 2× lifetime for actions, pause on focus-within and hidden page, a permanent second route (2.2.1) |
| Toast expires while the tab is in the background | timers keep running | `visibilitychange` → pause (Sonner, Radix "window blur") |
| Hover flickers between expanded cards | 14 px gap leaves the hit area | `::after` gap filler `height: calc(var(--gap) + 1px)` (Sonner) |
| Focus dumped to `<body>` after Escape | focused toast removed first | Lay out first, then move focus to the next toast, else to the pre-F8 element (React Aria), *then* remove |
| Escape closes the dialog under the toast too | event bubbles | `stopPropagation()` in the region's Escape handler |
| Toaster hidden behind / inert under a modal `<dialog>` | `showModal()` inerts everything outside the dialog, and a later top-layer entry stacks above the toaster | When a modal opens, `hidePopover()`/`showPopover()` the region to re-stack it, and append announcements to a live region **inside** the dialog. Whether a manual popover outside a modal stays interactive is UNVERIFIED |
| Stack looks frozen / toasts snap | keyframe animations (not interruptible) | CSS transitions on `transform`/`opacity` only (Sonner, Emil) |
| A tap on "Undo" dismisses by swipe | drag starts on a button | Ignore `pointerdown` on `button`. Lock axis after 6 px |
| Region invisible on old iOS or under `--floor` | `popover` attribute in markup; a UA `[popover]` rule hides it when methods are missing | Add `popover="manual"` from JS only after `'showPopover' in HTMLElement.prototype` |
| Stored XSS via toast text | `innerHTML` / Web Awesome `allowHtml` | `textContent` only |
| Toasts under the home indicator / tab bar | no safe-area / anchor offset | Offsets above |
| Scaled stacked buttons < 48 px | `scale(0.9)` on a card with live buttons | Hide stacked content (`opacity:0; pointer-events:none`); Sonner does the same on `> *` |

## The recipe

`recipes/toast.html` is the source of truth (vanilla, no network, `--w-accent`, dark, 48 px, reduced motion, forced-colors).

**Feature ladder**

| Step | Test | Path | Alt. Ego verdict vs iOS 15.0 |
|---|---|---|---|
| Top layer | `'showPopover' in HTMLElement.prototype` | region gets `popover="manual"` + `showPopover()` once | Popover API iOS 17 (`platform-overlays.md`): **ships with fallback** |
| Fallback layer | otherwise | `position: fixed; z-index: 2147483000` | ships as-is |
| Enter motion | n/a | double `requestAnimationFrame` then `data-mounted` (`@starting-style` would need iOS 17.5) | ships as-is |
| Exit motion | n/a | `data-removed` + transition, unmount on a 320 ms timeout (no `display` transition, which needs iOS 18) | ships as-is |
| Focus ring | `@supports not selector(:focus-visible)` → `:focus` | `:focus-visible` engine version UNVERIFIED this session (`platform-overlays.md` lists it as usable at the 15.0 floor) | ships with fallback |
| Over-cap hiding | n/a | `visibility: hidden`, not `inert` (iOS 15.5) | ships as-is |
| Pointer Events, `setPointerCapture`, `visibilitychange`, `env()` | used unguarded (capture wrapped in try) | n/a | iOS versions UNVERIFIED (BCD not fetched this run). Believed below 15.0; verify `api/PointerEvent.json`, `api/Element.json#setPointerCapture`, `api/Document.json#visibilitychange_event` |

Harness `--floor` removes the Popover API, so the fallback path runs the same test plan. Nothing else in the recipe is in the floor shim's list.

**Test plan proves** (24 steps, waits ≤ 600 ms): a 0.8 s Copy toast inserts (count 1) and **expires** (count 0 after 1000 ms of waits). Save inserts (count 1), the `role=status` text contains "Draft saved", and the Save toast's `data-duration` is `10000` (action ×2). Three more Saves leave **3** `data-visible=true` and 4 live. F8 puts focus inside the region and flips `data-paused="true"` (pause on focus-within). Escape takes live to 3. Tab lands on the front toast's Undo, Enter writes "Undone" to the output, and live drops to 2. **Not harness-tested**: pause on hover (no hover step), pause on `visibilitychange` (headless page is always visible), swipe (no pointer-drag step), reduced-motion visuals beyond "no errors". Check those by hand.

**Key code** (excerpt; the HTML file has the complete version):

```html
<div class="sr-only" id="toast-status" role="status" aria-live="polite" aria-atomic="false"></div>
<div class="sr-only" id="toast-alert"  role="alert"  aria-live="assertive" aria-atomic="false"></div>
<section class="toaster" aria-label="Notifications (F8)" tabindex="-1" data-duration="5000">
  <ol class="toaster__list"></ol>
</section>
```
```js
const VISIBLE = 3, GAP = 14, SCALE_STEP = 0.05, SWIPE_PX = 45, SWIPE_V = 0.11;
if ('showPopover' in HTMLElement.prototype) {          // top layer when available
  region.setAttribute('popover', 'manual');
  try { region.showPopover(); } catch (e) { region.removeAttribute('popover'); }
}
function announce(text, assertive) {                    // containers pre-exist; content is appended
  const host = assertive ? alertLive : statusLive, p = document.createElement('p');
  p.textContent = text; host.appendChild(p);
  while (host.childElementCount > 3) host.firstElementChild.remove();
  setTimeout(() => p.remove(), 7000);
}
function sync() {                                       // one pause switch for every reason
  const paused = hovered || focusInside || swiping || document.hidden;
  region.dataset.paused = String(paused);
  live.forEach((t, i) => (paused || i >= VISIBLE) ? stop(t) : run(t));
}
function layout() {                                     // Sonner stack math via custom properties
  const expanded = hovered || focusInside, frontH = live.length ? live[0].h : 0;
  let offset = 0;
  live.forEach((t, i) => {
    const s = t.el.style, k = Math.min(i, VISIBLE - 1);
    t.el.dataset.visible = String(i < VISIBLE);
    t.el.toggleAttribute('data-peek', !expanded && i > 0);   // stacked: content hidden
    if (t.mounted) {
      s.setProperty('--ty', (expanded ? -offset : -k * GAP) + 'px');
      s.setProperty('--s', expanded ? '1' : String(1 - k * SCALE_STEP));
      s.setProperty('--h', (expanded || i === 0 ? t.h : frontH) + 'px');
    }
    if (i < VISIBLE) offset += t.h + GAP;
  });
}
// duration: explicit ?? (error ? Infinity : action ? BASE * 2 : BASE)
function dismiss(t, reason, dir) {
  const idx = live.indexOf(t), hadFocus = t.el.contains(document.activeElement);
  t.removed = true; stop(t); live.splice(idx, 1);
  t.el.dataset.removed = reason; t.el.dataset.visible = 'false';
  layout();                                             // next toast becomes visible first ...
  if (hadFocus) {                                       // ... then focus moves (React Aria rule)
    const next = live[Math.min(idx, live.length - 1)];
    next ? next.el.focus() : (lastFocus && lastFocus.isConnected ? lastFocus.focus() : t.el.blur());
  }
  sync(); setTimeout(() => t.el.remove(), reduce() ? 160 : 320);
}
document.addEventListener('keydown', e => {             // F8: into the region
  if (e.key !== 'F8' && e.code !== 'F8') return;
  e.preventDefault();
  if (!region.contains(document.activeElement)) lastFocus = document.activeElement;
  (live[0] ? live[0].el : region).focus();
});
region.addEventListener('keydown', e => {               // Escape: the focused toast
  if (e.key !== 'Escape') return;
  e.preventDefault(); e.stopPropagation();
  const t = byEl.get(e.target.closest('.toast'));
  if (t) dismiss(t, 'escape');
});
// swipe release: dismiss if allowed && (|amount| >= 45 || |amount| / ms > 0.11); else snap back.
// off-axis (up) drag is multiplied by 1 / (1.5 + |d| / 20).
```
```css
.toast {
  transform: translate3d(var(--sx, 0px), calc(var(--ty, 100%) + var(--sy, 0px)), 0) scale(var(--s, 1));
  transform-origin: 50% 0;
  transition: transform 240ms var(--ease), opacity 240ms var(--ease), height 240ms var(--ease), visibility 0s linear 0s;
}
.toast[data-visible="false"], .toast[data-removed] { opacity: 0; visibility: hidden; pointer-events: none;
  transition-delay: 0s, 0s, 0s, 240ms; }        /* fade first, then leave the a11y tree */
.toast[data-peek] .toast__inner { opacity: 0; pointer-events: none; }
.toaster[data-expanded="true"] .toast::after { content: ""; position: absolute; inset: auto 0 100% 0;
  height: calc(var(--gap) + 1px); }              /* Sonner gap filler */
@media (prefers-reduced-motion: reduce) { .toast { transition: opacity 120ms linear, visibility 0s linear 0s; } }
```

**Re-tint.** The type bar and the action text use `--w-accent`. Violet `#9D7FFF` on the `#17161F` toast is ≈ 5.9:1 (computed); cyan `#6FE2FF` and gold `#E8B84B` are lighter and pass by more. The Save button's text on the accent fill is `#0B0B12`. Errors use Carbon's dark `#FF8389` bar, never a world color.

**The inline-status neighbor** (use it first, see "Pick the right pattern"):
```html
<button class="btn btn--accent" type="button" id="save">Save</button>
<span role="status" id="save-status" class="hint"></span>   <!-- empty at load, beside the control -->
<script>
  save.addEventListener('click', async () => {
    await persist();
    document.getElementById('save-status').textContent =
      'Saved ' + new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  });
</script>
```
It needs no timer, no hotkey and no landmark, and it has nothing to miss.

## Per surface

| Surface | Use | Settings that matter |
|---|---|---|
| **Alt. Ego** (vanilla, iOS 15.0 floor, Capacitor) | `recipes/toast.html` as-is: fixed-position path on iOS 15–16, top layer from iOS 17. One toaster per document, mounted at boot | bottom-center above the tab bar; 5 s / 10 s with action / errors sticky; prefer inline status inside world screens; never toast a world switch (that is the view itself). Zag has a toast machine (`ark-zag.md`); not evaluated here. UNVERIFIED |
| **Next.js prod** (shadcn, React 19, Tailwind v4) | **Sonner** through shadcn's `sonner` component (shadcn shipping Sonner as its toast: UNVERIFIED this session); or **Base UI Toast** in apps already on Base UI | Sonner: `<Toaster position="bottom-center" visibleToasts={3} />` (`emil-kowalski-libs.md`), set `duration` ≥ 5000, `closeButton`, style with `unstyled` + `classNames`, and override reduced motion (it kills opacity). Base UI: `limit={3}`, `timeout={5000}`, `priority: 'high'` only for errors, hide `[data-limited]` |
| **One-file tools / cockpits** | Recipe, trimmed: drop swipe, place `top-right` (Carbon, Web Awesome `top-end`), keep F8 + Escape + live regions | Desktop-only, so the top layer is always available; keep the `visibilitychange` pause (cockpits sit in background tabs) |
| **Prototypes** (React + Motion) | Sonner `toast()` / `toast.promise()` | Zero deps, MIT, active (2.0.8, `emil-kowalski-libs.md`) |
| **Marketing** | Almost never. A form result is inline status | n/a |

## Sources

Fetched this session:
- https://www.w3.org/WAI/ARIA/apg/patterns/alert/
- https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html
- https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html
- https://www.radix-ui.com/primitives/docs/components/toast
- https://base-ui.com/react/components/toast
- https://react-aria.adobe.com/Toast (redirected from react-spectrum.adobe.com/react-aria/Toast.html)
- https://raw.githubusercontent.com/material-components/material-components-android/master/docs/components/Snackbar.md
- https://carbondesignsystem.com/components/notification/usage/
- https://webawesome.com/docs/components/toast
- https://raw.githubusercontent.com/emilkowalski/sonner/main/src/styles.css
- https://m3.material.io/components/snackbar/guidelines (rendered empty; nothing cited from it)

Existing references used: `emil-kowalski-libs.md`, `platform-overlays.md`, `platform-motion.md`, `carbon.md`, `material-3.md`, `fluent-2.md` (no toast data), `radix.md` / `base-ui.md` / `react-aria.md` / `web-awesome.md` (no toast sections; docs fetched instead).
