# UI Libraries — agent contract (2026-10-18 build-out)

Every agent writing into `.claude/skills/ui-libraries/` reads this file first. It is the quality bar.
Kenneth's ask (2026-10-18): "you have 6 hours ... when you are done you should have the knowledge base of a masterpiece."

## The knowledge base has five layers

| Layer | Folder (under `.claude/skills/ui-libraries/`) | Question it answers |
|---|---|---|
| Platform | `references/platform-*.md` | What does the browser give me for free, from which engine version, and what does it replace? |
| Patterns | `patterns/<pattern>.md` + `recipes/<pattern>.html` | How do I build *this component* well: contract, numbers, how the best libraries differ, one tested recipe? |
| Systems | `systems/*.md` | What do all these libraries agree on (tokens, motion, density, type, a11y, licenses, budgets)? |
| Libraries | `references/<lib>.md` | What is this library, can I adopt it, what do I steal? |
| Verification | `recipes/` + the lane's `state.md` | Which claims ran, where, and passed? |

Read the hub `.claude/skills/ui-libraries/SKILL.md` before writing. Existing references are evidence you can cite by file name. Do not re-research what a reference already verified; build on it.

## Kenneth's surfaces (facts, read from the repos)

- **Alt. Ego production**: ONE HTML document + CSS + vanilla JS, packaged with Capacitor 8.4.1. **iOS deployment target 15.0** (WKWebView = the device's Safari engine, so the floor is Safari/iOS 15.0). **Android minSdk 24**, evergreen Chromium WebView (auto-updates; known bug: safe-area insets read 0px on WebView < 140). CSS-only motion (JS motion is an exception that needs a reason). **No WebGL.** No bundler, no framework. Accents are ratified (`areas/learning/altego-ui/principles.md`): **Astra = violet `#9D7FFF`**, **Higher-Self = cyan `#6FE2FF`**, **Brotherhood = gold `#E8B84B`**, applied through one variable `--w-accent`. Use these exact hexes; never invent world colors. Dark, cinematic.
- **Next.js production** (Auctus portal, PropSignal, Wall Street OS): App Router, React 19, TS, Tailwind v4, shadcn.
- **Prototypes**: React + TS + Tailwind v4 + Motion, one dark page.
- **Internal one-file tools / cockpits**: single HTML files, dense, keyboard-first.
- **Marketing**: Auctus site (static HTML on Vercel), one signature effect.

## Research rules (these are why earlier batches went 13/13 with no stalls)

1. **One target per agent.** Yours is named in your prompt. Stay on it.
2. **Write the file early.** Within your first ~6 tool calls, write the full skeleton with every heading and whatever you already know. Then fetch and improve it in place. If you stall, what you wrote survives. A 600-second no-progress watchdog kills long single turns on this box.
3. **Fetch budget ~12.** Primary sources first: official docs, the source repo, the npm registry (`https://registry.npmjs.org/<pkg>/latest` for version + license), the spec, MDN, WebKit release notes (`https://webkit.org/blog/`), and **MDN browser-compat-data per-feature JSON** for engine versions, e.g. `https://raw.githubusercontent.com/mdn/browser-compat-data/main/html/global_attributes/popover.json` or `.../api/HTMLDialogElement.json` or `.../css/properties/anchor-name.json`. BCD gives exact `safari_ios` and `webview_android` versions; prefer it over caniuse prose and over blog posts.
4. **No fabrication.** A version, number, API name or token name appears only if you read it in a fetched source this session or in an existing reference. Anything else is marked `UNVERIFIED` inline, with what would verify it. `## Sources` lists fetched URLs only.
5. **Name engine versions.** Never "supported in all modern browsers". Say Chrome N / Firefox N / Safari N / **iOS Safari N** / Android WebView N, from BCD. For Alt. Ego, state the verdict against the **iOS 15.0** floor: `ships as-is` (iOS ≤ 15.0), `ships with fallback` (name the fallback), or `blocked until floor ≥ iOS N`.
6. **License before code.** Record the license (from the registry or LICENSE file). Never copy Pro/paid or AGPL source. Clean-room recipes from the idea.

## Recipe rules

- Vanilla HTML/CSS/JS unless the file is explicitly about a React library (then give the React usage AND a vanilla replication).
- Every interactive target ≥ 48×48 CSS px. `:focus-visible` ring that survives forced-colors. Reduced motion handled (`@media (prefers-reduced-motion: reduce)`), not just mentioned.
- Use `--w-accent` (default `--w-accent: #9D7FFF`, Astra violet) so recipes re-tint per world; show the cyan `#6FE2FF` / gold `#E8B84B` swap where re-tinting matters. Check contrast of text on the accent (all three are light, so text ON the accent fill is dark, e.g. `#0B0B12`).
- Progressive enhancement: feature-detect (`@supports`, `'popover' in HTMLElement.prototype`, `CSS.supports(...)`, `document.startViewTransition`) and degrade to something that still works on iOS 15.
- No external network in a recipe (no CDN, no fonts from the web). It must run from a file.

### Pattern atlas only: the tested recipe file

A pattern agent ALSO writes `recipes/<pattern>.html`: a complete standalone page containing the canonical vanilla recipe, which the JARVIS harness (`recipes/run.mjs`) runs in Playwright **Chromium and WebKit**, with and without reduced motion, failing on console errors and on interactive targets under 48px. Mark elements with `data-test="<name>"` and embed a test plan:

```html
<script type="application/json" id="recipe-test">
{
  "pattern": "dialog",
  "targets48": "button, [role=tab], [role=option], a, input, select, [role=menuitem]",
  "steps": [
    {"click": "open"},
    {"expect": "visible", "el": "surface"},
    {"expect": "focusWithin", "el": "surface"},
    {"press": "Tab"},
    {"expect": "focusWithin", "el": "surface"},
    {"press": "Escape"},
    {"expect": "hidden", "el": "surface"},
    {"expect": "focused", "el": "open"}
  ]
}
</script>
```

Step vocabulary (anything else fails the test): `{"click": name}`, `{"press": "Key", "on": name?}` (Playwright key names: `Enter`, `Escape`, `ArrowDown`, `Tab`, `Shift+Tab`, `Home`, `End`, `a`), `{"type": "text", "on": name}`, `{"wait": ms}` (≤ 600), `{"reload": true}` (reloads the page in the same context; localStorage survives, for autosave/resume), and `{"expect": X, "el": name, ...}` where X is `visible`, `hidden`, `focused`, `focusWithin`, `attr` (+ `"name"`, `"value"`), `text` (+ `"contains"`), `count` (+ `"selector"` CSS within el, `"n"`). `name` = a `data-test` value, or `css:<selector>`. A hidden element = not visible to the user (display:none, hidden, closed dialog, `inert` + invisible, or zero-size). Write steps that prove the APG keyboard contract, not just that it opens. 8–20 steps is right.

**The recipe must pass twice:** normally, and under `--floor`, which simulates the iOS 15.0 floor by removing before page load: `HTMLDialogElement.prototype.showModal/show`, `HTMLElement.prototype.inert`, the Popover API (`showPopover/hidePopover/togglePopover`, `popover` IDL), `document.startViewTransition`, and making `CSS.supports` return false for anchor positioning, `view-transition-*`, `animation-timeline`, `interpolate-size`, `calc-size`, `field-sizing`, `base-select`, `light-dark`, `@starting-style`, `text-wrap` and relative color syntax. So feature-detect with exactly those checks (`'showModal' in HTMLDialogElement.prototype`, `'inert' in HTMLElement.prototype`, `'showPopover' in HTMLElement.prototype`, `CSS.supports('anchor-name: --a')`, etc.), and make the fallback path satisfy the SAME test plan. A recipe that only works with modern APIs fails.

**Engine facts already proven by this harness (2026-10-18), design for them:**
- **WebKit does not focus a `<button>` on click.** `<dialog>`'s native "restore focus on close" therefore restores to `<body>` in WebKit, while Chromium restores the trigger. Always record the trigger and return focus to it explicitly on close.
- Engines tested: Chromium 151, WebKit 26.5 (Playwright 1.62.1).

**Lessons from pattern wave 1 (dialog, sheet, menu, tabs, combobox, toast, accordion, tooltip: all 8 passed the harness first time). Build them in:**
- **`--floor` patches only the JS `CSS.supports`.** A stylesheet's `@supports` still sees the real engine. Gate modern CSS with a class JS sets on `<html>` from the same checks (e.g. `html.has-anchor`), never with `@supports` alone. Add `popover`/`popovertarget` from JS, not markup, so an engine without the API never sees a half-working popover.
- **Chromium focuses a button on tap; WebKit doesn't.** Track the last input type (`pointerType`) for anything that reacts to focus (tooltips, auto-open), or Android taps flash it.
- **Space activates on keyup.** If keydown moves focus, the keyup clicks the new target. Ignore held keys (`e.repeat`) for open-then-select chains.
- **Escape closes only the topmost layer** and calls `preventDefault()`, so an enclosing dialog stays open.
- **Own the Tab loop inside a modal.** The native modal trap doesn't wrap; handle every Tab, not just edges, for identical behavior in both engines and on iOS 15.
- **A disappearing message is a time limit (WCAG 2.2.1).** Anything a toast offers (Undo) must also exist somewhere permanent.
- **WebKit doesn't match `:focus-visible` on a radio that arrow keys focused** (toggles, 2026-10-18), so `:focus:not(:focus-visible)` strips the ring there. For radio groups and segmented controls, remove the ring only under a JS-set `html.pointer` class (set on pointerdown, cleared on keydown).
- **Put the ring on the focused element itself** (or a control-sized wrapper via `:focus-within`), never on a `::before`/child: the harness's 2.4.7 check reads the focused element and up to two wrapper levels.
- **Field boundaries need 3:1** (WCAG 1.4.11): use a `--field-line` token (`#73738B` gives 3.47–4.25:1 on the recipe surfaces), not the decorative `--line` hairline.
- Test plans may run 20–55 steps when the contract demands it. Playwright key names like `Alt+ArrowDown` are fine. Keep timings: the harness waits for transitions to settle (~400 ms max), so keep durations ≤ 300 ms (the reduced-motion run uses ~0).

## Pattern file template (`patterns/<pattern>.md`)

A pattern file is the answer to "how do I build this component well". It is a synthesis of the libraries already studied, not a new library study. Sections, in order:

1. `# Pattern: <Name>` + `> Verified 2026-10-18 · APG: <url> · recipe: recipes/<pattern>.html (harness status filled in by JARVIS)`
2. **Pick the right pattern**: when this is the answer, and the neighbors it's confused with (e.g. dialog vs sheet vs popover; menu vs listbox vs combobox; tabs vs segmented control). A decision table.
3. **The contract**: from the fetched W3C ARIA APG pattern page (`https://www.w3.org/WAI/ARIA/apg/patterns/<x>/`): roles, states/properties, a keyboard table, focus rules. Note where APG is silent and phones need more (touch, Android back, screen-reader swipe order).
4. **Numbers canon**: a table of the concrete numbers (sizes, paddings, radii, durations, easings, thresholds, z-index, delays) from the existing references, each cited by file name, and the value we choose with the reason.
5. **How the best libraries do it**: comparison table across the libraries that implement it (Radix, Base UI, React Aria, Headless UI, Ark/Zag, Web Awesome, Ionic, Konsta, Mantine, platform-native, plus Sonner/Vaul/cmdk where relevant): what each gets right, where they disagree, and which side we take and why. Read those reference files; quote their findings; fetch the library's own docs page for this component when a reference is thin (counts toward the budget).
6. **Phone specifics**: Capacitor/WKWebView, safe areas, the keyboard, Android hardware back, VoiceOver/TalkBack, 48px.
7. **Failure modes**: the bugs everyone ships (focus lost, scroll bleed, double-announce, dismiss-on-drag-select, etc.), each with the fix.
8. **The recipe**: what `recipes/<pattern>.html` does, its feature-detection ladder (modern path → iOS 15.0 path), and the key code inline (~60–150 lines). The HTML file is the source of truth.
9. **Per surface**: Alt. Ego (the recipe, or the Zag machine if adopted), Next.js prod (which shadcn/Base UI component, and the props that matter), one-file tools, prototypes.
10. **Sources**: fetched URLs only.

## Output rules

- Write only your assigned file(s). Do not edit the hub, other references, the lane, the wiki, memory, or anything outside `.claude/skills/ui-libraries/`. JARVIS integrates.
- Box rules: never `cd` persistently (use absolute paths); the escape-guard hook blocks heredoc / `python -c` / `printf` bodies containing a backslash-n, so write files with the Write/Edit tools; don't launch browsers (JARVIS runs the harness); RAM is tight.
- Plain, direct prose. No marketing voice. Tables where they compress. Numbers over adjectives.
- Final report to JARVIS, ≤ 10 lines: file(s) written + line counts, the 3 findings that change a default, UNVERIFIED count, and anything you could not do.
