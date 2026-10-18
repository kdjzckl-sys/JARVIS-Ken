# System: accessibility (WCAG 2.2 AA, mapped onto the pattern atlas)

> Synthesis, 2026-10-18. Built from the 14 pattern files in `patterns/`, the recipe harness (`recipes/run.mjs`, `recipes/mutate.mjs`, `results.json`, `results-floor.json`), `references/react-aria.md`, `references/platform-css.md`, `references/radix-colors.md`, `references/stripe.md`, `systems/ios-floor.md` and `.claude/skills/webview-ui/SKILL.md`. Facts fetched this session: the WCAG 2.2 Recommendation (12 December 2024), its "What's New" page, six Understanding pages, the axe-core registry entry, README, API doc and rule list (v4.14.0), and Apple's and Google's screen-reader gesture pages. Contrast numbers marked *measured* came from a WCAG 2.x relative-luminance script run this session (same formula as `radix-colors.md`). **This page is the standard. stark builds to it and ultron gates on it.**

## The five findings that change a default

1. **"axe is clean" proves almost nothing about WCAG 2.2.** axe-core 4.14.0 has **zero rules** tagged for 1.4.10 Reflow, 1.4.11 Non-text Contrast, 1.4.13 Content on Hover or Focus, 2.4.7 Focus Visible, 2.4.11 Focus Not Obscured or 2.5.7 Dragging Movements (counted from `doc/rule-descriptions.md` at v4.14.0). Its **only** WCAG 2.2 rule is `target-size`, and that section of the rule list says the 2.2 rules "are disabled by default". Deque's own README claims "on average 57% of WCAG issues". The other 43% is what sections 3c to 3e are for.
2. **The recipes' hairline border fails 1.4.11 wherever it is a control's only visible edge.** `--line: rgba(255,255,255,.14)` measures **1.43:1** on `#0B0B12` and 1.51:1 on `#15151F`. `#2A2A38` measures 1.39:1 / 1.27:1. 1.4.11 says input borders "must have a minimum 3:1 contrast ratio with the adjacent colors". Fix: **`#6B6B82`** for any control boundary. It measures 3.78 on `#0B0B12`, 3.47 on `#16161F` and 3.10 on `#211F33`. `slider.md` reached the same hex for its track (3.5:1 on `#14141F`). Keep the hairline only for decoration: card edges and dividers.
3. **The menu's focus highlight fails 1.4.11.** `menu.html` marks the focused item only with a fill, `--w-accent-soft` at 18–20% over `#16161F`. That fill measures **1.35:1** (violet), 1.54 (cyan) and 1.45 (gold) against the surface. 1.4.11 says "the visual focus indicator for a component must have sufficient contrast against the adjacent background". Fix: also draw the 3px inset accent bar the combobox already uses (`box-shadow: inset 3px 0 0 var(--w-accent)`; accent on `#1C1C29` measures 5.54 / 11.22 / 9.13), or a 2px accent outline. The forced-colors outline the menu already has stays as it is.
4. **Four wave-1 rings use bare `:focus-visible`, so there is no author focus ring on iOS 15.0–15.3.** The affected rules: `sheet.html` (`:focus-visible` is its only ring rule), `menu.html` `.btn` (the trigger), `combobox.html` `.worlds button`, and `select.html` `.btn` / `.worlds button`. `platform-css.md`: "`:focus-visible` alone loses the ring on 15.0 to 15.3." The harness cannot catch this. `--floor` patches only the JS `CSS.supports`, not selector parsing (`run.mjs` comment). Fix: the `:focus` + `:focus:not(:focus-visible)` pair (accordion, tabs, tooltip, navigation, slider and toggles already do this), or the `@supports not selector(:focus-visible)` block that dialog, toast and command-palette use.
5. **Use 48px, not 24px, and count it as the 2.5.8 pass.** 2.5.8 asks for 24×24 CSS px. The harness already fails anything under 48, so 2.5.8 is proven for every recipe at the 390px viewport. The axe `target-size` rule is redundant here. Keep it on anyway for pages that never went through the harness.

## 1. The AA contract by pattern

### 1a. The success criteria that bind components

All text is from the WCAG 2.2 Recommendation. Levels come from the same page. **NEW** marks the 2.2 additions; the "What's New" page lists nine new SCs and says "4.1.1 Parsing is obsolete and removed from WCAG 2.2." Kenneth's target is A + AA. AAA appears only as a reference line.

| SC | Level | The normative core (quoted) | What it means for a component |
|---|---|---|---|
| 1.3.1 Info and Relationships | A | "structure, and relationships conveyed through presentation can be programmatically determined" | Roles and relationships: `aria-controls`, `aria-labelledby`, heading > button, `<ol>` of toasts |
| 1.4.1 Use of Color | A | "Color is not used as the only visual means of conveying information" | Selected tab, checked toggle, error field: each needs a shape as well (bar, check, icon, text) |
| 1.4.3 Contrast (Minimum) | AA | "at least 4.5:1 … Large-scale text … at least 3:1"; large = "at least 18 point or 14 point bold" | Text on surfaces and on the accent fill |
| 1.4.4 Resize Text | AA | "up to 200 percent without loss of content or functionality" | Fixed-height rows and clipped labels fail |
| 1.4.10 Reflow | AA | "Vertical scrolling content at a width equivalent to 320 CSS pixels" (= 1280px at 400%) | No horizontal scroll at 320px, except "data tables (not individual cells)", maps, toolbars-in-view |
| 1.4.11 Non-text Contrast | AA | "at least 3:1 against adjacent color(s)" for "Visual information required to identify user interface components and states" | Input borders, focus indicators, toggle off-state, slider track, selected indicator. Ratios are thresholds: "2.999:1 fails". Inactive (disabled) controls are exempt |
| 1.4.12 Text Spacing | AA | line height 1.5×, paragraph spacing 2×, letter 0.12×, word 0.16× the font size, "no loss of content or functionality" | No fixed-height text containers |
| 1.4.13 Content on Hover or Focus | AA | Dismissible, Hoverable, Persistent (verbatim in `tooltip.md`) | Tooltips: Escape closes them without moving focus, the pointer can move onto them, no auto-hide |
| 2.1.1 Keyboard | A | "All functionality … operable through a keyboard interface" | The APG keyboard table in every pattern file |
| 2.1.2 No Keyboard Trap | A | "focus can be moved away from that component using only a keyboard interface" | A modal's Tab loop is legal because Escape exits it. A combobox must never trap focus |
| 2.2.1 Timing Adjustable | A | "Turn off … Adjust … at least ten times … Extend … at least 20 seconds" | Toasts and optimistic-rollback notices (`toast.md`, `feedback-states.md`) |
| 2.4.3 Focus Order | A | "receive focus in an order that preserves meaning and operability" | Overlay content follows its trigger in the DOM; focus returns to the trigger on close |
| 2.4.7 Focus Visible | AA | "a mode of operation where the keyboard focus indicator is visible" | A ring on every control, including on the iOS 15.0 path (finding 4) |
| **2.4.11 Focus Not Obscured (Minimum)** | AA, **NEW** | "the component is not entirely hidden due to author-created content" | Sticky headers and footers, toasts, non-modal sheets. Failure F110; technique C43 `scroll-padding` |
| **2.5.7 Dragging Movements** | AA, **NEW** | "can be achieved by a single pointer without dragging, unless dragging is essential" | Sheet drag, slider thumb, swipe-to-dismiss. `slider.md`: keyboard equivalence "does not automatically meet this success criterion" |
| **2.5.8 Target Size (Minimum)** | AA, **NEW** | "at least 24 by 24 CSS pixels", exceptions Spacing / Equivalent / Inline / User agent control / Essential | Our floor is 48 (CONTRACT, `webview-ui`) |
| 3.2.1 On Focus | A | "does not initiate a change of context" | Automatic tab activation is fine (same view); focus must never navigate |
| **3.2.6 Consistent Help** | A, **NEW** | help mechanisms "occur in the same order relative to other page content" | App shell: a help or contact entry, if any, keeps one slot on every screen. `navigation.md` doesn't cover help yet; this is the rule to add |
| 3.3.1 Error Identification | A | "the item that is in error is identified and the error is described to the user in text" | Form fields in dialogs and sheets; persistent inline error, never a toast alone |
| 3.3.2 Labels or Instructions | A | "Labels or instructions are provided when content requires user input" | A visible `<label>`. A placeholder is not a label |
| **3.3.7 Redundant Entry** | A, **NEW** | previously entered info "is either: auto-populated, or available for the user to select"; "The autocomplete feature of browsers is not considered sufficient" | Multi-step onboarding (Alt. Ego), checkout and diagnostic intake (Auctus portal) |
| **3.3.8 Accessible Authentication (Minimum)** | AA, **NEW** | no cognitive function test "unless that step provides" Alternative / Mechanism / Object Recognition / Personal Content | Login: allow paste and password managers. "A service that requires manual transcription of a verification code is not compliant." "it must be possible for a user to at least paste the code." |
| 4.1.2 Name, Role, Value | A | "the name and role can be programmatically determined; states … can be programmatically set" | Every `aria-expanded` / `-selected` / `-checked` / `-current` the patterns set |
| 4.1.3 Status Messages | AA | "presented to the user by assistive technologies without receiving focus" | Toast announcers, combobox result count, toggletip, feedback status line |
| *2.3.3 Animation from Interactions* | *AAA* | "Motion animation triggered by interaction can be disabled" | Not required at AA. Every recipe honors `prefers-reduced-motion` anyway (CONTRACT) |
| *2.4.13 Focus Appearance* | *AAA* | area ≥ "a 2 CSS pixel thick perimeter", "contrast ratio of at least 3:1 between the same pixels in the focused and unfocused states" | Reference only. A solid 2px outline passes. An outline inset with a negative offset (tabs and accordion at -4px, navigation at -3px) sits further inside, and the Understanding page says an inset indicator "must be thicker" |

### 1b. The matrix

● = this pattern carries real risk on this SC, and the recipe's mechanism is in 1c. ○ = applies with low risk (native element or trivially met). – = does not apply. Columns: Dialog · Sheet · Menu · Tabs · Combobox · Select · Palette · Toast · Accordion · Tooltip · Toggles · Slider · Navigation · Feedback.

| SC | Dlg | Sht | Menu | Tabs | Cbx | Sel | Pal | Tst | Acc | Tip | Tgl | Sld | Nav | Fbk |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.3.1 | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ○ | ○ | ● | ● |
| 1.4.1 | ○ | ○ | ● | ● | ● | ● | ● | ○ | ○ | – | ● | ● | ● | ● |
| 1.4.3 | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ● | ○ | ○ | ● | ○ | ○ | ○ |
| 1.4.10 | ● | ● | ○ | ● | ● | ● | ● | ● | ○ | ● | ○ | ○ | ● | ○ |
| 1.4.11 | ● | ● | ● | ● | ● | ● | ● | ○ | ○ | ○ | ● | ● | ● | ○ |
| 1.4.13 | – | – | – | – | – | – | – | – | – | ● | – | ● | – | – |
| 2.1.1 | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ○ |
| 2.1.2 | ● | ● | ○ | ○ | ● | ○ | ● | ○ | – | – | – | – | ○ | – |
| 2.2.1 | – | – | – | – | – | – | – | ● | – | – | – | – | – | ● |
| 2.4.3 | ● | ● | ● | ● | ○ | ● | ● | ● | ○ | ○ | ○ | ○ | ● | ● |
| 2.4.7 | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ○ |
| **2.4.11** | ○ | ● | ○ | – | ● | ● | ○ | ● | ○ | ● | – | – | ● | ○ |
| **2.5.7** | – | ● | – | – | – | – | – | ● | – | – | ○ | ● | – | – |
| **2.5.8** | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ○ |
| 3.2.1 | – | – | – | ● | ○ | ○ | – | – | – | – | ○ | – | ● | – |
| **3.2.6** | – | – | – | – | – | – | – | – | – | – | – | – | ● | – |
| 3.3.1 / 3.3.2 | ● | ● | – | – | ● | ● | ○ | – | – | – | ○ | ○ | – | ● |
| **3.3.7** | ○ | ○ | – | – | ○ | ○ | – | – | – | – | – | – | ● | ○ |
| **3.3.8** | ○ | ○ | – | – | – | – | – | – | – | – | – | – | – | – |
| 4.1.2 | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |
| 4.1.3 | – | – | ○ | – | ● | ○ | ● | ● | – | ● | – | ○ | ○ | ● |

3.3.7 and 3.3.8 are flow-level, not component-level. They land on the dialog and sheet only when those hold a multi-step form or a login. They are in the release gate (section 5) because Alt. Ego onboarding and the Auctus portal login are where they bite.

### 1c. How each recipe meets its ● cells

| Pattern | The ● SCs and the recipe's mechanism (source file) | Gap / UNVERIFIED |
|---|---|---|
| **Dialog** | 2.1.1/2.1.2: the recipe owns every Tab press, wraps, and Escape closes. 2.4.3: it records the trigger and calls `trigger.focus()` after close, because WebKit restores to `<body>`. 4.1.2: native `showModal()`, or `role=dialog` + `aria-modal` on iOS 15.0–15.3. Alertdialog: `aria-describedby` required, safe button focused. 2.4.7: `@supports not selector(:focus-visible)` fallback (`dialog.md`) | Input border uses `--line` at 1.43:1 (finding 2). VoiceOver scrub on a custom dialog: UNVERIFIED (`dialog.md`) |
| **Sheet** | 2.5.7: the handle is a real 48px `<button>` that toggles half ↔ full; close button and scrim tap are the twins of swipe-down. 2.4.11: `focusin` below a partial snap expands to full (M3's `autoExpandOnRequestChildRectangleOffscreen`). DOM order handle → title → close → body → footer (`sheet.md`) | Ring is bare `:focus-visible` (finding 4). The footer is pinned inside the sheet, and no `scroll-padding-bottom` was found, so a focused field can sit under it (C43 is the fix; device check UNVERIFIED) |
| **Menu** | 2.1.1: APG keyboard table incl. typeahead with a 500ms buffer. 4.1.2: `aria-haspopup`, `aria-expanded`, `menuitemcheckbox` + `aria-checked`, `aria-disabled` items focusable. 2.4.3: Escape and activation return to the trigger. Forced colors: transparent outline turns `Highlight` (`menu.md`) | Focus fill 1.35:1 (finding 3). Trigger ring bare `:focus-visible` (finding 4) |
| **Tabs** | 2.1.1: arrows wrap, Home/End, automatic vs manual activation. 1.4.1: indicator bar plus `Highlight` in forced colors (`tabs.md`: "Selected state by color only … invisible in forced colors"). 3.2.1: no history push on switch. Hidden panels carry `hidden` | App-level destinations must be `<nav>` + `aria-current`, not tabs (`tabs.md`, `navigation.md`) |
| **Combobox** | 4.1.3: one live region, 300ms debounce, cleared on close, announces "no matches". 2.1.1: the APG list-autocomplete table, Alt+↓/↑, IME guard. 2.4.11: popup side chosen from `visualViewport` so the list never opens under the iOS keyboard. Focus ring on `.cb__field:focus-within` (`combobox.md`) | Field border is `--line` (finding 2). VoiceOver iOS + `aria-activedescendant`: UNVERIFIED (`combobox.md` §5) |
| **Select** | Native `<select>` first; custom select-only combobox per APG when native can't do the job. Rings use the `:focus` pair (`select.md`) | Demo `.btn` / `.worlds` rings bare `:focus-visible` |
| **Command palette** | A modal dialog containing an editable combobox (`command-palette.md`): the dialog's 2.1.2 / 2.4.3 rules plus the combobox's 4.1.3 count. `@supports not selector()` ring fallback | Inherits the combobox device UNVERIFIEDs |
| **Toast** | 4.1.3: two persistent, empty-at-load announcers (`role=status`, `role=alert` for errors only); the visible list is not live. 2.2.1: actions also exist somewhere permanent, 2× lifetime when there is an action, pause on hover/focus/hidden page, errors don't time out. Keyboard: F8 to the region, Escape closes the toast (`toast.md`) | 2.4.11: a stack at the bottom can fully cover a focused control on a short phone screen. Reserve `scroll-padding-bottom` while toasts show (C43). Not in the recipe |
| **Accordion** | 4.1.2: `aria-expanded` on the `<button>` inside a heading; state not repeated in the label (no double announce). Collapsed panels are `hidden`, so swipe order skips them. Arrows are an addition: every header stays a Tab stop (`accordion.md`) | Inset ring `outline-offset: -4px` (AAA note only) |
| **Tooltip** | 1.4.13: Escape dismisses without moving focus; hoverable by default; no auto-hide timer. Never opens on touch; icon buttons carry `aria-label` because the tooltip never renders on a phone. Toggletip announces through a pre-existing `role=status` (`tooltip.md`) | `title=""` double-announce with `aria-label`: UNVERIFIED |
| **Toggles** | 1.4.11: off-state outline `#8C8CA3` on `#0B0B12` ≈ 5.8:1 (`toggles.md`). 2.5.8: the input box itself is 48px tall. Native checkbox/radio/switch semantics. Light ring next to a light accent fill | — |
| **Slider** | 2.5.7: tap-on-track for the custom slider; steppers or a number field for native (`slider.md`: keyboard support "does not satisfy WCAG 2.5.7"). 1.4.11: inactive track `#6B6B82` 3.5:1. The value shows on focus through `aria-valuetext` | Whether `appearance:none` on a native range keeps the 2.5.7 UA exception: UNVERIFIED (`slider.md`) |
| **Navigation** | 2.4.3: on a section switch or push, focus goes to the new screen's `<h1 tabindex="-1">`; on a pop, it goes back to the link that pushed. 4.1.2: `aria-current="page"`. Back's accessible name contains its visible text (2.5.3). Hardware back pops one screen. 52-step plan (`navigation.md`) | 3.2.6: no help-slot rule yet; add one if the shell gets a help entry. 2.4.11 against the sticky tab bar: C43 `scroll-padding-bottom` = tab bar height + inset |
| **Feedback states** | 4.1.3: one `role=status` outside the `aria-busy` region. 2.2.1: rollback and error notices are inline and persistent, never a toast (`feedback-states.md`) | — |

## 2. What the harness proves and what it doesn't

`run.mjs` runs each recipe in Playwright Chromium 151 and WebKit 26.5, with and without reduced motion, at **390×844**. `--floor` runs it again with the iOS 15.4+ APIs deleted. `results.json` and `results-floor.json` (2026-10-18) show all 8 wave-1 recipes passing in all 4 runs, both normally and under `--floor`. `mutate.mjs` checks that the plans actually test something: it breaks Escape, focus calls and `aria-*` writes and expects the plan to fail.

| Proves (machine-checked) | SC it covers | Does not prove | Why not / what covers it |
|---|---|---|---|
| The APG keyboard contract in the test plan (open, arrows, Escape, Tab wrap) | 2.1.1, 2.1.2 | Keys the plan doesn't press | `mutate.mjs` checks how much the plan bites; the manual pass covers the rest |
| Focus lands where the plan says (`focused`, `focusWithin`) | 2.4.3 | That a focus **ring is visible** | No expectation type reads outline pixels. Finding 4 slipped through because of this |
| `aria-*` values (`attr`) | 4.1.2 (partly) | The accessible **name** and what a screen reader **says** | No accessibility-tree read. axe's `button-name`, `label` and `aria-*` rules cover part of it (3a); speech needs a device (3d) |
| Visible targets ≥ 48×48 at load and after every interaction | 2.5.8 (beats 24) | Targets that are covered, or measured at another viewport | `webview-ui` `coveredTargets()`; a device |
| No console errors or uncaught exceptions | none directly | Silent failure | n/a |
| Reduced-motion path runs | 2.3.3 (AAA) | That motion is comfortable | Judgment |
| Fallback path runs with APIs deleted (`--floor`) | n/a | **iOS 15 itself**: old-engine bugs, selector parsing, `@supports` blocks | `run.mjs`: "cannot reproduce old-engine bugs". TestFlight on the oldest device (`ios-floor.md`) |
| | | **Contrast** of text, borders and rings | The 3e/4 checks; axe `color-contrast` covers text only |
| | | **Reflow** at 320px and 200% text | The viewport is 390px. 3e |
| | | **Real touch**: swipe, long-press, scroll-vs-tap, hardware back | Clicks are synthetic. Device |
| | | **2.4.11** obscured focus | Nothing measures overlap. 3c step 7 |
| | | **VoiceOver/TalkBack** output and swipe order | Device only (3d) |
| | | Capacitor WKWebView insets, keyboard, frame rate | `webview-ui` rule 5: "on-device unverified" |

**Bottom line:** a harness PASS means the keyboard contract, focus movement, 48px and no-errors all hold in two current engines. It does not mean the page is accessible.

## 3. The testing method

Run the layers in order. Each one catches what the layer before it can't see. Time per new pattern: about 1 minute automated, 10 minutes keyboard, 15 minutes per screen reader, 5 minutes for zoom and forced colors.

### 3a. Automated: axe-core inside the harness (proposed `--axe`)

**axe-core 4.14.0, license MPL-2.0** (registry). The package ships `axe.js` and `axe.min.js` at its root (unpkg file list). The README lists Chrome 42+, Firefox 38+ and Safari 7+, so it runs in both Playwright engines. MPL-2.0 is file-level copyleft: vendoring the unmodified file is fine, and it stays **outside the repo** next to playwright-core, like `PW_ROOT`. Install it once:

```bash
npm i --prefix "$LOCALAPPDATA/jarvis-tools/axe-4.14.0" axe-core@4.14.0 --ignore-scripts
```

What the API gives (doc/API.md, v4.14.0): `runOnly: { type: 'tag', values: [...] }`; the tags `wcag2a`, `wcag2aa`, `wcag21a`, `wcag21aa`, `wcag22aa`, `best-practice`; impacts `minor | moderate | serious | critical`; result arrays `violations`, `passes`, `incomplete` ("needs review") and `inapplicable`; and `resultTypes` to trim payloads. `experimental` rules are off by default. The 2.2 rules are disabled by default too (rule list), so `target-size` is switched on by name.

**Proposed patch for JARVIS to apply to `recipes/run.mjs`.** Not applied here; this file does not edit `run.mjs`. It is opt-in, so the default run doesn't change. It scans at load and after the last step. An optional plan field, `"axeAfter": [stepNumbers]`, adds scans while an overlay is open, which is where most violations live. It fails on serious or critical, prints moderate and minor, and counts `incomplete`.

```js
// ---- 1. near the other flags (after `const FLOOR = flag('--floor');`) ----
const AXE = flag('--axe');
const AXE_ROOT = process.env.AXE_ROOT || path.join(process.env.LOCALAPPDATA || path.join(os.homedir(), 'AppData/Local'),
  'jarvis-tools/axe-4.14.0/node_modules/axe-core');
const AXE_FILE = path.join(AXE_ROOT, 'axe.min.js');
if (AXE && !existsSync(AXE_FILE)) {
  console.error(`axe-core not found at ${AXE_FILE}. npm i --prefix <dir> axe-core@4.14.0, or set AXE_ROOT.`);
  process.exit(2);
}
const AXE_VERSION = AXE ? JSON.parse(readFileSync(path.join(AXE_ROOT, 'package.json'), 'utf8')).version : null;

// ---- 2. a scan helper (next to smallTargets) ----
async function axeScan(page, when) {
  if (!(await page.evaluate(() => typeof window.axe === 'object'))) await page.addScriptTag({ path: AXE_FILE });
  const r = await page.evaluate(async () => {
    const res = await window.axe.run(document, {
      runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] },
      rules: { 'target-size': { enabled: true } },       // 2.2 rules are disabled by default (rule-descriptions.md)
      resultTypes: ['violations', 'incomplete'],
    });
    const pick = (v) => ({ id: v.id, impact: v.impact, nodes: v.nodes.slice(0, 3).map((n) => n.target.join(' ')) });
    return { violations: res.violations.map(pick), incomplete: res.incomplete.length };
  });
  return {
    when,
    blocking: r.violations.filter((v) => v.impact === 'serious' || v.impact === 'critical'),
    advisory: r.violations.filter((v) => v.impact !== 'serious' && v.impact !== 'critical'),
    incomplete: r.incomplete,
  };
}

// ---- 3. in runOne(): the result object gains `axe: []` ----
//   const res = { ok: false, step: null, why: null, errors, small: [], axe: [] };
// after the load-time smallTargets() call:
//   if (AXE) res.axe.push(await axeScan(page, 'load'));
// inside the step loop, after the smallTargets() line:
//   if (AXE && (plan.axeAfter || []).includes(i + 1)) res.axe.push(await axeScan(page, `after step ${i + 1}`));
// after the loop (before computing ok):
//   if (AXE && !res.why) res.axe.push(await axeScan(page, 'end'));
// ok gains one clause:
//   res.ok = !res.why && errors.length === 0 && res.small.length === 0
//            && !res.axe.some((s) => s.blocking.length);

// ---- 4. reporting, inside the `for (const [k, r] of bad)` loop ----
//   for (const s of r.axe || []) if (s.blocking.length)
//     console.log(`        ${k} axe@${s.when}: ${s.blocking.map((v) => `${v.id}(${v.impact}) ${v.nodes[0] || ''}`).join(' | ')}`);
// and once per recipe, passing or not, so advisories stay visible:
//   const adv = Object.values(runs).flatMap((r) => (r.axe || []).flatMap((s) => s.advisory.map((v) => v.id)));
//   if (adv.length) console.log(`        axe advisory: ${[...new Set(adv)].join(', ')}`);
// header line: append `${AXE ? ` · axe-core ${AXE_VERSION}` : ''}`
// results.floorShim sits next to: results.axe = AXE_VERSION;
```

Notes for whoever applies it:
- **Run `--axe` once per engine and mode.** The four-run loop already does this. WebKit and Chromium compute styles differently, so `color-contrast` can differ between them.
- **Expect `incomplete` on `color-contrast`** in these recipes. Dark surfaces under translucent layers (scrims, `--w-accent-soft` fills, backdrop blur) are the case axe flags as "could not be certain". `incomplete` is reported, never failed. Check those pairs with the script from `radix-colors.md`.
- **Whether `runOnly` by tag alone enables a disabled-by-default rule is UNVERIFIED** (the API page doesn't say). That is why the patch also enables `target-size` by name.
- `region` (content outside landmarks) is `best-practice`, not WCAG, so it is excluded. A recipe page is a demo, not an app shell.
- Add `"axeAfter"` to each plan at the step where the overlay is open (dialog after `{"expect":"visible","el":"surface"}`, menu after open, combobox after typing). CONTRACT's step vocabulary is untouched: `axeAfter` is a plan field, not a step.

### 3b. The recipe harness

`node .claude/skills/ui-libraries/recipes/run.mjs` → then the same with `--floor` → then `node .claude/skills/ui-libraries/recipes/mutate.mjs`. All three green is the minimum for a recipe. With the patch: `run.mjs --axe` and `run.mjs --floor --axe`.

### 3c. The 10-minute manual keyboard pass

Use desktop Chrome **and** Safari. WebKit doesn't focus buttons on click, and with default settings Safari's Tab skips buttons (`dialog.md`: preference-dependent, UNVERIFIED). Keep the mouse out of reach.

1. **(1 min) Tab from the address bar to the end of the page.** Every stop shows a ring you can find in under a second (2.4.7). The order matches reading order (2.4.3). No stop lands on something invisible (a `hidden` panel, an off-canvas sheet).
2. **(1 min) Each trigger: Enter, then Space.** Space activates on keyup (CONTRACT). Make sure a Space that opens a menu doesn't also select the first item.
3. **(2 min) Inside each widget, run its APG table** from the pattern file: arrows, Home/End, typeahead, Escape. Escape closes **only the top layer** (CONTRACT).
4. **(1 min) Close every overlay and check where focus went.** It must be back on the trigger, not `<body>`. In Safari, `document.activeElement` in the console is the truth.
5. **(1 min) Trap check (2.1.2).** In a modal, 20 Tabs never leave it, and Escape always gets you out. In a non-modal (menu, combobox, toast region), Tab leaves.
6. **(1 min) Ring contrast.** Screenshot one focused control per surface. The ring against its adjacent color must be ≥ 3:1 (1.4.11). Read the colors from the stylesheet, not the screenshot: the Understanding page says anti-aliasing makes thin lines look fainter.
7. **(2 min) Focus not obscured (2.4.11).** Shrink the window to 390×600. Tab through everything under the sticky header, the tab bar, a toast stack and a half-height sheet. No focused control may be **entirely** hidden. Partly hidden passes at AA. The fix is C43 `scroll-padding-top/bottom` equal to the sticky element's height.
8. **(1 min) Hover content (1.4.13).** Hover a tooltip, move onto it, press Escape. It closes, the pointer hasn't moved, and it never auto-hid.

### 3d. VoiceOver (iOS) and TalkBack (Android) scripts

Run these on the Capacitor build, not in mobile Safari or Chrome. The WebView is the shipped engine. Gestures below come from Apple's "Use VoiceOver gestures on iPhone" and Google's "Use TalkBack gestures" (TalkBack 9.1+ table). **The exact spoken strings are UNVERIFIED.** They vary by OS version and language. "Hear" lists the parts that must be present (name, role, state), not a transcript.

**Gestures**

| Action | VoiceOver (iOS) | TalkBack (Android, 9.1+) |
|---|---|---|
| Next / previous item | swipe right / swipe left | swipe right / swipe left |
| Activate | double tap | double-tap |
| Long press | triple tap | double-tap and hold |
| Read all from top / from here | two-finger swipe up / two-finger swipe down | "Read from next": 2-finger triple tap |
| Pause speech | two-finger tap | 2-finger tap |
| Scroll down one page | three-finger swipe up | 2-finger swipe up or down |
| Dismiss / back | two-finger scrub ("making a 'z'"), "Dismiss an alert or return to the previous screen" | Back: swipe down then left (or, with gesture navigation, 2-finger swipe from the left or right edge) |
| Navigate by element type | rotor: two-finger rotation, then swipe up / down | reading controls: swipe up then down (or 3-finger swipe down), then swipe up / down |
| Adjust a slider | swipe up / down (with the item selected) | "Up, or right then left" to move up |
| TalkBack menu | n/a | swipe down then right, or 3-finger tap |

Turning VoiceOver on (Settings › Accessibility › VoiceOver, or the Accessibility Shortcut) and TalkBack on: UNVERIFIED (not on the fetched pages).

**Per-pattern script.** Do each step on both screen readers. "Hear" should include the listed parts.

| Pattern | Do | Hear / check |
|---|---|---|
| Dialog | swipe to the trigger, double tap | trigger name + "button" (plus popup info if `aria-haspopup`); on open, focus inside: the dialog title, then its role |
| | swipe right through the panel | title → description → controls in DOM order; **swiping never reaches the page behind** (iOS 15.0–15.3 path: `aria-hidden` siblings) |
| | VO: two-finger scrub / TB: back gesture | the dialog closes, focus returns to the trigger. **UNVERIFIED** whether the scrub reaches a custom dialog's Escape path (`dialog.md`). If it doesn't, the visible close button is the only exit, and that is enough |
| Sheet | open; first stop | the handle: "Sheet at half height. Expand to full" + button |
| | double tap the handle | name updates to the new snap |
| | swipe to a control below the fold | the sheet expands to full (`focusin` rule) |
| | find the close button by swiping | reachable without a drag gesture (2.5.7) |
| Menu | swipe to the menu button, double tap | name + button + collapsed/expanded |
| | swipe right | the items follow in DOM order; Archive reads as dimmed (`aria-disabled`); Pin reads its checked state |
| | double tap an item | runs and closes; the status line announces what ran; focus is back on the trigger |
| Tabs | swipe across the tabs | each tab: name + tab + position ("1 of 3": UNVERIFIED wording) + selected on the current one |
| | double tap another tab, swipe right | the new panel is next; the old panel is **not** in swipe order (`hidden`) |
| Combobox / Select / Palette | double tap the input, type 2 letters | after about 300ms the result count is announced once, not per keystroke |
| | swipe right | options follow the input directly (popup is the next sibling); the selected value reads as selected |
| | double tap an option | the input value updates; the keyboard stays up. VoiceOver + `aria-activedescendant`: **UNVERIFIED**, the main device risk in this atlas (`combobox.md`) |
| Toast | trigger an action that toasts | announced without focus moving (4.1.3); an error toast interrupts (`role=alert`), success doesn't |
| | swipe to the end of the page | the region is last; one stop per toast, then Undo, then Dismiss notification |
| | wait past the timeout | the Undo still exists somewhere permanent (2.2.1) |
| Accordion | swipe to a header | heading level + name + button + collapsed; state said **once** |
| | double tap, swipe right | panel content follows; collapsed panels are skipped |
| Tooltip / toggletip | swipe to an icon button | its `aria-label` (the tooltip never renders on touch); the description from static `aria-describedby` |
| | double tap the toggletip "i" | the bubble text is announced through `role=status`; the next swipe lands on the bubble |
| Toggles | swipe to a switch, double tap | name + switch/checkbox role + on/off; the new state is announced |
| Slider | swipe to the thumb; VO swipe up/down, TB "up, or right then left" | the `aria-valuetext` string (value with its unit), not a bare number; each step announced |
| Navigation | double tap a tab bar item | the new screen's heading is read first (focus moves to `h1`); the current item reads as current (`aria-current`) |
| | the back gesture | pops exactly one screen; never exits the app from a root tab |
| Feedback | trigger a load | "Loading…" once, then the result count; no re-read of the whole busy region |

### 3e. Forced colors, 200% text, 320px reflow, text spacing

- **Forced colors.** Windows contrast themes, in Chrome or Edge. Playwright can emulate the media query: `page.emulateMedia({ forcedColors: 'active' })` (`forcedColors` is in the 1.62.1 typings; WebKit support UNVERIFIED). iOS has no forced-colors mode (`platform-css.md`, UNVERIFIED), so this protects desktop users of the Next.js surfaces. Check: every control has a visible edge (transparent borders become visible), focus is `Highlight`, and selected/checked state still shows. `box-shadow` rings and tint-only states vanish (`platform-css.md`). In the menu, the combobox's active option, and anywhere else state is a shadow or tint, the outline in the `forced-colors` block is what carries it.
- **`prefers-contrast: more`** (iOS 14.1+, `platform-css.md`): raise `--line` opacity and set `--muted` to `--text`. Alt. Ego can ship this today.
- **200% text (1.4.4).** Browser zoom 200% at 1280px wide, and on iOS the largest Dynamic Type size if the app maps it. Nothing clipped, overlapping or cut by a fixed height.
- **320px reflow (1.4.10).** Set the viewport to 320 wide (DevTools, or Playwright `viewport: { width: 320, height: 640 }`). Pass = `document.documentElement.scrollWidth <= innerWidth`, and every pattern still opens, operates and closes. Exempt: the "data tables (not individual cells)" parts of Wall Street OS / PropSignal grids. They may scroll in 2D, but only that region. A one-line probe JARVIS can add next to the axe scan: `await page.setViewportSize({ width: 320, height: 640 }); const over = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);` fail if `over > 0`.
- **Text spacing (1.4.12).** Inject `* { line-height: 1.5 !important; letter-spacing: .12em !important; word-spacing: .16em !important } p { margin-bottom: 2em !important }`. Nothing clips.
- **Viewport meta.** Every recipe uses `width=device-width, initial-scale=1, viewport-fit=cover`, with no `user-scalable=no` and no `maximum-scale` (grep, 2026-10-18). Keep it that way. axe's `meta-viewport` rule fails anything that blocks zoom.

## 4. Contrast rules

**WCAG 2 ratios are the conformance math.** Text 4.5:1; large text (18pt, or 14pt bold) 3:1 (1.4.3); UI component boundaries, states and focus indicators 3:1 against adjacent colors (1.4.11). Don't round: 2.999 fails. Inactive controls are exempt from both. Measure from the stylesheet colors. For alpha, composite over the real backdrop first (`radix-colors.md`: "Alpha contrast is not fixed").

**The world accents (measured; matches `radix-colors.md`).** All three are light, so text on an accent fill is dark.

| Accent | `#0B0B12` text on the accent | white on the accent | accent as ring/text on `#0B0B12` | on `#16161F` | on `#1C1C29` |
|---|---|---|---|---|---|
| Astra `#9D7FFF` | **6.46** (AA, below AAA 7) | **3.04, fails 4.5** | 6.46 | 5.92 | 5.54 |
| Higher-Self `#6FE2FF` | **13.07** | 1.50, fails | 13.07 | 11.98 | 11.22 |
| Brotherhood `#E8B84B` | **10.64** | 1.84, fails | 10.64 | 9.75 | 9.13 |

So `--on-accent` is `#0B0B12` in every world. Never use white on an accent button. A 2px accent outline clears 1.4.11 against every recipe surface in all three worlds.

**Recipe tokens (measured).**

| Pair | Ratio | Verdict |
|---|---|---|
| `--text #ECECF4` on `#0B0B12` / `#16161F` | 16.69 / 15.29 | AAA |
| `--muted #A3A3B8` on `#0B0B12` / `#16161F` / `#1C1C29` | 7.93 / 7.26 / 6.80 | AA body text, fine |
| `--line rgba(255,255,255,.14)` on `#0B0B12` / `#15151F` | 1.43 / 1.51 | **decoration only**; fails as a control edge |
| `#2A2A38` on `#0B0B12` / `#16161F` | 1.39 / 1.27 | decoration only |
| `--w-accent-soft` (18–20%) over `#16161F` vs `#16161F` | 1.35 / 1.54 / 1.45 | **fails as a focus or selected indicator alone**; text on it is fine (11.31 / 9.93 / 10.54) |
| `#6B6B82` (proposed `--edge`) on `#0B0B12` / `#16161F` / `#211F33` | 3.78 / 3.47 / 3.10 | passes 1.4.11 on all three surfaces |
| `rgba(255,255,255,.36)` (alpha alternative) over `#0B0B12` / `#211F33` | 3.28 / 3.29 | passes; re-measure over any other backdrop |

**Radix step 8 for borders.** On the generated world scales, step 7 measures 2.5–2.7:1 and step 8 3.5–3.8:1 against n-1, so "only step 8 meets the 3:1 non-text bar for an input border or focus ring; use step 8 (or 9) for focus, not 7" (`radix-colors.md`). Steps 11 and 12 clear 7:1 everywhere; the weakest pairing is Astra step 11 on n-2 at 9.19.

**Stripe's distance rule, as a test.** Stripe levels its scales in CIELAB so that "any two colors at least five levels apart are sufficient for small text, and at least four levels apart for icons and large text" (`stripe.md`, from the accessible-color-systems post). Use it as a unit test on any generated scale: every pair 5+ steps apart must clear 4.5:1, and every pair 4+ apart 3:1. One failing pair means the scale isn't leveled. Don't quote Stripe L* values; the post gives none.

**APCA is informational only.** Radix guarantees steps 11/12 reach "Lc 60 and Lc 90 APCA" on step 2 (`radix-colors.md`). That is a design-quality signal. WCAG 2.2, the Recommendation in force, contains no APCA term (0 mentions, grep of the TR this session), and axe's `color-contrast` checks "WCAG 2 AA minimum contrast ratio thresholds". Conformance claims and the release gate use the 2.x ratios. APCA was not run on our scales.

## 5. The release gate

stark runs it before handing off; ultron re-runs the ✱ items as the gate. A UI ships only with every box ticked or a named exception in the PR. Device items left undone are written as **on-device unverified**, never as passed (`webview-ui` rule 5).

1. ✱ `run.mjs` + `run.mjs --floor` green on every touched recipe or component page; `mutate.mjs` shows no surviving mutant on touched plans.
2. ✱ axe (`--axe`, or the axe DevTools extension on a real page): **zero serious/critical** for `wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa` + `target-size`. Every `incomplete` contrast item measured by script.
3. ✱ Focus rings: no ring rule written with bare `:focus-visible` (grep `focus-visible\s*\{` and check for the `:focus` pair or the `@supports not selector()` block). Ring ≥ 3:1 against the adjacent color. Rings are `outline`, not `box-shadow`.
4. ✱ Control edges and state indicators ≥ 3:1 (`--edge #6B6B82` or Radix step 8); the hairline is decoration only. Text ≥ 4.5:1; nothing white on a world accent.
5. ✱ Every drag has a single-pointer twin (2.5.7); every target ≥ 48px (2.5.8 and the floor); every timed message has a permanent twin and errors never time out (2.2.1).
6. Manual keyboard pass 3c, including step 7 (2.4.11 against sticky bars, toasts, half sheets: `scroll-padding` set).
7. 320px reflow, 200% text and text-spacing checks pass (3e); forced colors checked on the Next.js surfaces.
8. Flows: no re-asked data in a multi-step flow (3.3.7: auto-populated or selectable; browser autofill doesn't count). Login allows paste and password managers, OTP fields accept paste (`autocomplete="one-time-code"`: iOS 12+ fills it, but Android WebView doesn't autofill it, so "treat paste as the path", `platform-forms-input.md`), and there's no puzzle without an alternative (3.3.8). Help sits in the same slot on every screen (3.2.6).
9. VoiceOver (iOS) + TalkBack (Android) script 3d run on a device build for every touched pattern, or the PR says **on-device unverified** for each one. Alt. Ego beta: required, not optional, for dialog, sheet, combobox/select and navigation.

## Sources

Fetched this session:
- https://www.w3.org/TR/WCAG22/ (W3C Recommendation 12 December 2024; SC texts for 1.3.1, 1.3.5, 1.4.1, 1.4.3, 1.4.4, 1.4.12, 1.4.13, 2.1.1, 2.1.2, 2.2.1, 2.2.2, 2.3.3, 2.4.3, 2.4.7, 2.5.7, 2.5.8, 3.2.1, 3.2.6, 3.3.1, 3.3.2, 4.1.2, 4.1.3; "large scale" definition; no APCA mention)
- https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/
- https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html
- https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html
- https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
- https://www.w3.org/WAI/WCAG22/Understanding/reflow.html
- https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html
- https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html
- https://registry.npmjs.org/axe-core/latest (4.14.0, MPL-2.0, main `axe.js`)
- https://unpkg.com/axe-core@4.14.0/?meta (root files: `axe.js`, `axe.min.js`, `axe.d.ts`, LICENSE)
- https://github.com/dequelabs/axe-core (57% claim, supported browsers, license)
- https://raw.githubusercontent.com/dequelabs/axe-core/develop/doc/API.md (tags, runOnly, impacts, result arrays, resultTypes)
- https://raw.githubusercontent.com/dequelabs/axe-core/v4.14.0/doc/rule-descriptions.md (rule list and tags; WCAG 2.2 rules disabled by default)
- https://support.apple.com/guide/iphone/use-voiceover-gestures-iph3e2e2281/ios
- https://support.google.com/accessibility/android/answer/6151827

Repo files: `areas/learning/ui-libraries/CONTRACT.md`; `recipes/run.mjs`, `recipes/mutate.mjs`, `recipes/results.json`, `recipes/results-floor.json`, `recipes/*.html` (focus, color and viewport rules grepped 2026-10-18); `patterns/{dialog,sheet,menu,tabs,combobox,select,command-palette,toast,accordion,tooltip,toggles,slider,navigation,feedback-states}.md`; `references/{react-aria,platform-css,radix-colors,stripe}.md`; `systems/ios-floor.md`; `.claude/skills/webview-ui/SKILL.md`; playwright-core 1.62.1 `types/types.d.ts` (`forcedColors`).
