# Pattern: Select (native `<select>` vs custom select-only combobox)

> Verified 2026-10-18 · APG: https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-select-only/ + https://www.w3.org/WAI/ARIA/apg/patterns/listbox/ · recipe: recipes/select.html (harness status filled in by JARVIS)

Pick one value from a short, closed list, with no typing into a text field. **On a phone, the native `<select>` wins almost every time**: iOS opens the OS wheel picker, Android the system dialog, screen readers get a control they already know, autofill works, and it costs 0 KB of JS. Build a custom select only when the options need content the OS picker cannot render (an icon, a swatch, a second line, a lock badge) or the brand demands a styled popup. "It looks nicer" is not enough on its own: the trigger can be styled either way (recipe part 1); only the popup can't.

## 1. Pick the right pattern

| You need | Use | Not |
|---|---|---|
| 1 of ≤ ~15 plain-text values, any surface | **native `<select>`**, styled trigger (recipe part 1) | a custom widget: you rebuild the OS picker worse |
| Autofill matters (country, state, month, card expiry) | **native `<select>` with `autocomplete`** | a custom select: a hidden `<input>` is never autofilled |
| Options need an icon, swatch, avatar, description line, lock badge, or the world-tinted popup | **custom select-only combobox** (recipe part 2) | `role=menu`: a menu runs actions, it doesn't hold a value |
| 15 to ~3,000 values, user knows roughly what they want | editable combobox (`patterns/combobox.md`) | either select: scrolling 200 rows on a wheel is worse than typing 3 letters |
| 2 to 5 mutually exclusive values, all worth seeing at once | radio group or segmented control (`patterns/tabs.md` neighbor) | a select: hides the choices behind a tap |
| The list is always visible inline, no popup | listbox (`role=listbox` alone, APG listbox pattern) | a combobox |
| Pick many | checkboxes (≤ ~8) or a multi-select listbox/combobox (Zag, Base UI `multiple`, Headless UI `multiple`) | `<select multiple>`: desktop needs Ctrl/Cmd-click, which nobody knows |
| A button opens actions ("Sort by" that re-sorts immediately and holds no form value) | menu button (`patterns/menu.md`) | a select |
| Stylable native select popup | `appearance: base-select` + `::picker(select)`: Chrome 135, Safari/iOS 27 (`platform-forms-input.md` §7) | for Alt. Ego: **blocked until floor ≥ iOS 27** |

Rule of thumb: native unless you can name the option content the OS can't draw. If you can, the custom select below, and keep a native fallback in mind for autofill fields.

## 2. The contract (APG)

**Roles and properties** (select-only example + listbox pattern, fetched):

| Element | Attribute | Value / rule |
|---|---|---|
| trigger (a focusable `div`, not an `<input>`) | `role` | `combobox`; `tabindex="0"` |
| trigger | `aria-labelledby` | the visible label's id. A `<span>` label does nothing on click, so focus the trigger from the label's click (recipe) |
| trigger | `aria-controls` | the listbox id |
| trigger | `aria-expanded` | `true` / `false` |
| trigger | `aria-activedescendant` | id of the visually focused option while open; the APG script clears it on close |
| trigger | text content | the current value's label (that's what a screen reader reads as the value) |
| popup | `role` | `listbox`, `aria-labelledby` the same label |
| options | `role` | `option`, text content is the name. APG listbox: keep names short; long or shared-prefix names slow screen-reader users |
| options | `aria-selected` | listbox pattern: `true` on selected options, `false` on selectable unselected ones; use `aria-selected` or `aria-checked`, never both. The APG script's `selectOption` sets `true` on the chosen option and `false` on all others (the committed value, not the highlight; the page prose is muddled on this) |
| disabled option | `aria-disabled="true"` | **APG is silent** on both pages fetched. See "disabled" below |

**Keyboard** (DOM focus stays on the trigger; from the fetched page and the APG `select-only.js` source):

| Key | Listbox closed | Listbox open |
|---|---|---|
| ArrowDown | open, visual focus on the current value (no change) | next option; **stops** at the last (no wrap) |
| ArrowUp | page prose: open and focus the first option; the script maps it to plain Open like ArrowDown. **We follow the script** (open on the current value) | previous option; stops at the first |
| Alt+ArrowDown | open without moving focus or changing the value | no-op |
| Alt+ArrowUp | no-op | **select the focused option and close** |
| Enter, Space | open, no change | select the focused option, close, focus stays on the trigger |
| Home / End | open and focus first / last | first / last option. Listbox pattern: "strongly recommended for lists with more than five options" |
| PageUp / PageDown | no-op | jump **10** options (`pageSize` 10), clamped to first/last |
| Printable chars | open and focus the first match | type-ahead: case-insensitive prefix match; keys within **500 ms** build one string (`getSearchString` resets after 500 ms); repeating one letter cycles through options starting with it; a miss clears the buffer. Listbox pattern: type-ahead "recommended for all listboxes, especially those with more than seven options" |
| Escape | no-op | close, value unchanged |
| Tab | normal | **select the focused option, close, and move focus on**. The APG page itself notes this differs from native `<select>`, which closes without moving focus. In the script it's implemented by blur: `onComboBlur` selects the active option when the list is open |

**Disabled options.** APG doesn't say. Headless UI skips them (every key "focuses the previous/next/first/last **non-disabled** item"); React Aria says disabled items "cannot be selected, focused, or otherwise interacted with." **We skip them** for arrows, Home/End, Page keys and type-ahead, render them visibly dimmed with a "Locked" badge, and ignore taps on them. Cost: a screen-reader user arrowing through never hears the locked option. Put the reason in visible text that the trigger references (`aria-describedby`, the recipe's hint "Craft unlocks at level 3").

**Where APG is silent and phones need more:** touch (no arrow keys: swipe order and the tap target are the whole UX), outside-tap behavior (the APG blur rule would *commit* on an outside tap; see section 4), Android hardware back, autofill, and where the popup goes when the trigger is low on the screen.

## 3. Numbers canon

| Number | Value we use | Source / reason |
|---|---|---|
| Trigger height / font | **48px / 16px** (native and custom) | CONTRACT 48px floor; 16px avoids iOS focus zoom (`platform-forms-input.md` §13; held UNVERIFIED on device there) |
| Option row | **48px** min | CONTRACT; React Aria's own Select example uses `min-h-12` = 48px (`react-aria.md`) |
| Native chevron | 20×20 SVG, `right:14px`, `pointer-events:none`, trigger `padding-right:48px` | taps fall through to the `<select>`; text never runs under the chevron |
| Popup max height | **296px** = 6 rows + 8px list padding, clamped to the room on the chosen side, min 2 rows | same 6-row rule as `patterns/combobox.md`; 8 options scroll so the list visibly continues |
| Gap trigger → popup | 6px | `patterns/combobox.md`, `platform-overlays.md`. Libraries: Radix `sideOffset` 0, Base UI `sideOffset` 0, Zag `gutter` 8, Headless UI `anchor.gap` 0 |
| Viewport padding for flip math | 8px | Radix `collisionPadding` **10**, Base UI **5**, Headless UI `anchor.padding` **0**. 8 keeps the shadow off the edge |
| Type-ahead buffer | **500 ms** | APG `select-only.js`. Headless UI's timeout isn't documented (`headless-ui.md` used 350 ms, our own guess); `patterns/menu.md` recipe uses 500 |
| Page jump | **10** options | APG `pageSize` |
| Enter animation | 140ms, `cubic-bezier(.2,.8,.2,1)`, opacity + 4px translate toward the open side; no exit animation | under the harness 300ms cap; instant hide keeps `aria-expanded` and visibility in sync |
| Reduced motion | no popup animation, no chevron transition | CONTRACT |
| z-index | 20 | same as combobox; not in the top layer on either path |

## 4. How the best libraries do it

| Library | Component | Gets right | Disagrees / watch |
|---|---|---|---|
| **Radix** (MIT, `radix.md`) | `Select` | Renders a visually hidden native `select` for form submission (`name`, `required`, `disabled`, `value`, `defaultValue`); typeahead; `DismissableLayer` stack, so a Select inside a Dialog closes first | **`position="item-aligned"` is the default**: the content is positioned "relative to the active item", macOS style, covering the trigger. `"popper"` enables `side`/`sideOffset`/`align` and the `--radix-select-*` vars (popper only). Popper defaults: `side` bottom, `align` start, `sideOffset` 0, `collisionPadding` 10, `avoidCollisions` true, `sticky` partial. Space on the trigger focuses the selected item but **Enter focuses the first item** (APG: both open on the current value). Hides the native scrollbar; ScrollUp/Down buttons instead. `autoComplete` not documented |
| **Base UI** (MIT, `base-ui.md`; shadcn's default base) | `Select` | `name`, `form`, `autoComplete`, `required`, `inputRef` for the hidden input; `Item.label` is the type-ahead text; vars `--anchor-width`, `--available-height`, `--transform-origin`; `data-placeholder` on the trigger; `multiple` | `alignItemWithTrigger` **defaults to `true`** (item-aligned) but is **disabled when opened by touch**, falls back when there's no vertical room, and needs the trigger ≥ 20px from both viewport edges; `side`/`align` are ignored while it's active. `modal` **defaults to `true`** (scroll lock, outside pointer blocked; on touch outside taps blocked, page still scrolls). `highlightItemOnHover` true. Defaults `side` bottom, `align` **center**, `collisionPadding` 5 |
| **React Aria** (Apache-2.0, `react-aria.md`) | `Select` (+ `useSelect`) | `disabledKeys`: disabled items "cannot be selected, focused, or otherwise interacted with"; `validationBehavior` default `'native'` (blocks submit through HTML validation), `'aria'` alternative; `name` submits the selected item's **id**; `autoComplete`; `useSelect` returns `hiddenSelectProps` "for the hidden select element" | How `HiddenSelect` serves autofill is not on the pages fetched: UNVERIFIED (read `HiddenSelect.tsx` to verify). Keyboard is "the ListBox's"; details not on the Select page |
| **Headless UI** (MIT, maintenance mode, `headless-ui.md`) | `Listbox` | `name` renders hidden inputs, objects split into bracket names (`assignee[id]`); `form` prop; `by` for object equality; disabled skipped by every key; `--button-width` to match the trigger | Space/ArrowDown/ArrowUp open on the selected item, but **Enter on the closed button submits the parent form** (APG opens). Home/**PageUp** = first, End/**PageDown** = last (APG: Page keys jump 10). `modal` **defaults to `true`** (scroll lock, focus trap, inert outside). `anchor` gap/offset/padding all 0, and `anchor` forces a portal |
| **Ark / Zag** (`@zag-js/select`, MIT, `ark-zag.md`) | select machine, vanilla adapter | Framework-free (Alt. Ego's adoption path). A real hidden `<select>` is synced on every change (`syncSelectElement`), fires a bubbling `change` event, and tracks **form reset** and **fieldset disabled** (`trackFormControl`) — the parts hand-rolled versions forget | Defaults: `loopFocus: false`, `closeOnSelect: !multiple`, `positioning: { placement: "bottom-start", gutter: 8 }`. **Type-ahead on the closed trigger selects directly** (`selectMatchingItem`, native-desktop style; APG opens instead). **No Tab handler; blur/outside dismiss closes without selecting** (APG: Tab selects). Typeahead timeout lives in `@zag-js/dom-query`, not read: UNVERIFIED |
| **Web Awesome** (`web-awesome.md`: `select` is in the free 3.14.0 `dist/components`) | `wa-select` + `wa-option` | Works with a plain `<form>`; `form`, `validators`, `setCustomValidity()`, `formStateRestoreCallback()`; `placement` `'bottom'` (`'top'|'bottom'`, flips to stay in the viewport); `multiple`, `with-clear`, `max-options-visible` 3; `listbox` CSS part; `--show-duration`/`--hide-duration` | Keyboard and type-ahead not documented on the page: UNVERIFIED. Shadow DOM: the listbox is styled through `::part(listbox)` only |
| **Material 3** (`material-3.md`) | exposed dropdown menu | The reference has no select/menu coverage beyond "shadow only for floating things (menu)": UNVERIFIED | n/a |
| **Platform** | `<select>` | Accessible, localized, autofill, OS picker on phones, 0 KB (`platform-forms-input.md`) | Popup unstylable until `appearance: base-select` (Chrome 135, Safari/iOS 27, Firefox 149 behind a flag) |

**Sides we take.**
1. **Popup below the trigger, never item-aligned.** Item-aligned covers the trigger and the label, depends on room above and below, and Base UI itself turns it off for touch. On a phone that's the only case that matters.
2. **APG keys, including Tab-selects and Enter-opens.** Headless UI's Enter-submits and Zag's closed type-ahead are both native-desktop habits; the APG contract is the one screen-reader users have been told to expect from this role.
3. **Outside tap closes without selecting** (Base UI, Zag, Radix behavior), not APG's blur-commits. On a phone, tapping away is "never mind".
4. **Disabled options skipped and untappable** (Headless UI, React Aria), with the reason in visible text.
5. **Non-modal.** No scroll lock or inert outside (Base UI, Headless UI and Radix popper default to modal). A short popup next to its trigger doesn't need a trap, and scroll-lock code is the most common source of iOS jump bugs. Revisit if a select lives inside a sheet that already locks.
6. **One string value in a hidden `<input>`**, plus a `change` event. If autofill matters, use the native select instead (section 5), don't reimplement Zag's hidden-select sync.

## 5. Phone specifics

- **The native picker is the feature.** iOS opens the wheel picker, Android a system dialog (`platform-forms-input.md` §7). Both sit in the thumb zone, scroll long lists with momentum and are VoiceOver/TalkBack-native; the exact iOS 15 chrome (docked wheel + Done bar) and system-font-size behavior: UNVERIFIED on device. A custom popup gives all of that up.
- **Styling the native trigger on iOS 15.** `-webkit-appearance:none` (iOS 15 reads the prefixed one) removes the gloss; then set height 48, font 16px, padding-right for the chevron, and draw the chevron as an inline SVG sibling with `pointer-events:none`. `option { background; color }` affects desktop popups only; the iOS wheel ignores it. `color-scheme: dark` keeps desktop popups dark.
- **`:focus-visible` is iOS 15.4**, so on the 15.0 floor write `:focus { outline }` then `:focus:not(:focus-visible) { outline:none }` as a separate rule: 15.0 drops the second rule and keeps the ring, newer engines hide it on pointer focus (recipe).
- **Autofill.** A native `<select>` takes `autocomplete` tokens (`autocomplete="country"`) and browsers can fill it (how Safari/Chrome match option values vs labels: UNVERIFIED, not fetched); a custom select backed by `<input type=hidden>` cannot be autofilled at all, since hidden inputs are never filled. Radix, Zag and React Aria keep a real hidden `<select>` for this reason (Zag and Radix per their docs/source; that autofill is the reason, and that browsers fill a visually-hidden select: UNVERIFIED on device). Our rule: **an autofill-able field stays native.**
- **Custom select on touch.** No arrow keys: swipe order and the 48px rows are the UX. Keep the listbox the trigger's next DOM sibling (not portaled) so VoiceOver/TalkBack swipe from the trigger into the options. `aria-activedescendant` from a non-input `div` with VoiceOver iOS: UNVERIFIED on device; Zag announces each highlight through an assertive live region on Apple devices (`patterns/combobox.md`), so add that if device testing shows silence.
- **Taps vs scrolls.** Select on `click`, never `pointerdown`/`touchstart`, so scrolling the list never picks a row. Hover highlight only for `pointerType === 'mouse'`. `mousedown` `preventDefault` on the listbox keeps DOM focus on the trigger.
- **Placement.** The popup opens below and flips above from the **visual** viewport (`visualViewport`), since an open keyboard from a previous field shrinks the visible area on iOS. Put custom selects in the upper two-thirds of a screen; near the bottom, the native wheel is strictly better.
- **Android hardware back** closes an open popup before navigating: the recipe exposes `window.selIsOpen()` / `window.selClose()` for a Capacitor `backButton` listener (plugin API UNVERIFIED this session).
- **WebKit doesn't focus on click** (CONTRACT engine facts): the recipe calls `combo.focus()` in the click handler so focus is the same in both engines.

## 6. Failure modes

| Bug | Why | Fix |
|---|---|---|
| A div-select where a native one would do | "brand" | native `<select>` with a styled trigger; custom only for option content the OS can't draw |
| Autofill skips the field | value held in `<input type=hidden>` | native select for `country`, `address-level1`, `cc-exp-month`, etc. |
| Form posts nothing | no `name`, or the hidden input never updated | hidden input with `name`, set `.value` (and the attribute), fire `change` |
| Enter on the closed trigger submits the form | trigger is a `<button>` inside a `<form>`, or Headless UI default | `div role=combobox` + `preventDefault` on Enter; APG Enter opens |
| Space opens, then keyup re-clicks | `<button>` trigger: Space activates on keyup | `div` trigger, or ignore keyup after a keydown-open (CONTRACT wave-1 lesson) |
| Held Enter opens and picks in one press | auto-repeat keydown | ignore `e.repeat` for Enter/Space |
| `aria-activedescendant` points into a hidden list | not cleared on close | clear it on close (APG script) |
| Two options `aria-selected=true`, or highlight marked selected | mixing "active" and "selected" | `aria-selected` = committed value only; highlight is `data-active` + `aria-activedescendant` |
| Type-ahead jumps to a locked option | matching ignores disabled | exclude disabled from match and from arrows/Home/End/Page |
| "fi" lands on "Finch" after "f" landed on "Finance" | every key searches from active + 1 (the APG script) | single letter: from active + 1 (cycle); real multi-char string: from active (stay on a still-matching option). Our refinement of APG |
| Popup covers the trigger and label on touch | item-aligned (Radix default, Base UI default) | popper placement below; Base UI disables item-aligned on touch already |
| Outside tap silently changes the value | APG blur-commits | outside `pointerdown` closes without committing; only Tab commits |
| Page scrolls or jumps when the popup opens on iOS | scroll lock (`modal` defaults) or `scrollIntoView` | non-modal; adjust `listbox.scrollTop` directly |
| Chevron eats taps | absolutely positioned icon above the select | `pointer-events:none` |
| Focus ring missing on iOS 15.0 | `:focus-visible` (15.4) in a shared selector list kills the rule | `:focus` rule + separate `:focus:not(:focus-visible)` rule |
| `--floor` passes but anchor path untested, or reverse | CSS `@supports` vs JS `CSS.supports` | JS-set `html.has-anchor` class (CONTRACT wave-1 lesson) |

## 7. The recipe

`recipes/select.html` has two parts in one `<form>`:

1. **Native `<select>`** (`data-test="native"`): Country with `autocomplete="country"`, `appearance:none` + `-webkit-appearance:none`, 48px, 16px, inline SVG chevron with `pointer-events:none`, iOS-15-safe focus ring.
2. **Custom select-only combobox**: "Primary focus" over 8 options (Athletics, Career, **Craft** `aria-disabled` with a Locked badge, Discipline, Family, Finance, Fitness, Mind), initial value Career, a hidden `<input name="focus">` mirroring the value, a Nickname input after it (Tab target) and a Save button that prints the submitted `FormData`.

**Feature-detection ladder**

| Path | Detect | Positioning | Engines |
|---|---|---|---|
| Modern | `CSS.supports('anchor-name: --a') && CSS.supports('top: anchor(bottom)') && CSS.supports('position-try-fallbacks: flip-block')` → `html.has-anchor` | `position: fixed; position-anchor; top: anchor(bottom); left/right: anchor(left/right)`; `position-try-fallbacks: flip-block` backstop | Chrome 125/128+, Safari/iOS 26 (`platform-overlays.md`) |
| iOS 15.0 floor | anything else | `position: absolute` inside `.sel__anchor`, `top: calc(100% + 6px)`; `data-side="top"` flips to `bottom` | everything; nothing newer than iOS 15 (`visualViewport` iOS 13) |

Both paths share the JS side choice from the visual viewport and `--sel-max`. No `<dialog>`, popover, `inert`, `color-mix()` or `:focus-visible` in a shared list. Verdict for Alt. Ego: native part **ships as-is** on iOS 15.0; custom part **ships with fallback** (the absolute path).

**Test plan** (62 steps): Career shown and the hidden input = `career` → ArrowDown on the trigger opens on the current value (`aria-activedescendant=opt-career`, `aria-expanded=true`) → ArrowDown **skips disabled Craft** to Discipline (the disabled option is skipped, not just unselectable) → ArrowUp, End (Mind), Home (Athletics) → type "cr" stays on Career (the only "cr" option is disabled, so type-ahead never matches it) → wait 600 → type "fit" walks f → Family, fi → Finance, fit → **Fitness** → Enter: list hidden, visible value "Fitness", `css:input[name=focus]` value `fitness`, `aria-expanded=false`, focus on the trigger, exactly one `aria-selected=true` → Space reopens on Fitness, ArrowUp, **Escape keeps Fitness** (text + hidden input), focus stays → Alt+ArrowDown, PageUp (Athletics), PageDown (Mind), ArrowUp ×2 → **Tab commits Finance and focus lands on Nickname** → click trigger opens with focus on it, click Athletics commits and refocuses the trigger → Save submits `focus=athletics`.

**Key code** (the file is the source of truth):

```js
const HAS_ANCHOR = !!(window.CSS && CSS.supports &&
  CSS.supports('anchor-name: --a') && CSS.supports('top: anchor(bottom)') &&
  CSS.supports('position-try-fallbacks: flip-block'));
if (HAS_ANCHOR) document.documentElement.classList.add('has-anchor');

function typeahead(ch) {                 // APG: prefix match, 500ms buffer, same-letter run cycles
  clearTimeout(bufTimer); bufTimer = setTimeout(resetBuf, 500);
  buf += ch.toLowerCase();
  let same = true; for (let c = 1; c < buf.length; c++) if (buf[c] !== buf[0]) { same = false; break; }
  const q = same ? buf[0] : buf;
  const start = same ? active + 1 : Math.max(active, 0);     // multi-char: may stay on the active option
  for (let k = 0; k < opts.length; k++) {
    const i = ((start + k) % opts.length + opts.length) % opts.length;
    if (!opts[i].disabled && opts[i].key.indexOf(q) === 0) return i;
  }
  resetBuf(); return -1;                 // APG: a miss clears the buffer
}

combo.addEventListener('keydown', (e) => {
  if (e.isComposing || e.keyCode === 229) return;
  const k = e.key;
  if (!open) {
    if (k === 'ArrowDown' || k === 'ArrowUp' || k === 'Enter' || k === ' ') {
      e.preventDefault(); if (!e.repeat) openAt(startIndex()); return;   // open on the current value
    }
    if (k === 'Home') { e.preventDefault(); openAt(first()); return; }
    if (k === 'End')  { e.preventDefault(); openAt(last());  return; }
    if (printable(e)) { e.preventDefault(); const i = typeahead(k); openAt(i >= 0 ? i : startIndex()); }
    return;
  }
  switch (k) {
    case 'ArrowDown': e.preventDefault(); if (!e.altKey) { const i = firstEnabled(active + 1, 1); if (i >= 0) setActive(i); } return;
    case 'ArrowUp': e.preventDefault(); if (e.altKey) { commit(active); return; }
      { const i = firstEnabled(active - 1, -1); if (i >= 0) setActive(i); } return;
    case 'Home': e.preventDefault(); setActive(first()); return;
    case 'End':  e.preventDefault(); setActive(last());  return;
    case 'PageUp':   e.preventDefault(); setActive(firstEnabled(Math.max(0, active - 10), 1)); return;
    case 'PageDown': e.preventDefault(); setActive(firstEnabled(Math.min(opts.length - 1, active + 10), -1)); return;
    case 'Enter': case ' ':
      if (k === ' ' && buf) { e.preventDefault(); const i = typeahead(k); if (i >= 0) setActive(i); return; }
      e.preventDefault(); if (!e.repeat) commit(active); return;
    case 'Escape': e.preventDefault(); e.stopPropagation(); close(); return;   // value unchanged
    case 'Tab': commit(active); return;                                      // APG: select, focus moves on
    default: if (printable(e)) { e.preventDefault(); const i = typeahead(k); if (i >= 0) setActive(i); }
  }
});

function commit(i) {
  if (enabled(i) && i !== selected) {
    selected = i;
    opts.forEach((o, n) => o.el.setAttribute('aria-selected', String(n === i)));
    valEl.textContent = opts[i].label;
    hidden.value = opts[i].value; hidden.setAttribute('value', opts[i].value);
    hidden.dispatchEvent(new Event('change', { bubbles: true }));
  }
  close();                                // clears aria-activedescendant, resets the type-ahead buffer
}
list.addEventListener('mousedown', (e) => e.preventDefault());   // DOM focus stays on the trigger
list.addEventListener('click', (e) => { /* enabled option → commit(i); combo.focus() */ });
document.addEventListener('pointerdown', (e) => { if (open && !root.contains(e.target)) close(); });  // no commit
```

**Re-tint.** `--w-accent` drives the focus ring, open-trigger border, active-row bar, selected text, dot and checkmark; `--w-accent-soft` is the active-row fill. Astra `#9D7FFF` / `rgba(157,127,255,.18)`, Higher-Self `#6FE2FF` / `rgba(111,226,255,.16)`, Brotherhood `#E8B84B` / `rgba(232,184,75,.18)`. Text on an accent fill (Save button, world buttons) is `#0B0B12`. Selected state is a ✓ glyph plus weight, not hue alone, so it survives forced colors.

## 8. Per surface

- **Alt. Ego (vanilla, Capacitor, iOS 15.0):** **native `<select>` by default** (recipe part 1); it renders the iOS wheel, which is correct. Custom (recipe part 2) only for world/archetype pickers whose options carry art or lock state; keep it in the upper part of the screen and wire Android back. If you need multi-select, grouped options or form-reset tracking, **adopt Zag `@zag-js/select`** via `@zag-js/vanilla`, vendored per `ark-zag.md` (pin core and machine to the same minor), and override its closed-trigger type-ahead only if APG parity is required. Revisit `appearance: base-select` when the floor reaches iOS 27.
- **Next.js prod (shadcn on Base UI):** shadcn `Select` → Base UI `Select` (the wrapper mapping: UNVERIFIED this session). Props that matter: `name` (+ `form` if rendered outside), `autoComplete` for autofill fields, `required`; on `Select.Positioner` set `alignItemWithTrigger={false}` for consistent popper placement across mouse and touch, `sideOffset={6}`, `collisionPadding={8}`; size the popup `max-height: min(296px, var(--available-height))`, `width: var(--anchor-width)`. Consider `modal={false}` inside already-locked sheets. Still prefer a native `<select>` for country/state fields in checkout and onboarding.
- **One-file tools / cockpits:** native `<select>` almost always; desktop keyboard users get type-ahead from the OS for free. Use the recipe only for an option list with status dots/badges.
- **Prototypes (React + Tailwind v4 + Motion):** Headless UI `Listbox` (`anchor="bottom start"`, `className="w-(--button-width)"`, add `[--anchor-gap:6px]`), knowing Enter on the closed button submits the form and `modal` defaults to `true`. Or React Aria `Select` when the prototype will be audited.
- **Marketing:** native `<select>`. There is no option content on a marketing form worth a custom widget.

## Sources

Fetched this session (2026-10-18):

- https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-select-only/
- https://www.w3.org/WAI/ARIA/apg/patterns/listbox/
- https://raw.githubusercontent.com/w3c/aria-practices/main/content/patterns/combobox/examples/js/select-only.js (the w3.org `/examples/js/select-only.js` path returned 404)
- https://www.radix-ui.com/primitives/docs/components/select
- https://base-ui.com/react/components/select
- https://react-aria.adobe.com/Select
- https://react-aria.adobe.com/Select/useSelect
- https://headlessui.com/react/listbox
- https://raw.githubusercontent.com/chakra-ui/zag/main/packages/machines/select/src/select.machine.ts
- https://webawesome.com/docs/components/select

Repo references cited by name: `platform-forms-input.md`, `platform-overlays.md`, `radix.md`, `base-ui.md`, `react-aria.md`, `headless-ui.md`, `ark-zag.md`, `web-awesome.md`, `material-3.md`, `patterns/combobox.md`, `patterns/menu.md`, `recipes/run.mjs`, `areas/learning/ui-libraries/CONTRACT.md`.
