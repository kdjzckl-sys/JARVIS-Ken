# Pattern: Command palette (⌘K)

> Verified 2026-10-18 · APG: there is no palette pattern. A palette is a **modal dialog** (https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) that contains an **editable combobox** whose popup is an always-visible listbox (https://www.w3.org/WAI/ARIA/apg/patterns/combobox/). Both contracts were fetched for `patterns/dialog.md` and `patterns/combobox.md`, and this file builds on them. · recipe: recipes/command-palette.html (harness status filled in by JARVIS)

The recipe is the two wave-1 recipes put together. The shell is `recipes/dialog.html` and the keyboard model is `recipes/combobox.html`. This file covers only what a palette adds on top: ranking, groups, recents, pages, the Escape ladder, the footer, the empty-state hold, and the global chord.

## Pick the right pattern

| You need | Use | Not a palette because |
|---|---|---|
| Jump to any verb or place in the app from anywhere, keyboard-first | **Command palette** (this) | n/a |
| Pick one value for a form field from a long list | Combobox (`patterns/combobox.md`) | it lives inline, commits a value, and returns to the form |
| A few verbs on one object (row, card) | Menu (`patterns/menu.md`) or context menu | the verbs are scoped and short, so no search is needed |
| Search *content* (documents, deals, people) with previews | Search page or results dialog | the results need rich rows, pagination and filters (Raycast's `List` + `isShowingDetail`, `raycast.md`) |
| Every verb for the current selection | Palette opened *on the selection*: Linear's target-then-verb, `Cmd/Ctrl K` "on the selection" (`linear.md`); Raycast's ⌘K action panel (`raycast.md`) | n/a, this is the same component scoped to a target |
| A phone app with no hardware keyboard | A search bar or search screen at the top that opens this same component | ⌘K does not exist there; the visible 48px trigger *is* the entry point |

Rule of thumb: if the user knows the *name* of what they want and the app has more than about 15 destinations or verbs, ship a palette. Below that, a menu is faster to scan than to type into. The 15 is a judgment call, not a sourced number.

## The contract

**Roles and properties.** The palette is the combobox contract from `patterns/combobox.md` §2 with five changes:

| Element | Attribute | Palette rule |
|---|---|---|
| `<dialog>` frame | `aria-label` ("Command palette"), implicit `role=dialog`; set `role="dialog"` + `aria-modal="true"` yourself on the fallback path | Same as `dialog.md`. A palette has no visible title, so it uses `aria-label`, not `aria-labelledby` |
| `<input type=text>` | `role=combobox`, `aria-autocomplete=list`, `aria-controls=<listbox>`, `aria-label` | **`aria-expanded="true"` the whole time it is open.** The listbox is never collapsed inside a palette (cmdk's `Command.Input` is a combobox the same way, `emil-kowalski-libs.md`) |
| input | `aria-activedescendant` | Points at the active option. Unlike a combobox, **the first result is active by default** (cmdk behaves this way; React Aria Autocomplete's `disableAutoFocusFirst` defaults to `false`, fetched), so Enter always does something. Remove it when there are zero results |
| listbox | `role=listbox`, `aria-label` that changes with the page ("Commands" → "Worlds") | Hide it (`hidden`) when it is empty, so `aria-controls` never points at an empty list that a screen reader can navigate |
| group | wrapper `role=presentation` → heading `aria-hidden="true"` with an id → items container `role=group aria-labelledby=<heading id>` | The heading is not an option, so arrows skip it. The group still gets its name from it. cmdk renders `[cmdk-group-heading]` (README, fetched). The aria-hidden heading + labelled group split is the recipe's own construction; that cmdk uses the same split is UNVERIFIED |
| option | `role=option`, **`aria-selected="true"` on the active option** | No value is ever committed in a palette, so `aria-selected` means highlighted (cmdk's semantics, `combobox.md` §4). This is the reverse of the combobox recipe, which marks the committed value |
| footer hints | `aria-hidden="true"`; the same text goes on the input via `aria-describedby` | The footer is a visual teaching surface. Screen-reader users get one description instead of a row of `kbd` |
| live region | `role=status aria-live=polite aria-atomic=true`, **inside the dialog** | Content outside a modal dialog is inert or `aria-hidden`, so a region left on the page may never be announced (inference from the inert rules; UNVERIFIED on device) |

**Keyboard** (DOM focus stays in the input the whole time):

| Key | Does | Source / why |
|---|---|---|
| ⌘K (Mac) / Ctrl+K (other) anywhere | **Toggle** open and closed. `preventDefault` stops the browser's own Ctrl+K. Ignore `e.repeat` | Mantine Spotlight: "By default, `Ctrl + K` and `Cmd + K` shortcuts are used" (fetched). Linear: `Cmd/Ctrl K` (`linear.md`). React Aria's command-palette example binds **⌘J/Ctrl+J** instead (fetched); no reason is given |
| Printable characters | Filter and re-rank. The best match becomes active | cmdk |
| ArrowDown / ArrowUp | Next / previous option, **wrapping across groups** (last row → first row) | cmdk `loop`: "when you reach the end, it goes back to the first item" (README, fetched) |
| Ctrl+N / Ctrl+P | Same as Down / Up, **Mac only** | cmdk `vimBindings` (default true) adds Ctrl+J/K/N/P (`emil-kowalski-libs.md`). Ctrl+K is the opener on Windows, and Chrome reserves Ctrl+N on Windows/Linux (UNVERIFIED this session), so the recipe binds N/P on Mac only and drops J/K |
| Enter | Run the active option. If the option is a page ("Change world…"), push the page | Raycast: the first action is ↵ (`raycast.md`) |
| ⌘/Ctrl+Enter | Secondary action of the active row (Raycast's second action). **Not in the recipe**; add it with a registry field `actions[1]` | `raycast.md` ActionPanel |
| Escape | **One step per press: clear the query → pop the page → close.** Focus then returns to the trigger | cmdk pages example: "Escape goes to previous page" (README, fetched). Raycast: "When a user presses ESC, we automatically pop" (`raycast.md`). The clear-first step is INFERRED for Raycast (`raycast.md` says so). Decision below |
| Backspace on an **empty** query in a sub-page | Pop the page. Ignore `e.repeat`, so holding Backspace to clear a query never also pops | cmdk pages example: "Backspace goes to previous page when search is empty" (README, fetched). The `repeat` guard is ours |
| Tab / Shift+Tab | Cycle the focusable controls inside the panel (Back when shown, input, Close). The modal owns the loop | `dialog.md` wave-1 lesson |
| Home / End | Move the caret, not the list | APG editable combobox (`combobox.md` §2). cmdk takes Home/End for first/last item; we keep APG |

**Decision: Escape clears before it closes.** cmdk inside Radix `Dialog` closes on the first Escape at the root, whatever the query. The cost of an accidental close is the typed query plus the page stack; the cost of an extra keypress is about 100 ms. The ladder also keeps Escape predictable on every level: it always undoes the most recent thing. Closing in one press is still available through ⌘K (toggle), the Close button and a backdrop tap. The footer's Esc label always names the next step (Clear / Back / Close), so the ladder can be seen as well as felt.

**Focus rules.** On open, record where focus came from. If that was `<body>`, which is the usual case for ⌘K and always the case for a click in WebKit (WebKit does not focus a clicked `<button>`, `CONTRACT.md`), fall back to the visible trigger. Focus the input before hiding the page. On close, `focus({preventScroll:true})` the recorded element explicitly. A pointer press on the list `preventDefault`s `mousedown` so the input never blurs and the phone keyboard stays up.

**Where APG is silent and phones need more:** the global chord, groups, ranking, recents, pages, the result-count announcement, Android hardware back (route it through the same Escape ladder), and the touch entry point. APG covers none of these.

## Numbers canon

| Thing | Seen | Source | We choose | Why |
|---|---|---|---|---|
| Row height | 48px | `emil-kowalski-libs.md` recipe 3; `CONTRACT.md` | **48px** | touch floor; it also fits 8 rows in 384px |
| Search bar | input `height:56px` | `emil-kowalski-libs.md` recipe 3 | **56px bar** with a 48px input, 48px Back/Close icons | the bar holds the crumb and the two icons |
| Input font | 16px | `combobox.md`, `dialog.md` | **16px** | below 16px, iOS zooms the page on focus |
| Panel width | `min(640px, calc(100% - 32px))` | `emil-kowalski-libs.md` | **max 640px**, 8px gutter on phones | 640px matches the reference; phones need the width |
| Panel top | n/a | n/a | **12vh** desktop; **0 (pinned to the top)** at ≤600px | the iOS keyboard covers the bottom half |
| Panel radius | 14px | `emil-kowalski-libs.md` | **16px** panel, 10px rows | sits on the `linear.md` radius scale (8/12/16) |
| List max height | `min(400px, 60dvh)` | `emil-kowalski-libs.md` | **min(384, 55% of `visualViewport.height`)**, floor 144 (3 rows) | the visual viewport shrinks when the keyboard is up; `dvh` does not |
| List height animation | `--cmdk-list-height`, 120ms ease | cmdk README (fetched); `emil-kowalski-libs.md` | **120ms**, skipped on the first size and under reduced motion | the panel follows the results instead of jumping |
| Open | 150ms ease-out from `scale(.98)` | `platform-motion.md` (cmdk-style palette row) | **140ms** `ease-out-quad` from `scale(.98)` | Linear ships `ease-out-quad` at .1–.16s (`linear.md`) |
| Close | n/a | n/a | **0ms** | a palette opens hundreds of times a day, and an exit animation is a window in which Enter or ⌘K races the close |
| z-index | command-menu **650**, dialog-overlay 699, dialog 700, toasts 800 | `linear.md` | **650** (used only on the fallback path; the top layer ignores z-index) | a dialog that a command opens must stack above the palette |
| Result-count announcement | 300ms debounce | `combobox.md` recipe | **300ms** | one announcement per typing pause |
| Empty-state hold | "No results" before load is the flicker bug | `raycast.md` | **200ms** of continuous zero results before "No results" shows; list area keeps `min-height:48px` | no flash while typing, no panel collapse |
| Visible results | `limit`, "Usually, 5–7 actions is a good number" | Mantine Spotlight docs (fetched) | **all ranked results**, scrolled in a capped list; add a hard cap (e.g. 50) once a registry passes a few hundred | ranking, not truncation, is what puts the right row first |
| Scale | "Good performance up to 2,000-3,000 items" | cmdk README (fetched) | registries over ~1k go server-side or into a worker | cmdk has no virtualization (README FAQ) |
| Recents | n/a | n/a | **3**, shown only on an empty root query | the reopen memory; it costs 3 rows |
| Scrim | `rgb(0 0 0/.5)` | `emil-kowalski-libs.md` | **rgba(5,5,10,.66)** | darker for a cinematic dark UI; the frame paints it (`dialog.md`) |
| Ranking weights | cmdk: continue 1, space-word jump 0.9, non-space word jump 0.8, char jump 0.17, plus multiplicative penalties | `emil-kowalski-libs.md` (source constants) | **1 / 0.8 / 0.3−0.01·gap (floor 0.1)**, keyword ×0.9, length tie-break ≤10% | clean-room and additive (a mean, not a product), so the score is easy to reason about. See the recipe |

## How the best libraries do it

| Library | What it is | Gets right | Where it differs |
|---|---|---|---|
| **cmdk** 1.1.1 (MIT, slow-maintained; `emil-kowalski-libs.md`) | Unstyled React palette; `Command.Dialog` "Composes Radix UI's Dialog component" (README) | Real ranking (`commandScore`); groups re-sorted by their best item; `keywords` "act as aliases for the item value, and can also affect the rank"; `loop`; `shouldFilter={false}` for server search; `--cmdk-list-height`; a pages example with Esc/Backspace pop | `Command.Empty` "Automatically renders when there are no results", with no hold, so it can flash. Groups stay mounted with `hidden`. `vimBindings` defaults true (Ctrl+K moves *up* inside the menu, which collides with a Windows Ctrl+K toggle; exact interplay UNVERIFIED). Takes Home/End. No recents and no footer: you build both |
| **shadcn `Command`** | cmdk styled for Tailwind: "uses the cmdk component by Dip" (docs, fetched); the page has Base UI, React Aria and Radix tabs | `CommandDialog`, `CommandGroup heading`, `CommandSeparator`, `CommandShortcut` | It inherits all of cmdk's defaults. The docs page did not render the ⌘K handler (UNVERIFIED) |
| **Raycast** (`raycast.md`) | The grammar reference, not a library | ↵ = first action, ⌘↵ = second, ⌘K = all actions; a bottom bar that "lets users learn action shortcuts"; push/pop navigation owned by the host; a shared shortcut table; never show "No results" before load | A native app, so it has no DOM lessons. Its search clears before popping (INFERRED) |
| **Linear** (`linear.md`) | Product | Target-then-verb: select rows, then ⌘K "on the selection"; every action reachable three ways (key, menu, right-click); z-index ladder 650 < 700 | Their command-menu docs page 404s (`linear.md`); G-then-letter sequences UNVERIFIED |
| **Mantine Spotlight** (`@mantine/spotlight`, MIT; `mantine.md`) | Batteries-included palette | Ctrl+K **and** Cmd+K by default, `shortcut={null}` to disable; `spotlight.open()/close()/toggle()`; default filter over `label`, `description`, `keywords`; groups; `Spotlight.Empty`; scroll lock via react-remove-scroll (docs, fetched) | **Not scrollable by default**; recommends `limit` 5–7 "crucial for performance". The default filter's ranking is not documented |
| **React Aria `Autocomplete`** (Apache-2.0) | Wraps a `SearchField` + `Menu`/`ListBox`; the docs ship a `CommandPalette` example in `Modal` + `Dialog` (docs, fetched) | Virtual focus by default (`disableVirtualFocus` false); first item auto-focused after filtering (`disableAutoFocusFirst` false); the strongest screen-reader layer of the set (`combobox.md` §4) | `filter` is a **boolean** `contains`/`startsWith` from `useFilter`, so matches stay in source order with no ranking. The example opens on **⌘J**. Escape closes |
| **Base UI / Radix / Headless UI** | No palette primitive in our references | Radix supplies cmdk's dialog. Base UI and Headless UI give you a Combobox to put in a Dialog yourself | n/a |
| **HeroUI Pro** | Paid "Command palette" (`heroui.md`) | n/a | Licensed against redistribution: never copy it |

**Sides we take.** (1) **Rank like cmdk, not filter like React Aria.** A palette's whole job is "the row I meant is first"; source-order `contains` makes users type more. (2) **Escape ladder** clear → pop → close (decision above); cmdk's close-on-first-Escape loses work. (3) **Groups re-sort by their best match** (cmdk), so the first DOM row is always the global best and arrow order equals visual order. (4) **Scroll, don't truncate** (against Mantine's 5–7 `limit`), with a hard cap only for very large registries. (5) **No Ctrl+J/K vim bindings** (against cmdk's default), because Ctrl+K is the toggle off-Mac. (6) **Home/End to the caret** (APG, against cmdk). (7) **Empty state held 200ms** (Raycast's rule, applied to sync filtering too). (8) **Recents on an empty root**, which none of the libraries ship. (9) **⌘/Ctrl+K toggles** (Mantine's `toggle()`); a second ⌘K closes.

## Phone specifics

- **There is no ⌘K on a phone.** The visible 48px trigger (a search-bar-shaped button) is the entry point, not an extra. On iPad or Android with a hardware keyboard, whether WKWebView or WebView delivers ⌘K/Ctrl+K to page JS is UNVERIFIED. Keep the trigger.
- **Open the keyboard in the same gesture.** iOS shows the soft keyboard for a programmatic `focus()` only inside a user gesture. The recipe's tap handler opens the dialog and calls `input.focus()` synchronously. Never focus the input after a `setTimeout` or an animation end. Capacitor/WKWebView may need `KeyboardDisplayRequiresUserAction` relaxed for focus outside a gesture (UNVERIFIED).
- **Pin the panel to the top at ≤600px** and size the list from `visualViewport.height`, recomputed on `visualViewport` `resize`. With the keyboard up, the list shrinks rather than hiding rows under the keys. Safe-area insets pad the frame (`max(8px, env(safe-area-inset-*))`). On Android WebView < 140 the insets read 0px (`CONTRACT.md`), which the `max()` absorbs.
- **Backspace-to-pop is unreliable on soft keyboards.** Android IMEs often send `keyCode 229` / `key "Unidentified"` instead of Backspace (UNVERIFIED per IME), and iOS may not fire keydown for Backspace in an empty field (UNVERIFIED). So sub-pages show a **48px Back button** and the crumb. Backspace is the keyboard shortcut, not the only path.
- **Android hardware back** = one Escape step (clear → pop → close). The recipe exposes `window.palIsOpen()` / `window.palBack()` for `App.addListener('backButton', …)` (Capacitor plugin API UNVERIFIED this session, as in `combobox.md`).
- **The footer is hidden on `(hover:none) and (pointer:coarse)`.** There are no keys to teach. Tap runs the row (select on `click`, never `pointerdown`, so a scroll over the list never runs a command).
- **Input attributes:** `type=text`, not `search`. Chromium's search input clears itself on Escape (`combobox.md` §5), which would fire our clear step twice. Add `inputmode=search`, `enterkeyhint=go`, `autocomplete/autocorrect/autocapitalize=off`, and `spellcheck=false`.
- **VoiceOver / TalkBack swipe order:** options must follow the input in DOM order inside the dialog. The live region sits inside the dialog and says "Change world, 3 results" when a page is pushed. Device behavior with `aria-activedescendant` inside a modal is UNVERIFIED, so test it on a device (see `combobox.md` §5 for the React Aria vs Zag disagreement on Apple announcements).
- **IME:** ignore keydown while `e.isComposing || e.keyCode === 229`, or Enter that confirms a candidate also runs a command.

## Failure modes

| Bug | Why | Fix |
|---|---|---|
| Focus lands on `<body>` after close (WebKit) or after ⌘K | WebKit doesn't focus a clicked button; ⌘K fires with nothing focused | record the opener; if it is `<body>`, fall back to the trigger; refocus explicitly |
| "No results" flashes while typing or before data loads | `Empty` renders the instant the count hits 0 | hold 200ms; never show it while a source is loading (show a loading row); keep `min-height` on the list area |
| Holding Backspace to clear a query also pops the page | key repeat keeps firing after the field empties | pop only when `!e.repeat` |
| Holding ⌘K flickers open/close | key repeat | ignore `e.repeat` on the chord |
| Ctrl+K on Windows moves the selection up instead of closing | cmdk `vimBindings` maps Ctrl+K to previous | `vimBindings={false}`, or bind N/P on Mac only (recipe) |
| Escape throws away a long query and the page stack | Escape mapped straight to close | the clear → pop → close ladder; the footer label names the next step |
| First result is not the best one | groups kept in source order while items rank inside them | order groups by their best item (cmdk) |
| `aria-activedescendant` points at a removed node | not reset on every render | every render re-derives the active row and removes the attribute when there are 0 results |
| Count announced per keystroke, or never | synchronous updates; the region sits outside the modal | 300ms debounce; region inside the dialog; clear it on close so the same count re-announces next open |
| Mouse resting over the list steals the active row while arrowing | `pointerenter` fires when rows move under the cursor | `pointermove` with `pointerType === 'mouse'` |
| Whole WebView scrolls when arrowing | `scrollIntoView` scrolls every ancestor | set `wrap.scrollTop` directly; when the active row is first in its group, bring the group heading into view too |
| Tap on a row drops the phone keyboard and the layout jumps | `mousedown` blurs the input | `mousedown` `preventDefault` on the list area |
| A command opens a dialog that renders *under* the palette | both are layers; the palette was still open | close the palette first, then run; z-index 650 < 700 on the fallback path |
| Page behind scrolls on iOS | `overflow:hidden` doesn't lock the WKWebView scroller | `position:fixed` body lock at `-scrollY`, restore on close (`dialog.md`) |
| XSS through match highlighting | `innerHTML` with `<mark>` | build text nodes and `<mark>` elements |
| Highlight off by one on accented labels | hit indices computed on the NFD-folded string | the recipe's labels fold 1:1. For accented labels use the index map from `recipes/combobox.html` |
| `[hidden]` hint still visible | a class `display:` rule beats the UA `[hidden]` rule | add `.x[hidden]{display:none}` beside any `display` rule |

## The recipe

`recipes/command-palette.html`: one file, no network, vanilla JS. It contains a 48px trigger ("Search commands", with a ⌘K/Ctrl K hint) and a global ⌘/Ctrl+K toggle. The modal holds a combobox input and a grouped listbox: **Recent** (3, empty root query only), **Navigate**, **Actions** and **Help**, 14 rows at rest. Fuzzy ranking runs over labels and keywords, and the best match is active. Arrows wrap across groups and Enter runs the command, writing to `[data-test=output]`. The Escape ladder is clear → pop → close, and focus returns to the trigger. **Change world…** pushes a sub-page (crumb, Back button, 3 worlds, current world preselected and marked); Backspace on an empty query pops back to the parent query and row. Picking a world re-tints `--w-accent` (violet `#9D7FFF` / cyan `#6FE2FF` / gold `#E8B84B`). The footer labels follow state (↵ Run/Open, Esc Clear/Back/Close, ⌫ Back). There is a polite live region ("3 results", "Change world, 3 results"), a 200ms empty-state hold, 48px rows, a list height that follows the results, and no motion under reduced motion.

**Feature ladder** (the exact checks `--floor` removes):

1. `'showModal' in HTMLDialogElement.prototype` → native `showModal()`: top layer, page inert.
2. else `'inert' in HTMLElement.prototype` → `<dialog open>` as a fixed overlay at z-index 650, plus `role=dialog`, `aria-modal`, and inert siblings.
3. else (iOS 15.0–15.3) → the same overlay with `aria-hidden` siblings and a focusin guard.

Every path uses the same Tab loop, Escape ladder, explicit focus return and body scroll lock, so a single test plan covers all three. CSS gating: the only modern CSS is `:focus-visible`, which falls back through `@supports not selector(:focus-visible)` (iOS 15.0–15.3). No color-mix, no `@starting-style` and no anchor positioning are needed. The open animation is a keyframe, which iOS 15 runs.

**The ranking (clean-room; no cmdk source).** Every query character must appear in order. Each matched character earns 1.0 when it directly follows the previous match (or is the label's first character), 0.8 at a word start, and otherwise 0.3 minus 0.01 per skipped character (floor 0.1). Two passes run and the better one counts: greedy-leftmost, and word-start-first, which is what makes `nje` find **N**ew **j**ournal **e**ntry. The score is the mean weight times a length tie-break of at most 10%. A keyword (alias) match counts at 0.9 of a label match. Results checked with node against the recipe's own data: `sh` → Share profile link 0.968, Keyboard shortcuts 0.871, Go to Home 0.568 (via the alias "dashboard"); `jour` → Go to Journal 0.933 > New journal entry 0.925; `set` → Open Settings 0.915; `zz` → none.

```js
var SEP = /[\s\-_\/.:,]/;
function fold(s) { return s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); }
function pass(t, q, wordFirst) {
  var total = 0, prev = -1, hits = [];
  for (var k = 0; k < q.length; k++) {
    var ch = q[k], i = -1, j;
    if (t[prev + 1] === ch) i = prev + 1;                       // continuous always wins
    else if (wordFirst) {                                       // jump to the next word starting with ch
      for (j = prev + 1; j < t.length; j++) if (t[j] === ch && (j === 0 || SEP.test(t[j - 1]))) { i = j; break; }
    }
    if (i < 0) i = t.indexOf(ch, prev + 1);
    if (i < 0) return null;                                     // not a subsequence: no match
    total += i === prev + 1 ? 1 : (SEP.test(t[i - 1]) ? 0.8 : Math.max(0.1, 0.3 - 0.01 * (i - prev - 1)));
    hits.push(i); prev = i;
  }
  return { s: total / q.length * (1 - Math.min(0.1, (t.length - q.length) * 0.002)), hits: hits };
}
function scoreText(t, q) { var a = pass(t, q, false), b = pass(t, q, true); if (!a) return null; return b && b.s > a.s ? b : a; }
function rank(cmd, q) {
  var best = scoreText(cmd.f, q), s = best ? best.s : 0, hits = best ? best.hits : null;
  (cmd.keywords || []).forEach(function (kw) { var r = scoreText(fold(kw), q); if (r && r.s * 0.9 > s) { s = r.s * 0.9; hits = null; } });
  return { s: s, hits: hits };
}
// buildView(page, query, recents): empty query -> [Recent] + groups in source order;
// otherwise each group keeps its matches sorted desc, empty groups drop, groups sort by best score (stable).
```

The Escape ladder, pages, and the keys that differ from the combobox recipe:

```js
function escape() {                          // also wired to Android hardware back
  if (input.value) { input.value = ''; render(); return; }
  if (stack.length > 1) { pop(); return; }
  closePalette();                            // focus -> recorded opener, else the trigger
}
function push(pageId) {                      // remember where we were, then clear for the child page
  top().query = input.value; top().activeUid = view[active] ? view[active].uid : null;
  stack.push({ page: pageId, query: '', activeUid: null }); input.value = '';
  setPageChrome(); render(); announce(PAGES[pageId].title);
}
function pop() {                             // back restores the parent's query AND its active row
  stack.pop(); input.value = top().query || ''; setPageChrome(); render(top().activeUid);
}
document.addEventListener('keydown', function (e) {           // capture: before the dialog's own Esc
  if ((e.metaKey || e.ctrlKey) && !e.altKey && !e.shiftKey && (e.key === 'k' || e.key === 'K')) {
    e.preventDefault(); if (e.repeat) return;
    if (isOpen) closePalette(); else openPalette(null); return;
  }
  if (!isOpen || e.isComposing || e.keyCode === 229) return;
  if (e.key === 'Escape') { e.preventDefault(); escape(); return; }
  if (e.key === 'Tab') { e.preventDefault(); /* cycle [Back?, input, Close] */ }
}, true);
input.addEventListener('keydown', function (e) {
  if (e.key === 'ArrowDown') { e.preventDefault(); move(1); }  // move() wraps across groups
  else if (e.key === 'ArrowUp') { e.preventDefault(); move(-1); }
  else if (e.key === 'Enter') { e.preventDefault(); if (!e.repeat) run(view[active]); }   // page item -> push
  else if (e.key === 'Backspace' && !input.value && stack.length > 1) { e.preventDefault(); if (!e.repeat) pop(); }
});
// empty state: list.hidden = !view.length; "No results" only after 200ms of continuous zero results
// run(v): if v.c.page -> push; else remember(id) -> closePalette() -> perform (close BEFORE running)
```

**Test plan** (65 steps, embedded as `#recipe-test`; over the 55-step guide because it proves the page stack and all three Escape rungs). It proves the following. Ctrl+K opens with focus in the input and `aria-expanded=true`. The empty root shows 14 options in 4 groups, with the first recent active. ArrowUp wraps to the last row and ArrowDown wraps back. Typing `sh` gives 3 options in 3 groups, `cmd-share-profile` active, "3 results" announced and the Esc hint reading "Clear". Arrows cross groups (shortcuts → home) and wrap. Enter runs the command (output text), closes the palette, and puts focus back on the trigger. Reopening by click shows the run command at the top of Recent. `zz` shows the held empty state and announces "No results". Escape clears the query and the palette stays open with 14 rows. `world` ranks Change world first, and Enter pushes the sub-page (crumb, 3 options, current world active). Backspace on the empty query pops back to Change world. Picking Higher-Self sets `html[data-world=higher]` and returns focus. Finally, Ctrl+K → Enter on the top recent pushes the page with the current world preselected, Escape pops, Escape closes, and focus is back on the trigger.

## Per surface

- **Alt. Ego (vanilla, Capacitor, iOS 15 floor).** The recipe ships as-is (every path is iOS 15.0-safe). On a phone, present it as the app's **search bar** at the top of the home screen: same component, same registry, opened by tap. ⌘K is a bonus for iPad keyboards. The registry is `{id, label, keywords, page?, world?, run}`. World switching is a page, and picking a world re-tints `--w-accent`. Wire Android back to `palBack()`. Persist recents with Capacitor Preferences, or `localStorage` inside try/catch. Do not adopt cmdk (React).
- **Next.js prod (Auctus portal, PropSignal, WSO).** Use shadcn `Command` + `CommandDialog` (cmdk). The props and code that matter are `loop`; `vimBindings={false}` (Windows Ctrl+K); `keywords` on every `CommandItem`; `shouldFilter={false}` + your own ranked server results for a live book (WSO deals); and `CommandEmpty` wrapped in a 200ms delayed render, never shown while `isLoading`. The ⌘K `useEffect` toggles `setOpen(o => !o)` with `preventDefault` and ignores `e.repeat`. Put the palette on the 650 layer and dialogs on 700 (`linear.md`). Add the footer and the Escape ladder yourself: by default Radix closes on the first Escape. Implement it with `onKeyDown` on `Command`: when the query is non-empty, `preventDefault` and clear. Whether Radix's `onEscapeKeyDown` then needs `preventDefault` too is UNVERIFIED. For WSO, add Raycast's ⌘↵ secondary verb and Linear's open-on-selection.
- **One-file tools / cockpits (JARVIS :30xx).** Use the recipe with one command registry per cockpit. `actions[0]` is ↵ and `actions[1]` is ⌘↵, following Raycast's rule (`raycast.md`). Adopt Raycast's Common shortcut table for the per-row verbs, and keep the footer: it is the onboarding.
- **Prototypes (React + Tailwind v4 + Motion).** Use cmdk directly (`emil-kowalski-libs.md` setup) and style `[cmdk-item][data-selected=true]`. Animate `h-[var(--cmdk-list-height)]`. Do not animate the close.

## Sources

Fetched this session (2026-10-18):

- https://raw.githubusercontent.com/dip/cmdk/main/README.md (Command.Dialog composes Radix Dialog, `loop`, `shouldFilter`, `filter`/`keywords`, pages example Esc/Backspace, Empty/Loading, groups `hidden`, 2,000–3,000 items, `--cmdk-list-height`)
- https://mantine.dev/x/spotlight/ (Ctrl+K and Cmd+K default, `shortcut={null}`, open/close/toggle, `limit` 5–7, not scrollable by default, label/description/keywords filter)
- https://ui.shadcn.com/docs/components/command ("uses the cmdk component by Dip"; Base UI / React Aria / Radix tabs; parts)
- https://react-aria.adobe.com/Autocomplete (CommandPalette example in Modal + Dialog, ⌘J, `useFilter` `contains`, `disableVirtualFocus` false, `disableAutoFocusFirst` false)

Built on (existing references and patterns, cited by file): `patterns/dialog.md` + `recipes/dialog.html`, `patterns/combobox.md` + `recipes/combobox.html`, `references/emil-kowalski-libs.md`, `references/raycast.md`, `references/linear.md`, `references/mantine.md`, `references/heroui.md`, `references/platform-motion.md`, `areas/learning/ui-libraries/CONTRACT.md`.
