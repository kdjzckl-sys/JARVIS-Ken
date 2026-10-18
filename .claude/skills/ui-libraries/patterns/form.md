# Pattern: Form (field anatomy, validation timing, error summary, submit)

> Verified 2026-10-18 · APG: none (APG has no form pattern; the contract comes from WCAG 2.2 SC 3.3.1 / 3.3.3 / 3.3.8, the WAI forms tutorial "User Notifications" page and the GOV.UK Design System error summary, error message, validation and question-pages guidance, all fetched this session) · recipe: recipes/form.html (harness status filled in by JARVIS)

This file is the decision layer. `references/platform-forms-input.md` already covers the field primitives: the Constraint Validation API, `inputmode`/`enterkeyhint`/`autocomplete` tokens, the OTP field and the keyboard-aware bottom bar, plus the iOS floor for each. This file doesn't repeat those recipes. It decides what a whole form does: where the label, hint and error go, when validation runs, what happens on submit, how server errors come back, and which library to use per surface.

**The six defaults this file sets:**
1. Visible label above every control, always. No placeholder-as-label, no floating label.
2. Order inside a field: **label, hint, error, control**, with `aria-describedby="hint error"` (the error id is there only while the error shows).
3. Validate **on submit first**. After the first submit, re-validate a field the user edited when they leave it. While they type, validation can **only clear** an error, never add one.
4. On a failed submit, show an **error summary** at the top that takes focus, with a heading and one link per error. Each link moves focus to its field. Also show the inline error next to each field.
5. **Never disable the submit button.** While a request is in flight, set `aria-disabled="true"` and ignore further activations.
6. Server errors map back to field names and go through the same paint path as client errors. Each one stays until the user changes that value.

## Pick the right pattern

| Situation | Answer | Not this | Why |
|---|---|---|---|
| 2–8 fields, one task (sign-up, contact, settings) | **One page, one submit, error summary** (this recipe) | Wizard | Fewer page loads. The summary covers every error in one place |
| Long or branching task (application, onboarding with conditional questions) | **One question per page** (GOV.UK question pages), each with its own summary | One long form | Each step validates small. GOV.UK says to put `(optional)` in the label, and for radios and checkboxes in the legend |
| One field that saves itself (rename, toggle a setting) | **Inline edit / switch** (`patterns/toggles.md`) | A form with Save | A form with a Save button suggests the change waits for Save |
| Search box | `<search>` / `role=search` + one field (`platform-forms-input.md` §9) | Error summary | An empty search isn't an error. Show the empty state instead (`patterns/feedback-states.md`) |
| Form inside an overlay | Same anatomy inside `patterns/dialog.md` or `patterns/sheet.md`; summary at the top of the dialog body | Toast for errors | A toast disappears, which is a time limit (WCAG 2.2.1, per CONTRACT wave-1 lessons) |
| A value from a fixed list | native `<select>` / radios (`patterns/select.md`) | free text + validation | Prevention beats correction. 3.3.3 still applies if you must accept text |
| Login | Same anatomy, plus 3.3.8: allow paste and password managers | CAPTCHA puzzle or "type the 3rd character" prompts | 3.3.8 AA: no cognitive function test unless one of its four exceptions applies |

**Validation strategy, the second decision:**

| Strategy | Who does it | Verdict |
|---|---|---|
| Submit only | GOV.UK: "Do not validate when the user moves away from a field" | Our first pass |
| Submit first, then blur for edited fields, then typing can only clear an error | ours (React Aria checks on commit/blur, Base UI's `onBlur` mode) | **Default** |
| Blur from first touch | React Aria custom `validate` ("after the value is committed (e.g. on blur)") | Too early: GOV.UK says it "can cause problems - especially for users who type more slowly" |
| Every keystroke | Base UI `validationMode="onChange"`; WAI keyup example (username availability) | Only for a live check the user asked for, announced politely once they stop typing |

## The contract

There's no APG pattern. The rules below come from the fetched WCAG Understanding pages, the WAI tutorial and GOV.UK.

| Part | Markup | Source |
|---|---|---|
| Field label | `<label for=id>` above the control, always visible | WAI tutorial uses `<label>` + `aria-describedby`. Placeholder-as-label is our rule (no research page fetched: UNVERIFIED as a citation) |
| Optional marking | `Company <span>(optional)</span>` inside the label; nothing on required fields | GOV.UK question pages: "add '(optional)' to the labels of optional fields"; "Never mark mandatory fields with asterisks" |
| Hint | `<p id=x-hint>` after the label, before the error | GOV.UK error-message example order (hint, error, input) |
| Inline error | `<p id=x-error><span class=vh>Error:</span> message</p>` after the hint, before the control | GOV.UK: message "after the question text and hint text"; visually hidden "Error:" prefix |
| Association | `aria-describedby="x-hint x-error"` (hint first) | GOV.UK example order (GOV.UK shows it in the example but doesn't state it as a rule); WAI: `aria-describedby="firstname_error"` |
| Invalid state | `aria-invalid="true"` on the control, removed when fixed | WCAG 3.3.1 lists ARIA21 "Using aria-invalid to Indicate An Error Field" as sufficient |
| Error in text, not only color | message text, plus red border or bar as a second cue | 3.3.1: "errors also be identified using text" |
| Error suggestion | say how to fix it ("like name@example.com") unless that weakens security | 3.3.3 AA, with the exception "unless it would jeopardize the security or purpose of the content" |
| Error summary | top of `main`, above the `<h1>` content, `tabindex=-1`, inner `<div role="alert">`, `<h2>There is a problem</h2>`, `<ul>` of `<a href="#field-id">` | GOV.UK error summary. Version 4.4.0 moved `role="alert"` inside the root "because JAWS would not read the whole summary". Focus must move to the summary |
| Summary wording | identical to the inline message | GOV.UK: summary messages "should match the wording of the inline error messages" |
| Summary links | single field: link to the field. Date and multi-input: link to the first field with the error. Radios and checkboxes: link to the first option | GOV.UK error summary |
| Page title | prefix `Error: ` while errors show | GOV.UK validation: "so screen readers read it out as soon as possible"; WAI: `<title>` "can be useful to indicate successes and errors" |
| Success | `role="status"` text, or a new heading or page | WAI: "Success messages are also important to confirm task completion" (via heading and title) |
| Submit | `<button type="submit">`, never `disabled`; `aria-disabled="true"` while busy | `patterns/feedback-states.md`: `disabled` "removes it from focus order, so focus falls to `<body>` mid-submit". None of the fetched pages (GOV.UK x4, WAI) mention disabling submit |
| Values on error | keep every value, valid and invalid | GOV.UK: "Keep both passing and failing answers" |
| Password field | `type=password`, `autocomplete="new-password"` (sign-up) or `"current-password"` (login), paste allowed, show/hide toggle | 3.3.8: blocking paste "would force the user to transcribe information and therefore fail this criterion"; show password "can improve the chance of success" (guidance, not a requirement) |
| Password toggle | `<button type=button aria-controls=pw aria-pressed=false aria-label="Show password">Show</button>` | `patterns/toggles.md`: toggle button = `aria-pressed`, and the label doesn't change with state (APG Switch rule applied to toggle buttons) |

**Keyboard and screen-reader contract**

| Input | Does | Note |
|---|---|---|
| Enter in a text field | submits the form (implicit submission) | Must hit the same handler, including the busy guard |
| Tab / Shift+Tab | DOM order: summary links (once shown), fields, toggle, submit | The summary sits before the form, so after it takes focus, Tab lands on the first link |
| Enter on a summary link | moves focus to the field and scrolls it into view | Handle the click in JS. A bare `#id` jump moves the scroll position and the sequential-focus start point but doesn't reliably focus the control in every engine (UNVERIFIED per engine) |
| Space on the checkbox or the toggle | toggles | Native |
| Screen reader on failed submit | hears the summary: heading, then the list | focus + `role=alert`. Double announcement in some screen readers is possible (UNVERIFIED; GOV.UK ships it anyway) |
| Screen reader entering an invalid field | hears label, "invalid", hint, "Error: message" | That's what the describedby order buys |

**Where APG and GOV.UK say nothing, and phones need more:** iOS has no Tab key, so the keyboard's previous/next arrows move between fields in DOM order (UNVERIFIED, not fetched), which is another reason the error goes before the control in the DOM. `enterkeyhint="next"` on every field but the last and `"done"`/`"go"` on the last (`platform-forms-input.md` §3). Android hardware back must not discard typed values (Capacitor back handling is in `patterns/sheet.md` / `webview-ui`).

## Numbers canon

| Thing | Value we choose | Evidence | Reason |
|---|---|---|---|
| Control font size | **16px** | Stripe Appearance: "choose a font size of at least 16px for input fields on mobile" (`stripe.md`); iOS zoom rule held UNVERIFIED in `platform-forms-input.md` §13 | Stops iOS focus zoom without `maximum-scale` (which fails 1.4.4) |
| Control height | **48px min** | CONTRACT floor; Pico's formula gives 50px at a 16px root (`pico.md`) | One height for inputs, buttons and the toggle |
| Checkbox | 24px box inside a **48px-tall label** | Pico's checkboxes are 1.25em (about 20px) and pass 2.5.8 only "via spacing or label" (`pico.md`) | The label is the target. The harness measures `label.check` |
| Password toggle | **72×48** min, inside the field's right edge | CONTRACT 48px | Fits the word "Show" at 16px |
| Label → hint/control gap | 4px; hint → control 8px | ours | Keeps the label visually attached to its control |
| Field → field | 24px | ours (Stripe `spacingUnit` drives all spacing, `stripe.md`) | One rhythm |
| Hint and error text | 15px, error weight 600 | Carbon `helper-text-01` is 12px (`carbon.md`) | 12px is too small on a phone; 15px keeps it under the 16px control size |
| Error cue | text + 4px left bar on the field + red border on the control | GOV.UK: "use a red border to visually connect the message and the question" | Width is ours |
| Error color on dark | `#FF8F8F` on `#0B0B12` | Carbon g100 `support-error` is `#fa4d56` (`carbon.md`) | Lighter than Carbon's for small text on near-black. Contrast is ours: about 9:1, computed (WCAG formula), worth re-checking |
| Helper color on dark | `#A9A6BD` | Carbon g100 `text-helper` `#a8a8a8` is 7.61:1 on `#161616` (`carbon.md`) | Same lightness, tinted |
| Focus ring | 3px `--w-accent`, offset 2px; `Highlight` in forced colors | CONTRACT | Survives forced colors |
| Busy button | 48px, 18px spinner, label kept, `aria-disabled` | `patterns/feedback-states.md` | Width stays stable; the button stays focusable |
| Password minimum | 8 characters | ours (NIST 800-63B min 8: UNVERIFIED, not fetched) | Don't add composition rules unless the backend has them |
| Email check | `type=email` + `/^[^\s@]+@[^\s@]+\.[^\s@]+$/` | `platform-forms-input.md` §1: `type=email` passes `a@b` | Server is the real check |
| Transition | border-color 150ms, none under reduced motion | CONTRACT ≤300ms | Harness settle budget |
| Server mock latency | 250ms | ours | Under the harness's 450ms settle |

## How the best libraries do it

| Library | Form API | Validation timing | Server errors | Error UI | Gets right | Gets wrong (for us) |
|---|---|---|---|---|---|---|
| **Platform** (`platform-forms-input.md`) | Constraint Validation API, `novalidate`, `setCustomValidity` | whenever you call it | `setCustomValidity(msg)` until cleared with `''` | browser bubble (suppress it) | Free and engine-wide at iOS 4–10.1 | Bubble text is the browser's wording. No summary, no cross-field rules |
| **React Aria** (Adobe) | `<Form validationErrors>`, `validationBehavior` `"native"` / `"aria"`, `<FieldError>` | Native constraints checked "when the user commits changes to the value (e.g. on blur) or submits the form". Docs imply native is the default: "By default, invalid fields block forms from being submitted." | `validationErrors` maps field `name` → messages, "displayed as soon as the `validationErrors` prop is set", cleared once the user modifies that field | `FieldError` with a render prop of validation details | Server errors clear on edit (our rule). Native blocks submit. Server Functions go to `action` with `useActionState`; Zod `flatten` for per-field errors | Commit/blur validation from first touch is earlier than GOV.UK. The docs don't cover focus on submit, and there's no summary component |
| **Base UI** (MIT, shadcn's default base per `select.md`) | `<Form errors actionsRef onFormSubmit validationMode>`, `<Field.Root name validationMode>` | `validationMode` default **`'onSubmit'`**; `'onBlur'` / `'onChange'`; Field overrides Form | `errors`: "Validation errors returned externally, typically after submission by a server or a form action" | `Field.Error` (props not on the fetched page: UNVERIFIED) | Submit-first default matches GOV.UK. Its `useActionState` + `'use server'` example and `z.flattenError(result.error).fieldErrors` mapping is exactly the Next.js shape | No error summary. Focus-on-submit not documented |
| **Radix Form** (`@radix-ui/react-form` **0.3.0**, MIT, pre-1.0) | Root, Field, Label, Control, Message, ValidityState, Submit | native validity; `Message match="valueMissing"` / `"typeMismatch"` / a function | `serverInvalid` on `Form.Field`; clear with `onClearServerErrors` on Root | `Form.Message` per state | Messages keyed by ValidityState flag, the same idea as our `MSG` table. "Focus is moved to the first invalid control" | 0.x after years: don't build prod on it. Focuses the field, not a summary. The docs don't state a status label (preview badge UNVERIFIED) |
| **Mantine** `@mantine/form` (`mantine.md`) | `useForm({ mode: 'uncontrolled', initialValues, validate })`, `getInputProps` | validate functions, async (`form.validating`) | set errors from the response (API not fetched: UNVERIFIED) | input `error` prop in `@mantine/core` | `schemaResolver(zodSchema, { sync: true })`: Zod v4 / Valibot / ArkType through Standard Schema with no resolver package. Peer is React only, so it works inside shadcn | Timing option names (`validateInputOnBlur` etc.) not in `mantine.md`: UNVERIFIED |
| **React Hook Form** (`react-hook-form` **7.90.0**, MIT, peer React 16.8–19) | `useForm`, `register`, resolvers | not fetched: UNVERIFIED | `setError` (UNVERIFIED) | yours | The incumbent under shadcn's Form (UNVERIFIED: shadcn docs not fetched) | Needs `@hookform/resolvers` for Zod (`mantine.md` lists this stack as what Mantine form replaces) |
| **Pico** (`pico.md`) | none (CSS) | n/a | n/a | `aria-invalid="true|false"` styles the field red or green and adds an icon | **The ARIA state is the styling API**, so look and a11y can't drift. We style from `aria-invalid` too | Green `aria-invalid="false"` on every valid field is noise. We remove the attribute instead |
| **Carbon** (`carbon.md`) | tokens | n/a | n/a | `text-helper`, `text-error`, `support-error` tokens | Named helper and error roles with contrast checked per theme | 12px helper text |
| **Stripe Appearance** (`stripe.md`) | Elements theming | n/a | n/a | `.Input--invalid` state, `colorDanger` | 16px field floor. Content rules: "explain the failure and offer retry", sentences under 14 words, no exclamation marks | `labels: 'floating'` in condensed mode: we don't take it |
| **GOV.UK Frontend** | server-rendered HTML + small JS | "Do not validate when the user moves away from a field" | always server-side: "You'll always need to carry out server side validation" | **error summary + error message**, the only library here that ships a summary | Researched in live services: "users understood what went wrong, knew how to fix the problem". Its wording rules | "Do not add 'required' to your input fields" (see below) |

**Where they disagree and which side we take:**

- **Focus target on a failed submit.** Radix and the WAI tutorial focus the first invalid control ("it is convenient to set the focus to the first `<input>` element that contains an error"). GOV.UK focuses the summary. **We take GOV.UK**: the user hears the error count and the whole list once, then picks a link. Focusing field 1 hides errors 2–4 from a screen-reader user until they tab into them. GOV.UK: "Always show an error summary ... even if there's only one."
- **Live region on the summary.** WAI: the summary container gets `role="alert"`. GOV.UK: inner `role="alert"` **and** focus. We copy GOV.UK's markup exactly because it's the version they fixed for JAWS.
- **Inline errors as live regions.** WAI uses `aria-live="assertive"` for blur feedback. We don't: blur errors only appear after a submit, the summary already announced them, and assertive interrupts the next field's label. `platform-forms-input.md` Recipe 1 used `role=status` on each error. This file overrides that for whole forms: one announcement, from the summary.
- **The `required` attribute.** GOV.UK: "Do not add 'required' to your input fields." The fetched page wants research on whether leaving it out hurts screen-reader users and gives no reason for the rule. We **keep `required`** because the Constraint Validation API's `valueMissing` depends on it and it exposes required-ness to assistive tech. With `novalidate` no browser bubble appears. Revisit if a VoiceOver test shows "invalid" announced on untouched empty fields (UNVERIFIED).
- **Floating labels.** Stripe offers `labels: 'floating'`. We don't: the label shrinks to small text inside the box, it depends on placeholder and autofill states, and it gives the error and hint no stable place (our rule; no research page fetched, UNVERIFIED as a citation).

## Phone specifics

- **Keyboard type and suggestions** come from `type` + `inputmode` + `autocomplete` (`platform-forms-input.md` §3–4). The recipe uses `type=email inputmode=email autocomplete=username autocapitalize=none spellcheck=false` on the email, which is also the account identifier. `username` + `new-password` is the pairing iOS uses for the strong-password flow (UNVERIFIED, inherited from §4). Use `autocomplete=email` when the email is only contact info.
- **16px controls** or iOS zooms the page on focus (§13, UNVERIFIED on device). Never "fix" it with `maximum-scale=1`.
- **Summary vs keyboard.** When the summary takes focus, the iOS keyboard closes (focus left a text field), so the summary is fully visible. When a summary link focuses a field, the keyboard opens because it's inside a user gesture (UNVERIFIED on iOS 15) and can cover the field. The recipe scrolls the whole `.field` (label, hint, error) into view before `focus({preventScroll:true})`. For a sticky bottom submit bar, use Recipe 3 in `platform-forms-input.md`.
- **`focus({preventScroll})`** on iOS 15.0 is UNVERIFIED (BCD not fetched for it). If it's ignored, iOS scrolls to the control instead, and the label may sit under the top edge. That's acceptable.
- **`scrollIntoView(true)`** (boolean form) is used rather than the options object so iOS 15 behaves the same.
- **VoiceOver/TalkBack:** inline errors sit before the control in DOM order, so swipe order reads label → hint → error → field. The hidden "Error:" prefix makes the message identifiable without color.
- **Password toggle on touch:** `pointerdown` → `preventDefault()` when the field is focused, so the tap doesn't blur the field and close the keyboard. The caret (`selectionStart/End`) is restored after the `type` swap. The password is re-hidden before submit so it isn't on screen during the request.
- **Android WebView** has no `one-time-code` autofill (§4). Login forms that add a code step use the paste path from Recipe 2 there.
- **Autofill styling** (`:-webkit-autofill` paints a light background on a dark field) needs an inset box-shadow override (UNVERIFIED, not fetched). Test with a saved credential.

## Failure modes

| Bug | Fix |
|---|---|
| Every empty required field turns red on first paint (`:invalid`) | Style from `aria-invalid`, which JS sets on submit. `:user-invalid` is iOS 16.5+ (`platform-forms-input.md` §2), so not today |
| Error appears while the user is still typing their email | Typing can only clear an error. New errors wait for blur (after the first submit) or submit |
| Error flashes on every Tab through untouched fields | Blur validates only edited fields, and only after the first submit |
| Submit disabled until the form is valid: the user can't find out why | Never disable. Submit shows the summary with every reason |
| `disabled` during the request drops focus to `<body>` | `aria-disabled="true"` + a guard in the submit handler (Enter in a field fires submit too) |
| Double submit on a slow network | Same `busy` guard. Not optimistic: account creation is server-assigned (`feedback-states.md`) |
| Summary links jump the scroll but focus stays on the link | `preventDefault` + `field.focus()` in a click handler |
| Field scrolled to the top edge with its label hidden | scroll the `.field` wrapper into view, then `focus({preventScroll:true})` |
| `setCustomValidity` error never clears | always `setCustomValidity('')` before re-checking (`platform-forms-input.md` gotcha 2) |
| `tooShort` doesn't fire for autofilled or programmatic values | explicit length check alongside `minlength` (the recipe does both) |
| Server error stays after the user fixes it | store `{value, msg}` and clear when the value differs (React Aria and Radix both clear server errors on edit) |
| Server errors shown as a toast or generic banner ("An error occurred") | map to field names and paint through the same function. GOV.UK: avoid "general messages" |
| Form cleared after an error | keep all values (GOV.UK) |
| Empty `aria-describedby` target or a hidden error still referenced | describedby lists the error id only while the error shows |
| Toggle label flips "Show"/"Hide" **and** `aria-pressed` flips | Pick one. We keep the name fixed ("Show password") and flip `aria-pressed` |
| Paste blocked on password or confirm-email fields | fails 3.3.8. Never block paste |
| "Please enter a valid email" | GOV.UK avoids "please" and "valid". Write "Enter an email address in the correct format, like name@example.com" |
| Error text only in red | text + bar + hidden "Error:" prefix (3.3.1) |
| Page title unchanged on error | `Error: ` prefix while errors show; restore on success |

## The recipe

`recipes/form.html` is a sign-up form: full name, email, password with show/hide, `Company (optional)`, and a terms checkbox. It uses `novalidate`, the Constraint Validation API with our message table, the error summary, server-error mapping (a mock rejects `taken@example.com`), a busy submit, and a success status. The test plan has 48 steps: an empty submit focuses the summary with 4 links; `aria-invalid` and the exact `aria-describedby` on each invalid field; the optional field is not invalid; submit is not `disabled`; the email link focuses the email; typing a valid email clears its error, its describedby and its summary entry; the toggle flips `aria-pressed` and `type` and keeps its label; fixing every field hides the summary; the server rejection comes back as a field error, summary focused with 1 link; editing clears it; the final submit shows "Account created".

**Feature-detection ladder.** None needed. Every API the recipe uses (`validity`, `setCustomValidity`, `validationMessage`, `FormData`, `closest`, `setSelectionRange`, Promises) is at or under iOS 15.0 (`platform-forms-input.md` floor table). `--floor` removes nothing it uses, so both runs take the same path. Two CSS points:
- `:focus` ring first, then `:focus:not(:focus-visible){outline:none}`. iOS 15.0 has no `:focus-visible` (15.4, per the harness's floor list), drops the second rule and keeps the ring.
- No `:user-invalid`, no `light-dark()`, no `oklch`. Hex tokens only.

**Key code** (the HTML file is the source of truth):

```html
<div class="summary" id="summary" tabindex="-1" hidden>
  <div role="alert"><h2>There is a problem</h2><ul id="summary-list"></ul></div>
</div>
<form id="signup" novalidate>
  <div class="field">
    <label for="email">Email address</label>
    <p class="hint" id="email-hint">We'll send a confirmation link here.</p>
    <p class="err" id="email-error" hidden><span class="vh">Error:</span> <span class="msg"></span></p>
    <input id="email" type="email" inputmode="email" autocomplete="username" autocapitalize="none"
           spellcheck="false" enterkeyhint="next" required aria-describedby="email-hint">
  </div>
  <div class="field">
    <label for="password">Password</label>
    <p class="hint" id="password-hint">8 characters or more. Pasting from a password manager is fine.</p>
    <p class="err" id="password-error" hidden>…</p>
    <div class="pw">
      <input id="password" type="password" autocomplete="new-password" minlength="8" required aria-describedby="password-hint">
      <button type="button" aria-controls="password" aria-pressed="false" aria-label="Show password">Show</button>
    </div>
  </div>
  <label for="company">Company <span class="opt">(optional)</span></label> …
  <button class="submit" type="submit">Create account</button>
  <p class="status" role="status"></p>
</form>
```

```js
function validate(el) {                       // Constraint Validation API + what it can't express
  el.setCustomValidity('');
  const s = serverErr[el.id];
  if (s && s.value === el.value) el.setCustomValidity(s.msg); else delete serverErr[el.id];
  if (!el.validity.customError) {
    if (el.id === 'email' && el.value && !el.validity.typeMismatch && !EMAIL.test(el.value.trim()))
      el.setCustomValidity(MSG.email.typeMismatch);
    if (el.minLength > 0 && el.value && el.value.length < el.minLength) el.setCustomValidity(MSG[el.id].tooShort);
  }
  if (el.validity.valid) return '';
  const f = FLAGS.find(k => el.validity[k]);
  return f === 'customError' ? el.validationMessage : (MSG[el.id][f] || el.validationMessage);
}
function paint(el, msg) {                     // aria-invalid + error + describedby "hint error"
  const err = $(el.id + '-error'), hint = $(el.id + '-hint'), ids = hint ? [hint.id] : [];
  err.hidden = !msg; err.querySelector('.msg').textContent = msg;
  if (msg) { el.setAttribute('aria-invalid', 'true'); ids.push(err.id); } else el.removeAttribute('aria-invalid');
  ids.length ? el.setAttribute('aria-describedby', ids.join(' ')) : el.removeAttribute('aria-describedby');
}
form.addEventListener('input', e => {        // typing can only CLEAR
  dirty[e.target.id] = true;
  if (hasError(e.target) && !validate(e.target)) { paint(e.target, ''); dropFromSummary(e.target.id); }
});
form.addEventListener('focusout', e => {     // blur: only after the first submit, only edited fields
  const el = e.target;
  if (!hasError(el) && !(submitted && dirty[el.id])) return;
  const msg = validate(el); paint(el, msg); if (!msg) dropFromSummary(el.id);
});
form.addEventListener('submit', e => {
  e.preventDefault(); if (busy) return; submitted = true;
  const errors = ORDER.map(id => ({ el: $(id), msg: validate($(id)) }));
  errors.forEach(x => paint(x.el, x.msg));
  const bad = errors.filter(x => x.msg);
  if (bad.length) { renderSummary(bad); summary.focus(); return; }    // title gets "Error: "
  hidePassword(); setBusy(true);                                       // aria-disabled, never disabled
  server(new FormData(form)).then(res => {
    setBusy(false);
    if (res.ok) return status.textContent = 'Account created. …';
    const mapped = Object.keys(res.errors).map(id => {                 // server errors → fields
      serverErr[id] = { value: $(id).value, msg: res.errors[id] };
      const msg = validate($(id)); paint($(id), msg); return { el: $(id), msg };
    });
    renderSummary(mapped); summary.focus();
  });
});
summary.addEventListener('click', e => {     // link → focus the field, label in view
  const a = e.target.closest('a[data-for]'); if (!a) return;
  e.preventDefault(); const el = $(a.dataset.for);
  el.closest('.field').scrollIntoView(true); el.focus({ preventScroll: true });
});
toggle.addEventListener('pointerdown', e => { if (document.activeElement === pw) e.preventDefault(); });
toggle.addEventListener('click', () => {     // fixed name, aria-pressed, caret kept
  const show = toggle.getAttribute('aria-pressed') !== 'true', had = document.activeElement === pw;
  const a = pw.selectionStart, b = pw.selectionEnd;
  pw.type = show ? 'text' : 'password'; toggle.setAttribute('aria-pressed', String(show));
  if (had) { pw.focus(); pw.setSelectionRange(a, b); }
});
```

Re-tint per world: `[data-world="higher-self"]{--w-accent:#6FE2FF}` / `[data-world="brotherhood"]{--w-accent:#E8B84B}`. Text on the accent fill (submit, pressed toggle) is `#0B0B12` because all three accents are light.

## Per surface

- **Alt. Ego production (vanilla, Capacitor, iOS 15.0 floor): the recipe ships as-is.** Every API is at or under iOS 15.0. The one optional enhancement is `:user-invalid`, blocked until the floor is iOS 16.5, and not needed because `aria-invalid` drives the styling. Pair it with Recipe 3 (keyboard-aware bar) from `platform-forms-input.md` when the submit is pinned to the bottom, and Recipe 2 for a code step. No form library: the 5 functions above replace one.
- **Next.js production (Auctus portal, PropSignal, Wall Street OS): verdict.**
  - **Server-action-first forms (sign-up, settings, intake):** Base UI `<Form errors={state.serverErrors} action={formAction}>` with `useActionState`, `'use server'`, and `z.flattenError(result.error).fieldErrors` mapping errors to each `Field.Root name`. Its `validationMode` default `'onSubmit'` matches our timing. Set `validationMode="onBlur"` only after the first submit if you want our full rule (doing that per submit is your code; UNVERIFIED whether Base UI supports switching it mid-life cleanly). React Aria's `<Form validationErrors>` + `useActionState` is the equal alternative when the page already uses React Aria.
  - **Heavy client forms (arrays, dependent fields, async checks):** `@mantine/form` + `schemaResolver(zodSchema, { sync: true })` (no resolver package, peer React only, fine inside shadcn per `mantine.md`), or `react-hook-form` 7.90.0 + `@hookform/resolvers` if the codebase already uses shadcn's Form (that shadcn Form is RHF-based is UNVERIFIED this session). Don't migrate a working RHF form just for this.
  - **In every case:** one Zod schema shared by the client check and the server action, and server validation always (GOV.UK: "You'll always need to carry out server side validation"). **No library ships the error summary**: none of the fetched React Aria, Base UI or Radix docs mention one. Render it yourself from the same errors object, focus it after submit with a ref, and copy GOV.UK's markup. Don't build on Radix Form (0.3.0). The submit button uses the busy pattern from `feedback-states.md` (`aria-disabled`), not `disabled={pending}`. `useFormStatus` for the pending flag is UNVERIFIED (not fetched).
- **Internal one-file tools:** native fields + Pico-style `aria-invalid` CSS. Keep the summary even internally; it costs 30 lines. Blur validation from first touch is acceptable for dense power-user tools.
- **Prototypes:** React + the vanilla logic, or Base UI Form. Don't add RHF for a 3-field demo.
- **Marketing (Auctus site):** one or two fields (email, maybe name). No summary needed for a single field: put the inline error under it and focus the field. Server validation in the endpoint. No client JS validator beyond `type=email` + `novalidate` + this file's paint function if needed.

## Sources

Fetched this session (2026-10-18):

- https://design-system.service.gov.uk/components/error-summary/
- https://design-system.service.gov.uk/components/error-message/
- https://design-system.service.gov.uk/patterns/validation/
- https://design-system.service.gov.uk/patterns/question-pages/
- https://www.w3.org/WAI/tutorials/forms/notifications/
- https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html (SC 3.3.1)
- https://www.w3.org/WAI/WCAG22/Understanding/error-suggestion.html (SC 3.3.3)
- https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html (SC 3.3.8)
- https://react-aria.adobe.com/forms (redirected from react-spectrum.adobe.com/react-aria/forms.html)
- https://base-ui.com/react/components/form
- https://www.radix-ui.com/primitives/docs/components/form
- https://registry.npmjs.org/@radix-ui/react-form/latest (0.3.0, MIT)
- https://registry.npmjs.org/react-hook-form/latest (7.90.0, MIT)

Repo references cited by file name: `references/platform-forms-input.md`, `references/{react-aria,base-ui,mantine,radix,pico,carbon,stripe}.md`, `patterns/{feedback-states,toggles,select,dialog,sheet}.md`, `areas/learning/ui-libraries/CONTRACT.md`, `recipes/run.mjs` (floor shim and step semantics).
