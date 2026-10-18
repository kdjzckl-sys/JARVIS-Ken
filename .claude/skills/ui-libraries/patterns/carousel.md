# Pattern: Carousel (and its honest neighbors: horizontal scroller, paged cards)

> Verified 2026-10-18 · APG: https://www.w3.org/WAI/ARIA/apg/patterns/carousel/ · recipe: recipes/carousel.html (harness status filled in by JARVIS)

A carousel shows one slide of a set at a time and moves between them. It is the most over-used component on the web. Most carousel bugs are not keyboard bugs. They are the decision to hide content behind a rotation nobody watches. The engine question is settled: the browser's own scroller with `scroll-snap` beats a JS transform engine for a vanilla, phone-first app.

## Pick the right pattern

The question that decides it: **does the user need to see these items one at a time, in order, or does the page just have too much to show?** NN/g's verdict (Pernice, reviewed 2026-08-07): people often scroll past homepage carousels and may only see the first frame. A static hero can do better. Put anything important in the carousel somewhere else too, keep it to **5 or fewer frames**, and **do not auto-forward on mobile**.

| You are building | Pattern | Semantics | Why |
|---|---|---|---|
| A marketing homepage with 3–6 "messages" | **Not a carousel.** One static hero, then stacked sections | headings + sections | NN/g: frames after the first are mostly unseen. A carousel here is a committee compromise |
| Onboarding swipe-through (3–5 steps, one idea each) | **Carousel**, tabbed picker, no rotation | APG tabbed carousel | order matters, one thing at a time, the user drives |
| Alt. Ego world previews (Astra / Higher-Self / Brotherhood) before choosing | **Carousel** (the recipe) | APG tabbed carousel | three peers, compared one at a time, each needs the full width on a phone |
| A shelf of many cards ("rituals", "people like you") where 2+ are visible | **Horizontal scroller**: a plain list in an `overflow-x` container with `scroll-snap` | `<ul>`/`<section>` + heading. **No carousel roles, no dots, no inert** | everything is reachable by scrolling and Tab; there is no "current slide" to track |
| A card stack the user decides on (swipe to keep / skip) | **Not a carousel.** A deck with explicit Keep / Skip buttons | buttons; swipe is a shortcut to them | the gesture is a decision, not navigation |
| Long content split into pages you read in order (a story, a lesson) | **Paged cards**: same recipe, `scroll-snap-stop: always` (UNVERIFIED support, see Phone specifics), or a stepper with Next | tabbed carousel, or stepper | one page per swipe matters more than speed |
| Logos / testimonials drifting past | **Marquee** (`magic-ui.md` recipe 4) | duplicated half `aria-hidden`; pause control | it moves on its own, so WCAG 2.2.2 applies the moment it lasts > 5 s |
| 2–5 panels of one view switched by labelled buttons | **Tabs** (`patterns/tabs.md`) | tablist | if the picker has text labels and no swipe, it is just tabs |

**Visual is not semantics.** Dots under a scroller do not make it a carousel. The test is whether there is one current slide and the rest are out of view. Two or more visible means a scroller.

## The contract (APG)

From the APG Carousel pattern page (fetched 2026-10-18). APG defines three picker styles. The roles differ by style.

**Roles and properties.**

| Element | Basic (prev/next only) | Tabbed (picker = tabs): **the recipe** | Grouped (picker = buttons) |
|---|---|---|---|
| Container | `role="region"` (or `group`) + `aria-roledescription="carousel"`, named by `aria-labelledby`/`aria-label`. **The name must not contain "carousel"** | same | same |
| Each slide | `role="group"` + `aria-roledescription="slide"` + its own name; no distinct names → a position label like **"3 of 10"**. The name must not contain "slide" | **`role="tabpanel"`, no `aria-roledescription`** | `group` + `slide`, as basic |
| Picker | none | **one `tablist`** with an `aria-label` for its purpose; each tab names the slide it shows; the Tabs pattern's keyboard | buttons in a `group` with an `aria-label`; each button's name matches its slide; the current slide's button carries **`aria-disabled="true"`, not `disabled`**, so it stays in the tab sequence |
| Prev / next / rotation | native `<button>`s. Rotation's label flips between start and stop, so **no `aria-pressed`** | same | same |
| Live region (optional) | slide wrapper `aria-live="off"` while rotating, `"polite"` otherwise, `aria-atomic="false"` | same | same |

**Keyboard.**

| Key | Behavior |
|---|---|
| Tab / Shift+Tab | normal page order through the carousel's controls. No custom script |
| Enter / Space on prev, next, rotation | standard button. **Focus does not move**, so the user can press again |
| Arrows / Home / End on a tabbed picker | the Tabs pattern: arrows move between tabs (wrapping), Home/End to the ends |
| Grouped picker | one tab stop **per slide**. APG calls it the least convenient for keyboard users |
| Any focus inside an auto-rotating carousel | **rotation stops**, and resumes only when the user activates the rotation control |
| Rotation control | the **first** tab stop inside the carousel, before the rotating content |

**Our picks, with reasons.**

1. **Picker = tablist (APG tabbed).** One tab stop for the whole picker, arrows move, roving tabindex is already in `patterns/tabs.md`. Grouped buttons add 5 tab stops for 5 dots. With tabs, the screen reader announces the tab's position itself (exact VoiceOver/TalkBack phrasing UNVERIFIED on device), so slides don't need "3 of 5" labels in this variant. Use the basic or grouped variant's `group` + `slide` + "3 of 5" labels only when there is no tablist.
2. **Automatic activation.** Slides are preloaded, so focusing a dot scrolls to its slide (APG Tabs: automatic when panels show without latency).
3. **Off-screen slides: `inert`.** A tabpanel that is not selected should not be in the a11y tree or the Tab order, so the recipe makes every non-current slide `inert`. On iOS 15.0–15.4 it uses `aria-hidden="true"` plus `tabindex="-1"` on the slide's focusables instead. This is safe in a scroller because `inert` blocks interaction, not scroll position. The user can still swipe, and VoiceOver's three-finger scroll still works (UNVERIFIED on device). When the scroll settles, the new slide is un-inerted. **The horizontal scroller is the opposite case**: several items are visible at once, so nothing is inert and Tab walks every card (the browser scrolls a focused card into view by itself).
4. **Live text.** The visible "Slide 2 of 5" is `aria-hidden`. A separate `aria-live="polite" aria-atomic="true"` node speaks **once per settled move** that came from prev/next, a dot tap, or a swipe. It stays silent when an arrow key moved focus to a tab, because the tab already announced itself. That avoids a double announcement. It never speaks during rotation (APG: `aria-live="off"` while rotating).

**Where APG is silent and a phone needs more.**
- Touch has no arrows. Swipe is the primary path. Prev/next are what VoiceOver users and switch users actually use, since a one-finger swipe in VoiceOver moves the cursor rather than scrolling (behavior inside this carousel UNVERIFIED on device).
- A double-tap on a dot fires `click`. WebKit does not focus a button on click (CONTRACT engine fact), so the click handler calls `tab.focus()` to keep the roving tab stop honest.
- APG says nothing about scroll position as the source of truth. In a scroll-snap carousel the scroller is the truth. The JS listens to it (IntersectionObserver plus a settle debounce) and never fights it.
- Android hardware back: slides are not history entries. Back leaves the screen. If back *should* step through slides, they are pages: use a stepper with real routes.

## Numbers canon

| Quantity | Value found | Source | We use | Reason |
|---|---|---|---|---|
| Prev/next and dot hit target | 48px floor | CONTRACT, `tabs.md` | **48×48** buttons; the visible dot is 8px inside | 5 dots = 240px; with prev/next and 4px gaps = 344px, fits a 390px phone with 16px gutters (358px) |
| Visible dot | NN/g: a subtle size difference is not enough; dots are a poor cue on mobile | NN/g | **8px circle → 24px accent pill** | size *and* colour change; the counter text backs it up |
| Unselected dot colour | 3:1 non-text contrast (WCAG 1.4.11, not fetched this session) | — | `#8A8A9C` on `#0B0B12` (≈5.8:1, computed from WCAG relative luminance) | clears 3:1 with margin |
| Frames | "5 or fewer" | NN/g | **≤ 5** | more is a scroller or a list |
| Peek (next slide showing) | NN/g recommends "bleeding" part of the next frame; `wa-carousel` `--scroll-hint` | NN/g, Web Awesome docs | slide = scrollport − **32px**, gap **12px** → ~36px of the next slide shows at 390px | the affordance that says "swipe" without a hint animation |
| Gutters | safe areas; Android WebView < 140 reads 0px (CONTRACT) | CONTRACT, `tabs.md` | `max(16px, env(safe-area-inset-left/right))` on padding **and** `scroll-padding` | snap positions sit inside the notch gutter in landscape |
| Snap | `scroll-snap-type` Chrome 69 / Firefox 99 / Safari 11 / **iOS 11** / WebView 69 | BCD (fetched) | `x mandatory` + `scroll-snap-align: start` | ships as-is on the iOS 15.0 floor |
| Smooth programmatic scroll | `scroll-behavior` Chrome 61 / Firefox 36 / Safari 15.4 / **iOS 15.4** / WebView 61 | BCD (fetched) | `scrollTo({behavior:'smooth'})`, `'auto'` under reduced motion | iOS 15.0–15.3 ignores smooth and jumps: acceptable. That the JS `behavior` option tracks the CSS property's version is UNVERIFIED |
| Scroll chaining | `overscroll-behavior` Safari/**iOS 16 partial**; Chrome 63–143 partial, 144 full | BCD (fetched) | `overscroll-behavior-x: contain` | free where supported; on iOS 15 the edge rubber-bands, which is harmless |
| Settle detection | `scrollend` **iOS 26.2**; fallback "debounce `scroll` ~100 ms" | `platform-motion.md` §11 | IntersectionObserver (≥ 60% visible) + **150 ms** scroll-quiet debounce | no `scrollend` dependency; 150 ms covers momentum tails better than 100 (my call, not measured) |
| "On screen" threshold | Embla `inViewThreshold` default 0 | Embla docs | **0.6** | with a 32px peek, two slides can never both be ≥ 60% visible, so there is exactly one answer |
| Pending-scroll timeout | — | — | **1200 ms** | programmatic smooth scrolls finish well inside it (UNVERIFIED exact engine durations); after it, the scroller's position wins |
| Dot transition | M3 standard `cubic-bezier(0.2, 0, 0, 1)` | `material-3.md` (via `tabs.md`) | **200ms** width + colour, `none` under reduced motion | ≤ 300ms per CONTRACT |
| Auto-rotate interval | `wa-carousel` `autoplay-interval` default **3000 ms**; NN/g ~**3 words/second** reading speed | Web Awesome docs, NN/g | off; if on, `max(5000, words / 3 × 1000 + 2000)` ms | 3 s is too fast for any slide with a sentence on it |
| WCAG 2.2.2 | moving content that starts automatically, lasts > 5 s and runs beside other content needs pause/stop/hide; **auto-updating has no 5-second exception** | WCAG Understanding 2.2.2 | visible stop button whenever rotation exists | see Auto-rotation |
| Embla `duration` | default **25**, "not in milliseconds"; it is an attraction physics simulation, 20–60 recommended | Embla docs | n/a | evidence that Embla is a JS motion engine, not native scroll |

## How the best libraries do it

| Library | Engine | Defaults | Gets right | Notes |
|---|---|---|---|---|
| **Web Awesome `<wa-carousel>`** (docs) | **native scroll snap** ("helps natural scrolling on touch devices") | `loop` false, `navigation` false, `pagination` false, `autoplay` false, `autoplay-interval` 3000, `slides-per-page` 1, `slides-per-move` 1, `mouse-dragging` false | autoplay off by default; pauses while the user interacts; `--scroll-hint` peek; `goToSlide(index, behavior)`; `wa-slide-change` event | `web-awesome.md`: its carousel CSS **is** guarded for reduced motion. ARIA roles not documented on the page (UNVERIFIED). Shadow DOM: style through `::part(pagination-item-active)` etc. |
| **Embla** 8.6.0 (npm: MIT, zero dependencies, 490 KB unpacked across all builds) | JS motion: "attraction physics" `duration`; loop applies `translateX` to slides | `align: 'center'`, `containScroll: 'trimSnaps'`, `slidesToScroll: 1`, `dragThreshold: 10`, `loop: false`, `skipSnaps: false`, `duration: 25` | the best drag feel and loop in the field; framework-agnostic (vanilla, React, Vue, Svelte, Solid); `focus` option scrolls a focused slide into view; plugin set (Accessibility, Autoplay, Auto Scroll, Auto Height, Class Names, Fade, Wheel Gestures) | reduced motion is **your job**: the docs suggest a `breakpoints` entry `'(prefers-reduced-motion: reduce)': { duration: 0 }`. The docs site lists option names (`startSnap`, `draggable`, `resize`, `focus`, `slideChanges`) that differ from the 8.x names (`startIndex`, `watchDrag`, ...). The site likely documents a newer major than npm `latest` (UNVERIFIED). Pin the version and read the docs for that version |
| **Mantine Carousel** (`mantine.md`) | **Embla**: `@mantine/carousel` peers `embla-carousel(-react) >= 8` | — | React wrapper with Mantine styling | inherits Embla's verdict |
| **Zag `@zag-js/carousel`** (`ark-zag.md`) | UNVERIFIED (machine not read) | — | a framework-free state machine; Zag also has `marquee` | if PRISM vendors Zag for dialog/tabs, read this machine before writing your own; not audited this session |
| **Magic UI Marquee** (`magic-ui.md` recipe 4) | CSS keyframes `translateX`, duplicated half | — | pauses on hover/focus; reduced motion turns it into a snap scroller | **pause-on-hover alone is not a WCAG 2.2.2 mechanism** (Understanding 2.2.2: stopping only while focused "would not be considered a mechanism"). Add a visible pause button for anything lasting > 5 s |
| **Aceternity** Infinite Moving Cards (`aceternity.md`) | CSS marquee | — | testimonial strip | same 2.2.2 rule |
| **Motion+ Carousel** (`motion.md`) | JS | — | — | **paid**. Don't copy it, rebuild the idea |
| Material 3 carousel types | not covered in `material-3.md` | — | — | M3 carousel layouts (multi-browse, hero, full-screen) UNVERIFIED this session |
| shadcn `Carousel` | Embla (UNVERIFIED: not in `shadcn.md`) | — | — | check the registry item before assuming |

**Where they disagree, and our side.**
1. **Engine: native scroll vs JS transform.** Web Awesome uses native snap. Embla and Mantine run a JS physics simulation. Native wins for Alt. Ego. Momentum, rubber-band, trackpad, keyboard scrolling of a focused scroller, RTL, `scroll-padding` for safe areas and assistive-tech scrolling all come from the engine for free and with nothing to download. The JS shrinks to "scroll to slide i" and "which slide is on screen". JS engines win on **looping** (native snap can't wrap without cloning slides), **free drag with mouse** on desktop, and exact easing control. Alt. Ego is touch-first with ≤ 5 slides and no loop, so none of that pays.
2. **Loop.** Embla and wa both default `loop` off. Keep it off. A looped carousel has no end, so "5 of 5" stops meaning anything, and NN/g wants users to know where they are. The tablist arrow keys still wrap (APG Tabs), which is focus wrapping, not content looping.
3. **Autoplay.** Everyone ships it off by default. NN/g says never on mobile. We don't put it in the recipe at all, and the opt-in code is below.

## Auto-rotation (opt-in, not in the recipe)

The rules, from WCAG 2.2.2, APG and NN/g:

- **Off by default. Never on a phone** (NN/g). **Never under `prefers-reduced-motion: reduce`**: don't start it.
- If on: a **visible stop/start button** as the **first** tab stop in the carousel (APG). Its label flips "Stop slide rotation" / "Start slide rotation", with no `aria-pressed` (APG). Pausing on hover or focus is **in addition to** the button, never instead of it: Understanding 2.2.2 says a pause that only lasts while focus is on the element "would not be considered a mechanism for the user to pause".
- **Focus anywhere inside stops rotation for good**, until the user presses start (APG). **Hover pauses**, and leaving resumes, unless the user stopped it.
- The live region is `off` while rotating and `polite` when stopped (APG).
- Interval from reading time: ~3 words/second (NN/g), never under 5 s.

```html
<!-- first tab stop inside the carousel -->
<button type="button" class="nav rot" data-rot aria-label="Stop slide rotation">❚❚</button>
```
```js
function autoRotate(root, goToNext, liveNode, intervalMs) {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;   // never start
  var btn = root.querySelector('[data-rot]'), timer = 0, stopped = false, hovering = false;
  function run() {
    clearInterval(timer);
    if (stopped || hovering) return;
    liveNode.setAttribute('aria-live', 'off');                            // APG: silent while rotating
    timer = setInterval(goToNext, intervalMs);                            // goToNext wraps at the end
  }
  function stop(byUser) {
    clearInterval(timer);
    liveNode.setAttribute('aria-live', 'polite');
    if (byUser) { stopped = true; btn.setAttribute('aria-label', 'Start slide rotation'); btn.textContent = '▶'; }
  }
  btn.addEventListener('click', function () {
    if (stopped) { stopped = false; btn.setAttribute('aria-label', 'Stop slide rotation'); btn.textContent = '❚❚'; run(); }
    else stop(true);
  });
  root.addEventListener('focusin', function (e) { if (e.target !== btn) stop(true); });  // permanent
  root.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') { hovering = true; stop(false); } });
  root.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') { hovering = false; run(); } });
  document.addEventListener('visibilitychange', function () { document.hidden ? stop(false) : run(); });
  run();
}
```
The recipe's `goTo` takes `how`. Rotation should call it with a mode that does not announce. The button's own focus does not stop rotation, so the user can reach it and press it.

## Phone specifics

- **Touch is free.** A scroll-snap track gets iOS momentum and rubber-banding, Android fling and trackpad two-finger scroll with no JS. Do not add `touch-action: pan-x` or `pan-x pan-y` to the track: it blocks pinch-zoom on the slides.
- **Safe areas.** The track runs full bleed. `padding` and `scroll-padding` both use `max(16px, env(safe-area-inset-*))`, so a snapped slide never sits under the notch in landscape. The 16px minimum covers Android WebView < 140, where the inset reads 0px.
- **Back-swipe and page chaining.** `overscroll-behavior-x: contain` (iOS 16+, partial) stops the edge overscroll from chaining to the page. Keep tap targets off the left ~20px edge in a navigation context (`tabs.md`). The track's 16px padding plus the slide's 20px padding does that.
- **One page per swipe.** `scroll-snap-type: mandatory` lets a hard fling skip several slides. For paged cards where every page must be seen, add `scroll-snap-stop: always` to the slides. Its support on iOS 15 and its effect on programmatic `scrollTo` jumps (End → slide 5 must not stop at slide 2) are UNVERIFIED. Test on a device before shipping it. The recipe leaves it out.
- **VoiceOver / TalkBack.** A one-finger swipe moves the VoiceOver cursor and does not scroll, so prev/next and the tablist are the real path. Inert slides keep the swipe order to the visible slide plus the controls. TalkBack's horizontal scroll gestures and the inert attribute: UNVERIFIED on device.
- **Keyboard on a phone.** Rare, but an iPad with a keyboard uses the same tablist contract.
- **iOS 15.0 floor.** Ships with fallback. Ships as-is: `scroll-snap` (iOS 11), IntersectionObserver (iOS 12.2: UNVERIFIED, BCD not fetched this session), `env()`, roles. Fallbacks: smooth scroll is iOS 15.4 (it jumps before that), `inert` is iOS 15.5 (`aria-hidden` + `tabindex=-1` before that), `:focus-visible` is iOS 15.4 (the `:focus` / `:not(:focus-visible)` pair), `overscroll-behavior` is iOS 16 (ignored before). The `scrollend` event (iOS 26.2) is not used.
- **Scroll-driven slide effects** (parallax, scale by position with `animation-timeline: view()`) are iOS 26 (`platform-motion.md`). They're decoration only, gated by a JS-set class, never needed for state.

## Failure modes

| Bug everyone ships | Symptom | Fix |
|---|---|---|
| Auto-rotation with no stop button | WCAG 2.2.2 fail; slides move while someone reads; screen reader chatter | off by default; if on, visible stop button first, focus stops it, live region `off` while rotating |
| Pause on hover only | keyboard and touch users can't pause; not a 2.2.2 mechanism | a real button (Understanding 2.2.2) |
| JS transform engine re-implements scrolling | no momentum on iOS, broken trackpad, drag fights vertical page scroll, jank on mid-tier Android | native `scroll-snap`; JS only reads position and requests scrolls |
| Counter updates on every `scroll` event | the live region chatters "2 of 5, 3 of 5, 4 of 5" during a jump | commit on settle (150 ms quiet); lock to the programmatic target while a scroll is pending; ignore slides passed through |
| Depending on `scrollend` | counter never updates on iOS < 26.2 | IntersectionObserver + scroll debounce (`platform-motion.md`) |
| Prev/next removed or `disabled` at the ends | focus falls to `<body>` when the button disappears; screen-reader users lose the control | `aria-disabled="true"`, click handler returns early, button stays focusable |
| Off-screen slides fully in the a11y tree | VoiceOver reads all five slides as one long page; Tab lands in invisible buttons | `inert` on non-current slides (tabbed carousel); fallback `aria-hidden` + `tabindex=-1` |
| Inert slide holding focus | user tabs to a slide's button, swipes, focus drops to `<body>` | when the slide that holds focus goes inert, move focus to the new slide's first control (recipe `commit`) |
| Tiny dots as the only control | 8px targets; NN/g: dots are missed on mobile | 48px buttons around 8px dots, prev/next, a text counter |
| Selected dot by colour or a size nuance only | invisible in forced colours; missed by everyone | pill width + accent + `forced-colors` Highlight + counter |
| Double announcement | focused tab announces itself and the live region repeats it | live region stays silent for tab-key moves |
| `scroll-behavior: smooth` in CSS + `behavior: 'auto'` in JS | reduced motion still animates (`auto` inherits the CSS value) | don't set CSS `scroll-behavior` on the track; choose `smooth`/`auto` in JS |
| `touch-action: pan-x pan-y` on the track | pinch-zoom dead on the slides | leave `touch-action` alone on the track |
| `scrollIntoView()` for prev/next | the whole page jumps vertically to the carousel | `track.scrollTo({ left })` with the offset computed from `offsetLeft` |
| Loop by cloning slides | duplicate content in the a11y tree; "1 of 5" lies | no loop; if you must, Embla (its docs: for loop it applies `translateX` to the slides that need to move, rather than cloning) |
| Carousel on the homepage | frames 2–5 unseen (NN/g) | static hero + sections |

## The recipe

`recipes/carousel.html` (the source of truth) is a 5-slide world-preview carousel in Brotherhood gold (`--w-accent: #E8B84B`, `#0B0B12` text on the accent CTA). Each slide's kicker and glow use its own world hex (`#9D7FFF`, `#6FE2FF`, `#E8B84B`). Re-tint the whole carousel by changing `--w-accent` on the root.

**Feature ladder.**

| Condition | Path |
|---|---|
| Always | `scroll-snap-type: x mandatory` scroller; prev/next + tablist call `goTo(i)` |
| `scroll-behavior` engine (iOS 15.4+, Chrome 61) and motion allowed | `track.scrollTo({ left, behavior: 'smooth' })` |
| `prefers-reduced-motion: reduce` | `behavior: 'auto'` (instant), dot transitions `none` |
| iOS 15.0–15.3 | `smooth` ignored by the engine → instant jump; same code |
| `'inert' in HTMLElement.prototype` (iOS 15.5+) | non-current slides `inert` |
| absent (iOS 15.0–15.4, `--floor`) | `aria-hidden="true"` + `tabindex="-1"` on their focusables (restored on show) |
| IntersectionObserver present | ≥ 60% visible slide = `seen`; commit 150 ms after the scroll goes quiet |
| absent | the same debounce computes the nearest slide from `scrollLeft` |
| `forced-colors: active` | dots `CanvasText`, selected `Highlight`, focus outline `Highlight` |

**State model.** `current` is the committed slide (tabs, buttons, counter, inert). `seen` is what the observer says is on screen. `pending` is the target of a programmatic scroll. Prev/next/tab **commit at once** (optimistic, so controls reflect intent) and set `pending`. Observer reports are ignored until the target slide arrives, so a jump from 1 to 5 doesn't flash 2, 3, 4. A user touch or wheel on the track clears `pending`, and the scroller wins again. A 1200 ms timeout clears a scroll that never arrives.

**Test plan** (embedded `#recipe-test`, 45 steps): the initial "Slide 1 of 5", prev `aria-disabled="true"`, dot 1 selected, 4 slides inert/aria-hidden; Enter on the disabled prev is a no-op that keeps focus; clicking next shows "Slide 2 of 5", selects dot 2 (`aria-selected`, `tabindex="0"`), enables prev, shows slide 2, and after the settle the live region says "Slide 2 of 5"; ArrowRight on dot 2 focuses and selects dot 3 ("3 of 5"); End focuses dot 5, "5 of 5", next `aria-disabled="true"`; Enter on the disabled next is a no-op; Home returns to "1 of 5" with prev disabled; ArrowLeft wraps to dot 5, and 1.2 s later the state is still "5 of 5" with dot 5 selected and exactly 4 slides hidden. That last check proves the observer didn't revert the jump.

**Key code.**

```css
.track {
  position: relative; display: grid; grid-auto-flow: column;
  grid-auto-columns: calc(100% - var(--peek)); gap: var(--gap);        /* --peek 32px: next slide shows */
  overflow-x: auto; overflow-y: hidden;
  scroll-snap-type: x mandatory;
  scroll-padding: 0 var(--g-r) 0 var(--g-l);                          /* --g-l: max(16px, env(safe-area-inset-left)) */
  padding: 4px var(--g-r) 12px var(--g-l);
  overscroll-behavior-x: contain; scrollbar-width: none;
}
.track::-webkit-scrollbar { display: none; }
.slide { scroll-snap-align: start; }
[role="tab"] { width: 48px; height: 48px; }                            /* the hit target */
[role="tab"] .dot { width: 8px; height: 8px; border-radius: 999px; background: var(--dot); }
[role="tab"][aria-selected="true"] .dot { width: 24px; background: var(--w-accent); }
.nav[aria-disabled="true"] { opacity: .38; cursor: default; }
```

```js
function goTo(i, how) {                       // how: 'button' | 'tab-click' | 'tab-key'
  i = Math.max(0, Math.min(n - 1, i));
  var x = Math.min(slides[i].offsetLeft - slides[0].offsetLeft, track.scrollWidth - track.clientWidth);
  commit(i);                                  // tabs, aria-disabled, counter, inert: at once
  announceOnSettle = how !== 'tab-key';       // a focused tab already announced itself
  if (Math.abs(track.scrollLeft - x) < 2) { pending = null; settle(); return; }
  pending = i;
  clearTimeout(pendingTimer);
  pendingTimer = setTimeout(function () { pending = null; scheduleSettle(); }, 1200);
  track.scrollTo({ left: x, behavior: reduce.matches ? 'auto' : 'smooth' });
}
var io = new IntersectionObserver(function (entries) {
  entries.forEach(function (en) { ratios[slides.indexOf(en.target)] = en.intersectionRatio; });
  var best = 0; for (var k = 1; k < n; k++) if (ratios[k] > ratios[best]) best = k;
  if (ratios[best] < 0.6) return;             // between slides
  seen = best;
  if (pending !== null) { if (best === pending) arrive(); return; }   // ignore slides we pass
  scheduleSettle();                           // a swipe: commit 150 ms after it goes quiet
}, { root: track, threshold: [0, 0.25, 0.5, 0.6, 0.75, 1] });
track.addEventListener('scroll', function () { if (pending === null) scheduleSettle(); }, { passive: true });
['pointerdown', 'touchstart', 'wheel'].forEach(function (t) {
  track.addEventListener(t, function () { pending = null; }, { passive: true });   // the user took over
});
function settle() {
  if (pending !== null) return;
  var i = seen, changed = i !== current;
  if (changed) commit(i);
  if (changed || announceOnSettle) announce();  // live: "Slide 2 of 5: Build yourself"
  announceOnSettle = false;
}
```

`commit(i)` sets `aria-selected` plus the roving `tabIndex` on the tabs, `inert` (or the fallback) on every other slide, and `aria-disabled` on prev at 0 and next at n−1. It also writes the counter, and hands focus to the new slide if the old one held it. The tablist keydown is `patterns/tabs.md`'s: ArrowLeft/Right wrap, Home/End, Enter/Space, `preventDefault`, then `tabs[j].focus(); goTo(j, 'tab-key')`.

## Per surface

- **Alt. Ego (vanilla, Capacitor, iOS 15.0 floor).** The recipe, as-is: ~330 lines of CSS + JS (about 200 of them JS), zero dependencies, momentum from the engine. **Embla verdict: don't adopt for Alt. Ego now.** It is MIT, dependency-free and the best drag/loop engine around, but everything it adds over native snap (loop, mouse drag, physics easing) is something a ≤ 5-slide, touch-first, no-loop carousel doesn't need. Its JS-driven motion also cuts against the CSS-only motion rule (CONTRACT: JS motion needs a reason). Adopt it only if a surface needs a **looping** or **desktop drag** carousel: pin the exact version, vendor `esm/embla-carousel.esm.js` into `www/vendor/` (never a CDN), add the reduced-motion `breakpoints` entry, write the ARIA yourself (or vendor its Accessibility plugin after reading it), and send it to **ultron** for audit like any other dependency. Onboarding, world previews and any paged story use the recipe. A shelf of cards is a plain scroll-snap list with no carousel roles.
- **Next.js production (shadcn).** shadcn's Carousel item is reportedly Embla-based (UNVERIFIED: check the registry JSON before adopting). If you use it: keep `loop` off, add the `(prefers-reduced-motion: reduce)` → `duration: 0` breakpoint, give the root `role="region"` + `aria-roledescription="carousel"` + a name, label slides "n of N" (basic variant) or build the tablist picker, and keep prev/next as `aria-disabled` at the ends instead of `disabled`. For marketing homepages (Auctus site), the answer is still **no carousel**: a static hero and stacked sections.
- **Prototypes (React + Motion).** A scroll-snap `<div>` with a React `useEffect` that wires the same IntersectionObserver beats a Motion `drag="x"` carousel for feel on a phone. Motion's own Carousel is Motion+ (paid): don't copy it.
- **One-file tools / cockpits.** Rarely a carousel. A dense tool wants everything visible: a horizontal scroller or a grid. If you need one (screenshots, a run history), use the recipe; the tablist keyboard contract is what keyboard-first users expect.
- **Marketing (Auctus).** Logo strip → marquee with a **visible pause button** if it runs > 5 s (2.2.2), reduced motion → static or snap scroller (`magic-ui.md` recipe 4 plus the button). Hero → static.

## Sources

- https://www.w3.org/WAI/ARIA/apg/patterns/carousel/
- https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html
- https://registry.npmjs.org/embla-carousel/latest
- https://www.embla-carousel.com/docs/api/options
- https://github.com/davidjerleke/embla-carousel
- https://webawesome.com/docs/components/carousel
- https://www.nngroup.com/articles/designing-effective-carousels/
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/scroll-snap-type.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/scroll-behavior.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/overscroll-behavior.json
- Attempted, no content: https://www.embla-carousel.com/api/options/ (HTTP 404)
- Existing references cited by file name: `patterns/tabs.md`, `platform-motion.md`, `platform-css.md`, `web-awesome.md`, `magic-ui.md`, `mantine.md`, `aceternity.md`, `ark-zag.md`, `motion.md`, `material-3.md`, CONTRACT.md
