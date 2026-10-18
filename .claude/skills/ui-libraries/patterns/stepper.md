# Pattern: Stepper / multi-step form (wizard, progressive intake)

> Verified 2026-10-18 · APG: none. There is no APG stepper or wizard pattern; the contract is assembled from the W3C WAI tutorial "Multi-page Forms", WCAG 2.2 SC 3.3.7 Redundant Entry, the GOV.UK Design System (question pages, error summary) and the Zag Steps source · recipe: recipes/stepper.html (harness status filled in by JARVIS)

This is the UI of Alt. Ego's core funnel: a ~25-minute identity intake where the board's open risk is "will people finish it at all?" Every choice below is made for **completion and honest progress**, not decoration. The rules this file builds on: **one model owns the answers (Back never loses one), the current step is the only thing validated, progress is a count you can check, and the draft saves itself after every change.**

## Pick the right pattern

| You are building | Pattern | Why | Neighbour it's confused with |
|---|---|---|---|
| Long linear intake, answers build on each other, phone-first (the Alt. Ego test) | **Stepper, one question per screen** | GOV.UK: "Asking just one question per question page helps users understand what you're asking them to do" (question-pages pattern). One heading, one decision, one Continue | A long scrolling form: fine on desktop for ≤ ~8 fields, a wall on a phone |
| 3+ linear stages of related fields (checkout: shipping, payment) | **Stepper, one group per screen** | W3C: "Split the form up according to its logical groups of controls" | Tabs: tabs are siblings in any order; a stepper is ordered and gated |
| Steps in any order, all optional, user picks | **Tabs or a sectioned settings page** | Carbon: don't use a progress indicator "for steps that can be completed in any order" | Stepper with clickable steps |
| Number of steps depends on answers (branching) | **Stepper with sections, count sections not questions** | Carbon: don't use a progress indicator "when the step count changes based on conditional logic"; GOV.UK: "Only include the total number of questions if you can do so reliably" | A percentage bar that jumps backwards |
| ≤ 7–8 fields total | **One form, no stepper** | Baymard's ideal checkout is 7–8 form fields (12–14 elements); splitting that many into steps adds taps for nothing | — |
| A product tour / coachmarks | **Tour** (Zag `tour`), not a stepper | No input, nothing to validate | — |

Decision for the Alt. Ego intake: **one question per screen, grouped into named sections**, with the progress counted in sections and the position inside the current section ("Section 2 of 5 · question 3 of 8"). A 25-minute test is roughly 60–120 questions (estimate, not measured); a single 1-of-100 counter is honest but crushing, and a percentage cannot survive branching.

## The contract

There is no APG pattern, so the contract comes from four sources.

**Markup and states.**

| Element | Markup | Rule | Source |
|---|---|---|---|
| Progress | `<ol aria-label="Intake progress">`, one `<li>` per step | ordered list; visually hidden "Completed: " / "Current: " prefix on each item | W3C multi-page forms tutorial (its code sample uses `<ol class="timeline">` with `<span class="visuallyhidden">Completed: </span>`) |
| Current step | `aria-current="step"` on the current `<li>` | the tutorial uses hidden text only; `step` is one of `aria-current`'s values (MDN, cited in `patterns/navigation.md`) and Zag puts it on the active item too. We use both: hidden text for every AT, `aria-current` for tests and styling | W3C tutorial; Zag `steps.connect.ts` |
| Not | `role="tablist"` / `tab` / `tabpanel` | a wizard is not tabs: arrow keys between steps, "tab 2 of 4" and `aria-selected` promise free movement the linear gate takes away | `patterns/navigation.md` rule; disagreement with Zag below |
| Not (as the only signal) | `role="progressbar"` with `aria-valuenow` | a percent is read only when focused or reached; under branching it moves backwards or stalls; Villar et al. (below) show the bar itself can raise drop-off. Fine as decoration (`aria-hidden`) | Villar 2013; W3C notes the `<progress>` element's OS animation can fail 2.2.2 |
| Page title | `Step 2 of 4: Strongest pull · Intake · Alt. Ego`; on error, `Error: ` first | progress "should precede other information provided in the title" | W3C tutorial; GOV.UK error summary ("Add 'Error:' to the start of the `<title>`") |
| Step heading | the question is the `<h1 tabindex="-1">`, with "Step 2 of 4" inside it | GOV.UK: set the label/legend as the page heading so "users of screen readers will only hear the contents once"; W3C shows `<h1>Shipping Address (Step 2 of 4)</h1>` | GOV.UK question pages; W3C |
| Single question, text | `<h1><span class="cap">Step 1 of 4</span><label for="f-name">…</label></h1>` | the label is the heading; the input's name is just the question | GOV.UK |
| Single choice | native `<input type="radio">` in a `<fieldset aria-labelledby="q-id">` (q-id = the question span inside the `<h1>`) | native arrow keys and "1 of 4" for free; no roving-tabindex code | `patterns/toggles.md` territory; native |
| 1–5 scale | five native radios; the endpoints' meanings in visually hidden text on 1 and 5 | a scale is a single choice, not a slider: a slider has a default value, which is a fabricated answer | — |
| Optional step | "Optional" in the heading caption + a "Skip this question" button | W3C: "highlight optional steps in the main heading of the web page and provide an option to skip" | W3C tutorial |
| Error summary | container `tabindex="-1"` at the top of `main`, **focused**; `role="alert"` on an inner element; heading "There is a problem"; one link per error, to the field (radios: the first option) | GOV.UK moved `role="alert"` inside the root in govuk-frontend v4.4.0 "to fix a JAWS reading issue"; summary wording = inline message wording | GOV.UK error summary |
| Inline error | above the field, `Error: ` prefix (hidden), referenced first in `aria-describedby`; `aria-invalid="true"` on a text field | show both summary and inline message | GOV.UK; `platform-forms-input.md` recipe 1 |
| Review step | `<dl>` of answers, each with an Edit button (`Edit<span class="vh"> name</span>`: visible text stays inside the name, WCAG 2.5.3) | W3C: "provide a link to steps already completed, so the user can review them" | W3C tutorial |

**Keyboard and pointer.** Tab order inside a step: heading (programmatic only) → field(s) → Back → Continue. Enter in a text field submits the step (one `<form>`, Continue is its only `type="submit"`, `enterkeyhint="next"`). Arrow keys move inside a radio group (native). Escape closes only an open inline confirm. Steps in the progress list are **not** focusable: the jump path is the review step's Edit buttons.

**Focus on every change.**

| Change | Focus goes to | Why |
|---|---|---|
| Continue succeeds / Back / hardware back | the new step's `<h1>` | announces "Step 3 of 4, Optional, How much energy…" as one string; next Tab lands on the field |
| Continue fails | the error summary | GOV.UK: "Move keyboard focus to the summary"; the `role="alert"` inner element covers AT that ignores focus on a div |
| Error link | the field (text) or the first radio | GOV.UK link targets; the link `preventDefault()`s so the hash never changes (the router owns history) |
| Edit (from review) | the edited step's `<h1>` | — |
| Save and return / Cancel (edit mode) | **the Edit button that opened the step** | same rule as a pop in `navigation.md`: resume where you left the list |
| Submit | the done screen's `<h1>` | — |

**Validation timing.** Validate the **current step only, when Continue is pressed**. While typing, an error may only be **cleared**, never raised. Carbon's guidance is to "Validate inline when a field loses focus"; we deliberately don't on a phone, because blur fires when the keyboard closes, when Back is tapped and when the app backgrounds, so blur validation shows errors for answers the user never claimed to have finished. GOV.UK's own timing guidance lives on its validation pattern page, not fetched (UNVERIFIED).

**Back never loses an answer (WCAG 2.2 SC 3.3.7 Redundant Entry, Level A).** Information previously entered "in the same process" must be "auto-populated, or available for the user to select", with exceptions only when re-entry is essential, needed for security, or the old value "is no longer valid". Browser autocomplete does **not** count ("the website must supply the data"), and the SC does **not** require storing between sessions. So: Back restores every field from the model, the review shows every answer, later steps *show* earlier answers instead of re-asking (the recipe echoes the name on step 2 — that is technique G221, "Provide data from a previous step in a process"), and partial input on a step you leave with Back is kept, not discarded.

**The back ladder** (Android hardware back, browser back, on-screen Back; reused from `patterns/navigation.md`):

1. close the topmost layer (here: the "erase answers?" inline confirm);
2. in edit mode, **cancel the edit** (restore the value the review showed) and return to review;
3. go to the previous step;
4. at step 1 (or the done screen), leave: `App.minimizeApp()` on Android, not `exitApp()`.

History mirrors the model exactly as in `navigation.md`: entries above the base = the step index (+1 while editing), so browser back and hardware back agree.

**Where the sources are silent.** None of the fetched sources says what Back should do in edit mode, what focus does on return to review, or whether a stepper's progress items should be links. The tables above are this file's choices with their reasons. GOV.UK says "Always include a Back link component at the top of question pages" and "do not break the browser back button"; we put Back next to Continue instead (thumb reach on a 390px phone), and keep the browser button working through the mirror.

## Progress honesty (the decision that matters most for a 25-minute test)

| Indicator | Honest when | Lies when | Verdict for Alt. Ego |
|---|---|---|---|
| "Step X of N" | N is fixed | N changes with answers | **Use at the section level**: "Section 2 of 5" never changes, even with branching inside a section |
| "Question X of Y" inside the current section | Y is fixed for the section | branching inside the section | use, but compute Y after the section's branch point, or drop it |
| Percentage bar | every respondent sees the same questions | branching; slow sections late | decoration only (`aria-hidden`), driven by **answered sections**, never by time |
| "About N minutes left" | N comes from your **measured** median per section | it's a guess, or the slow section is last | show only after instrumenting real completions; until then, say the total once on the first screen ("about 25 minutes; saves as you go") |
| No indicator | the form is short | — | GOV.UK: "Start by testing your form without a progress indicator to see if it's simple enough that users do not need one". Not an option at 25 minutes |

**The evidence.** Villar, Callegaro & Yang (2013), *Social Science Computer Review* 31(6):744–762, meta-analysis of **32 randomized experiments** on web-survey drop-off: a **constant-speed** progress indicator did **not significantly reduce** drop-off; **fast-to-slow** indicators **reduced** drop-off; **slow-to-fast** indicators **increased** it; and where a small incentive was promised, a constant indicator **increased** drop-off. Read from the City Research Online abstract page (full paper not fetched).

**What we do with it.** Do not fake a fast-to-slow bar; a lying bar is discovered by minute 10 and costs trust in the reading itself (the Co-Star lesson: specificity from opaque process reads as manipulation, `co-star.md`). Get the honest version of fast-to-slow by **ordering**: put the short, easy, high-signal sections first, so a truthful indicator moves fast early. **Never** put the longest or hardest section first (slow-to-fast is the measured worst case). Name each section by what it unlocks ("Your rhythms: how your energy moves through a week"), the Co-Star rule that the data ask is framed as the input the reading needs (`co-star.md` §5).

## Numbers canon

| Quantity | Value found | Source | We use | Reason |
|---|---|---|---|---|
| Interactive target | ≥ 48×48 | CONTRACT; `docs/mobile-shipping-rules.md` R7 via `navigation.md` | Back / Continue 48px tall; options 56px; scale points ≥ 65×72 at 390px | five points across 358px leaves 65px each |
| Text field | 16px font minimum (iOS focus zoom) | `platform-forms-input.md` §13 (itself UNVERIFIED, a standing rule) | 18px text, 52px tall | readable from arm's length; the rule is met with margin |
| Field boundary contrast | 3:1 (WCAG 1.4.11) | harness `fieldContrast` | `#8A8AA0` on `#0B0B12` ≈ 5.6:1 (arithmetic) | — |
| Steps before a progress indicator is worth it | ≥ 3 | Carbon usage | 4 in the demo, 5–6 sections in the real intake | — |
| Step label length | 1–2 words, verb + noun where possible | Carbon usage | 1 word in the 4-dot list ("Name", "Pull") | four labels across 358px |
| Checkout form fields | average 14.88 fields (23.48 elements); ideal 7–8 fields (12–14 elements) | Baymard cart-abandonment page | under ~8 fields: no stepper | — |
| Abandonment for "too long / complicated checkout" | 17% of US shoppers (of non-browsing abandoners) | Baymard | — | context: length alone is a named top reason |
| Progress-indicator effect | 32 experiments; constant = n.s.; fast-to-slow helps; slow-to-fast hurts | Villar et al. 2013 | order sections short-first | see above |
| Deferred sign-up | "about a 20% increase in DAUs" from moving sign-up "back a few steps"; later wall tuning +8.2% DAU | `duolingo.md` (First Round; company-reported, no method) | account creation **after** the intake, at the reading | test it; don't assume the lift |
| Step entry transition | — | — | 220ms forward / 200ms back, ±16px x + fade from .3, M3 standard `cubic-bezier(0.2,0,0,1)` (`material-3.md`) | CONTRACT caps at 300ms; reduced motion: none |
| Progress fill | — | — | 240ms `transform: scaleX()` | transform, not width: no layout |
| Milestone note | Duolingo durations unpublished (`duolingo.md`) | — | 280ms pop, shown once at halfway and at review, text only | momentum without a modal |
| Zag Steps | `@zag-js/steps` **1.46.0, MIT**, deps: core/types/utils/anatomy/dom-query 1.46.0 | npm registry | not adopted for the intake | semantics, below |
| Storage write | — | — | after every `input` / `change` | a WebView killed in the background loses nothing but the keystroke in flight |

## How the best libraries do it

| Source | Markup / semantics | Gating | Progress | Gets right | We disagree on |
|---|---|---|---|---|---|
| **Zag Steps** (`steps.connect.ts`, 1.46.0) | list `role="tablist"` with `aria-owns`; triggers `role="tab"` + `aria-selected` + `aria-controls`; content `role="tabpanel"`; item `aria-current="step"`; indicator `aria-hidden`; Next/Prev use native `disabled` | `linear`: trigger clicks ignored, only the active trigger tabbable; `isStepValid(i)` / `isStepSkippable(i)` exposed (valid by default, not skippable by default) but **the connect file does not block navigation on them** | `role="progressbar"`, `aria-valuenow` = percent, `aria-valuetext` "N% complete"; `--percent` CSS var on root | complete anatomy; `data-complete/current/incomplete` styling hooks; skippable as a first-class flag | the tablist semantics for a linear flow; percent as the a11y signal |
| **Mantine Stepper** (`mantine.dev/core/stepper`) | each `Stepper.Step` renders a **button**; steps without a label need `aria-label`; named ARIA roles not documented on the page | `allowNextStepsSelect={false}` globally; per-step `allowStepSelect`; the docs' example tracks `highestStepVisited` and allows `highestStepVisited >= step` | icons + labels; `loading` per step; `Stepper.Completed` after the last step | the **highest-visited** rule: you may jump back to anything you've reached, never ahead | clickable step headers on a phone: 4+ more targets in the header, and a second jump path beside review |
| **Carbon progress indicator** (usage page) | states completed / current / not started / error / disabled; disabled steps "aren't focusable or read by screen readers"; arrow keys between steps | "non-interactive by default and only shows progress"; an interactive option exists | dots + lines, vertical preferred ("easier to read") | ≥ 3 steps; not for any-order or conditional step counts; validate before moving on; "Numbering steps makes progress clearer" | validate on blur (we validate on Continue) |
| **W3C WAI tutorial** | `<ol>` + hidden "Completed:" / "Current:"; links to completed steps | — | title first, then heading; `<progress>` when the count depends on input ("Step 1 of circa 7") | the title/heading/list trio; "Make it easy to recognize and to skip optional stages"; "If possible, don't set a time limit" | `<progress>` (we keep it decorative; its native animation can fail 2.2.2, which the page itself flags) |
| **GOV.UK** (question pages, error summary) | question as `<h1>`/label/legend; "Continue" not "Next", left-aligned; Back link at top | one thing per page | test without an indicator first; total only "if you can do so reliably" ("Question 3 of 9" example) | the error summary contract; "only ask for a piece of information once within a single journey" | Back at the top (we pair it with Continue at the bottom) |
| **Duolingo** (`duolingo.md`) | — | — | path + milestone celebration | onboarding before sign-up; one rule, one number | the guilt layer: mascot "desperate" near midnight, loss aversion. **Not in the intake, ever** |
| **Co-Star** (`co-star.md`) | — | — | — | the data ask framed as what the reading needs; "say plainly what was used" | asking for contacts; opaque authority |
| **Material 3** | no stepper in `material-3.md` (M3 dropped the M2 stepper component; UNVERIFIED, M3 component list not fetched) | — | linear progress indicator tokens not in `material-3.md` | the easing we use | — |
| Radix / Base UI / React Aria / shadcn | no stepper component in their references (React Aria and shadcn: UNVERIFIED, not checked this session) | — | — | — | the flow is always yours |

**Where they disagree, and our side.**
1. **Tabs or a list?** Zag models steps as tabs plus `aria-current="step"`; W3C models them as an ordered list with hidden state text. In a *linear* flow the tab semantics promise arrow-key movement between steps that the gate forbids, and "tab 3 of 4, selected" says nothing about completion. **We take the W3C list**, plus Zag's `aria-current="step"` on the current item.
2. **Percent or count?** Zag exposes a progressbar percent; W3C, GOV.UK and Carbon talk in steps. **Count** (sections), and only a decorative bar.
3. **Clickable steps?** W3C ("if possible"), Mantine (highest-visited) and Carbon (opt-in) allow it. **We don't, on a phone**: the review step's Edit buttons are the single jump path, which keeps the header passive and the edit-and-return flow (with focus back on the Edit button) the only non-linear move to get right. A desktop build can add Mantine's highest-visited rule to the list.
4. **Validate on blur or on Continue?** Carbon: blur. **Continue**, for the phone reasons above.

## Phone specifics

- **Android hardware back = previous step, never exit mid-intake.** Same `App.addListener('backButton', …)` wiring as `navigation.md`; at step 1 it minimizes. An accidental back at question 40 must cost one step, not the session.
- **iOS has no back key.** The on-screen Back is the only way back; it is always visible from step 2 on (never hidden behind a menu).
- **Keyboard.** Back/Continue sit **in the flow under the question**, not in a fixed bottom bar: iOS overlays the keyboard and a fixed bar ends up behind it (`platform-forms-input.md` §12). `enterkeyhint="next"` and Enter = Continue mean a text step can be finished without closing the keyboard. A numeric-only step needs a visible Continue because iOS's numeric pad may have no return key (`platform-forms-input.md` §3, UNVERIFIED there).
- **The app gets killed.** A 25-minute session will be backgrounded (a text, a call) and iOS/Android may kill the WebView process. Saving on every `input`/`change` makes that free; `pagehide`/`visibilitychange` saves are then unnecessary (behavior of WKWebView process termination: UNVERIFIED, reasoning).
- **Storage.** `localStorage` in a Capacitor WebView is per-device and unencrypted (UNVERIFIED for WKWebView's on-disk format). The intake is identity data, which this repo treats as Class A. Keep the local draft minimal, clear it on submit (the recipe does), and for production move it to Capacitor Preferences or an encrypted store **after an ultron review**. Whether WKWebView `localStorage` survives iOS storage pressure is UNVERIFIED; that is one more reason the server should hold the answers once an account exists.
- **Resume across devices** needs an account, which arrives after the intake (deferred sign-up). Until then, resume is per device, and the first screen says so ("saves on this device").
- **VoiceOver / TalkBack.** Focusing the `<h1>` reads "Step 2 of 4, Which pull is strongest for you right now?" as one heading; the radio group's name is the question span. The progress list is read when swiped through ("Completed: Name", "Current: Pull"). Exact phrasing on device: UNVERIFIED.
- **Safe areas.** Same seam as `navigation.md` (`--safe-area-inset-*` ahead of `env()`, floors for Android WebView < 140).
- **iOS 15.0 floor.** Ships as-is. `:focus-visible` (15.4) only removes rings where it parses; `:has()` (15.4) is not used (the checked option gets `.is-checked` from JS); `accent-color` (15.4) is cosmetic; `:user-invalid` (16.5) is not needed because errors are driven by `aria-invalid` set at Continue (`platform-forms-input.md`). `focus({ preventScroll })` (iOS 15.5) is wrapped, and the page scrolls to top before the heading is focused.

## Failure modes

| Bug everyone ships | Symptom | Fix |
|---|---|---|
| Back re-renders an empty step | the user retypes; fails SC 3.3.7 | one model, render every control from it on every step change |
| Answers stored only in the DOM of the current step | Back works, reload loses everything | model → storage on every change; boot reads storage and validates it |
| Storage access throws | private mode / blocked site data / sandboxed `file:` crashes the intake on load | probe once inside try/catch; `store = null` → honest "not saved on this device" line, intake still runs |
| Trusting the stored draft | a hand-edited or old-version draft drops the user on an impossible step | `clean()`: version check, clamp the step, whitelist every answer |
| Validating every step on Continue | errors from steps the user can't see | validate the current step only; the review re-checks required steps and routes to the first bad one |
| Errors while typing | "Enter a valid…" after one keystroke | raise on Continue only; on `input`, only clear |
| Error state with no focus move | screen-reader user hears nothing; sighted user misses an error below the fold | focus the summary (`tabindex="-1"`), `role="alert"` on an inner element, `Error:` title prefix |
| Error links that change the hash | the router's history mirror gets a stray entry; back now "does nothing" once | `preventDefault()` and focus the field directly |
| Focus left on Continue after advancing | VoiceOver reads nothing; the next Tab lands in the footer | focus the new `<h1 tabindex="-1">` |
| Edit then Continue walks forward through every later step | the user re-confirms 3 screens to fix a typo | edit mode: Continue = "Save and return to review" |
| Edit then Back saves the half-done change | review shows a value the user abandoned | Back in edit mode = Cancel: restore the snapshot |
| Returning to review focuses the top | the user re-walks the list | focus the Edit button that started the edit |
| Hardware back exits the intake | lost session at question 40 | the ladder: previous step first; exit only at step 1 |
| A slider for a scale question | every user "answers" 3 by not touching it | five radios, no default |
| `required` + native bubble | browser-language bubble, no summary, iOS shows nothing consistent | `novalidate`, own messages (`platform-forms-input.md` §1) |
| A percentage that moves backwards after a branch | trust collapses, drop-off rises | count sections; the bar is decorative and counts answered sections |
| A slow section first | measured to increase drop-off (slow-to-fast, Villar 2013) | short, easy sections first |
| Guilt to finish ("you'll lose your progress!") | Duolingo-style pressure inside an identity product | say the truth: "saved; come back anytime" (`duolingo.md` don't-copy) |
| A time limit or session expiry mid-intake | WCAG 2.2.1; W3C: "If possible, don't set a time limit" | no limit; the draft outlives the session |
| A one-tap "Start over" | answers erased by a mis-tap | inline confirm, with "Keep my answers" focused first |

## The recipe

`recipes/stepper.html` (source of truth): a 4-step Higher-Self intake (`--w-accent: #6FE2FF`, dark text on the accent): **name** (text, required) → **strongest pull** (4 native radios, required) → **energy** (1–5 native radios, optional, with Skip) → **review** (answers + Edit) → done. A progress list with `aria-current="step"`, a decorative bar, Back/Continue 48px, an error summary, autosave + resume banner with an inline "erase answers?" confirm, a simulated hardware back (`data-test="hw-back"`), and the history mirror from `navigation.html`.

**Feature ladder.**

| Condition | Path |
|---|---|
| `localStorage` usable (probe write inside try/catch) | autosave after every change; boot restores the step and shows the resume banner |
| storage throws or is absent | `store = null`; "Not saved on this device…" line; everything else identical |
| `window.Capacitor` native with `Plugins.App` | real `backButton` listener drives the ladder; step 1 minimizes |
| no Capacitor (browser, harness) | `hw-back` button drives the ladder; at step 1 a `role="status"` line says a native app would minimize |
| `pushState` throws | history mirror off; the intake is unaffected |
| `:focus-visible` unknown (iOS < 15.4, `--floor`) | rings on `:focus` stay on |
| reduced motion | no step-entry, bar or milestone animation |
| `forced-colors: active` | `Highlight` for current/completed dots and the checked option |

The recipe uses no API above iOS 15.0, so the `--floor` run takes the same path as the normal run, by design: nothing needs a fallback.

**Test plan** (embedded `#recipe-test`, 124 steps). Continue on an empty step 1: the summary appears **and is focused**, contains "Enter your name", step 1 stays, the input gets `aria-invalid="true"`, the title starts "Error:". The summary link focuses the input. Typing clears the inline error. Enter advances: step 2 visible, its `<h1>` focused, summary gone, `p2` has `aria-current="step"`, title says "Step 2 of 4", the name is echoed on step 2 (SC 3.3.7). Continue with no choice: summary focused; its link focuses the **first radio**; ArrowDown moves to and checks the second (native group). Choose "Connection", advance to step 3 (`p3` current). **Back keeps the choice** (`checked` attribute on `#f-pull-2`). **hw-back** goes to step 1 with the name still `Kenneth` (`value` attribute) and `p1` current again. Forward to review: `p4` current, all three answers shown ("Kenneth", "Connection", "4 of 5"). **Edit** opens step 2 with Continue reading "…review"; change the answer, then hw-back = **Cancel**: back on review, focus on that Edit button, the old answer intact. Edit again, change, Continue: review shows "Clarity", focus on the Edit button. Edit name → Continue returns to review with focus on its Edit button. Submit: done screen focused, Continue gone.

**Resume after reload** (the harness's `{"reload": true}` keeps the browser context, so storage survives). After answering steps 1 and 2 and reaching step 3, the plan reloads and expects: the resume banner visible saying "step 3 of 4", step 3 visible and step 1 hidden, `p3` with `aria-current="step"`, the title "Step 3 of 4", and the review already filled with "Kenneth" / "Connection". "Got it" hides the banner and focuses the step heading. Back then shows "Connection" still checked, and hw-back shows the name still there: both answers came back from storage, not from memory. The plan ends by submitting (which clears the draft) and reloading once more: no banner, step 1 current, empty name. That proves submit leaves nothing behind for a second run. Storage tries `localStorage` first, then `sessionStorage` (which survives a reload but not an app restart; the save line then says "Saved for this session only"). Test plan total: 124 steps.

**Erase guard** (a destructive confirm). After the resume reload, "Start over" opens the inline "Erase your answers?" confirm (`role="group"`, labelled by its question). Focus lands on the safe choice, "Keep my answers". Escape closes it, returns focus to "Start over", and both answers are still there. At the end, the plan types a name, reloads, opens the confirm again and erases: the banner goes away, step 1 is focused, the name is empty, and a final reload shows no banner (the storage key is removed, not just emptied). A ring shows on script-moved focus after a key press in every engine because of an `html[data-input="key"]` rule, so the result does not depend on how each engine treats programmatic focus for `:focus-visible`.

**Key code.**

```js
var model = { step: 0, seen: 0, answers: { name: '', pull: '', energy: '' }, skipped: { energy: false }, editing: null };

var store = (function () {                     // one probe; null = storage off, the intake still works
  try { localStorage.setItem('__probe', '1'); localStorage.removeItem('__probe'); return localStorage; } catch (e) { return null; }
})();
function save() {
  if (!store) { saveLine.textContent = 'Not saved on this device (storage is off).'; return; }
  try { store.setItem(KEY, JSON.stringify({ v: 1, step: model.editing ? REVIEW : model.step, seen: model.seen,
                                            answers: model.answers, skipped: model.skipped }));
        saveLine.textContent = 'Saved on this device.'; }
  catch (e) { saveLine.textContent = 'Could not save on this device.'; }
}

function validate(i) {                         // the current step only
  var errs = [];
  if (i === 0 && !model.answers.name.trim()) errs.push({ key: 'name', field: 'f-name', msg: 'Enter your name' });
  if (i === 1 && !PULL.hasOwnProperty(model.answers.pull)) errs.push({ key: 'pull', field: 'f-pull-0', msg: 'Choose the pull…' });
  return errs;
}
function next() {
  if (model.step === REVIEW) { finish(); return; }
  var errs = validate(model.step);
  errs.forEach(function (er) { fieldError(er.key, er.msg); });
  if (errs.length) { showSummary(errs); return; }          // focus the summary, "Error: " title
  if (model.step === 2 && !model.answers.energy) model.skipped.energy = true;   // Continue on optional = skip
  if (model.editing) { var t = model.editing.trigger; model.editing = null; goTo(REVIEW, { focus: t }); return; }
  goTo(model.step + 1);
}
function goTo(i, opts) {
  model.step = i; if (i > model.seen && i < DONE) { model.seen = i; milestone(i); }
  clearErrors(); render(); save(); reconcile();
  if (opts && opts.focus) { opts.focus.focus(); return; }   // back to the Edit button
  window.scrollTo(0, 0); focusEl(headingOf(i));             // the question is the heading
}
function render() {                            // every control re-filled from the model: SC 3.3.7
  sections.forEach(function (s) { s.hidden = +s.dataset.step !== model.step; });
  progressItems.forEach(function (li, k) {
    var done = model.step === DONE || (k !== model.step && k < model.seen);
    $('.st', li).textContent = k === model.step ? 'Current: ' : done ? 'Completed: ' : '';
    if (k === model.step) li.setAttribute('aria-current', 'step'); else li.removeAttribute('aria-current');
  });
  nameInput.defaultValue = nameInput.value = model.answers.name;
  syncRadios('pull'); syncRadios('energy');    // defaultChecked + checked
  document.title = titleFor(model.step);       // "Step 2 of 4: Strongest pull · Intake · Alt. Ego"
}

function back() {                              // the ladder: Back, hardware back, browser back
  if (confirming) { closeConfirm(); return 'overlay'; }
  if (model.editing) { cancelEdit(); return 'cancel'; }      // restores the snapshot, focus → Edit button
  if (model.step === DONE || model.step === 0) return 'exit';
  goTo(model.step - 1); return 'prev';
}

form.addEventListener('input', function (e) {  // typing clears an error, never raises one
  if (e.target !== nameInput) return;
  model.answers.name = nameInput.value;
  if (nameInput.getAttribute('aria-invalid') === 'true' && nameInput.value.trim()) fieldError('name', '');
  save();
});
```

(The file adds the error summary and inline errors, Skip, edit snapshots, the resume banner with its inline confirm, `clean()` for the stored draft, the milestone note, the history mirror and the Capacitor wiring.)

## Per surface

- **Alt. Ego (vanilla, Capacitor 8.4.1, iOS 15.0 floor).** The recipe, scaled: the model becomes `{ section, question, answers{}, seen }`, steps come from a question table (id, section, type, required, branch rule), and the renderer picks one of three templates (text, single choice, 1–5 scale) instead of hand-written sections. Section-level count in the caption ("Section 2 of 5 · question 3 of 8"), section names by what they unlock, short sections first. Intake **before** account creation; the account ask comes at the reading. Milestones at section ends, text only, no streak, no mascot, no guilt. **Don't adopt Zag Steps for this**: its tablist/progressbar semantics are the part we reject, and the state is ~150 lines here. Zag stays the call for other machines (`ark-zag.md`). Storage of identity answers → ultron before beta.
- **Next.js production (App Router, shadcn).** The URL owns the step (`/intake/[step]` or `?step=2`), so the router owns history; don't mirror it. Hold answers in a client store or `sessionStorage` (try/catch) plus a server draft per completed step once there is a user. Per-step schema validation (e.g. Zod per step with react-hook-form `trigger()` on the current step's fields, UNVERIFIED API, not fetched). If the app already uses Mantine, `Stepper` with `allowNextStepsSelect={false}` and the highest-visited rule; otherwise hand-roll the W3C list. Move focus to the step `<h1>` in an effect on step change.
- **Prototypes (React + Motion).** The same model in `useReducer`; `AnimatePresence` with direction for step entry, ≤ 300ms; the error summary and focus rules unchanged.
- **One-file tools / cockpits.** Rarely a stepper: desktop forms of ≤ 15 fields are one sectioned page. If a wizard is unavoidable (a multi-stage import), use the recipe with clickable completed steps (Mantine's highest-visited rule) and Enter = Continue.

## Sources

- https://www.w3.org/WAI/tutorials/forms/multi-page/
- https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html
- https://openaccess.city.ac.uk/id/eprint/14427/ (Villar, Callegaro & Yang 2013 abstract page)
- https://design-system.service.gov.uk/patterns/question-pages/
- https://design-system.service.gov.uk/components/error-summary/
- https://baymard.com/lists/cart-abandonment-rate
- https://carbondesignsystem.com/components/progress-indicator/usage/
- https://mantine.dev/core/stepper/
- https://raw.githubusercontent.com/chakra-ui/zag/main/packages/machines/steps/src/steps.connect.ts
- https://registry.npmjs.org/@zag-js/steps/latest
- Attempted, no content: https://zagjs.com/components/vanilla/steps (HTTP 500)
- Web search (results page only, used to locate the Villar paper): "meta-analysis progress indicators web surveys breakoff Villar Callegaro Yang"
- Existing references cited by file name: `patterns/navigation.md`, `recipes/navigation.html`, `patterns/feedback-states.md`, `references/platform-forms-input.md`, `references/duolingo.md`, `references/co-star.md`, `references/ark-zag.md`, `references/mantine.md`, `references/material-3.md`, `references/carbon.md`, CONTRACT.md
