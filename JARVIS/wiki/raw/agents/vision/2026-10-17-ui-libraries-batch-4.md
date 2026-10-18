---
agent: vision
query: UI libraries batch 4. Vanilla web components (Web Awesome / Shoelace), Capacitor mobile UI (Ionic, Konsta UI), data grids (TanStack Table v9 + Virtual vs AG Grid), GSAP after the Webflow license change, and icon sets (Lucide, Phosphor, Tabler, Heroicons)
date: 2026-10-17
mode: litreview
domain: software-engineering
top_finding: Alt. Ego now has two adoptable behavior layers with a split rule. Web Awesome (MIT, 73 free components, no-build via a vendored dist-cdn/ with no import map) handles closed widgets like dialog, drawer, toast and pickers. Zag handles anything that must carry the app's own markup and cinematic CSS. One dialog engine per app. Separately, TanStack Table went to v9 (2026-08) and broke the v8 API, so most copy-paste table code is now stale.
applies_to: [alt-ego, auctus, general]
surface: .claude/skills/ui-libraries (references web-awesome, ionic, konsta-ui, data-grids, gsap, icons)
connects_to: [2026-10-16-ui-libraries-landscape, 2026-10-16-ui-libraries-batch-2, 2026-10-16-ui-libraries-batch-3, alt-ego, auctus-systems-and-ops, jarvis]
---

# UI libraries, batch 4

## Mode
Literature review, one researcher per target. All 14 npm versions were re-checked the same day.
Shoelace's archive was confirmed through the GitHub API. JARVIS independently type-checked the data-grid recipe
(`tsc --strict` against TanStack Table 9.3.1, with a planted error caught). Byte figures were measured by the agents
with esbuild/gzip. Nothing was run on a device.

## Answer
- **Web Awesome** (`@awesome.me/webawesome` 3.14.0, MIT; Shoelace's successor; Shoelace is archived at 2.20.1).
  73 free components. Pro (17 tags including combobox, date-picker, data-grid and charts; 8 themes) is paid.
  No-build adoption works through a vendored `dist-cdn/` with no import map, about 47 KB gz for a dialog. Theme it through the
  *semantic* tokens (`--wa-color-brand-fill-loud`). Overriding the color scale does nothing. Gaps found in source:
  dialog and drawer ignore `prefers-reduced-motion`, and the default control height is 43px.
- **Ionic** (`@ionic/core` 9.0.8, MIT, OutSystems; v9 since 2026-08-19, needs Capacitor 7+): don't adopt it as an app shell.
  At most take `ion-modal` as a multi-stop sheet (~38 KB gz). Its safe-area pattern is four lines worth copying. It doesn't fix the
  Chromium WebView <140 `env()` 0px bug; it gives you a variable to fill.
- **Konsta UI** (5.5.0, MIT; Tailwind v4 + React 19 since 5.0): the fastest route to a native-feeling few-screen
  React Capacitor demo. Ionic is the choice when navigation depth is real. Source-measured: iOS navbar 44px, iOS tabbar 48/64,
  iOS list row 52px, large button 48px. Safe areas read 0px unless explicitly enabled.
- **TanStack Table v9** (9.3.1, GA 2026-08-04) **broke the v8 API**: `useReactTable` → `useTable`, explicit
  `tableFeatures`, `sortingFn` → `sortFn`, `pin('left')` → `pin('start')`. **AG Grid** 36.2.0: Community is MIT.
  Enterprise is $999 per developer perpetual and is needed for grouping, pivot, server-side rows, Excel export, range selection and clipboard.
- **GSAP** 3.15.0 now ships its former paid Club plugins (SplitText, MorphSVG and more) free under Webflow's
  Standard License. Commercial use is allowed with no attribution, but it's **barred in no-code visual animation builders that compete with
  Webflow**. Remotion supports GSAP timelines (`@remotion/gsap`), without plugins.
- **Icons**: Lucide 1.59.0 (ISC + MIT for its Feather-derived icons; ship both notices), Phosphor 2.1.10
  (6 weights, MIT), Tabler 3.49.0 (MIT), Heroicons 2.2.0 (MIT). In a no-build app, an inline `<symbol>` sprite
  costs about 10 KB for 40 icons, against about 300 KB for Lucide's icon font.

## Implications for Kenneth
- **Alt. Ego**: two adopt candidates, one dialog engine. PRISM's in-flight Zag spike should weigh Web Awesome
  for the dialog specifically. Icons are Lucide, re-weighted per world through stroke.
- **Auctus / WSO**: TanStack v9 for the deal book and the virtualized pipeline. GSAP for the marketing site. No
  "animation builder" product on GSAP.

## Open questions
- Whether shadcn's Data Table docs have moved to TanStack v9.
- Web Awesome Pro pricing. Ionic's reduced-motion behavior (not found in source).
