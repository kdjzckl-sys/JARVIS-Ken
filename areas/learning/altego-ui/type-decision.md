# Alt. Ego — type system decision

> Decided 2026-08-22 from measurement (P0-B). Supersedes the accidental split
> between `index.html` and `alt-ego-app.html`.
> **APPLIED 2026-08-24** to both files and verified in a real browser at 1036px
> and 414px. Migration log at the bottom of this file.
> Report: https://claude.ai/code/artifact/2d635fbb-213a-49a3-bad4-65b68482e2f9

## The decision

**Fraunces for display. Inter Tight for body and data. One system across site
and app. Never below weight 400 for running text on void.**

Cormorant Garamond is **out**. Space Grotesk **retires** — Inter Tight covers
that role and beats it on x-height.

## The measurement

Each candidate rendered at 17px in pearl `#f3f0e9` on void `#06070b`,
supersampled 3×, scored on the 10th-percentile horizontal stroke run — the
hairlines, which are what disappear first on a dark ground.

| Candidate | Min stem | x-height | Contrast | Verdict |
|---|---|---|---|---|
| Cormorant Garamond 300 | 0.67px | 6.67px | 2.5 | **FAILS** |
| Cormorant Garamond 400 | 0.67px | 6.67px | 3.0 | **FAILS** |
| Fraunces 300 | 1.00px | 8.00px | 2.0 | risk |
| Newsreader 300 | 1.00px | 7.67px | 2.3 | risk |
| Spectral 300 | 1.00px | 7.67px | 2.3 | risk |
| Fraunces 400 | 1.33px | 8.00px | 2.2 | ok |
| Newsreader 400 | 1.33px | 7.67px | 2.5 | ok |
| Spectral 400 | 1.33px | 7.67px | 2.5 | ok |
| Inter Tight 400 | 1.33px | **9.33px** | 2.2 | ok |
| Space Grotesk 400 | 1.33px | 8.33px | 2.5 | ok |

Reproduce with `type-probe.py` in this folder (downloads the TTFs from Google
Fonts, then measures).

## Why Cormorant loses

It is simultaneously the **thinnest** (0.67px hairlines at both 300 and 400) and
the **smallest** (6.67px x-height vs Inter Tight's 9.33px at the same nominal
size — it sets 29% smaller than its font-size implies). To compensate you would
scale it up until its display-serif proportions take over body copy.

Thinnest + smallest is the worst possible pairing on a dark ground. It is what
`alt-ego-app.html` ships today.

**Honest scope of the failure:** at 2×/3× device pixel ratio a 0.67px hairline
still lands on real device pixels, so Cormorant degrades *gracefully on modern
phones and badly on desktop*. The x-height deficit costs it on every device.
Since the priority surface is the web app — desktop plus Capacitor — this
matters.

## Why Fraunces over Newsreader / Spectral

On the raw numbers the three are equivalent at 400. Fraunces wins on two
non-numeric grounds:

- **Variable optical-size axis (`opsz` 9–144)** — display and body sizes can be
  tuned independently from one file. That matters a lot under lock 2, where
  three worlds need three type treatments without three font families.
- **It is already on the marketing site**, so choosing it makes the migration
  one-directional: the site keeps its face, the app changes.

## Migration

1. Add Fraunces + Inter Tight to `alt-ego-app.html`, drop Cormorant Garamond.
2. Replace `--serif` with Fraunces; keep `--sans` as Inter Tight.
3. Audit every body-text rule for weight < 400 on a dark surface and raise it.
4. Drop Space Grotesk from `index.html`; map its uses to Inter Tight.
5. Consolidate both files onto the single `:root` token set already in
   `index.html` (void / obsidian / graphite / astral / pearl / fog + 3 accents).

Step 5 is the one that stops this drifting apart again.


---

## Applied — 2026-08-24

All five migration steps are in the source files. Verified in Chromium at
1036px and 414px against a byte-for-byte pre-migration baseline served side by
side, not against memory.

### What shipped

| | `alt-ego-app.html` | `index.html` |
|---|---|---|
| display | Cormorant Garamond → **Fraunces** | Fraunces (unchanged) |
| body | Inter Tight (unchanged) | Space Grotesk → **Inter Tight** |
| sub-400 running text | 7 rules → 400 | 9 rules → 400 |
| token names | `--display` added, `--serif` kept as alias | `--serif` alias added |

Both files now load **one byte-identical Google Fonts URL**, in **variable
range form** (`wght@300..700`) rather than discrete instances. Confirmed from
the served CSS: `font-weight: 300 700` — a range, which means the real variable
file, which is what makes the `opsz` axis (the reason Fraunces won) actually
available. The discrete-list form both files used before would have served
static cuts, with no `opsz` at all.

The site's URL was rewritten too, not just the app's — a first pass swapped only
the family name and left the site on the discrete list, which would have left
the two files loading different URLs for the same faces. That is the exact drift
this step exists to prevent. Side effect: the site now has Fraunces 700, which
its old discrete list never requested.

Two defects closed as side effects: the app referenced `font-weight:700` on
`.rep-ev-kind` while never loading a 700 cut (synthesised bold), and the app
loaded a Cormorant italic 300 nothing used.

### The swap is not metric-neutral — measured, not assumed

`swap-delta.py` (new, in this folder) measures the two numbers that decide
whether a family substitution is safe: apparent size (x-height) and line length
(advance width).

| swap | x-height | advance | verdict |
|---|---|---|---|
| Cormorant 400 → Fraunces 400 | ×1.143 | **×1.216** | +22% wider — re-check layout |
| Cormorant 300 → Fraunces 400 (`.reveal-essence`) | ×1.143 | ×1.182 | +18% wider |
| Space Grotesk 400 → Inter Tight 400 | ×1.152 | **×0.880** | bigger *and* 12% narrower — free win |
| Inter Tight 300 → 400 | ×1.027 | ×0.971 | free |

The site's sans swap is strictly better on both axes. The app's serif swap
costs ~20% line length, which is the thing that actually breaks layouts.

### What that cost, in the real browser

Across all 10 app screens, 87 leaf text nodes captured on both builds, 87/87
matched by DOM path:

- **0 elements clip or overflow** at 1036px or 414px.
- **3 elements change**, all as re-wrapping rather than breakage:
  - `h1` "What your chart actually says." 28px — 1 line → 2
  - `.reveal-essence` 18px — 2 lines → 3 (54px → 81px tall)
  - an 11px caption span — 35px → 51px tall

A zero result was not taken at face value. The detector was proved by canary:
forcing every Fraunces surface +40% made it fire on `.world-portal-name`
("Brotherhood", 15px of horizontal headroom) — so the detector works, and the
real migration genuinely has nothing to report. (Same discipline as ui-0022; logged as ui-0030.)

The site's 6 horizontal-overflow hits are **pre-existing decorative bleed**
(`.hero-bg`, `.manifesto::before`, `.final-cta-orbit`), present identically on
the baseline; `.hero` improved 78px → 63px. Page-level `docOverflow` is false
on both.

### The one open judgement

`.reveal-essence` going 2 lines → 3 is on the **reveal screen — the app's payoff
moment**, and this lane already treats reveal pacing as load-bearing (P1:
"Reveal-sequence teardown ... the pacing of anticipation"). It is not a bug —
nothing clips — but it is a pacing change made as a side effect of a type
decision, which is the wrong reason to change it.

If it should read as before, the one-line fix is to scale that rule only:
`font-size: clamp(16px, 2.2vw, 21px)` (≈ ×0.875, the measured ratio that holds
apparent x-height). Left alone pending Kenneth's eye on the reveal.

### Evidence

`evidence/2026-08-24-type-dashboard-{BEFORE-cormorant,AFTER-fraunces}-414.*` —
same dashboard, same viewport. The before is thin and wispy with no separation
between display and body; the after has a real hierarchy. That is lock 1
("cinematic world") arriving as a side effect of a legibility decision.
