# Pattern: Feedback states (loading, empty, error, the busy button, optimistic UI)

> Verified 2026-10-18 · APG: none (APG has no loading/empty/error pattern; the contract comes from MDN `aria-busy`, MDN `progressbar`, WCAG 2.2 SC 4.1.3 via `toast.md`, and NN/g response-time limits) · recipe: recipes/feedback-states.html (harness status filled in by JARVIS)

Every data view has five states, not one: **pending, loading, error, empty, content**, and empty splits again into **true-empty** and **filtered-empty**. Most "feedback" bugs are one of three: a state rendered in the wrong order (an empty panel flashing before data arrives), a state rendered for the wrong length of time (a 40 ms skeleton flash, or a spinner that flickers off at 210 ms), or a state announced wrongly (twelve spinners each saying "loading", or nothing said at all). The rules below fix all three with two timers, one live region and one `aria-busy`.

## Pick the right pattern

| Expected wait / situation | Show | Why | Source |
|---|---|---|---|
| ≤ ~100 ms | **Nothing.** Paint the result | "0.1 second is about the limit for having the user feel that the system is reacting instantaneously"; no special feedback is needed | NN/g |
| Could be fast or slow (most fetches) | **Nothing for 250 ms, then the indicator**, held ≥ 400 ms once shown | A delayed indicator never flashes for fast answers. spin-delay's README: "what happens when the request takes 210ms? Right, we see a spinner for 10ms. This flicker can be annoying." | spin-delay 2.0.1 (MIT); timings ours, see Numbers |
| Layout of the result is known (list, table, card grid), ~0.25–3 s | **Skeleton** matching the real row geometry | Carbon: skeletons are for "container-based components like tiles and structured lists" and data tables/cards, on "an initial page load", and "should only appear for only a few seconds" | Carbon loading pattern |
| One control is working (Save, Retry, Send) | **Busy button / inline loading**: spinner over the kept label | Carbon: "Use the inline loading component when a single component is processing" | Carbon; `origin-ui.md` |
| Layout unknown, short (a panel whose shape depends on the answer) | **Indeterminate spinner / progress** | Carbon: a spinner signals processing "but give[s] no sense of progress" | Carbon, M3 Android |
| 2–10 s, unknown size | **Busy indicator + a small changing counter** (rows loaded, items processed) | NN/g: for 2–10 s a full percent-done bar may be excessive; a busy cursor plus a small changing counter avoids flashing | NN/g |
| > ~10 s, or total size known (upload, export, import of N rows) | **Determinate progress bar** (`<progress value max>`), plus a way to keep working | "percent-done progress indicators should be used for operations taking more than about 10 seconds"; M3: determinate "when progress and wait time is known" | NN/g; M3 Android ProgressIndicator |
| Minutes | Determinate progress **and** a notification when done | Carbon: for processes over a few minutes, consider adding a notification | Carbon |
| A user edit that almost always succeeds and can be reverted (rename, pin, like, reorder) | **Optimistic update** + rollback + inline error | The wait disappears; failure is rare and recoverable | React `useOptimistic` semantics |
| Money, irreversible, or server-assigned results (pay, send, delete-forever, create with server id) | **Busy button**, never optimistic | A rolled-back payment or sent message is a lie that was already believed | our rule |
| Request succeeded, zero items, no filters | **True-empty**: what's missing + what happens next + action echoing the title | "No customers yet" pairs with "Add customer" | `stripe.md` |
| Request succeeded, zero items, filters active | **Filtered-empty**: "No results match your filters." + **Clear filters**. No create CTA | "Don't show a 'create first item' call to action when items exist but are filtered out" | `stripe.md` |
| Request failed | **Error state in place**: explain + **Retry** | "Error state. Explain the failure and offer retry." | `stripe.md` |
| Result of an action next to its control | **Inline `role=status`**, not a toast | Magnifier users see it where they look; nothing times out | `toast.md` |

**Render order is a priority, not a sequence:** `loading → error → empty → content` (`stripe.md`). While a request is in flight, the empty panel must not render (Stripe: `emptyMessage` "doesn't render while the table is in a loading state"; Raycast store rule: no "flickering empty state", `raycast.md`).

## The contract

There is no APG pattern. This is assembled from MDN `aria-busy`, MDN `progressbar`, WCAG 2.2 SC 4.1.3 (status messages, as already verified in `toast.md`) and the library behavior below.

**Roles, states, properties**

| Element | Markup | Source / reason |
|---|---|---|
| The region being loaded | `<section aria-labelledby="h" aria-busy="true|false">` | MDN: `aria-busy="true"` tells AT "it should wait until the modifications or changes are complete before exposing the content to the user". MDN: set it until loading is complete, "Then set to `aria-busy="false"`" |
| The one announcer | `<p role="status" aria-live="polite">`, **outside** the busy region, empty at load | 4.1.3 status message (`toast.md`). Outside, so `aria-busy` cannot hold it back. One per region: "Loading readings…" then "12 results" |
| Skeleton | `aria-hidden="true"` placeholder rows | The status line already said "Loading"; rows of grey bars have nothing to read |
| Spinner in a button | CSS `::after` (no element), label kept in the DOM | The label stays the accessible name ("Save changes"), so AT never hears a nameless button |
| Busy button | `aria-disabled="true"` + `data-busy="true"`, **not** `disabled` | `disabled` removes it from focus order, so focus falls to `<body>` mid-submit. `aria-disabled` keeps it focusable; the handler ignores activation |
| Determinate progress | native `<progress value max>` with a `<label>` | MDN: "It is recommended to use a native `<progress>` ... rather than the `progressbar` role" |
| ARIA progress (custom drawing only) | `role="progressbar"` + accessible name + `aria-valuenow` (omit when indeterminate) | MDN: `aria-valuenow` "Only present and required if the value is not indeterminate"; "An accessible name is required"; `aria-valuemin/max` default 0/100; `aria-valuetext` when a percentage would mislead |
| Progress that describes a region | region `aria-busy="true"` + `aria-describedby` → the progress | MDN progressbar best practice, verbatim intent |
| Error Retry | a real `<button>` inside the error panel, in tab order | `stripe.md`: offer retry |

**Focus rules (the decision the brief asked for)**

| Situation | Focus | Why |
|---|---|---|
| Loading starts | Stays where it is | The user may be reading or typing elsewhere |
| Content / empty arrives | Stays where it is | Announced by the status line; moving focus would re-read the page |
| Error arrives **and the user triggered the request** (clicked Load, Retry, Submit) | **Move to Retry** | The user is waiting on this result; the fix is the next thing they need. The status line already carries the message, so Retry has **no** `aria-describedby` (that would read the error twice) |
| Error arrives from a **background** request (initial load, poll, auto-refresh) | **Do not move.** Announce politely; Retry is in tab order | Stealing focus for something the user didn't ask for is the toast mistake (`toast.md`: "never takes focus on arrival") |
| The focused control is destroyed by the new state (Retry disappears on success; Clear filters disappears; a panel hides under the skeleton) | **Move to the region heading** (`tabindex="-1"`) | Never let focus fall to `<body>`. WebKit doesn't focus a clicked button (CONTRACT.md), so treat "focus is on `<body>` and the trigger was inside the hidden panel" as lost too |
| Retry fails again | Stays on Retry | It's the same element; re-announce the error (NBSP toggle, below) |

**Keyboard.** No new keys. Busy buttons stay in the Tab order and swallow Enter/Space while busy. APG is silent on everything in this file; phones need the focus rules more than desktops, because a VoiceOver cursor on a removed node jumps to the top of the page (behavior UNVERIFIED on device; verify with VoiceOver iOS 15 and TalkBack).

**Announcement rules**
1. **One** polite "Loading …" per region, never one per skeleton row or per spinner.
2. Say "Loading" **only if the indicator actually appeared** (after the 250 ms delay). A fast answer just says "12 results".
3. Announce completion with the count or the empty/error copy. Set `aria-busy="false"` **after** the DOM is complete, then write the status.
4. An identical repeat ("12 results" twice) is a non-change to AT; toggle a trailing NBSP so it re-announces (`toast.md`'s append-a-node trick solves the same problem).
5. Errors in a region use the polite status line plus a visible persistent panel, not `role=alert` and not a toast: the panel doesn't time out (WCAG 2.2.1, `toast.md`), and the user who triggered it gets focus moved to Retry anyway.

## Numbers canon

| Quantity | Sources | We choose | Why |
|---|---|---|---|
| "Instant" limit | NN/g 0.1 s | **≤ 100 ms: no indicator ever** | Verbatim limit |
| Flow limit | NN/g 1.0 s ("user's flow of thought to stay uninterrupted") | Some feedback must be visible **well before 1 s** | Our 250 ms delay leaves 750 ms of margin |
| Attention limit | NN/g 10 s | **> 10 s → determinate progress** + keep-working | Verbatim (percent-done "more than about 10 seconds"; Myers 1985 per NN/g) |
| 2–10 s, unknown total | NN/g: busy indicator + small changing counter | **Counter text** ("214 rows loaded") under the spinner/skeleton | Avoids a fake-precise bar |
| Show delay | spin-delay `delay` **500**; M3 Android `showDelay` default **0**; Carbon none | **250 ms** | 500 ms is half the 1 s flow budget gone before anything moves; 0 flashes on every fast answer. 250 is our choice (UNVERIFIED as a cited number) |
| Minimum display | spin-delay `minDuration` **200**; M3 Android `minHideDelay` default **0** | **400 ms** | A skeleton → content swap repaints a whole region, a bigger jump than a spinner, so we hold it longer than spin-delay's 200. Our choice |
| Skeleton lifetime | Carbon: "only ... a few seconds" | **≤ ~3 s**, then add a counter; > 10 s switch to determinate | Carbon + NN/g |
| Skeleton row height | none sourced | **= content row height (56 px here)** | Zero layout shift on swap |
| Shimmer | Pico wraps indeterminate `<progress>` animation in `prefers-reduced-motion: no-preference` (`pico.md`) | **1400 ms ease-in-out sweep; static under reduced motion** | Pico's gating, our duration |
| Spinner | Origin UI: reduced motion slows to **2.4 s** (`origin-ui.md`) | **700 ms/turn; reduced motion = 1600 ms opacity pulse, no rotation** | A frozen spinner reads as a hang; a pulse keeps "alive" without movement |
| Busy button size | CONTRACT 48 px; spinner ~1 rem in `origin-ui.md` | **48 px min, 18 px spinner, label kept** | Width stable by construction (label `opacity:0`) |
| Linear progress track | M3 Android `trackThickness` **4dp** (thick 8dp, corner 4dp) | **4 px bar inside a ≥ 48 px row** | M3: a ≤ 4dp-tall indicator "will fail to draw the focus indicator" in TalkBack; pad it |
| Circular indicator | M3 Android `indicatorSize` **40dp** (thick 44/52dp), inset 4dp | **40 px** for region-level, **18 px** in-button | M3 |
| Progress value range | MDN + React Aria: min 0 / max 100 defaults; React Aria `formatOptions` default `{style:'percent'}` | **0–100** unless counting items (`valueLabel` "1 of 4" style) | Both agree |
| Optimistic failure surface | WCAG 2.2.1 via `toast.md` | **Inline message next to the field, persistent** | A rollback notice that vanishes is a time limit |
| Toast copy limit (if a toast is used at all) | Stripe < 30 chars (`stripe.md`) | n/a | Use inline status instead |
| Empty-state copy | Stripe: title "short phrase with a period"; description "under 14 words", active voice (`stripe.md`) | Same | Verbatim rules |

## How the best libraries do it

| Library | Loading | Empty / error | Busy control | Gets right | Gets wrong (for us) |
|---|---|---|---|---|---|
| **Stripe Apps** (`stripe.md`) | Loading indicator; DataTable `emptyMessage` suppressed while loading | Empty vs filtered-empty vs error, with copy rules | Spinner component; Badge by "does the user have to act" | Render order and copy discipline | Timings not published (UNVERIFIED) |
| **Raycast** (`raycast.md`) | One `isLoading` boolean per view; `pagination` renders `pageSize` placeholder rows | `List.EmptyView` slot; store review bans a "flickering empty state" | n/a | Host owns the state machine; authors can't get the order wrong | Desktop only; no timing numbers in the reference |
| **Carbon** (`carbon.md` + loading pattern) | Skeleton for containers on initial load; full-screen loading when "the entire page is processing" | Notifications taxonomy (inline vs toast vs callout) | Inline loading "when a single component is processing" | Skeleton scope rules: never on "toast notifications, overflow menus, dropdown items, modals, and loaders"; tokens `skeleton-background` / `skeleton-element` | Inline-loading states and timings not on the fetched page (UNVERIFIED) |
| **Pico 2.1.1** (`pico.md`) | `aria-busy="true"` **is** the styling API: any element gets a spinner | n/a | `aria-busy` on a button turns it into a spinner | ARIA state can't drift from the look; indeterminate `<progress>` animation gated by reduced motion | Its global reduced-motion block uses `!important` on `*:not([aria-busy=true])`, flattening every other transition |
| **Origin UI / coss** (`origin-ui.md`) | n/a | n/a | `loading` = `disabled` + `aria-disabled` + `data-loading`, label `text-transparent`, centered spinner | **Width-stable** busy button, the thing to steal | Sets `disabled` too, which drops focus; `color:transparent` is overridden in forced-colors (label shows through the spinner). We use `aria-disabled` only and `opacity:0` |
| **M3 / Android ProgressIndicator** | Determinate vs indeterminate; `showDelay`, `minHideDelay` (both default 0), show/hide animation `none|outward|inward|escape` | n/a | n/a | Names the two timers in the API | Defaults are 0, so the anti-flicker behavior is opt-in and usually skipped |
| **React Aria ProgressBar** (`react-aria.md` + docs) | `isIndeterminate`; indeterminate CSS targets elements without `aria-valuenow`; `valueLabel`, `formatOptions` | n/a | n/a | Spinner = SVG inside a ProgressBar, so even a spinner has progressbar semantics and a label | No timing guidance; Meter is a separate component for static values (not shown on the fetched page: UNVERIFIED) |
| **React 19 `useOptimistic`** | n/a | n/a | n/a | Rollback is structural: "Optimistic state only renders while an Action is in progress"; on throw "React renders with whatever `value` currently is" | The setter must run inside an Action/`startTransition` or "the optimistic state will briefly appear and then immediately revert"; you still write the error message yourself |
| **spin-delay 2.0.1** (MIT, npm) | `useSpinDelay(loading, {delay: 500, minDuration: 200})` | n/a | n/a | The two timers as one hook | 500 ms delay is long for a phone-first app |
| **Geist / Tremor** | `geist.md` and `tremor.md` hold no loading/skeleton data; Tremor ProgressBar/ProgressCircle are UNVERIFIED (`tremor.md`) | n/a | n/a | n/a | Nothing to cite; not fetched |

**Where they disagree, and our side**
- **Show delay 0 (M3 default) vs 500 (spin-delay).** 250 ms. Carbon and M3 show immediately by default; that's the flash we're removing.
- **`disabled` vs `aria-disabled` while busy.** Origin UI sets both. We set only `aria-disabled`: focus stays on the button, a screen-reader user hears it still exists, and the submit handler blocks the second request, including implicit submission from a text field's Enter/Go key.
- **`aria-busy` as styling hook (Pico) vs separate state (us).** We drive visuals from `data-state`/`data-busy` because the region is `aria-busy` from t = 0 while the skeleton appears only at 250 ms. Pico's model is fine for a button (busy and visible at once).
- **Skeleton everywhere vs Carbon's scope.** Carbon: containers only, never menus/modals/toasts. We agree; a skeleton for a button or a dropdown item is noise.

## Phone specifics

- **Cellular latency puts most fetches in the 250 ms–3 s band**, which is exactly where the skeleton lives. Expect the delayed-skeleton path to be the common one in Alt. Ego on device. (Latency distribution UNVERIFIED; measure in the app.)
- **Skeleton geometry = real geometry.** Same 56 px row, same paddings, so the swap causes no layout shift on a small screen where a 20 px jump moves the thing under the thumb.
- **Implicit submit.** The iOS "Go" key and Android "Enter" submit the form without touching the button; the busy guard lives in the `submit` handler, so it blocks these too.
- **Soft keyboard.** Don't blur the input on submit; keep focus where the user is. The status line beside the button reports "Saving…" / "Saved." without moving anything. Field font ≥ 16 px (no iOS focus zoom, `stripe.md`).
- **VoiceOver / TalkBack.** Hear one "Loading readings…" and one result line. Support for `aria-busy` deferral in VoiceOver iOS and TalkBack is UNVERIFIED; the design doesn't depend on it, because the announcer is outside the busy region and the skeleton is `aria-hidden`.
- **48 px.** Every load, Retry, Clear filters, Save and toggle is ≥ 48 × 48. A linear progress bar's row is padded to ≥ 48 px (M3's TalkBack focus-indicator warning).
- **Android back during a load.** Should navigate, and the stale response must be dropped (the recipe's `seq` check). Cancelling with `AbortController` is the production version. UNVERIFIED on device.
- **Pull-to-refresh.** Out of scope here; it's a refresh trigger whose loading feedback is this same region (see `apple-design-interaction` for the gesture).
- **Safe areas.** The recipe pads `env(safe-area-inset-*)`; on Android WebView < 140 those read 0 (CONTRACT).

## Failure modes

| Bug | Cause | Fix |
|---|---|---|
| Skeleton flashes for 40 ms | Indicator shown at t = 0 | 250 ms show delay; fast answers paint directly |
| Skeleton flickers off at 260 ms | No minimum display | Hold ≥ 400 ms once shown (`hold = max(0, MIN_SHOW − elapsed)`) |
| "No results" flashes, then 12 rows appear | Empty rendered before the request settled | Render order loading → error → empty → content; never derive "empty" from an unfetched `[]` (`stripe.md`, `raycast.md`) |
| "Create your first item" on a filtered list | One empty state for both cases | Separate filtered-empty with **Clear filters**, no create CTA (`stripe.md`) |
| Twelve "loading" announcements | A spinner/`role=progressbar` per row, or a live skeleton | One polite status per region; skeleton `aria-hidden` |
| Silence on completion | Nothing announced; or `aria-busy` left `true` | Set `aria-busy="false"` after the DOM is final, then write the count |
| Same result never re-announced | Identical `textContent` | NBSP toggle (or append a node, `toast.md`) |
| Status announced late or never | Announcer **inside** the `aria-busy` region | Put the announcer outside |
| Focus dumped to `<body>` | Busy button set `disabled`; or Retry/Clear filters removed while focused | `aria-disabled`; move focus to the region heading when the focused control is destroyed |
| Error steals focus during a background poll | Focus moved on every error | Move focus only for user-triggered requests |
| Double charge / double post | Second click during the request | Guard in the `submit` handler; `aria-disabled` alone does nothing |
| Button shrinks/grows to "Saving…" | Label swapped for different text | Keep the label at `opacity:0`, overlay the spinner, announce "Saving…" in the status line |
| Label shows through the spinner in Windows High Contrast | `color: transparent` overridden by forced colors | `opacity: 0` on the label |
| Optimistic value stuck after failure | No rollback target | Roll back to the **last server-confirmed** value, not "the value before this click" (two quick saves) |
| User's typing lost on rollback | Input reset with the display value | Roll back the display; leave the user's text in the field and say so |
| Older response overwrites newer | No request ordering | Per-request id; drop stale responses (`seq`) |
| Rollback notice vanishes | Shown as a 4 s toast | Inline, persistent message (WCAG 2.2.1 via `toast.md`) |
| Shimmer runs under reduced motion | Animation not gated | `@media (prefers-reduced-motion: reduce)`: static skeleton |
| Pico-style global reduced-motion `!important` kills the app's own fades | Library reset (`pico.md`) | Scope reduced-motion rules per component |

## The recipe

`recipes/feedback-states.html` is the source of truth (vanilla, no network, `--w-accent`, dark, 48 px, reduced motion, forced colors).

**What it does.** Six scenario buttons drive one results region: `load-ok` (900 ms: delay → skeleton → 12 rows), `load-edge` (300 ms: data lands 50 ms after the skeleton appears and is held to the 400 ms minimum), `load-empty` and `load-filtered-empty` and `load-error` (200 ms: under the delay, so no skeleton ever shows), and `load-bg-error` (a background failure that does not move focus). Below it, a busy submit (`submit`, 1.5 s) and an optimistic save (`opt-save`, 500 ms, with a `opt-fail` toggle).

**Feature ladder.** There isn't one, by design. Every technique here (timers, `hidden`, `aria-busy`, `role=status`, CSS animations, `prefers-reduced-motion`, `<progress>`) predates the iOS 15.0 floor. `<progress>` is iOS Safari 8, Chrome 6, Firefox 6, Safari 6 (BCD `html/elements/progress.json`; WebView mirrors Chrome). `:focus-visible` gets an `@supports not selector(:focus-visible)` fallback to `:focus` (its iOS version UNVERIFIED this session, BCD not fetched). The `--floor` run therefore takes the identical path. **Alt. Ego verdict: ships as-is.**

**Test plan proves** (63 steps, every wait ≤ 600 ms): `load-ok` sets `aria-busy="true"`; at ~350 ms the skeleton is visible and the status says "Loading"; by ~1.2 s the list has 12 `li`, `aria-busy="false"`, status "12 results". `load-edge`: the skeleton is still visible ~100 ms after the data arrived (minimum display), then hidden. `load-empty`: `data-skeleton-shown="false"` (no flash), the true-empty copy "No readings yet." and its **Add reading** action, status "No results". `load-filtered-empty`: the filtered panel shows, **Add reading is hidden**, Clear filters is visible; Clear filters reloads 12 rows and focus lands on the region heading (the button that had focus was destroyed). `load-error`: error panel visible, **focus on Retry** (user-triggered), status contains the error; Retry goes busy in place and recovers to 12 rows with focus on the heading. Busy submit: after one click it's `data-busy="true"`, `aria-disabled="true"`, `data-width-stable="true"`, label "Save changes" still present; Enter on it keeps focus on it, "Requests sent: 1", "Ignored while busy: 1"; then it returns to idle. Optimistic: with failure on, typing "Night walk" and saving paints "Night walk" at once, then rolls back to "Morning pages" with an inline "Couldn't save" message; with failure off, saving the still-present text commits "Night walk". **Not harness-tested:** the background-error no-focus-move (WebKit's click-focus difference makes the "focus stayed" assertion engine-specific), the visual shimmer/spinner under reduced motion beyond "no errors", screen-reader output. Check those by hand.

**Key code** (excerpt, simplified: `MESSAGES`, `send()`, `persist()` and the panel map stand in for the recipe's longer branches; the HTML file is complete):

```html
<p class="status" role="status" aria-live="polite" data-test="status"></p>   <!-- outside the region, empty at load -->
<section class="region" aria-labelledby="results-h" aria-busy="false" data-state="idle">
  <h2 id="results-h" tabindex="-1">Readings</h2>
  <div class="skel" aria-hidden="true" hidden>…5 rows at content-row height…</div>
  <ul class="list" hidden></ul>
  <div class="panel" data-test="empty" hidden>…No readings yet. / Add reading</div>
  <div class="panel" data-test="filtered-empty" hidden>…No results match your filters. / Clear filters</div>
  <div class="panel panel--error" data-test="error" hidden>…Couldn't load readings. / Retry</div>
</section>
```
```js
const SHOW_DELAY = 250, MIN_SHOW = 400;
function load(kind, latency, opts = {}) {
  const id = ++seq; let shownAt = 0;                 // last request wins
  clearTimeout(showTimer);
  region.setAttribute('aria-busy', 'true');
  if (opts.inline) setBusy(opts.inline, true);       // Retry: busy in place, no skeleton
  else showTimer = setTimeout(() => {
    if (id !== seq) return;
    shownAt = performance.now();
    const hadFocus = inPanels(document.activeElement);
    show(skel); if (hadFocus) heading.focus();
    say(status, 'Loading readings…');                // only once the indicator is actually visible
  }, SHOW_DELAY);
  setTimeout(() => {
    if (id !== seq) return;
    clearTimeout(showTimer);                         // fast answer: the skeleton never appears
    const hold = shownAt ? Math.max(0, MIN_SHOW - (performance.now() - shownAt)) : 0;
    setTimeout(() => { if (id === seq) render(kind, opts); }, hold);
  }, latency);                                       // production: await fetch(..., { signal })
}
function render(kind, opts) {
  const lost = inPanels(document.activeElement) || (bodyFocus() && inPanels(opts.origin));
  if (opts.inline) setBusy(opts.inline, false);
  show({ ok: list, empty, filtered: fempty, error }[kind]);
  region.setAttribute('aria-busy', 'false');         // DOM complete first, then tell AT
  say(status, MESSAGES[kind]);                       // "12 results" / "No results…" / "Couldn't load…"
  if (kind === 'error') { if (opts.user || lost) retry.focus(); }
  else if (lost) heading.focus();
}
function say(el, msg) { el.textContent = el.textContent === msg ? msg + ' ' : msg; }

function setBusy(btn, on) {                          // width-stable, focusable busy button
  const before = btn.getBoundingClientRect().width;
  btn.dataset.busy = String(on);
  on ? btn.setAttribute('aria-disabled', 'true') : btn.removeAttribute('aria-disabled');
  btn.dataset.widthStable = String(Math.abs(before - btn.getBoundingClientRect().width) < 0.5);
}
form.addEventListener('submit', (e) => {
  e.preventDefault();
  if (submit.dataset.busy === 'true') return;        // click, Enter, Go key: all land here
  setBusy(submit, true); say(submitStatus, 'Saving…');
  send().finally(() => { setBusy(submit, false); say(submitStatus, 'Saved.'); });
});

// Optimistic: paint now, roll back to the last server-confirmed value, keep the user's text.
let committed = 'Morning pages', saveSeq = 0;
saveBtn.addEventListener('click', async () => {
  const next = input.value.trim(), id = ++saveSeq;
  paint(next, /* pending */ true);
  try { await persist(next); committed = next; if (id === saveSeq) { paint(next, false); input.value = ''; } }
  catch { if (id === saveSeq) { paint(committed, false); say(msg, `Couldn't save "${next}". Your edit is still in the field.`); } }
});
```
```css
.btn { position: relative; }
.btn[data-busy="true"] .btn__label { opacity: 0; }            /* keeps width + accessible name; survives forced colors */
.btn[data-busy="true"]::after { content: ""; position: absolute; inset: 0; margin: auto; width: 18px; height: 18px;
  border-radius: 50%; border: 2px solid currentColor; border-right-color: transparent; animation: spin 700ms linear infinite; }
.skel__bar { position: relative; overflow: hidden; background: var(--skel-base); }
.skel__bar::after { content: ""; position: absolute; inset: 0; transform: translateX(-100%);
  background: linear-gradient(90deg, transparent, var(--skel-hi), transparent); animation: shimmer 1400ms ease-in-out infinite; }
@media (prefers-reduced-motion: reduce) {
  .skel__bar::after { display: none; }                         /* static skeleton */
  .btn[data-busy="true"]::after { animation: pulse 1600ms ease-in-out infinite; border-right-color: currentColor; }
}
```

**Determinate progress** (not in the recipe; the native element is the whole answer):
```html
<label for="export">Exporting readings</label>
<progress id="export" max="240" value="0" aria-describedby="export-count"></progress>
<span id="export-count">0 of 240</span>   <!-- NN/g: show absolute progress; update the text every ~10% -->
```
Remove `value` to make it indeterminate (the progressbar then omits `aria-valuenow`, per MDN). Put `aria-busy="true"` on the region it describes and `aria-describedby` toward the progress (MDN).

**Re-tint.** Busy/primary buttons and focus rings use `--w-accent`; text on the fill is `#0B0B12` for all three world colors. Errors use Carbon's dark `#FF8389`, never a world color. The skeleton is neutral (`#1E1D29` / `#2A2938`) in every world.

## Per surface

| Surface | Use | Settings that matter |
|---|---|---|
| **Alt. Ego** (vanilla, iOS 15.0, Capacitor) | `recipes/feedback-states.html` as-is: `load()` around each `fetch` with an `AbortController`, one status line per screen region | 250 / 400 ms timers; skeleton rows at real row height; `aria-disabled` busy buttons; optimistic only for pin/rename/reorder, never for anything that spends or sends. Empty copy by Stripe's rules ("No readings yet." / "Readings appear here after your first session."). Ships as-is |
| **Next.js prod** (React 19, shadcn) | `useOptimistic` inside an Action for reversible edits; a busy `Button` with the Origin/coss `loading` idea but **without** `disabled`; Suspense fallbacks wrapped in a spin-delay-style hook so fast navigations don't flash | `useOptimistic` setter only inside `startTransition`/Action props (react.dev); catch the error and render an inline message. Whether Next's `loading.js` fallback can be delayed natively is UNVERIFIED (not fetched); shadcn `Skeleton` component details UNVERIFIED (not fetched) |
| **Auctus client portal / Wall Street OS** | Stripe's order and copy rules; filtered-empty on every filtered table; busy (never optimistic) for payments and deal writes | Money actions are server-truth only (`stripe.md`) |
| **One-file tools / cockpits** | The `load()` + `say()` pair; skeleton optional (dense lists can just keep stale rows dimmed while `aria-busy`) | Background polls never move focus; stale-response drop is mandatory (cockpits poll) |
| **Prototypes** (React + Motion) | `spin-delay` 2.0.1 (MIT) `useSpinDelay(loading, { delay: 250, minDuration: 400 })` to match these numbers | Defaults are 500 / 200; override them |

## Sources

Fetched this session:
- https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-busy
- https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/progressbar_role
- https://www.nngroup.com/articles/response-times-3-important-limits/ (Jakob Nielsen, 1993; from *Usability Engineering*; Miller 1968, Card et al. 1991, Myers 1985)
- https://raw.githubusercontent.com/material-components/material-components-android/master/docs/components/ProgressIndicator.md
- https://carbondesignsystem.com/patterns/loading-pattern/
- https://react-aria.adobe.com/ProgressBar
- https://react.dev/reference/react/useOptimistic
- https://registry.npmjs.org/spin-delay (2.0.1, MIT, README)
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/html/elements/progress.json

Existing references used: `stripe.md`, `raycast.md`, `carbon.md`, `pico.md`, `origin-ui.md`, `react-aria.md`, `material-3.md`, `tremor.md` and `geist.md` (no loading data), and `patterns/toast.md` (WCAG 4.1.3 / 2.2.1, inline status).
