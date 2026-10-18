# Stripe (studied product) — the reference for trustworthy, dense money UI, and for exposing a tiny token surface to customers

> Verified 2026-10-18 · evidence: Stripe's published docs (Stripe Apps design/style/patterns/components pages, Elements Appearance API, currencies page) and the accessible-color-systems blog post, all fetched this session · **No Stripe Dashboard CSS was pulled and the Dashboard was not run**, so every statement about the Dashboard's own look is UNVERIFIED · clean-room only (no Stripe logo, blurple, Söhne/Camphor, or copied code; the code below is original)

## What it is and why it's studied

Stripe publishes three kinds of design material: (1) **Stripe Apps**, a constrained UI kit for third-party extensions living inside the Dashboard (design guidelines, `style`, 50-odd components, 20-odd patterns); (2) the **Elements Appearance API**, a token model for restyling Stripe's embedded payment UI from the customer's side; (3) a blog post on its **accessible color system**. None of these is the Dashboard's source. They are the closest public evidence of how the Dashboard is meant to look and behave.

Why Kenneth studies it: the Auctus client portal (live Stripe billing, customers paying a $2,499 Diagnostic), Wall Street OS (deal book), and PropSignal are dense money/data surfaces where an unclear status, a misaligned number, or a vague error costs trust. Stripe's discipline is the useful part: **limit what authors can style, derive accessible pairs instead of letting people pick them, and write state messages by rule.**

## The patterns

### 1. Custom styling is intentionally limited, and the reason is contrast
Source: Stripe Apps design page. Verbatim: "Custom styling of UI elements is intentionally limited. This is to maintain platform consistency with core UI elements and to ensure a high accessibility bar. In particular, we limit the colors you can use for each element because color contrast is an important aspect of accessible UI." The one free choice is the **app indicator** (a color bar + icon, set by `brandColor` / `brandIcon` on `ContextView`): "you can select any color for the app indicator." Lesson: give customers exactly one place for brand color, and constrain everything else.

### 2. Styling is by token only, not by value
Source: Stripe Apps style page. `Box` and `Inline` take a `css` prop with token values; "you can't choose arbitrary font faces and styles. Use the `font` and `fontWeight` properties." Layout uses "stacks" (`stack: 'x' | 'y' | 'z'`, `gap`, `alignX`, `alignY`, `distribute`, `wrap`). Components other than Box/Inline have presets; "Some components style themselves automatically. For example, Chips automatically change their appearance depending on what callbacks they implement... you can't override these details." Lesson: affordance styling (what looks clickable) is owned by the component, not the page author.

### 3. Spacing is an 8-step named scale
Source: style page, fetched table: `0`=0, `xxsmall`=2px, `xsmall`=4px, `small`=8px, `medium`=16px, `large`=24px, `xlarge`=32px, `xxlarge`=48px. Sizing is fractions (halves, thirds, quarters, fifths, sixths, twelfths) plus `fill`, `min`, `max`, `fit`. The color and typography token tables did not survive the fetch (rendered empty), so type sizes, weights and color token values are UNVERIFIED here; read the live style page before quoting any.

### 4. Component inventory (what a money dashboard needs, nothing more)
Source: components page. Views: ContextView, FullPageView, OnboardingView, SettingsView, SignInView (FocusView is a child of ContextView). Layout: Box, DetailPage, Divider, OverviewPage. Navigation: Button, ButtonGroup (collapses into an overflow menu when space is limited), Link, Menu, Tabs. Content: Accordion, Badge, Banner, Chip, Code, DataTable, FocusView, Icon, Img, Inline, List, PropertyList (key-value pairs), Spinner, Table, TaskList, Toast, Tooltip. Forms: Checkbox, **CurrencyField**, DateField, DateRangePicker, FormFieldGroup, Radio, SearchField, Select, Switch, TextArea, TextField. Charts: BarChart, LineChart, Sparkline, MeterChart. Notable: money and dates are first-class field types, and there are two table components (Table, and DataTable with sorting, filtering, pagination).

### 5. DataTable: currency is a cell type, empty states are a prop
Source: DataTable page. It supports "column configuration, row actions, pagination, batch selection, and column reordering"; three pagination modes (uncontrolled, controlled, cursor); `batchable` + `onBatchChange` keyed by row `id`; column pinning. "Use the `currency` cell type to format numeric values as currency amounts. Set the `currency` prop to a default ISO 4217 currency code (for example, `USD`)... To override the currency on a per-row basis, set `currencyKey`." Lesson: the table formats money from (value, currency code) so a column cannot display a bare number. The page text did not state alignment or tabular-numeral rules (UNVERIFIED; see Gotchas).

### 6. View-state order: loading, then error, then empty, then content
Source: empty-state pattern. Verbatim table: zero results after a successful load = empty state; failed request = "Error state. Explain the failure and offer retry."; still loading = loading indicator. The page's code renders in that order and warns: the `emptyMessage` prop "doesn't render while the table is in a loading state." This is Raycast's no-flicker rule (see `raycast.md`) stated as a rule.

### 7. Empty-state copy rules (numbers are Stripe's)
Source: empty-state pattern. Title: "State what's missing. Use a short phrase with a period"; good = "No successful payments." Description: "Keep sentences under 14 words. Use active voice"; good = "Payments appear here after your first sale." Action text matches the title: "No customers yet" pairs with "Add customer," not "Get started." "No transactions" is less helpful than "No transactions yet." Filter-empty differs from true-empty: "Don't show a 'create first item' call to action when items exist but are filtered out" — show "No results match your filters." plus a "Clear filters" link. Section-level empties use a dashed 1px neutral border, `font: 'body'` title (no bold), `caption` secondary-colored description, centered.

### 8. Toast vs Banner, with hard limits
Source: communicating-state pattern. Toast: temporary, triggered by a user action, auto-dismisses; "fewer than four words on one line. The maximum character length for a toast is 30"; optional action; positioned at the bottom of the app drawer. Banner: persistent, can appear any time, dismissal requires an action, has title + body, "Required" action, sits under the drawer header; for "unexpected system-level requirements, changes, or issues."

### 9. Badge semantics are defined by required action, not by color
Source: Badge page (v9). Badges are read-only ("don't perform any actions"). Six types and their meanings, verbatim: Neutral = "no action required, everything is working as expected"; Info = "important attribute or a key state"; Positive = "no action required"; Negative = "Negative, important outcome or category, no action required"; Warning = "Needs immediate action, optional to resolve"; Urgent = "Needs immediate action, strong requirement to resolve." Lesson: split statuses by "does the user have to do something," and keep Negative (failed, refunded) separate from Urgent (act now). The components page adds that badges "indicate states that an item or object might move through."

### 10. Element-level behavior: one layout, many skins
Source: Appearance API. "The layout of each Element stays consistent, but you can modify colors, fonts, borders, padding, and more." See the token model section.

### 11. Money is integers in the minor unit
Source: currencies page. "All API requests expect `amount` values in the currency's minor unit"; `1000` = 10 USD, `10` = 10 JPY (zero-decimal); ISK and UGX are represented as two-decimal with decimals always `00`; HUF and TWD are zero-decimal for payouts only. Subscription charges allow zero amounts; minimum card charge shown for USD is 0.50. Lesson for display code: never store or compute money as floats, and never hardcode "divide by 100".

## The Appearance API as a token model

Source: Appearance API page (Payment Intents variant), all values below are from the page.

**Three layers, in this order:** (1) pick a **theme**: `stripe`, `night`, `flat`; (2) set **inputs/labels** and **variables**; (3) fine-tune with **rules** only if needed. "For complete control, specify custom CSS properties for individual components."

**Structural options:** `inputs: 'spaced' | 'condensed'` (default spaced); `labels: 'auto' | 'above' | 'floating'` (auto = above when spaced, floating when condensed).

**Variables behave like CSS custom properties** and can reference each other with `var(--myVariable)`, with one exception: "`colorPrimary`, `colorBackground`, `colorText`, `colorSuccess`, `colorDanger`, and `colorWarning` don't support `rgba()` or the `var(--myVariable)` syntax." (Stripe needs plain colors because it computes accessible companions from them.)

**The small surface (8 "commonly used"):** `fontFamily`, `fontSizeBase`, `spacingUnit`, `borderRadius`, `colorPrimary`, `colorBackground`, `colorText`, `colorDanger`. Docs example values: `colorPrimary '#0570de'`, `colorBackground '#ffffff'`, `colorText '#30313d'`, `colorDanger '#df1b41'`, `spacingUnit '2px'`, `borderRadius '4px'`. The long tail of "less commonly used" variables is 60+ (button, input, label, icon, tab, accordion, font-size ramp `fontSize3Xs`…`fontSize2Xl`, `gridColumnSpacing`, `gridRowSpacing`, `focusBoxShadow`, `focusOutline`).

**Derived, not chosen:** `accessibleColorOnColorPrimary`, `accessibleColorOnColorBackground`, `accessibleColorOnColorSuccess`, `...Danger`, `...Warning` ("the color of text appearing on top of any `var(--colorPrimary)` background"). `buttonColorText` defaults to `accessibleColorOnColorPrimary`. So the customer supplies a fill and Stripe supplies the readable text color on it. Also `fontSizeBase` advice: "Make sure that you choose a font size of at least 16px for input fields on mobile" (the iOS zoom-on-focus threshold; see `webview-ui`). `spacingUnit` is the single knob for density: "all other spacing is derived from" it.

**Rules are a deliberately weak escape hatch.** Selector = a public class name (`.Tab`, `.Label`, `.Input`) plus a documented state (`--selected`, `--invalid`), pseudo-class (`:hover`, `:focus`) or pseudo-element (`::placeholder`). Invalid, per the page: private classes or tag selectors, ancestor-descendant selectors (`.Tab .TabLabel`), and states a class doesn't support (`.Tab--invalid`). Each class "supports an allowlist of CSS properties," written camelCase. Bad-practice callout on the Picker: don't use "two equally weighted options or low-contrast colors" for active vs inactive.

**What it teaches for a white-label portal:** expose ~8 inputs (one brand color, background, text, danger, font family, base size, spacing unit, radius), derive everything else including every on-color, forbid alpha/var in the color inputs so you can compute contrast, ship 2-3 themes as starting points, and allow overrides only against a public, versioned class list with an allowlist of properties. The surface stays testable: 8 inputs x 3 themes is a matrix you can render and contrast-check in CI.

## Accessible color system method

Source: stripe.com/blog/accessible-color-systems (fetched). Stripe moved to **CIELAB** ("a perceptually uniform model"), built an in-house tool to adjust colors live, "translated their scales into Lab, then adjusted each hue so its perceptual lightness followed the same curve," keeping each hue's identity while giving "all hues uniform contrast." HSL is called flawed: "At the same level of mathematical lightness, yellow appears lighter than blue." The tool shaded unreachable combinations because "really dark yellow isn't actually a thing."

**The contract that makes it usable (the part to copy):** the scales are leveled so that **any two colors at least five levels apart are sufficient for small text, and at least four levels apart for icons and large text.** WCAG 2.0 thresholds cited: 4.5 (small text), 3.0 (large). Before the redesign, "none of the default text colors we were using for small text (except for black) met the contrast threshold." Badges were fixed by shifting both background and text "up one level." The post gives no L* values, hex codes, step counts or final contrast ratios (UNVERIFIED; do not quote any).

**Comparison with `radix-colors.md`:** same idea (perceptual leveling so step distance predicts contrast) and different guarantee. Stripe states it as a step-distance rule (5 levels = small text pass, 4 = large/icons) measured in WCAG ratios. Radix states fixed roles per step and an APCA guarantee: steps 11 and 12 reach Lc 60 and Lc 90 on a step 2 background (from `radix-colors.md`). Radix gives you 12 named roles (backgrounds 1-2, components 3-5, borders 6-8, solid 9-10, text 11-12); Stripe's published rule gives you a distance, so you build your own role names. For Kenneth: use Radix-style named steps for the product, and add Stripe's distance rule as a unit test.

## Dense table and money conventions

What is **verified** (sources above): amounts as minor-unit integers (currencies page); currency formatted from a code per column or per row (DataTable `currency` / `currencyKey`); loading, error, empty, content in that order; empty vs filtered-empty distinct; Badge meaning by required action; ButtonGroup collapses into an overflow menu; batch selection and pinned columns are table features.

What is **not verified in Stripe's pages** and is therefore Kenneth's own convention to decide (each marked UNVERIFIED as a Stripe claim): right-aligned numeric columns, `font-variant-numeric: tabular-nums` (a web platform feature, see `platform-css.md`; Stripe's fonts and whether the Dashboard uses it are unverified), the sign and parenthesis style for negatives, minus-sign glyph, the status-pill color values, row heights. The recipe below picks defaults and labels them as ours.

## The content voice in a financial product

All from the fetched pages: say what is missing, then what happens next ("Payments appear here after your first sale."); sentences under 14 words, active voice; action text echoes the title ("No customers yet." / "Add customer."); never promote in a title ("Try creating your first payment to get started!" is Stripe's own bad example); errors "explain the failure and offer retry"; toasts under 30 characters; banners carry a title, a body and a required action. Titles end in a period; this reads as statement, not marketing. No exclamation marks appear in any of Stripe's good examples (the one bad example has one).

## Replicate without the dependency

Clean-room. Original values, system font stack, no Stripe assets. All status text/background pairs below were checked with a WCAG 2.x relative-luminance script on 2026-10-18 (ratios in the comments). Targets are 48px; `:focus-visible` survives forced colors; motion respects reduced-motion.

### A. Money table row and status pills (plain CSS)

```html
<table class="money" aria-label="Invoices">
  <thead><tr><th scope="col">Invoice</th><th scope="col">Status</th>
    <th scope="col" class="num">Amount</th><th scope="col" class="num">Balance</th></tr></thead>
  <tbody>
    <tr><th scope="row"><a href="#">INV-0142</a></th>
      <td><span class="pill pill--positive">Paid</span></td>
      <td class="num"><span class="amt" data-minor="249900">$2,499.00</span></td>
      <td class="num"><span class="amt">$0.00</span></td></tr>
    <tr><th scope="row"><a href="#">INV-0143</a></th>
      <td><span class="pill pill--urgent">Past due</span></td>
      <td class="num"><span class="amt">$2,499.00</span></td>
      <td class="num"><span class="amt">$2,499.00</span></td></tr>
    <tr><th scope="row"><a href="#">CR-0007</a></th>
      <td><span class="pill pill--negative">Refunded</span></td>
      <td class="num"><span class="amt amt--neg"><span aria-hidden="true">&minus;</span><span class="sr">negative </span>$500.00</span></td>
      <td class="num"><span class="amt">$0.00</span></td></tr>
  </tbody>
</table>
```

```css
:root{
  --ink:#1c2128; --ink-2:#566070; --line:#dfe3e8; --bg:#fff;       /* 16.18, 6.36 on white */
  --focus:#1d5fd6;                                                  /* 5.74 on white */
  --sp:4px;                                                         /* the one density knob */
  /* pill pairs: text on fill, light mode (ratios) */
  --neutral-fg:#3d4552; --neutral-bg:#eceff3;   /* 8.38 */
  --positive-fg:#0a6135; --positive-bg:#e0f4e8; /* 6.59 */
  --negative-fg:#a1112d; --negative-bg:#fdeaed; /* 6.90 */
  --warning-fg:#7d4300;  --warning-bg:#fff1d6;  /* 7.03 */
  --info-fg:#0b4c97;     --info-bg:#e4eefc;     /* 7.19 */
  --urgent-fg:#fff;      --urgent-bg:#b3122f;   /* 6.90 */
}
@media (prefers-color-scheme:dark){:root{
  --ink:#e8ebf0; --ink-2:#9aa3b0; --line:#2c323b; --bg:#15181d;     /* 14.89, 6.98 on bg */
  --focus:#6aa0ff;
  --neutral-fg:#c3c9d3; --neutral-bg:#262b33;   /* 8.55 */
  --positive-fg:#6fdca0; --positive-bg:#10301f; /* 8.48 */
  --negative-fg:#ff9aa9; --negative-bg:#3d1119; /* 8.08 */
  --warning-fg:#ffc266;  --warning-bg:#38280a;  /* 8.92 */
  --info-fg:#8dbcff;     --info-bg:#10264a;     /* 7.70 */
  --urgent-fg:#fff;      --urgent-bg:#b3122f;   /* 6.90 */
}}
.money{width:100%;border-collapse:collapse;background:var(--bg);color:var(--ink);
  font:14px/1.4 system-ui,-apple-system,"Segoe UI",sans-serif}
.money th,.money td{padding:calc(var(--sp)*3) calc(var(--sp)*4);border-bottom:1px solid var(--line);
  text-align:left;vertical-align:middle;height:48px}
.money thead th{color:var(--ink-2);font-weight:600;font-size:12px;text-transform:none}
.money .num{text-align:right}
.amt{font-variant-numeric:tabular-nums lining-nums;font-feature-settings:"tnum" 1,"lnum" 1;white-space:nowrap}
.amt--neg{color:var(--negative-fg)}           /* the minus glyph carries meaning; color only reinforces */
.money a{display:inline-flex;align-items:center;min-height:48px;color:inherit;text-underline-offset:3px}
.money a:focus-visible{outline:2px solid var(--focus);outline-offset:2px}
.pill{display:inline-flex;align-items:center;gap:6px;min-height:24px;padding:0 10px;border-radius:999px;
  font-size:12px;font-weight:600;white-space:nowrap}      /* read-only: not interactive, so no 48px target */
.pill::before{content:"";width:6px;height:6px;border-radius:50%;background:currentColor}
.pill--neutral{color:var(--neutral-fg);background:var(--neutral-bg)}
.pill--positive{color:var(--positive-fg);background:var(--positive-bg)}
.pill--negative{color:var(--negative-fg);background:var(--negative-bg)}
.pill--warning{color:var(--warning-fg);background:var(--warning-bg)}
.pill--info{color:var(--info-fg);background:var(--info-bg)}
.pill--urgent{color:var(--urgent-fg);background:var(--urgent-bg)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media (forced-colors:active){.pill{border:1px solid CanvasText;background:Canvas;color:CanvasText}
  .pill::before{background:CanvasText}}
@media (prefers-reduced-motion:reduce){*{transition-duration:0s!important;animation-duration:0s!important}}
```

Rules this encodes: the pill word carries the status (color never alone); the six types follow Stripe's "action required?" split; amounts are right-aligned tabular numerals; negatives show a real minus sign and are spoken as "negative"; rows are 48px so the link target meets the floor; the pill is non-interactive, so it is exempt from 48px (make it a button and it is not). Format the string from integer minor units with `Intl.NumberFormat(locale,{style:'currency',currency})` and divide by `10 ** fractionDigits` taken from the formatter's `resolvedOptions()`, never a literal 100.

### B. A minimal "appearance" token surface for a white-label portal

```js
// appearance.js. Eight inputs, one theme choice, everything else derived.
const THEMES = {
  light: { colorBackground:'#ffffff', colorText:'#1c2128', colorDanger:'#a1112d' },
  night: { colorBackground:'#15181d', colorText:'#e8ebf0', colorDanger:'#ff9aa9' },
};
const hex = /^#[0-9a-f]{6}$/i;                     // plain hex only, like Stripe's color inputs
const lum = h => { const n=parseInt(h.slice(1),16);
  const f=c=>{c/=255;return c<=.04045?c/12.92:((c+.055)/1.055)**2.4};
  return .2126*f(n>>16)+.7152*f((n>>8)&255)+.0722*f(n&255); };
const ratio = (a,b) => { const [x,y]=[lum(a),lum(b)].sort((p,q)=>q-p); return (x+.05)/(y+.05); };
const onColor = bg => ratio('#ffffff',bg) >= ratio('#0b0b12',bg) ? '#ffffff' : '#0b0b12';

export function appearance({ theme='light', colorPrimary, fontFamily='system-ui, sans-serif',
  fontSizeBase=16, spacingUnit=4, borderRadius=8, ...over } = {}) {
  const t = { ...THEMES[theme], ...over };
  for (const c of [colorPrimary, t.colorBackground, t.colorText, t.colorDanger])
    if (!hex.test(c)) throw new Error('colors must be #rrggbb');
  const warn = [];
  if (ratio(t.colorText, t.colorBackground) < 4.5) warn.push('text on background < 4.5');
  if (ratio(onColor(colorPrimary), colorPrimary) < 4.5) warn.push('no accessible text color on colorPrimary');
  if (ratio(colorPrimary, t.colorBackground) < 3) warn.push('colorPrimary on background < 3 (focus ring / icon)');
  return { warn, vars: {
    '--c-primary':colorPrimary, '--c-on-primary':onColor(colorPrimary),   // derived, never customer-chosen
    '--c-bg':t.colorBackground, '--c-text':t.colorText, '--c-danger':t.colorDanger,
    '--c-on-danger':onColor(t.colorDanger),
    '--font':fontFamily, '--fs':Math.max(16,fontSizeBase)+'px',           // floor 16px: no iOS focus zoom
    '--sp':spacingUnit+'px', '--r':borderRadius+'px' } };
}
// const {vars,warn}=appearance({colorPrimary:'#1d5fd6'}); Object.entries(vars).forEach(([k,v])=>root.style.setProperty(k,v));
```

Decisions copied from the Appearance API: tiny primary surface; on-colors derived and never exposed; plain-hex color inputs so contrast is computable; a 16px floor on the base size for form fields. Decisions added: it returns warnings instead of silently rendering an unreadable theme. Not copied: the class-name rules layer; add it only when a real customer asks, with a public class list and a property allowlist.

## Gotchas

- **The Stripe Apps design tokens for type and color did not come through the fetch**, so no type size, weight, or hex from Stripe Apps appears here. The spacing table did.
- **Docs pages carry variants.** The Appearance API page and Badge/DataTable pages are versioned (`api-integration=checkout|paymentintents`, `app-sdk-version=8|9`); the unparameterized URL returns only an index. Cite the variant.
- **The Appearance API does not cover individual payment method Elements** such as `CardElement`; that uses the separate `Style` object (page note).
- **Rules cannot use descendant selectors.** `.Tab .TabLabel` is invalid; style the public class directly.
- **Brand color is not a text color.** A good brand fill can fail as text on white. Compute `onColor()` for text on the fill and check the fill against the background separately (the 3:1 check in `appearance()`).
- **Do not assume a Dashboard convention from the Apps kit.** Apps are third-party extensions in a drawer; the Dashboard's own table styling is UNVERIFIED.
- **Money is not a float.** 1099 minor units = 10.99; JPY has no decimals; ISK/UGX look two-decimal but are always `.00`. Reading fractional digits from `Intl`, not from code, handles both.
- **Do not put a "create first item" CTA on a filtered-empty table**; the data may exist (Stripe's own warning).
- **Bright pill fills fail in dark mode if reused.** The light pairs above invert to tinted-dark fills with light text; do not reuse the light hexes.

## Use / don't use per surface

| Surface | Use | Don't |
|---|---|---|
| **Auctus client portal** (Next.js, live Stripe billing, $2,499 Diagnostic) | The six-pill status set (Paid positive, Past due urgent, Refunded negative, Processing info, Draft neutral); empty copy by the 14-word rule ("Invoices appear here after your first purchase."); view-state order loading, error, empty, content; toast under 30 chars for "Receipt sent."; banner (title, body, required action) for a failed payment; amounts from integer cents via `Intl`. For Stripe Elements checkout, set the Appearance API `variables` to the portal's tokens (theme `flat` or `night` as a base, `fontSizeBase` at least 16). Treat card-entry copy, errors and totals as the highest-trust surface: no marketing voice. | Copy Stripe's blurple, logo, or Söhne; imply the portal is Stripe-made; restyle Elements through anything outside the documented API. |
| **Wall Street OS** (M&A deal book) | Right-aligned tabular numerals for EV, multiples, fees; `currency` + per-row currency code (deals in different currencies); real minus sign for negatives; pinned first column and batch selection; filtered-empty vs true-empty; PropertyList-style key-value panel for a deal summary; badge meaning by required action (stage vs "needs attention"). Combine with Linear's keyboard grammar (`linear.md`) and a grid from `data-grids.md`. | Rely on color alone for stage or risk; show a bare number with no unit or currency; float math on fees. |
| **PropSignal** | Same table/pill/format rules for price, rent, cap rate columns; Sparkline-style inline trend in a row; the 5-level distance rule as a test for any chart or heat color pair (`recharts.md`, `echarts.md`). | Use red/green as the only up/down signal. |
| **Cockpits / one-file tools** | Take the pill set and view-state order; keep Linear's density from `linear.md`. | Add a white-label token surface; they have one tenant. |
| **Alt. Ego** | The empty-state copy rules and toast length limit; the derived `onColor()` idea for the three ratified accents (text on accent fill is dark `#0B0B12`, per the contract). | Money-table density on a phone; any Stripe palette. |

## Sources (URLs fetched 2026-10-18)

- https://docs.stripe.com/elements/appearance-api and its Payment Intents variant https://docs.stripe.com/elements/appearance-api.md?api-integration=paymentintents
- https://stripe.com/blog/accessible-color-systems
- https://docs.stripe.com/stripe-apps/design
- https://docs.stripe.com/stripe-apps/style.md
- https://docs.stripe.com/stripe-apps/patterns · /patterns/empty-state.md · /patterns/communicating-state.md
- https://docs.stripe.com/stripe-apps/components.md · /components/badge.md?app-sdk-version=9 · /components/datatable.md?app-sdk-version=9
- https://docs.stripe.com/currencies.md
- Local references cited: `linear.md`, `raycast.md`, `radix-colors.md`
- Not fetched (UNVERIFIED claims above depend on these): Dashboard CSS, Stripe Sessions talks, other Stripe blog posts, `/stripe-apps/components/{table,propertylist,toast,banner}.md`, `/stripe-apps/patterns/{lists,filter-controls,loading}.md`
