---
agent: vision
query: UI libraries batch 2. Framework-agnostic and CSS-only options that a no-build vanilla app could ADOPT (Ark UI / Zag.js, Open Props, Pico CSS), plus Mantine vs shadcn for operator apps and Recharts as the chart layer
date: 2026-10-16
mode: litreview
domain: software-engineering
top_finding: Alt. Ego can adopt a headless library after all. Zag.js ships an official vanilla adapter (`@zag-js/vanilla` 1.46.0, MIT), and a Zag dialog loaded into a single HTML file rendered with ARIA wired, scroll lock, Escape-to-close and focus return, at ~7–15 KB gzipped per machine. The same machines run in Next.js through Ark UI, so one behavior engine can serve both codebases. It isn't shippable until it's vendored, audited by Ultron and checked on a device.
applies_to: [alt-ego, auctus, general]
surface: .claude/skills/ui-libraries (references ark-zag, open-props, pico, mantine, recharts)
connects_to: [2026-10-16-ui-libraries-landscape, alt-ego, jarvis, auctus-systems-and-ops]
---

# UI libraries, batch 2: what a vanilla app can actually adopt

## Mode
Literature review plus one hands-on test. Five libraries, one researcher each. All nine
package versions were re-checked against the npm registry the same day, and Pico's archive
status was confirmed through the GitHub API.

## Answer
Batch 1 concluded that [[alt-ego]] can only *replicate* UI libraries. Batch 2 narrows that:
**framework-agnostic code that runs with no build step can be adopted.**

- **Zag.js** (Chakra Systems, MIT): `@zag-js/core` and `@zag-js/vanilla` 1.46.0, with Ark UI React
  5.39.3 on the same machines. The official vanilla adapter exports `VanillaMachine`,
  `normalizeProps` and `spreadProps`. In the tested dialog, the ARIA attributes were present before open, scroll locked
  on open, Escape closed it, and focus returned to the trigger. Initial focus into the dialog was inconclusive.
  Measured esm.sh bundles, gzipped: vanilla 6.9 KB, dialog 14.4 KB, tabs 6.4 KB, accordion 3.3 KB.
  The npm files use bare imports, so they have to be vendored or import-mapped. Zag rewrites element
  ids (`dialog:astra:trigger`), so style by `data-scope`/`data-part`. It has machines Radix and Base UI lack:
  Steps, Tour, Pin Input, Rating Group, Timer, Signature Pad.
- **Open Props** 1.7.23 (MIT; v2 is in beta, so pin exact): adopt only `easings` and `shadows`, about 8.6 KB raw.
  Tokens sit on `:where(html)` at zero specificity, so an app's own `:root` wins. Trap: the shadows
  switch to their dark values only under the OS `prefers-color-scheme: dark`, so a dark app on a light-mode phone renders
  near-invisible shadows unless `--shadow-color`/`--shadow-strength` are overridden. `animations`
  declares 23 global keyframes with no reduced-motion guard.
- **Pico CSS** 2.1.1 is **final. The repo was archived 2026-10-04.** Fine for internal one-file
  tools on a local copy. Banned from Alt. Ego, because its reduced-motion rule `!important`-overrides all
  animation and transition. Its best idea is ARIA attributes as the styling API, so state and visuals can't
  drift apart.
- **Mantine** 9.7.2 (MIT, React 19.2+, all client components). Pick it over shadcn only for a *new*
  operator app that needs three or more of forms, dates, toasts, ⌘K, advanced charts, calendar, rich text, dropzone or
  app shell, and where Tailwind isn't styling the components. `@mantine/hooks` and `@mantine/form` drop into any
  shadcn app. Version 9 ships an MCP server and Claude skills, which need a pinned version and an Ultron audit before install.
- **Recharts** 3.10.1 (MIT) is the layer shadcn charts wrap. In v3, use `var(--chart-1)`, not
  `hsl(var(--chart-1))`, and give the container a height or the chart renders blank. Avoid 3.0.1. Above
  ~10k marks (a rule of thumb, not an official limit), move to canvas. Alternatives: visx 4.0.0 (custom grammar), Observable
  Plot 0.6.17 (no release since 2025-02).

## Implications for Kenneth
- **Alt. Ego**: a Zag adoption spike (vendor, audit, on-device check) is the highest-value next
  step in the UI lane. It's a build, so it goes to PRISM/`altego-ui`.
- **Auctus / internal tools**: Pico for throwaway one-file pages. Mantine only for a new
  operator app. Recharts stays the dashboard default.

## Open questions
- Zag on iOS WKWebView: scroll lock with the keyboard open. Initial focus into the dialog.
- Whether Tailwind v4's default theme names collide with Open Props tokens.
