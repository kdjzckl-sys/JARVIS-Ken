# Drag and drop: dnd-kit, Pragmatic drag and drop, React Aria DnD

> Verified 2026-10-18 · `@dnd-kit/core` 6.3.1 + `@dnd-kit/sortable` 10.0.0 (MIT, legacy line) · `@dnd-kit/react` 0.5.1 (MIT, pre-1.0, new line) · `@atlaskit/pragmatic-drag-and-drop` 4.0.0 (Apache-2.0) · `@react-aria/dnd` 3.12.1 (Apache-2.0; ships inside `react-aria-components`) · status: all four active on npm, none marked deprecated in registry metadata. No library does this for you on a phone-first vanilla app: the vanilla recipe below is the Alt. Ego answer.

## What it is

Three ways to reorder and move things by dragging, with different input models and different accessibility ownership.

| | dnd-kit | Pragmatic drag and drop (Atlassian) | React Aria DnD |
|---|---|---|---|
| Packages | Legacy: `@dnd-kit/core` 6.3.1, `@dnd-kit/sortable` 10.0.0. New: `@dnd-kit/react` 0.5.1 (bindings) over `@dnd-kit/dom` (sensors) | `@atlaskit/pragmatic-drag-and-drop` 4.0.0 core + optional packages | `useDragAndDrop` etc. in `react-aria-components` / `@react-aria/dnd` 3.12.1 |
| License | MIT | Apache-2.0 | Apache-2.0 |
| React required | Yes for core/sortable (peer `react >=16.8`) and `@dnd-kit/react` (peer 18 or 19). The docs home says "First-class support for React, Vue, Svelte, Solid" (dndkit.com), UNVERIFIED which packages ship for non-React | **No.** Core deps are only `raf-schd`, `@babel/runtime`, `bind-event-listener`; react is a devDependency. Docs: "any experience on any tech stack" | Yes |
| Input model | Pointer-event sensors (`PointerSensor`: mouse, touch, pen) plus `KeyboardSensor`. It does not use the native HTML5 drag API (UNVERIFIED by a fetched statement; the sensor page describes pointer events and offsets, not `dragstart`) | Wraps the **native HTML5 drag and drop** API ("working with the browsers powerful and flexible built in drag and drop functionality") | Native drag events for pointer, plus its own keyboard and screen-reader modes |
| Keyboard drag | Built in: `KeyboardSensor`, configurable `keyboardCodes` (start, cancel, end, arrows), `offset` px per arrow press, Shift multiplies by 5 | **Not provided.** Docs: core "does not enable accessible controls automatically"; you build a "Move" menu / buttons, and the docs advise against arrow-key controls | Built in: Enter on a draggable starts; Tab cycles drop targets; Enter drops; Escape cancels |
| Announcements | Page fetched did not cover them (UNVERIFIED for 0.5.1; legacy core has an `Accessibility` component with announcements, UNVERIFIED this session) | `@atlaskit/pragmatic-drag-and-drop-live-region` helper: you call `announce(...)` | "Screen reader announcements are included" (react-aria.adobe.com/dnd); touch screen-reader users double-tap to start |
| Touch | Pointer sensor; per-pointer-type constraints. The docs' touch example is a 250ms delay "to avoid hijacking scroll gestures" | Whatever the native API does on that device. iOS long-press behavior is UNVERIFIED (see Gotchas) | Page covers touch screen readers only; no long-press description found |
| Auto-scroll | Not on the fetched sensors page (UNVERIFIED) | Optional package `...-auto-scroll` (plain JS) | Not on the fetched page |
| Virtualized lists | UNVERIFIED | UNVERIFIED (native API, per-element listeners register/unregister as rows mount) | Not on the fetched page |
| Bundle size | UNVERIFIED (not fetched) | Docs give no KB figure on the pages fetched | UNVERIFIED |

## Setup

**dnd-kit, which line.** The registry still serves `@dnd-kit/core` 6.3.1 / `@dnd-kit/sortable` 10.0.0 as `latest` with no deprecation flag, while `@dnd-kit/react` 0.5.1 is the line the current docs (dndkit.com/react) document (`DragDropProvider`, `useDraggable`, `useSortable`, sensors from `@dnd-kit/dom`). 0.5.x is pre-1.0, so API churn is possible. Whether the legacy line is "recommended against" is UNVERIFIED (no fetched statement). Rule here: new Next code takes `@dnd-kit/react` pinned exact; an existing codebase on core/sortable stays.

```tsx
// @dnd-kit/react, per dndkit.com/react/guides/sensors (names verified there)
import { DragDropProvider } from '@dnd-kit/react';
import { useSortable } from '@dnd-kit/react/sortable'; // import path UNVERIFIED, check the quickstart
```

PointerSensor constraints (verified): `distance` (example 8px), `delay` (example 200ms, 10px tolerance), either satisfies; branch on `event.pointerType`; touch example 250ms. `preventActivation` blocks start while an input inside the item has focus.

**Pragmatic.**

```bash
npm i @atlaskit/pragmatic-drag-and-drop @atlaskit/pragmatic-drag-and-drop-auto-scroll @atlaskit/pragmatic-drag-and-drop-live-region
```

Optional package list (fetched): `hitbox` (closest-edge info), `react-drop-indicator`, `flourish`, `auto-scroll`, `react-accessibility` (opinionated controls), `live-region`, `react-beautiful-dnd-migration`, `unit-testing`. The `react-beautiful-dnd-autoscroll` port is deprecated in favour of `auto-scroll`. Package names beyond the core are inferred from the docs labels: confirm exact npm names before install (UNVERIFIED).

**React Aria.** `useDragAndDrop` returns `dragAndDropHooks` you pass to a collection (`ListBox`, `GridList`, `Table`). Reorder: `onReorder` handler calling `list.moveBefore` / `list.moveAfter` on a `useListData`; trees use `onMove`. `DropIndicator` renders the insertion marker. Type guards: `isTextDropItem`, `isFileDropItem`, `isDirectoryDropItem`.

## Behavior model

| Concern | dnd-kit | Pragmatic | React Aria | Our vanilla recipe |
|---|---|---|---|---|
| Drag source | Pointer events, element transformed by the lib | Browser draws a native drag preview (opacity ~0.8, small shadow; Windows dims previews wider/taller than 280px) | Native | Pointer events on a handle, element transformed |
| Pick-up gesture, mouse | `distance` or `delay` constraint | Native drag threshold | Native | 4px move on the handle |
| Pick-up gesture, touch | `delay` constraint, tolerance px | Platform decides | Platform decides | 250ms long-press on the handle |
| Keyboard | Space/Enter start (default keys configurable), arrows move, Escape cancels | You provide Move buttons/menu | Enter, Tab to a target, Enter, Escape | Space, arrows, Space/Enter, Escape |
| SC 2.5.7 single-pointer alternative | Not provided, you add it | Not provided, you add it (docs recommend a Move menu) | Keyboard mode is not a single-pointer alternative; add one | Move up / Move down buttons |
| Cursor | Yours | Browser-controlled via `dropEffect` only; Safari uses `cursor:default` for `link` | Browser | Yours |

## Signature patterns

1. **Sensor constraints per pointer type** (dnd-kit): distance for mouse (8px), delay for touch (250ms) so scrolling is not hijacked.
2. **Drop indicator via closest edge** (Pragmatic `hitbox`): the target reports top/bottom edge, you render a line.
3. **Move menu on the item** (Pragmatic accessibility guidelines): one action trigger per draggable, a "..." button opening "Move to top", "Move to Doing"; names include the item, e.g. "Move task 'clean dishes' to top of backlog". If movement is the only action, the drag handle becomes the menu button.
4. **Live-region sentence with old and new place**: `announce('Task "Clean dishes" moved to list "Doing" from "Todo".')`, and return focus to the trigger after the action.
5. **Drag affordance** (React Aria): a focusable element starts drag for its parent item because the item itself has competing interactions (selection).

## Replicate without the dependency

Sortable list, up to about 20 items, vanilla, no network. Behavior: pointer drag from a 48px handle (mouse after 4px, touch after a 250ms long-press that cancels if you move more than 10px first); keyboard on the handle (Space grab, Up/Down move, Space or Enter drop, Escape restores the original index); an `aria-live` region announcing grab, each move, drop, cancel; Move up / Move down buttons as the SC 2.5.7 alternative; reduced motion removes transitions and the lift transform. Recolor per world by changing `--w-accent` (`#9D7FFF` Astra, `#6FE2FF` Higher-Self, `#E8B84B` Brotherhood); text on the accent fill is `#0B0B12`.

```html
<style>
  :root { --w-accent: #6FE2FF; --bg:#0B0B12; --card:#15151F; --fg:#ECECF4; }
  body { background:var(--bg); color:var(--fg); font:16px system-ui; margin:0; padding:16px; }
  .sl { list-style:none; margin:0; padding:0; display:grid; gap:8px; }
  .sl li { display:flex; align-items:center; gap:4px; min-height:56px; padding:4px; background:var(--card);
           border-radius:12px; transition:box-shadow .15s, background .15s; }
  .sl li .t { flex:1; padding:0 8px; }
  .sl button { min-width:48px; min-height:48px; border:0; border-radius:10px; background:transparent; color:var(--fg); font-size:20px; }
  .sl .h { touch-action:none; cursor:grab; }            /* handle only: the rest of the row still scrolls */
  .sl button:focus-visible { outline:3px solid var(--w-accent); outline-offset:2px; }
  .sl li.lift { background:#1D1D2B; box-shadow:0 0 0 2px var(--w-accent), 0 8px 24px #0009; position:relative; z-index:2; }
  .sl li.grab { box-shadow:0 0 0 2px var(--w-accent); }  /* keyboard grabbed */
  .sl li.lift { transition:none; }
  @media (forced-colors: active) { .sl li.lift, .sl li.grab { outline:2px solid Highlight; } }
  @media (prefers-reduced-motion: reduce) { .sl li { transition:none; } }
  .sr { position:absolute; width:1px; height:1px; overflow:hidden; clip-path:inset(50%); }
</style>
<ul class="sl" id="sl">
  <li><button class="h" aria-label="Reorder: Morning sprint" aria-describedby="hint">&#8942;&#8942;</button><span class="t">Morning sprint</span>
      <button class="up" aria-label="Move Morning sprint up">&#8593;</button><button class="dn" aria-label="Move Morning sprint down">&#8595;</button></li>
  <li><button class="h" aria-label="Reorder: Read 20 pages" aria-describedby="hint">&#8942;&#8942;</button><span class="t">Read 20 pages</span>
      <button class="up" aria-label="Move Read 20 pages up">&#8593;</button><button class="dn" aria-label="Move Read 20 pages down">&#8595;</button></li>
  <li><button class="h" aria-label="Reorder: Ship one feature" aria-describedby="hint">&#8942;&#8942;</button><span class="t">Ship one feature</span>
      <button class="up" aria-label="Move Ship one feature up">&#8593;</button><button class="dn" aria-label="Move Ship one feature down">&#8595;</button></li>
</ul>
<p id="hint" class="sr">Press Space to grab, arrow keys to move, Space to drop, Escape to cancel.</p>
<div id="live" class="sr" aria-live="assertive" aria-atomic="true"></div>
<script>
(() => {
  const list = document.getElementById('sl'), live = document.getElementById('live');
  const items = () => [...list.children];
  const name = li => li.querySelector('.t').textContent;
  const say = m => { live.textContent = ''; setTimeout(() => live.textContent = m, 30); };
  const pos = li => `position ${items().indexOf(li) + 1} of ${items().length}`;
  const move = (li, to) => {                       // to: 0..n-1, shared by every input path
    const kids = items(); to = Math.max(0, Math.min(kids.length - 1, to));
    if (to === kids.indexOf(li)) return false;
    list.insertBefore(li, to > kids.indexOf(li) ? kids[to].nextSibling : kids[to]); return true;
  };

  // 1. SC 2.5.7 alternative: single-click buttons (also the fastest path on a phone)
  list.addEventListener('click', e => {
    const b = e.target.closest('.up,.dn'); if (!b) return;
    const li = b.closest('li'), d = b.classList.contains('up') ? -1 : 1;
    if (move(li, items().indexOf(li) + d)) say(`${name(li)} moved to ${pos(li)}`);
    else say(`${name(li)} is already ${d < 0 ? 'first' : 'last'}`);
    b.focus();
  });

  // 2. Keyboard on the handle
  let kb = null; // {li, from}
  list.addEventListener('keydown', e => {
    const h = e.target.closest('.h'); if (!h) return; const li = h.closest('li');
    if (!kb && (e.key === ' ' || e.key === 'Enter')) { e.preventDefault(); kb = { li, from: items().indexOf(li) };
      li.classList.add('grab'); say(`Grabbed ${name(li)}, ${pos(li)}. Arrow keys to move.`); return; }
    if (!kb || kb.li !== li) return;
    if (e.key === 'ArrowUp' || e.key === 'ArrowDown') { e.preventDefault();
      if (move(li, items().indexOf(li) + (e.key === 'ArrowUp' ? -1 : 1))) { say(`${name(li)}, ${pos(li)}`); h.focus(); } }
    else if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); li.classList.remove('grab'); say(`Dropped ${name(li)} at ${pos(li)}`); kb = null; }
    else if (e.key === 'Escape') { e.preventDefault(); move(li, kb.from); li.classList.remove('grab'); say(`Cancelled. ${name(li)} back at ${pos(li)}`); kb = null; h.focus(); }
  });
  list.addEventListener('focusout', e => { if (kb && e.target.closest('li') === kb.li && !kb.li.contains(e.relatedTarget)) { kb.li.classList.remove('grab'); kb = null; } });

  // 3. Pointer drag from the handle: mouse = 4px, touch = 250ms long-press
  let d = null;
  list.addEventListener('pointerdown', e => {
    const h = e.target.closest('.h'); if (!h || d || e.button > 0) return;
    const li = h.closest('li');
    d = { li, id: e.pointerId, h, sx: e.clientX, sy: e.clientY, from: items().indexOf(li), on: false, t: null };
    if (e.pointerType === 'mouse') { /* starts after 4px in pointermove */ }
    else d.t = setTimeout(() => lift(e.clientY), 250);
    h.setPointerCapture(e.pointerId);
  });
  function lift(y) {
    const r = d.li.getBoundingClientRect(); d.on = true; d.gy = y - r.top;
    d.li.classList.add('lift'); if (navigator.vibrate) navigator.vibrate(8);
    say(`Lifted ${name(d.li)}, ${pos(d.li)}`);
  }
  list.addEventListener('pointermove', e => {
    if (!d || e.pointerId !== d.id) return;
    if (!d.on) {
      const dist = Math.hypot(e.clientX - d.sx, e.clientY - d.sy);
      if (e.pointerType === 'mouse' ? dist > 4 : dist > 10) {   // touch: moving first = the user is scrolling, so abort
        if (e.pointerType === 'mouse') lift(e.clientY); else { clearTimeout(d.t); d = null; } }
      return;
    }
    e.preventDefault();
    const li = d.li; li.style.transform = '';
    let r = li.getBoundingClientRect(), c = e.clientY - d.gy + r.height / 2, prev, next;
    while ((prev = li.previousElementSibling) && c < mid(prev)) list.insertBefore(li, prev);
    while ((next = li.nextElementSibling) && c > mid(next)) list.insertBefore(next, li);
    r = li.getBoundingClientRect();
    li.style.transform = `translateY(${e.clientY - d.gy - r.top}px)`;
    edgeScroll(e.clientY);
  });
  const mid = el => { const r = el.getBoundingClientRect(); return r.top + r.height / 2; };
  function edgeScroll(y) { const z = 56, v = innerHeight;               // simple auto-scroll near viewport edges
    if (y < z) scrollBy(0, -12); else if (y > v - z) scrollBy(0, 12); }
  function end(cancel) {
    if (!d) return; clearTimeout(d.t); const { li } = d;
    if (d.on) { li.style.transform = ''; li.classList.remove('lift');
      if (cancel) { move(li, d.from); say(`Cancelled. ${name(li)} back at ${pos(li)}`); } else say(`Dropped ${name(li)} at ${pos(li)}`); }
    d = null;
  }
  list.addEventListener('pointerup', e => { if (d && e.pointerId === d.id) end(false); });
  list.addEventListener('pointercancel', e => { if (d && e.pointerId === d.id) end(true); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && d && d.on) end(true); });
  list.addEventListener('contextmenu', e => { if (e.target.closest('.h')) e.preventDefault(); }); // long-press menu on touch
})();
</script>
```

Reduced motion: the only motion is the lift ring and the cursor-following transform, which is direct manipulation, not animation, so it stays; transitions are removed. Auto-scroll in the recipe is a 12px-per-event nudge, not a rAF loop: it only fires while the pointer moves. For lists over about 20 items or nested scrollers, use a rAF loop or Pragmatic's auto-scroll package. Not run on a device. `touch-action:none` is on the handle only; if the whole row is draggable on a phone, the page cannot scroll, which is why the handle exists.

## Gotchas

1. **SC 2.5.7 is AA and separate from keyboard.** Normative: "All functionality that uses a dragging movement for operation can be achieved by a single pointer without dragging", unless dragging is essential or user-agent determined. Understanding doc: a keyboard-accessible drag still fails 2.5.7 without a click/tap alternative; swipe/flick alternatives do not count and may fail 2.5.1; the worked example is a kanban board with an arrow button instead of dragging. React Aria's Enter-Tab-Enter mode and dnd-kit's KeyboardSensor satisfy keyboard access, not 2.5.7. Every library here needs the Move buttons.
2. **Pragmatic ships no accessibility UI.** Its guidelines put the work on you: a visible control per drag outcome, descriptive button names, live-region announcements with old and new position, focus back to the trigger. It also advises against arrow-key controls (confusing unseen; JAWS mode switching). Our recipe uses arrows on a focused handle with an explicit grab state, which is the dnd-kit/APG-style model; keep the buttons regardless.
3. **Native HTML5 DnD on iPhone is the risk for Pragmatic in Alt. Ego.** BCD: `HTMLElement.draggable` is `safari_ios: 4`, `safari: 5`, `chrome: 4`, `firefox: 2`, which only says the attribute exists. Whether a finger long-press starts a native drag of an arbitrary element in iOS 15.0 WKWebView, and how it interacts with scrolling and the system text-selection/callout, was not verified (Pragmatic's constraints page, accessibility page and about page said nothing on touch or iOS). Treat as UNVERIFIED until tested on a real iOS 15 device or simulator. Pointer-event sensors (dnd-kit, our recipe) avoid the question but must manage `touch-action` themselves.
4. **Touch scroll vs drag.** dnd-kit's own touch example uses a 250ms delay "to avoid hijacking scroll gestures". Without a delay or a handle with `touch-action:none`, the list cannot be scrolled by dragging on it.
5. **Browser controls the native cursor and preview.** Pragmatic: cursor is controlled only by `dropEffect` (Safari: `cursor:default` for `link`); the native preview is dimmed ~0.8; on Windows, previews over 280px are dimmed hard.
6. **Pre-1.0.** `@dnd-kit/react` 0.5.1: pin exact, expect breaking minors. The legacy `core`/`sortable` are stable but pair `sortable` 10.0.0 with `core ^6.3.0`.
7. **Keys are layout-aware.** dnd-kit `keyboardCodes` follow `KeyboardEvent.key`, so remapped keyboards work; `preventActivation` is needed when the item contains an input, or Space types into the field and grabs.
8. **Announcements must carry state change, not just verbs.** "Grabbed", "moved to position 2 of 5", "dropped at position 2", "cancelled, back at position 4". An assertive region that is cleared then set (as in the recipe) re-announces identical strings.
9. **Long-press on the handle opens the iOS/Android callout or context menu** unless prevented (recipe: `contextmenu` preventDefault on the handle; add `-webkit-touch-callout:none; user-select:none` on the handle if it shows text selection, UNVERIFIED on iOS 15).

## Use / don't use (per surface)

| Surface | Choice |
|---|---|
| **(a) Alt. Ego vanilla, iOS 15.0 floor, reorder a short quest list** | **Replicate** with the recipe above (pointer events + handle + Move up/down + keyboard). Verdict against iOS 15.0: pointer events, `setPointerCapture`, `touch-action` are used here and were not individually BCD-checked this session, so mark `ships with fallback` pending a device run (the Move buttons are the guaranteed-working path with no drag at all). **Pragmatic is the only candidate third-party lib** (framework-agnostic, Apache-2.0, ~3 tiny runtime deps) but its native-drag touch behavior on iOS 15 is UNVERIFIED and it ships zero a11y UI, so you would write the same Move buttons and live region anyway. Adopt only after a device test and an Ultron audit (hub rule 7). Not dnd-kit (React), not React Aria (React). |
| **(b) Next.js kanban cockpit** | **`@dnd-kit/react` (pinned exact)** if you want pointer sensors, a built-in KeyboardSensor and multi-container sortable with minimal wiring; add per-card Move menu for 2.5.7. **Pragmatic** if the board is large or virtualized (native API, per-element listeners, auto-scroll package, `hitbox` edges) and you accept building the keyboard/Move menu yourself as Atlassian's guidelines describe. **React Aria** if the board is built from RAC `GridList`/`ListBox` already (it is the only one with a complete built-in keyboard + screen-reader DnD mode). One primitive family per app (hub rule 6): if the app is on React Aria or Base UI, do not add a second behavior stack lightly. |
| **(c) Dense sortable table** | Row reorder in a TanStack v9 table (`data-grids.md`): **dnd-kit sortable** on a handle cell, or **React Aria `Table` with `useDragAndDrop`** if the table is RAC. For large virtualized rows prefer Pragmatic (UNVERIFIED on virtualization behavior; test). Always keep a "Move to position" or up/down control in a row menu: dragging across 1,000 rows is not a single-pointer-accessible operation. Reorder is rare in a sortable table; consider whether you need drag at all. |
| One-file cockpits | The recipe; keyboard-first. |

## Sources

- https://registry.npmjs.org/@dnd-kit/core/latest (6.3.1, MIT)
- https://registry.npmjs.org/@dnd-kit/react/latest (0.5.1, MIT)
- https://registry.npmjs.org/@dnd-kit/sortable/latest (10.0.0, MIT)
- https://registry.npmjs.org/@atlaskit/pragmatic-drag-and-drop/latest (4.0.0, Apache-2.0)
- https://registry.npmjs.org/@react-aria/dnd/latest (3.12.1, Apache-2.0)
- https://dndkit.com/ (overview only)
- https://dndkit.com/react/guides/sensors (PointerSensor/KeyboardSensor constraints)
- https://atlassian.design/components/pragmatic-drag-and-drop/about
- https://atlassian.design/components/pragmatic-drag-and-drop/accessibility-guidelines
- https://atlassian.design/components/pragmatic-drag-and-drop/optional-packages
- https://atlassian.design/components/pragmatic-drag-and-drop/web-platform-design-constraints
- https://react-aria.adobe.com/dnd (301 target of react-spectrum.adobe.com/react-aria/dnd.html)
- https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/HTMLElement.json (first 100,000 characters read; `draggable` versions)
- Fetch returned 404: https://dndkit.com/react/guides/accessibility (so dnd-kit announcements remain UNVERIFIED)
