# Pattern: Tooltip (and Toggletip)

> Verified 2026-10-18 · APG: https://www.w3.org/WAI/ARIA/apg/patterns/tooltip/ · recipe: recipes/tooltip.html (harness status filled in by JARVIS)

**The phone answer first.** Touch has no hover. A tooltip on a phone either never appears, or flashes for the length of a press while the finger covers it. React Aria: "Tooltips are not shown on touch screen interactions." Base UI: "tooltips are disabled on touch devices" and "Tooltips alone are not accessible to touch or screen reader users." So **on Alt. Ego a tooltip is almost always the wrong pattern.** Decide what the text is:

- **It is the control's name** (an icon-only button): use `aria-label` on the button, plus a visible text label wherever the layout allows. No tooltip needed on a phone.
- **It is help text** (what a score means, why a field is asked): use a **toggletip**. That is a real `<button>` that discloses a small non-modal bubble on tap, Enter or Space, announced through a `role="status"` region.
- **It has a link or a button in it**: neither. Build a non-modal dialog (popover). APG: "A hover that contains focusable elements can be made using a non-modal dialog."

Tooltips stay correct for **desktop surfaces**: the Next.js apps, one-file tools and cockpits, and icon toolbars where a mouse and keyboard exist.

## 1. Pick the right pattern

| You need | Pattern | Trigger | Role / wiring | Can hold links? | Works on touch? |
|---|---|---|---|---|---|
| Name an icon-only button | `aria-label` (+ optional label tooltip on desktop) | none / hover+focus | `aria-label`; the tooltip is a visual duplicate | no | yes (the label is what matters) |
| Extra description on desktop | **Tooltip** | hover (delayed), keyboard focus (immediate) | `role="tooltip"` + `aria-describedby` on the trigger | **no** | **no** |
| Help text a phone user must reach | **Toggletip** | click / Enter / Space on an "i" button | `<button aria-expanded>` + bubble inside an always-present `role="status"` | no (keep it text) | **yes** |
| A card with actions, or rich preview | Non-modal dialog / popover | click (or Base UI `openOnHover` popover on desktop) | popover + `aria-expanded`, focus can move in | yes | yes |
| Define a term inline | Definition tooltip (Carbon) or toggletip | hover or click | Carbon: separate component | no | only the click variant |
| Error on a field | Inline error text | validation | `aria-describedby` + `aria-invalid` (`platform-forms-input.md`) | n/a | yes |
| Browser `title` attribute | **Don't** | hover only | UA-controlled; out of SC 1.4.13 scope | no | no, and no keyboard access |

Label vs description is the decision people skip. Heydon Pickering's split (fetched): if the tooltip text **is** the name, wire it with `aria-labelledby`. If it is **supplementary**, use `aria-describedby` and give the button its own name. Base UI goes the label way: the trigger "must have an `aria-label` attribute that closely matches the tooltip's content". Fluent v9 makes you choose with a required `relationship="label" | "description"` prop (UNVERIFIED this session; verify at the Fluent Tooltip docs). **Never put the same words in both `aria-label` and the `aria-describedby` target:** the screen reader reads it twice.

## 2. The contract

From the APG tooltip page. APG's own banner: "This design pattern is work in progress; it does not yet have task force consensus." So the WCAG SC is the harder constraint.

**Roles, states, properties (APG)**
- The tooltip container has `role="tooltip"`.
- The trigger references it with `aria-describedby`.
- "Tooltip widgets do not receive focus." Focus stays on the trigger the whole time.

**Keyboard (APG)**

| Key / event | Behavior |
|---|---|
| Focus on trigger | Shows the tooltip. APG: "on keyboard focus". We show it **immediately**, as Radix ("Tab: Opens/closes the tooltip without delay") and React Aria ("instantly on focus") do. |
| Escape | "Dismisses the Tooltip." Focus does not move. |
| Blur | If it opened on focus, "it is dismissed when it no longer has focus (onBlur)". |
| Mouse | Appears "after a small delay" (APG gives no number); "it remains open as long as the cursor is over the trigger or the tooltip". |
| Enter / Space on trigger | Radix: "If open, closes the tooltip without delay." The button's own action runs. |

**WCAG 2.2 SC 1.4.13 Content on Hover or Focus (AA)**, verbatim:
- **Dismissible:** "A mechanism is available to dismiss the additional content without moving pointer hover or keyboard focus", unless it "communicates an input error or does not obscure or replace other content". The Understanding page names Escape as the expected mechanism.
- **Hoverable:** "If pointer hover can trigger the additional content, then the pointer can be moved over the additional content without the additional content disappearing." Failing this is **F95**.
- **Persistent:** "The additional content remains visible until the hover or focus trigger is removed, the user dismisses it, or its information is no longer valid." So no auto-hide timer.
- Exception: UA-controlled content such as the `title` attribute is out of scope.

**Toggletip contract** (Carbon + Inclusive Components; APG has no toggletip page)
- Carbon: "A toggletip is used on click or enter when you must expose interactive elements". It uses the disclosure pattern, so `aria-expanded` on the button.
- Inclusive Components: the bubble goes into an empty `role="status"` span that exists before the click, so the inserted text is announced. Close on Escape and on a click outside. Do **not** reference the bubble with `aria-describedby`: that "makes the subject button non-functional to screen reader users" because they hear the content before pressing.
- **Where we disagree with Carbon.** Carbon allows interactive elements in a toggletip. We don't: a live region reads text, and a link inside it is awkward to reach. If the bubble needs a link, build a non-modal popover with focus management (`patterns/menu.md` ladder).

**Where APG is silent and phones need more**
- Touch: APG and the WCAG Understanding page don't mention it at all. Treat "no hover" as a hard platform fact. Never open on `pointerType === 'touch'`.
- Screen-reader swipe order: VoiceOver and TalkBack don't fire focus/hover in a way that paints tooltips. The description must reach them via a **static** `aria-describedby` (accessible-description computation reads hidden referenced content). The toggletip bubble must sit **right after its button in the DOM**, so the next swipe lands on it.
- Android hardware back: closes nothing by default. A toggletip is non-modal, so leaving it open is acceptable. If you want back to close it, handle Capacitor's `backButton` (see §5).

## 3. Numbers canon

| Number | Sources (fetched today unless a file is named) | Our value | Why |
|---|---|---|---|
| Hover open delay | Radix `delayDuration` **700** · Base UI Trigger `delay` **600** · Zag `openDelay` **400** · Web Awesome `show-delay` **150** · React Aria: "warmup" delay, number not on the page (UNVERIFIED) | **600 ms** | The two React-headless leaders bracket 600-700. 150 fires on every mouse pass across a toolbar. |
| Warm-up skip window | Radix `skipDelayDuration` **300** · Base UI Provider `timeout` **400** · Zag: instant while another is visible, no window | **300 ms** | Moving along a toolbar should feel instant; 300 matches Radix. |
| Close delay (grace) | Base UI `closeDelay` **0** · Zag `closeDelay` **150** · Web Awesome `hide-delay` **0** | **150 ms** + gap bridge | 0 needs a safe polygon (Floating UI `safePolygon`, `floating-ui.md`) to stay hoverable. 150 plus an 8px invisible bridge gets the same result in 4 lines. |
| Keyboard focus delay | Radix "without delay" · React Aria "instantly on focus" | **0** | APG + both libraries. |
| Gap trigger to tooltip | Radix `sideOffset` 0 · Base UI `sideOffset` 0 · React Aria `offset` 0 (its Tailwind example uses 10) · Web Awesome `distance` **8** | **8px** | Clears the 2px focus ring + 2px offset with room left. |
| Viewport padding | Radix `collisionPadding` 0 · Base UI 5 · React Aria `containerPadding` **12** | **8px** | Matches the menu recipe (`patterns/menu.md`). |
| Default side | Radix top · Base UI top · React Aria top · Web Awesome top · **Zag bottom** | tooltip **top**, toggletip **bottom** | The tooltip shouldn't cover the content under the cursor. The toggletip reads like the next line of text. |
| Max width | Web Awesome `--max-width` token (value not read) · Carbon page gives none | **280px**, clamped to `100vw - 16px` | One or two lines at 14px. Longer means it's a toggletip or a popover. |
| Text | none fetched | 14px / 1.4 (toggletip 15px) | Readable at phone zoom 100%. |
| Enter motion | Fluent `durationFaster` 100 / `durationFast` 150 (`fluent-2.md`) · M3 short2 100 / short3 150 (`material-3.md`) | **120 ms** fade + 2px rise; none on exit; none under reduced motion | Short enough not to delay reading. The harness settles ≤ 400 ms. |
| Z-index (fallback path only) | Linear ladder: popover 600, dialog 700, toasts 800, **tooltip 1100** (`linear.md`) | **1100** | Tooltips sit above everything except context menus. In the popover path the top layer makes z-index moot. |
| Hit target of the "i" button | CONTRACT 48px rule | **48×48**, 22px visible glyph | Visible size and hit size are different numbers. |

M3 plain vs rich tooltip timings (rich tooltips persist and can carry an action; long-press on mobile) are UNVERIFIED: m3.material.io rendered empty to the fetcher. Verify via the Compose `TooltipDefaults` source.

## 4. How the best libraries do it

| Library | Tooltip | Delay / warm-up | Touch | Focus | Escape | Hoverable | Notable |
|---|---|---|---|---|---|---|---|
| **Radix** | `Tooltip.Provider/Root/Trigger/Content` | 700 / skip 300 via Provider | not documented | opens "without delay" on Tab | closes; `onEscapeKeyDown` | yes; `disableHoverableContent` opts out | CSS vars `--radix-tooltip-content-transform-origin`, `--radix-tooltip-trigger-width`. Space/Enter close it. Whether the trigger has `aria-describedby` only while open: UNVERIFIED. |
| **Base UI** | `Tooltip.Provider/Root/Trigger/Positioner/Popup` | Trigger `delay` 600, `closeDelay` 0; Provider `timeout` 400 | "disabled on touch devices" | yes | yes | yes (`disableHoverablePopup` false) | Label semantics: trigger's `aria-label` should match the content. Recommends a Popover with `openOnHover` for info icons. `closeOnClick` true. `collisionPadding` 5. |
| **React Aria** | `TooltipTrigger` + `Tooltip` | warm-up on hover, then others show "immediately"; cooldown restarts it | "not shown on touch screen interactions" | "instantly on focus" | UNVERIFIED (not on the page) | UNVERIFIED | `placement` top, `offset` 0, `shouldFlip` true, `containerPadding` 12. Doesn't wait for the double-tap click delay (`react-aria.md`). |
| **Headless UI** | **none** | n/a | n/a | n/a | n/a | n/a | `headless-ui.md`: "No Toast, Tooltip, Slider, Drawer, or DatePicker." |
| **Ark / Zag** | `@zag-js/tooltip` machine, runs vanilla | `openDelay` 400, `closeDelay` 150; a second tooltip opens with no delay while one is visible (global store) | no `pointerType` check in the machine (touch not special-cased) | no focus open handler in the machine file; may be wired in `tooltip.connect.ts` (UNVERIFIED) | `closeOnEscape` true, document capture listener with `stopPropagation()` | `interactive` false by default | `closeOnScroll` true, `closeOnClick`/`closeOnPointerDown` true, `placement` bottom. Positions with `@floating-ui/dom` via `@zag-js/popper` (`floating-ui.md`). |
| **Web Awesome** | `<wa-tooltip for="id">` | `show-delay` 150, `hide-delay` 0 | the page says "taps", no detail | `trigger="hover focus"` default | light dismiss on Escape, target press, outside click | not documented | `placement` top, `distance` 8, `skidding` 0. Shadow DOM; cross-root ARIA limits (`web-awesome.md`). |
| **Carbon** | tooltip embedded in components; definition tooltip; **toggletip** | not on the usage page | not covered | Tab reveals | Esc dismisses | n/a | "Do not include interactive elements within a tooltip." Toggletip = disclosure, click or Enter, for interactive content. `auto` placement. |
| **Material 3** | plain + rich tooltips | UNVERIFIED (page didn't render) | long-press (UNVERIFIED) | UNVERIFIED | UNVERIFIED | rich persists (UNVERIFIED) | Rich tooltip = M3's toggletip-ish surface, may hold an action (UNVERIFIED). |
| **Fluent 2** | `Tooltip` with `relationship` | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | Durations from `fluent-2.md`. `shadow16` for flyouts. |
| **Pico** | `data-tooltip` CSS-only (`pico.md`) | none | none | CSS `:focus` only | **none, so it fails 1.4.13 Dismissible** | CSS hover | OK for an internal cockpit KPI hint, not for production. |
| **Platform** | `popover="hint"` | none (no delay) | n/a | n/a | light dismiss | n/a | Chrome 151 / Firefox 153 / **Safari: preview, not shipped** (`platform-overlays.md`). Falls back to `manual`. Not usable on iOS. |

**Where they disagree, and our side**
1. **Delay.** 150 (WA) to 700 (Radix). We take 600 (Base UI). WA's 150 makes toolbars flicker on every pass. 700 feels sluggish when the tooltip is the only label.
2. **Label vs description.** Base UI and Heydon's label case: the tooltip duplicates the name. APG and the brief: description via `aria-describedby`. **We wire description in the recipe and give the button a different `aria-label`**. When your tooltip text equals the name, drop `aria-describedby`, keep `aria-label`, and mark the tooltip `aria-hidden="true"`.
3. **Touch.** Base UI and React Aria turn tooltips off for touch; Zag's machine doesn't special-case it; WA mentions taps. We side with Base UI / React Aria: `pointerType !== 'mouse'` never opens, and focus that follows a `pointerdown` never opens.
4. **Hoverable by default.** Radix and Base UI yes; Zag `interactive: false`. SC 1.4.13 requires hoverable, so it's **on**.
5. **Toggletip `aria-expanded`.** Carbon (disclosure) yes. Heydon: "not a toggle button". We follow Carbon and the brief: `aria-expanded` tells a screen-reader user a second press closes it.

## 5. Phone specifics

- **No hover, period.** iOS WebKit fires compatibility `mouseover`/`mouseenter` on the first tap. If a mouseover handler changes visible content, iOS may swallow that tap's click, so the user needs a second tap (UNVERIFIED this session; Apple's Safari Web Content Guide "handling events" section would verify). The recipe listens only to **pointer events** and checks `pointerType === 'mouse'` (Pointer Events: Safari 13, `platform-forms-input.md`). Style hover only inside `@media (hover: hover)` so iOS doesn't leave a "sticky hover" after a tap.
- **Chromium focuses a button on tap, WebKit doesn't** (CONTRACT engine facts). A plain `focus → show` handler therefore flashes the tooltip on Android taps but not iOS taps. The recipe tracks input modality (`keydown` → keyboard, `pointerdown` → pointer, both capture phase) and shows on focus only for keyboard.
- **VoiceOver / TalkBack** get the description from the static `aria-describedby` even though nothing paints. The toggletip is announced through `role="status"` (polite). Swipe order reaches the bubble right after its button because the bubble follows it in the DOM, even when it renders in the top layer.
- **Hardware keyboard on iPad / Android:** keyboard focus shows tooltips, so the desktop rules still apply.
- **Android back (Capacitor):** a toggletip is non-modal; leaving it open on back is acceptable. To close it, register `App.addListener('backButton', …)` from `@capacitor/app`, close the bubble if open, else fall through to history back (listener API UNVERIFIED this session).
- **48px.** The "i" glyph is 22px, its button is 48×48. Never shrink the hit area to the glyph.
- **Safe areas.** The JS fallback clamps to the layout viewport with 8px padding. Near a notch, use `env(safe-area-inset-*)` in the clamp (left as-is in the recipe; a bubble at the very top edge is rare for a bottom-placed toggletip).
- **Engine verdict for Alt. Ego (iOS 15.0 floor): ships with fallback.** Popover API is iOS 17 (`platform-overlays.md`), so 15.x-16.x use `[hidden]` + `position: fixed` + z-index. Anchor positioning (`anchor-name`, `position-area`) is iOS 26, so everything below 26 uses JS flip + clamp. `:focus-visible` is iOS 15.4 (`systems/ios-floor.md`), so the focus ring uses the `:focus` / `:focus:not(:focus-visible)` pair.

## 6. Failure modes

| Bug | Why it happens | Fix |
|---|---|---|
| Icon button is announced as just "button" on a phone | The tooltip was the only name, and it never renders on touch | `aria-label` on the button, always. The tooltip is extra. |
| Name read twice ("Share, button, Share") | Same text in `aria-label` and the `aria-describedby` target | Different words, or label-only (`aria-hidden` tooltip). |
| Touch SR users never hear the description | `aria-describedby` is added only while open | Keep it static; hidden referenced content still computes. |
| Tooltip flashes on Android tap | Chromium focuses the button on tap; focus handler shows | Modality tracking; show on focus only after a keydown. |
| Tooltip vanishes when the user moves toward it (F95) | `pointer-events: none` on the tooltip, or a gap with no grace | Hoverable: 150 ms grace plus an invisible `::before` bridge the size of the gap; keep `overflow: visible` (UA `[popover]` is `overflow: auto` and clips it). |
| Escape closes the whole dialog/sheet behind the tooltip | Escape propagates to the dialog's cancel | One document handler that closes the **topmost** transient only and calls `preventDefault()`. Zag uses capture + `stopPropagation()`. |
| Escape moves focus | Calling `.focus()` somewhere or blurring | Tooltip Escape never touches focus (1.4.13 "without moving … keyboard focus"). |
| Tooltip reopens right after Escape | The next `pointermove` or focus re-shows it | Suppress until blur or pointer leave. |
| Opening a tooltip closes the open menu | It used `popover="auto"`, and auto popovers are single-open (`platform-overlays.md`) | `popover="manual"`; you own dismissal anyway. |
| Toggletip content never announced | The live region was created or un-hidden at the same moment the text arrived | Region in the DOM from load; insert text on open, empty it on close. Heydon also clears and re-fills after 100 ms so repeat clicks re-announce. |
| Toggletip wired with `popovertarget` | The platform adds an implicit `aria-details`/`aria-expanded` relationship (`platform-overlays.md`), duplicating yours | Wire it by hand with `showPopover()` from a click handler. |
| Ghost tooltip after the pointer has left | Open timer not cleared on `pointerleave` | Clear `openT` on leave, blur and pointerdown. |
| Tooltip clipped or misplaced on iOS < 17 | `position: fixed` inside a transformed ancestor uses that ancestor as its containing block | Keep the floating node out of transformed/filtered ancestors, or portal it to `<body>` in the fallback path. |
| Link inside a tooltip | Tooltips never take focus, so the link is unreachable (Carbon, Web Awesome, APG) | Toggletip for text; non-modal popover for anything interactive. |
| `title=""` used as the tooltip | Hover-only, no keyboard, no touch, UA-styled | Remove it; it also double-announces with `aria-label` in some screen readers (UNVERIFIED). |

## 7. The recipe

`recipes/tooltip.html` (source of truth). Two icon-only buttons (Share, Save) with description tooltips, plus a "Resonance" score with a 48px "i" toggletip. Dark, `--w-accent` re-tints across the three worlds.

**Feature ladder** (JS-detected, so the `--floor` shim really takes the fallback):

| Axis | Modern | iOS 15.0 path |
|---|---|---|
| Top layer | `'showPopover' in HTMLElement.prototype` → `popover="manual"` added at runtime (iOS 17+) | `[hidden]` toggle + `position: fixed` + `z-index: 1100` |
| Position | `CSS.supports('anchor-name: --a') && CSS.supports('position-area: top')` → `position-area: top` (toggletip `bottom`) + `justify-self: anchor-center` + `position-try-fallbacks: flip-block` (iOS 26+). `anchor-center` support per engine UNVERIFIED (BCD `css/properties/justify-self.json` would verify) | JS: prefer side, flip if no room, center on trigger, clamp to 8px, rAF-throttled, scroll/resize listeners only while open |
| Focus ring | `:focus` + `:focus:not(:focus-visible)` | same pair; the second rule drops out below 15.4 |

**Test plan** (Chromium + WebKit, normal + reduced motion, and `--floor`): Tab from "Edit profile" focuses Share → tooltip visible and `aria-describedby="tip-share"`. Escape → hidden, focus still on Share. Tab → Save's tooltip visible, Share's hidden (one at a time). Shift+Tab → Share's tooltip back (suppression cleared on blur). Enter on the toggletip → bubble visible, `aria-expanded="true"`, the status region contains the text. Escape → hidden, focus on toggle. Enter → open; Space → closed (second activation). Click → open; click outside → closed. The hover delay and warm-up aren't asserted: the harness caps waits at 600 ms and moves the mouse in one jump. They are documented here and in code.

Key code (tooltip core + toggletip; see the file for positioning and world re-tint):

```js
var DELAY = 600, SKIP = 300, CLOSE_GRACE = 150;
var modality = 'keyboard';
document.addEventListener('keydown', function (e) { if (!e.metaKey && !e.ctrlKey && !e.altKey) modality = 'keyboard'; }, true);
document.addEventListener('pointerdown', function () { modality = 'pointer'; }, true);
var group = { current: null, lastClose: -1e9 };          // one tooltip at a time + warm-up

function Tooltip(trigger, tip, i) {
  var api = {}, openT = 0, closeT = 0, isOpen = false, suppressed = false, focused = false, hovering = false;
  var pos = tracker(trigger, tip, 'top');
  layer(tip, '--tt-' + i, trigger);                        // popover="manual" + anchor names when supported
  function show() {
    clearTimeout(openT); clearTimeout(closeT);
    if (isOpen || suppressed) return;
    if (group.current && group.current !== api) group.current.hide();
    isOpen = true; group.current = api; reveal(tip); pos.start();
  }
  function hide() {
    clearTimeout(openT); clearTimeout(closeT);
    if (!isOpen) return;
    isOpen = false; if (group.current === api) group.current = null;
    group.lastClose = now(); conceal(tip); pos.stop();
  }
  function scheduleClose() { clearTimeout(closeT); closeT = setTimeout(function () { if (!focused && !hovering) hide(); }, CLOSE_GRACE); }
  api.hide = hide;
  api.dismiss = function () { suppressed = true; hide(); };     // Escape: stays closed until blur / leave

  trigger.addEventListener('pointerenter', function (e) {
    if (e.pointerType !== 'mouse') return;                        // touch and pen never open it
    hovering = true; clearTimeout(closeT);
    if (isOpen || suppressed) return;
    if (group.current || now() - group.lastClose < SKIP) show();  // warm: instant
    else { clearTimeout(openT); openT = setTimeout(show, DELAY); }
  });
  trigger.addEventListener('pointerleave', function (e) {
    if (e.pointerType !== 'mouse') return;
    hovering = false; clearTimeout(openT); if (!focused) suppressed = false; scheduleClose();
  });
  tip.addEventListener('pointerenter', function () { hovering = true; clearTimeout(closeT); });   // hoverable
  tip.addEventListener('pointerleave', function () { hovering = false; scheduleClose(); });
  trigger.addEventListener('pointerdown', function () { suppressed = true; hide(); });
  trigger.addEventListener('focus', function () { focused = true; if (modality === 'keyboard') show(); });
  trigger.addEventListener('blur', function () { focused = false; suppressed = false; if (!hovering) hide(); });
  return api;
}

// Toggletip: role="status" span exists from load; the bubble inside it is filled on open.
function openToggletip() {
  if (tOpen) return; tOpen = true;
  toggle.setAttribute('aria-expanded', 'true');
  reveal(bubble); bubble.textContent = MESSAGE; tPos.start();
}
function closeToggletip(returnFocus) {
  if (!tOpen) return; tOpen = false;
  toggle.setAttribute('aria-expanded', 'false');
  conceal(bubble); bubble.textContent = ''; tPos.stop();
  if (returnFocus) toggle.focus();                                 // WebKit never focused it on click
}
toggle.addEventListener('click', function () { tOpen ? closeToggletip(false) : openToggletip(); });
toggle.addEventListener('blur', function (e) { if (e.relatedTarget && !bubble.contains(e.relatedTarget)) closeToggletip(false); });
document.addEventListener('pointerdown', function (e) {
  if (tOpen && !toggle.contains(e.target) && !bubble.contains(e.target)) closeToggletip(false);
}, true);

// Escape closes the topmost transient only.
document.addEventListener('keydown', function (e) {
  if (e.key !== 'Escape' && e.key !== 'Esc') return;
  if (group.current) { e.preventDefault(); group.current.dismiss(); return; }   // focus stays put
  if (tOpen) {
    e.preventDefault();
    var ae = document.activeElement;
    closeToggletip(!ae || ae === document.body || ae === toggle || bubble.contains(ae));
  }
});
```

The toggletip inserts its text synchronously. That's fine because each open follows a close that emptied the region, so every open is a fresh insertion. If you ever re-fill an already open bubble, use Heydon's clear-then-100ms-refill.

## 8. Per surface

- **Alt. Ego (Capacitor, iOS 15.0 floor):** **toggletip only.** Copy the toggletip half of the recipe. Icon-only buttons get `aria-label`, and where space allows a visible text label under the icon (tab bars already do). Don't ship the tooltip half to a phone build; it does nothing there except add listeners. If the app ever runs on iPad with a keyboard, the tooltip half works unchanged. Zag's tooltip machine isn't worth adopting here: it doesn't special-case touch, and tooltips aren't the pattern on this surface.
- **Next.js prod (Auctus portal, PropSignal, WSO):** shadcn `Tooltip` (Radix or Base UI underneath). Wrap the app once in the Provider and set `delayDuration={600}` (Radix) or keep Base UI's 600 default. Keep Radix's `skipDelayDuration` 300. Always set `aria-label` on icon-only triggers. Leave `disableHoverableContent` / `disableHoverablePopup` off (1.4.13). For info icons, use shadcn `Popover` (Base UI suggests `openOnHover` on desktop), never Tooltip. Don't mix a raw `popover` element with Radix layers: two dismiss stacks (`platform-overlays.md`).
- **One-file tools / cockpits:** the recipe's tooltip half, desktop only, with `DELAY` dropped to ~400 (Zag's number) for dense keyboard-first tools. Pico's `data-tooltip` is acceptable for a KPI hint in an internal page, knowing it fails Dismissible.
- **Prototypes (React + Tailwind v4 + Motion):** shadcn Tooltip, or `@floating-ui/react` `useHover({ delay, handleClose: safePolygon() })` + `useRole({ role: 'tooltip' })` (`floating-ui.md`) if you're building the primitive yourself. Motion for the 120 ms enter is optional; CSS is enough.
- **Marketing (Auctus site):** no tooltips. Put the words on the page.

## Sources

- https://www.w3.org/WAI/ARIA/apg/patterns/tooltip/
- https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html
- https://www.radix-ui.com/primitives/docs/components/tooltip
- https://react-aria.adobe.com/Tooltip (redirected from react-spectrum.adobe.com/react-aria/Tooltip.html)
- https://base-ui.com/react/components/tooltip
- https://carbondesignsystem.com/components/tooltip/usage/
- https://webawesome.com/docs/components/tooltip
- https://inclusive-components.design/tooltips-toggletips/
- https://raw.githubusercontent.com/chakra-ui/zag/main/packages/machines/tooltip/src/tooltip.machine.ts
- Attempted, no usable content: https://m3.material.io/components/tooltips/guidelines (rendered empty), https://zagjs.com/components/vanilla/tooltip (HTTP 500)
- Existing references cited: `platform-overlays.md`, `floating-ui.md`, `headless-ui.md`, `react-aria.md`, `web-awesome.md`, `pico.md`, `linear.md`, `fluent-2.md`, `material-3.md`, `platform-forms-input.md`, `systems/ios-floor.md`, CONTRACT engine facts
