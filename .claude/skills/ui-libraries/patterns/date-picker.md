# Pattern: Date picker (and time)

> Verified 2026-10-18 · APG: https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/examples/datepicker-dialog/ · recipe: recipes/date-picker.html (harness status filled in by JARVIS)

The default most teams ship is a text field that opens a calendar grid. For a birth date that default is wrong. Astra asks for a date the user already knows, usually 15 to 40 years back. Reaching 1994 in a month grid takes about 380 PageUp presses, or a hunt through a year dropdown. GOV.UK's guidance says to use a calendar control only when users need to "pick a date in the near future or recent past", "know the day of the week or week of the month", or "see dates in relation to other dates" (GOV.UK dates pattern, fetched). So this file covers two controls with two jobs: **three typed fields for a memorable date**, and **a calendar grid in a dialog for a near-future date**. Time of day gets native `type=time`.

## Pick the right pattern

| The date is... | Use | Not | Why |
|---|---|---|---|
| **Memorable**: birth date, anniversary, "when did you start" | **Three text fields** (day / month / year, GOV.UK date input), or native `type=date` when you only ship to phones | A calendar grid; a single masked text field | The user knows it and types it in about 6 keystrokes. GOV.UK: "Use the date input component when you're asking users for a date they'll already know." |
| **From a document** (passport expiry, policy start) | Three fields **in the document's order** | Locale order | GOV.UK: make the fields match the original so the date can be copied across accurately. |
| **Approximate** ("roughly when") | Month + year only (two fields, or native `type=month` on phones) | Forcing a day | GOV.UK: allow partial dates when users may not remember the exact day. `type=month` is missing in Firefox and desktop Safari (`platform-forms-input.md`). |
| **Near future / recent past**, and the weekday matters (booking, scheduling, a check-in streak) | **Calendar grid** in a dialog (APG datepicker-dialog), plus a way to type the date | Three fields | Weekday, week shape and nearness are the information. "Never make a calendar control that depends on JavaScript as the only input option" (GOV.UK). |
| **Relative** ("tomorrow", "1 day before") | Options or a select | A grid | GOV.UK: let users pick relative options and show the weekday when it matters. |
| **Range** (check-in to check-out) | Grid with range mode (React Aria `DateRangePicker`, react-day-picker `mode="range"`, Mantine `DatePickerInput type="range"`) | Two unrelated pickers | Both ends need to be visible at once. Out of scope for the recipe. |
| **Time of day** | Native `type=time` (iOS wheel, Android clock dialog), or two selects (hour, minute) for 15-minute steps | A clock-face widget | The native control is localized, accessible and 0 KB. Value is always `HH:mm` 24-hour (`platform-forms-input.md`). |
| **Time the user may not know** (birth time) | `type=time` + an **"I don't know my birth time"** checkbox that disables it | Defaulting to 12:00 | A fabricated noon is wrong data that looks real. Store "unknown" as unknown. |

**Three fields vs native `type=date` for a birth date.** Both are acceptable. The tradeoffs:

- **Native** costs 0 KB and opens the OS picker. iOS shows its wheel/inline picker (`platform-forms-input.md`). It cannot be opened from code on iOS, because `showPicker()` is **no** on iOS for date/time. min/max greying in the picker is also **no** on iOS, so you validate in JS anyway. Its display format follows the browser locale while `value` is always `yyyy-mm-dd` (MDN, fetched). Our styling barely reaches it: iOS renders an intrinsically sized pill.
- **Three fields** look and behave the same everywhere, autofill per part (`bday-day`/`bday-month`/`bday-year`), accept "feb", and give you per-field errors. They need about 120 lines of JS. **This is the default for Alt. Ego**, because the field is part of the Astra onboarding's visual identity and the error wording must be ours.

Never use a calendar grid for a birth date. If a design insists on one, give it a year jump (react-day-picker / shadcn `captionLayout="dropdown"`). That is a patch for the wrong control, not a fix.

## The contract

### A. Memorable date: three fields (GOV.UK date input, fetched)

| Part | Rule |
|---|---|
| Group | `<fieldset>` + `<legend>`, phrased as the question ("What is your date of birth?"). If the page asks only that, the legend can be the page heading, so screen readers hear it once. |
| Hint | An example date that is valid for the question: **"For example, 27 3 2007"**. Use a day of 13 or more and a month of 9 or less, so the order can't be misread and leading zeros are visibly optional. |
| Fields | Three `type=text inputmode=numeric` inputs, each with a visible `<label>` (Day / Month / Year). Day and month are width-2, year width-4. |
| Autofill | `autocomplete="bday-day"`, `"bday-month"`, `"bday-year"`. GOV.UK says this is required in production for WCAG 2.2 SC 1.3.5. |
| Focus | **Never move focus between fields automatically.** |
| Month names | Accept "jan", "Feb.", "february". GOV.UK research: hundreds of users typed month names; after the change, errors "dropped dramatically". It may also help users with dyscalculia. |
| Error order | Missing or incomplete first, then impossible, then other rules (past/future, ranges). |
| Error highlight | Whole date wrong: mark all three fields. One field wrong: mark only that field, and the message names it. |
| Error wording | "Enter [it]" · "[It] must include a [month]" · "Year must include 4 numbers" · "[It] must be a real date" · "must be in the past" / "must be today or in the past" / "must be in the future" / "must be the same as or after [date]" / "must be between [date] and [date]". |

ARIA in our recipe: `aria-invalid="true"` goes only on the wrong field(s). Each wrong field's `aria-describedby` becomes `"dob-hint dob-error"` and reverts to `"dob-hint"` when it's fixed. On submit, focus moves to the first wrong field, so its description announces the error **once**. The error is not also a live region. GOV.UK's full pattern adds an error summary at the top of the page (the form pattern); a single-question screen can skip it.

**Locale field order.** en-US expects M D Y, en-GB D M Y, ja/zh/ko Y M D. Derive the order from `Intl.DateTimeFormat(locale).formatToParts()` on a sample date and reorder the three field wrappers. Rebuild the hint in the same order ("For example, 3 27 2007" in en-US: 27 still can't be a month). The visible labels do the real disambiguation. The value you store never depends on order.

### B. Near-future date: calendar grid in a modal dialog (APG datepicker-dialog, fetched)

Roles and attributes:

| Element | Attribute |
|---|---|
| Trigger `button` | Name "Choose Date", which becomes "Change Date, DATE_STRING" after a selection, so the return of focus confirms the choice. |
| Dialog | `role="dialog"`, `aria-modal="true"`, a name (our recipe: `aria-labelledby` the month heading). |
| Month/year heading `h2` | `aria-live="polite"`, announced when the month changes. |
| Prev/next buttons | `aria-label` ("Previous month", "Next year"). |
| Calendar `table` | `role="grid"`, `aria-labelledby` the heading. |
| Day cell `td` | Roving `tabindex`: exactly one cell `0`, the rest `-1`. |
| Selected cell | `aria-selected="true"`, **only** on the cell that matches the value. |
| Column header `th` | `abbr` with the full day name ("Sunday"). |

The APG page doesn't use `aria-current` or per-cell `aria-label`. We add `aria-current="date"` for today and a full-date `aria-label` per cell ("Saturday, 21 November 2026"), as React Aria does (UNVERIFIED for RA: its keyboard/ARIA section did not come through the fetch). Unavailable days get `aria-disabled="true"` and **stay focusable**, so arrowing across them doesn't skip silently.

Keyboard map, from the APG page:

| Key | Where | Does |
|---|---|---|
| Space / Enter | Trigger | Opens. Focus goes to the **selected date, or today** if there's none. |
| Escape | Anywhere in the dialog | Closes, focus back to the trigger, value unchanged. |
| Tab / Shift+Tab | Dialog | Moves through the dialog's tab sequence, where the grid has **one** stop, and wraps at both ends. |
| ArrowRight / ArrowLeft | Grid | Next / previous day. |
| ArrowDown / ArrowUp | Grid | Same weekday next / previous week. |
| Home / End | Grid | First / last day of the current week. |
| PageDown / PageUp | Grid | Same day next / previous month, **or the last day if it doesn't exist** (31 Jan → 28/29 Feb). |
| Shift+PageDown / Shift+PageUp | Grid | Same day, next / previous year. |
| Space / Enter | Grid | Selects, closes, returns focus to the trigger, updates the value and the trigger's name. |
| OK / Cancel | Buttons | OK commits, Cancel leaves the input unchanged. Both return focus to the trigger. |

APG commits a selection on Enter in the grid, so OK only matters for a dialog that also edits a time. Our recipe drops OK and keeps Cancel, the same as `shouldCloseOnSelect` in React Aria (prop seen on its DatePicker page).

**Where APG is silent and phones need more.**
- **Touch:** a tap on a day selects. Every cell is at least 48×48, so 7 columns need at least **336 px** of content width. At 390 px that leaves 27 px per side for padding and border, so don't wrap the grid in 16 px + 20 px gutters.
- **Screen-reader swipe:** VoiceOver/TalkBack swipe walks every cell, including the `tabindex=-1` ones. That's why each cell needs a full-date name, not a bare "21".
- **Android back:** in a Capacitor app it should close the dialog like Escape (see `patterns/dialog.md` and `patterns/navigation.md`).
- **The keyboard stays down:** the grid has no text input, so opening it never raises the iOS keyboard. That's another reason the typed alternative lives outside the dialog.

## Numbers canon

| Thing | Value we use | Source / reason |
|---|---|---|
| Field and button height | **48 px** | CONTRACT touch floor; Konsta's toolbar row is 48 (`konsta-ui.md`). |
| Field font | **16 px** | Below 16 px, iOS zooms the page on focus (`platform-forms-input.md` §5). |
| Day / month field width | 72 px (2 chars plus room for "feb") | GOV.UK `govuk-input--width-2`. 48 px is the floor. |
| Year field width | 104 px | GOV.UK `govuk-input--width-4`. |
| Grid cell | ≥ 48 × 48 (≈ 49.7 px wide at 390 px viewport) | 7 × 48 = 336 px minimum content width. |
| Dialog frame gutter / panel padding | 8 px / 12 px | So 390 − 16 − 26 (padding + border) = 348 ≥ 336. The dialog recipe's 16 + 20 would leave 318 and fail the floor. |
| Checkbox target | 48 × 48 (custom `appearance:none`) | The harness measures the `input` itself. Forced-colors falls back to the native box inside 12 px margin. |
| Enter transition | 200 ms, `cubic-bezier(0.05, 0.7, 0.1, 1)` | M3 emphasized-decelerate, as in `recipes/dialog.html`. ≤ 300 ms (CONTRACT). Exit is instant. Reduced motion: none. |
| Bookable range | tomorrow … today + 365 | Demo values. Days outside it stay focusable and are `aria-disabled`. |
| Earliest birth year | 1900 | Product rule, not a standard. "must be the same as or after 1 January 1900" in GOV.UK wording. |
| Week start | `Intl.Locale.getWeekInfo()` / `.weekInfo` `firstDay`, else Sunday | Monday in most of Europe, Sunday in the US. Engine versions for `weekInfo` UNVERIFIED (BCD not fetched). The recipe try/catches it. |

## How the best libraries do it

| Library | Date component(s) | What it gets right | Where it disagrees / costs | License · size |
|---|---|---|---|---|
| **React Aria** (`react-aria.md`, docs fetched) | `DatePicker` = `Label` + `Group` (`DateInput` of `DateSegment`s + `Button`) + `Popover` > `Calendar`; also `DateField`, `DateRangePicker`, `Calendar`, `TimeField` | **The segmented field.** You type into locale-ordered segments, so the calendar is optional. Values are `@internationalized/date` objects (`parseDate('2020-02-03')`, `parseZonedDateTime(...)`), never `Date`. `name` submits an **ISO 8601 string**. Props: `granularity`, `placeholderValue`, `minValue`/`maxValue`, `isDateUnavailable`, `shouldForceLeadingZeros`, `isInvalid`/`validate`, `validationBehavior` (default `'native'`), `hourCycle`, `hideTimeZone`, `shouldCloseOnSelect`. | Segmented spinbutton fields are hard for some users: up/down arrows step values, typing replaces segments. Segment keyboard behavior wasn't in the fetch: UNVERIFIED. Open iOS 26 issue #9172: the modal shifts after focusing a date input (`react-aria.md`). | Apache-2.0 (per `react-aria.md`) |
| **react-day-picker** (registry + docs fetched) | `DayPicker` with `mode="single" \| "multiple" \| "range"`, `captionLayout="dropdown"` | Grid-only, headless-ish, the engine under shadcn's `Calendar`. `timeZone` prop (IANA or `UTC+2`). `TZDate` instead of `Date`. Experimental `noonSafe` "keep[s] calendar math at 12:00 in the chosen time zone so the date never drifts". | Values are `Date`/`TZDate`, so the off-by-one trap stays your problem. The docs warn "JavaScript `Date` and `date-fns` round offsets to minutes, which can push midnight calculations into the previous day". The docs page names the `TZDate` export as `@daypicker/react`, which doesn't match the npm package name `react-day-picker`: UNVERIFIED which import path 10.x uses. | **10.0.2 · MIT** · deps `date-fns ^4.1.0`, `@date-fns/tz ^1.4.1` · peer `react >=16.8.0` · unpacked 992,031 B |
| **shadcn** (docs fetched) | `Calendar` (= react-day-picker) + `Popover` composition = "Date Picker" | Copy-in source. `captionLayout="dropdown"` gives month and year selects. **Documents the off-by-one symptom:** "selecting the 20th highlights the 19th", fixed by setting `timeZone`, read via `Intl.DateTimeFormat().resolvedOptions().timeZone` in `useEffect` to avoid hydration mismatch. | Ships a popover grid as "the" date picker, so teams reach for it for birthdays. | MIT (`shadcn.md`) |
| **Mantine `@mantine/dates`** (`mantine.md`) | `DateInput`, `DatePicker`, `DatePickerInput` (single/multiple/range), `DateTimePicker`, `Month/YearPicker(Input)`, `TimeInput`, `TimePicker`, `TimeGrid`, `MiniCalendar`, `Calendar` | The whole family, versioned together. Year and month pickers exist as first-class levels, which is the right escape for far dates. | Peer `dayjs`. Separate CSS import or popovers render unstyled with no error (`mantine.md`). React only. | MIT · 9.7.2 |
| **Ark UI / Zag** (`ark-zag.md`) | `date-input` and `date-picker` machines (zagjs list) | Framework-free machines (vanilla `VanillaMachine`), so the only adoptable library option for Alt. Ego's no-framework app. Ark depends on `@internationalized/date`, the same value model as React Aria. | Date-machine keyboard conformance not run against APG: UNVERIFIED. Adds a dependency for a form Astra uses once. | MIT (`ark-zag.md`) |
| **Base UI** (`base-ui.md`) | No date picker documented; optional peers `date-fns` + `@date-fns/tz` "for date parts" | Shows where it's heading. | Which component uses those peers: UNVERIFIED. | MIT |
| **Radix / Headless UI** | None. `headless-ui.md`: "No Toast, Tooltip, Slider, Drawer, or DatePicker." `radix.md` documents no date primitive. | n/a | Use React Aria or react-day-picker next to them. | MIT |
| **Web Awesome** (`web-awesome.md`) | `date-picker` is **Pro**, not in the npm tarball. A docs example "silently renders an undefined element". | n/a | Paid. Never copy Pro source. | Pro |
| **Material 3** | Docked / modal / modal date input modes (from the brief) | A **text "input mode"** next to the calendar mode is M3's answer for known dates. | The guidelines page fetched empty and `material-3.md` has no date-picker section: every M3 date-picker claim here is **UNVERIFIED**. | n/a |
| **Carbon** | `carbon.md` has no date-picker section | n/a | UNVERIFIED. | Apache-2.0 (per `carbon.md`) |
| **Native** (`platform-forms-input.md`, MDN fetched) | `type=date` / `time` / `month` | 0 KB, OS picker, localized display, `yyyy-mm-dd` value. iOS 5+, Android WebView 20+. | No disabled days (only `min`/`max`/`step`). iOS doesn't grey out min/max in the picker and has no `showPicker()`. Barely stylable on iOS. | n/a |

**Where they disagree, and the side we take.**
1. **Value type.** React Aria and Ark use a calendar-date object. react-day-picker, Mantine (dayjs) and shadcn use `Date`. We take the plain-date side: a birth date is a **calendar date with no time and no zone**. Store `'2001-02-28'` as text in a Postgres `date` column. Never store `timestamptz` midnight.
2. **Field vs grid as the primary input.** React Aria's DatePicker makes the field primary and the grid secondary. shadcn makes the grid primary. GOV.UK and APG both keep a typed path. We take field-primary: three fields for Astra, and a grid only where the weekday matters.
3. **Segments vs three plain inputs.** React Aria's segments are clever but non-standard: spinbutton semantics, per-segment arrow stepping. GOV.UK's three plain inputs have public research behind them and autofill per part. For a one-time birth date, plain inputs win.

## Phone specifics

- **iOS 15.0 floor (Alt. Ego).** Everything in the recipe ships as-is: `type=time`, `inputmode`, `autocomplete=bday-*` (token versions UNVERIFIED, `platform-forms-input.md`), `Intl.DateTimeFormat.formatToParts`, `Intl.Locale` (try/catch). `<dialog>.showModal` is iOS 15.4 and `inert` is 15.5, so the recipe runs the overlay + `aria-hidden` fallback below that, same ladder as `recipes/dialog.html`. `:focus-visible` gets an `@supports not selector()` fallback to `:focus`. `appearance` is written prefixed too (unprefixed is Safari 15.4).
- **`inputmode=numeric` keyboard.** iOS shows a digit pad that may have no return key (UNVERIFIED, `platform-forms-input.md` §3). With three numeric fields and auto-advance forbidden, the user moves by tapping the next field. The visible **Continue** button below the fields is the way out, so never hide it under the keyboard. Month names can't be typed on the digit pad. That's acceptable: the GOV.UK finding is about desktop users who type names, and the parser still accepts them.
- **Autofill.** iOS offers the contact-card birthday for `bday-*` fields, when the user's contact card has one (UNVERIFIED on device).
- **Native time input.** iOS shows a wheel and Android a clock dialog. `value` is `HH:mm` 24-hour whatever the display. `min-height: 48px`, or an empty iOS field can collapse (`platform-forms-input.md` §5).
- **Safe areas.** The dialog frame pads with `max(8px, env(safe-area-inset-*))`. Insets read 0 on Android WebView < 140 (CONTRACT), so the 8 px floor is what you actually get there.
- **Scroll lock.** `position: fixed` on `<body>` at `-scrollY`, restored on close (iOS ignores `overflow:hidden` under touch; `recipes/dialog.html`).
- **VoiceOver / TalkBack.** The fieldset legend is read on entering the group, then the field label, then hint + error from `aria-describedby`. Keep the error out of a live region so it isn't read twice. On the grid, each cell's `aria-label` carries the full date, and the heading's `aria-live` announces month changes.

## Failure modes

| Bug | Cause | Fix |
|---|---|---|
| **Birthday shows one day early** (27 Feb for 28 Feb) | `new Date('2001-02-28')` parses as **UTC midnight**, and `toLocaleDateString()` in New York renders 27 Feb. Same bug in reverse: `date.toISOString().slice(0,10)` on a local-midnight `Date` east of Greenwich. shadcn documents the symptom ("selecting the 20th highlights the 19th"). | Keep the value a `'YYYY-MM-DD'` string or three integers. Do arithmetic with `Date.UTC(y, m-1, d)` + `getUTC*`, and format with `Intl.DateTimeFormat(..., { timeZone: 'UTC' })` on that UTC instant. Store in a SQL `date`, not `timestamptz`. |
| Day shifts across DST | Adding `86400000` to a **local** midnight lands at 23:00 or 01:00. | Same UTC-integer arithmetic. The recipe's `addDays` never touches local time. |
| 30 Feb / 29 Feb 2001 / 31 Apr accepted | `new Date(2001, 1, 30)` silently rolls over to 2 March. | `d <= daysIn(y, m)` where `daysIn = new Date(Date.UTC(y, m, 0)).getUTCDate()`. Never validate by constructing a Date and reading it back. |
| Future birth date accepted | No range rule. | Compare to **local** today as integers: "must be today or in the past". Add an age floor if the product has one (Alt. Ego's minimum age: product decision, not set here). |
| Two-digit year "01" becomes 1901 or 2001 | `Date.UTC(1, ...)` maps years 0–99 to 1900–1999. | Require 4 digits ("Year must include 4 numbers"). |
| Focus jumps to month after 2 digits | Auto-advance. It breaks correction (Backspace hits the wrong field) and it breaks paste. | GOV.UK: never move focus automatically. |
| Error read twice | Error in a live region **and** in `aria-describedby` of the field you just focused. | Pick one. The recipe focuses the field and lets the description speak. |
| Every field red when only the day is wrong | All-or-nothing `aria-invalid`. | Mark only the fields the message is about. Whole-date rules (future, range) mark all three. |
| Calendar opens on today for a 1994 birthday | A grid for a memorable date. | Use the three fields. |
| Grid traps focus on the month button | Prev/next take focus and the grid has none. | Roving tabindex: one cell is always `tabindex=0`. On open, focus the selected day or today. |
| Space selects, then the dialog reopens | Space activates on keyup. Selecting on keydown moves focus to the trigger, and the keyup clicks it. | Act on Space at `keyup` inside the grid. For Enter, `preventDefault()` on keydown, which also suppresses the keypress that would click the trigger. |
| Focus lands on `<body>` after close in WebKit | WebKit doesn't focus a button on click, so the native dialog restore has nowhere to go. | Focus the trigger explicitly after `close()` (CONTRACT). |
| Arrow keys scroll the page behind the grid | Missing `preventDefault()`. | `preventDefault()` on every handled key. |
| Past days skipped silently or untabbable | `disabled` on cells. | `aria-disabled="true"`, still focusable, styled with strike-through and not just color. |
| Grid cells < 48 px on a 390 px phone | The dialog gutters ate the width. | Budget ≥ 336 px content width (see Numbers canon). |
| iOS `showPicker()` call does nothing | It's **no** on iOS for date/time. | Let the user tap the native field. Never gate UI on `showPicker`. |
| Birth time defaulted to 12:00 | Wanting a complete record. | Unknown is a value: checkbox, `birth_time = null`, `birth_time_known = false`. |
| A time zone guessed for birth time | Using the device zone at signup. | Birth time is local to the **birth place**. Store the place (city → IANA zone via the place lookup, a combobox: `patterns/combobox.md`). Resolve the zone server-side for the historical date. Never use the current device offset. |

## The recipe

`recipes/date-picker.html` (the source of truth) holds both controls on one dark page with `--w-accent: #9D7FFF`. Text on the accent is `#0B0B12`. The Higher-Self `#6FE2FF` and Brotherhood `#E8B84B` swaps work via `[data-world]` on `<html>`.

**1. Memorable date.** A `<form novalidate>` with a `<fieldset>`/`<legend>` "What is your date of birth?", the hint "For example, 27 3 2007" (rebuilt in locale order), and three `type=text inputmode=numeric` inputs with `autocomplete=bday-*` (16 px, 48 px tall, 72/72/104 px wide). Validation runs on submit in GOV.UK priority order, accepts month names, and marks only the wrong fields `aria-invalid`. It swaps `aria-describedby` to include `dob-error` and focuses the first wrong field. After an error, a fix clears it as you type, but typing never raises a new error. A valid date writes `YYYY-MM-DD` to `<input type=hidden name=birth_date>`, and the confirmation is formatted with `timeZone:'UTC'`. The optional birth time is native `type=time` plus a 48 px **"I don't know my birth time"** checkbox that disables the field and clears `birth_time`. The typed value is kept, so unticking restores it.

**2. Near-future date.** A 48 px trigger ("Choose date", then "Change date: Sat, 21 Nov 2026") opens a modal dialog with prev/next month buttons, an `aria-live` month heading, a `role=grid` table with roving tabindex, `aria-current="date"` on today, `aria-selected` on the chosen day, past and out-of-range days `aria-disabled` and Cancel. The full APG keyboard map runs on it. The grid reports `data-offset` (days from today), `data-month-delta` and `data-col` for the test plan.

**Feature-detection ladder** (the dialog, same as `recipes/dialog.html`):
1. `'showModal' in HTMLDialogElement.prototype`: native top layer.
2. else `'inert' in HTMLElement.prototype`: `<dialog open>` as a fixed overlay, with `role=dialog` + `aria-modal` + `inert` on siblings.
3. else (iOS 15.0–15.3): the same overlay with `aria-hidden` on siblings.

Every path owns the Tab loop, Escape, the `focusin` guard and the explicit focus return. The only modern CSS, `@starting-style` for the enter fade, is a pure enhancement and needs no gate. Nothing else in the recipe depends on a post-iOS-15 API, so `--floor` exercises only the dialog ladder.

**Test plan** (66 steps; the brief covers two controls). Harness gotcha: Playwright's `press`/`type` on an input that isn't focused resets the caret to position 0 after focusing it. So a "clear with Backspace" step must click the field first, or Backspace deletes nothing and `maxlength` silently drops the new text. It types 30 / 2 / 2001 and asserts "must be a real date", `aria-invalid` on day only, the describedby swap and focus on day. It fixes the day to 28 and asserts `birth_date = 2001-02-28`. It sets the year to 2099 and asserts "in the past" with `birth_date` cleared. It toggles the checkbox and asserts `disabled` on and off. Then it opens the grid and asserts: focus in the grid on today, one `aria-current`, zero `aria-selected`, one `tabindex=0`. ArrowRight gives offset 1, ArrowLeft offset 0, PageDown month +1, Home col 0, End col 6. Enter closes, focus returns to the trigger and the value is filled. Reopening lands focus on the selected day; Tab, Tab wraps cancel → prev; Escape closes with focus back on the trigger. Every assertion is relative to today, so it passes on any run date, month ends included.

Key code (plain-date core and grid keys):

```js
var DAY = 86400000;
function utc(o) { return Date.UTC(o.y, o.m - 1, o.d); }                  // a calendar date as a UTC instant
function fromUtc(ms) { var t = new Date(ms); return { y: t.getUTCFullYear(), m: t.getUTCMonth() + 1, d: t.getUTCDate() }; }
function addDays(o, n) { return fromUtc(utc(o) + n * DAY); }             // no DST: UTC has none
function daysIn(y, m) { return new Date(Date.UTC(y, m, 0)).getUTCDate(); }
function addMonths(o, n) {                                               // 31 Jan + 1 = 28/29 Feb (APG)
  var t = o.y * 12 + (o.m - 1) + n, y = Math.floor(t / 12), m = (t % 12 + 12) % 12 + 1;
  return { y: y, m: m, d: Math.min(o.d, daysIn(y, m)) };
}
function iso(o) { return pad(o.y, 4) + '-' + pad(o.m, 2) + '-' + pad(o.d, 2); }   // what you store
function localToday() { var t = new Date(); return { y: t.getFullYear(), m: t.getMonth() + 1, d: t.getDate() }; }
function fmt(o, opts) { opts.timeZone = 'UTC'; return new Intl.DateTimeFormat(LOCALE, opts).format(new Date(utc(o))); }

/* GOV.UK order: missing > impossible > range. Only the named fields go aria-invalid. */
function validateDob() {
  var raw = { day: F.day.value.trim(), month: F.month.value.trim(), year: F.year.value.trim() };
  var missing = ['day', 'month', 'year'].filter(function (k) { return !raw[k]; });
  if (missing.length === 3) return { msg: 'Enter your date of birth', fields: ['day', 'month', 'year'] };
  if (missing.length) return { msg: 'Date of birth must include a ' + missing.join(' and '), fields: missing };
  if (!/^\d{4}$/.test(raw.year)) return { msg: 'Year must include 4 numbers', fields: ['year'] };
  var y = +raw.year, m = parseMonth(raw.month), d = /^\d{1,2}$/.test(raw.day) ? +raw.day : NaN;
  if (!(m >= 1 && m <= 12)) return { msg: 'Date of birth must be a real date', fields: ['month'] };
  if (!(d >= 1 && d <= daysIn(y, m))) return { msg: 'Date of birth must be a real date', fields: ['day'] };
  var date = { y: y, m: m, d: d };
  if (utc(date) > utc(localToday())) return { msg: 'Date of birth must be today or in the past', fields: ['day', 'month', 'year'] };
  return { ok: true, date: date };
}

grid.addEventListener('keydown', function (e) {
  var o = null;
  switch (e.key) {
    case 'ArrowRight': o = addDays(active, 1); break;    case 'ArrowLeft': o = addDays(active, -1); break;
    case 'ArrowDown':  o = addDays(active, 7); break;    case 'ArrowUp':   o = addDays(active, -7); break;
    case 'Home': o = addDays(active, -colOf(active)); break;
    case 'End':  o = addDays(active, 6 - colOf(active)); break;
    case 'PageDown': o = addMonths(active, e.shiftKey ? 12 : 1); break;
    case 'PageUp':   o = addMonths(active, e.shiftKey ? -12 : -1); break;
    case 'Enter': e.preventDefault(); choose(active); return;     // preventDefault also kills the keypress click
    case ' ': e.preventDefault(); spaceDown = true; return;       // Space: act on keyup
    default: return;
  }
  e.preventDefault();
  moveTo(o, true);                                                // re-render if the month changed, roving tabindex, focus
});
```

## Per surface

- **Alt. Ego (Astra onboarding).** Use the recipe's three fields for birth date and `type=time` + "I don't know" for birth time. Birth place is a combobox over a place list (`patterns/combobox.md`) that resolves to an IANA zone server-side. Store `birth_date date`, `birth_time time null`, `birth_time_known boolean`, `birth_place_id`, and never a `timestamptz` assembled on the device. Frame the ask the way Co-Star does: the data is the input the reading needs, and the reward is the chart (`co-star.md`; whether Co-Star's birth time is optional is UNVERIFIED). Say plainly that the time is optional and what it changes. Never let one user enter another's birth data without consent (`co-star.md`, "Add Manually"). If a booking-style date ever appears (Higher-Self session scheduling), use the recipe's grid. Zag `date-picker` is the adoptable machine if a range or multi-month view is needed, after Ultron review.
- **Next.js prod (Auctus portal, PropSignal, Wall Street OS).** For memorable dates: React Aria `DateField` (segments; via shadcn `--base aria` per `heroui.md`/`react-aria.md`), or three plain inputs plus the same validator. For scheduling: shadcn `Calendar` (react-day-picker 10.0.2, MIT) in a `Popover`, with **`timeZone`** set (read in `useEffect`) and `captionLayout="dropdown"` when the range spans years. Or React Aria `DatePicker` with `minValue`/`maxValue`/`isDateUnavailable` and `name` for an ISO submit. Convert `Date` → `'YYYY-MM-DD'` at the boundary with the local getters (`getFullYear/getMonth/getDate`), never `toISOString()`. Wall Street OS is the Mantine candidate if rebuilt (`mantine.md`); `@mantine/dates` covers deal-date ranges.
- **One-file tools / cockpits.** Native `type=date` and `type=time`. They're keyboard-typable on desktop Chromium and cost 0 KB. Paste the recipe grid only when the weekday must be visible.
- **Prototypes.** Native inputs, or shadcn `Calendar` if the prototype is about scheduling. Don't build segments.

## Sources

- https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/examples/datepicker-dialog/
- https://design-system.service.gov.uk/components/date-input/
- https://design-system.service.gov.uk/patterns/dates/
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/date
- https://registry.npmjs.org/react-day-picker/latest
- https://daypicker.dev/localization/setting-time-zone
- https://react-aria.adobe.com/DatePicker
- https://ui.shadcn.com/docs/components/calendar
- https://m3.material.io/components/date-pickers/guidelines (fetched; body empty, nothing cited from it)
- https://daypicker.dev/docs/time-zone (fetched; body empty, nothing cited from it)
