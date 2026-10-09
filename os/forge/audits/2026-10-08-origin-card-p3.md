---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-10-08
scope: Alt.-Ego- feat/origin-card, git diff c46446e..5ce805d (8c53f4e Origin Card share, 5ce805d ?c= attribution) - landing ?c= reflection, events.js enum filter, card PNG privacy, share path
p0_count: 0
p1_count: 1
p2_count: 0
p3_count: 3
vision_topics: 1
top_finding: Origin Card sigil publishes the user's exact whole-sign placements (Sun/Moon/planets/nodes/ascendant); birth date and roughly the hour come back out with a brute-force script. Drop the marks from the card.
---

# Alt. Ego Origin Card: security audit, 2026-10-08

**Verdict: SHIP-WITH-FIXES.** The P3 attribution surface (`?c=`, events filter) is clean and ships as is. The card cannot ship publicly until P1-1 is fixed. The fix is XS: stop drawing the placement marks.

## Scope

Read-only review of `C:\Users\lionelke\Downloads\Alt.-Ego-` on `feat/origin-card`, `git diff c46446e..5ce805d` (4 files, +587/-4): `index.html`, `server/routes/events.js`, `alt-ego-app.html`, `server/check-html-js.mjs`. I traced each finding back into the unchanged code it depends on: `markRevealChart()`, the chart engine's `longitudeToSignHouse` / whole-sign placements, `AE.track`, the server CSP in `server/server.js`, and the app's meta CSP. Nothing was run against a live server. No credentials were used.

## Threat model

1. **A curious follower with a script.** A friend posts the card to an Instagram Story under their own handle. Anyone who sees the Story and has a few lines of `swisseph` or astronomy-engine can turn the card back into birth data. Date of birth is a standard knowledge-based-auth answer and an identity-theft input, and here it is publicly attached to a named account.
2. **An anonymous funnel spammer.** `/api/events` is unauthenticated by design. Someone could push junk or inflated `share_card_*` / `landing_view{ref:card}` rows to bloat the table or fake the k-factor readout.
3. **A hostile referral link.** A crafted `alt-ego.org/?c=<payload>` link aimed at reflected or DOM XSS on the landing page, or at prototype pollution through the lookup.

## Findings

### P0: none

### P1: fix before the card ships

#### [P1-1] The Origin Card sigil carries the user's exact birth chart, so birth date and roughly the hour can be recovered from a public image
- **Where:** `alt-ego-app.html:11366-11393` (`originSigilGeometry`: `inMarks` circles go to `out.marks`, lines go to `out.ticks`) and `:11497-11503` (`geo.ticks` / `geo.marks` are drawn onto the 1080x1920 canvas). The source is `markRevealChart()` at `:11239`, which runs at `:11136`, before `originPrepare()` at `:11164`, so the marks are always there when the card renders.
- **What:** `markRevealChart` places one dot and one tick per placement at `chartAngle = (house-1)*30 + degree`. The engine uses **Whole Sign** houses (`computedSettings.houseSystem: 'Whole Sign'`), and `degree` is the degree within the sign (`longitudeToSignHouse`, `:6889`). That makes every dot's angle exactly the planet's sidereal ecliptic longitude minus the start of the ascendant's sign. The card therefore contains all of these at ~0.01° source precision:
  - ascendant (drawn larger, so it is identifiable)
  - Sun, Moon, Mercury, Venus, Mars, Jupiter, Saturn
  - both lunar nodes, which are an exactly opposite pair and easy to spot

  On the canvas the ring sits at r ≈ 400px, about 0.14° per pixel, and the dots are ~13px wide, so their centres survive Instagram recompression. The dots carry no labels, but that does not protect anything. A brute-force search over candidate datetimes, matching the unordered configuration without regard to rotation, recovers:
  - the year (Saturn and Jupiter) and the exact day (Sun)
  - the time of day to roughly ±30 minutes (the Moon moves ~13°/day, about 0.55° per hour)
  - local sidereal time (the ascendant's exact in-sign degree), which combined with the time gives a rough birth longitude.

  The brief's framing ("the Sun's house roughly encodes time of day") understates this a lot. This is the whole chart, not one house. The code's own privacy comment at `:11298-11304` says the sigil is "GEOMETRY only", and that comment is why the fillText hook passed it. The geometry *is* the birth data.
- **Why it matters:** The card exists to be posted publicly under the user's own identity. It hands a linkable date of birth, plus approximate birth time and region, to anyone who wants them. It also contradicts how privacy.html frames birth details as collected for the chart engine and shared only with named providers. Users see a 108px preview and have no reason to think the decorative dots are their birth data, so this is not informed consent. A secondary issue: the marks come from `localStorage['altego.chartObject']`, not from `state`, so on a shared device the card can carry a *previous* user's chart under the current user's archetype.
- **Verdict on ANVIL's question:** **Not acceptable. Decouple it.** Birth data must not reach a public artifact even in encoded form. Seeding from the archetype only is fine, because the archetype is already printed on the card in plain text.
- **Fix (XS):** never read the marks group for the card.
  ```js
  // originSigilGeometry(): placements ARE birth data -- never on the card.
  svg.querySelectorAll('circle, line').forEach(el => {
    if (marksG && marksG.contains(el)) return;
    ...
  });
  ```
  Delete the `geo.ticks.forEach` / `geo.marks.forEach` draws at `:11497-11503`, and fix the comment at `:11298-11304` so it says why. If the bare wheel looks too empty, add ornament derived **only** from `data.key`, for example a fixed per-archetype set of 5-7 angles from a constant table or a hash of the key. That encodes nothing the headline doesn't already say.
- **Regression test (add it, so this can't come back):** render the card twice with the same `state.archetype` and two different `altego.chartObject` values. Assert that `toDataURL()` is byte-identical. A fillText hook can't catch geometry leaks; a pixel-identity test can.
- **Effort:** XS (about 10 lines plus one test).

### P2: none

### P3: backlog

#### [P3-1] `ORIGIN_THEMES[t]` lookups accept prototype keys
- **Where:** `alt-ego-app.html:11333` (`originLoadTheme`), `:11615` (`originRender`), `:11455` (`originDraw`), `:11734` (`originSetTheme`).
- **What:** If localStorage holds `altego.originCardTheme = "__proto__"` (or `"constructor"`, `"toString"`), the check passes because `ORIGIN_THEMES["__proto__"]` is `Object.prototype`. The card then draws with undefined colours, and the server drops the theme prop. No security impact: writing that localStorage key already requires same-origin script. Flagged for consistency with the `hasOwnProperty` discipline used on the landing page and in `events.js`.
- **Fix:** `const hasTheme = t => Object.prototype.hasOwnProperty.call(ORIGIN_THEMES, t);` and use it in all four places.
- **Effort:** XS

#### [P3-2] Anyone can inflate the k-factor readout anonymously
- **Where:** `server/routes/events.js:62-63` and `:98-102`.
- **What:** Both new event names and `landing_view{ref:'card'}` can be forged by anyone at 600 events/min/IP, with any `anonId`. Junk can't get in: the enum filter holds, and see "ruled out" below. But the numbers themselves can be fabricated. This is the same class as every other anonymous event and adds no new storage risk. `landing_view` props actually got *tighter*: before, they were 12 free 200-char strings; now they are two enums.
- **Fix:** none needed at this stage. When k gets read, count `landing_view{ref:card}` only for anon_ids that later produce `intake_start` or `signin_request`. That denominator is expensive to forge.
- **Effort:** S, whenever the readout is built.

#### [P3-3] Share failures fail silently or with a false message (functional, not a security issue)
- **Where:** `alt-ego-app.html:11642-11653`, `:11696-11711`, `:11663-11676`.
- **What:**
  - `originPrepare` and the render in `originShareClick` have no `.catch`. If drawing throws, the result is an unhandled rejection and the status stays stuck on "Preparing your card…".
  - In the Capacitor shells, Android WebView has no `navigator.share` and ignores `<a download>` on blob URLs without a native DownloadListener. iOS WKWebView ignores `download` the same way. The fallback reports "Card saved." when nothing was saved.
- **Fix:** add `.catch(() => originStatus('Could not draw the card. Try again.'))`. In native builds (`window.Capacitor?.isNativePlatform()`), use `@capacitor/share` + `@capacitor/filesystem` instead of the anchor.
- **Effort:** S

## Ruled out (verified against the code)

- **Reflected or DOM XSS via `?c=` (index.html:1046-1080):** the raw value never reaches the DOM or an event. It is length-capped at 16, lowercased, and accepted only on an own-key match against `CARD_NAMES`. The headline is built from the map's constant names with `createElement` / `createTextNode` / `textContent`. `__proto__`, `constructor`, and Unicode case tricks (`İ` → `i̇`) all fail the match. No `innerHTML` anywhere in the path. Clean.
- **Prototype pollution:** the client uses `hasOwnProperty.call`. On the server, `cleanProps` writes into `{}`. A JSON own-key `"__proto__"` with a string value assigned to `out.__proto__` is a no-op, and object values are dropped before assignment. `enumProps` uses `hasOwnProperty.call` and builds a fresh `{}`. No path.
- **Bypassing the enum filter:** I checked each shape.
  - `props` sent as an array, or as nested objects/arrays: `cleanProps` turns them into `{}` or drops them.
  - Non-string values: rejected by `typeof === 'string'`.
  - Keys with whitespace: `" c"` is trimmed to `"c"` and then enum-checked.
  - Event names with whitespace: `" landing_view "` is trimmed before both the allowlist and `ENUM_PROPS[name]`, so the filter still applies.
  - Uppercase values: `SAGE` is not in the set.
  - `c` with any `ref` other than `card`: deleted.

  Other event names can still carry a free `c`, but only through the generic, pre-existing `cleanProps` bounds. That is not new. `ENUM_PROPS[name]` can't be reached with `__proto__` because `name` must already be in `EVENT_NAMES`.
- **Share path (navigator.share, blob URL, clipboard, localStorage), ANVIL secondary #2:** no P0-P2.
  - The blob is a same-origin PNG of the canvas and is revoked after 4s.
  - `File` / `navigator.share` sends only the PNG. There is no `url` or `text` field, so nothing else rides along.
  - The clipboard gets only `https://alt-ego.org/?c=<ORIGIN_KEYS member>`, built from a validated key.
  - The theme read from localStorage is a cosmetic lookup (P3-1).
  - The card's text strings all come from `ARCHETYPES` / `SHADOWS` constants and are re-validated in `originCardData`. No name, email, birth fields, or free text reach `fillText`. The builder's hook result holds.
- **CSP:** compatible. Michroma loads from `fonts.googleapis.com` (style-src) and `fonts.gstatic.com` (font-src), and both the app's meta CSP and the server's `cspFor()` allow both. The landing page added no font. The preview uses canvas→canvas `drawImage`, so no `blob:` is needed in `img-src`. Native-stroked Path2D avoids canvas taint, so `toBlob` can't throw on a SecurityError.
- **Rest of the 512-line app diff, ANVIL secondary #3:** the remainder is CSS, static markup (theme buttons with fixed `data-origin-theme`), and one `originPrepare()` call in `computeAndReveal`. No new network calls, no new storage of user data, no new event props beyond the enum'd ones, no auth surface. No new P0/P1 outside P1-1.
- **`server/check-html-js.mjs`:** a dev script; `argv[2]` is the operator's own path. Not a deployed surface.

## Not checked

- **Live behaviour:** I did not run the server, the Render deploy, or a device build. I did not export a real card and run the brute-force inversion. The P1 is argued from the geometry math and code paths, not from a demonstrated recovery. An afternoon with astronomy-engine would turn it into a demo if anyone doubts it.
- **Static serving:** whether Render's static serving sends `/` through `sendRoot` (CSP_LANDING) or as a bare static file.
- **Privacy policy:** whether `privacy.html` needs a line about the share card and the `share_card_*` events. These store archetype by anon_id, which extends the open 2026-10-03 P2 "events store archetype keyed by anon_id that survives deletion". No new finding filed.
- **Neon:** I did not inspect the `public.events` table or roles.

## For Vision (knowledge-gap topics)

- How derived graphics and visualisations leak the data they were drawn from (chart geometry, sparklines, generative art seeded from private inputs), and how to test for it with input-swap / pixel-identity tests instead of text hooks.  [ultron alt-ego 2026-10-08 P1]

## Next pass

1. After P1-1 lands: run the pixel-identity test, then re-gate the card (two chartObjects, same archetype, identical PNG).
2. Before beta growth: build the k readout with the intake-gated denominator (P3-2), and fix the native share path (P3-3), because the Capacitor build is where most of the shares will happen.

## Ledger lines (for ANVIL / parent to append to areas/learning/security-ledger.md)

Open risks:
- 2026-10-08 | alt-ego (feat/origin-card @5ce805d) | Origin Card sigil draws reveal-plate placement marks = exact whole-sign sidereal longitudes (asc, Sun, Moon, planets, nodes); birth date + ~hour recoverable from the public PNG by brute force; marks read from localStorage chartObject (can be a prior user's) | open | P1; alt-ego-app.html:11366-11393,:11497-11503. Fix XS: skip #reveal-plate-marks in originSigilGeometry, archetype-seeded ornament only, pixel-identity test across two chartObjects. Brief: os/forge/audits/2026-10-08-origin-card-p3.md

Ruled-out false positives:
- 2026-10-08 | alt-ego (index.html ?c=) | reflected/DOM XSS + prototype pollution via ?c= referral param | false-positive | len<=16, lowercase, own-key allowlist against CARD_NAMES, textContent only; server enumProps hasOwnProperty + Set membership; arrays/nested/padded keys/non-strings all dropped.
