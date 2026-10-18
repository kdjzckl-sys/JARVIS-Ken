# Platform: native forms and input handling

> Verified 2026-10-18 · sources: MDN browser-compat-data (BCD) `main` per-feature JSON, fetched this session · Alt. Ego floor = iOS 15.0 (WKWebView = Safari 15.0 engine), Android minSdk 24 with evergreen WebView

What the browser gives a phone-first vanilla app in place of a form/input library. Companions: `react-aria.md` (NumberField, DatePicker, `--visual-viewport-height`), `base-ui.md` (OTPField, NumberField, Drawer keyboard inset), `mantine.md` (`@mantine/form` + dates), `pico.md` (`aria-invalid` as the styling API), `ark-zag.md` (Pin Input, Date Input, Color Picker machines). `docs/mobile-shipping-rules.md` has no keyboard rule beyond "keyboard's bottom inset" (line 84); this file is the longer form.

**How to read the table.** BCD source files mark iOS Safari and Android WebView as `"mirror"` when they follow Safari / Chrome Android. Where the source had no explicit iOS value, the iOS column below = the Safari desktop version (iOS Safari ships the same engine version as the matching Safari release). Android WebView mirrors Chrome Android; where Chrome Android differs from desktop Chrome, the WebView column carries the Chrome Android number. Entries with `explicit` were read as explicit iOS/WebView values. Lowest-version-first array entries (prefixes, flags) were not expanded.

## FLOOR TABLE

| Feature | Chrome | Firefox | Safari | iOS Safari | Android WebView | Alt. Ego verdict vs iOS 15.0 |
|---|---|---|---|---|---|---|
| `setCustomValidity()` / `validity` | 4 | 4 | 5 | 4 | mirror (always) | ships as-is |
| `reportValidity()` | 40 | 49 | 10.1 | 10.1 (mirror) | 40 | ships as-is |
| `ValidityState.tooShort` | 40 | 51 | 10 | 10 (mirror; BCD iOS blank) | 67 (explicit) | ships as-is |
| `:user-invalid` / `:user-valid` | 119 | 88 | 16.5 | 16.5 (mirror) | 119 (mirror) | **ships with fallback** (JS `data-touched` + `:invalid`). Blocked until floor >= iOS 16.5 |
| `inputmode` | 66 | 95 | 12.1 | 12.2 (explicit) | 66 (mirror) | ships as-is |
| `enterkeyhint` | 77 | 94 | 13.1 | 13.1 (mirror) | 77 (mirror) | ships as-is |
| `autocomplete="one-time-code"` | 93 (Chrome Android 84) | 109 | 12 | 12 (mirror) | **no** (explicit false) | ships as-is on iOS; **no WebView autofill on Android**, treat paste as the path |
| `autocomplete="new-password"` | 69 | 69 | 10 | 10 (mirror) | 69 (mirror) | ships as-is (form-level; textarea has none) |
| `<input type=date>` | 20 | 57 | 14.1 | 5 (explicit) | 20 (mirror) | ships as-is (iOS wheel picker) |
| `<input type=time>` | 20 | 57 | 14.1 | 5 (explicit) | 20 (mirror) | ships as-is |
| `<input type=month>` | 20 | **no** | **no** | <=11.3 (explicit) | 20 (mirror) | works on iOS and Android only; desktop Safari / Firefox fall back to text. Fine in the app, not on a desktop web build |
| `<input type=color>` | 20 | 29 | 12.1 | 12.1 (mirror) | 20 (mirror) | ships as-is; CSS-color values (`accepts_css_colors`) Chrome **no**, Firefox 143, Safari 18.4 |
| `<datalist>` | 20 | 4 | 12.1 | 12.1 (mirror) | 20 (mirror) | ships as-is for text/email/number/search/tel; Safari date lists from 14.1 |
| `input.showPicker()` | 99 | 101 | 16 | **no** for date/time/color/datalist (explicit) | 99 (mirror) | iOS: do not call it; tap the field |
| `appearance: base-select` (customizable select) | 135 | 149 behind flag | 27 | 27 (mirror) | 135 (mirror) | **blocked until floor >= iOS 27**; native `<select>` stays |
| `::picker(select)` | 135 | no | 27 | 27 (mirror) | 135 | blocked, same |
| `<selectedcontent>` | 135 | no | 27 | 27 (mirror) | 135 | blocked, same |
| `<details name>` (exclusive accordion) | 120 | 130 | 17.2 | 17.2 (mirror) | 120 | **ships with fallback** (JS closes siblings on `toggle`). Blocked until iOS 17.2 |
| `::details-content` | 131 | 143 | 18.4 | 18.4 (mirror) | 131 | blocked: no animated height; use grid-rows or `interpolate-size` fallback (UNVERIFIED, not fetched) |
| `hidden="until-found"` | 102 | 148 | 26.2 (partial) | 26.2 partial (mirror) | 102 | blocked until iOS 26.2; fallback = plain `hidden` + own find UI |
| `<search>` element | 118 | 118 | 17 | 17 (mirror) | 118 | **ships with fallback** (`<div role="search">`) |
| `beforeinput` event | 60 | 87 | 10.1 | 10.1 (mirror) | 60 (mirror) | ships as-is |
| `InputEvent.inputType` | 60 | 66 | 10.1 | 10.1 (mirror) | 60 (mirror) | ships as-is |
| Pointer Events (`PointerEvent`) | 55 | 59 | 13 | 13 (mirror) | 55 (mirror) | ships as-is |
| `touch-action` / `manipulation` | 36 | 52 | 13 | 9.3 (explicit) | 36 (mirror) | ships as-is |
| `touch-action: pan-up/down/left/right` | 55 | **no** | **no** | **no** | 55 | Chromium only: use `pan-x` / `pan-y` (UNVERIFIED version, not fetched) |
| `VisualViewport` (+ `resize`, `scroll`) | 61 (events 62) | 91 | 13 | 13 (mirror) | 61 (mirror) | ships as-is |
| `VisualViewport` `scrollend` | 126 | 150 | **no** | **no** | 126 | do not depend on it |
| `<meta viewport interactive-widget>` | **no** (desktop) / Chrome Android 108 | no (Android 133) | **no** | **no** | 108 (mirror of Chrome Android) | Android-only enhancement; iOS ignores it |
| `viewport-fit=cover` | no desktop / Chrome Android 135 | no (Android 79) | no desktop | 11 (explicit) | 135 (mirror) | ships on iOS; Android WebView insets bug (<140) is in `webview-ui` |
| `navigator.virtualKeyboard` (VirtualKeyboard API) | 94 | **no** | **no** | **no** | 94 (mirror) | **Chromium only. Never the only path.** Android enhancement at best |

Not fetched, therefore UNVERIFIED: `env(keyboard-inset-*)` support versions; the exact Android WebView version for `pan-*`; `interpolate-size`; `field-sizing` (a related Chromium-only auto-grow, not in scope).

## 1. Constraint Validation API (the form-library engine)

**What it is.** `input.validity` (a `ValidityState`: `valueMissing`, `typeMismatch`, `patternMismatch`, `tooShort`, `tooLong`, `rangeUnderflow`, `rangeOverflow`, `stepMismatch`, `badInput`, `customError`, `valid`), `setCustomValidity(msg)` (non-empty = invalid + `customError`; empty string clears), `checkValidity()`, `reportValidity()` (shows the native bubble and focuses the first invalid control). `ValidityState.badInput` is Chrome 25 / Firefox 29 / Safari 7.

**What it replaces.** The rule engine of `@mantine/form` validate functions and Zod `schemaResolver` (`mantine.md`) for single-field rules: required, pattern, min/max, length, type. React Aria and Base UI both mirror it: they expose `isInvalid` and `validationErrors` and honor native validation behavior (`react-aria.md`).

**What it cannot do.** Cross-field rules (confirm password, date ranges), async checks (username taken), messages in your own wording and language (the native bubble text is the browser's, localized by the OS, not by you), and the native bubble is not an accessible live region you control. For a custom message use `setCustomValidity` then render your own error text; do not rely on the bubble. Use `novalidate` on the `<form>` and call your own `reportValidity`-driven UI.

```js
input.addEventListener('input', () => {
  input.setCustomValidity('');               // clear first or it stays invalid forever
  if (input.value && input.value === other.value) input.setCustomValidity('Must differ');
});
```

**WebKit/iOS gotchas.** `setCustomValidity('')` must run before any re-check, or the control stays `customError` (all engines). iOS Safari does not show the native bubble the same way; assume you render your own error. `type=email` validity is looser than most product rules (`a@b` passes): add `pattern` or JS.

## 2. `:user-invalid` / `:user-valid`

**What it is.** Pseudo-classes that match an invalid/valid control only after the user has interacted (not on load). Chrome 119, Firefox 88, Safari 16.5.

**What it replaces.** The "touched" state every form library tracks (`@mantine/form` `touched`, React Aria `isInvalid` after blur). `:invalid` alone paints every empty required field red on first paint, which is why people used JS `touched` flags.

**Fallback below iOS 16.5 (so all of Alt. Ego today).** Gate on a `data-touched` attribute set on `blur`, and on form submit. Never put `:user-invalid` in the same selector list as the fallback: an unsupported selector in a list invalidates the whole rule in older engines. Use `@supports selector(:user-invalid)` (the `selector()` function condition itself ships in Safari 14.1 / iOS 14.5 UNVERIFIED: not fetched) or two separate rules. Recipe 1 does this.

**Gotcha.** `:user-invalid` clears and re-evaluates per input event in some engines; styling must not depend on the exact moment it flips. Pico drives red state from `aria-invalid` instead (`pico.md`); that is the more reliable single source of truth when you also announce errors.

## 3. `inputmode` and `enterkeyhint`

**What it is.** `inputmode` picks the virtual keyboard layout without changing validation: `none`, `text`, `decimal`, `numeric`, `tel`, `search`, `email`, `url`. Chrome 66, Firefox 95, Safari 12.1, iOS Safari 12.2. `enterkeyhint` labels the return key: `enter`, `done`, `go`, `next`, `previous`, `search`, `send`. Chrome 77, Firefox 94, Safari/iOS 13.1.

**What it replaces.** `<input type=number>` for non-quantities. Number inputs bring spinners, scroll-wheel value changes, `e`/`-` characters, locale-decimal surprises and no leading zeros. Use `type=text inputmode=numeric pattern="[0-9]*"` for codes, ZIPs, card numbers, and `inputmode=decimal` for money you parse yourself. This is the vanilla answer to React Aria NumberField / Base UI NumberField / `@mantine/core` NumberInput for the common case. It does not give you step buttons, clamping, locale formatting or `aria-valuenow` semantics; add those by hand if the field is truly a quantity.

**WebKit/iOS gotchas.** iOS `inputmode=numeric` shows a digit pad with **no minus, no decimal, and no return key on some iOS versions** (UNVERIFIED: not in BCD; verify on device), so a form with only numeric fields can strand the user. Provide a visible Next/Done control. `inputmode=decimal` shows a separator that follows the device locale, so a French-locale phone types `,`. Parse both. `enterkeyhint` only changes the label, not behavior: you still handle `Enter` on `keydown`.

## 4. `autocomplete` tokens that matter on a phone

| Token | Where | Chrome | Firefox | Safari / iOS | WebView |
|---|---|---|---|---|---|
| `one-time-code` | `input`, `textarea` | 93 (Chrome Android 84) | 109 | 12 | **no** |
| `new-password` | `input` (form-level), not textarea on Chrome | 69 | 69 | 10 | 69 |
| `webauthn` | passkeys | 108 | 122 | 16.4 | mirror |

Also use by value (tokens exist in the HTML spec; version rows not fetched, UNVERIFIED): `email`, `tel`, `given-name`, `family-name`, `bday`, `current-password`, `postal-code`, `street-address`. Set `type=email`/`tel` too, since the keyboard follows `type`/`inputmode` and the suggestion bar follows `autocomplete`.

**What it replaces.** Base UI's OTPField and Zag's Pin Input exist because 6 separate boxes break SMS autofill. A single field with `autocomplete=one-time-code` gets the iOS QuickType suggestion with the code from Messages (iOS 12+, Safari row above). Recipe 2.

**Gotchas.** (1) On Android **WebView** `one-time-code` is explicitly `false` in BCD: no autofill chip. Plan on paste and the Capacitor/native SMS path (UNVERIFIED, not researched). (2) iOS offers the code only if the SMS contains a recognizable code and the page origin matches the domain-bound format when using `@domain #code` messages (UNVERIFIED: platform doc not fetched). (3) A hidden or `display:none` input never gets the suggestion. (4) `new-password` + a visible `username` field with `autocomplete=username` is what triggers the strong-password flow; omit either and iOS skips it (UNVERIFIED).

## 5. `type=date | time | month | color` on phones

**What it is.** Native pickers: iOS shows a wheel/inline sheet, Android a Material dialog. date/time are Chrome 20 / Firefox 57 / Safari 14.1 on desktop and iOS 5 on iPhone. `month` is **not** in Firefox or desktop Safari but is on iOS (<=11.3) and Chrome/Android. `color` is Safari 12.1.

**What it replaces.** React Aria DatePicker / Base UI / Mantine `@mantine/dates` / Web Awesome Pro date-picker (`web-awesome.md`). The native picker is accessible, localized, 48px-capable and costs 0 KB.

**What it cannot do.** Disable specific days (only `min`/`max`/`step`), show ranges, custom presentation, or a calendar popover on iOS from code (`showPicker()` is explicitly **no** on iOS for date/time/color). Value format is always `YYYY-MM-DD` / `HH:mm` / `YYYY-MM`, never the display format. `disables_invalid_values_in_picker_ui` (min/max greying) is **no on iOS**: validate in JS.

**WebKit/iOS gotchas.** (1) iOS renders `date` as an intrinsically-sized pill, not a text box: it ignores most `width`/`height`/`padding` unless you set `appearance`, and `-webkit-appearance: none` (appearance unprefixed on Safari 15.4+, the floor is 15.0 so write both) lets you restyle, but the internal fields still center. (2) Empty `date` on iOS shows nothing in older versions, then collapses to zero height: set `min-height: 48px`. (3) `valueAsDate` and `badInput` behave inconsistently; validate the string. (4) 16px font rule below (iOS zooms the page when focusing a field smaller than that).

## 6. `<datalist>`

**What it is.** Suggestions for a text-like input via `list=id`. Chrome 20, Firefox 4, Safari 12.1; date-type lists Safari 14.1, not in Firefox.

**What it replaces.** Combobox in the cheap case (autocomplete suggestions where free text is valid).

**What it cannot do.** It is not a combobox: no ARIA combobox role semantics you control, no rendering of option descriptions consistently, no listbox on iOS the way desktop shows one (iOS shows a suggestion bar above the keyboard, UNVERIFIED), no async loading without re-writing options, no "must pick from list" validation. Use Zag combobox (`ark-zag.md`) when selection must be constrained. Firefox 149 added `showPicker` for datalist; Safari preview only.

## 7. Customizable `<select>`: `appearance: base-select`, `::picker(select)`, `<selectedcontent>`

**What it is.** Opt a native `<select>` into stylable rendering: `select, ::picker(select) { appearance: base-select }`, style the popup with `::picker(select)`, mirror the chosen option into the button with `<selectedcontent>`. Chrome 135, Safari 27, Firefox 149 behind a flag. Listbox (`size>1`) variant Chrome 145 only.

**Verdict.** Floor is iOS 15.0, so **blocked until the floor is iOS 27.** Today on iOS 15 a native `<select>` opens the OS picker wheel, which is the right UX on a phone and already 48px-friendly if you size it. Design for the native wheel; do not fake a select with divs. Feature-detect with `@supports (appearance: base-select)` (the `@supports` lookup of a value is how Chrome documents it; UNVERIFIED on Safari 27, not fetched) and treat anything else as the standard select.

## 8. Exclusive accordion, `::details-content`, `hidden="until-found"`

- **`<details name="group">`**: one open at a time. Chrome 120, Firefox 130, Safari/iOS 17.2. Below iOS 17.2 the `name` attribute is ignored, so all panels can be open. Fallback:

```js
document.addEventListener('toggle', e => {
  const d = e.target; if (!d.matches('details[name]') || !d.open) return;
  document.querySelectorAll('details[name="'+d.name+'"][open]').forEach(o => { if (o !== d) o.open = false; });
}, true);
```
  `toggle` does not bubble; capture it at the document. This replaces Radix/Base UI Accordion `type="single"` for static content. It cannot animate close (native `display` flip) and has no roving-arrow-key contract (summaries are plain tab stops).
- **`::details-content`**: styleable content slot, enabling animated height with `content-visibility`/`block-size` transitions. Chrome 131, Firefox 143, Safari 18.4. Blocked on iOS 15; ship instant open/close or animate with a grid `0fr`→`1fr` wrapper (standard CSS, UNVERIFIED on iOS 15: grid-template-rows animation needs a device check).
- **`hidden="until-found"`**: content hidden but found by in-page find and anchor links, auto-expanding. Chrome 102, Firefox 148, Safari 26.2 partial. Blocked on iOS. `details.search_match_opens` is the equivalent for details (Chrome 97, Firefox 148, Safari 26.2 partial).

## 9. `<search>` element

Landmark wrapper for a search form. Chrome 118, Firefox 118, Safari/iOS 17. Fallback below that: `<div role="search">`, identical a11y tree. Use `<search><form role="search">` is unnecessary; the element carries the landmark.

## 10. `beforeinput` / `input` events

**What it is.** `beforeinput` fires before the DOM changes and exposes `inputType` (`insertText`, `insertFromPaste`, `deleteContentBackward`, ...). Chrome 60 / Firefox 87 / Safari 10.1. `input` fires after. `insertFromPasteAsQuotation` is Firefox-only.

**What it replaces.** Per-key `keydown` filtering, which is wrong on mobile (soft keyboards emit `keyCode 229`, composition, predictive text). Use `beforeinput` + `preventDefault()` to reject characters, and `input` to normalize.

**Gotchas.** `beforeinput` is not cancelable during IME composition (`isComposing`); normalize in `input` as the safety net. Autofill and paste on iOS fire `input` with `insertReplacementText` or `insertFromPaste` and can arrive as a single event with the full string. Recipe 2 sanitizes in `input` for that reason.

## 11. Pointer Events + `touch-action`

**What it is.** One event model for mouse/touch/pen. `PointerEvent` Chrome 55 / Firefox 59 / Safari 13. `touch-action: manipulation` removes the double-tap-zoom delay: Chrome 36 / Firefox 52 / Safari 13 / iOS 9.3. `pan-up/down/left/right` are Chrome 55 only.

**What it replaces.** `touchstart`/`touchend` plus `mousedown` shims, and the press logic in React Aria `press()` (`react-aria.md`) at the primitive level.

**Rules.** Put `touch-action: manipulation` on buttons and form controls (it also stops accidental double-tap zoom on iOS). Put `touch-action: none` only on the exact drag surface (a slider thumb, a sheet handle) so pointer events are not cancelled by scroll; otherwise the browser fires `pointercancel` and your drag dies mid-gesture. Call `setPointerCapture(e.pointerId)` on `pointerdown`. iOS Safari has no `pan-*` directional keywords: use `pan-x`/`pan-y`.

## 12. VisualViewport, keyboard insets, VirtualKeyboard

**What it is.** `window.visualViewport` gives the visible area (`height`, `offsetTop`, `scale`) with `resize`/`scroll` events. Chrome 61, Firefox 91, Safari/iOS 13. `scrollend` on it is not in Safari. `<meta name="viewport" content="..., interactive-widget=resizes-content">` makes the Android keyboard resize the layout viewport; Chrome Android 108 only, ignored on iOS. `navigator.virtualKeyboard` (`overlaysContent`, `boundingRect`, `geometrychange`, `env(keyboard-inset-*)`) is **Chromium only**: Chrome 94, Firefox no, Safari no.

**What it replaces.** The keyboard-inset handling inside Base UI Drawer and React Aria's `--visual-viewport-height` var (`react-aria.md` recipe 4, `base-ui.md`).

**iOS truth.** iOS Safari keeps the layout viewport fixed and overlays the keyboard, so `position: fixed; bottom: 0` ends up **behind** the keyboard. `visualViewport.height` shrinks and `offsetTop` can change when iOS scrolls the focused field into view. Under Capacitor the WebView resize behavior depends on the Keyboard plugin's `resize` setting (UNVERIFIED: plugin config not fetched this session); keep the JS handler idempotent so it is correct under either mode (resize or overlay). Do not use `100vh` for the shell; the keyboard-aware height is `visualViewport.height` or `100dvh` (dvh version support not fetched, UNVERIFIED for iOS 15; `dvh` is Safari 15.4 per general knowledge, not verified here).

**Never rely on** `navigator.virtualKeyboard`: Chrome-only, and `overlaysContent = true` changes layout for every fixed element in the document.

## 13. The 16px font rule (iOS zoom on focus)

iOS Safari zooms the page when a focused text field has a computed font size under 16px. **UNVERIFIED**: no source was fetched this session (not in BCD; it is browser behavior, not a feature flag). What would verify it: a WebKit bug report or the WebKit blog, or a device test of `font-size: 15px` vs `16px` on an iPhone. Treat it as a standing rule anyway: set `font-size: 16px` (min) on `input, select, textarea` and use `touch-action: manipulation`; do not disable pinch zoom with `user-scalable=no` or `maximum-scale=1` to hide it (a11y failure, WCAG 1.4.4; the `viewport` `user-scalable` / `maximum-scale` rows exist in BCD, values not read).

## Recipes (vanilla, 48px targets, `--w-accent`, reduced motion)

Shared base used by all three:

```css
:root{ --w-accent: oklch(0.68 0.19 295); --w-bad: oklch(0.7 0.19 25); --w-fg:#eee; --w-bg:#0c0c12; --w-line:rgba(255,255,255,.18); }
.field{ display:grid; gap:6px; margin:16px 0; }
.field label{ font-size:14px; font-weight:600; }
.field .hint,.field .err{ font-size:13px; }
.field .hint{ opacity:.7 } .field .err{ color:var(--w-bad); min-height:1.2em }
.field input,.btn{ min-height:48px; padding:0 14px; font:16px/1.2 system-ui,sans-serif; touch-action:manipulation;
  color:var(--w-fg); background:rgba(255,255,255,.06); border:1px solid var(--w-line); border-radius:12px; }
.field input:focus-visible,.btn:focus-visible{ outline:2px solid var(--w-accent); outline-offset:2px; }
@media (forced-colors:active){ .field input:focus-visible,.btn:focus-visible{ outline:2px solid Highlight } }
@media (prefers-reduced-motion:no-preference){ .field input{ transition:border-color .15s } }
```

### Recipe 1: accessible field with error, `aria-describedby`, `:user-invalid` + fallback

```html
<form id="f" novalidate>
  <div class="field">
    <label for="em">Email</label>
    <input id="em" name="email" type="email" inputmode="email" autocomplete="email"
           enterkeyhint="next" required aria-describedby="em-h em-e">
    <div class="hint" id="em-h">We send your code here.</div>
    <div class="err" id="em-e" role="status" aria-live="polite"></div>
  </div>
  <button class="btn" type="submit">Continue</button>
</form>
```

```css
.field input[aria-invalid="true"]{ border-color:var(--w-bad) }
@supports selector(:user-invalid){
  .field input:user-invalid{ border-color:var(--w-bad) }
}
@supports not selector(:user-invalid){
  .field[data-touched] input:invalid{ border-color:var(--w-bad) }
}
```

```js
const form = document.getElementById('f');
const MSG = { valueMissing:'Required', typeMismatch:'Enter a valid email', patternMismatch:'Check the format', tooShort:'Too short' };
function check(input){
  input.setCustomValidity('');
  const v = input.validity, err = document.getElementById(input.id+'-e');
  const key = Object.keys(MSG).find(k => v[k]);
  const msg = key ? MSG[key] : '';
  err.textContent = msg;                         // role=status announces the change
  input.toggleAttribute('aria-invalid', !!msg);
  if (msg) input.setAttribute('aria-invalid','true'); else input.removeAttribute('aria-invalid');
  return !msg;
}
form.addEventListener('focusout', e => {
  if (!e.target.matches('input')) return;
  e.target.closest('.field').setAttribute('data-touched','');
  check(e.target);
});
form.addEventListener('input', e => {
  if (e.target.closest('.field')?.hasAttribute('data-touched')) check(e.target);
});
form.addEventListener('submit', e => {
  e.preventDefault();
  const bad = [...form.querySelectorAll('input')].filter(i => { i.closest('.field').setAttribute('data-touched',''); return !check(i); });
  if (bad.length) bad[0].focus(); else form.dispatchEvent(new CustomEvent('valid'));
});
```

Notes: `role="status"` + `aria-live="polite"` announces the error text on change; the `aria-describedby` ties hint and error to the input. Native bubbles are suppressed by `novalidate`. `aria-invalid` is the single visual source, so both engines match. Same attribute-as-API idea as `pico.md`.

### Recipe 2: 6-digit OTP, iOS SMS autofill + paste

One input, not six: autofill and paste target a single field.

```html
<div class="field">
  <label for="otp">6-digit code</label>
  <input id="otp" class="otp" name="otp" type="text" inputmode="numeric" pattern="[0-9]{6}"
         maxlength="6" autocomplete="one-time-code" enterkeyhint="done" aria-describedby="otp-h">
  <div class="hint" id="otp-h">Enter the code from the text message.</div>
</div>
```

```css
.otp{ text-align:center; letter-spacing:.5em; font-size:24px; font-variant-numeric:tabular-nums; min-height:56px }
```

```js
const otp = document.getElementById('otp');
otp.addEventListener('beforeinput', e => {
  if (e.inputType === 'insertText' && e.data && /\D/.test(e.data)) e.preventDefault();
});
otp.addEventListener('input', () => {              // covers autofill, paste, IME where beforeinput can't cancel
  const d = otp.value.replace(/\D/g,'').slice(0,6);
  if (otp.value !== d) otp.value = d;
  if (d.length === 6) otp.dispatchEvent(new CustomEvent('complete',{bubbles:true,detail:d}));
});
```

On Android WebView `autocomplete=one-time-code` has no autofill (BCD `false`), so paste is the Android path; the `input` handler strips spaces and dashes from a pasted "123 456".

### Recipe 3: keyboard-aware bottom bar (VisualViewport + CSS fallback)

```html
<main class="screen"> ...fields... </main>
<div class="bar" data-test="bar"><button class="btn" type="button">Continue</button></div>
```

```css
:root{ --kb: 0px }
.screen{ padding-bottom: calc(72px + env(safe-area-inset-bottom)) }
.bar{ position:fixed; left:0; right:0; bottom:0; padding:12px 16px calc(12px + env(safe-area-inset-bottom));
  transform:translateY(calc(-1 * var(--kb))); background:var(--w-bg); border-top:1px solid var(--w-line); }
.bar .btn{ width:100%; background:var(--w-accent); color:#fff; border:0 }
@media (prefers-reduced-motion:no-preference){ .bar{ transition:transform .2s ease-out } }
```

```js
(function(){
  const vv = window.visualViewport;
  if (!vv) return;                                     // CSS fallback: bar stays at the bottom
  const root = document.documentElement;
  const upd = () => {
    const kb = Math.max(0, window.innerHeight - vv.height - vv.offsetTop);
    root.style.setProperty('--kb', kb > 80 ? kb + 'px' : '0px');   // ignore URL-bar jitter
  };
  vv.addEventListener('resize', upd); vv.addEventListener('scroll', upd); upd();
})();
```

Fallback chain: no `visualViewport` (impossible on iOS >= 13) -> bar stays fixed bottom; with `interactive-widget=resizes-content` on Android (Chrome Android 108+) the layout viewport already shrinks, so `innerHeight - vv.height` is about 0 and `--kb` stays 0, no double offset. Under a Capacitor Keyboard `resize: native` mode (UNVERIFIED) the same math holds. Do not add `navigator.virtualKeyboard`: Chromium only.

## What raising the iOS floor buys (forms)

| Floor | Unlocks | Replaces |
|---|---|---|
| iOS 15.4 | unprefixed `appearance` (BCD 15.4) | drop `-webkit-appearance` duplicates |
| iOS 16.5 | `:user-invalid` / `:user-valid` | the `data-touched` CSS fallback (keep the JS for `aria-invalid`) |
| iOS 17 | `<search>` | `div role=search` |
| iOS 17.2 | `<details name>` | the toggle-sibling JS |
| iOS 18.4 | `::details-content` | animated accordion hack; `input[type=color]` accepts CSS colors |
| iOS 26.2 (partial) | `hidden="until-found"`, `details` search auto-open | custom find UI |
| iOS 27 | `appearance: base-select`, `::picker(select)`, `<selectedcontent>` | custom select widget or Zag select |

Nothing here needs raising for the Constraint Validation API, `inputmode`, `enterkeyhint`, one-time-code, date/time pickers, `beforeinput`, Pointer Events or VisualViewport: all are at or under iOS 14.

## Gotchas

1. `:user-invalid` fallback: never share a selector list with it. One unsupported selector kills the rule.
2. `setCustomValidity` sticks until cleared with `''`.
3. `type=number` for codes is a bug (spinners, `e`, stripped leading zeros). Use `text` + `inputmode=numeric`.
4. `showPicker()` is `no` on iOS for date/time/color. Never gate the UI on it.
5. `autocomplete=one-time-code` is `no` on Android WebView. Paste path required.
6. `100vh` / fixed-bottom ignore the iOS keyboard. Use VisualViewport, ignore offsets under ~80px.
7. `touch-action: none` on a scroll container kills scrolling and fires `pointercancel`. Limit to the drag handle.
8. `font-size < 16px` zooms the page on focus in iOS Safari (UNVERIFIED, see section 13).
9. `ValidityState` and native error bubble text are browser-localized; use your own copy.
10. A desktop Chromium run proves none of the iOS rows. Recipes here were written and reasoned against BCD, not run on a device.

## Use / don't use (per surface)

- **Alt. Ego production**: use all native controls with the fallbacks above; the Recipe 1/2/3 trio replaces a form library, OTP library and keyboard-aware drawer. Don't call `showPicker()`, don't depend on `navigator.virtualKeyboard`. If a pin-input machine is wanted anyway, `ark-zag.md` (Pin Input) is the adoptable one, but a single field wins on autofill.
- **Next.js production**: native Constraint Validation first for simple fields; React Aria (`--base aria`) or Mantine form when you need cross-field rules, async validation, NumberField or DatePicker with disabled days.
- **Internal one-file tools**: native `<details name>`, `<search>`, `<datalist>` freely (desktop engines are all recent in this table); pair with `pico.md` which already styles `aria-invalid`.
- **Prototype**: native date/time/select; no library needed.
- **Marketing**: native `<form>` with `autocomplete` tokens, `inputmode=email`, one field; avoid JS validators.

## Sources (fetched URLs only)

All via `https://raw.githubusercontent.com/mdn/browser-compat-data/main/...` on 2026-10-18:

- `api/HTMLInputElement.json`, `api/ValidityState.json`, `api/HTMLElement.json`, `api/Element.json`, `api/InputEvent.json`, `api/PointerEvent.json`, `api/VisualViewport.json`, `api/VirtualKeyboard.json`, `api/Navigator.json`
- `css/selectors/user-invalid.json`, `css/selectors/user-valid.json`, `css/selectors/picker.json`, `css/selectors/details-content.json`, `css/properties/appearance.json`, `css/properties/touch-action.json`
- `html/global_attributes.json` (inputmode, enterkeyhint, hidden until-found), `html/elements/input.json`, `html/elements/textarea.json`, `html/elements/form.json` (autocomplete tokens), `html/elements/input/{date,time,month,color,text,number}.json`, `html/elements/datalist.json`, `html/elements/details.json`, `html/elements/search.json`, `html/elements/selectedcontent.json`, `html/elements/meta/name/viewport/{interactive-widget,viewport-fit}.json`
- Repo files read: `areas/learning/ui-libraries/CONTRACT.md`, `.claude/skills/ui-libraries/SKILL.md`, `docs/mobile-shipping-rules.md` (grep only), `references/{react-aria,base-ui,mantine,pico,ark-zag}.md` (grep only, cited by name)
