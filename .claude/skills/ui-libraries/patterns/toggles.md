# Pattern: Toggles (switch, checkbox, tri-state checkbox, radio group, segmented control, toggle button)

> Verified 2026-10-18 · APG: https://www.w3.org/WAI/ARIA/apg/patterns/switch/ · https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/ · https://www.w3.org/WAI/ARIA/apg/patterns/radio/ · recipe: recipes/toggles.html (harness status filled in by JARVIS)

A toggle holds a choice the user can see and change in one tap. The browser already ships every toggle except one: `<input type="checkbox">`, `<input type="radio">`, and `role="switch"` on a checkbox cover the switch, checkbox, tri-state checkbox, radio group and segmented control. Only the toggle button (`aria-pressed`) has to be a `<button>`.

**The core decision: build every toggle on the native input and style it.** You get form participation (`name`/`value`, `FormData`, reset, `required` validation), label click, form and bfcache state restore, the Space key, the radio group's arrow keys and roving tab stop, and the accessibility mapping, all for free and all on iOS 15.0. The libraries that render a `<button role="checkbox">` (Radix) or a `<span role="switch">` (Base UI) then put a hidden `<input>` next to it to buy form participation back (sections 5 and 7). Build the button version only when you must: a toggle inside a `role="menu"` (that is `menuitemcheckbox`), or a host that cannot render inputs.

## Pick the right pattern

The question that decides it: **when does the change take effect, how many options, and can more than one be on?**

| You are building | Pattern | Markup | Keyboard | Why not the neighbor |
|---|---|---|---|---|
| A setting that applies the moment it flips (notifications, Do Not Disturb) | **Switch** | `<input type="checkbox" role="switch">` + `<label>` | Space (Enter optional, APG) | a checkbox suggests "applies when you submit"; a switch says "on now". APG: on/off wording fits a switch, checked/unchecked fits a list of items |
| One yes/no inside a form that is submitted ("I agree", "Remember me") | **Checkbox** | `<input type="checkbox">` | Space | a switch inside a form with a Save button lies about when the change happens (convention: UNVERIFIED as a cited guideline, it is the iOS/Android settings convention) |
| A list of independent items, any number on | **Checkbox group** | `<fieldset><legend>` + checkboxes | Space each, Tab between | not radios: radios force exactly one |
| A list with a "select all" | **Tri-state checkbox** | parent checkbox with the `indeterminate` **property** + `<fieldset>` | Space | mixed is the only honest state for "some" |
| Exactly one of 2–7 options, shown as a list | **Radio group** | `<fieldset><legend>` + radios, same `name` | Tab lands on the checked radio; arrows move **and** check | not a `<select>`: with ≤ 5 options, showing all of them costs one tap less |
| Exactly one of 2–5 short options that changes the **same** view (Week / Month / Year, the three worlds as a filter) | **Segmented control = radio group** | native radios styled as joined segments | same as a radio group | **not tabs** (`patterns/tabs.md`): there are no panels; the content re-renders in place |
| An action button that stays pressed (Bold, Pin, Mute) | **Toggle button** | `<button aria-pressed="false">` | Space / Enter | the label names the action, not a state; switches are only binary, a toggle button can be "mixed" (`aria-pressed="mixed"`, APG Switch page: toggle buttons and checkboxes may have a middle state, switches may not) |
| Several joined toggle buttons (B / I / U) | **Toggle button group** | `role="group"` (or a toolbar) of `aria-pressed` buttons | Tab between, or a toolbar's arrow keys | multi-select, so not a radio group |
| A checkable item inside a menu | `menuitemcheckbox` / `menuitemradio` | see `patterns/menu.md` | the menu's keys | the one place a non-input toggle is required |

**Which world am I in?** The Alt. Ego world switcher that changes the whole screen is navigation (`patterns/tabs.md`: `<nav>` + `aria-current="page"`). A three-world **filter** on a list (show Astra entries only) is a segmented control. The recipe uses the worlds for the segmented demo because the re-tint shows; the shell stays navigation.

## The contract (APG)

From the three APG pattern pages fetched 2026-10-18, plus ARIA in HTML (W3C, fetched) for what a native input may carry.

**Switch.**

| Item | Rule |
|---|---|
| Role | `switch` |
| State | `aria-checked="true"` on, `"false"` off. **If the switch is an `input[type="checkbox"]`, it uses the `checked` attribute/property and not `aria-checked`** (APG) |
| Name | visible text content, `aria-labelledby`, or `aria-label` |
| Label | "it is critical the label on a switch does not change when its state changes" (APG). "Notifications", not "Notifications on" / "Notifications off" |
| Groups | several switches with a visible group label: `role="group"` labelled by it, or `<fieldset>` + `<legend>` |
| Description | `aria-describedby` |
| Keys | **Space** toggles. **Enter** toggles, optional. A native checkbox does Space only |
| Values | binary only. "Switches are only used for binary input" (APG paraphrase); a third state means it is a checkbox or toggle button |

**Checkbox and tri-state checkbox.**

| Item | Rule |
|---|---|
| Role | `checkbox` (native: implicit) |
| State | dual-state: checked / not checked. Tri-state adds "partially checked": `aria-checked="mixed"` on a custom checkbox |
| Native mixed | `input.indeterminate = true`. There is **no HTML attribute** for it, and ARIA in HTML says "Authors MUST NOT use the aria-checked attribute on input type=checkbox elements". So: set the property, mirror it to your own `data-state` for CSS and tests, never to `aria-checked` |
| Group label | the group has `aria-labelledby` to its label (or `<fieldset>`/`<legend>`) |
| Keys | Space toggles. (Enter does nothing on a native checkbox; in a form it may submit) |
| Mixed activation | checking the parent checks every child, unchecking unchecks every child, and "activating the overall checkbox a third time recreates that partially checked state" (APG, for implementations that remember the partial set). The recipe remembers it |
| `aria-controls` | the pattern page does not mention it; the APG mixed example's use of it was not fetched: UNVERIFIED. The recipe sets it (harmless, points at the children) |

**Radio group (not in a toolbar).**

| Key | Behavior |
|---|---|
| Tab / Shift+Tab | into and out of the group; lands on the **checked** radio, or the first if none is checked |
| Space | checks the focused radio if it isn't already |
| ArrowRight / ArrowDown | next radio, **checks it**, wraps last → first |
| ArrowLeft / ArrowUp | previous radio, checks it, wraps first → last |

APG notes native radio groups differ by browser: with none checked, Shift+Tab may land on the **last** radio. Inside a toolbar the contract changes: arrows move between toolbar items without checking, and Space (optionally Enter) checks. Roles for a custom group: `radiogroup` container, `radio` items with `aria-checked`, both named. For native radios ARIA in HTML says the same thing as for checkboxes: "Authors MUST NOT use the aria-checked attribute on input type=radio elements". `<fieldset>` is `role="group"` implicitly and `radiogroup` is an allowed role on it (ARIA in HTML); a `<fieldset>` + `<legend>` around native radios needs no role at all.

**Toggle button.** `aria-pressed="true|false"` on a `<button>` (ARIA in HTML lists `button` "if used with aria-pressed" as an allowed role even on `input type=checkbox`). The APG button pattern page was not fetched this session: its key table is UNVERIFIED; the native `<button>` gives Enter (keydown) and Space (keyup) activation.

**Where APG is silent and a phone needs more.**
- **Touch fires `click`**; VoiceOver/TalkBack double-tap fires `click`. Native inputs toggle on `click`, so every path ends in the same `change` event. A custom `<button role="switch">` must handle the same `click` and keep the hidden form input in sync.
- **Label click toggles the input** only for a real `<label>` (wrapping, or `for=`). That is the 48px target on a phone without making the visual control 48px.
- **WebKit does not focus a `<button>` on click** (CONTRACT engine fact). The same rule very likely covers checkboxes and radios (macOS Safari behavior; for inputs: UNVERIFIED in the harness). The recipe's tests therefore focus with `press … on` before using arrow keys, and nothing in the recipe depends on click-to-focus.
- **Screen-reader output.** A native `role="switch"` checkbox is announced as a switch with on/off where the screen reader supports the role (exact VoiceOver/TalkBack wording: UNVERIFIED on device). An indeterminate native checkbox is exposed as "mixed" / "partially checked" through the platform accessibility API (wording UNVERIFIED on device).
- **State restore.** Browsers restore `checked` on back/forward and reload; they do not restore `indeterminate`. Recompute the parent from the children on load (the recipe calls `render(fromKids())` at startup).

## Numbers canon

| Quantity | Value found | Source | We use | Reason |
|---|---|---|---|---|
| Switch track | **52 × 32 px**, outline **2px** | material-web `_md-comp-switch.scss` (v0_192) | 52 × 32, 2px inset outline | matches M3; 32px is a comfortable thumb on a phone |
| Switch handle | off **16px**, on **24px**, pressed **28px**, with-icon 24px | same | 16 / 24 / 28 | the size change is a non-color on/off cue |
| Switch icon | 16px (selected and unselected) | same | none | the "On/Off" word does the job without icon assets |
| Switch state layer | **40px** circle | same | not drawn | Alt. Ego uses the ring + press size instead of a halo |
| Disabled | track opacity **0.12**, unselected handle **0.38**, icon 0.38 | same | 0.38 on the whole control | one rule; check the label still reads |
| State-layer opacities | hover 0.08, focus 0.10, pressed 0.10 | `material-3.md` (`StateTokens`) | hover lightens the label only | an 8% layer on a dark surface is nearly invisible (`material-3.md` gotcha) |
| React Aria switch | track `h-5 w-9` (20 × 36px), handle `h-4 w-4` (16px), `duration-200`; vanilla: pressed handle `scale: 1.2 1`, ring `outline: 2px solid; outline-offset: 2px` | React Aria Switch docs | 200ms | same duration as M3 short4 |
| Pico switch | 2.25em × 1.25em (36 × 20px at 16px); checkbox/radio 1.25em (~20px) | `pico.md` | n/a | proof that the **visual** can be small if the label is the 48px target |
| Hit target | WCAG 2.2 AA 2.5.8: 24px (via size or spacing); Kenneth's floor 48px | `pico.md`, CONTRACT | **the input box itself is 48px tall** (switch 68 × 48, checkbox/radio 48 × 48) and its label row is 48px tall | the control is a full target even with no label beside it (tables, toolbars) |
| How the 48px is built | transparent border + `background-clip: padding-box` | recipe | switch `border: 8px`, checkbox/radio `border: 12px` | no wrapper, no pseudo-element, works on every engine; inset `box-shadow` paints inside the padding edge |
| Checkbox / radio visual | 24 × 24, checkbox inner radius 6px, radio dot 12px | recipe | | 24px meets 2.5.8 on its own |
| Off-state outline | `#8C8CA3` on `#0B0B12` ≈ 5.8:1 | computed (WCAG luminance) | ≥ 3:1 required (WCAG 1.4.11 non-text) | the off state must be visible without the fill |
| Ink on the accent | `#0B0B12` | CONTRACT | thumb, check, dash, selected-segment label | violet, cyan and gold are all light |
| Thumb travel | 20px (centre 16 → 36) | recipe | `background-position: 0% → 100%` over 200ms | |
| Duration / easing | M3 short4 200ms, standard `cubic-bezier(0.2, 0, 0, 1)` | `material-3.md` | **200ms** toggles, **240ms** segment indicator | the indicator travels ~116px, the thumb 20px |
| Focus ring | Carbon `outline: 2px solid; outline-offset: -2px` | `carbon.md` | 2px, drawn 2px outside the visual shape (`outline-offset: -6px` switch, `-10px` checkbox/radio) | the ring hugs the visible control, not the invisible 48px box |
| Segments | 2–5; 3 at 390px = ~116px each | `patterns/tabs.md` arithmetic | 48px tall, 4px track padding, 10px inner radius | |

## How the best libraries do it

| Library | Element it renders | Form participation | State API | Gets right | Watch out |
|---|---|---|---|---|---|
| **Native / Pico** (`pico.md`) | the `<input>` itself; `role="switch"` on a checkbox *is* Pico's switch API | built in | `checked`, `indeterminate`, `change` | "ARIA as the styling API": the a11y state and the visual state are the same attribute, so they can't drift | Pico's 20px boxes rely on the label for size; Pico is DON'T ADOPT for Alt. Ego (`pico.md`), steal the idea |
| **Radix** Checkbox / Switch (docs) | a button (`Checkbox.unstable_Trigger` "a button that wraps the Indicator"); Switch element not named in the docs | a visually hidden `input` rendered **only when inside a `form`** (the `BubbleInput`; `unstable_Provider` / `unstable_BubbleInput` to control it) | `checked: boolean \| 'indeterminate'`, `onCheckedChange` (typed only as `function` in the docs; that it receives the new state and no DOM event is UNVERIFIED from source), `data-state="checked\|unchecked\|indeterminate"` | Switch toggles on Space **and** Enter; `'indeterminate'` is a first-class value | no native `change` event on the visible element; a form outside a `<form>` tag (e.g. `form=` association) is not covered by the docs (no `form` prop listed) |
| **Base UI** Switch (docs) | a `<span>` "and a hidden `<input>` beside"; `nativeButton` when you `render` a real button | the hidden input, `name`, `value` (default "on"), **`uncheckedValue`** (submit something when off), `form`, `inputRef` | `onCheckedChange(checked, eventDetails)`; boolean attrs `data-checked` / `data-unchecked` / `data-disabled` / `data-readonly` / `data-required`; Thumb mirrors them | `uncheckedValue` solves the classic "unchecked boxes submit nothing" problem; `eventDetails` gives the event back | the focusable thing is a span with a role, not the input; shadcn's default base since July 2026 (`shadcn.md`), so shadcn's Switch is this |
| **React Aria** Switch (docs) | `SwitchButton` renders a **`<label>`** around a hidden input ("HiddenInput" in its CSS) | native: `name`, `value`, `form`, `validationBehavior: 'native'` default | `isSelected`, `onChange(isSelected)`; `data-selected`, `data-pressed`, `data-focus-visible`, `data-disabled`, `data-invalid`; `isReadOnly` | **the input is real**, so form, autofill and AT are native; this is the native-input architecture with React state on top | the visible track is a styled div; its 48px is your job |
| **Headless UI** (`headless-ui.md`) | Checkbox, Radio Group, Switch are listed form components; elements and props not detailed in the reference | UNVERIFIED | UNVERIFIED | fine for Tailwind prototypes (`headless-ui.md` verdict) | API frozen |
| **Ark / Zag** (`ark-zag.md`) | switch/checkbox/radio machines not covered by the reference: UNVERIFIED | | | | if PRISM vendors Zag, toggles do **not** need it: native inputs are smaller than any machine |
| **Material 3** (material-web tokens) | the numbers above | | | handle grows 16 → 24 → 28 on select/press: the state is legible without color | its 40px state layer halo is the Android look; not Alt. Ego's |
| **Carbon** (`carbon.md`) | toggle, checkbox, radio not studied; the segmented control is a separate **content switcher** (it has its own component tokens and uses `$focus-inset`) | | | separating content switcher from tabs matches our segmented = radio-group ruling (Carbon's own roles for it: UNVERIFIED) | |
| **Fluent 2** (`fluent-2.md`) | toggles not studied: UNVERIFIED | | | steal the focus-ring and forced-colors discipline (`fluent-2.md`) | |
| **coss / Origin UI** (`origin-ui.md`) | draws a field's ring from the parent with `has-focus-visible:` | | | parent-level focus styling | `:has()` is iOS 15.4 (`platform-css.md`); the recipe needs no `:has()` at all |

**Where they disagree, and our side.**
1. **Button + hidden input (Radix, Base UI) vs input underneath (React Aria, native).** The first family must keep two elements in sync and re-implement Space/Enter, label click, `required`, reset and restore; Radix only renders the input inside a `<form>`. The second gets all of it from the engine. **We take the input.** For a vanilla app it is also less code: the recipe's switch has zero JS.
2. **Enter on a switch.** Radix toggles on Enter; a native checkbox does not (APG lists Enter as optional). Do not add an Enter handler to a native switch inside a form: Enter is the implicit-submit key there. Outside a form, adding it is allowed but unnecessary.
3. **`aria-checked` on a native input.** Never. APG Switch and ARIA in HTML both say so. Libraries that use a button must set it; that is a cost of the button, not a pattern to copy onto inputs.
4. **Mixed state value.** Radix uses `'indeterminate'`, ARIA says `mixed`, the DOM says `indeterminate` (property). Use the DOM property on the input and name your mirror `data-state="mixed"` so CSS reads like ARIA.
5. **Unchecked submit value.** Native checkboxes submit nothing when off. Base UI's `uncheckedValue` fixes it; vanilla: read `input.checked` in the submit handler, or add a hidden `name=x value=off` input before the checkbox (the checkbox's value wins when checked if your server takes the last value: server-dependent).

## Phone specifics

- **48px without a 48px-looking control.** The input box is the target (68 × 48 switch, 48 × 48 checkbox/radio); a transparent border makes the visual 52 × 32 / 24 × 24. The `<label>` row is a second, bigger target. `touch-action: manipulation` removes the double-tap-zoom delay; `-webkit-tap-highlight-color: transparent` removes iOS's grey flash.
- **iOS 15.0 floor.** `appearance` unprefixed is Safari/iOS **15.4** (BCD `css/properties/appearance.json`); `-webkit-appearance: none` works from iOS 1 (prefixed row) → write both, prefixed first: **ships as-is**. `:focus-visible` is iOS 15.4 → the `:focus` + `:focus:not(:focus-visible)` pair in a separate rule: **ships with fallback** (ring on every focus on 15.0–15.3). `:has()` 15.4: not used. `accent-color`: BCD's Safari rows disagree (26.2 vs 15.4, `platform-css.md`), so tinting native checkboxes with it is **not** a safe path on iOS 15; drawing them with `appearance: none` is. The `:indeterminate` pseudo-class and the `indeterminate` property are long-standing (exact Safari version not in BCD's checkbox file: UNVERIFIED), and the recipe also styles `[data-state="mixed"]` so it does not depend on the pseudo-class.
- **Native iOS switch.** Safari added a `switch` attribute on `<input type="checkbox">` that renders the iOS switch natively (Safari 17.4: UNVERIFIED, BCD's checkbox file has no subfeature for it). It would be **blocked until floor ≥ iOS 17.4** and it draws iOS's look, not Alt. Ego's; keep `role="switch"` + custom styling.
- **Pseudo-elements on inputs.** The recipe draws thumb, check and dash with background layers instead of `::before`/`::after` on the input. Pseudo-elements on `appearance: none` checkboxes work in Blink and WebKit (Pico relies on it for its switch thumb), but backgrounds need no engine leniency at all.
- **VoiceOver / TalkBack.** Swipe reaches each input once (the label text is its name; the "On/Off" word is `aria-hidden` so it is not read twice). The group label comes from `<legend>`. The count line ("1 of 3 selected") is attached to the parent with `aria-describedby`.
- **Android hardware back.** Toggles do not push history. A segmented control that filters a list may update the URL with `history.replaceState`, never `pushState`.
- **Haptics.** UISwitch gives a light haptic; a WebView does not. Capacitor's Haptics plugin can add one on `change` (plugin API: UNVERIFIED this session); keep it optional.
- **Safe areas.** Toggles are inline; only a sticky bottom bar of toggles needs `max(8px, env(safe-area-inset-bottom))` (Android WebView < 140 reads 0px, CONTRACT).

## Failure modes

| Bug everyone ships | Symptom | Fix |
|---|---|---|
| `aria-checked` on a native checkbox/radio | a stale `aria-checked="false"` contradicts `checked`, AT reads the wrong state | never set it (ARIA in HTML MUST NOT); the input's own state maps |
| Visually-hidden input + fake div, label not wired | tapping the visual does nothing, or VoiceOver focuses an invisible 1px box | style the input itself (`appearance: none`), or make the overlay input cover the visual exactly (recipe's segments) |
| `appearance: none` without the prefix | iOS 15.0–15.3 draws the native checkbox under your styling | `-webkit-appearance: none; appearance: none;` |
| Label text changes with state ("Turn on" → "Turn off") | AT announces a new name plus a state that contradicts it | constant label (APG); state shown by the control |
| On/off by color alone | colorblind users and forced colors cannot tell; a light accent on a light theme vanishes | thumb position + size, fill vs outline, an "On/Off" word, system colors in forced colors |
| Off state invisible on dark | a dark track on a dark card: is it even a control? | ≥ 3:1 outline in the off state (1.4.11) |
| Visual control is the only target | a 20px box on a phone | 48px input box via transparent border, and a 48px label row |
| `indeterminate` set in HTML | `<input indeterminate>` does nothing (no such attribute) | set the property in JS; re-derive on load |
| Mixed parent after back/forward | children restored, parent drawn unchecked | recompute from children at startup |
| Parent click goes mixed → unchecked | users expect "select all" first | mixed → all → none → saved partial (APG) |
| `aria-checked="mixed"` on a native parent for tests | invalid ARIA; screen readers may read both | mirror to `data-state`; test `:indeterminate` or `data-state` |
| Custom radio group with JS roving | arrows that move focus but don't check, or check twice; Tab visits every radio | native radios with one `name`: the engine roves and checks |
| Radios grouped by layout, not `name` | arrows jump into another question | each group has its own `name`; each group sits in its own `<fieldset>` |
| Segmented control built as `role="tablist"` | "tab 1 of 3" with no panels | radio group (`patterns/tabs.md`) |
| Segment fill drawn on the label with `:has(:checked)` | iOS 15.0–15.3 shows no selection | `input:checked + span` and a JS-moved indicator; no `:has()` |
| Switch inside a form with a Save button | the user flips it and leaves; nothing saved | a switch applies immediately; in a form use a checkbox |
| Enter handler added to a native switch in a form | Enter both toggles and submits | Space only, or handle Enter only outside forms |
| Transition on `left`/`margin` for the thumb | layout every frame | `background-position` on a 52px box (paint-only, tiny) or `transform` on a pseudo-element |
| Ring drawn on the 48px box | a big square ring around a small control | negative `outline-offset` so the ring hugs the visual |
| Toggle button's pressed state as color only | can't tell pressed in forced colors | filled vs outlined icon + `Highlight` in forced colors |

## The recipe

`recipes/toggles.html` (source of truth, ~455 lines, zero dependencies) holds five controls on one dark page, all re-tinted by `--w-accent`:

1. **Switch**: `<input type="checkbox" role="switch">` with a `<label for>`. Zero JS. 68 × 48 box, 52 × 32 track, radial-gradient thumb that slides by `background-position` and grows 16 → 24 (28 while pressed). An `aria-hidden` "On/Off" word via `:checked + .sw-state::before`.
2. **Select-all**: parent + three children in a `<fieldset>`. `render()` sets `indeterminate`, `checked` and `data-state`; the parent cycles mixed → all → none → the saved partial set; a count line is the parent's description.
3. **Radio group**: three native radios. No JS.
4. **Segmented control**: three native radios, each `position: absolute; inset: 0` over its segment, transparent; the label span above it has `pointer-events: none`. A `::before` indicator on the track moves by `translateX(calc(var(--i) * 100%))`; `change` sets `--i` and `data-world` on `<html>` (re-tinting the whole page). Without JS, the checked input fills itself.
5. **Toggle button**: `<button aria-pressed>`; click flips it; the star fills when pressed; the text never changes.

**Feature ladder.** Nothing in the recipe needs a post-iOS-15.0 API, so the modern path and the `--floor` path are the same code. The only progressive pieces are CSS:

| Condition | Path |
|---|---|
| `:focus-visible` parses (iOS 15.4+, Chrome 86+) | ring on keyboard focus only |
| it doesn't (iOS 15.0–15.3) | the `:not(:focus-visible)` rule is dropped, ring on every focus |
| `prefers-reduced-motion: reduce` | all toggle transitions `none`; thumb and indicator jump |
| `forced-colors: active` | switch and segments redraw with `Canvas` / `CanvasText` / `Highlight` / `HighlightText` (`forced-color-adjust: none`); checkbox and radio get `appearance: auto` back so the OS draws checked, mixed and radio itself |
| JS missing | switch, checkboxes, radios and segments still work and submit; the parent never goes mixed, the indicator is replaced by the checked segment's own fill |

**Test plan** (embedded `#recipe-test`, 55 steps): the switch has `role="switch"` and no `aria-checked`; Space toggles it (`css:[data-test=switch]:checked`) and keeps focus; clicking the label toggles it back. Checking one child makes the parent `data-state="mixed"` **and** `:indeterminate`, with no `aria-checked`, and the count says "1 of 3"; the parent then goes all (3 children checked, not indeterminate) → none (0) → the saved partial set (child 1 only); Space on the mixed parent checks all; unchecking and re-checking a child goes mixed → checked. ArrowRight on the first radio focuses **and** checks the second and unchecks the first; ArrowLeft returns. Clicking the Higher-Self segment sets `html[data-world="higher"]` and the label text; ArrowRight from it focuses Brotherhood and sets `data-world="brother"`. The toggle button flips `aria-pressed` on click, Space and Enter, and its text stays "Pin to Today". `targets48` covers `button, input, label`.

**Key code.**

```css
.switch {
  -webkit-appearance: none; appearance: none;        /* prefix first: iOS 15.0 */
  width: 68px; height: 48px;                         /* the hit area */
  border: 8px solid transparent; border-radius: 24px;/* leaves a 52x32 track, 16px inner radius */
  background-clip: padding-box; background-origin: padding-box;
  box-shadow: inset 0 0 0 2px var(--outline);        /* off: outline track */
  background-image: radial-gradient(circle 8px, var(--outline) 94%, transparent 100%);
  background-repeat: no-repeat; background-size: 32px 32px; background-position: 0% 50%;
  transition: background-position 200ms var(--ease), background-color 200ms var(--ease), box-shadow 200ms var(--ease);
}
.switch:checked {
  background-color: var(--w-accent); box-shadow: inset 0 0 0 2px var(--w-accent);
  background-image: radial-gradient(circle 12px, var(--on-accent) 94%, transparent 100%);
  background-position: 100% 50%;
}
.check { /* same 48px trick, border: 12px, radius 18px -> 24px box */ }
.check:indeterminate, .check[data-state="mixed"] {
  background-color: var(--w-accent);
  background-size: 12px 2px; background-image: linear-gradient(var(--on-accent), var(--on-accent));
}
.seg-item input { -webkit-appearance: none; appearance: none; position: absolute; top: 0; right: 0; bottom: 0; left: 0;
  width: 100%; height: 100%; margin: 0; background: transparent; z-index: 1; }
.seg-item span { position: relative; z-index: 2; pointer-events: none; }
.seg-item input:checked + span { color: var(--on-accent); }
.switch:focus { outline: 2px solid var(--w-accent); outline-offset: -6px; }
.switch:focus:not(:focus-visible) { outline: none; }  /* its own rule: dropped where it doesn't parse */
@media (prefers-reduced-motion: reduce) { .switch, .check, .radio { transition: none; } }
@media (forced-colors: active) {
  .check, .radio { -webkit-appearance: auto; appearance: auto; width: 24px; height: 24px; margin: 12px; border: 0; box-shadow: none; background: none; }
}
```

```js
function render(state) {                      // 'unchecked' | 'mixed' | 'checked'
  parent.indeterminate = state === 'mixed';   // property only; no attribute exists
  parent.checked = state === 'checked';
  parent.setAttribute('data-state', state);   // mirror for CSS + tests. Never aria-checked on an input.
}
kids.forEach(k => k.addEventListener('change', () => {
  const s = fromKids();                       // 0 -> unchecked, all -> checked, else mixed
  saved = s === 'mixed' ? kids.map(x => x.checked) : null;
  render(s);
}));
parent.addEventListener('change', () => {     // the browser already toggled; impose the APG cycle
  const was = parent.getAttribute('data-state');
  const next = was === 'mixed' ? 'checked' : was === 'checked' ? 'unchecked' : (saved ? 'mixed' : 'checked');
  kids.forEach((k, i) => { k.checked = next === 'mixed' ? saved[i] : next === 'checked'; });
  render(next);
});
render(fromKids());                           // indeterminate is not restored by the browser

seg.addEventListener('change', () => {        // radios already did focus + check + roving
  const i = inputs.findIndex(r => r.checked);
  seg.style.setProperty('--i', i);
  document.documentElement.dataset.world = inputs[i].value;   // astra | higher | brother
});
pin.addEventListener('click', () =>
  pin.setAttribute('aria-pressed', pin.getAttribute('aria-pressed') === 'true' ? 'false' : 'true'));
```

## Per surface

- **Alt. Ego (vanilla, Capacitor, iOS 15.0 floor).** The recipe as-is. Copy the classes (`.switch`, `.check`, `.radio`, `.seg`, `.tbtn`); they read only `--w-accent`, `--outline`, `--on-accent`, `--ease`, `--dur`. Worlds: set `data-world` on whichever ancestor owns the accent (the recipe uses `<html>`). No Zag needed for toggles even if PRISM vendors Zag for dialog/tabs: a native input is smaller than any state machine. Settings screens: switches; onboarding questionnaires (Astra intake): radio groups and checkbox groups in `<fieldset>`s, so the answers serialize with `FormData`.
- **Next.js production (shadcn on Base UI).** `Switch` / `Checkbox` / `RadioGroup` / `ToggleGroup` from shadcn render Base UI's span + hidden input. Props that matter: `name` (or nothing submits), **`uncheckedValue`** on Switch when the server needs an explicit "off", `form` for inputs outside the `<form>`, `inputRef` when a test or a library needs the real input, `onCheckedChange(checked, eventDetails)`. For the tri-state parent, drive `checked`/`indeterminate` from the children the same way as the recipe (Base UI Checkbox's exact indeterminate prop name: UNVERIFIED, not fetched). Size: give the root `min-h-12 min-w-12` or wrap it in a 48px `<label>`. On the Radix base (`-b radix`): `checked="indeterminate"`, and remember the hidden input exists only inside a `<form>`. Where you need a real input under the visual (autofill, a plain `<form action>`): React Aria's Switch/Checkbox, or a native input with Tailwind classes copied from the recipe.
- **Prototypes (React + Tailwind + Motion).** Native inputs with `appearance-none` classes; animate the thumb with CSS, not Motion; a Motion `layoutId` indicator is fine for the segmented control (`motion.md`), inside `MotionConfig reducedMotion="user"`.
- **One-file tools / cockpits.** The recipe, denser: drop the label rows to 40px only on desktop-only tools, keep 48px on anything that opens on a phone (Tailscale cockpit). Toolbars of filters are toggle buttons (`aria-pressed`) in a `role="group"`; a "view: table / board" switch is a segmented control.

## Sources

- https://www.w3.org/WAI/ARIA/apg/patterns/switch/
- https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/
- https://www.w3.org/WAI/ARIA/apg/patterns/radio/
- https://www.w3.org/TR/html-aria/ (first 100k characters: checkbox/radio/fieldset rows and the `aria-checked` MUST NOT rules)
- https://www.radix-ui.com/primitives/docs/components/checkbox
- https://www.radix-ui.com/primitives/docs/components/switch
- https://base-ui.com/react/components/switch
- https://react-aria.adobe.com/Switch
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/v0_192/_md-comp-switch.scss
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/appearance.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/html/elements/input/checkbox.json (no subfeatures: no `switch` attribute or `indeterminate` rows)
- Existing references cited by file name: `pico.md`, `material-3.md`, `carbon.md`, `fluent-2.md`, `origin-ui.md`, `headless-ui.md`, `ark-zag.md`, `shadcn.md`, `motion.md`, `platform-css.md`, `platform-forms-input.md`, plus `patterns/tabs.md`, `patterns/menu.md`, CONTRACT.md, `areas/learning/altego-ui/principles.md`
