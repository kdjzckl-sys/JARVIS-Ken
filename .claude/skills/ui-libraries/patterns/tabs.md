# Pattern: Tabs (and the segmented control)

> Verified 2026-10-18 · APG: https://www.w3.org/WAI/ARIA/apg/patterns/tabs/ · recipe: recipes/tabs.html (harness status filled in by JARVIS)

Tabs switch between sibling panels of **one view**. Three things get called "tabs" and only one of them is `role="tablist"`. Most tab bugs are a wrong pick, not a wrong keyboard handler.

## Pick the right pattern

The test that decides it: **does the switch change where the user is, or what this view shows?**

| You are building | Pattern | Semantics | Keyboard | Why not tabs |
|---|---|---|---|---|
| 2–7 sibling panels of one screen, content already rendered (profile: Overview / Rituals / History) | **Tabs, automatic activation** | `tablist` / `tab` / `tabpanel` | roving tabindex, arrows select, Tab into the panel | n/a: this is the case |
| Same, but showing a panel costs a fetch or a heavy render | **Tabs, manual activation** | same | arrows move focus only, Enter/Space selects | n/a |
| Top-level app destinations (a phone tab bar, the world switcher) | **Navigation** | `<nav>` + `<a>`/`<button>` + `aria-current="page"` (UNVERIFIED: ARIA spec not fetched this session) | plain Tab between items, no arrows | each destination is a whole screen with its own heading, history entry and back-button expectation; tab semantics announce "tab 1 of 3" for what is really a place |
| One value out of 2–5 that changes the **same** content (chart range Week / Month / Year, list vs grid) | **Segmented control = radio group** | native `<input type="radio">` in a `<fieldset>`, styled | browser-native: arrows move and check, Tab enters on the checked radio | there are no panels; the content re-renders in place. Radios give the keyboard contract free, iOS 15.0 included |
| Independent on/off options shown as joined buttons (Bold / Italic) | **Toggle button group** | `<button aria-pressed>` (UNVERIFIED: not fetched) | Tab between buttons | multi-select is not a tab set |
| Sections that can all be open at once, or long content on a phone | **Accordion / disclosure** (`<details>`) | `<details>`/`<summary>` | Enter/Space toggles | tabs hide content behind a choice; if users need two sections at once, tabs are wrong |
| Steps that must happen in order | **Stepper** | ordered list + `aria-current="step"` (UNVERIFIED) | buttons | tabs imply free order |

**Visual is not semantics.** iOS draws a segmented control that sometimes switches panels; M3 draws primary tabs that are often destinations. Choose the role by behavior, then style it however the design wants. The recipe's sliding indicator works on all three.

### The Alt. Ego world switcher: not tabs

Astra / Higher-Self / Brotherhood are **three worlds**, each a full screen with its own rules (`areas/learning/altego-ui/principles.md`: "Distinct worlds need distinct *rules*"), switched by View Transitions, with `.app-tab` / `.mobile-tab` bars. That is top-level navigation. Use `<nav aria-label="Worlds">` with buttons (or `<a href="#astra">` if each world gets a hash), mark the current one with `aria-current="page"`, move focus to the new world's heading after the switch, and let Android back return to the previous world if worlds are history entries. Keep everything visual from the recipe (the indicator, the `--w-accent` re-tint, the View Transition swap); drop `role="tab"`, the arrow keys and the roving tabindex.

Inside a world, a set of sibling panels (Astra's chart / transits / notes, a Brotherhood profile's sections) **is** tabs. That is where the recipe goes, verbatim. The recipe uses the world names as its demo labels so the re-tint shows; that is a demo, not a ruling that the app shell is a tablist.

## The contract (APG)

From the APG Tabs pattern page (fetched 2026-10-18).

**Roles and properties.**

| Element | Role / attribute | Rule |
|---|---|---|
| Container | `role="tablist"` | labelled by `aria-labelledby` (visible label) or `aria-label` |
| Container | `aria-orientation="vertical"` | only for vertical lists; horizontal is the default |
| Each tab | `role="tab"`, inside the tablist | `aria-selected="true"` on the active tab, `"false"` on the rest |
| Each tab | `aria-controls` | id of its panel |
| Each tab | `aria-haspopup="menu"` or `"true"` | only if the tab has a popup menu (Shift+F10) |
| Each panel | `role="tabpanel"`, `aria-labelledby` | points at its tab |
| Each panel | `tabindex="0"` | when the panel has no focusable content, or its first content is not focusable |

**Keyboard.**

| Key | Behavior |
|---|---|
| Tab | Into the tablist: lands on the **active** tab. Tab again: leaves the tablist to the next tab stop, normally the panel |
| ArrowRight / ArrowLeft | Next / previous tab, **wrapping** last→first and first→last. Activation is optional (that is the automatic/manual choice) |
| ArrowDown / ArrowUp | Same, for `aria-orientation="vertical"` only. A horizontal list does **not** handle them, so the page still scrolls |
| Home / End | First / last tab (optional), activation optional |
| Space / Enter | Activates the focused tab if focusing did not already |
| Shift+F10 | Opens the tab's popup menu, if any |
| Delete | Optional: closes a deletable tab; focus to the next tab, else the previous |

**Automatic vs manual.** APG recommends automatic activation (focus selects) when panels display without noticeable latency, which usually means the content is preloaded. Otherwise automatic activation slows keyboard users, who pay for every panel they arrow past. Manual activation: arrows move focus, Space or Enter selects.

**Where APG is silent and a phone needs more.**
- Touch has no arrows. A tap fires `click`; VoiceOver/TalkBack double-tap fires `click` too. So the click handler is the primary path on a phone, and it must do everything selection does (focus, roving tabindex, indicator, panel).
- WebKit does not focus a `<button>` on click (CONTRACT engine fact). Call `tab.focus()` in the click handler or the roving tab stop and `:focus` styling drift from the selection.
- APG does not say whether manual mode's tab stop follows focus or selection when you leave the list. The recipe resets it to the selected tab on `focusout`, so re-entering lands on what is showing (APG: "places focus on the active tab").
- Screen-reader swipe order walks tabs, then the visible panel. Hidden panels must really be hidden (`hidden`), not just `opacity: 0`.
- Switching tabs is not navigation: do not push history entries, so Android back leaves the screen rather than stepping back through tabs. (If back *should* step through them, they were destinations: see Navigation above.)

## Numbers canon

| Quantity | Value found | Source | We use | Reason |
|---|---|---|---|---|
| Tab height, text only | 48px (primary and secondary) | material-web `_md-comp-primary-navigation-tab.scss`, `_md-comp-secondary-navigation-tab.scss` (v0_192) | **48px** `min-height` | equals Kenneth's 48px floor and M3 |
| Tab height, icon + label | 64px (primary) | same, `with-icon-and-label-text-container-height` | 64px | when icons stack over labels |
| Icon size | 24px | same, `with-icon-icon-size` | 24px | |
| Indicator thickness | primary **3px**, secondary **2px** | same, `active-indicator-height` | **3px** | one level of tabs in Alt. Ego views; use 2px for a second, nested level |
| Indicator shape | `3px 3px 0 0` (primary) | same, `active-indicator-shape` | `3px 3px 0 0` | rounded top only, flush with the divider |
| Label type | `title-small` (size/weight are token references, not resolved in the file) | same | 15px / 600 | resolved size UNVERIFIED for M3; 15px matches Linear's body size (`linear.md`, `--text-regular-size: .9375rem`) |
| Indicator slide | 200ms transition on `translate` + `width` | React Aria Tabs docs (`SelectionIndicator` example) | **240ms on `transform` only** | width is a layout property; equal-width tabs make width constant, so transform alone moves it |
| Easing | standard `cubic-bezier(0.2, 0, 0, 1)` | `material-3.md` | standard | a position change between two resting states, no overshoot needed |
| M3 durations | short4 200ms, medium1 250ms | `material-3.md` | 240ms (between them) | under the harness's ~400ms settle and CONTRACT's ≤300ms |
| Panel height animation | 400ms | React Aria Tabs docs (`TabPanels`) | none | animating height is layout; we cross-fade the panel group instead |
| Panel swap (View Transition) | keep < 400ms (a running VT is an input block) | `platform-motion.md` §1 | old out 140ms, new in 200ms (+6px rise) | short enough to arrow through quickly |
| Tab count | APG gives none | — | 2–5 fixed on a 390px phone; more → scrollable list | 3 equal tabs at 390px with 16px gutters = ~119px each; 5 = ~72px, still ≥ 48px |
| iOS tab-bar icon (Konsta) | 28×28 icon, 12px label | `konsta-ui.md` (`TabbarLinkClasses`) | n/a here | that is the navigation bar (destinations), not a tablist |
| Zag tabs bundle | 16.6 KB raw / 6.4 KB gz | `ark-zag.md` | — | the adopt cost if PRISM vendors Zag |

## How the best libraries do it

| Library | Default activation | Loop | Indicator | Panels | Gets right | Notes |
|---|---|---|---|---|---|---|
| Radix (`radix.md`) | `activationMode="automatic"` | `loop` true | none built in | `data-state` active/inactive | the textbook APG; Tab from trigger into content | `forceMount` for kept panels |
| **Base UI** 1.9.0 (docs) | **`activateOnFocus` false = manual** | `loopFocus` true | **`Tabs.Indicator`** `<span>` with `--active-tab-left/right/top/bottom/width/height` | unmounted unless `keepMounted`; `data-starting-style`/`data-ending-style` for enter/exit | measured CSS vars for the indicator; `data-activation-direction` lets CSS slide panels the right way | shadcn's default base since July 2026 (`shadcn.md`), so new shadcn tabs are **manual by default** |
| React Aria (docs) | `keyboardActivation="automatic"` | wraps | `SelectionIndicator` rendered in each Tab; example: 3px bar, 200ms `translate` + `width` | `shouldForceMount` keeps an unselected panel mounted and **inert** | `href` tabs render `<a>`, router-aware; reduced motion turns the transition off in the example | `TabPanels` animates height 400ms |
| Headless UI (`headless-ui.md`) | automatic; `manual` prop | wraps | none | `data-selected` | also PageUp/PageDown as Home/End | API frozen; fine for Tailwind prototypes |
| **Zag** (`@zag-js/tabs`, source) | `activationMode: "automatic"` | `loopFocus: true` | `getIndicatorProps`; rect measured with a **ResizeObserver on every trigger and the list**; `animateIndicator` false until the value changes from one tab to another | `composite: true` | no slide-in on first render; re-measures on font load / resize | selection runs in a `raf` after focus; `deselectable` option |
| Web Awesome `<wa-tab-group>` (docs) | `activation="auto"` | — | `--indicator-color`, `--track-color`, `--track-width` | `wa-tab-show` / `wa-tab-hide` events | **scroll buttons when tabs overflow** (`without-scroll-controls` to drop them); closable tab's close button is `tabindex="-1"` | shadow DOM: styling via `::part` |
| Material Web `<md-tabs>` (docs) | **`auto-activate` false = manual** | — | built in; primary 3px vs secondary 2px | you wire `role="tabpanel"` yourself | primary = main destinations under the app bar; secondary = within a content area; don't mix in one bar | `change` event cancellable with `preventDefault()` on the keydown/click |
| Motion (`motion.md`) | n/a (animation only) | — | `layoutId` shared element: the indicator morphs from tab to tab (FLIP on transforms) | `AnimatePresence` | the smoothest unequal-width indicator in React | CSS-only equivalent is a View Transition on a named indicator (`motion.md` recipe 5) |
| Carbon | UNVERIFIED (tabs and its separate content switcher not fetched; `carbon.md` has no tabs section) | | | | | Carbon splits "content switcher" (segmented) from tabs, which matches the decision table: UNVERIFIED |

**Where they disagree, and our side.**
1. **Default activation.** Radix, React Aria, Headless UI, Zag and Web Awesome default to automatic. Base UI and Material Web default to manual. APG's rule is the tiebreaker: automatic when panels are preloaded, manual when they cost latency. Practical consequence: **on shadcn (Base UI) pass `activateOnFocus` on `Tabs.List`** for ordinary preloaded panels, or keyboard users get manual tabs they did not ask for.
2. **Indicator mechanics.** Base UI and Zag measure the active tab and expose a rect (Zag re-measures with ResizeObserver); React Aria animates `translate` + `width`. Width animation is layout work every frame. Our default: **equal-width tabs + `translateX(calc(var(--i) * 100%))`** on a `::after` of the tablist: zero measurement, compositor-only, survives font swaps and rotation for free. Unequal widths (scrollable lists): measure `offsetLeft`/`offsetWidth` with a ResizeObserver (Zag's approach) and drive `transform: translateX()` plus `scaleX()` on a fixed-width bar with no border-radius, or give the bar a `view-transition-name` and let a View Transition morph it (iOS 18+ only).
3. **Indicator as a child.** Base UI renders `Tabs.Indicator` as a `<span>` inside the list. A `tablist` should own tabs; the recipe uses a pseudo-element so the accessibility tree holds nothing but tabs (whether Base UI hides its span from AT: UNVERIFIED).
4. **Unselected panels.** Unmount (Base UI default), keep mounted and inert (React Aria `shouldForceMount`), or `hidden` (recipe). For a vanilla app keep them in the DOM with `hidden`: state survives, the View Transition has both snapshots, and `hidden` removes them from the a11y tree and tab order on every engine.

## Phone specifics

- **48px.** Every tab `min-height: 48px`, `min-width: 48px`. With 3 equal tabs at 390px that is ~119×48. More than 5 tabs on a phone: make the list horizontally scrollable (`overflow-x: auto; scrollbar-width: none`, as React Aria's example does) and call `tab.scrollIntoView({ block: 'nearest', inline: 'nearest' })` on focus so the selected tab is never off-screen (`block: 'nearest'` stops the page from jumping).
- **Tap, not pointerdown.** Select on `click`. `touch-action: manipulation` removes double-tap-zoom delay; `-webkit-tap-highlight-color: transparent` removes the grey flash on iOS.
- **Swipe between panels** is a carousel feature, not a tabs one. If you add it, keep it off the left 20px edge (iOS back swipe in a navigation context) and keep arrows/taps as the accessible path. Default: no swipe.
- **Bottom tab bars** (that is navigation, see above) need `padding-bottom: env(safe-area-inset-bottom)`; Android WebView < 140 reads the inset as 0px (CONTRACT), so add a minimum (`max(8px, env(safe-area-inset-bottom))`).
- **VoiceOver / TalkBack.** Swipe walks the tabs ("selected" announced on the current one: exact phrasing UNVERIFIED on device), double-tap activates via `click`. Only the visible panel is in the swipe order because the others carry `hidden`.
- **Android hardware back.** Tabs do not push history. If a product owner wants back to step through tabs, they are destinations: re-pick the pattern.
- **iOS 15.0 floor.** Everything the recipe needs ships as-is (roles, `hidden`, `transform` transitions, `prefers-reduced-motion`). View Transitions are iOS 18 (`platform-motion.md`): no API means a plain swap. `:focus-visible` is iOS 15.4 (`platform-css.md`): the ring is on `:focus` and removed by `:focus:not(:focus-visible)` only where understood. `color-mix()` is iOS 16.2: the hover tint has an `@supports not` fallback.

## Failure modes

| Bug everyone ships | Symptom | Fix |
|---|---|---|
| Every tab is a tab stop | Tab walks all tabs before reaching content | roving tabindex: selected tab `0`, the rest `-1` |
| Hidden panels not actually hidden | screen readers read all three panels; Tab lands in invisible inputs | `hidden` attribute (or unmount); never opacity-only |
| No `tabindex="0"` on a text-only panel | Tab skips straight past the content | APG: panel gets `tabindex="0"` when its first content is not focusable |
| WebKit click does not focus | after a tap, arrows act on the old tab; `:focus` ring on the wrong tab | `tab.focus()` inside the click handler |
| Automatic activation over expensive panels | each ArrowRight fires a fetch; keyboard users wait | manual activation (APG), or render all panels up front |
| Up/Down hijacked on a horizontal list | page cannot scroll with arrow keys while a tab has focus | handle only Left/Right (Up/Down only with `aria-orientation="vertical"`) |
| Indicator measured once | wrong width after the web font loads, on rotation, on locale change | equal-width tabs (no measuring), or a ResizeObserver on every tab (Zag) |
| Indicator slides in from tab 0 on load | a visible sweep on first paint when the initial tab is not the first | render the start position with transitions off, re-enable two frames later (recipe `is-init`; Zag's `animateIndicator` false until the value changes) |
| Animating `left`/`width` | jank on mid-tier Android during the slide | `transform` only (`motion.md`: layout animations should animate transforms) |
| View Transition promise noise | "Uncaught (in promise) … skipped" when arrowing fast | consume `ready`, `updateCallbackDone` **and** `finished` (`platform-motion.md` recipe 2) |
| Whole-page View Transition | the page freezes into a screenshot, tab colors cross-fade | name only the panel container; set `::view-transition-old/new(root)` animation to `none` |
| Panel update outside the VT callback | the "new" snapshot is wrong, flicker | the callback reads the selection and sets `hidden`; nothing else touches the panels |
| Selected state by color only | invisible in forced colors; fails for colorblind users when the accent is close to the muted text | an indicator bar plus `forced-colors` rules (`Highlight`) |
| Manual mode leaves the tab stop on a non-selected tab | Shift+Tab back in lands on a tab whose panel is not showing | on `focusout` from the list, put `tabindex="0"` back on the selected tab |
| Tabs used as app navigation | "tab 2 of 3" announced for a destination; back button and deep links wrong | `<nav>` + `aria-current="page"` |

## The recipe

`recipes/tabs.html` (source of truth) holds two tablists sharing one `initTabs(root, { manual })`:

1. **Automatic** (`aria-label="Worlds"`): arrows/Home/End move focus **and** select; the indicator slides by `transform`; the root's `data-world` re-tints `--w-accent` (`#9D7FFF` / `#6FE2FF` / `#E8B84B`), which the indicator, the selected label and the focus ring all read; Tab goes to the active panel (`tabindex="0"`).
2. **Manual** (`aria-label="Profile sections"`): arrows move focus and the tab stop only; Enter/Space selects; `focusout` returns the tab stop to the selected tab.

**Feature ladder.**

| Condition | Path |
|---|---|
| `typeof document.startViewTransition === 'function'` and motion allowed (Chrome 111, iOS 18) | tab state updates synchronously; the panel `hidden` swap runs inside `startViewTransition`, scoped to `view-transition-name: tabpanels`; root snapshot animation `none` |
| API absent (iOS 15–17, the `--floor` run) or `prefers-reduced-motion: reduce` | the same `syncPanels()` runs synchronously |
| `prefers-reduced-motion: reduce` | indicator and label transitions `none`: the indicator jumps |
| `forced-colors: active` | indicator `Highlight`, `forced-color-adjust: none`; selected label `Highlight` |

**Test plan** (embedded `#recipe-test`, 22 steps): initial roving tabindex (selected `0`, two at `-1`), ArrowRight selects the next tab, focuses it, shows its panel and leaves exactly one panel visible, two more ArrowRights wrap to the first tab, End selects the last tab and re-tints `data-world="brother"`, Home returns, Tab from the tab focuses the active panel; on the manual list ArrowRight moves focus without selecting (`aria-selected="false"` on the focused tab), Enter selects, shows the new panel and hides the old one.

**Key code.**

```css
[role="tablist"] { position: relative; display: grid; grid-template-columns: repeat(var(--n), minmax(0, 1fr)); }
[role="tablist"]::after {                       /* the indicator: one pseudo-element, no measuring */
  content: ""; position: absolute; left: 0; bottom: -1px; height: 3px; border-radius: 3px 3px 0 0;
  width: calc(100% / var(--n)); background: var(--w-accent);
  transform: translateX(calc(var(--i) * 100%));
  transition: transform 240ms cubic-bezier(0.2, 0, 0, 1), background-color 240ms cubic-bezier(0.2, 0, 0, 1);
}
.tabs[data-world="higher"]  { --w-accent: #6FE2FF; }
.tabs[data-world="brother"] { --w-accent: #E8B84B; }
[role="tab"] { min-height: 48px; min-width: 48px; touch-action: manipulation; }
[role="tab"]:focus { outline: 2px solid var(--w-accent); outline-offset: -4px; }   /* iOS 15.0 has no :focus-visible */
[role="tab"]:focus:not(:focus-visible) { outline: none; }
.panels { view-transition-name: tabpanels; }
::view-transition-old(root), ::view-transition-new(root) { animation: none; }
@media (prefers-reduced-motion: reduce) { [role="tablist"]::after { transition: none; } }
```

```js
function swap(update) {                          // platform-motion.md recipe 2
  if (typeof document.startViewTransition !== 'function' || reduce.matches) { update(); return; }
  let vt; try { vt = document.startViewTransition(update); } catch (e) { update(); return; }
  quiet(vt.ready); quiet(vt.updateCallbackDone); quiet(vt.finished);
}
function select(tab) {
  rove(tab);                                      // tabIndex 0 on tab, -1 on the rest
  if (tab === current()) return;
  tabs.forEach(t => t.setAttribute('aria-selected', t === tab ? 'true' : 'false'));
  root.style.setProperty('--i', tabs.indexOf(tab));
  if (tab.dataset.world) root.dataset.world = tab.dataset.world;
  swap(syncPanels);                               // reads aria-selected at call time: safe if a VT is skipped
}
list.addEventListener('click', e => { const t = e.target.closest('[role="tab"]'); if (t) { t.focus(); select(t); } });
list.addEventListener('keydown', e => {
  const i = tabs.indexOf(document.activeElement); if (i < 0) return;
  let j;
  switch (e.key) {
    case 'ArrowRight': j = (i + 1) % tabs.length; break;
    case 'ArrowLeft':  j = (i - 1 + tabs.length) % tabs.length; break;
    case 'Home': j = 0; break;
    case 'End':  j = tabs.length - 1; break;
    case 'Enter': case ' ': if (manual) { e.preventDefault(); select(tabs[i]); } return;
    default: return;
  }
  e.preventDefault();
  if (manual) { rove(tabs[j]); tabs[j].focus(); } else { tabs[j].focus(); select(tabs[j]); }
});
list.addEventListener('focusout', e => {         // manual: tab stop goes back to the selected tab
  if (manual && !list.contains(e.relatedTarget)) rove(current());
});
```

Why the panel swap is the only thing inside the transition: tab attributes, `--i` and `data-world` change synchronously so the indicator's own CSS transition runs (and keyboard state is correct immediately); only the panel group is snapshotted.

## Per surface

- **Alt. Ego (vanilla, Capacitor, iOS 15.0 floor).** In-view tabs: the recipe as-is, ~110 lines with no dependency. If PRISM vendors Zag for dialog (the spike bundled dialog + tabs, `ark-zag.md` verdict ADOPT for tabs), use `@zag-js/tabs` for the behavior (automatic, `loopFocus: true` defaults match the recipe) and keep the recipe's CSS: style off Zag's attributes, and either use `getIndicatorProps` (it measures with a ResizeObserver) or keep the equal-width `::after` indicator and ignore Zag's rect. One rule either way: one tabs engine per app. World switcher: **navigation, not tabs** (section 1). Vendor into `www/vendor/` with an Ultron audit, never a CDN (SKILL.md).
- **Next.js production (shadcn, Base UI default).** `Tabs.Root` / `Tabs.List` / `Tabs.Tab` / `Tabs.Indicator` / `Tabs.Panel`. Props that matter: **`activateOnFocus` on `Tabs.List`** (default `false` = manual; turn it on for preloaded panels), `loopFocus` (default `true`), `keepMounted` on panels whose state must survive, `orientation`. Indicator: style `Tabs.Indicator` with `transform: translateX(var(--active-tab-left))` and `width: var(--active-tab-width)`, and transition `transform` (accept the width step, or use equal-width tabs so it never changes). On the Radix base (`-b radix`): `activationMode` defaults to automatic. Route-level tabs (each tab is a URL) are navigation: use `<Link>` with `aria-current`, or React Aria `Tab href` if you are on the aria base.
- **Prototypes (React + Motion).** Any of the above plus a Motion `layoutId="tab-indicator"` element rendered inside the selected tab; wrap in `MotionConfig reducedMotion="user"` (`motion.md`). Explicit spring values.
- **One-file tools / cockpits.** The recipe. Dense tools often have heavy panels (tables, logs): use the **manual** list there, or render all panels once and stay automatic. Keyboard-first users will notice the difference within a minute.

## Sources

- https://www.w3.org/WAI/ARIA/apg/patterns/tabs/
- https://base-ui.com/react/components/tabs
- https://raw.githubusercontent.com/chakra-ui/zag/main/packages/machines/tabs/src/tabs.machine.ts
- https://material-web.dev/components/tabs/
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/_md-comp-primary-tab.scss
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/v0_192/_md-comp-primary-navigation-tab.scss
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/v0_192/_md-comp-secondary-navigation-tab.scss
- https://react-aria.adobe.com/Tabs
- https://webawesome.com/docs/components/tab-group
- Attempted, no content: https://zagjs.com/components/vanilla/tabs (HTTP 500), https://m3.material.io/components/tabs/specs (client-rendered, empty)
- Existing references cited by file name: `radix.md`, `base-ui.md`, `headless-ui.md`, `ark-zag.md`, `web-awesome.md`, `material-3.md`, `motion.md`, `konsta-ui.md`, `linear.md`, `shadcn.md`, `platform-motion.md`, `platform-css.md`, plus `areas/learning/altego-ui/principles.md`
