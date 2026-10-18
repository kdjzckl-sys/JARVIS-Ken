# Pattern: Combobox (autocomplete / searchable select)

> Verified 2026-10-18 · APG: https://www.w3.org/WAI/ARIA/apg/patterns/combobox/ (+ example `combobox-autocomplete-list`) · recipe: recipes/combobox.html (harness status filled in by JARVIS)

An editable text input that filters a popup list of options. DOM focus stays in the input the whole time; the "focused" option is virtual, exposed with `aria-activedescendant`. That one fact separates it from every neighbor below.

## 1. Pick the right pattern

| You need | Use | Not |
|---|---|---|
| Pick 1 of ≤ ~12 known values, no typing | native `<select>` (iOS wheel, Android dialog, 0 KB) | a combobox: typing buys nothing at 12 items |
| Pick 1 of 15 to ~3,000 known values, user knows roughly what they want | **combobox, list autocomplete** (this page) | `<select>`: scrolling 200 rows on a phone wheel is worse than typing 3 letters |
| Free text is valid, suggestions are a convenience (search box, tags, "company name") | `<input list>` + `<datalist>` (`platform-forms-input.md` §6, iOS 12.1) or combobox with custom values allowed | a constrained combobox: it will revert the user's text on blur |
| Actions, not values ("Archive", "Go to settings") | command palette = combobox inside a dialog (cmdk, `emil-kowalski-libs.md`) | `role=menu`: menus have no text input |
| A button opens a list of actions | menu button (`role=menu`, roving focus moves DOM focus) | combobox |
| A fixed list where all options stay visible inline | listbox (`role=listbox`, DOM or active-descendant focus, no popup) | combobox |
| > ~3,000 options or server-side data | combobox + async source + virtualization (Base UI `virtualized`, Headless UI `virtual`, Mantine virtualized Combobox) | rendering every row (cmdk README: "Good performance up to 2,000-3,000 items") |

Rule of thumb: if the answer set is closed and small, use `<select>`. If closed and large, use this. If open, use `<datalist>` or allow custom values.

APG's four flavors (fetched) decide `aria-autocomplete`:

| Flavor | Behavior | `aria-autocomplete` | Our default |
|---|---|---|---|
| No autocomplete | list doesn't change with typing | `none` | no |
| **List, manual selection** | list filters; the typed string stays the value unless the user picks | `list` | **yes** (recipe) |
| List, automatic selection | first suggestion highlighted and becomes the value on blur | `list` | no: silently changes what the user typed |
| List + inline | the untyped remainder appears inline after the caret, selected | `both` | no: fights the iOS/Android IME and predictive text |

## 2. The contract (APG)

**Roles and properties** (APG pattern page + list-autocomplete example, fetched):

| Element | Attribute | Value / rule |
|---|---|---|
| `<input type=text>` | `role` | `combobox` (ARIA 1.2: the role is on the input itself; ARIA 1.0 used a wrapper with `aria-owns`; APG: "strongly recommended that authors use aria-controls") |
| input | `aria-autocomplete` | `list` |
| input | `aria-expanded` | `true` while the popup is shown, `false` when hidden |
| input | `aria-controls` | id of the listbox (APG: needed only while visible; the example sets it always, so do we) |
| input | `aria-activedescendant` | id of the visually focused option, **only while an option has visual focus**; remove it otherwise |
| input | `aria-haspopup` | omit: combobox defaults to `listbox`. Set `dialog`/`grid`/`tree` only for those popups |
| input | label | native `<label for>` first; else `aria-labelledby`; else `aria-label` |
| popup | `role` | `listbox` (or `grid`, `tree`, `dialog`) |
| options | `role` | `option`; text content is the name |
| options | `aria-selected` | **disagreement inside APG**: the pattern page puts `true` on the option that holds the current value; the example puts it on the visually focused option. We follow the pattern page (React Aria, Zag, Base UI all mark the committed value), and expose the virtual focus through `aria-activedescendant` + `data-active` |
| toggle button | `tabindex="-1"`, `aria-label`, `aria-controls`, `aria-expanded` | out of the tab order because the keys make it redundant, but APG keeps it for "assistive technologies on mobile devices that use touch events" |

**Keyboard** (textbox has DOM focus throughout):

| Key | Listbox closed | Listbox open |
|---|---|---|
| Printable chars | type, filter, open when there are results | type, filter; active option cleared |
| ArrowDown | open, visual focus to first option (APG example: when empty; we also do it with text) | next option; **wraps** last → first (example) |
| ArrowUp | open, visual focus to last option | previous; wraps first → last |
| Alt+ArrowDown | open **without** moving visual focus or changing selection | no-op |
| Alt+ArrowUp | no-op | close |
| Enter | not ours: let the form submit | accept the active option: fill the input, close, focus stays in the input. With no active option, close |
| Escape | **clear the textbox** (example; pattern page: "optionally clears") | close only |
| Left/Right, Home/End | caret | caret moves, visual focus returns to the textbox (example). Headless UI and Zag take Home/End for first/last option instead; on an editable input we keep APG |
| Tab | normal | APG silent. React Aria (`state.commit()` on Tab when open) and Headless UI ("selects the focused item and closes") commit the active option. We follow them |

**Focus rules.** DOM focus never leaves the input (the dialog flavor is the exception: `aria-activedescendant` doesn't work into a dialog, so DOM focus moves). Pointer interaction on the list must not blur the input: `mousedown` `preventDefault` on the popup and the toggle. Hover produces the same styling as visual focus (example).

**Where APG is silent and phones need more:** result-count announcements (APG has none; React Aria and Base UI add them), what happens on blur with unmatched text, VoiceOver iOS behavior with `aria-activedescendant` (section 5), Android hardware back, the on-screen keyboard eating the space below the input, and touch-scroll vs tap on options.

## 3. Numbers canon

| Number | Value we use | Source / reason |
|---|---|---|
| Option row height | **48px** | CONTRACT 48px floor; React Aria example uses `min-h-12` (= 48px) on `ListBoxItem` (`react-aria.md`) |
| Input height / font | 48px / **16px** | 16px avoids iOS focus zoom (`platform-forms-input.md` §13, rule held as UNVERIFIED on device) |
| Toggle button | 48 × 48 | CONTRACT |
| Popup max height | **288px** = 6 rows, clamped to available space, min 2 rows + padding (106px) | 6 rows shows the shape of the list with room for the keyboard on a 390×844 phone. Base UI exposes `--available-height` for exactly this; Headless UI exposes `--anchor-padding` |
| Gap input → popup | 6px | `platform-overlays.md` recipe 2 (`gap = 6`) |
| Viewport padding for flip math | 8px | Floating-UI-style `padding`; Headless UI `anchor.padding` defaults to 0, which lets the popup touch the edge |
| Live-region debounce | **300ms** | one announcement per typing pause. React Aria announces on count change and on open without a focused item (source, fetched); no published debounce number found, 300ms is our choice |
| Enter animation | 140ms, `cubic-bezier(.2,.8,.2,1)`, opacity + 4px translate, toward the side it opens from | under the 300ms harness cap; no exit animation (hiding instantly keeps `aria-expanded` and visibility in sync) |
| Reduced motion | no animation, no chevron rotation transition | CONTRACT |
| Filter | accent- and case-insensitive; rank starts-with (0) → word-start (1) → contains (2), ties in source order | React Aria and Base UI default to a locale-aware **contains** (`useFilter`); APG example is **starts-with**. Ranking gives both: starts-with hits first, contains hits still found ("bo" → Bogotá, Boston, Lisbon, Melbourne) |
| Fuzzy ranking (palettes only) | cmdk `commandScore`: continuous match 1, space-word jump 0.9, non-space word jump 0.8, char jump 0.17, transposition 0.1, skip penalty 0.999, case penalty 0.9999, distance-from-start 0.9, not-complete 0.99 | `emil-kowalski-libs.md`. Use for a ⌘K palette over commands, not for a value picker: fuzzy matches surprise people choosing a city |
| Visible list size before virtualizing | ~1,000 rows on a phone WebView | cmdk README says 2,000–3,000 on desktop; halve it for a mid Android WebView (UNVERIFIED: no device measurement) |
| z-index | 20 (popup in normal flow) | stays under app-level sheets/toasts; on the anchor path it is `position: fixed` but not in the top layer |

## 4. How the best libraries do it

| Library | Combobox? | What it gets right | Where it differs |
|---|---|---|---|
| **React Aria** (RAC 1.22.1, Apache-2.0) | `ComboBox` + `useComboBox` | The most complete a11y layer, from source (`useComboBox.ts`, fetched): virtual focus (`shouldUseVirtualFocus: true`), `aria-activedescendant` only while an item is focused, `autoCorrect: 'off'` and `spellCheck: 'false'` ("disable's iOS's autocorrect suggestions"), `autoComplete: 'off'`; announces "N options available" when the count changes and on open with nothing focused; **on Apple devices also announces the selection** ("VoiceOver ... Other screen readers typically do this automatically"); `ariaHideOutside([input, popover])` while open; ignores the duplicate `touchend` VoiceOver iOS fires; Left/Right clear the focused key | `menuTrigger` default `'input'` (opens on typing; `'focus'`, `'manual'`). Escape calls `state.revert()` (puts the selected item's text back) rather than APG's close-then-clear. Blur reverts to the selected item unless `allowsCustomValue`. `allowsEmptyCollection` keeps the popup open when empty |
| **Base UI** (1.9.0, MIT) | `Combobox` (+ `createItems` 1.8.0, large-list mount perf 1.9.0) | Has the parts others leave to you: `Combobox.Status` (polite live region for async state) and `Combobox.Empty` (renders only when empty, announced politely). Positioner vars `--available-height`, `--anchor-width`; `data-side`, `data-highlighted`, `data-selected` | Defaults (docs, fetched): `openOnInputClick: true`, `autoHighlight: false`, `highlightItemOnHover: true`, `loopFocus: true`, `modal: false`, `limit: -1`, `virtualized: false`. Opens on click, which APG doesn't do |
| **Headless UI** (2.2.10, MIT, maintenance mode) | `Combobox` | `anchor` with `--input-width`/`--button-width`; `virtual` option for virtual scrolling (TanStack Virtual); 2.2.9 fixed accidental opens while dragging on mobile (`headless-ui.md`) | **You write the filter.** ArrowDown/Up on the input "opens and focuses the selected item"; Home/PageUp and End/PageDown jump to the first/last option (not the caret); Tab selects; Escape "restores the selected item in the input"; `ComboboxOptions` `modal` defaults to **true** (scroll lock) |
| **Ark / Zag** (`@zag-js/combobox` 1.46.0, MIT) | combobox machine, vanilla adapter | Framework-free, which is what Alt. Ego needs. Machine defaults (source, fetched): `loopFocus: true`, `openOnClick: false`, `openOnChange: true`, `openOnKeyPress: true`, `inputBehavior: "none"`, `selectionBehavior: "replace"`, `allowCustomValue: false` (Escape and close revert custom text), `positioning: { placement: "bottom", sameWidth: true }`. On Apple devices it announces each highlighted option through an **assertive** live region (`"<text>, selected"` when selected) | Disagrees with React Aria about VoiceOver: React Aria says VoiceOver "announces per-item details natively" and only announces section changes; Zag announces every highlight on Apple. Home/End highlight first/last |
| **Radix** (1.8.1, MIT) | **none** | n/a | No Combobox primitive. `radix.md` points to Base UI for "Combobox filtering". shadcn's Radix-era combobox was Popover + cmdk `Command` (that composition: UNVERIFIED this session) |
| **cmdk** (1.1.1, MIT, slow-maintained) | command menu = combobox | `Command.Input` role=combobox, `List` role=listbox, `Item` role=option with `aria-selected` on the highlighted item; `commandScore` fuzzy ranking; `loop`; `--cmdk-list-height` animated height; `vimBindings` default true (Ctrl+J/K/N/P) | Built for palettes: `aria-selected` means "highlighted", not "chosen value". No virtualization |
| **Mantine** (9.7.2, MIT) | `Combobox` (now virtualized) + `Autocomplete`/`Select` | Batteries included, virtualized | Heavy for a phone app; React only (`mantine.md`) |
| **Web Awesome** | `wa-combobox` is **Pro** (paid, not in the free tarball; a docs example renders an undefined element) | n/a | Don't copy it; clean-room from APG (`web-awesome.md`) |
| **Platform** | `<datalist>` only | 0 KB, free text, iOS 12.1 | Not a combobox: no role control, no must-pick validation, styling none (`platform-forms-input.md` §6). `appearance: base-select` is a select, not a combobox, and is iOS 27 |

**Sides we take.** (1) APG's close-then-clear Escape, because Escape that silently restores old text is invisible to a sighted phone user; blur still reverts unmatched text (React Aria/Zag constrained behavior), so the value can never end up outside the list. (2) Tab commits the active option (React Aria, Headless UI). (3) Home/End belong to the caret (APG), not the list (Headless, Zag). (4) Open on typing and on ArrowDown/Alt+ArrowDown/button, not on focus or click (React Aria `'input'`, Zag `openOnClick: false`); Base UI's open-on-click covers half the phone screen the moment you tap the field. (5) Announce counts debounced, and announce the committed value on Apple devices only (React Aria). (6) `aria-selected` marks the committed value.

## 5. Phone specifics

- **Keyboard eats the room below.** iOS keeps the layout viewport fixed and overlays the keyboard (`platform-forms-input.md` §12). CSS anchor positioning's `position-try-fallbacks: flip-block` decides overflow against the layout viewport, so it will happily open the list *under* the iOS keyboard (inference from how position-try's containing block works; UNVERIFIED on device). The recipe therefore picks the side in JS from `visualViewport.offsetTop + height` on every path, and uses anchor positioning only to place the popup. Re-run on `visualViewport` `resize`/`scroll`.
- **Scroll the field up first.** On a phone, a combobox in the lower half has no room either way. Place pickers in the top half of a screen, or `scrollIntoView` the field on focus (behavior under a Capacitor Keyboard `resize` mode: UNVERIFIED).
- **Input attributes:** `type=text` (not `search`: Chromium's search input clears on Escape natively, and WebKit adds its own clear button), `autocomplete=off`, `autocorrect=off` (WebKit), `spellcheck=false`, `autocapitalize=off`, `inputmode=text`, `enterkeyhint=done` (iOS 13.1), font 16px. React Aria sets the same `autoCorrect`/`spellCheck`/`autoComplete` trio for the same reason: iOS's QuickType bar otherwise offers its own suggestions above yours, and autocorrect turns "Bost" into "Boat".
- **Taps vs scrolls.** Select on `click`, never on `pointerdown`/`touchstart`, so a scroll gesture over the list doesn't pick a row (the bug Headless UI fixed in 2.2.9). Hover highlighting from `pointermove` with `pointerType === 'mouse'` only, so a finger dragging the list doesn't flicker the active row.
- **Keep the keyboard up.** `mousedown` `preventDefault` on the popup and toggle keeps DOM focus in the input; otherwise each tap on an option blurs, the keyboard drops, the layout jumps, and the tap may land on a different row.
- **Outside tap.** iOS doesn't always blur an input when you tap a non-focusable area, so dismiss on `pointerdown` outside too.
- **VoiceOver iOS / TalkBack.** Touch screen-reader users swipe; they don't press arrow keys. The options must come right after the input in DOM order (the recipe's popup is the input's next sibling, not portaled to `<body>`), and the toggle button must exist (APG keeps it for touch AT). React Aria additionally `aria-hidden`s everything outside the input + popover while open so swiping can't wander off (not in the recipe; add it if testing shows swipe escape). Both React Aria and Zag add Apple-only announcements because VoiceOver handles `aria-activedescendant` changes and selection inconsistently; the two libraries disagree on how much (section 4). Device behavior: UNVERIFIED here.
- **Android hardware back** should close an open list before it navigates. Capacitor `App.addListener('backButton', ...)` (plugin API UNVERIFIED this session); the recipe exposes `window.cbIsOpen()` / `window.cbClose()` for that hook.
- **IME.** Ignore keydown while `e.isComposing || e.keyCode === 229`, or Enter that confirms a Japanese/Chinese candidate also selects an option.

## 6. Failure modes

| Bug | Why it happens | Fix |
|---|---|---|
| Focus moves into the list on ArrowDown | options are focusable (`tabindex`), DOM focus is moved | virtual focus: `aria-activedescendant` on the input, options never focused |
| `aria-activedescendant` left pointing at a removed or hidden option | not cleared on filter/close | clear on every render and on close; set it only while an option is active (APG) |
| Count announced on every keystroke ("10 results… 4 results… 1 result") | live region updated synchronously | debounce 300ms; announce only when open |
| Live region never speaks | region inserted into the DOM at the same time as its text | ship the `role=status` element at load, change only its text |
| Same count twice is silent | identical text isn't a change | clear the region on close (the recipe does), so the next open re-announces |
| "No matches" only visual | empty state is a `div` nobody announces | announce it through the same live region; set `aria-expanded=false` when nothing is navigable (Base UI `Empty` announces politely; React Aria closes unless `allowsEmptyCollection`) |
| Keyboard scroll moves an option under a resting mouse, which steals the active row | `mouseenter`/`pointerenter` fires when content moves under the cursor | track `pointermove` instead |
| `scrollIntoView` scrolls the whole WebView | it scrolls every scrollable ancestor | adjust `popup.scrollTop` directly |
| XSS through the highlight | `innerHTML` with `<mark>` built from the query | build text nodes + a `<mark>` element |
| Highlight off by one on "Bogotá" | match index computed on the folded (NFD) string, applied to the original | fold per character with an index map |
| Tap picks the wrong row / opens while scrolling | selecting on `pointerdown`/`touchstart` | select on `click` |
| Value outside the list after blur | typed text kept in a constrained picker | on blur: exact (folded) match commits, else revert to the last committed label |
| Escape clears instead of closing, or both | `type=search` native clear + your handler | `type=text` |
| Enter submits the form while choosing | no `preventDefault` when open | `preventDefault` only while the list is open |
| Popup clipped by an `overflow:hidden` card | absolute popup inside a clipping ancestor | anchor path uses `position: fixed` + `anchor()`; on iOS < 26 keep comboboxes out of clipping containers (or portal and accept the DOM-order cost for touch AT) |
| `--floor` passes but modern path never tested, or the reverse | gating CSS with `@supports` while JS gates with `CSS.supports` | gate the CSS with a class that JS sets from the same `CSS.supports` checks (the harness `--floor` shim only patches JS `CSS.supports`; stylesheet `@supports` still sees the real engine) |

## 7. The recipe

`recipes/combobox.html`: a city picker over 20 options (one with a diacritic), constrained to the list, with a live `<output>` mirroring the committed value for the test plan.

**Feature-detection ladder**

| Path | Detect | Positioning | Engines |
|---|---|---|---|
| Modern | `CSS.supports('anchor-name: --a') && CSS.supports('top: anchor(bottom)') && CSS.supports('position-try-fallbacks: flip-block')` → `.cb--anchor` | `position: fixed; position-anchor; top: anchor(bottom); left: anchor(left); right: anchor(right)` (width matches the field without `anchor-size()`, which is UNVERIFIED), `position-try-fallbacks: flip-block` as a backstop | Chrome 125/128+, Safari/iOS 26 (`platform-overlays.md`) |
| iOS 15.0 floor | anything else | `position: absolute` inside `.cb__anchor`, `top: 100% + 6px`; `data-side="top"` flips to `bottom: 100% + 6px` | everything; uses nothing newer than iOS 15 (`String.prototype.normalize`, `visualViewport` iOS 13, `enterkeyhint` iOS 13.1) |

Both paths share the JS side choice (visual viewport) and `--cb-max`. No Popover API, no `<dialog>`, no `inert`, no `color-mix()` (iOS 16.2: the soft tint is its own token per world). Verdict for Alt. Ego: **ships with fallback** (the absolute path) on iOS 15.0; anchor positioning is an enhancement until the floor is iOS 26.

**Test plan** (51 steps, proves the APG contract): type "bo" → 4 options visible and "4 results" announced after the debounce, `aria-expanded=true` → ArrowDown, ArrowDown, ArrowUp move `aria-activedescendant` (`city-bogota` → `city-boston` → `city-bogota`) → ArrowDown, Enter commits "Boston", list hidden, `aria-expanded=false`, focus still in the input → Alt+ArrowDown opens all 20 with exactly one `aria-selected=true` → Escape closes, focus stays → Escape again clears ("Nothing selected") → type "zz" shows "No matches", announces it, `aria-expanded=false` → pointer click on the Boston option commits it, closes, and focus is in the input → clicking the toggle opens the list with focus still in the input. Option click and toggle click call `input.focus()` unconditionally (a no-op when `mousedown` `preventDefault` already kept focus there), so a regression that drops focus fails the plan. 51 steps; mutation-tested by JARVIS (`.focus(` → `.blur(` must fail).

**Key code** (the file is the source of truth):

```js
const HAS_ANCHOR = !!(window.CSS && CSS.supports &&
  CSS.supports('anchor-name: --a') && CSS.supports('top: anchor(bottom)') &&
  CSS.supports('position-try-fallbacks: flip-block'));
if (HAS_ANCHOR) root.classList.add('cb--anchor');

const fold = (s) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
function score(it, q) {               // 0 starts-with, 1 word-start, 2 contains, -1 no match
  let best = -1, at = -1, from = 0, i;
  while ((i = it.f.indexOf(q, from)) !== -1) {
    const s = i === 0 ? 0 : (/[\s\-]/.test(it.f[i - 1]) ? 1 : 2);
    if (best === -1 || s < best) { best = s; at = i; }
    if (s === 0) break; from = i + 1;
  }
  return { s: best, at };
}

function setActive(i, scroll) {
  const prev = list.querySelector('[data-active]'); if (prev) prev.removeAttribute('data-active');
  active = i;
  if (i < 0 || !view[i]) { active = -1; input.removeAttribute('aria-activedescendant'); return; }
  const li = list.children[i];
  li.setAttribute('data-active', '');
  input.setAttribute('aria-activedescendant', li.id);
  if (scroll !== false) { /* adjust popup.scrollTop, not scrollIntoView */ }
}

function place() {                    // side from the VISUAL viewport, so the iOS keyboard counts
  const r = field.getBoundingClientRect(), vv = window.visualViewport;
  const vTop = vv ? vv.offsetTop : 0, vBottom = vv ? vv.offsetTop + vv.height : innerHeight;
  const below = vBottom - r.bottom - GAP - PAD, above = r.top - vTop - GAP - PAD;
  const natural = Math.min(MAXH, popup.scrollHeight || ROW + 10);
  const side = (below >= natural || below >= above) ? 'bottom' : 'top';
  popup.style.setProperty('--cb-max', Math.min(MAXH, Math.floor(Math.max(ROW * 2 + 10, side === 'bottom' ? below : above))) + 'px');
  side === 'top' ? popup.setAttribute('data-side', 'top') : popup.removeAttribute('data-side');
}

input.addEventListener('keydown', (e) => {
  if (e.isComposing || e.keyCode === 229) return;
  switch (e.key) {
    case 'ArrowDown': e.preventDefault();
      if (e.altKey) { if (!open) openWith(input.value, null); return; }
      if (!open) { openWith(input.value, 'first'); return; }
      move(1); return;
    case 'ArrowUp': e.preventDefault();
      if (e.altKey) { if (open) setOpen(false); return; }
      if (!open) { openWith(input.value, 'last'); return; }
      move(-1); return;
    case 'Enter': if (!open) return; e.preventDefault();
      if (active >= 0) commit(view[active].it); else setOpen(false); return;
    case 'Escape':
      if (open) { e.preventDefault(); setOpen(false); }
      else if (input.value) { e.preventDefault(); commit(null); }
      return;
    case 'Tab': if (open) { if (active >= 0) commit(view[active].it); else setOpen(false); } return;
    case 'Home': case 'End': case 'ArrowLeft': case 'ArrowRight': setActive(-1); return;
  }
});
popup.addEventListener('mousedown', (e) => e.preventDefault());   // focus + keyboard stay put
list.addEventListener('click', (e) => { const li = e.target.closest('[role="option"]'); if (li) commit(view[+li.dataset.i].it); });
list.addEventListener('pointermove', (e) => { if (e.pointerType !== 'mouse') return;
  const li = e.target.closest('[role="option"]'); if (li && +li.dataset.i !== active) setActive(+li.dataset.i, false); });
```

**Re-tint.** `--w-accent` drives the focus ring, active-row bar, match highlight and selected checkmark; `--w-accent-soft` is the active-row fill. Worlds: Astra `#9D7FFF` / `rgba(157,127,255,.18)`, Higher-Self `#6FE2FF` / `rgba(111,226,255,.16)`, Brotherhood `#E8B84B` / `rgba(232,184,75,.18)`. Text on an accent fill is `#0B0B12`. Match highlight is accent + bold + underline, so it survives forced colors and doesn't rely on hue alone.

## 8. Per surface

- **Alt. Ego (vanilla, Capacitor, iOS 15.0):** the recipe as-is for ≤ ~1,000 local options. For async sources, multi-select or grouped options, **adopt the Zag combobox machine** (`@zag-js/combobox` 1.46.0, MIT) through `@zag-js/vanilla`, vendored per `ark-zag.md` (pin core and combobox to the same minor). Either way: picker in the top half of the screen, Android back hooked to close, 16px input.
- **Next.js prod (shadcn, Base UI default):** shadcn's Combobox on Base UI (`pnpm dlx shadcn@latest docs combobox`; that the generated component wraps Base UI `Combobox` is UNVERIFIED this session). Props that matter on `Combobox.Root`: set `openOnInputClick={false}` (default `true`) for phone-friendly behavior, leave `autoHighlight={false}` (manual selection), `loopFocus` (default `true`), `virtualized` + an external virtualizer past ~1,000 items, `itemToStringLabel` for object items, `filter={null}` + `filteredItems` for server filtering. Render `Combobox.Empty` and `Combobox.Status` (both announced politely), size the popup with `max-height: min(288px, var(--available-height))` and `width: var(--anchor-width)`. When WCAG must be defensible in an audit, `--base aria` and React Aria `ComboBox` (`menuTrigger="input"`, `allowsCustomValue` only for open sets).
- **One-file tools / cockpits (desktop, keyboard-first):** `<datalist>` when free text is fine; otherwise the recipe, where the anchor path will always be live. For an action palette, the cmdk-style vanilla palette in `emil-kowalski-libs.md` recipe with `commandScore`-like ranking.
- **Prototypes (React + Tailwind v4 + Motion):** Headless UI `Combobox` (bring your own filter; `anchor="bottom start"`, `className="w-(--input-width)"`; note `modal` defaults to `true`) or cmdk for ⌘K. Don't let a prototype's Home/End or Escape-restores behavior leak into the spec.
- **Marketing:** you almost never need one. A single `<input>` with `<datalist>` or a native `<select>`.

## Sources

Fetched this session (2026-10-18):

- https://www.w3.org/WAI/ARIA/apg/patterns/combobox/
- https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-autocomplete-list/
- https://react-aria.adobe.com/ComboBox
- https://react-aria.adobe.com/ComboBox/useComboBox
- https://raw.githubusercontent.com/adobe/react-spectrum/main/packages/react-aria/src/combobox/useComboBox.ts (path found via GitHub code search)
- https://base-ui.com/react/components/combobox (two reads, offsets 0 and 100000)
- https://headlessui.com/react/combobox
- https://registry.npmjs.org/@zag-js/combobox/latest (1.46.0, MIT)
- https://raw.githubusercontent.com/chakra-ui/zag/main/packages/machines/combobox/src/combobox.machine.ts
- (https://zagjs.com/components/vanilla/combobox returned HTTP 500; machine source used instead)

Repo references cited by name: `platform-forms-input.md`, `platform-overlays.md`, `react-aria.md`, `base-ui.md`, `headless-ui.md`, `radix.md`, `ark-zag.md`, `emil-kowalski-libs.md`, `mantine.md`, `web-awesome.md`, `shadcn.md`, `areas/learning/ui-libraries/CONTRACT.md`.
