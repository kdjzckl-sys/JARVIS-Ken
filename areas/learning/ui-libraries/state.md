# UI Libraries — run log

> One entry per session, appended newest-last.

## 2026-10-16 — lane opened, batch 1 (16 references)

Kenneth asked to "go through UI/UX libraries and learn them so we can replicate
them or add them to the knowledge base." No list was named. Batch 1 was chosen
by fit to the stack: four headless, four Tailwind kits, four motion/effects, and
four reference design systems. Apple HIG was skipped because the `apple-design`
family already covers it.

**Output:** project skill `.claude/skills/ui-libraries/` (hub `SKILL.md` + 16
references, ~3,300 lines), which stark and dispatched agents load. This lane
holds principles/queue/sources/state. A landscape brief went to
`JARVIS/wiki/raw/agents/vision/` for the normal ingest path.

**Process note:** four batch agents (four libraries each) all stalled at the 600s
watchdog after writing 9 of 16 files. Relaunching as one agent per library, with a
~8-fetch budget and "write the file early, then improve it," finished all 7
remaining files. For research fan-out in this repo: **one target per agent, and
write before polishing.**

**Spot-check:** npm `latest` for motion 14.3.0, shadcn 4.22.0, @heroui/react
3.2.6, @base-ui/react 1.9.0, radix-ui 1.8.1, react-aria-components 1.22.1 and
@headlessui/react 2.2.10 all matched the reference headers. HeroUI's
Apache-2.0 LICENSE was confirmed in the repo.

### Findings that change a default

- **shadcn's default primitive base is Base UI (since 2026-07)**, not Radix.
  Scripts that run `init` non-interactively now get Base UI. Pin `-b radix` when
  extending a Radix codebase.
- **Origin UI is now coss ui** (Cal.com, on Base UI). The 600+ component Radix
  set is a frozen legacy snapshot. MIT only in `apps/origin` + `apps/ui`; the
  rest of the repo is AGPL-3.0.
- **Tremor's npm package is Tailwind v3 / React 18 only** and the copy-paste line
  hasn't been pushed since 2025-10. Copy files, never depend.
- **Vaul is unmaintained** (README says so). Don't adopt it; Base UI's Drawer
  or RAC 1.22's new Sheet replace it. Keep Vaul's release math as a recipe.
- **Aceternity's free tier is not MIT** (proprietary free-to-use, no
  redistribution). Magic UI's free tier is MIT. Prefer Magic UI when both have
  the effect.
- **`@material/web` is in maintenance mode** and `@vercel/geistcn` isn't on public
  npm. Both systems are token sources, not dependencies.
- **Most kits ship 32–36px controls** (Fluent default button 32px, coss 34–36px).
  Every adoption has to raise them to the 48px floor (`app-ui/principles.md`).

### Not done

- No recipe has run on a device. They are syntax-checked at most (the Sonner,
  Vaul and cmdk JS recipes pass `node --check`). This belongs in the same
  on-device session `altego-ui` and `mobile-shipping` are already blocked on.
- `UNVERIFIED` marks remain in 14 of 16 files (largest in `material-3.md` and
  `geist.md`). They are listed in each file and are not promoted into the hub.

## 2026-10-16 (later) — batch 1 ingested, batch 2 (5 references)

**Ingest:** wiki source page `2026-10-16-vision-ui-libraries-landscape`, concept
`ui-library-layers`, 16 library entity stubs, reverse links on `alt-ego` /
`auctus-systems-and-ops` / `jarvis`. No dangling links.

**Batch 2:** Ark/Zag, Open Props, Pico, Mantine, Recharts. One agent per library
with the write-early rule: **5/5 finished, 0 stalls.** That confirms the batch-1
process fix. All nine npm versions matched the registry, and Pico's archive was
confirmed through the GitHub API.

### The finding that changes the lane

**Alt. Ego can adopt a headless library.** `@zag-js/vanilla` (1.46.0, MIT) is an
official adapter. A Zag dialog in a single HTML file, loaded from esm.sh in headless
Chromium, rendered with ARIA wired, locked scroll, closed on Escape and returned
focus to the trigger. Initial focus into the dialog was inconclusive. Cost is ~7–15 KB
gzipped per machine. The same machines run in Next.js through Ark, so the two
codebases can share one behavior engine. **Not yet shippable:** it needs vendoring
(the npm files use bare imports), an Ultron audit, and an on-device WebKit check.
Batch 3 item 1 is that spike, routed to PRISM. Test page:
the session scratchpad `zag-dialog.html` (not kept in the repo).

### Other batch-2 facts that change a default

- **Pico was archived 2026-10-04.** 2.1.1 is final. Internal tools only, on a local copy.
- **Open Props shadows invert only under OS dark mode.** A dark app on a
  light-mode phone gets near-invisible shadows unless `--shadow-color`/`-strength`
  are overridden. v2 is in beta, so pin 1.7.23 exactly.
- **Mantine 9 ships an MCP server and Claude skills.** Not installed. They need a pin
  + Ultron audit per CLAUDE.md §6 before going anywhere near `.mcp.json`.
- **Recharts v3 + shadcn:** `var(--chart-1)`, not `hsl(var(--chart-1))`, and a
  container with no height renders blank. Avoid 3.0.1.

## 2026-10-16 (later) — batch 2 ingested, Zag spike routed, batch 3 (4 references)

**Ingest:** source `2026-10-16-vision-ui-libraries-batch-2` + 5 entity stubs; the
concept `ui-library-layers` gained a "vanilla-adopt exception" section, and batch 1's
claim was kept and marked superseded rather than overwritten. **Trap paid for:** the
batch-1 hub edit wrote an LF-only section into three CRLF pages (`alt-ego`,
`auctus-systems-and-ops`, `jarvis`). It was invisible until a CRLF-aware search
missed the heading, and it's fixed now. Any byte-level wiki edit has to detect the file's newline and use it.

**Zag spike:** routed to PRISM on Kenneth's "yes" (brief in `inbox/routed/`). The
seat was opened from inside a Claude session, so it can't be messaged. Read its
verdict in `areas/learning/altego-ui/state.md`.

**Batch 3:** uPlot, ECharts, Linear, Raycast. 4/4 finished; all four npm versions
matched. Two studied products done from public evidence only: docs, store
guidelines, the redesign post, and shipped *marketing-site* CSS. That CSS is not
the logged-in app's, and both files say so.

### What changes a default

- **Charts are now three tiers:** Recharts (<~10k marks) → uPlot (high-rate time
  series, ~22 KB gz) → ECharts (when the chart *type* is the need; 177 KB gz floor).
  Kenny's terminal and the trading-floor sim are uPlot-shaped. A candlestick
  pushes to ECharts, and its CDN `common` build doesn't include one.
- **A cockpit command-bar convention exists to adopt:** Raycast's ↵ = first action,
  ⌘↵ = second, plus Linear's select-then-letter grammar. Queued as a batch-4
  BUILD item for ANVIL, not done.
- **Theme generation over theme authoring:** Linear's three-input (base, accent,
  contrast) LCH generator replaced 98 variables per theme. That maps directly onto
  Alt. Ego's three world accents over one base. The tested OKLCH `generateTheme()`
  is in `linear.md`.

## 2026-10-17 — batch 3 ingested, batch 4 (6 references)

**Batch 4:** Web Awesome, Ionic, Konsta UI, data grids (TanStack Table v9 + Virtual
vs AG Grid), GSAP, icons. 6/6 finished, and all 14 npm versions matched. Shoelace's archive
was confirmed through the GitHub API.

**Verification done by JARVIS, not just the agents:** the data-grid deal-book TSX
passes `tsc --strict` against `@tanstack/react-table` 9.3.1 + react-virtual 3.14.21
+ React 19 types (shadcn imports stubbed). A planted canary error was caught, so it's
a real check. The scratch project is in the session scratchpad and not kept.

### What changes a default

- **Alt. Ego now has two adopt candidates, with a split rule.** Web Awesome (closed
  widgets: dialog, drawer, toast, tooltip, select, pickers; no import map needed) and
  Zag (own-markup, cinematic: tabs, accordion, menu, popover). One dialog engine
  per app. PRISM's Zag spike predates this; see batch 5, item 1.
- **TanStack Table is v9 and broke the v8 API** (`useTable`, explicit
  `tableFeatures`, `sortFn`, `pin('start')`). Any v8 snippet, possibly including
  shadcn's Data Table docs, is stale.
- **GSAP is free, with one bar:** no no-code animation builders. That rules out an
  Auctus "animation builder" client product. Reels are fine.
- **Never icon fonts in a packaged app:** a Lucide sprite is ~10 KB per 40 icons,
  against ~300 KB for its font.

### Repo incident (not this lane's, found by it)

A subagent noticed the skill folder was **untracked**. Cause: a stale zero-byte
`.git/index.lock` (5th recurrence) had blocked the auto-commit hook since
2026-10-15 03:33, leaving 806 files pending. That included this whole lane, the pivot decision and ~30
wiki pages. JARVIS removed it after confirming the only running git processes were
`--no-optional-locks` pollers. Logged in memory. The auto-clear routed to ANVIL on
10-09 never landed. (Fixed for real 10-17 by JARVIS: the hook now runs a detached
worker, so the 30 s timeout can't kill git mid-write. ANVIL accepted the healer change.)

## 2026-10-18 — batch 4 ingest confirmed, batch 5 closed

**Ingest check:** batch 4 is in the wiki (source `2026-10-17-vision-ui-libraries-batch-4`
+ entity stubs for web-awesome, ionic-framework, konsta-ui, gsap, lucide-icons,
tanstack-table). The skill has 31 references.

**Batch 5, both items closed without a study:**
- **Zag vs Web Awesome.** PRISM's spike had already returned **SHIP-WITH-CONDITIONS**
  on 10-17, before batch 4's split rule existed. Read together: Zag owns the Alt. Ego
  dialog, so under one dialog engine per app, Web Awesome's dialog and drawer are
  out. What's left for WA is the widgets Zag lacks (pickers, tag-input, rating), and
  each is a separate vendor + audit event. Handed to PRISM through its resume brief.
- **shadcn Data Table.** The docs are on TanStack v9 (`useTable`, `tableFeatures`,
  `create*RowModel`), and shadcn's `apps/v4` pins `^9.0.0`. The risk inverted: a fresh
  shadcn snippet fails in a v8 codebase. No repo under `Downloads/` depends on
  `@tanstack/react-table`, so there's nothing to migrate. Recorded in `data-grids.md` and the hub.

**Lane status:** study queue empty. Remaining work is builds already routed out
(command bar → ANVIL, Zag vendor + Ultron audit). The next quarterly status re-verify is 2027-01-16.
