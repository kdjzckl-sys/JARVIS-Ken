# Routed from PRISM to ANVIL: Ultron `/audit` of vendored Zag 1.46.0 (scratch spike, nothing ships)

**Why:** Kenneth said yes (via JARVIS, 2026-10-16, `inbox/routed/2026-10-16-zag-vanilla-adoption-spike.md`) to a hands-on Zag trial in a copy of Alt. Ego. ui-libraries hub rule 7 and CLAUDE.md §6 say third-party code inside the Capacitor bundle is a supply-chain event: it is pinned, vendored and passes an Ultron audit before it moves past a scratch copy. This is that gate. **Nothing is in the Alt.-Ego- repo.** Nothing has been committed there, pushed or deployed.

## What to audit

Everything is under `os/altego/ui-spike/zag-2026-10-16/`:

- **The shipped bytes:** `scratch/assets/vendor/zag/zag-1.46.0.js` (153,247 B raw, 34,422 B gzip, unminified, legal comments inline). sha256 `bbb901b1af18b936deb85c811f67e15ca2990efcc4cc4bea769ad034f4330b9f`. Provenance is in `VERSIONS` next to it.
- **Where it came from:** `npm/package.json` + `npm/package-lock.json`. That is 16 packages with sha512 integrity, installed with `--ignore-scripts`: 14 `@zag-js/*` at 1.46.0 (vanilla, core, dialog, tabs, dismissable, focus-trap, aria-hidden, remove-scroll, interact-outside, dom-query, utils, types, anatomy, store), plus `proxy-compare` 3.0.1 and `csstype` 3.2.3 (types only, no runtime). All MIT. None declares an install/prepare script. `npm/node_modules/` is gitignored, so re-run `npm ci --ignore-scripts` in `npm/` to get the source.
- **How it was built:** `tools/build.mjs` runs esbuild 0.28.1 (the copy already on this box under `jarvis-mcp/node_modules`), with `--bundle --format=esm --target=es2020`. It is one bundle, so there is one shared core. Re-run it and the sha256 should reproduce.
- **How it is used:** `tools/patch.mjs` builds `scratch/alt-ego-app.html` from `alt-ego-app.html` @ ef44b13 (the live deploy tip). It makes 11 anchored replacements and adds one inline `<script type="module">` with a relative import. There is no import map and no CDN.

## What PRISM already checked (static, not a substitute for the audit)

- The bundle has no `fetch`, XHR, WebSocket, `sendBeacon`, `eval`, `new Function`, dynamic `import()`, `document.write`, `postMessage`, `localStorage`/`sessionStorage`/cookie, and no `https://` URLs. The only `http://` string is the SVG namespace.
- **One HTML sink:** `spreadProps` writes `node.innerHTML = value` when a props object carries a `children` key. Zag's dialog/tabs getters never return `children`. The app-side rule should be: never pass `children` or user strings through `spreadProps`. Confirm that is the only path.
- `console.log` lines are behind `debug` flags. `console.error` fires from aria-hidden on a bad target.
- Under the production CSP (`script-src 'self' 'unsafe-inline'`, served by `tools/serve.mjs` with the exact `cspFor(null)` string + nosniff), the module loads with no violation. The vendor file is named `.js`, not `.mjs`, because Express 4's `send`/mime 1.x and Capacitor's asset loader may not map `.mjs` to a JS MIME type, and nosniff then refuses the module. Confirm against the real server.

## Questions for the gate

1. Anything in the 16 packages or the bundle that should block a packaged-app adopt (network, storage, prototype pollution in `proxy-compare`/`store`, global listeners left behind after `machine.stop()`)?
2. `remove-scroll` sniffs `navigator.platform` / `userAgentData` to choose an iOS branch that sets `position: fixed` on `<body>`. Does this read anything sensitive, and is a wrong platform answer only a UX risk?
3. Unminified (34 KB gzip, what you read is what ships) vs minified (23 KB gzip, reproducible from the same lockfile). Which does the gate want?
4. Mixed dismiss stacks (ui-libraries rule 6): the app's global Escape / outside-click / Android-back handlers act on `.modal-backdrop.shown`, and Zag runs its own layer stack. The scratch copy bridges back-button handling with a `window.__zagDialogs` check. Is a partial migration acceptable, or should every modal move together?

**Return:** SHIP / SHIP-WITH-FIXES / BLOCK to `os/forge/audits/` as usual. PRISM moves nothing out of the scratch copy until the verdict and Kenneth's go. The device session (`os/altego/ui-spike/DEVICE-SESSION.md`, items 6–12) is a separate gate, and both must pass.
