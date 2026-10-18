# Pattern: Slider (single, range / two-thumb, and the stepper neighbor)

> Verified 2026-10-18 · APG: https://www.w3.org/WAI/ARIA/apg/patterns/slider/ + https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/ · recipe: recipes/slider.html (harness status filled in by JARVIS)

A slider picks a value from a continuous or stepped range where the **position** matters more than the exact number: intensity, volume, a price band. The moment the exact number matters (quantity, a dollar amount someone will type), it's a stepper or a text field, and the slider becomes an optional accelerator next to it.

Three facts drive everything below:

1. **Keyboard support does not satisfy WCAG 2.5.7.** The Understanding page says "achieving keyboard equivalence for a dragging operation does not automatically meet this success criterion". A slider needs a single-pointer path that isn't a drag. The page names two: "click/tap anywhere on the slider track to move the thumb to that position", and "providing a text input can be an acceptable single-pointer alternative to dragging".
2. **Native `<input type=range>` is enough for one thumb.** It brings keyboard, form participation, and platform AT behavior. It can't do two thumbs, marks with labels, or a value chip.
3. **A two-thumb range is always custom.** Make it two `role="slider"` elements. Each thumb gets its own label and dependent min/max, and the tab order stays fixed.

## Pick the right pattern

| You are building | Pattern | Semantics | Why not the others |
|---|---|---|---|
| A rough value where position is the message (intensity 0–100, volume, blur) | **Native range** + visible output | `<input type=range>` + `<label>` + `<output>` | Custom costs ~150 lines and you rebuild what the platform gives |
| A band (min–max price, age range, time window) | **Custom two-thumb range** | `role="group"` with two `role="slider"` | Native range has one thumb; two stacked native ranges fight over pointer hits |
| An exact count (guests, sets, reps) with a small range (≤ ~20 values) | **Stepper** (−/+ buttons around a value) | APG spinbutton (`role="spinbutton"`) or `<input type=number inputmode=numeric>` + buttons | A slider makes "exactly 7" a precision drag. APG spinbutton page not fetched this session: its key table is UNVERIFIED here |
| An exact amount over a big range ($ amount, weight) | **Text/number field**, slider optional beside it | NumberField (Base UI, React Aria) | Typing is faster and is the 2.5.7 alternative too |
| A choice among 2–5 named options | **Segmented control / radio group** | `radiogroup` | A slider with 3 stops hides the option names |
| Media seek | Slider with `aria-valuetext` "1 minute 20 seconds of 4 minutes" | `role="slider"` | APG lists a "Media Seek Slider Example" |
| A rating | Radio group, or APG's Rating Slider | `role="slider"` | APG has a "Rating Slider Example". A radio group is easier on touch screen readers |

**Decision rule.** One thumb? Use native unless the design needs labeled marks or a chip. Two thumbs? Custom. Exact number? Stepper or field, never a slider alone.

## The contract

From the APG Slider and Multi-Thumb Slider pages (fetched 2026-10-18):

**Roles and properties**

| Item | Rule (APG) |
|---|---|
| Role | The focusable thumb has `role="slider"`. "Focus is placed on the slider (the visual object that the mouse user would move, also known as the thumb." |
| `aria-valuenow` | Decimal current value |
| `aria-valuemin` / `aria-valuemax` | Decimal min/max allowed. **Multi-thumb**: "the values of aria-valuemin or aria-valuemax of the dependent sliders are updated when the value changes". So the low thumb's max is the high thumb's value, and the reverse |
| `aria-valuetext` | "a string that makes the slider value understandable", e.g. "$40", or "Monday" instead of 1 |
| Label | `aria-labelledby` to a visible label, otherwise `aria-label`. **Each thumb** gets its own ("Minimum price" / "Maximum price") |
| `aria-orientation` | Default horizontal. Set `vertical` when it is |
| Tab order (multi) | "Each thumb is in the page tab sequence" and "The tab order remains constant regardless of thumb value and visual position" |

**Keyboard** (APG Slider; multi-thumb applies it to each thumb):

| Key | Action |
|---|---|
| ArrowRight / ArrowUp | +1 step |
| ArrowLeft / ArrowDown | −1 step |
| Home | First allowed value (for a dependent thumb: the other thumb's value) |
| End | Last allowed value (same) |
| PageUp / PageDown (optional) | ± "an amount larger than the step". We use **10 steps**, matching Base UI's `largeStep: 10` default |
| Shift+Arrow (not APG) | Large step. Radix and Base UI both do it. We do too |

APG note 2 allows "reversing the direction of the value change" (RTL). In RTL, flip Left/Right only. Up/Down keep their meaning.

**Where APG is silent and phones need more**

- **Pointer.** APG specifies no pointer behavior. WCAG 2.5.7 does: provide tap-on-track or a text input. Steppers aren't named for sliders. The page uses buttons for a kanban board and a carousel, so buttons are an accepted pattern but not confirmed for sliders. Treat steppers as the practical fix and a text field as the citeable one.
- **Touch screen readers.** APG warns "Some users of touch-based assistive technologies may experience difficulty utilizing widgets" and says to "fully test slider widgets using assistive technologies". VoiceOver's adjustable swipe-up/down on `role="slider"` isn't verified this session (UNVERIFIED). This is why React Aria / Base UI / Radix put a hidden native input inside each thumb. Radix says the Thumb "Renders a visually hidden `input` by default". Base UI's Thumb renders "a nested `<input type="range">`". Steppers make the custom slider usable even if swipe-adjust fails.
- **Android back**: not relevant (no layer).

## Numbers canon

| Number | Value we use | Source / reason |
|---|---|---|
| Touch target, thumb | **48×48** hit box, 28px visual | CONTRACT floor. M3 touch target 48×48dp (`material-3.md`). The visual can be smaller: the hit box is the element, the circle is `::before` |
| Touch target, native range | `height: 48px` on the input | The whole row becomes the target. The harness checks the input |
| Stepper buttons | 48×48 | CONTRACT floor |
| Track height | 6px | Ours. M3 slider track/handle specs: the specs page didn't render (JS-only), **UNVERIFIED** |
| Inactive track color | `#6B6B82` on `#14141F` = **3.5:1** | WCAG 1.4.11 non-text 3:1 (my arithmetic from sRGB luminance). `#2A2A3A`, the usual divider, is ~1.4:1 and fails |
| Thumb ring | 3px `--bg` border around the accent | Separates the thumb from a same-color fill |
| Focus ring | 2px outline + accent box-shadow **on the focused thumb itself** (`:focus`, removed by `:focus:not(:focus-visible)`) | `outline` survives forced-colors; `box-shadow` doesn't. Moved off `::before` on 2026-10-18: the harness's WCAG 2.4.7 check found no ring on the focused element, and a ring on a pseudo-element of a 48px hit box can't be attributed to the control |
| Step / large step | step 5, large = 10 steps ($50) | Base UI `largeStep` default 10 (fetched) |
| Min gap between thumbs | 0 steps | Radix `minStepsBetweenThumbs` 0, Base UI `minStepsBetweenValues` 0 (fetched). Mantine `minRange` defaults to **10** (fetched) |
| Collision | **stop** (the other thumb is a wall) | Base UI default `thumbCollisionBehavior: 'push'`, Mantine `pushOnOverlap: true`. We stop: pushing changes a value the user never touched, and a keyboard End on the low thumb would silently move the high one |
| Pan threshold for stacked thumbs | 3px | Ours: below it, the drag direction is noise |
| Thumb transition | 120ms `cubic-bezier(0.2,0,0,1)`, off while dragging, off under reduced motion | Easing as in tabs.html (M3 standard, `material-3.md`). A transition during drag makes the thumb lag the finger |
| Value chip | 13px/600, `--on-accent #0B0B12` on the accent | All three world accents are light, so text on them is dark (CONTRACT) |

## How the best libraries do it

| Library | Parts | Gets right | Differs |
|---|---|---|---|
| **Radix** `Slider` (`radix-ui` 1.8.1, MIT, `radix.md`) | Root / Track / Range / Thumb | Value is always `number[]`, so one API covers one or N thumbs. `minStepsBetweenThumbs` 0. `onValueCommit` separate from `onValueChange`. Hidden input per thumb. `inverted`, `dir`. 1.8 added `preserveThumbOrder` (`radix.md`) | PageUp size "larger step", not specified. Which thumb moves on a track press isn't documented |
| **Base UI** `Slider` (MIT, `base-ui.md`) | Root / Label / Value (`<output>`) / Control / Track / Indicator / Thumb | Most explicit: `largeStep: 10`, `minStepsBetweenValues: 0`, `thumbCollisionBehavior: 'push' \| 'swap' \| 'none'`, `thumbAlignment: 'center' \| 'edge'`, `getAriaLabel(index)`, `getAriaValueText(formatted, value, index)`, `format`/`locale` (Intl). `onValueChange` reports reason `'track-press'` + `activeThumbIndex`. Nested `<input type="range">` per thumb | Default collision is push (we stop) |
| **React Aria** `Slider` (`react-aria.md`) | Slider / Label / SliderOutput / SliderTrack / SliderFill / SliderThumb | `formatOptions` (Intl.NumberFormat) drives the output and valuetext from one place. `onChangeEnd`. `data-dragging`. Per-thumb `aria-label` via a `thumbLabels` array. Pair with `NumberField` for exact entry | Docs page doesn't state PageUp size or the hidden-input reason (UNVERIFIED) |
| **Ark / Zag** slider machine (`@zag-js/*` 1.46.0, MIT, `ark-zag.md`) | machine + `connect` | Runs on plain DOM via `@zag-js/vanilla`, the only one of these usable in Alt. Ego without React | Docs fetch failed (HTTP 500, then ECONNRESET). Prop names/defaults **UNVERIFIED** |
| **Mantine** `Slider` / `RangeSlider` (`mantine.md`) | single components | `marks` `{ value, label? }` with `hidden: true` for snap-only marks, `restrictToMarks`, `labelAlwaysOn` (chip only while dragging by default), `thumbFromLabel`/`thumbToLabel`, `thumbValueText`, `domain`, `scale` | `minRange` 10 by default. "Mouse interaction moves focus to the track", not the thumb. Track click behavior not documented |
| **Headless UI** | none | `headless-ui.md`: "No Toast, Tooltip, Slider, Drawer, or DatePicker" | Don't pick it for this |
| **Web Awesome** `wa-slider` (`web-awesome.md`) | web component | Listed among widgets where "the shadow boundary is fine" | API not fetched this session: UNVERIFIED |
| **Mantine `useMove`** (`mantine.md` replication) | hook → `move(el, onChange)` | Pointer capture + `touch-action: none` + keyboard added, because pointer-only fails 2.1.1 | Puts `touch-action: none` on the whole surface. Fine for a color pad, wrong for a full-width slider in a scrolling page |

**Where they agree:** value array, separate change/commit callbacks, per-thumb labels, a hidden native input per thumb (Radix, Base UI), large step on PageUp and Shift+Arrow, gap 0. **Where they split:** collision (push vs stop), and whether a track press focuses the thumb (Mantine focuses the track). We take **stop** and **focus the moved thumb**, so the next arrow key adjusts what the tap just moved.

## Phone specifics

- **`touch-action`.** `platform-forms-input.md` §11: put `none` "only on the exact drag surface (a slider thumb, a sheet handle)". Otherwise the browser fires `pointercancel` mid-drag. The recipe uses `none` on the thumbs and `pan-y` on the rail. A vertical swipe that starts on the rail still scrolls the page, and a horizontal drag from the rail reaches the handler. iOS has `pan-x`/`pan-y` but no directional `pan-left` etc. (same file).
- **Pointer capture on the rail**, not the thumb. The rail owns `pointermove`, so a tap-on-track that turns into a drag keeps tracking without re-targeting.
- **Native range on iOS.** Whether tapping the track jumps the thumb on iOS WKWebView isn't verified (UNVERIFIED; needs a device). Assume it doesn't, and ship the −/+ steppers. They're the single-pointer path and they cost two buttons.
- **The 2.5.7 user-agent exception** covers "scrolling and dragging gestures enabled by the user agent". Whether a restyled (`appearance: none`) native range still counts as "not modified by the author" is not stated on the page (UNVERIFIED reading). Don't lean on it. The steppers make the question moot.
- **VoiceOver / TalkBack.** The visible `<output>` isn't `aria-live`: the thumb already announces its valuetext, so a live output double-announces on every step. `aria-valuetext` on a native range (recipe sets "51%") is honored by VoiceOver: UNVERIFIED.
- **48px**: thumb hit box and native input height, as above. Keep thumbs' 48px boxes inside the rail by insetting the value line 24px each side. Otherwise an end thumb's hit area hangs off the card.
- **iOS 15.0 floor**: Pointer Events iOS 13, `touch-action` iOS 9.3 / `pan-y` (`platform-forms-input.md`), `:focus-visible` iOS 15.4 (ring on `:focus` fallback, per tabs.html). Verdict: **ships as-is**. Nothing in the recipe is gated, so `--floor` takes the same path.

## Failure modes

| Bug | Why | Fix |
|---|---|---|
| Keyboard-only "accessible" slider fails audit | 2.5.7 is independent of 2.1.1 | Tap-on-track (custom) / steppers or a text field (native) |
| Page scrolls when you try to drag; drag dies with `pointercancel` | `touch-action` not set on the thumb | `touch-action: none` on thumbs only |
| Page can't scroll past a full-width slider | `touch-action: none` on the whole slider (the `useMove` default) | `pan-y` on the rail, `none` on thumbs |
| Native styling vanishes in one engine | `::-webkit-slider-thumb, ::-moz-range-thumb { }` in one list: an unknown pseudo-element invalidates the whole rule | Separate rules per engine |
| Drag chip missing on iOS 15.0–15.3 | `.a::after, .b:focus-visible::after` in one list: `:focus-visible` unknown before 15.4, so the list drops | Separate rules (recipe does this) |
| Thumb not centered on the WebKit track | WebKit doesn't center a custom thumb vertically | `margin-top: (track − thumb) / 2` |
| Fill is off by half a thumb at the ends | Fill stop at `p × 100%` while the thumb center travels `thumb/2 … 100% − thumb/2` | Stop at `calc(thumb/2 + (100% − thumb) × p)` |
| Thumbs stacked at the max can't be separated | The top thumb (DOM order) is the one that can't move further | Last-touched gets `z-index`. On a stacked grab the first move's direction picks the thumb |
| Thumb jumps on grab | Value set from the raw pointer x, not the grab offset | Store `offset = valueAt(x) − value` on pointerdown on a thumb |
| Low thumb's End moves the high thumb | Push collision | Stop collision: End means "up to the other thumb" |
| Screen reader says "40" for $40 | No `aria-valuetext` | `aria-valuetext` from the same formatter as the visible output (and the chip reads it via `attr()`) |
| Tab order flips when thumbs pass | Re-sorting DOM by value | APG: fixed order. Thumbs can't cross anyway |
| Float dust: 0.30000000000000004 | `step` arithmetic in floats | Snap from `min` in step units, `toFixed(6)` |
| Arrow keys scroll the page | No `preventDefault` on handled keys | Prevent only the keys you handle |
| Live output spams on drag | `aria-live` on the output | Not live. The thumb announces itself |
| Inactive track invisible | Divider gray on surface (~1.4:1) | ≥ 3:1 (`#6B6B82` on `#14141F` = 3.5:1) |

## The recipe

`recipes/slider.html` holds two controls, tinted Brotherhood gold (`data-world="brother"` sets `--w-accent: #E8B84B`).

1. **Native "Session intensity" 0–100**: `appearance: none` (+ `-webkit-`), filled track via `--p` written on `input`, a 48px row, visible `<output>`, and `aria-valuetext` "51%". −/+ steppers call `stepUp()`/`stepDown()` and re-dispatch `input`, so one listener owns the output, and they disable at the bounds. A keydown guard re-steps only if the engine didn't (no-op otherwise) and always re-syncs. That covers an engine that steps without firing `input`.
2. **Custom "Price per session" $0–$200, step $5, large step $50**: two thumbs, dependent min/max, stop collision, PageUp/PageDown/Shift+Arrow, Home/End to the other thumb, tap-on-track moves the nearest thumb (tie → the side tapped) and focuses it, grab offset, stacked-thumb disambiguation, RTL flip, hidden form inputs, and a value chip that reads `aria-valuetext` via `attr()`.

**Feature ladder:** there isn't one. Every API used is ≤ iOS 15.0 except `:focus-visible`, which degrades to a `:focus` ring. So the `--floor` run and the normal run take one path.

**Test plan (48 steps)** proves: native ArrowRight changes output text and valuetext; steppers ±1; the low thumb's ArrowRight increments `aria-valuenow`; valuetext "$45"; PageUp = +10 steps (45 → 95); the high thumb's `aria-valuemin` follows (95); End on the low thumb stops at the high thumb's 180, and the high thumb is unchanged; ArrowRight there doesn't cross; Home → 0 / "$0"; fixed Tab order to the high thumb; the high thumb's ArrowLeft/PageDown/End/Home; Home on the high thumb stops at the low thumb's 0. With both thumbs stacked at 0, a tap on the track center moves the high thumb (tie → side tapped) to 100, focuses it, and updates the low thumb's `aria-valuemax`.

Key code (the HTML file is the source of truth):

```css
.range { --p:.5; -webkit-appearance:none; appearance:none; width:100%; height:48px; margin:0; background:transparent; }
.range::-webkit-slider-runnable-track { height:6px; border-radius:6px;
  background:linear-gradient(to right, var(--w-accent) calc(var(--thumb)/2 + (100% - var(--thumb)) * var(--p)), var(--rail) 0); }
.range::-webkit-slider-thumb { -webkit-appearance:none; width:28px; height:28px; border-radius:50%;
  margin-top:calc((6px - 28px)/2); background:var(--w-accent); border:3px solid var(--bg); }
.range::-moz-range-track { /* same gradient */ }            /* separate rule: never one list */
.range::-moz-range-thumb { width:28px; height:28px; border-radius:50%; background:var(--w-accent); }
.rs-rail  { position:relative; height:48px; touch-action:pan-y; }       /* page still scrolls */
.rs-thumb { position:absolute; top:0; width:48px; height:48px;
  left:calc((100% - 48px) * var(--p)); touch-action:none; }             /* the only none */
.rs-thumb::before { /* 28px visual circle */ }
.rs-thumb:focus { /* ring on the thumb itself */ }
```

```js
function rangeSlider(root, { onChange, format } = {}) {
  const min = +root.dataset.min, max = +root.dataset.max, step = +root.dataset.step;
  const large = step * 10, rail = root.querySelector('.rs-rail');
  const thumbs = [...root.querySelectorAll('[role="slider"]')];
  const values = thumbs.map((t) => +t.getAttribute('aria-valuenow'));
  const fmt = format || ((v) => '$' + v), INSET = 24;
  const snap = (v) => +Math.min(max, Math.max(min, Math.round((v - min) / step) * step + min)).toFixed(6);
  const lowFor = (i) => (i === 0 ? min : values[0]);          // the other thumb is a wall
  const highFor = (i) => (i === 1 ? max : values[1]);
  function render() {
    thumbs.forEach((t, i) => {
      t.style.setProperty('--p', (values[i] - min) / (max - min));
      t.setAttribute('aria-valuenow', values[i]);
      t.setAttribute('aria-valuetext', fmt(values[i]));
      t.setAttribute('aria-valuemin', lowFor(i));            // APG: dependent thumbs update
      t.setAttribute('aria-valuemax', highFor(i));
    });
  }
  function set(i, v, commit) {
    const next = Math.min(highFor(i), Math.max(lowFor(i), snap(v)));
    if (next === values[i]) return; values[i] = next; render(); onChange?.(values.slice(), { i, commit });
  }
  thumbs.forEach((t, i) => t.addEventListener('keydown', (e) => {
    const big = e.shiftKey ? large : step; let v = values[i];
    switch (e.key) {
      case 'ArrowRight': case 'ArrowUp': v += big; break;      // RTL: flip Left/Right only
      case 'ArrowLeft': case 'ArrowDown': v -= big; break;
      case 'PageUp': v += large; break;  case 'PageDown': v -= large; break;
      case 'Home': v = lowFor(i); break; case 'End': v = highFor(i); break;
      default: return;
    }
    e.preventDefault(); set(i, v, true);
  }));
  const valueAt = (x) => { const r = rail.getBoundingClientRect();
    return min + Math.min(1, Math.max(0, (x - r.left - INSET) / (r.width - 2 * INSET))) * (max - min); };
  let drag = null;
  rail.addEventListener('pointerdown', (e) => {
    if (e.button !== 0 || drag) return;
    const v = valueAt(e.clientX), hit = e.target.closest('[role="slider"]');
    let i, offset = 0;
    if (hit) { i = +hit.dataset.i; offset = v - values[i]; }  // grab: no jump
    else {                                                     // tap-on-track: WCAG 2.5.7
      const d0 = Math.abs(v - values[0]), d1 = Math.abs(v - values[1]);
      i = d0 < d1 ? 0 : d1 < d0 ? 1 : (v < values[0] ? 0 : 1);
      set(i, v, false);
    }
    e.preventDefault(); drag = { id: e.pointerId, i, offset };
    rail.setPointerCapture(e.pointerId); thumbs[i].focus({ preventScroll: true });
  });
  rail.addEventListener('pointermove', (e) => { if (drag?.id === e.pointerId) set(drag.i, valueAt(e.clientX) - drag.offset, false); });
  const end = (e) => { if (drag?.id !== e.pointerId) return; const i = drag.i; drag = null; onChange?.(values.slice(), { i, commit: true }); };
  ['pointerup', 'pointercancel', 'lostpointercapture'].forEach((t) => rail.addEventListener(t, end));
  render();
}
```

(The file adds stacked-thumb direction pick, `is-top` z-order, `is-dragging` classes, RTL, and hidden inputs.)

## Per surface

- **Alt. Ego (vanilla, Capacitor, iOS 15.0)**: one thumb → the native range + steppers from the recipe. Range → `rangeSlider()` from the recipe. Zag's slider machine via `@zag-js/vanilla` is the adoptable alternative (MIT, `ark-zag.md`), but its slider API is UNVERIFIED this session and it adds a dependency for ~150 lines we already have. Recipe first. Re-tint per world with `--w-accent`. Brotherhood gold `#E8B84B` with dark chip text `#0B0B12`. Training surfaces (sets, reps, RPE) are **steppers**, not sliders: they're exact counts.
- **Next.js prod (shadcn)**: shadcn's Slider wraps Radix `Slider` (shadcn-on-Radix assumption per `radix.md`'s "shadcn generates Radix-based code"). Pass `value` as an array; give **each `Thumb` an `aria-label`**; add `aria-valuetext` via your formatter; use `onValueCommit` for network writes, not `onValueChange`; `minStepsBetweenThumbs={1}` if equal values are invalid. Tap-on-track is built in (the Radix docs say the track supports touch or click to update the value; which thumb moves is not documented). On the Base UI base: `largeStep`, `thumbCollisionBehavior="none"` for our stop behavior (`'none'` semantics vs stop: UNVERIFIED), `getAriaValueText`, `format={{ style: 'currency', currency: 'USD' }}`. Exact amounts: Base UI / React Aria `NumberField` beside it.
- **One-file tools / cockpits**: native range + `<output>` + a number input bound both ways (the input is the 2.5.7 alternative and the fast path for keyboard users). Dense: 32px visual is OK on desktop-only tools; keep 48px if a phone will ever open it.
- **Prototypes (React + Tailwind + Motion)**: shadcn Slider. Don't animate the thumb with Motion springs during drag (it lags the finger). Animate only the chip.

## Sources

- https://www.w3.org/WAI/ARIA/apg/patterns/slider/
- https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/
- https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html
- https://www.radix-ui.com/primitives/docs/components/slider
- https://base-ui.com/react/components/slider
- https://react-aria.adobe.com/Slider (redirected from react-spectrum.adobe.com/react-aria/Slider.html)
- https://mantine.dev/core/range-slider/
- Attempted, no content: https://m3.material.io/components/sliders/specs (JS-only), https://zagjs.com/components/vanilla/slider (HTTP 500), https://zagjs.com/components/react/slider (ECONNRESET)
- Existing references cited by file: `radix.md`, `base-ui.md`, `react-aria.md`, `ark-zag.md`, `headless-ui.md`, `mantine.md`, `material-3.md`, `web-awesome.md`, `platform-forms-input.md`, `platform-css.md`
