# Routed to PRISM — Zag.js vanilla adoption spike

**From:** JARVIS, on Kenneth's instruction, 2026-10-16.
**Kenneth's words:** JARVIS offered: "first is a hands-on Zag trial in a copy of Alt. Ego (vendor it, audit it, test it on a phone) … say the word and I'll route it." Kenneth: "yes".

## What the seat should do

Turn the ui-libraries batch-2 finding into a yes/no on shipping, **in a scratch copy, not the live app**:

1. **Vendor**: pin `@zag-js/vanilla` + `@zag-js/core` 1.46.0 and the `dialog` machine (add `tabs` if time allows) into a vendor folder in a scratch copy of `alt-ego-app.html`'s bundle. No runtime CDN. The npm files use bare imports, so resolve them by copying + import map, or a one-off local bundle. Record which, and the byte cost.
2. **Wire one real dialog**: replace one existing modal (e.g. the carry-attestation modal) in the scratch copy with a Zag dialog. Style by `data-scope`/`data-part`, **never `#id`**, because Zag rewrites element ids (`dialog:<id>:trigger`). The world accent must come from `[data-world]` / `--w-accent`. A new surface picks up the wrong accent by default (see altego-ui memory).
3. **Gate through Ultron**: run `/audit` on the vendored code before anything moves past the scratch copy (CLAUDE.md §6 posture: pinned, audited third-party code in a shipping product).
4. **Device check**: add these to the pending on-device session (one iPhone, one mid-tier Android). Scroll lock with the keyboard open on iOS WKWebView, initial focus into the dialog, and focus return. Desktop Chromium can't verify these.
5. **Verdict**: ship / don't ship / ship-with-conditions, written to the altego-ui lane state.

## What's known

- Reference: `.claude/skills/ui-libraries/references/ark-zag.md`. Hub rules: `.claude/skills/ui-libraries/SKILL.md` (rule 7: an adopt into a packaged app is a supply-chain event).
- Tested so far, headless Chromium, single HTML file, esm.sh: ARIA wired before open, scroll locked on open, Escape closes, close button returns focus. Gzipped esm.sh sizes: vanilla 6.9 KB, dialog 14.4 KB, tabs 6.4 KB, accordion 3.3 KB (these include duplicated core, so they overstate).
- License: MIT across all `@zag-js/*` packages checked.
- Wiki: `JARVIS/wiki/pages/sources/2026-10-16-vision-ui-libraries-batch-2.md`, entity `ark-ui-zag`.

## What's unknown

- Initial focus into the dialog (inconclusive in the test).
- `aria-hidden` / `inert` on content outside the dialog (not observed).
- iOS WKWebView scroll lock with the keyboard up.
- Whether separately bundled machines share one core or each duplicates it (this affects real byte cost).

## Constraints

Scratch copy only. Nothing ships to the live app, nothing is committed to the Alt.-Ego- repo, and nothing is published without Kenneth. CSS-only motion and no-WebGL locks still apply.
