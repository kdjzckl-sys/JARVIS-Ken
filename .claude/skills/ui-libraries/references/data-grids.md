# Data grids: TanStack Table (+ Virtual) vs AG Grid — headless state engine you render yourself vs a batteries-included grid with a paid ceiling

> Verified 2026-10-17 · `@tanstack/react-table` / `@tanstack/table-core` **9.3.1** (MIT, published 2026-10-12; v9.0.0 GA 2026-08-04; last v8 = 8.21.3) · `@tanstack/react-virtual` **3.14.21** (MIT, published 2026-10-16) · `ag-grid-community` / `ag-grid-react` **36.2.0** (MIT, 2026-09-16) · `ag-grid-enterprise` **36.2.0** (license field `"Commercial"`) · AG Grid majors: 34.0.0 2025-06-25, 35.0.0 2025-12-10, 36.0.0 2026-06-24, plus a `v32-lts` dist-tag at 32.3.9 · **Boundary:** Community = MIT and free; Enterprise = $999/developer perpetual with 1 year of updates; row grouping, aggregation, pivoting, tree data, master/detail, server-side row model, set/multi/advanced filter, range selection, clipboard, Excel/PDF export, tool panels, context/column menus and status bar are Enterprise-only (full list below) · **Status:** all three are actively published (Table 9.x shipped five days ago, Virtual yesterday, AG Grid on a roughly six-month major cadence).

> **Recipe compile check (JARVIS, 2026-10-17):** the deal-book TSX below passes `tsc --strict` against `@tanstack/react-table` 9.3.1, `@tanstack/react-virtual` 3.14.21 and React 19 types, with the shadcn `Button`/`Checkbox`/`Input` and `cn` imports stubbed. A planted type error was caught, so this is a real check, not a false green. Not yet run in a browser. Note: current shadcn imports `cn` from the `cn` package, not `@/lib/utils` (see `shadcn.md`).

Answer to the brief's question: **it is TanStack Table v9, not v8.** Any snippet that uses `useReactTable`, `getCoreRowModel()`, `sortingFn` or `column.pin('left')` is v8 code. v9 still ships `useLegacyTable` from `@tanstack/react-table/legacy` as a bridge. Read across with `shadcn.md`, whose Data Table recipe is the shadcn-flavoured TanStack table. **Verified 2026-10-18: shadcn's Data Table docs are on v9.** `ui.shadcn.com/docs/components/data-table` says "This guide uses TanStack Table v9". It calls `useTable` with `features: tableFeatures(...)` and registers row models as `create*RowModel()` ("no more `get*RowModel` table options"), and the `apps/v4/package.json` on shadcn's `main` pins `@tanstack/react-table` `^9.0.0`. So the trap now runs the other way: **today's shadcn snippet will not compile in a v8 codebase.** Check the installed major before pasting. As of 2026-10-18, no repo under `Downloads/` depends on `@tanstack/react-table` at all.

## TanStack Table (headless model: column defs, row models, state; what you build yourself)

v9 is **explicit-feature and tree-shaken.** You declare a stable `features` object with `tableFeatures({...})` and pass it to `useTable({ features, columns, data })`. Every optional API exists only if its feature is registered. A missing method usually means a missing registration, not a removed API. The core row model is automatic. Processing stages are *slots* that sit **after** their prerequisite feature in the same call: `sortedRowModel: createSortedRowModel()` after `rowSortingFeature`, `filteredRowModel: createFilteredRowModel()` after `columnFilteringFeature`. `globalFilteringFeature` requires `columnFilteringFeature`, and `columnResizingFeature` requires `columnSizingFeature`. Comparator and filter registries are slots too (`sortFns: { alphanumeric: sortFn_alphanumeric }`, `filterFns: { includesString: filterFn_includesString }`), and only registered names type-check as strings. `stockFeatures` registers everything, which is fine for a migration and wrong for production bundle size.

Feature directories in 9.3.1 (`table-core/dist/features/`): cell-selection, cell-spanning, column-faceting, column-filtering, column-grouping, column-ordering, column-pinning, column-resizing, column-sizing, column-visibility, global-filtering, row-aggregation, row-expanding, row-pagination, row-pinning, row-selection, row-sorting. **Grouping, aggregation, cell-range selection and cell spanning are all free here.** In AG Grid they are paid (grouping, aggregation, range selection) or Community (cell span).

Columns use `createColumnHelper<typeof features, TData>()`, then `helper.columns([...])`, `helper.accessor('key', {...})` and `helper.display({ id, header, cell })`. Column options were renamed in v9: `sortFn` (was `sortingFn`), `filterFn`, `sortUndefined: 'first' | 'last' | -1 | 1 | false`, `enableSorting`. Rendering uses `<table.FlexRender header={h} />` / `cell={c}`, and `flexRender` still works. Cells come from `row.getAllCells()`. `row.getVisibleCells()` needs `columnVisibilityFeature`.

State: `useTable` subscribes the owner component to all registered state by default. Read it as `table.state.<slice>`. To narrow re-renders, pass a selector as the second argument, or use `table.Subscribe` or `useSelector` from `@tanstack/react-store`. `table.atoms.x.get()` returns a snapshot, **not** a subscription. A controlled slice needs both the value and the updater (`state: { pagination }, onPaginationChange: setPagination`). The global `onStateChange` is gone.

**What you build yourself:** every element, all CSS, sticky positioning for pinned columns, virtualization, keyboard navigation, ARIA, menus, filter UI, export, and the bulk-action bar. The library hands you models and IDs, and nothing on screen.

## Virtualization (TanStack Virtual; when needed by row count; sticky header/pinned columns)

Virtual is **not a table feature.** Never put it in `tableFeatures`. It reads the *final* model: `count: table.getRowModel().rows.length`, never `data.length`, because filtering and sorting change both the count and the order. Keep `useVirtualizer` next to the loop that renders rows. Set `getItemKey: i => rows[i].id`, and set `estimateSize` to your fixed density height. Add `measureElement` only when rows really vary in height. Apply `column.getSize()` as the real CSS width, because pinned offsets are computed from those numbers.

When it is needed (rule of thumb, **UNVERIFIED as a benchmark**): below about 300 rows with 8 to 10 columns, render everything. From about 500 to 1,000+ rows, or any table with live re-sort and filtering, virtualize. The Auctus cold-call queue (1,371+ deals) and the WSO deal book qualify. Pagination is the other escape hatch, but it breaks Shift-range across the whole list and the "filter, then select all" grammar from Linear, so prefer virtualization for working tables.

Sticky header plus pinned columns plus virtual rows: give the scroll container `overflow:auto`, put `<thead>` on `position:sticky; top:0`, and give `<tbody>` `position:relative; height:getTotalSize()`. Rows are `display:flex; position:absolute; transform:translateY(start)` with `width: table.getTotalSize()`, which keeps the row's containing block full-width so pinned cells can stick. Pinned cells get `position:sticky` plus `insetInlineStart: column.getStart('start')` or `insetInlineEnd: column.getAfter('end')`, **an opaque background**, and a z-index above unpinned cells. Header cells need a z-index above body pinned cells. v9 pins by logical position (`'start'` / `'end'`), so RTL works for free.

## AG Grid (what Community gives free; the exact Enterprise-only list and price)

**Community (MIT).** Modules exported by `ag-grid-community@36.2.0`:

- Row models: ClientSideRowModel and InfiniteRowModel.
- Filters: text, number, date, BigInt, custom, external and quick filter.
- Editors: text, large text, number, date, checkbox, select, custom, plus UndoRedoEdit.
- Row features: RowSelection, PinnedRow, RowDrag, RowAutoHeight and CellSpan.
- Export and pagination: CsvExport, Pagination and PaginationPageNumbers.
- Everything else: GridState, AlignedGrids, Tooltip, HighlightChanges, Locale, Validation, AllCommunityModule.

Column pinning is not a module in either package and does not appear on the Enterprise-only list. It is therefore core and free (inferred).

**Enterprise-only.** Two sources agree here: the modules exported by `ag-grid-enterprise@36.2.0` and the ✗/✓ table on ag-grid.com/license-pricing.

- **Rows:** RowGrouping (plus RowGroupingPanel and RowGroupingEdit), Aggregation, Pivot, TreeData, MasterDetail, ServerSideRowModel (plus its Api; server-side grouping, pivoting, tree data, master/detail and transactions), ViewportRowModel.
- **Filtering:** SetFilter, MultiFilter, AdvancedFilter, GroupFilter, Find.
- **Cells and editing:** CellSelection / RangeSelection (cell range selection and fill handle), Clipboard, RichSelect (advanced select editor), BatchEdit, CalculatedColumns, Formula, Notes, RowNumbers.
- **Export:** ExcelExport, PdfExport.
- **UI chrome:** ColumnMenu, ContextMenu, ColumnsToolPanel, FiltersToolPanel, SideBar, StatusBar, Toolbar.
- **Charts and AI:** Sparklines, ShowValuesAs, AiToolkit, IntegratedCharts / GridCharts (integrated charts are **Bundle-only**).

**Price as seen 2026-10-17:** AG Grid Enterprise **$999 USD per developer**. The Enterprise Bundle (Grid + AG Charts Enterprise) is **$1,498 USD per developer**. Both are a **perpetual licence including 1 year of updates**, with Zendesk support. There is a **30-day Enterprise Bundle trial** with "no restrictions, no watermarks". The buy link carries `licenseType=single`. Multi-application, SaaS and deployment tier pricing was **not shown** and is **UNVERIFIED**. What happens when Enterprise runs unlicensed (the watermark and console error widely reported) was not on the fetched page and is **UNVERIFIED**.

**Bundle weight, measured locally** from the 36.2.0 UMD `*.min.noStyle.js`: Community is 1.41 MB raw / **386 KB gzip**, and Enterprise is 2.87 MB raw / **786 KB gzip**. That is the all-modules ceiling. ESM module registration tree-shakes below it, by an amount **UNVERIFIED**. TanStack's minzip is **UNVERIFIED**. `table-core` unpacks to 1.0 MB *including types for every feature*, and v9's explicit features ship only what you register, so it is plausibly an order of magnitude smaller than AG Grid.

## Decision rule (by row count, features, license, bundle size — for WSO, the pipeline, cockpits)

1. **Default: TanStack Table v9 + Virtual + shadcn primitives.** It is free, MIT, owns no markup, matches Tailwind v4 and the Linear and Carbon tokens exactly, and has free grouping, aggregation and cell selection. Choose it whenever the interaction model is *yours* (Linear's target-then-verb grammar) rather than a spreadsheet's.
2. **Choose AG Grid Community** only for a throwaway internal grid where speed to first render beats fit. Examples are an admin dump or a CSV viewer that needs editors, CSV export and the infinite row model with zero UI work. Accept that its DOM and themes are not yours.
3. **Pay for AG Grid Enterprise ($999/dev)** only when the requirement *is* spreadsheet behaviour you would otherwise build yourself: pivoting, the server-side row model over 100k+ rows with server grouping, real Excel (.xlsx) export, Excel-style range selection, fill handle and clipboard, or tool panels. That is the Wall Street OS case **only if** analysts demand pivot or .xlsx. Otherwise, CSV plus a server-generated xlsx (for example with exceljs, **UNVERIFIED** fit) is cheaper.
4. Applied:
   - **WSO deal book:** TanStack, with the recipe below. Hundreds to low thousands of rows, a bespoke keyboard grammar, and bulk verbs.
   - **Auctus pipeline / cold-call queue (1,371+):** TanStack with virtualization. Do not paginate, because ranking and Shift-range must span the whole queue.
   - **Cockpits (`/dash`, `/os`):** a plain TanStack table, no Virtual, under about 300 rows.
   - **Server-side data beyond about 50k rows:** TanStack with `manualSorting`, `manualFiltering`, `manualPagination` and selection by ID in app state. AG Grid SSRM is the paid alternative.

## Recipe: a deal-book table (TanStack + shadcn primitives, Tailwind v4)

Assumes the shadcn `Checkbox`, `Input` and `Button` plus `cn` are installed. The parent must pass a **stable** `deals` array (state or a memo). An inline `?? []` fallback rebuilds every row model on every render.

```tsx
'use client'
import { useEffect, useRef, useState, type CSSProperties, type KeyboardEvent } from 'react'
import {
  columnFilteringFeature, columnPinningFeature, columnSizingFeature, createColumnHelper,
  createFilteredRowModel, createSortedRowModel, filterFn_includesString, globalFilteringFeature,
  rowSelectionFeature, rowSortingFeature, sortFn_alphanumeric, sortFn_text, tableFeatures, useTable,
  type Column, type RowSelectionState,
} from '@tanstack/react-table'
import { useVirtualizer } from '@tanstack/react-virtual'
import { Button } from '@/components/ui/button'
import { Checkbox } from '@/components/ui/checkbox'
import { Input } from '@/components/ui/input'
import { cn } from '@/lib/utils'

export type Deal = { id: string; company: string; stage: string; owner: string; priority: 1 | 2 | 3 | 4; ev?: number; updatedAt: string }
export type BulkVerb = 'stage' | 'owner' | 'priority' | 'archive'
const DENSITY = { xs: 24, sm: 32, md: 40, lg: 48, xl: 64 } as const // Carbon row sizes, carbon.md
type Density = keyof typeof DENSITY
const VERB_KEYS: Record<string, BulkVerb> = { s: 'stage', o: 'owner', p: 'priority', e: 'archive' }

const features = tableFeatures({
  rowSortingFeature, sortedRowModel: createSortedRowModel(),
  sortFns: { alphanumeric: sortFn_alphanumeric, text: sortFn_text },
  columnFilteringFeature, globalFilteringFeature, filteredRowModel: createFilteredRowModel(),
  filterFns: { includesString: filterFn_includesString },
  rowSelectionFeature, columnSizingFeature, columnPinningFeature,
})
const h = createColumnHelper<typeof features, Deal>()
const columns = h.columns([
  h.display({
    id: 'select', size: 40, enableSorting: false,
    header: ({ table }) => (
      <Checkbox aria-label="Select all"
        checked={table.getIsAllRowsSelected() ? true : table.getIsSomeRowsSelected() ? 'indeterminate' : false}
        onCheckedChange={(v) => table.toggleAllRowsSelected(v === true)} />
    ),
    // Native input on purpose: Radix onCheckedChange carries no event, so Shift-range would be lost.
    cell: ({ row }) => (
      <input type="checkbox" className="size-4 accent-primary" aria-label={`Select ${row.original.company}`}
        checked={row.getIsSelected()} onChange={row.getToggleSelectedHandler()} />
    ),
  }),
  h.accessor('company', { header: 'Company', size: 240, sortFn: 'alphanumeric' }),
  h.accessor('stage', { header: 'Stage', size: 130, filterFn: 'includesString' }),
  h.accessor('owner', { header: 'Owner', size: 130 }),
  h.accessor('priority', { header: 'P', size: 56 }),
  h.accessor('ev', { header: 'EV ($m)', size: 110, sortUndefined: 'last', cell: (c) => c.getValue()?.toLocaleString() ?? '—' }),
  h.accessor('updatedAt', { header: 'Updated', size: 130 }),
])

function pin(col: Column<typeof features, Deal>): CSSProperties {
  const p = col.getIsPinned()
  return {
    width: col.getSize(), flex: 'none', position: p ? 'sticky' : 'relative',
    insetInlineStart: p === 'start' ? col.getStart('start') : undefined,
    insetInlineEnd: p === 'end' ? col.getAfter('end') : undefined, zIndex: p ? 2 : 0,
  }
}

export function DealBook({ deals, onBulk }: { deals: Deal[]; onBulk: (verb: BulkVerb, ids: string[]) => void }) {
  const [density, setDensity] = useState<Density>('sm')
  const [active, setActive] = useState(0)
  const anchor = useRef<number | null>(null)
  const scrollRef = useRef<HTMLDivElement>(null)
  const table = useTable({
    features, columns, data: deals, getRowId: (d) => d.id, enableMultiSort: true,
    globalFilterFn: 'includesString', getColumnCanGlobalFilter: (c) => c.id !== 'select',
    initialState: { columnPinning: { start: ['select', 'company'], end: [] } },
  })
  const rows = table.getRowModel().rows // display order: filtered + sorted
  const rowH = DENSITY[density]
  const v = useVirtualizer({ count: rows.length, getScrollElement: () => scrollRef.current,
    estimateSize: () => rowH, getItemKey: (i) => rows[i].id, overscan: 12 })
  useEffect(() => { v.measure() }, [rowH, v])
  const selected = table.getSelectedRowIds()

  const selectRange = (a: number, b: number) => table.setRowSelection((old: RowSelectionState) => {
    const next = { ...old }
    for (let i = Math.min(a, b); i <= Math.max(a, b); i++) next[rows[i].id] = true
    return next
  })
  const move = (d: number, extend: boolean) => {
    if (!rows.length) return
    const n = Math.max(0, Math.min(rows.length - 1, active + d))
    if (extend) { anchor.current ??= active; selectRange(anchor.current, n) } else anchor.current = null
    setActive(n); v.scrollToIndex(n, { align: 'auto' })
  }
  const onKeyDown = (e: KeyboardEvent<HTMLDivElement>) => {
    if ((e.target as HTMLElement).closest('input:not([type=checkbox]),textarea,select,[contenteditable=true]')) return
    const k = e.key.toLowerCase()
    if ((e.metaKey || e.ctrlKey) && k === 'a') { e.preventDefault(); if (rows.length) selectRange(0, rows.length - 1); return }
    if (e.metaKey || e.ctrlKey || e.altKey) return // leave ⌘K etc. to the command menu
    if (k === 'j' || e.key === 'ArrowDown') { e.preventDefault(); move(1, e.shiftKey) }
    else if (k === 'k' || e.key === 'ArrowUp') { e.preventDefault(); move(-1, e.shiftKey) }
    else if (k === 'x' && rows[active]) { e.preventDefault(); rows[active].toggleSelected() }
    else if (e.key === 'Escape') { table.resetRowSelection(true); anchor.current = null }
    else if (VERB_KEYS[k]) {
      const ids = selected.length ? selected : rows[active] ? [rows[active].id] : []
      if (ids.length) { e.preventDefault(); onBulk(VERB_KEYS[k], ids) }
    }
  }

  return (
    <div className="flex h-full flex-col gap-2">
      <div className="flex items-center gap-2">
        <Input placeholder="Filter deals…" className="h-8 max-w-xs" value={String(table.state.globalFilter ?? '')}
          onChange={(e) => table.setGlobalFilter(e.target.value)} />
        <div role="radiogroup" aria-label="Row density" className="ml-auto flex gap-1">
          {(Object.keys(DENSITY) as Density[]).map((d) => (
            <Button key={d} size="sm" variant={d === density ? 'secondary' : 'ghost'} role="radio"
              aria-checked={d === density} onClick={() => setDensity(d)}>{d}</Button>
          ))}
        </div>
      </div>
      <div ref={scrollRef} tabIndex={0} onKeyDown={onKeyDown} aria-label="Deal book" aria-rowcount={rows.length + 1}
        aria-multiselectable="true" role="grid" aria-activedescendant={rows[active] ? `deal-${rows[active].id}` : undefined}
        className="relative min-h-0 flex-1 overflow-auto rounded-md border border-border text-sm outline-none focus-visible:ring-2 focus-visible:ring-ring">
        <div role="rowgroup" className="sticky top-0 z-10 flex bg-muted" style={{ width: table.getTotalSize() }}>
          {table.getHeaderGroups()[0].headers.map((hd) => (
            <div key={hd.id} role="columnheader" style={{ ...pin(hd.column), zIndex: 3 }}
              aria-sort={hd.column.getIsSorted() === 'asc' ? 'ascending' : hd.column.getIsSorted() === 'desc' ? 'descending' : 'none'}
              className="flex h-8 items-center bg-muted px-2 font-medium text-muted-foreground">
              {hd.column.getCanSort() ? (
                <button type="button" tabIndex={-1} className="truncate text-left" onClick={hd.column.getToggleSortingHandler()}>
                  <table.FlexRender header={hd} />{hd.column.getIsSorted() === 'asc' ? ' ↑' : hd.column.getIsSorted() === 'desc' ? ' ↓' : ''}
                </button>
              ) : <table.FlexRender header={hd} />}
            </div>
          ))}
        </div>
        <div role="rowgroup" className="relative" style={{ height: v.getTotalSize(), width: table.getTotalSize() }}>
          {v.getVirtualItems().map((vi) => {
            const row = rows[vi.index]
            return (
              <div key={row.id} id={`deal-${row.id}`} role="row" aria-rowindex={vi.index + 2} aria-selected={row.getIsSelected()}
                onMouseDown={() => setActive(vi.index)} style={{ height: rowH, transform: `translateY(${vi.start}px)` }}
                className={cn('absolute left-0 flex w-full border-b border-border',
                  row.getIsSelected() && '[&>*]:bg-accent', vi.index === active && 'outline outline-1 -outline-offset-1 outline-ring')}>
                {row.getAllCells().map((cell) => (
                  <div key={cell.id} role="gridcell" style={pin(cell.column)} className="flex items-center truncate bg-background px-2">
                    <table.FlexRender cell={cell} />
                  </div>
                ))}
              </div>
            )
          })}
        </div>
      </div>
      {selected.length > 0 && (
        <div role="toolbar" aria-label="Bulk actions" className="sticky bottom-2 mx-auto flex items-center gap-2 rounded-lg border border-border bg-popover px-3 py-2 shadow-lg">
          <span className="text-sm tabular-nums">{selected.length} selected</span>
          {(Object.entries(VERB_KEYS) as [string, BulkVerb][]).map(([key, verb]) => (
            <Button key={verb} size="sm" variant="ghost" aria-keyshortcuts={key.toUpperCase()} onClick={() => onBulk(verb, selected)}>
              {verb} <kbd className="ml-1 text-xs text-muted-foreground">{key.toUpperCase()}</kbd>
            </Button>
          ))}
          <Button size="sm" variant="ghost" onClick={() => table.resetRowSelection(true)}>Clear <kbd className="ml-1 text-xs">Esc</kbd></Button>
        </div>
      )}
    </div>
  )
}
```

The recipe wires Linear's grammar from `linear.md`: `J`/`K` to move, `X` to select, `Shift+J`/`Shift+K` to extend, `⌘A` to select all *of the filtered view*, `Esc` to clear, then a single letter for the verb. Mirror each verb in ⌘K and in a right-click menu, and make `onBulk` optimistic with rollback. Mouse Shift-click on the checkboxes uses TanStack's own range anchor, and the keyboard range uses `anchor`. The two anchors are deliberately separate. **This recipe was type-read against the 9.3.1 `.d.ts` files, not compiled. Run `tsc` before trusting it.**

## Accessibility (grid vs table ARIA roles, keyboard model)

- **Pick one role model.** A read-only list that is only sorted is a semantic `<table>` (or `role="table"`) with `aria-sort` on headers. Do not add arrow-key navigation. Anything with an active row, selection and keyboard verbs is `role="grid"`. Grid commits you to the APG grid keyboard model: one tab stop, arrows inside it, `aria-selected` on rows, and `aria-multiselectable`. The recipe uses a row-level active descendant (`aria-activedescendant` pointing to the row id). Cell-level arrow navigation, which is APG's default for grids, is **not implemented**. Either add Left and Right arrow movement between cells before calling the deal book a conformant grid, or drop to `role="table"` semantics with selection announced through `aria-selected` and a live region.
- **Virtualization hides rows from AT.** Set `aria-rowcount` (total rows plus the header) on the grid and `aria-rowindex` on each rendered row, so a screen reader announces "row 812 of 1,372" rather than "row 12 of 30".
- **Name every checkbox** with the row's company, not "Select row". Give interactive cell content `tabIndex={-1}` so the grid stays one tab stop.
- **Single-key shortcuts must be safe.** WCAG 2.1.4 requires one-character shortcuts to be remappable, disable-able, or active only on focus. The recipe scopes them to a focused grid and ignores them inside text inputs, and `aria-keyshortcuts` advertises them on the bulk bar.
- Density does not change targets on desktop pointer use. The xs (24px) density sits at the WCAG 2.5.8 floor (24×24 CSS px), so never ship xs to touch. See `webview-ui`.

## Gotchas

- **v8 code silently looks right.** `useReactTable`, `getCoreRowModel`, `sortingFn`, `pin('left')`, `onStateChange` and `getSortedRowModel()` options are all v8. In v9 they become `useTable`, the automatic core model, `sortFn`, `pin('start')`, per-slice `on*Change`, and row-model slots in `tableFeatures`.
- **Unstable inputs recompute everything.** Keep `features`, `columns` and `data` at module scope or in state. A `data ?? []` fallback inline is a new array on every render.
- **Selection outlives data.** Deleting a deal leaves its ID in `rowSelection`, so prune it yourself. Always set `getRowId: d => d.id`, because index IDs move when the sort changes. `getSelectedRowModel()` holds only *loaded* rows. Under manual or server pagination, use `getSelectedRowIds()` for bulk actions.
- **Shift is dropped by Radix/shadcn `Checkbox`** (`onCheckedChange(checked)` has no event). Use a native checkbox, or pass the click event to `row.getToggleSelectedHandler()`. Range anchors advance only through that handler. Direct `toggleSelected()` and `setRowSelection()` calls do not move them.
- **Manual modes trust the input.** With `manualSorting` or `manualFiltering`, the client models are bypassed even when registered. The server must return rows already sorted and filtered.
- **Pinned columns need numeric widths and opaque backgrounds.** `width:auto` or a transparent `bg` produces gaps, or content sliding under the pinned column.
- **React Compiler plus memoized cells** can hide builder-method reads such as `row.getIsSelected()`. Subscribe inside the child or pass the selected value as a prop.
- **Virtual counts the wrong thing** if fed `data.length`. Feed it `rows.length` from `getRowModel()`.
- **AG Grid Enterprise is a different npm package with a "Commercial" license.** Importing `ag-grid-enterprise` or `AllEnterpriseModule` into a production build without a key is a licence breach, not a free trial. It also adds roughly 400 KB gzip over Community at the UMD ceiling.

## Sources (URLs actually fetched)
- https://registry.npmjs.org/@tanstack/react-table/latest, https://registry.npmjs.org/@tanstack/table-core/latest, https://registry.npmjs.org/@tanstack/react-virtual/latest, https://registry.npmjs.org/ag-grid-community/latest, https://registry.npmjs.org/ag-grid-enterprise/latest, https://registry.npmjs.org/ag-grid-react/latest (versions, licenses, peers)
- https://registry.npmjs.org/@tanstack/react-table, …/@tanstack/table-core, …/@tanstack/react-virtual, …/ag-grid-community, …/ag-grid-enterprise (publish dates, dist-tags)
- Tarballs read locally: react-table-9.3.1.tgz, table-core-9.3.1.tgz (bundled TanStack Intent skills: getting-started, migrate-v8-to-v9, table-state, table-features/{row-selection, column-pinning, sorting, column-filtering, global-filtering}, with-tanstack-virtual; `dist/**/*.d.ts` signatures), ag-grid-community-36.2.0.tgz and ag-grid-enterprise-36.2.0.tgz (`dist/types/src/main.d.ts` module exports, UMD bundle sizes)
- https://www.ag-grid.com/license-pricing/ (price, perpetual/1-yr updates, Community ✗ / Enterprise ✓ table, trial terms, MIT)
- Not fetched: tanstack.com/table docs pages and the GitHub releases page. The bundled skills in the package are generated from those docs (`sources:` frontmatter cites `docs/framework/react/guide/*.md`).
