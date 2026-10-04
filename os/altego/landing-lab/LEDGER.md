# Landing lab — the learning layer for altego-backend.onrender.com `/`

Two instruments, both Class C (no model, no spend):

| Instrument | What it answers | Run |
|---|---|---|
| `probe.mjs` | Does the page *say* the brand correctly? Contrast, type size, tap targets, overflow, brand-line count, stale claims, product shown, motion, weight. Blocks its own beacons, so it never pollutes the beta funnel. | `node os/altego/landing-lab/probe.mjs --label <name> [--base URL]` → `runs/<date>-<label>.json` + screenshots |
| `readout.mjs` | Does the page *work* on real people? landing_view → landing_cta_click → app/gate/intake, distinct people. | `ALTEGO_ADMIN_TOKEN=… node os/altego/landing-lab/readout.mjs --days 7` |
| `shots.mjs` / `app-shots.mjs` | Phone slices of the whole page / hero + sign-in gate + entry, for the eye check the numbers can't do. | `node os/altego/landing-lab/shots.mjs <base> <tag>` |

Rule from the first run: **the full-page screenshot lies past ~16k px** (Chromium texture cap; the phone page is 21k device px). Use `shots.mjs` slices, never one fullPage PNG.

## Brand expectation (what the page is measured against)

- Line: **Alt. Ego: Chasing Greatness**. Mark: the mid-leap silhouette (`assets/brand`, BRAND.md).
- Kenneth's defaults: premium, cinematic, **dark**, faceless, concise. World accents violet / cyan / gold are ratified (08-30).
- Apple-design lens applied with ONE deliberate override: Apple defaults light-first; this brand is dark by Kenneth's call, so the light-first rule is not a finding.

## Run 1 — 2026-10-04, baseline (live) vs after (local, uncommitted edits)

| Metric (phone 390 / desktop 1440) | Baseline | After |
|---|---|---|
| WCAG AA contrast failures | 13 / 13 | **0 / 0** |
| Tap targets under 44px | 6 / 9 | 4 / 7 (remaining: nav lockup 20px tall inside a 40px link, Begin 43px, desktop-only nav text links) |
| "Chasing Greatness" on page | 1 | 2 (hero + footer; final CTA note) |
| Old tagline "A Universe of Becoming" | 1 | **0** |
| False sign-in claim ("Sign in with your email — no password") | 2 | **0** (beta is Google-only) |
| Pre-beta / waitlist copy on a live beta | 3 | 0 (the one regex hit left is "The first wave is open") |
| Wordmarks in use | 3 (Fraunces italic text, Inter caps lockup, gold eyebrow repeating ALT. EGO) | **1** (the logo, everywhere) |
| Real product shown | 0 | 0 — **open, see L-06** |
| Words / em dashes | 741 / 33 | 722 / ~31 |
| Horizontal overflow | none | none |
| Transfer (excl. Google Fonts) | 19 KB, 5 requests | ~+16 KB inline logo |

## Findings

- **L-01 FIXED.** Hero showed `ALT. EGO` lockup then `ALT. EGO: CHASING GREATNESS` directly under it — the name twice in 60px, and the eyebrow wrapped to two lines on phone. Now one stacked logo + "Chasing Greatness" as live text.
- **L-02 FIXED.** Three different wordmarks on one page. Nav + footer were Fraunces italic *Alt. Ego*; the logo is Inter Tight caps. Now the logo lockup in nav, hero and footer; app sign-in gate, entry screen, app nav, mentor avatar and scoring-error screen too.
- **L-03 FIXED (launch-blocking).** Hero note promised email sign-in with no password; the beta is Google-only. Final CTA was a pre-beta *waitlist* (Loops) with the button text clipped to "REQUE" at 390px. Now: "The first wave is open" + a Begin button into `/app`.
- **L-04 FIXED.** `--fog-dim` #5d5f6b was 3.18:1 on void on every small label (/ 01–05, World I–III, CTA note). Now #7b7d89, 4.93:1. One token, 13 failures.
- **L-05 FIXED.** Footer links were 12px-tall tap targets.
- **L-06 OPEN — biggest gap vs the Apple bar.** The page never shows the product. Three abstract SVG emblems stand in for the worlds. Apple's first rule for a marketing page is the real product in a device frame. Best candidate: the reveal screen (archetype portrait + chart plate) in a phone frame, under the hero. Needs a real completed profile to screenshot — do it after Kenneth is user #1.
- **L-07 OPEN.** Length: 12.5 phone screens, 722 words before the final CTA. The decision happens in screen 1; screens 2–12 are for the unconvinced. Do not cut on taste — cut on L-09 data (if CTA clicks cluster on `hero`, the middle is not converting anyone).
- **L-08 FIXED 10-04 (a1da410, Kenneth asked).** Slop gate 98.0 p88 -> 74.3 p56, em dashes 45/1k -> 0. Was: 31 em dashes on one page; the slop layer flags em-dash density as an AI tell. Hero sub is 5 lines on phone. Not touched — copy voice is Kenneth's.
- **L-09 INSTRUMENTED.** Live funnel already exists (`landing_view`, `landing_cta_click` with cta = nav / hero / how / final). The final CTA is now tracked as `final`. `/api/events/funnel` groups by event, not by cta, so per-button split needs a query change later.

## Logo — Apple clarity pass (brand-lab/refine.js, review-2026-10-04.png)

Same mark path, same Inter Tight glyphs. What changed and why:

1. **Compact lockup** (`logo-compact.svg`): caps went from **30% → 44%** of mark height. At the 22–24px a nav uses, old caps rendered ~6.6px and blurred to grey dashes; now ~10px and readable. Caps are centred on the arm line (the figure's optical mass), not the box centre, so the word no longer reads as sitting by the legs.
2. **Small-size mark** (`logo-mark-small.svg`): +2.6-unit same-colour stroke, round joins — Apple's optical-size idea (SF Text vs Display). Legs and hand tips survive at 16–32px; the floating head stays separate.
3. **Tagline as text, not outlines.** Outlined "CHASING GREATNESS" inside the stacked lockup was ~4px at hero width (BRAND.md's own minimum is 160px). It is now live HTML text under the logo.

Not changed, deliberately: the figure's geometry (the v0 → traced-from-Kenneth plan in BRAND.md still stands), tracking (+0.30em), favicon/app-icon PNGs (rebuild with `source/build.js` once the traced mark lands).

## Live funnel

| date | window | landing viewers | CTA clickers | click rate | note |
|---|---|---|---|---|---|
| 2026-10-04 | 7d | 2 | 1 | 50.0% | pre-launch: Kenneth + one PRISM Chrome check. Not data. |
| 2026-10-04 15:08 | 7d | 6 | 2 | 33.3% | still pre-launch (Kenneth + PRISM/ANVIL checks, domain cutover). 2 intake starts, both stopped at birth step. Baseline before the friend link. |
