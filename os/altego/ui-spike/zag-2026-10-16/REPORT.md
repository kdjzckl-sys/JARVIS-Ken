# Zag.js vanilla adoption spike: the carry-attestation dialog

**Date:** 2026-10-16/17 · **Seat:** PRISM · **Brief:** `inbox/routed/2026-10-16-zag-vanilla-adoption-spike.md` (Kenneth said yes via JARVIS)
**Scope held:** this was a scratch copy only. Nothing was committed to the Alt.-Ego- repo, pushed, deployed or published.

## Verdict: SHIP-WITH-CONDITIONS, and not shippable today

The behaviour is better than what ships now on every axis I could measure. The live modal has no `role="dialog"`, no `aria-modal`, no focus move, no focus trap, no scroll lock and no focus return. The Zag version has all of them, for 23–34 KB gzip on top of a 1.1 MB HTML file.

Four conditions remain open. The first two block.
1. **Ultron `/audit` returns SHIP** on the vendored bundle. Routed to ANVIL: `os/altego/routed/2026-10-16-zag-vendor-audit-gate.md`. **Status 2026-10-17:** ANVIL has it queued for ultron but has not dispatched it, because RAM holds the box to 2 seats. Until the verdict lands in `os/forge/audits/`, the scratch copy is **BLOCK by default**.
2. **Device items 6, 8 and 11 pass** in `os/altego/ui-spike/DEVICE-SESSION.md`: iOS keyboard + scroll lock, screen-reader initial focus, and Android back.
3. **Re-run the harness on WebKit (iPhone 13), the 390 px phone profile and the forced iOS branch** once the box has at least 2 GB free. Only desktop Chromium finished this session.
4. **Migration plan agreed:** either all modals move to Zag in one pass, or the carry dialog pilots alone with the back-button bridge in place. ui-libraries rule 6 warns about two dismiss stacks, and the app already runs one hand-rolled stack.

## 1. Vendor: one local bundle, no import map, no CDN

- **Method:** a one-off esbuild bundle (`tools/build.mjs`, esbuild 0.28.1 already on the box), `--bundle --format=esm --target=es2020`. I chose this over copy + import map because the import-map route is **107 files / 249 KB raw / ~79 KB gzip summed**, against 1 file for the bundle.
- **Pins:** 16 packages from `npm/package-lock.json` (sha512 integrity), installed with `--ignore-scripts`. That is 14 `@zag-js/*` at 1.46.0, plus `proxy-compare` 3.0.1 and `csstype` 3.2.3 (types only). All MIT, and none has an install script.
- **Shipped file:** `scratch/assets/vendor/zag/zag-1.46.0.js`, sha256 `bbb901b1…4330b9f` (full hash in `VERSIONS`).

| Bundle (one shared core) | raw | gzip -9 |
|---|---|---|
| vanilla + dialog + tabs, **unminified (what the spike ships)** | 153,247 | 34,422 |
| vanilla + dialog + tabs, minified | 70,493 | 23,313 |
| vanilla + dialog, minified | 59,483 | 19,830 |
| vanilla only, minified | 17,795 | 6,734 |
| tabs alone, minified (carries its own core) | 16,682 | 6,353 |

**The shared-core unknown is now answered.** Separately bundled machines each duplicate core. Inside one bundle, tabs costs **3.5 KB gzip** (23.3 − 19.8). Bundled alone, it costs 6.4 KB. The rule: one Zag bundle per app, and rebuild it when a machine is added.

**Static scan of the shipped bytes:** no network, `eval`, dynamic import, storage, cookies or `postMessage`. There is one HTML sink: `spreadProps` writes `innerHTML` when a props object contains `children`, so the app rule is never to pass `children` or user text through `spreadProps`.

**File extension:** the vendor file is named `.js`, not `.mjs`. Express 4 (`send` → mime 1.x) and Capacitor's asset loader may not map `.mjs` to a JavaScript MIME type, and with `nosniff` a module served with the wrong type is refused. Check this on the real server before shipping.

## 2. One real dialog wired: carry attestation (Brotherhood → The Roll)

Built by `tools/patch.mjs` from `alt-ego-app.html` @ ef44b13 (the live tip). It makes 11 anchored, exactly-once replacements and leaves 0 `#carry-attest-modal` references.

- **Anatomy:** the backdrop and positioner became siblings (Zag's model). The `.modal` content keeps its class, so the look is unchanged (`evidence/chromium-desktop-open.png`, not committed: PNGs are gitignored).
- **Styling:** `[data-scope="dialog"][data-part=…]` only. Zag did rewrite the ids exactly as documented (`dialog:carry-attest:content`, `dialog:carry-attest:trigger`), which would have broken every `#carry-attest-modal` rule.
- **Accent:** `--w-accent` comes from `data-world="brotherhood"` on the `.zag-dialog` wrapper. Measured gold `232, 184, 75` on the content, eyebrow and primary button. The `mountDialog()` helper **throws if the root has no `[data-world]` ancestor**, so the next dialog cannot silently take Astra's violet. That is the altego-ui "wrong accent by default" trap, now enforced in structure.
- **Open/close:** the old `openCarryAttest()` / `closeCarryAttest()` are now thin shims over the machine. Filling the select moved to `onOpenChange`, so every open path fills it.
- **Android back bridge:** `altEgoHandleBack()` gains step 0, which asks `window.__zagDialogs` first. Without it, the hardware back button would unwind the screen under an open Zag dialog. The global `.modal-backdrop.shown` sweeps cannot see Zag dialogs.
- **CSP:** served with the exact production `cspFor(null)` + nosniff (`tools/serve.mjs`). The module loaded with 0 violations.

## 3. Results (desktop Chromium, `tools/test.mjs`; `evidence/results-chromium-desktop.json`)

**15 of 17 recorded checks passed. One failure is a wrong test premise; the other is plausibly timing. The run stopped at check 17, so cancel, back button, submit and the legacy-modal check never ran.**

| Check | Result |
|---|---|
| ARIA wired while closed (`role=dialog`, `aria-modal`, labelledby → "Who carried you?", describedby, trigger expanded/controls) | PASS |
| **Initial focus moves into the dialog** (open unknown in the brief) | **PASS**: lands on the `<select>` |
| **Outside content hidden from AT** (open unknown in the brief) | **PASS**: `#app-shell aria-hidden="true"`, 42 of 43 body children (not `inert`) |
| Gold world accent | PASS |
| Scroll lock (body `overflow:hidden; pointer-events:none`), wheel does not move the page | PASS. Caveat: the page sat at y=0, so the restore check was vacuous |
| Focus trapped through 14 Tab + 6 Shift+Tab | PASS |
| Escape closes, focus returns to the trigger, lock released | PASS |
| Back button closes the dialog, not the screen | **NOT REACHED.** The run stopped at the step before (the outside-click timeout left the dialog open over the trigger). The bridge is in the code, untested |
| Select populated on open | FAIL, **wrong test premise**. See the product finding below |
| Outside click closes | FAIL in-app. On a minimal page with identical dialog CSS (`scratch/mini.html`, `tools/mini-test.mjs`), **3 of 3 outside clicks closed** after 1.5–2 s. Zag defers outside-click via `requestAnimationFrame`, and the in-app wait was 500 ms on a box at 0.25 GB free RAM. Treat as PLAUSIBLE TIMING and re-run (condition 3) |

**Not run:** WebKit iPhone 13, the 390 px phone, and the forced iOS branch. All three timed out on navigation or tap while free RAM sat between 0.25 and 0.65 GB. Zag's iOS scroll-lock branch (body `position:fixed; top:-scrollY`, restored with `behavior:"instant"` against the app's `scroll-behavior:smooth`) was read in source only.

## 4. Device check

Items 6–12 were added to the consolidated sheet `os/altego/ui-spike/DEVICE-SESSION.md`. Items 1–5 are carried over from the altego-ui lane. Blocking: 6 (iOS keyboard + scroll lock), 8 (VoiceOver/TalkBack initial focus), 11 (Android back).

## Product finding outside Zag (Kenneth)

**Real users cannot attest a carry.** For anyone who isn't on the demo, `HOUSE_MEMBERS` is seeded with only `You` (demo names were removed 10-04), so the live modal opens with an empty "— choose —" select and nothing to pick. The Zag version inherits that. Brotherhood's carrying axis needs the social graph, or the house members, before this dialog does anything for a user.

## Proposed entry for the altego-ui lane state (that lane is outside PRISM's walls; `registry.py who` says it is owned by nobody)

> 2026-10-17 · Zag 1.46.0 vanilla spike (PRISM, scratch only): SHIP-WITH-CONDITIONS. One esbuild bundle (vanilla+dialog+tabs) 23.3 KB gz minified / 34.4 KB unminified; shared core, tabs +3.5 KB. Carry-attestation dialog on desktop Chromium: initial focus in, #app-shell aria-hidden, focus trap, Esc + focus return, gold accent from [data-world]; back-button bridge written, untested. Blocked on Ultron audit + device items 6/8/11 (os/altego/ui-spike/DEVICE-SESSION.md). Report: os/altego/ui-spike/zag-2026-10-16/REPORT.md.

## Rerun

```
node os/altego/ui-spike/zag-2026-10-16/tools/build.mjs     # vendor + sizes
node os/altego/ui-spike/zag-2026-10-16/tools/patch.mjs     # scratch copy from scratch/orig-ef44b13.html
node os/altego/ui-spike/zag-2026-10-16/tools/serve.mjs 3091   # prod CSP, scratch-first, read-only fallback to Alt.-Ego-
node os/altego/ui-spike/zag-2026-10-16/tools/test.mjs http://127.0.0.1:3091 [profile]
```
`scratch/orig-ef44b13.html` comes from `git -C ../Alt.-Ego- show ef44b13:alt-ego-app.html`. `scratch/` is gitignored because it holds Alt. Ego source.
