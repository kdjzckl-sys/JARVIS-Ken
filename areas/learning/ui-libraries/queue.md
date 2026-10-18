# UI Libraries — study queue

> One target per line, ranked. Top uncommented line goes next.
> Output of each item = one file in `.claude/skills/ui-libraries/references/`,
> following the template in the hub `SKILL.md`, plus a row in the hub's map.
> In lane: third-party UI libraries and design systems. Out of lane: Apple HIG
> (`apple-design` family), Alt. Ego look (`altego-ui/`), phone-app obligations
> (`app-ui/`).

## Batch 1 — 2026-10-16 (16 references)

# Headless: Radix, Base UI, React Aria, Headless UI.  [batch 1]
# Styled kits: shadcn/ui, HeroUI, Tremor, Origin UI.  [batch 1]
# Motion: Motion, Aceternity, Magic UI, Sonner/Vaul/cmdk.  [batch 1]
# Design systems: Material 3, Geist, Carbon, Fluent 2.  [batch 1]

## Batch 2 — 2026-10-16 (5 references)

# Ark UI / Zag.js.  [done - ADOPTABLE in Alt. Ego: official @zag-js/vanilla adapter, dialog tested working from a single HTML file in headless Chromium (ARIA wired, scroll lock, Escape, focus return). Blocked on: vendoring + Ultron audit + an on-device WebKit check of scroll lock with the keyboard open.]
# Open Props.  [done - adopt easings + shadows only (8.6 KB raw), inlined; the rest (animations, normalize, buttons) is global and unguarded. Shadows need --shadow-color/-strength overridden or they vanish in OS light mode.]
# Pico CSS.  [done - repo ARCHIVED 2026-10-04, 2.1.1 final. Fine for internal one-file tools on a local copy; banned from Alt. Ego.]
# Mantine.  [done - decision rule vs shadcn: new operator app + 3 or more of forms/dates/toasts/⌘K/advanced charts/calendar/RTE/dropzone/app shell + no Tailwind component styling. Don't migrate live apps.]
# Recharts (+ visx, Observable Plot).  [done - shadcn chart wrapper mapping; canvas above ~10k marks.]

## Batch 3 — 2026-10-16 (4 references)

# Zag adoption spike.  [ROUTED to PRISM 2026-10-16 - brief inbox/routed/2026-10-16-zag-vanilla-adoption-spike.md. Scratch copy only; verdict lands in altego-ui state. Not this lane's to build.]
# uPlot.  [done - high-rate time series tier, ~22 KB gz; npm 1.6.32 is 19 months old while master moves, so pin and trust the shipped .d.ts]
# Apache ECharts.  [done - chart-type tier (candlestick/heatmap/sankey); 177 KB gz floor even tree-shaken; CDN common build has no candlestick]
# Linear (studied).  [done - tokens from marketing-site CSS, theme = f(base, accent, contrast); the keyboard docs pages 404'd, so G-navigation is UNVERIFIED]
# Raycast (studied).  [done - ActionPanel ↵/⌘↵ rule + shared shortcut table, enforced by store review]
# Arc.  [dropped - The Browser Company moved focus to Dia; a studied product in maintenance teaches the past]

## Batch 4 — 2026-10-17 (6 references, done + ingested)

# Command-bar convention.  [ROUTED to ANVIL 2026-10-17 with the ingest gate - inbox/routed/2026-10-17-anvil-ingest-gate-and-command-bar.md; queued behind the Trading Floor UI build]
# Web Awesome.  [done - ADOPTABLE: vendored dist-cdn/, no import map; ~47 KB gz dialog; patch reduced-motion + 43px. Rule vs Zag: WA for closed widgets, Zag for own-markup/cinematic; one dialog engine per app. Shoelace archived.]
# Ionic.  [done - v9.0.8; not the shell; at most ion-modal sheet (~38 KB gz); steal the 4-line safe-area pattern; call @capacitor/app + keyboard directly]
# Konsta UI.  [done - 5.5.0; Konsta for few-screen React Capacitor demos, Ionic for real nav depth; source-measured iOS/MD numbers in the file]
# Data grids.  [done - TanStack v9 broke the v8 API; deal-book recipe TYPE-CHECKS against 9.3.1 (JARVIS ran tsc --strict + canary); AG Grid Enterprise $999/dev only for pivot/SSRM/xlsx/range]
# GSAP.  [done - free under Webflow's license, but no no-code animation builders; GSAP for scenes, Motion for component state; Remotion supported without plugins]
# Icons.  [done - Lucide default (ship ISC + Feather MIT notices); inline <symbol> sprite ~10 KB/40 icons; never icon fonts]

## Batch 5 — 2026-10-18 (closed)

# Zag-vs-Web-Awesome into PRISM.  [done - the spike had already landed 10-17 as SHIP-WITH-CONDITIONS (os/altego/MEMORY.md: Zag dialog+tabs bundle 23.3 KB gz, blocked on Ultron audit + device items). So the split rule now reads: Zag owns the dialog in Alt. Ego, and under one dialog engine per app, Web Awesome's dialog/drawer are out. WA's only remaining Alt. Ego case is widgets Zag doesn't cover well (color/time pickers, tag-input, rating), and each one is its own vendor + audit event. Handed to PRISM in inbox/routed/2026-10-18-resume-prism-csuite-ugc.md.]
# shadcn Data Table vs TanStack v9.  [done - shadcn docs ARE on v9 (useTable + tableFeatures + create*RowModel, apps/v4 pins ^9.0.0). Inverse trap: a fresh shadcn snippet breaks a v8 codebase. No repo under Downloads/ depends on @tanstack/react-table today. Recorded in data-grids.md + hub.]

## Batch 6 — candidates

Nothing ranked. The lane's next items are builds routed out (command bar → ANVIL; Zag vendor + audit → ANVIL/ultron via PRISM), not studies. Open a batch only when Kenneth names a library or a build hits a gap the skill doesn't cover.

## Next (from the 2026-10-18 build-out)

# Final verification run.  [DONE 2026-10-18 on Kenneth's "rerun": 144/144 runs, 46/46 mutants. Ran per-engine in foreground chunks (`--engines`, `--out`, mutate.mjs file filter) to fit ~0.3–1.6 GB free RAM.]
# axe-core layer.  [Spec'd in systems/accessibility.md §3a: install axe-core@4.14.0 outside the repo, add an optional --axe step to run.mjs. Covers what axe CAN see; the harness already covers 2.4.7 + 1.4.11 that it can't.]
# Device pass.  [Every recipe on one real iPhone (TestFlight via Codemagic) + one Android. The only real proof; clears most of the ~430 UNVERIFIED marks, which are device-only.]
# iOS floor decision.  [systems/ios-floor.md recommends 15.0 → 15.4 now. PRISM/Kenneth's call; kill condition in the file.]
# Wiki ingest.  [DONE 2026-10-18 on Kenneth's go-ahead: source page 2026-10-18-vision-ui-libraries-knowledge-base + 14 entity stubs + 2 concept stubs (ios-deployment-floor, recipe-verification-harness); 14 pages updated incl. Contradictions sections on batch 4 / web-awesome / ark-ui-zag; 0 dangling links; CRLF preserved.]
# World-name vocabulary.  [Recipes mix `higher`/`higher-self` and `brother`/`brotherhood`; systems/theme.md standardizes on astra | higher-self | brotherhood on <html>. Normalize the recipes to it (and re-run the harness) next session, and confirm what production Alt. Ego actually uses.]
# Remaining UNVERIFIED sweeps.  [geist.md (6), mantine.md (6), echarts.md (5), plus the new files' marks. One agent per file, primary sources only.]

## Later

Park UI (Ark + styled, Chakra team): only worth a file if the Zag spike succeeds
and a styled layer on the same machines is wanted for the Next.js side. (2026-10-18: the
spike succeeded with conditions. The second condition, a Next.js styled layer, isn't wanted yet.)

Chakra UI v3: deprioritized. Ark already gives its behavior layer, and shadcn
covers the styled kit.

## Maintenance

Re-verify version and status lines quarterly (next: 2027-01-16). Radix, Tremor and
Origin UI have each changed ownership or name in the last two years, so a
status line is a perishable fact, the same way a model pin is.
