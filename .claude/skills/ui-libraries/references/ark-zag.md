# Ark UI · Zag.js — framework-agnostic state machines (Zag) with a thin per-framework component layer (Ark), and the only family here with a real vanilla-JS adapter

> Verified 2026-10-16; versions, licenses and the UNVERIFIED sweep re-checked 2026-10-18 (registry unchanged: vanilla/core 1.46.0 MIT, `@ark-ui/react` 5.39.3 MIT) · `@zag-js/core` 1.46.0 · `@zag-js/vanilla` 1.46.0 (package created 2026-01-02, 32 versions, last publish 2026-10-11) · `@ark-ui/react` 5.39.3 (pins `@zag-js/*` 1.45.0, one minor behind core) · MIT on every package checked · maintained by Chakra Systems ("A project by Chakra Systems, Copyright © 2026" on zagjs.com) — **active**.

Zag is the engine, Ark is the React/Solid/Vue/Svelte wrapper. For Alt. Ego the interesting half is Zag, because it ships `@zag-js/vanilla`, so the machines can run against plain DOM nodes with no component runtime. Radix, Base UI, React Aria and Headless UI are all React-bound (see the sibling files). None of them can do this.

## What it is

- **Machine.** Each widget is its own npm package (`@zag-js/dialog`, `@zag-js/tabs`, ...) that exports `machine`, `connect`, `anatomy`, `props`, `splitProps`. Those are the exact named exports in the `@zag-js/dialog@1.46.0` bundle. The machine is a finite-state chart (core's npm description: "A minimal implementation of xstate fsm for UI machines"). It owns state, transitions, effects (focus trap, scroll lock, outside-dismiss) and guards.
- **connect(service, normalizeProps).** Turns the running machine into an API object: `api.open`, `api.setOpen(...)`, and the prop getters. Dialog's getters are `getTriggerProps`, `getBackdropProps`, `getPositionerProps`, `getContentProps`, `getTitleProps`, `getDescriptionProps`, `getCloseTriggerProps` (read from the bundle). A getter returns a plain object of ARIA attributes, `id`, `data-*` and event handlers.
- **normalizeProps.** A per-framework function that turns that object into the framework's prop dialect, for example `onClick` vs `onclick` or `htmlFor` vs `for`.
- **Adapter.** The zagjs.com "Framework Adapters" guide gives the pipeline as `machine + user props -> useMachine() -> service -> connect(service, normalizeProps) -> element props`. Official adapters are React/Preact, Solid, Vue, Svelte, and **Vanilla JavaScript** ("Subscriptions without a component runtime", linking `packages/frameworks/vanilla`). The per-component docs in `llms.txt` cover only React, Solid, Vue and Svelte. **Vanilla has no component docs**: the adapter exists, the how-to pages don't.
- **Ark UI.** Compound components built on Zag (`Dialog.Root / Trigger / Backdrop / Positioner / Content / Title / Description / CloseTrigger` — part names verified 2026-10-18 from Ark's `dialog/index.ts` source: Root, Trigger, Backdrop, Positioner, Content, Title, Description, CloseTrigger, plus Context and RootProvider). `@ark-ui/react` exports `.`, `./*` (per-component subpaths), `./locale`, `./anatomy`, `./factory`, `./hotkeys`. It pulls about 68 `@zag-js/*` packages plus `@internationalized/date` (3.3 MB unpacked, 3,874 files; tree-shaken in practice).

## Setup in Next.js App Router + Tailwind v4 (Ark)

```bash
npm install @ark-ui/react
```
```tsx
"use client";                                   // own wrapper; machines need the DOM
import { Dialog } from "@ark-ui/react/dialog";  // subpath export './*' verified in package.json
import { Portal } from "@ark-ui/react/portal";  // verified 2026-10-18: `./*` maps to `./src/components/*/index.ts`, and `portal/index.ts` exports `Portal`

export function AstraDialog() {
  return (
    <Dialog.Root>
      <Dialog.Trigger className="min-h-12 px-4">Open</Dialog.Trigger>
      <Portal>
        <Dialog.Backdrop className="fixed inset-0 bg-black/60 data-[state=open]:animate-in" />
        <Dialog.Positioner className="fixed inset-0 grid place-items-center">
          <Dialog.Content className="rounded-2xl p-6 data-[state=closed]:animate-out">
            <Dialog.Title>Astra reading</Dialog.Title>
            <Dialog.Description>Your profile is ready.</Dialog.Description>
            <Dialog.CloseTrigger className="min-h-12 min-w-12">Close</Dialog.CloseTrigger>
          </Dialog.Content>
        </Dialog.Positioner>
      </Portal>
    </Dialog.Root>
  );
}
```
- Ark's source files carry `'use client'` (seen on `dialog-content.tsx` in the repo, 2026-10-18); whether the built dist keeps the banner is UNVERIFIED (dist not inspected). Put interactive pieces in your own `"use client"` file regardless.
- React peer range: `react` and `react-dom` `>=18.0.0` (registry `@ark-ui/react@5.39.3`, 2026-10-18). `sideEffects: false`.
- Tailwind v4 targets the attributes directly: `data-[state=open]:`, `data-[part=content]:`, `data-[highlighted]:`. Nothing to configure.
- The Ark/Zag version lag matters: `@ark-ui/react` 5.39.3 resolves `@zag-js/*@1.45.0` while core sits at 1.46.0. If you also import `@zag-js/*` directly, pin the same minor so you don't ship two cores.

## Vanilla / no-build verdict for Alt. Ego

**Verdict: YES. Zag runs in a single no-build HTML file through native ES modules.** The evidence and the costs:

1. **The adapter is official.** `@zag-js/vanilla` 1.46.0, MIT, npm description "The vanilla wrapper for zag", released in lockstep with core. It exports `VanillaMachine`, `normalizeProps`, `spreadProps`, `mergeProps` and `toStyleString` (read from `dist/index.mjs`).
2. **The API is small (read from `dist/machine.mjs`).** `new VanillaMachine(machine, userProps)` → `.start()` / `.stop()` / `.subscribe(fn)` (returns an unsubscribe) / `.updateProps(p)` / `.service` getter `{ state, send, context, prop, scope, refs, computed, event, getStatus }`.
3. **`spreadProps(node, attrs, machineId?)` diffs onto real DOM.** It keeps a WeakMap of previous attrs per node, adds and removes event listeners, preserves SVG case-sensitive attributes, and returns a cleanup function. This is the vanilla substitute for JSX spreading.
4. **No build needed, but you need an ESM CDN.** The npm `dist/*.mjs` files use bare specifiers (`@zag-js/core`, `@zag-js/store`), so raw jsDelivr/unpkg files won't load without an import map. Two working options:
   - **esm.sh**, which rewrites bare imports and shares dependencies across packages (used in the example below).
   - An **import map** pointing every `@zag-js/*` name at jsDelivr `+esm` URLs (UNVERIFIED, not tested; no primary source found for it in the Zag repo on 2026-10-18).
   - For Capacitor, **vendor the files**. Download the esm.sh `?bundle` output once, put it in `www/vendor/`, and import it relatively. The app then works offline, and the shipped bundle stays pinned and auditable.
5. **Size per machine (esm.sh `?bundle&target=es2022`, measured, gzip -9).** These numbers overcount: each `?bundle` file inlines its own copy of core, dom-query and utils, so adding machines costs less per machine than shown.

| Package @1.46.0 | raw | gzip |
|---|---|---|
| `@zag-js/vanilla` (runtime) | 18.0 KB | 6.9 KB |
| `@zag-js/dialog` (+ focus-trap, aria-hidden, dismissable, remove-scroll) | 43.5 KB | 14.4 KB |
| `@zag-js/tabs` | 16.6 KB | 6.4 KB |
| `@zag-js/accordion` | 8.4 KB | 3.3 KB |

So vanilla plus dialog is about 21 KB gzip, under the self-contained-bundle approach. PRISM's 2026-10-17 spike (os/altego/MEMORY.md) measured one esbuild bundle of vanilla + dialog + tabs at **23.3 KB gz min / 34.4 KB unmin**; separate bundles each duplicate core (tabs +3.5 KB in-bundle vs 6.4 KB alone). Use 23.3 KB as the real figure for that set. React-DOM comparison: UNVERIFIED (not measured; no registry gzip figure exists).

**Minimal working example (dialog). TESTED 2026-10-16** in headless Chromium through Playwright, served over `http://127.0.0.1`. Note: `file://` was blocked by the harness, and Capacitor serves from its own origin anyway. Results:
- **Closed:** the trigger got `aria-haspopup="dialog"`, `aria-expanded="false"`, `aria-controls="dialog:astra:content"`. The content got `role="dialog"`, `aria-modal="true"`, `aria-labelledby`/`aria-describedby` wired to the title and description ids, `hidden`, `tabindex="-1"`, `data-state="closed"`.
- **Open (trigger click):** `open=true`, `hidden` removed, `data-state="open"`. The body got `overflow: hidden; pointer-events: none;` (scroll lock and modal pointer blocking). The content got `pointer-events: auto` plus the vars `--layer-index` and `--nested-layer-count`.
- **Escape:** the dialog closed, `hidden` came back, and the body style was removed.
- **Close button:** the dialog closed and **focus returned to the trigger**.
- **Not confirmed:** initial focus moving into the dialog read as an element with no id (inconclusive), and `aria-hidden` on siblings was not observed on a body-level sibling `<p>`. Resolved on desktop Chromium by PRISM's 2026-10-17 spike (os/altego/MEMORY.md): initial focus moves in, `#app-shell` gets `aria-hidden`, focus trap works, Esc returns focus. The dialog machine's effects list includes `trapFocus` and `hideContentBelow` and imports `@zag-js/aria-hidden` (dialog.machine.ts, 2026-10-18). Still UNVERIFIED on device: VoiceOver/WKWebView behavior (not tested).

```html
<button id="trigger">Open</button>
<div id="backdrop"></div>
<div id="positioner"><div id="content">
  <h2 id="title">Astra reading</h2><p id="desc">Profile ready.</p>
  <button id="close">Close</button>
</div></div>
<script type="module">
  import * as dialog from "https://esm.sh/@zag-js/dialog@1.46.0";
  import { VanillaMachine, normalizeProps, spreadProps } from "https://esm.sh/@zag-js/vanilla@1.46.0";
  // Capture node refs ONCE: spreadProps rewrites ids to "dialog:astra:trigger" etc.,
  // so getElementById("trigger") returns null on the 2nd render (hit in testing).
  const els = Object.fromEntries(["trigger","backdrop","positioner","content","title","desc","close"]
    .map((k) => [k, document.getElementById(k)]));
  const $ = (k) => els[k];
  const m = new VanillaMachine(dialog.machine, { id: "astra", modal: true });
  function render() {
    const api = dialog.connect(m.service, normalizeProps);
    spreadProps($("trigger"),    api.getTriggerProps());
    spreadProps($("backdrop"),   api.getBackdropProps());
    spreadProps($("positioner"), api.getPositionerProps());
    spreadProps($("content"),    api.getContentProps());
    spreadProps($("title"),      api.getTitleProps());
    spreadProps($("desc"),       api.getDescriptionProps());
    spreadProps($("close"),      api.getCloseTriggerProps());
  }
  m.subscribe(render);   // re-run on every transition
  m.start();
  render();              // first paint
</script>
```
How it works: `render` recomputes all props on every transition and `spreadProps` diffs them in. Zag generates every part's id from the machine `id` in the form `<scope>:<id>:<part>` (seen: `dialog:astra:content`), `spreadProps` writes it, and the machine then finds its nodes by that id. Use one unique `id` per instance. To keep your own ids, pass the `ids` prop (`VanillaMachine` destructures `{ id, ids, getRootNode }`; dialog's `ElementIds` keys are `trigger`, `positioner`, `backdrop`, `content`, `closeTrigger`, `title`, `description`, all optional strings, `trigger` may also be a function of value; dialog.types.ts, 2026-10-18).

## The behavior it gets right

- **Dialog / Drawer.** Focus trap, `aria-hidden` on siblings, scroll lock and outside/Escape dismissal, each in its own package (`@zag-js/focus-trap`, `aria-hidden`, `dismissable`, `remove-scroll` are dialog's declared deps). It's the same layered approach as Radix, but framework-free. Drawer is a separate machine.
- **Menu / Context Menu / Nested Menu / Navigation Menu / Select / Combobox / Listbox / Cascade Select.** Collection-driven (`@zag-js/collection`), with typeahead and keyboard navigation. Verified from source 2026-10-18: menu has typeahead (`getByTypeahead`, `typeahead: true`); combobox sets `role="combobox"` with `aria-activedescendant`, and its list is `listbox` (or `dialog` when not composite) with `role="option"` items. Full WAI-ARIA keyboard conformance per widget: UNVERIFIED (not run against the APG tables).
- **Machines Radix/Base UI lack** (from the zagjs.com component list): Angle Slider, Carousel, Clipboard, Color Picker, Date Input, Date Picker, Editable, File Upload, Floating Panel, Image Cropper, Marquee, Number Input, Pagination, Password Input, Pin Input, QR Code, Rating Group, Signature Pad, Splitter, Steps, Tags Input, Timer, Tour, Tree View. Plus utilities: Async List, Focus Trap, Hotkeys. React Aria covers some of these (date/color/number). For Alt. Ego the relevant ones are **Steps, Tour, Pin Input, Rating Group, Timer and Toast**, which map to onboarding, the identity quiz and habit check-ins.
- **Presence.** A standalone `@zag-js/presence` machine keeps an element mounted until its exit animation ends. It works with CSS-only motion (Alt. Ego's constraint).

## Styling hooks

Every part gets `data-scope="<component>"` and `data-part="<part>"` (both strings present in the dialog bundle), plus `data-state` (`open`/`closed`, `checked`, ...) and per-component flags such as `data-highlighted`, `data-disabled` and `data-orientation` (read from source 2026-10-18: tabs also emit `data-focus`, `data-selected`, `data-value`, `data-ownedby`; menu emits `data-highlighted`, `data-disabled`, `data-placement`, `data-side`; listbox emits `data-highlighted`, `data-selected`, `data-empty`, `data-orientation`. Other components not checked). Target them with plain CSS and no classes:

```css
[data-scope="dialog"][data-part="content"][data-state="open"] { animation: in .2s ease-out; }
[data-scope="tabs"][data-part="trigger"][data-selected] { ... }  /* verified: tabs.connect.ts sets data-selected */
@media (prefers-reduced-motion: reduce) { [data-scope] { animation: none !important; } }
```
Observed on a live dialog: `data-ownedby="astra"` on the trigger; `--layer-index`, `--nested-layer-count` on content/backdrop and `--z-index` on backdrop (inline style, use them to stack nested layers); `pointer-events:none` inline on the positioner while closed. Ark's `anatomy` export, and each Zag package's `anatomy`, give you the part list programmatically.

## Replicate without the dependency

The verdict is yes, so this section is a **vanilla integration recipe** rather than a rebuild.

1. **Vendor, don't CDN.** Capacitor ships a static bundle, so a CDN import means a network dependency at app launch. Once per version bump, run `curl -L https://esm.sh/@zag-js/<pkg>@1.46.0/es2022/<pkg>.bundle.mjs > www/vendor/zag-<pkg>.js`, and do the same for `vanilla`. **Name the files `.js`, not `.mjs`** (PRISM spike 2026-10-17, os/altego/MEMORY.md: Express 4 mime 1.x serves `.mjs` with the wrong type under Capacitor + nosniff; corrected 2026-10-18). Better still, one esbuild bundle of the set you use (vanilla+dialog+tabs = 23.3 KB gz min). Import them relatively. Pin in one file (`vendor/VERSIONS`) and diff on upgrade.
2. **One helper, many widgets.** Write `mount(pkg, rootEl, props, partsMap)`. It creates the `VanillaMachine`, subscribes a render that loops `partsMap` (`{ trigger: "getTriggerProps", ... }`) through `spreadProps`, starts the machine, and returns `() => { cleanups.forEach(f=>f()); machine.stop(); }`. Call the teardown when a screen is swapped out of the single document. If you don't, listeners leak.
3. **Repeated parts** (tabs triggers, accordion items) take arguments: `api.getTriggerProps({ value })`. Render loops over the DOM nodes and passes each node's `data-value`.
4. **Touch targets.** Zag sets no sizes. Apply the 48px floor in CSS: `[data-part$="trigger"], [data-part="item"] { min-height: 48px; }`.

## Gotchas

- **Zag rewrites your element ids.** `id="trigger"` becomes `dialog:astra:trigger` after the first `spreadProps`. Any `getElementById` lookup or CSS `#trigger` selector breaks on the next render. Hold node refs, and style by `data-scope`/`data-part`, never `#id`. This came up in the live test.
- **Modal sets `pointer-events: none` on `<body>`.** Anything outside the dialog that must stay tappable, such as a toast region, needs its own `pointer-events: auto`.
- **Two cores.** Each esm.sh `?bundle` file inlines `@zag-js/core` and dom-query. That is harmless for size, but separate copies mean separate module state. The test used the non-`?bundle` URLs, which share dependencies. Whether mixed `?bundle` copies interoperate is UNVERIFIED (no primary source; not tested), so prefer one strategy. PRISM's spike confirms separate bundles each duplicate core.
- **No vanilla docs.** You read the React docs and translate: `useMachine` → `new VanillaMachine().start()`, and `{...api.getXProps()}` → `spreadProps(el, api.getXProps())`.
- **`spreadProps` owns `class` and `style` if the props contain them.** When a key disappears it clears `className` and `""`. Keep your own classes on the element and never pass `class` through the props object.
- **Ark lags Zag** by a minor version (5.39.3 → zag 1.45.0 vs 1.46.0).
- **Re-render cost.** `render` re-runs every getter on every transition. That's fine for a handful of parts. For a long listbox, scope renders per item (UNVERIFIED perf numbers; none published in the Zag repo, none measured here).
- **WebKit/Capacitor.** ESM, WeakMap and `addEventListener` are all baseline, so nothing exotic. The scroll lock under iOS WKWebView with the keyboard open was not tested. Check it on a device, per the webview-ui skill.

## Use / don't use

- **Alt. Ego (one HTML file, Capacitor):** **ADOPT Zag vanilla for the hard widgets**: dialog/drawer, menu, select/combobox, tabs, toast, pin input, steps/tour. Vendor the bundles. Keep trivial disclosure on native `<details>`/`<dialog>` where that's enough. Don't hand-replicate focus trap and dismiss-stack logic that Zag already gets right.
- **Prototypes (React + TS + Tailwind v4):** use shadcn/Radix or Base UI by default, since they have the bigger example ecosystem. Reach for Ark when you need a machine they lack (date picker, tour, signature pad, color picker, tree view).
- **Next prod:** Ark is viable. It's MIT and actively released, and the same machines can later back a vanilla or Capacitor surface, which is the real strategic upside: one behavior engine across the Next site and the Alt. Ego app. The cost is the larger dependency fan-out and docs that are thinner than Radix's.

## Sources (fetched 2026-10-16)

- https://registry.npmjs.org/@zag-js/core/latest · /@zag-js/vanilla/latest · /@zag-js/vanilla (time + versions) · /@zag-js/dialog/latest · /@zag-js/types/latest · /@ark-ui/react/latest
- https://data.jsdelivr.com/v1/packages/npm/@zag-js/vanilla@1.46.0?structure=flat
- https://cdn.jsdelivr.net/npm/@zag-js/vanilla@1.46.0/dist/index.mjs · /dist/machine.mjs · /dist/spread-props.mjs
- https://esm.sh/@zag-js/{vanilla,dialog,tabs,accordion}@1.46.0/es2022/*.bundle.mjs (sizes measured locally)
- https://zagjs.com/llms.txt · https://zagjs.com/guides/framework-adapters
- 2026-10-18 re-check: https://registry.npmjs.org/@zag-js/vanilla/latest · /@zag-js/core/latest · /@ark-ui/react/latest (peers, exports, sideEffects) · https://raw.githubusercontent.com/chakra-ui/zag/main/packages/machines/ {tabs/src/tabs.connect.ts, tabs/src/tabs.anatomy.ts, dialog/src/dialog.types.ts, dialog/src/dialog.connect.ts, dialog/src/dialog.machine.ts, menu/src/menu.connect.ts, menu/src/menu.machine.ts, listbox/src/listbox.connect.ts, combobox/src/combobox.connect.ts} · https://raw.githubusercontent.com/chakra-ui/ark/main/packages/react/src/components/ {dialog/index.ts, dialog/dialog.ts, dialog/dialog-content.tsx, portal/index.ts}
- os/altego/MEMORY.md, 2026-10-17 entry (PRISM Zag spike: 23.3 KB gz, .js not .mjs, desktop focus and aria-hidden)
- Live test: the vanilla dialog page loaded esm.sh `@zag-js/dialog@1.46.0` + `@zag-js/vanilla@1.46.0` in Playwright Chromium (attributes quoted above come from that run)
