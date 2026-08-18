---
agent: claude-code-main-session
provenance: authored in a main session on 2026-08-18; the vision agent type was not dispatchable. NOT vision's work.
query: which table / server-state / charting / virtualization libraries are worth adopting for Kenneth's data-dense surfaces (deal pipeline, markets terminal, network CRM, fleet cockpit, loop dashboard), measured against the actual row counts, poll intervals and render paths in jarvis-ui and wall-street-os
date: 2026-08-18
mode: dossier
domain: frontend-architecture
top_finding: "Adopt none of them now. Measured on disk: the densest surface in the fleet is the /pipeline `sourced` column at 700 cards (of 860 deals in a 939,713 B `deals.json`), and it is ALREADY virtualized — `DealCard.tsx:218-222` sets `content-visibility:auto` + `contain-intrinsic-size:0 104px`, which is Baseline-newly since 2025-09-15 and does the exact job `@tanstack/react-virtual` (7,374 B gzip) or `react-window` (3,323 B gzip) would do, for zero bytes. TanStack Table is unjustified because there is NO user-facing sort UI in the entire repo to replace (grep for `onClick` on `<th>`, `aria-sort`, `sortKey`, `setSort` across `app/` + `components/`: zero hits) — the existing logic is 5 `.sort()` and ~10 `.filter()` calls inside `useMemo`, and v8's last release was 2025-04-14 (16 months stale) while v9.0.0 shipped 2026-08-04 (14 days old), the worst possible adoption window. TanStack Query's headline feature — request dedup — has zero addressable duplication here: every endpoint fetched by two components is split across two different routes (`/api/agents` = AgentFleetPanel on `/` + RollupClient on `/dash`; same for `/api/kpis`, `/api/goals`, `/api/leads`, `/api/markets/quotes`), so no two pollers for one endpoint are ever mounted at once. Recharts is a hard reject on supply chain alone: 107,282 B gzip (63% of the `three@0.169` chunk Kenneth already ships) and a 42-package tree that drags in `@reduxjs/toolkit@2.12.0`, `redux`, `react-redux`, `immer` and 11 `d3-*` packages. Tremor is unusable: `@tremor/react@3.18.7` peer-requires `react@^18.0.0` and ERESOLVEs against jarvis-ui's React 19; last repo push 2025-10-10. The ONE thing worth taking is a ~20-line hand-rolled `usePoll` hook that adds the two things every one of the 25 `setInterval` sites is missing — a `visibilitychange` pause (zero implementations in the repo today) and exponential backoff on error — which is the 5% of TanStack Query that actually applies, at 0 B of dependency."
applies_to: [jarvis, wall-street-os, auctus, general]
connects_to: [2026-08-18-react-animation-motion-vs-css-rsc-boundary, 2026-08-17-shadcn-radix-vs-handrolled-component-ownership, 2026-08-18-tailwind-v4-migration-css-first-config, 2026-08-09-version-range-lockfile-node-modules-drift, 2026-07-15-dependency-supply-chain-lockfile-scanners, library-drift-governance, jarvis, auctus-systems-and-ops]
---

# Tables, Server State, Charts and Virtualization for Data-Dense Surfaces

**Adopt none of the four library categories. Hand-rolled is correct here, and the code is already better than the brief assumed.** The densest surface in the fleet — the `/pipeline` `sourced` column at **700 cards** — is already virtualized with `content-visibility: auto`, so the virtualization libraries have nothing to virtualize. TanStack Table would add 14–15 KB gzip of sorting/filtering machinery to a codebase that exposes **zero** user-facing sort controls, and its two available majors are respectively 16 months stale (v8, last release 2025-04-14) and 14 days old (v9.0.0, 2026-08-04). TanStack Query's dedup, its single most-cited benefit, addresses **zero** real duplication because no endpoint is ever polled by two simultaneously-mounted components. And Recharts costs 107,282 B gzip and installs Redux into a repo that has no state manager. **The only genuine gap is a ~20-line `usePoll` hook: not one of the 25 `setInterval` sites pauses when the tab is hidden, and not one backs off on error.** Write that; ship nothing else.

---

## `VERIFY:`

**CONFIRMED — measured on disk, 2026-08-18.** Bundle sizes: esbuild 0.28.1, `--bundle --minify --format=esm --target=es2020`, `react`/`react-dom`/`react/jsx-runtime` externalized, then `gzip -9`. Same harness shape as the companion animation and Radix briefs, so the numbers are comparable to theirs.

| Entry (realistic import set) | min | **gzip -9** | vs `three@0.169` (169,875 B) |
|---|---|---|---|
| `@tanstack/react-table@8.21.3` — `useReactTable` + core/sorted/filtered row models + `flexRender` | 53,395 B | **14,218 B** | 8.4% |
| `@tanstack/react-table@9.1.2` — `useTable` + core/sorting/filtering features + row models + `flexRender` | 48,649 B | **14,980 B** | 8.8% |
| `@tanstack/react-table@9.1.2` — `useTable` + `stockFeatures` (the "just give me everything" import) | 105,042 B | **28,174 B** | 16.6% |
| `@tanstack/react-query@5.101.4` — `QueryClient` + `QueryClientProvider` + `useQuery` | 37,160 B | **11,238 B** | 6.6% |
| `@tanstack/react-virtual@3.14.10` — `useVirtualizer` | 24,005 B | **7,374 B** | 4.3% |
| `react-window@2.3.0` — `List` | 8,420 B | **3,323 B** | 2.0% |
| `recharts@2.15.4` — `LineChart`+`Line`+`XAxis`+`YAxis`+`Tooltip`+`ResponsiveContainer` | 391,300 B | **107,791 B** | 63.5% |
| `recharts@3.10.1` — same import set | 363,850 B | **107,282 B** | 63.2% |
| `@visx/scale` + `@visx/shape` + `@visx/axis` @4.0.0 — `scaleLinear`/`scaleTime`/`LinePath`/`AreaClosed`/`AxisBottom`/`AxisLeft` | 77,493 B | **26,900 B** | 15.8% |
| `@tremor/react@3.18.7` | — | **not measurable** | ERESOLVE against React 19 |

The `three@0.169` baseline (169,875 B gzip, chunk `9d78c252-*.js`) is carried over from the companion animation brief, measured on Kenneth's own `.next` build.

**CONFIRMED — dependency trees** (`npm i --package-lock-only`, count of non-root entries in the resulting `package-lock.json`):

| Package | transitive packages |
|---|---|
| `@tanstack/react-query@5` | **3** |
| `react-window@2` | **4** |
| `@tanstack/react-table@8` | **5** |
| `@tanstack/react-virtual@3` | **5** |
| `@tanstack/react-table@9` | **8** |
| `@visx/shape@4` | **33** |
| `recharts@3` | **42** |
| `recharts@2` | **44** |
| `@visx/xychart@4` | **66** |
| `@tremor/react@3` | **ERESOLVE** (`peer react@"^18.0.0"`) |

**CONFIRMED — `recharts@3.10.1` resolved tree contains** (full lockfile read): `@reduxjs/toolkit@2.12.0`, `redux@5.0.1`, `redux-thunk@3.1.0`, `react-redux@9.3.0`, `reselect@5.2.0`, `immer@11.1.17`, `es-toolkit@1.51.0`, `victory-vendor@37.3.6`, `decimal.js-light@2.5.1`, `eventemitter3@5.0.4`, `tiny-invariant@1.3.3`, `use-sync-external-store@1.6.0`, `internmap@2.0.3`, and 11 `d3-*` packages (`d3-array`, `d3-color`, `d3-ease`, `d3-format`, `d3-interpolate`, `d3-path`, `d3-scale`, `d3-shape`, `d3-time`, `d3-time-format`, `d3-timer`) plus 10 `@types/d3-*` shipped as **runtime** deps via `victory-vendor`.

**CONFIRMED — OSV advisory scan** (`api.osv.dev/v1/query`, npm ecosystem, 2026-08-18): **no advisories** for `@tanstack/react-table`, `@tanstack/table-core`, `@tanstack/react-query`, `@tanstack/query-core`, `@tanstack/react-virtual`, `react-window`, `recharts`, `@visx/shape`, `@tremor/react`, `@reduxjs/toolkit`, `react-redux`, `d3-scale`, `victory-vendor`. **`immer` has three:** GHSA-33f9-j839-rf8h and GHSA-c36v-fmgq-m8hx (introduced 7.0.0, fixed 9.0.6) and GHSA-9qmh-276g-x5pj (introduced 7.0.0, fixed 8.0.1). Recharts 3 resolves `immer@11.1.17` and is therefore **not** affected today — but it is a package Kenneth would newly own the patch surface for.

**CONFIRMED — release dates** (registry `time` field): `@tanstack/react-table` 8.21.3 = **2025-04-14**, 9.0.0 = **2026-08-04**, 9.1.0 = 2026-08-07, 9.1.2 = **2026-08-09**. `react-window` 1.8.11 = 2024-12-17, 2.0.0 = **2025-08-28**, 2.3.0 = 2026-07-20.

**CONFIRMED — repo health** (api.github.com, 2026-08-18):

| Repo | stars | open issues | last push | license |
|---|---|---|---|---|
| TanStack/query | 50,157 | 173 | 2026-08-18 | MIT |
| TanStack/table | 28,345 | 60 | 2026-08-18 | MIT |
| recharts/recharts | 27,505 | 438 | 2026-08-18 | MIT |
| airbnb/visx | 21,007 | 148 | 2026-06-22 | MIT |
| bvaughn/react-window | 17,202 | 1 | 2026-07-20 | MIT |
| TanStack/virtual | 7,070 | 109 | 2026-08-18 | MIT |
| tremorlabs/tremor | 3,567 | 29 | **2025-10-10** | Apache-2.0 |

**CONFIRMED — source-read, `@tanstack/query-core@5.101.4`, `build/modern/`:** `retryer.js:86` → `config.retry ?? (isServer() ? 0 : 3)`; `retryer.js:8` → `Math.min(1e3 * 2 ** failureCount, 3e4)` (exponential backoff, capped at 30 s); `removable.js:19-21` → `gcTime` default `5 * 60 * 1e3` on client, `Infinity` on server; `focusManager.js:12` registers a `visibilitychange` listener; `onlineManager.js:11-13` registers `online`/`offline` listeners; `mutation.js:83` → mutation `retry` default `0`.

**CONFIRMED — `"use client"` footprint** (grep across the installed package, not just `dist/`): `@tanstack/react-query` **60** files, `@tanstack/react-table` **5**, `react-window` **2**, `@tanstack/react-virtual` **0**, `recharts` (2 and 3) **0**, `@visx/shape` **0**.

**CONFIRMED — webstatus.dev API, queried 2026-08-18:** `content-visibility` is Baseline **"newly available"** since **2025-09-15**. `contain-intrinsic-size` is Baseline **"widely available"** since **2023-09-18**.

**CONFIRMED — Kenneth's code and data, measured:** see §1 in full. Headlines: `areas/auctus/lambo/deals.json` = **939,713 B / 860 deals** (`sourced` 700, `contacted` 159, `proposal` 1). `areas/learning/bmw/performance.jsonl` = **860 lines**, `dyno` = **859**. `areas/network/contacts/` = **107** `.md` files. `config/markets.ts` declares **48** quote instruments. `areas/auctus/bmw/2026-07-31-ny-outer-ring-registry-queue.csv` = 384 lines, `areas/auctus/lambo/cold-call-queue.csv` = 535, `log.csv` = 840. **25** `setInterval` sites. **Zero** `visibilitychange`/`document.hidden` handlers. **3** files use `AbortController`. **Zero** sortable table headers.

**CORRECTED — the brief's premises, checked:**
- **Poll intervals: the supplied list is exactly right.** Grepping every `setInterval` across `app/`, `components/`, `hooks/`, `lib/` yields 1000, 4000, 6000, 8000, 10000, 15000, 20000, 30000, 60000, 300000 (`5 * 60_000`), 600000 (`10 * 60_000`), 3600000 (`60 * 60_000`) and no others. The 1 s is `Header.tsx:11`, a wall clock. **Fastest data poll is 4 s**, at four sites. Confirms the sibling run.
- **`useFrame` count: the supplied "14 sites" is wrong — it is 6.** `grep -rn useFrame` returns 15 textual hits, but 4 are `import` statements, 4 are comments, and 1 is in `globals.css`. The actual `useFrame(...)` **call sites are 6**, in 4 files: `AgentNetwork.tsx:209,413,489`, `AgentOrb.tsx:274`, `ConnectionLine.tsx:137`, `Orb.tsx:226`. The conclusion the sibling drew from it still stands and is arguably stronger: `AgentOrb` and `ConnectionLine` are per-instance components, so the *runtime* callback count scales with agent/link count while the pollers stay flat. R3F remains the frame-budget competitor; polling is not.
- **Row counts: the brief was right to demand measurement — the answer is 860 deals, of which 700 land in ONE column, and it changes the virtualization verdict from "obviously adopt" to "already solved."** See §3.

**UNVERIFIED — do not treat as rules:**
- **The DOM-node threshold in §3 is reasoned, not benchmarked.** I counted JSX elements statically (`DealCard.tsx` = 36 open tags) and multiplied. I did **not** run a browser profile, measure layout/paint time, or A/B `content-visibility` against `useVirtualizer` on the real 700-card column. Treat "700 cards × ~36 nodes ≈ 25,000 nodes would jank without `content-visibility`" as a **plausible estimate**, and the claim that `content-visibility` fully closes that gap as **the browser vendors' documented contract, not my observation.**
- **All bundle numbers are esbuild with React externalized, not Next's webpack/turbopack pipeline.** Next will chunk, minify and concatenate differently. Same caveat the animation and Radix briefs carry. The *ratios* between libraries are the durable finding; the absolute bytes are indicative.
- **`recharts` ships no `"use client"` directive at all** (0 files). I infer from this that the consumer must add the boundary themselves — every `<LineChart>` must live under a `"use client"` file. I did **not** build a Next 15 app to confirm the error mode. It is consistent with recharts' `ResponsiveContainer` using `useState`/`useEffect` (3 files in `es6/component/` do), which cannot run in an RSC.
- **TanStack Table v9's stability.** 9.0.0 is 14 days old at the time of writing. I read its export surface (`useTable`, `stockFeatures`, feature-object composition — a genuine API break from v8's `getCoreRowModel()` style) but have **no data on its bug rate, migration-guide completeness, or whether v8 will receive security backports.** Treat "v9 is not a safe adoption target yet" as a **judgment about release age**, not an observed defect.
- **No CVE/advisory scan of the `d3-*` or `victory-vendor` trees beyond the direct OSV queries listed above**; I did not walk every transitive edge of the 42-package recharts tree.
- **Zero WebSearch/WebFetch calls were spent on this brief.** Everything above came from the local filesystem, the npm registry, api.github.com, api.osv.dev and api.webstatus.dev via `curl`. Nothing here rests on a vendor marketing page or a blog post. The flip side: **no upstream docs, changelogs, RFCs or issue threads were read**, so anything about *intended* behavior or roadmap is absent by design.

---

## 1. What is actually on screen — counted

### 1a. The data

| Source | Measured | Note |
|---|---|---|
| `areas/auctus/lambo/deals.json` | **939,713 B, 860 deals** | `sourced` 700 · `contacted` 159 · `proposal` 1 |
| `areas/internships/lambo/deals.json` | 79 B, **0 deals** | empty pipeline |
| `areas/learning/bmw/performance.jsonl` | **860 lines** | one per deal |
| `areas/learning/dyno/performance.jsonl` | **859 lines** | |
| `areas/learning/hunter/performance.jsonl` | 45 lines | |
| `areas/learning/clipper/performance.jsonl` | 20 lines | |
| `areas/content/auctus/performance.jsonl` | 17 lines | other three content areas are 0 |
| `areas/network/contacts/*.md` | **107 files** | one per contact |
| `areas/auctus/lambo/cold-call-queue.csv` | 535 lines | |
| `areas/auctus/lambo/log.csv` | 840 lines | |
| `areas/auctus/bmw/2026-07-31-ny-outer-ring-registry-queue.csv` | 384 lines | |
| `config/markets.ts` `QUOTE_GROUPS` | **48 instruments** | |

**The single number that decides this brief: 700 cards in the `sourced` column.** Everything else in the fleet is three orders of magnitude smaller — 48 quote rows, 107 contact rows, a handful of KPI tiles.

### 1b. How it is fetched

`jarvis-ui/apps/web`: hand-rolled `useEffect` + `fetch` + `setInterval`, 25 timer sites. The canonical shape (`dashboard/DashboardClient.tsx:60-88`) is:

```
let cancelled = false;
const tick = async () => { try { …await fetch…; if (!cancelled) setX(data) } catch { /* keep last good snapshot */ } };
const id = window.setInterval(tick, 4000);
return () => { cancelled = true; window.clearInterval(id); };
```

This is **correct code**. The `cancelled` flag gives last-write-wins on unmount, the swallowed catch deliberately preserves the last good snapshot rather than flashing an error state, and the cleanup is right. It is missing exactly two things, and they are the same two things at all 25 sites:

1. **No `visibilitychange` pause.** Grep for `visibilitychange` or `document.hidden` across `app/`, `components/`, `hooks/`: **zero hits.** A backgrounded `/dash` tab keeps hitting `/api/agents`, `/api/kpis` and `/api/goals` every 4 s forever.
2. **No backoff.** If `/api/lambo/deals` starts 500-ing, `PipelineClient.tsx:116` keeps asking every 30 s at full rate, indefinitely.

There is also one finding worth flagging that is **not** a library problem: `app/api/lambo/deals/route.ts:30` calls `ingestBmwLeads()` and then two sequential reconcile passes on **every GET**, each of which is a read-modify-write of the 939,713 B `deals.json`. `PipelineClient.tsx:116` polls that endpoint every 30 s. The route comments say the reconciles are idempotent and mtime-cached, so the steady-state cost is likely a stat, not a rewrite — but a tab-hidden pause would still halve the call volume for free, and no server-state library would touch this.

### 1c. How it renders

**Tables** exist in exactly four components: `dashboard/LeadsClient.tsx`, `network/Roster.tsx`, `network/HunterDesk.tsx`, `network/FundDesk.tsx`. All four are plain `<table>` + `.map()`.

**Sorting**: exists in code, never in the UI. `PipelineBoard.tsx:58` (`[...deals].sort(...)`), `Roster.tsx:41,46`, `LeadsClient.tsx:72`, `LearnPane.tsx:50`, `HunterDesk.tsx:60` — five or six developer-chosen, fixed sorts. **Grep across `app/` and `components/` for `onClick` on a `<th>`, `aria-sort`, `sortKey`, or `setSort`: zero hits.** There is not one column the user can click to reorder.

**Filtering**: exists, is real, and is user-facing. `LeadsClient.tsx:79-101` runs two `useMemo` filters over a search string plus three toggles (`readyOnly`, `newOnly`, `state`). `PipelineClient.tsx:75` holds a `channelFilter`. This is ~40 lines of `.filter()` inside `useMemo`, and it is the correct implementation for these sizes.

**Charts**: exactly one, `markets/CurveBreadth.tsx`, 120 lines total. It hand-computes a log-spaced tenor axis and emits a single SVG `<path>` plus per-tenor `<circle>`/`<text>`, tinting the stroke amber when 10Y < 2Y. It is the only `<path d=`-style drawing in the app besides an icon in `network/ui.tsx`. **There is no charting library and there is currently no second chart.**

**Virtualization**: already present, and native. `pipeline/DealCard.tsx:218-222`:

```
// Native list virtualization: the browser skips layout/paint for cards
// off-screen, so a 1,000-card column scrolls without jank and no JS
// windowing / dependency. The intrinsic size keeps the scrollbar honest.
contentVisibility: "auto",
containIntrinsicSize: "0 104px",
```

with `PipelineBoard.tsx:112-114` confirming there is **no render cap** — every card mounts. Whoever wrote this already made the decision this brief was sent to make, wrote down the reasoning, and picked the zero-dependency option. That is the right call and §3 defends it.

### 1d. `wall-street-os`

Six runtime dependencies, **all exact-pinned** (`"next": "15.5.19"`, `"react": "19.0.0"`, no carets except `eslint-config-next`): `@neondatabase/serverless`, `next`, `next-auth`, `react`, `react-dom`, `server-only`. No table, chart, virtualization or server-state library, and no `<table>` in `app/` or `components/` at all. **It has no data-dense surface yet.** Nothing in this brief applies to it until it grows one — and its exact-pinning discipline is the posture jarvis-ui (which uses carets throughout) should copy, per [[2026-08-09-version-range-lockfile-node-modules-drift]].

---

## 2. TanStack Table — REJECT

**The version situation alone is disqualifying.** v8's last release is `8.21.3`, **2025-04-14** — 16 months ago. v9.0.0 shipped **2026-08-04**, and 9.1.2 on 2026-08-09. So the choice today is between a major that has not shipped a line in over a year and a major that is two weeks old, with a genuinely breaking API change between them (v8's `getCoreRowModel()`/`getSortedRowModel()` functions become v9's `coreFeatures`/`rowSortingFeature` feature-objects composed into `useTable`). Adopting either means a migration is already scheduled. The repo itself is healthy (28,345★, 60 open issues, pushed 2026-08-18, MIT, no OSV advisories, 5–8 transitive packages, trivially pinnable) — this is not a quality objection. It is a timing objection, and it is decisive on its own.

**The functional argument is worse.** TanStack Table is headless: it ships row models, sorting, filtering, grouping, pagination, column sizing and visibility state — **and no markup**. That is exactly the right design, and it means the value it delivers is precisely proportional to how much table *logic* you have. Kenneth has:

- **Sorting**: six fixed `.sort()` comparators, none user-controllable. TanStack Table's sorting engine (`rowSortingFeature` + `createSortedRowModel` + six `sortFn_*` implementations) exists to make columns clickable. **There are no clickable columns.**
- **Filtering**: ~40 lines of `.filter()` in two `useMemo`s in one file.
- **Pagination**: none. Grouping: `Roster.tsx` groups by lane in 10 lines of `useMemo`. Column visibility/resizing/pinning/selection: none.

The bytes make it concrete. `14,218 B gzip` (v8) or `14,980 B` (v9) buys you a replacement for roughly 50 lines of `Array.prototype`. Even the low-end v9 import is **8.8% of the `three@0.169` chunk** — and unlike three, which renders the orb that is the app's entire visual identity, this would render nothing at all. `stockFeatures` (28,174 B) is 16.6% of three for a feature set where 90% of it is dead.

**The honest steelman**: if Kenneth ever builds a real terminal grid — click-to-sort on 8 columns, per-column filters, column show/hide, resizable widths, multi-row selection with a bulk action bar — then hand-rolling that state machine is ~600 lines of fiddly code with real bugs (stable sort across re-sorts, filter/sort composition order, controlled-vs-uncontrolled state), and 15 KB gzip is a good trade. **That is the adopt trigger, and it is stated as a kill condition in §7.** It is not today's situation. Today the correct table code is the code that is already there.

**Consistency with the companion briefs**: this is the same shape of conclusion the vision brief reached about shadcn ("if the owned artifact is 140 lines of prop-forwarding you could write yourself in twenty minutes, paying the CLI's entire supply-chain surface is a bad trade") and the animation brief reached about motion. Three independent investigations, three "hand-rolled is correct," and the reason is the same each time: **Kenneth's surfaces are smaller and simpler than the libraries' target use case.** That is a pattern worth naming rather than re-deriving a fourth time.

---

## 3. Virtualization — REJECT (already solved, natively)

### The threshold, and where the surfaces sit

Windowing exists to stop the browser doing layout and paint work for elements nobody can see. The cost driver is not "rows" but **DOM nodes**, and the practical inflection is somewhere in the **low tens of thousands of nodes** for a scrolling container — below a few thousand nodes nothing is measurable, above ~50,000 everything janks. *(This range is reasoned from node counts and general browser behavior — I did not benchmark it. See the UNVERIFIED block.)*

Measured against the actual surfaces:

| Surface | Rows | Nodes/row (static JSX count) | Est. nodes | Verdict |
|---|---|---|---|---|
| `/pipeline` `sourced` column | **700** | ~36 (`DealCard.tsx`) | **~25,000** | **the only one that crosses** |
| `/pipeline` `contacted` column | 159 | ~36 | ~5,700 | comfortably under |
| `/network` Roster | 107 | ~10 (`<tr>`+cells) | ~1,100 | not close |
| `/dash/leads` BMW table | ≤384 | ~12 | ~4,600 | not close |
| `/markets` quote tape | 48 | ~6 | ~300 | not close |

**One surface out of five crosses the line, and it is already handled.** `content-visibility: auto` tells the browser to skip layout, paint *and* rendering for off-screen subtrees; `contain-intrinsic-size: 0 104px` supplies the placeholder height so the scrollbar stays honest and the scroll position does not jump. That is functionally what `useVirtualizer` does, with two structural advantages: **Ctrl+F still finds text in off-screen cards** (a windowed list has genuinely removed them from the DOM), and there is no dependency, no ref-measurement dance, and no scroll-container coupling.

The one real caveat, and it is now small: **`content-visibility` reached Baseline "newly available" only on 2025-09-15** (webstatus.dev). All three engines ship it as of that date; `contain-intrinsic-size` has been Baseline "widely available" since 2023-09-18. On a browser without `content-visibility`, the 700-card column degrades to "all cards painted" — slow, not broken. For a localhost cockpit Kenneth runs in his own browser, that is an acceptable failure mode. For a public-facing app it would deserve a second look.

### If it were ever needed

`react-window@2.3.0` is the better of the two: **3,323 B gzip**, 4 transitive packages, 1 open issue on 17,202 stars, MIT. `@tanstack/react-virtual@3.14.10` is **7,374 B gzip** with 5 deps and 109 open issues — more than twice the bytes for dynamic-measurement flexibility this app does not need (`DealCard` is a fixed 104 px). Note `react-window` v2.0.0 (2025-08-28) was a full rewrite: `List`/`Grid` plus `useDynamicRowHeight`, not v1's `FixedSizeList`. Any v1 knowledge is stale.

But the honest ordering is: **CSS first, `react-window` only if a profile shows CSS is insufficient, `@tanstack/react-virtual` only if variable row heights become real.** Right now, zero.

---

## 4. Server state — REJECT TanStack Query, WRITE A 20-LINE HOOK

### What Query actually provides, source-read

From `@tanstack/query-core@5.101.4`, read directly out of `build/modern/`:

| Feature | Mechanism (verified) | Does it help here? |
|---|---|---|
| Retry + exponential backoff | `retryer.js:86` default `retry: 3` on client; `retryer.js:8` delay `Math.min(1000 * 2**n, 30000)` | **YES — genuinely missing today** |
| Refetch on window focus | `focusManager.js:12` `visibilitychange` listener | **YES — genuinely missing today** (as *pause*, more than as refetch) |
| Online/offline awareness | `onlineManager.js:11-13` `online`/`offline` listeners | Marginal — this is localhost |
| Request dedup | shared retryer promise per query key (`query.js:44,82`) | **NO — see below** |
| Stale-while-revalidate | `staleTime` + `isStaleByTime` | **NO — the pollers already do exactly this**, by keeping the last good snapshot in `useState` and never clearing it |
| Cache + GC | `removable.js:19-21`, `gcTime` default 5 min client / `Infinity` server | **NO — nothing here remounts often enough to benefit** |

### The dedup argument does not survive contact with the code

Dedup is TanStack Query's headline pitch and the reason it usually wins. **It has zero addressable surface here.** Six endpoints are fetched from two components each — and every single pair is split across two different routes:

| Endpoint | Caller A | Caller B | Co-mounted? |
|---|---|---|---|
| `/api/agents` | `AgentFleetPanel` (`app/page.tsx`, 4 s) | `RollupClient` (`app/dash/page.tsx`, 4 s) | **no** |
| `/api/kpis` | `AuctusPipelinePanel` (`app/page.tsx`, 8 s) | `RollupClient` (`app/dash/page.tsx`) | **no** |
| `/api/goals` | `MissionPanel` (`app/page.tsx`, 4 s) | `RollupClient` (`app/dash/page.tsx`) | **no** |
| `/api/leads` | `LeadsClient` (`app/dash/leads/page.tsx`, 30 s) | `PipelineClient` (`app/pipeline/page.tsx`, 30 s) | **no** |
| `/api/markets/quotes` | `MarketsPanel` (`app/page.tsx`, 20 s) | `MarketsTerminal` (`app/markets/page.tsx`, 15 s) | **no** |
| `/api/outbound` | `PipelineClient` only (two effects, same route) | — | trivially fixable in place |

**No two pollers for the same endpoint are ever mounted at once.** Paying 11,238 B gzip and a `QueryClientProvider` at the app root for a dedup benefit of zero is not a close call.

### The `"use client"` cost, and the RSC boundary

`@tanstack/react-query` carries `"use client"` in **60** files. That is not a defect — it is honest labeling of a client-only library — but it means the `QueryClientProvider` must wrap a client boundary near the root, and every `useQuery` consumer becomes a client component. jarvis-ui already has 70 of 89 `.tsx` files marked `"use client"` (per the animation brief), so the marginal harm is small. It is still architectural pressure in exactly the wrong direction for a repo whose data lives in local files that a Server Component could read directly with zero fetch at all — a strictly better answer for anything that does not need live updates.

### What to build instead

The 5% of Query that applies is a hook. Roughly:

```ts
// hooks/usePoll.ts — replaces the setInterval body at all 25 sites
export function usePoll(fn: (signal: AbortSignal) => Promise<void>, ms: number, deps: unknown[]) {
  useEffect(() => {
    let stop = false, fails = 0, timer = 0;
    const run = async () => {
      if (stop) return;
      if (document.hidden) { timer = window.setTimeout(run, ms); return; }   // <- pause when hidden
      const ac = new AbortController();
      try { await fn(ac.signal); fails = 0; }
      catch { fails = Math.min(fails + 1, 5); }                              // <- backoff on error
      if (!stop) timer = window.setTimeout(run, ms * 2 ** fails);
    };
    timer = window.setTimeout(run, 0);
    const wake = () => { if (!document.hidden) { clearTimeout(timer); timer = window.setTimeout(run, 0); } };
    document.addEventListener("visibilitychange", wake);
    return () => { stop = true; clearTimeout(timer); document.removeEventListener("visibilitychange", wake); };
  }, deps);
}
```

Note the shape deliberately mirrors Query's own semantics — `Math.min(1000 * 2**n, 30000)` becomes `ms * 2**fails` capped by `fails ≤ 5`, and the `visibilitychange` listener is the same one `focusManager.js:12` registers. **~20 lines, 0 B of dependency, delivers both of the two things actually missing, and it uses `setTimeout` chaining rather than `setInterval`, which also fixes the latent overlap bug at every site where a slow response can stack ticks.** That last point is worth stating plainly: `setInterval` fires on schedule regardless of whether the previous `await` finished. At 4 s against a route that does file I/O, that is a real (if currently benign) hazard the rewrite closes for free.

---

## 5. Charting — REJECT Recharts and Tremor, DEFER visx, EXTEND the hand-rolled SVG

The `/markets` tape is the concrete test case, so evaluate against it: a dark premium finance-terminal aesthetic, 48 instruments, a yield curve, and (plausibly, later) sparklines per row.

### Recharts — reject on supply chain before you even reach the bytes

**107,282 B gzip** for a six-component import (`LineChart`, `Line`, `XAxis`, `YAxis`, `Tooltip`, `ResponsiveContainer`). That is **63% of the entire `three@0.169` chunk** — Kenneth would pay nearly two-thirds of his WebGL renderer's weight to draw a line. And unlike three, which is already `next/dynamic`-split behind `OrbStageLazy.tsx`, a chart is on the critical path of the page it lives on. v3 (107,282 B) is barely smaller than v2 (107,791 B); the major bump bought nothing in weight.

The supply chain is the actual disqualifier, and it maps directly onto CLAUDE.md §6's posture (pin versions, prefer official/curated sources, audit before it goes live) and onto [[2026-07-15-dependency-supply-chain-lockfile-scanners]]:

- **42 transitive packages**, up from `next`+`react`+`three`+a handful today.
- **Installing Recharts installs Redux.** `@reduxjs/toolkit@2.12.0`, `redux@5.0.1`, `redux-thunk@3.1.0`, `react-redux@9.3.0`, `reselect@5.2.0`. A repo whose state management is `useState` would acquire a full Flux store as a *transitive* dependency of a chart. That is the single most surprising fact in this brief and it is verifiable in one `npm i --package-lock-only`.
- **`immer@11.1.17`** — the only package in any of these trees with OSV history (three GHSAs, all fixed by 9.0.6, so 11.x is clean today). Clean today is not the same as "not your problem"; it is now a package Kenneth must patch.
- **11 `d3-*` packages plus 10 `@types/d3-*` as runtime deps** via `victory-vendor`.
- **Zero `"use client"` directives** in the package, while `ResponsiveContainer` and friends use `useState`/`useEffect`. Every chart must therefore be hand-wrapped in a client boundary. *(Inferred — see UNVERIFIED.)*
- 438 open issues on 27,505 stars is the highest issue-to-star ratio in the comparison set.

The repo is alive (pushed 2026-08-18) and MIT-licensed with no advisories of its own. This is not a "dead library" rejection. It is a "the *thing you are buying* is 42 packages and a state manager, to draw a `<path>`" rejection.

### Tremor — reject, it does not install

`@tremor/react@3.18.7` declares `peer react@"^18.0.0"`. Against jarvis-ui's React 19 it fails outright:

```
npm error ERESOLVE unable to resolve dependency tree
npm error peer react@"^18.0.0" from @tremor/react@3.18.7
```

Clearing it requires `--legacy-peer-deps` or `--force`, which npm itself describes as accepting "an incorrect (and potentially broken) dependency resolution" — a lockfile lie, and precisely the failure mode [[2026-08-09-version-range-lockfile-node-modules-drift]] warns about. Compounding it: **last repo push 2025-10-10** (10 months stale, the only stale repo in the set), 3,567★ (the smallest), and it depends on `recharts@^2.13.3` — so you would inherit the entire 44-package v2 tree *plus* `@headlessui/react`, `@floating-ui/react`, `react-day-picker` and `date-fns`. Tremor is also opinionated toward a light SaaS-dashboard look; restyling it toward a dark terminal aesthetic means fighting its Tailwind classes, which is the worst of both worlds — you pay the dependency *and* own the styling.

### visx — defer, the only defensible library option

**26,900 B gzip** for `scale` + `shape` + `axis` — a quarter of Recharts. That is the right architecture: visx is a set of thin React wrappers over d3 primitives, so you import the three or four you need and nothing else, and **you keep authoring the SVG**, which means full control over the dark palette, stroke weights and typography. 33 transitive packages for `@visx/shape` is not nothing (it is mostly `d3-*`), and note that the convenience layer `@visx/xychart` balloons to **66 packages** — if visx is ever adopted, the rule is *primitives only, never `xychart`*. Repo is healthy (21,007★, 148 open, MIT, no advisories) though `pushed 2026-06-22` is the second-slowest cadence in the set.

The reason to defer rather than adopt: **`CurveBreadth.tsx` already does the job in 120 lines with zero dependencies**, and it does it well — a log-spaced tenor axis, min/max autoscaling with a 25% pad, and an inversion tint that turns the stroke amber when 10Y < 2Y. That last touch is domain logic no charting library ships. Porting it to visx would trade 120 owned lines for 27 KB and 33 packages, and would make the inversion tint *harder*, not easier.

### The recommendation: extend the SVG you have

For a finance terminal specifically, plain SVG is not a compromise — it is the better tool. Sparklines, curves, spread bars and breadth meters are all `<path>`/`<rect>` with an `X()`/`Y()` scale function, exactly the pattern `CurveBreadth.tsx` already established. Canvas becomes worth it only when a single chart exceeds roughly a few thousand points per frame, which a 48-instrument tape will not. The one place a library earns its keep is interaction — crosshair, hover tooltip, brush-to-zoom, axis tick generation for time scales. **If and when the `/markets` tape needs a hover crosshair with a tooltip across 48 series, that is the trigger to reach for `@visx/scale` + `@visx/tooltip` alone (~5–10 KB), not for a chart component library.**

---

## 6. Supply-chain and maintenance posture (CLAUDE.md §6)

| Library | Version | Transitive | OSV | Repo push | `"use client"` files | Pinnable | Posture |
|---|---|---|---|---|---|---|---|
| `react-window` | 2.3.0 | 4 | none | 2026-07-20 | 2 | yes | **cleanest in the set** — 1 open issue, zero deps of its own |
| `@tanstack/react-query` | 5.101.4 | 3 | none | 2026-08-18 | 60 | yes | healthy, actively maintained, mature major |
| `@tanstack/react-virtual` | 3.14.10 | 5 | none | 2026-08-18 | 0 | yes | healthy; 109 open issues on 7k stars is high |
| `@tanstack/react-table` | 8.21.3 / 9.1.2 | 5 / 8 | none | 2026-08-18 | 5 | yes | **version-timing risk**: v8 16 months stale, v9 14 days old |
| `@visx/shape` (+scale, axis) | 4.0.0 | 33 | none | 2026-06-22 | 0 | yes | acceptable; `@visx/xychart` (66) is not |
| `recharts` | 3.10.1 | **42** | none *(bundles `immer`, 3 historical GHSAs, fixed)* | 2026-08-18 | 0 | yes | **rejected** — pulls Redux + 11 d3 packages |
| `@tremor/react` | 3.18.7 | **ERESOLVE** | none | **2025-10-10** | — | no | **rejected** — React 18 peer, 10 months stale |

Every library here is MIT except Tremor (Apache-2.0), all are `npm ci`-reproducible with SRI hashes in the lockfile, and all are pinnable — which is the structural advantage the vision brief identified for Radix over shadcn's copy-in model and it holds equally here. **None of these has a supply-chain surface remotely like the shadcn CLI's** (no arbitrary file writes, no un-`--ignore-scripts`'d installs at add-time). The objection to Recharts is *tree size and what is in the tree*, not install-time code execution.

One posture note that outranks all of the above: **`wall-street-os` exact-pins every dependency; `jarvis-ui` uses carets on all 11 runtime deps.** If any library in this brief is ever adopted into jarvis-ui, it should go in exact-pinned regardless of house style, and ideally the existing carets should be tightened at the same time — the reasoning is [[2026-08-09-version-range-lockfile-node-modules-drift]] and it is a bigger risk than any individual package here.

---

## 7. Ranked verdict

| Rank | Library | Verdict | One-line reason |
|---|---|---|---|
| 1 | **hand-rolled `usePoll` hook** (~20 lines, 0 B) | **ADOPT** | The only real gap: zero of 25 `setInterval` sites pause on `document.hidden` or back off on error, and `setTimeout` chaining also removes the latent tick-overlap bug. |
| 2 | **`content-visibility: auto`** (already shipped, 0 B) | **KEEP + EXTEND** | Already virtualizes the 700-card column; apply the same two CSS lines to any future long table row. |
| 3 | **plain SVG charts** (already shipped, 0 B) | **KEEP + EXTEND** | `CurveBreadth.tsx` is 120 lines and does something no library ships (the yield-curve inversion tint). |
| 4 | `@visx/scale` + `@visx/tooltip` | **DEFER** | 26,900 B gzip / 33 packages is the only defensible library charting option — but only when a hover crosshair is actually specced. Primitives only; never `@visx/xychart` (66 packages). |
| 5 | `react-window@2` | **DEFER** | 3,323 B gzip, 4 deps, cleanest repo in the set — but CSS already covers the one surface that needs it. |
| 6 | `@tanstack/react-query` | **DEFER** | 11,238 B gzip for retry/backoff/focus that 20 hand-rolled lines deliver; its dedup headline has **zero** addressable duplication (no endpoint is polled by two co-mounted components). |
| 7 | `@tanstack/react-virtual` | **DEFER** | 2.2× `react-window`'s bytes for dynamic measurement that fixed-height 104 px cards do not need. |
| 8 | `@tanstack/react-table` | **REJECT (for now)** | 14–15 KB gzip to replace ~50 lines of `.sort()`/`.filter()`, for a UI with **zero** clickable sort headers — and v8 is 16 months stale while v9 is 14 days old. |
| 9 | `recharts` | **REJECT** | 107,282 B gzip (63% of `three@0.169`) and a 42-package tree that installs `@reduxjs/toolkit`, `redux`, `react-redux`, `immer` and 11 `d3-*` packages to draw a line. |
| 10 | `@tremor/react` | **REJECT** | Peer-requires React 18 and ERESOLVEs against React 19; last repo push 2025-10-10; wraps `recharts@2` so you inherit its 44-package tree anyway. |

### Kill conditions

The only thing recommended for adoption is the `usePoll` hook, so:

- **`usePoll` — kill it if** it is not adopted at ≥15 of the 25 `setInterval` sites within two working sessions of being written. A hook used at three sites is worse than no hook: it becomes a second polling idiom alongside the first, and [[library-drift-governance]]'s failure mode (monotonic accumulation, no retirement signal) applies to in-house abstractions exactly as it does to dependencies. Delete it and keep the inline `setInterval`s rather than maintain two patterns.
- **`usePoll` — also kill it if** it ever grows a cache, a query-key registry, or cross-component sharing. At that point it is a worse TanStack Query, and the correct move is to adopt the real one.

Triggers that would flip a **DEFER** to **ADOPT** (each is a specific, observable event, not a vibe):

- **`@tanstack/react-table`**: a spec calls for user-clickable sort on ≥5 columns *plus* per-column filters *plus* column show/hide on the same grid — **and** v9 has reached ≥6 months and ≥9.5.x without a further breaking major. Both halves required.
- **`@tanstack/react-query`**: two components polling the *same* endpoint are genuinely co-mounted on one route, **or** a surface needs optimistic mutation with rollback (the drag-to-reorder pipeline board is the plausible candidate).
- **`react-window`**: a browser profile on the real 700-card `sourced` column shows scroll jank *with* `content-visibility` active, **or** the repo must support a browser without `content-visibility` (Baseline newly-available only since 2025-09-15).
- **`@visx/scale` + `@visx/tooltip`**: the `/markets` tape needs a shared hover crosshair with a tooltip across ≥10 series. Import the two primitives, not a chart component.

Nothing on this list should be adopted speculatively, and nothing should be adopted into `wall-street-os` at all — it has six exact-pinned dependencies and no data-dense surface, and that is the healthiest posture in the fleet.

---

## Sources

1. **[Tier 1 — primary, measured locally]** `jarvis-ui/apps/web` working tree, read 2026-08-18: `components/pipeline/DealCard.tsx:218-222`, `components/pipeline/PipelineBoard.tsx:58,112-114,138,221`, `components/dashboard/DashboardClient.tsx:60-88`, `components/dashboard/LeadsClient.tsx:64,71-101,251,263,329,341`, `components/pipeline/PipelineClient.tsx:96,116,129,149,161,177`, `components/network/Roster.tsx:32-46,109-125`, `components/markets/CurveBreadth.tsx` (full, 120 lines), `components/markets/MarketsTerminal.tsx:94-98`, `app/api/lambo/deals/route.ts:29-43`, `package.json`, `config/markets.ts`.
2. **[Tier 1 — primary, measured locally]** `JARVIS/areas/**` data files, byte counts and record counts via `wc`/`node`, 2026-08-18: `auctus/lambo/deals.json` (939,713 B, 860 deals, stage distribution), `learning/*/performance.jsonl`, `network/contacts/` (107 files), `auctus/lambo/cold-call-queue.csv`, `auctus/lambo/log.csv`, `auctus/bmw/2026-07-31-ny-outer-ring-registry-queue.csv`.
3. **[Tier 1 — primary, measured locally]** `wall-street-os/package.json` and working tree, read 2026-08-18 — 6 exact-pinned runtime deps, no table/chart/state library.
4. **[Tier 1 — primary, measured locally]** Bundle sizes: esbuild 0.28.1, `--bundle --minify --format=esm --target=es2020`, React externalized, `gzip -9`. Scratch install of `@tanstack/react-table@8.21.3` and `@9.1.2`, `@tanstack/react-query@5.101.4`, `@tanstack/react-virtual@3.14.10`, `react-window@2.3.0`, `recharts@2.15.4` and `@3.10.1`, `@visx/{scale,shape,axis}@4.0.0`.
5. **[Tier 1 — primary, source-read]** `@tanstack/query-core@5.101.4` `build/modern/`: `retryer.js:8,86`, `removable.js:19-21`, `focusManager.js:12`, `onlineManager.js:11-13`, `mutation.js:83`, `query.js:44,82`.
6. **[Tier 1 — primary, source-read]** `@tanstack/react-table@9.1.2` `dist/index.js` export surface (feature-object API: `useTable`, `coreFeatures`, `stockFeatures`, `rowSortingFeature`, `columnFilteringFeature`, `createSortedRowModel`, `createFilteredRowModel`).
7. **[Tier 1 — primary, tool output]** `npm i --package-lock-only` dependency-tree counts and the full resolved `recharts@3.10.1` lockfile; `npm i` ERESOLVE output for `@tremor/react@3.18.7` against React 19.
8. **[Tier 1 — primary, registry API]** `registry.npmjs.org` package documents (`latest` manifests, `dist-tags`, `time`), queried via `curl` 2026-08-18 — versions, declared dependencies, peer ranges, licenses, `unpackedSize`, release dates.
9. **[Tier 1 — primary, vendor API]** `api.github.com/repos/{TanStack/table,TanStack/query,TanStack/virtual,bvaughn/react-window,recharts/recharts,airbnb/visx,tremorlabs/tremor}`, queried 2026-08-18 — stars, open issues, `pushed_at`, license, archived status.
10. **[Tier 1 — primary, vendor API]** `api.osv.dev/v1/query` (npm ecosystem), queried 2026-08-18 — advisory scan across all candidate packages and key transitives; `immer` GHSA-33f9-j839-rf8h, GHSA-9qmh-276g-x5pj, GHSA-c36v-fmgq-m8hx.
11. **[Tier 1 — primary, vendor API]** `api.webstatus.dev/v1/features/{content-visibility,contain-intrinsic-size}`, queried 2026-08-18 — Baseline status and low dates.
12. **[Tier 2 — internal prior work]** `JARVIS/wiki/raw/agents/stark/2026-08-18-react-animation-motion-vs-css-rsc-boundary.md` — the `three@0.169` = 169,875 B gzip baseline, the poll-interval enumeration this brief re-verified, and the "ship no animation library" precedent.
13. **[Tier 2 — internal prior work]** `JARVIS/wiki/raw/agents/vision/2026-08-17-shadcn-radix-vs-handrolled-component-ownership.md` — the pinnable-dependency-vs-copy-in ownership framing applied here to library trees, and the "adopt Radix pinned, do not wire the shadcn CLI" precedent.
14. **[Tier 2 — internal policy]** `JARVIS/CLAUDE.md` §6 (capability routing / supply-chain posture: pin versions, prefer official sources, ultron audits before anything lands).
