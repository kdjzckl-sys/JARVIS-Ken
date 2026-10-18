# Pattern: Accordion / Disclosure

> Verified 2026-10-18 · APG: https://www.w3.org/WAI/ARIA/apg/patterns/accordion/ (+ https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/) · recipe: recipes/accordion.html (harness status filled in by JARVIS)

A disclosure is one button that shows and hides one block of content. An accordion is a stack of disclosures whose headers are headings, optionally coordinated (single-open). The two share the same mechanism. The hard parts are not the ARIA. They are animating to `height: auto` on WebKit, keeping collapsed content out of find-in-page and the accessibility tree, and deciding between `<details>` and a button.

## Pick the right pattern

| You need | Use | Not |
|---|---|---|
| One "show more" / "show answer" block | **Disclosure** (button + content, or a lone `<details>`) | an accordion of one |
| A stack of sections a reader scans and opens, more than one may matter | **Accordion, multiple-open** | tabs (tabs hide the other headers' content *and* imply one view at a time) |
| A stack where only one section's content should ever be on screen (FAQ on a phone, settings groups) | **Accordion, single-open** | a tabs strip (5+ labels don't fit at 390px; accordion headers stack) |
| Switching between peer views of the same object, one always shown | **Tabs** (`patterns/tabs.md`) | an accordion with no collapse (APG allows it, but it is tabs in a vertical costume) |
| A list of actions that opens from a button | **Menu** (`patterns/menu.md`) | `<details>` styled as a dropdown (daisyUI/Pico do this; it is a disclosure, no `role=menu`, no arrow keys: `daisyui.md`, `pico.md`) |
| Navigation with expandable groups (site nav, docs sidebar) | **Disclosure navigation** (APG disclosure example "Navigation Menu"), buttons + lists of links | `role=menu` / `menubar` |
| A tree with nesting and selection | Tree view (out of scope here) | nested accordions |

Rule of thumb: if the content is reading material and the user may want two sections at once, multiple-open. Single-open is a mobile-space decision, not a semantic one; it costs the user the ability to compare.

## The contract

From the APG Accordion page (fetched 2026-10-18):

| Element | Requirement |
|---|---|
| Header | A heading (`h2`–`h6`, or `role=heading` + `aria-level`) whose **only** child is the button. Level fits the page outline (the APG example uses `h3`). |
| Button | `role=button` (use `<button>`). `aria-expanded="true|false"`. `aria-controls` = the panel id. |
| Panel | Optional `role=region` + `aria-labelledby` = the button id. **Avoid `region` when more than ~6 panels can be open at once** (landmark noise). Region helps when panels contain headings or a nested accordion. |
| Non-collapsible open panel | If the implementation forbids collapsing the open panel, its button gets `aria-disabled="true"`. |
| Single-open | Allowed: expanding one collapses the open one. Some implementations also require one to stay open. |

Disclosure page: button with `aria-expanded`; `aria-controls` is **optional** there. Indicator convention: right-pointing when collapsed, down-pointing when expanded.

| Key | APG accordion (current page) | This recipe |
|---|---|---|
| Enter / Space | Expands a collapsed panel; collapses an expanded one "if the implementation supports collapsing"; in single-open, collapses the other | Same (native `<button>` activation, no key code) |
| Tab / Shift+Tab | Next/previous focusable; **every** header and every focusable inside an open panel is in the page Tab sequence | Same: no roving tabindex |
| ArrowDown / ArrowUp | **Not listed on the current page** | Next/previous header, wrapping |
| Home / End | **Not listed on the current page** | First/last header |

**Finding that changes a default:** the APG accordion page and its example no longer list Down/Up/Home/End (both fetched 2026-10-18; earlier APG revisions listed them as optional, which is why Radix still documents them). Base UI's docs confirm the direction: `loopFocus` and `orientation` are "deprecated" because "the APG guidance update removed roving focus" (base-ui.com accordion page). The recipe implements the arrows and Home/End because the brief asks for them and because they are harmless *as an addition*: every header stays a Tab stop, so nothing depends on them. Do not convert headers to a roving tabindex (one tab stop for the group). That would make the arrows load-bearing and contradict current APG.

Where APG is silent and phones need more:
- **Touch:** the whole header row is the target (≥ 48px tall, full width), not the chevron.
- **Screen-reader swipe order:** VoiceOver/TalkBack swipe walks the DOM. Collapsed content must be `hidden` (not just `height: 0` + `overflow: hidden`), or the swipe walks into invisible text. The APG example page does not mention `hidden`; it is still the right mechanism.
- **Find-in-page:** collapsed content is invisible to Ctrl+F unless it is `hidden="until-found"` (see the ladder below).
- **Android back:** an accordion is not a layer; back must **not** collapse sections. Only overlays consume back.

## Numbers canon

| Number | Sources | We choose | Why |
|---|---|---|---|
| Header min height | CONTRACT.md 48px; `pico.md` `summary[role=button]{min-height:48px}` | **48px**, full width, 12px/16px padding | Phone target floor; the row is the target |
| Expand/collapse duration | Radix docs example 300ms `ease-out`; React Aria vanilla CSS `transition: height 250ms`; M3 short4 200 / medium1 250 (`material-3.md`); Carbon moderate-02 240ms (`carbon.md`) | **220ms** | Height is a layout animation over arbitrary distances: faster than 300 reads as less sluggish on tall panels; harness cap is ≤ 300ms |
| Easing | M3 standard `cubic-bezier(0.2, 0, 0, 1)` (`material-3.md`); Carbon standard-productive `cubic-bezier(0.2,0,0.38,0.9)` (`carbon.md`); Radix example `ease-out` | **M3 standard** | Same curve as the tabs recipe; fast start, long settle suits revealing content |
| Chevron | APG: right when collapsed, down when expanded; React Aria rotates it over 200ms | **180° flip** (down to up) on the same 220ms | A vertical stack reads better with down/up; APG's right/down is a convention, not a requirement |
| Reduced motion | React Aria `transition: none`; Carbon zeroes all durations (`carbon.md`) | **No animation; state flips instantly** | Height motion is vestibular-relevant on full-width panels |
| `region` ceiling | APG: avoid when > ~6 panels can be open | **region on, 4 panels** | Under the ceiling; drop it for long FAQs |
| Zag accordion size | `@zag-js/accordion` 8.4 KB raw / 3.3 KB gzip, + vanilla runtime 18.0 / 6.9 KB (`ark-zag.md`) | not adopted | The recipe is ~150 lines of JS and has no focus trap to get wrong |
| `interpolate-size` | Chrome/WebView 129, **no Safari, no Firefox** (`platform-motion.md`, BCD) | not used | No WebKit version exists |
| `<details name>` | Chrome 120, Firefox 130, Safari/iOS **17.2** (`platform-forms-input.md`) | zero-JS group only | Exclusivity silently absent on iOS 15.0–17.1 |
| `::details-content` | Chrome 131, Firefox 143, Safari **18.4** (`platform-forms-input.md`) | not used | Blocked on the floor |
| `hidden="until-found"` | Chrome/WebView 102, Firefox 148 (139 partial), Safari/iOS **26.2 partial**: "does not correctly scroll to the matching text" (BCD `html/global_attributes.json`) | enhancement | Content still opens; the partial note is about scroll position |
| `beforematch` event | Chrome 102, Firefox 139, Safari/iOS 26.2 (BCD `api/Element.json`) | detect with `'onbeforematch' in document.documentElement` | BCD files it on Element, not HTMLElement |

## How the best libraries do it

| Library | API shape | Height animation | Find-in-page | Keys | Take |
|---|---|---|---|---|---|
| **Radix** (`radix.md`, docs) | `Accordion.Root type="single|multiple"` (required), `collapsible` default `false` | Measured `--radix-accordion-content-height/width` on Content; docs example keyframes 300ms ease-out | `hiddenUntilFound` not on the docs page fetched | Space/Enter, Tab, ArrowDown/Up (vertical), ArrowRight/Left (horizontal), Home/End | The measured CSS variable is the best idea in the field (`radix.md` recipe 4). Its default `collapsible: false` is wrong for phones: a single-open accordion you can't close traps a tall panel on screen |
| **Base UI** (docs) | `Accordion.Root multiple` default `false`; `value`/`defaultValue` arrays | `--accordion-panel-height/width`; `data-starting-style`/`data-ending-style` for CSS transitions | **`hiddenUntilFound`** (default `false`) uses `hidden="until-found"`; in browsers without it panels stay hidden and find skips them; closed panels stay mounted; `keepMounted` ignored when it is set | `loopFocus`/`orientation` deprecated: roving focus removed per APG update | The most current. Take `hiddenUntilFound` as our default (we turn it on where supported), and its reading of APG |
| **React Aria** (docs) | `DisclosureGroup allowsMultipleExpanded`, `expandedKeys`/`defaultExpandedKeys` matched to each `Disclosure id`; trigger is `<Button slot="trigger">` inside `<Heading>` | `--disclosure-panel-height`; vanilla CSS `transition: height 250ms`, `none` under reduced motion | not mentioned on the fetched pages (UNVERIFIED either way) | not documented on the fetched pages (UNVERIFIED) | Panel `role` **defaults to `group`**, accepts `region`. A sensible default for long groups (APG's > 6 rule); we use region because we have 4 |
| **Headless UI** (`headless-ui.md`) | `Disclosure` (single component; no group/accordion coordination listed in the reference) | Transition via `data-*` variants (`headless-ui.md`) | UNVERIFIED | UNVERIFIED | Fine for a lone disclosure in a Tailwind prototype; no single-open accordion |
| **Ark / Zag** (`ark-zag.md`) | `@zag-js/accordion` machine, repeated parts via `api.getTriggerProps({ value })` | data-state hooks for your own CSS | UNVERIFIED (docs page returned HTTP 500) | UNVERIFIED (same) | Adoptable in Alt. Ego (vanilla, vendored), but this pattern is small enough that the recipe wins |
| **Web Awesome** (`web-awesome.md`) | Free `accordion` and `details` components @3.14.0 (web components, shadow DOM) | UNVERIFIED | UNVERIFIED | UNVERIFIED | `::part` ceiling on styling (`web-awesome.md`); not for Alt. Ego's cinematic surfaces |
| **Pico / daisyUI** (`pico.md`, `daisyui.md`) | Plain `<details>` styled as accordion; `--pico-accordion-*` | none (native flip) | native details behavior | Tab only | The zero-JS path, which is group 2 of the recipe |
| **Material 3 / Carbon** (`material-3.md`, `carbon.md`) | references are silent on the accordion component itself | motion tokens only (above) | — | — | Tokens only |

Where they disagree, and our side:
1. **Collapsible single-open.** Radix defaults to not collapsible; Base UI and React Aria let any item close. **We allow collapse.** If you ever forbid it, APG requires `aria-disabled="true"` on the open header.
2. **Roving arrows.** Radix keeps them; Base UI deprecated them after the APG change. **We keep them as an extra on top of full Tab order.**
3. **Panel role.** Radix/APG example: region. React Aria: group by default. **Region for ≤ 6 panels, group or none above.**
4. **Mounting.** Base UI unmounts closed panels unless `keepMounted`/`hiddenUntilFound`. **We keep content in the DOM** behind `hidden`: find-in-page and SEO need it, and the DOM cost is trivial.

## Native `<details>` vs button + region: the decision

**Default: button + region.** Use `<details>` only for static, non-animated, non-coordinated disclosures, or for internal tools where every engine is recent.

| Need | `<details>`/`<summary>` | `h3 > button` + region |
|---|---|---|
| Works with zero JS | yes | no (needs ~20 lines for `aria-expanded` + `hidden`) |
| Single-open on the iOS 15.0 floor | **no**: `name` is iOS 17.2; below that each opens independently unless you add the `toggle` sibling-closer JS (`platform-forms-input.md` §8) | yes |
| Animated height on the floor | **no**: `::details-content` is 18.4; the content slot flips `display`, and close can't be animated without hijacking the click | yes (WAAPI) |
| Heading semantics | `<summary>` is the button; putting a heading inside it is allowed by HTML but announces inconsistently across screen readers (UNVERIFIED per-engine; device check needed). The accordion pattern wants heading > button | exact APG structure |
| Arrow / Home / End | no | yes |
| Find-in-page | auto-opens on Chrome 97, Firefox 148, Safari 26.2 partial (`platform-forms-input.md`) | via `hidden="until-found"` + `beforematch`, same engine floors |
| Styling the marker | needs `list-style: none` and `::-webkit-details-marker` | free |
| `aria-disabled` "can't collapse" | not expressible | yes |

So `<details name>` replaces the JS **only** where the floor is iOS 17.2+ and nobody asked for motion. For Alt. Ego (iOS 15.0) it degrades to independent disclosures, which is acceptable for an FAQ and wrong for anything that relies on single-open to save space.

## Phone specifics

- **48px rows.** The full header row is the button. The chevron is `aria-hidden` decoration.
- **WKWebView focus:** WebKit does not focus a `<button>` on click (CONTRACT engine facts). The recipe calls `t.focus()` in the click handler so arrow keys work after a tap with a hardware keyboard (iPad). On iOS 15.0–15.3 there is no `:focus-visible`, so the ring is on `:focus` and removed only where `:focus-visible` parses. A tap there will show the ring; that is the accepted cost.
- **Scroll anchoring on collapse:** collapsing a tall panel above the viewport's focus point moves content under the finger. Single-open makes it worse: opening section 4 collapses section 1 above it, and section 4's header jumps up. Fix used in practice: after the collapse, if the opened header's top is above the viewport, `scrollIntoView({block: 'nearest'})` it. Not in the recipe (it would need a viewport-dependent test); UNVERIFIED on device.
- **VoiceOver/TalkBack:** both announce "collapsed/expanded" from `aria-expanded` on the button. Do not also put the state in the label text, or it is announced twice.
- **Android back:** never collapses sections.
- **Capacitor:** nothing is fixed-position, so safe-area insets don't apply beyond the page gutter (`max(16px, env(safe-area-inset-*))`).
- **Tap highlight:** `-webkit-tap-highlight-color: transparent` plus a visible pressed state (hover tint) so the tap still has feedback.

## Failure modes

| Bug | Cause | Fix |
|---|---|---|
| Swipe reader walks into collapsed text; Tab lands on links inside a closed panel | Collapsed with `height: 0; overflow: hidden` only | `hidden` on the region when collapsed (the recipe sets it at the end of the close animation) |
| Ctrl+F can't find text in a closed section | `display: none` hides it from find | `hidden="until-found"` where supported + `beforematch` handler that sets `aria-expanded` and closes siblings (single-open) |
| `max-height: 9999px` transition: delayed or truncated close, wrong speed | Animating to a guess | Measure `scrollHeight`, animate px, then release to `auto` |
| Panel stuck at a fixed px height after resize/rotation or async content | Height left inline after the open animation | Clear inline `height` in `onfinish` so the open state is `auto` |
| Snap when toggled mid-animation | New animation starts from 0 or full | Read the current rendered height (`getBoundingClientRect().height`), cancel, animate from there |
| Flash of full height on close | Animation ends, element reverts before `hidden` lands | Set the end-state inline (`height: 0px`) before animating; set `hidden` in `onfinish` |
| Padding prevents a true 0 | Padding/border on the animated element | Animate the region; put padding on an inner div |
| Double announcement "Section, expanded, expanded" | State words in the label plus `aria-expanded` | State lives only in `aria-expanded` |
| `aria-controls` points nowhere | Panel unmounted while closed | Keep the panel mounted (hidden) |
| Heading wraps more than the button, or the button wraps a div | Markup drift | Heading's only child is the button; panel is a sibling of the heading |
| Arrows scroll the page instead of moving focus | No `preventDefault` | `preventDefault()` only for handled keys, only when focus is on a header |
| Single-open accordion can't be closed | Radix default `collapsible={false}` | `collapsible`, or `aria-disabled="true"` on the open header if intentional |
| `<details name>` assumed exclusive on old iOS | Feature is 17.2 | Accept independence, or add the sibling-closer `toggle` listener (capture at document: `toggle` does not bubble) |

## The recipe

`recipes/accordion.html` is the source of truth. Two groups:

1. **Button + region accordion**, 4 sections, single-open by default, a pressed toggle (`aria-pressed`) switches to multiple-open (going back to single keeps the first open section). Collapsible. ArrowDown/ArrowUp (wrap), Home/End. Enter/Space are the native button's activation.
2. **Native `<details name="faq">` × 3**, zero JS, to show the floor behavior.

Feature-detection ladder:

| Capability | Modern path | iOS 15.0 path (and `--floor`) |
|---|---|---|
| Hide collapsed content | `hidden="until-found"` + `beforematch` (`'onbeforematch' in document.documentElement`: Chrome 102, Safari 26.2) | plain `hidden` (find-in-page skips it) |
| Height motion | WAAPI measure-and-animate (`Element.animate`, every engine at the floor) | same; `interpolate-size` never used (no WebKit) |
| Reduced motion | instant | instant |
| Focus ring | `:focus` removed where `:focus-visible` parses | `:focus` ring (iOS 15.0–15.3) |
| Exclusive `<details>` | `name` (Chrome 120 / iOS 17.2) | independent disclosures |

The floor shim removes none of the APIs this recipe needs, so `--floor` runs the same code path; nothing in it uses `CSS.supports`.

Key code (state + motion):

```js
var untilFound = 'onbeforematch' in document.documentElement;
function conceal(region) {
  if (untilFound) region.setAttribute('hidden', 'until-found'); else region.hidden = true;
}
function setOpen(t, open, animate) {
  var region = regionOf(t);
  t.setAttribute('aria-expanded', open ? 'true' : 'false');
  var from = region.hidden ? 0 : region.getBoundingClientRect().height; // mid-flight too
  stop(region);                                   // cancel a running animation (onfinish nulled)
  var motion = animate && canAnimate && !reduce.matches;
  if (open) {
    region.removeAttribute('hidden');
    if (!motion) { clearInline(region); return; }
    var to = region.scrollHeight;
    region.style.overflow = 'hidden';
    var a = region.animate([{ height: from + 'px' }, { height: to + 'px' }], { duration: 220, easing: EASE });
    anims.set(region, a);
    a.onfinish = function () { anims.delete(region); clearInline(region); };  // back to auto
  } else {
    if (!motion || from < 1) { clearInline(region); conceal(region); return; }
    region.style.overflow = 'hidden';
    region.style.height = '0px';                  // end state first: no flash
    var b = region.animate([{ height: from + 'px' }, { height: '0px' }], { duration: 220, easing: EASE });
    anims.set(region, b);
    b.onfinish = function () { anims.delete(region); clearInline(region); conceal(region); };
  }
}
function toggle(t, animate) {
  var opening = !isOpen(t);
  if (opening && !multiple()) triggers.forEach(function (o) { if (o !== t && isOpen(o)) setOpen(o, false, animate); });
  setOpen(t, opening, animate);
}
// find-in-page: the browser already removed hidden; sync state without animating
regionOf(t).addEventListener('beforematch', function () { if (!isOpen(t)) toggle(t, false); });
// keys: Enter/Space = native click; only navigation handled
root.addEventListener('keydown', function (e) {
  var i = triggers.indexOf(document.activeElement); if (i < 0) return;
  var j = { ArrowDown: (i + 1) % n, ArrowUp: (i - 1 + n) % n, Home: 0, End: n - 1 }[e.key];
  if (j === undefined) return;
  e.preventDefault(); triggers[j].focus();
});
```

(The keydown handler in the file is a `switch`; the object form above is the same logic, shortened.)

Markup per section:

```html
<div class="item">
  <h3><button type="button" class="trigger" id="acc-h1" aria-expanded="false" aria-controls="acc-r1">
    <span>What is Astra?</span><span class="chev" aria-hidden="true"></span></button></h3>
  <div class="region" role="region" id="acc-r1" aria-labelledby="acc-h1" hidden>
    <div class="region-inner">…</div>
  </div>
</div>
```

Test plan (embedded `#recipe-test`) proves: all collapsed at load (`aria-expanded="false"`, hidden region, zero unhidden regions); Enter expands 1; ArrowDown to 2 + Enter opens 2 and collapses 1; ArrowUp ×2 wraps to 4; Home → 1; End → 4; Space opens 4 (closing 2) and Space again collapses it; the mode toggle allows two open at once; the native group opens one `<details>` and a second click leaves exactly one open.

## Per surface

- **Alt. Ego (vanilla, iOS 15.0 floor):** the recipe as-is. Verdict: **ships as-is** for the button + region accordion (WAAPI and `hidden` are on the floor); `hidden="until-found"` find-in-page **ships with fallback** (plain `hidden`) until the floor is iOS 26.2; `<details name>` exclusivity **blocked until floor ≥ iOS 17.2** (ships as independent disclosures). Re-tint by setting `data-world="higher"` (cyan `#6FE2FF`) or `data-world="brother"` (gold `#E8B84B`) on a parent; text on an accent fill is `#0B0B12`. Don't adopt Zag for this one: 3.3 KB gzip + the 6.9 KB runtime buys nothing the recipe lacks.
- **Next.js prod (shadcn):** shadcn's Accordion (Radix underneath, `radix.md`). Props that matter: `type="single"` **with `collapsible`**, or `type="multiple"`; animate with the `--radix-accordion-content-height` keyframes; keep all `@radix-ui/*` on one version (`radix.md` gotcha). For find-in-page or new builds on Base UI, use `Accordion.Root hiddenUntilFound` (and `multiple` when needed); animate with `--accordion-panel-height` + `data-starting-style`/`data-ending-style`.
- **Prototypes (React + Tailwind v4 + Motion):** Base UI Accordion with `hiddenUntilFound`, or React Aria `DisclosureGroup` (`allowsMultipleExpanded`) with `h-(--disclosure-panel-height) motion-safe:transition-[height]`. Don't hand-animate `height: "auto"` with Motion when the library already measures it.
- **One-file tools / cockpits:** native `<details name>` is fine (desktop engines are all ≥ Chrome 120 / Safari 17.2); add the 4-line `toggle` sibling-closer only if Safari < 17.2 matters. Use the recipe when keyboard-first Home/End matters.
- **Marketing (Auctus site):** FAQ = native `<details>` (no JS, crawlable). If it must animate, use the recipe; keep `hidden="until-found"` so the answers stay findable.

## Sources

- https://www.w3.org/WAI/ARIA/apg/patterns/accordion/
- https://www.w3.org/WAI/ARIA/apg/patterns/accordion/examples/accordion/
- https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/html/global_attributes.json (hidden, until-found)
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/Element.json (beforematch_event)
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/HTMLElement.json (hidden, toggle_event)
- https://base-ui.com/react/components/accordion
- https://www.radix-ui.com/primitives/docs/components/accordion
- https://react-aria.adobe.com/DisclosureGroup
- https://react-aria.adobe.com/Disclosure
- Attempted, failed: https://zagjs.com/components/vanilla/accordion (HTTP 500); https://raw.githubusercontent.com/mdn/browser-compat-data/main/html/global_attributes/hidden.json (404)
- Existing references cited by file name: platform-motion.md, platform-forms-input.md, radix.md, base-ui.md, headless-ui.md, ark-zag.md, web-awesome.md, material-3.md, carbon.md, pico.md, daisyui.md
