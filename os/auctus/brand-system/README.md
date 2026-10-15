# Auctus brand system: proposal (2026-10-15)

Built on the ReputeForge "four of everything" frame (from @reputeforge, "This is everything a brand needs"). It covers four logos, four colors, four fonts, four ad formats and four brand-photo slots.

This is a proposal only. Nothing in `Auctus Website New/`, `auctus-portal/` or the reel templates was changed.

Open **`SHEET.html`** to see everything on one page. It is self-contained (fonts and logos embedded) and works offline.

## Recommendation: Direction D, "Ledger" (wordmark-led)

The name is the logo: Fraunces "Auctus" over a ledger rule that steps up once at the end.

The sub-mark is the A over the same step, in a tile. *Auctus* is Latin for "increased", the perfect passive participle of *augeō* ([Wiktionary](https://en.wiktionary.org/wiki/auctus)), so the step carries the name rather than decorating it.

Why it wins:

1. **A firm nobody has heard of should make its name the logo.** An abstract mark only means something after people have seen it many times. Auctus has no posted reels and no ad budget, so it can't pay for that recognition yet.
2. **It reads as an established firm, not an app.** Around 61% of the pipeline is real-estate brokerage. The serif-on-paper register is what those owners already trust: their title company, their attorney, their CPA.
3. **Zero migration.** Fraunces, Instrument Sans, JetBrains Mono, Ink, Paper and Signal Green are already live on the site.
4. **Furthest from Alt. Ego.** Alt. Ego is geometric (Michroma), cinematic and violet/cyan/gold. This direction is editorial, paper-toned and green.

**Runner-up: C, "Handoff".** It is the best symbol of the four and the strongest at 16px. It also ties to the "seam / handoff" framing the content already uses. Pick it if you want a symbol-first brand that leads on IG.

The one hybrid worth considering is the D wordmark with the C sub-mark as the avatar.

## The four directions (each has Primary / Secondary / Simplified / Sub-mark)

| | Direction | Idea | For | Against |
|---|---|---|---|---|
| A | Hex Stack (current, refined) | The live mark rebuilt on a true 30° roof with straight plates. The traced wordmark is replaced with real Fraunces outlines. | No recognition reset. | Hexagons read as crypto or a tech stack, and the plates fill in below 32px. |
| B | Routed A | The legs are two systems and the green crossbar with its node is the connection Auctus builds. | Ownable monogram that reads at 16px. | Arch plus caps sans leans "AI startup", the exact look to avoid. |
| C | Handoff | One operation cut into two halves that meet exactly. 180° symmetric, no gears. | Strongest at small sizes, and a strong avatar. | Abstract, so it costs spend before it means anything. |
| D | Ledger **(rec)** | Wordmark plus a stepped ledger rule, with an A tile as the sub-mark. | Trust register, zero migration. | Least distinctive symbol, and the step must stay small. |

What each slot means in practice:

- **Primary** is the full lockup with the descriptor.
- **Secondary** is the stacked lockup.
- **Simplified** drops the descriptor, for nav bars and busy placements. D's Simplified is the wordmark and rule only.
- **Sub-mark** stands alone as the favicon and avatar.

For D, the wordmark uses a sturdier Fraunces cut (opsz 72) and the tile uses opsz 30 / 700, so the hairlines survive at 16–32px. The opsz-144 cut was tested and lost its hairlines at those sizes.

## Color ×4: exact shades

| Role | Name | Hex | Why |
|---|---|---|---|
| Primary | Ledger Green | `#0D6F3F` | The anchor on light surfaces, print and proposals. It is the site's `#0F7A45` darkened one step, because the old shade measured 4.37:1 on Paper, just under AA. The new one is 5.06:1 on Paper and 6.25:1 on white. |
| Accent | Signal Green | `#16B36A` | Already live. Appears **only on Ink** (7.12:1): CTAs, the ledger rule, highlights. It is never used on Paper (2.21:1) or white (2.73:1). |
| Neutral | Paper | `#ECE7DA` | Warm ledger-paper tone. Reads like a document, not a screen. Live as `--cream`. |
| Dark | Ink | `#0D0D0B` | Warm near-black. Paper on Ink is 15.76:1. Live as `--ink`. |

The full contrast table is in `palette.json` and SHEET §04. To recompute, run `node build/contrast.mjs`.

**Retire** portal brass `#C9A86A` and reel gold `#C8A45C`. Gold on near-black is Alt. Ego's territory.

## Font ×4: all SIL Open Font License 1.1, free for commercial and logo use

- **Display: Fraunces** (opsz 144, SOFT 0, WONK 0, weights 500–600). Editorial serif set sharp, so it reads as a firm, not an app. Used for headlines and the wordmark.
- **Body: Instrument Sans** (400/600). Neutral and readable in long proposals. It also replaces Inter in the reels.
- **UI / data: JetBrains Mono** (500). Labels, prices, timestamps and on-screen figures: the "systems" voice.
- **Fallback:** Georgia for serif / `system-ui, -apple-system, "Segoe UI", Roboto, Arial` for sans / `ui-monospace, Consolas` for mono.

Sources are the OFL directories in [google/fonts](https://github.com/google/fonts/tree/main/ofl): `fraunces`, `instrumentsans`, `jetbrainsmono`.

## Ad format ×4 and brand photo ×4

SHEET §06 has the 1:1 (1080²), 9:16 (1080×1920), 16:9 (1920×1080) and 3:4 (1080×1440) mocks for Direction D.

The copy is placeholder and contains no statistics. The 16:9 headline is the live site's own OG copy.

The four brand-photo slots are written as shot briefs, not stock images:

- **Hero:** the owner's desk at 7am.
- **Tagline:** a type card.
- **Product:** a real workflow screen on Ink.
- **Texture:** green ledger ruling on Ink.

## Logo animation: reel end card (Direction D)

The file is `animation/endcard-ledger-9x16.svg`; open it in a browser and it plays. The final-frame PNG sits next to it.

It runs 30fps, 1080×1920, for 3.5s total:

| Frames | Time | Motion | Easing |
|---|---|---|---|
| 0–6 | 0–0.20s | Ink holds. | — |
| 6–32 | 0.20–1.05s | The Signal Green rule draws left to right, then climbs the step. | `cubic-bezier(.65,0,.35,1)` |
| 18–41 | 0.60–1.35s | "Auctus" rises half a cap height from behind the rule (clipped at the rule line) as it fades from 0 to 1. | `cubic-bezier(.2,.7,.2,1)` |
| 36–53 | 1.20–1.75s | SYSTEMS & OPS fades in. | ease-out |
| 57–71 | 1.90–2.35s | The URL fades in, set in JetBrains Mono. | ease-out |
| 72–105 | 2.40–3.50s | Hold. | — |

There is no bounce, glow or particles. If you want sound, use one dry tick as the step lands (frame 32).

To build it in Remotion, use the layer geometry in `logos/ledger/endcard-parts.json` and `interpolate()` with `Easing.bezier` using the values above.

With reduced motion, show the static final frame.

## What Kenneth decides

1. **Direction:** D (recommended), or C, or the D wordmark with the C sub-mark.
2. **Retire brass and gold**, so the site, portal and reels run on one green family.
3. **Approve the Ledger Green shift** from `#0F7A45` to `#0D6F3F`. It's a one-token change.
4. **Replace the live traced wordmark and the three-bar favicon/OG mark.** This is a site change, so it gets done only on your go.
5. **Swap Inter for Instrument Sans** in the reel templates.

## Files

```
SHEET.html                      contact sheet (self-contained)
palette.json                    4 shades + contrast table
logos/<dir>/svg/auctus-<dir>-<primary|secondary|simplified|submark>-on-<dark|light>.svg   font-free outlines
logos/<dir>/png/...             PNG renders (lockups 1600w, sub-marks 1024w, avatar 1080x1080 on Ink)
logos/manifest.json             index of every file
animation/endcard-ledger-9x16.svg (+ final-frame PNG)
build/                          gen.mjs (logos), sheet.mjs (sheet), contrast.mjs, preview.mjs
```

`<dir>` is one of `hexstack` (A), `routed` (B), `handoff` (C) or `ledger` (D). Use `on-dark` files on Ink or dark photos, and `on-light` files on Paper or white.

To rebuild, run `node build/gen.mjs && node build/sheet.mjs`. The tools live outside the repo in `%LOCALAPPDATA%\auctus-brand-tools`: pinned `@resvg/resvg-js@2.6.2`, `fonttools 4.53.1`, and static font instances made from the Google Fonts variable files. No browser is needed.
