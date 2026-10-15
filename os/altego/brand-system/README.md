# Alt. Ego brand system: proposal (2026-10-15)

This is built to ReputeForge's "This is everything a brand needs" frame: four logos, four colours, four fonts, four ad formats and four brand photos. **It's a proposal.** Nothing in `Alt.-Ego-/assets/brand/` was edited. The v1 paths are read from there and re-composed here.

Open **`SHEET.html`** first. It's one self-contained file (fonts embedded, no network) showing every mark on dark and light at 256/64/32/16px, the alternatives, the palette with contrast, the type specimens, 9:16 / 1:1 / 3:4 / 16:9 mock tiles and a live end-card animation.

## Recommendation

**Keep the leap figure as Primary, Secondary and Simplified, and take Direction A (the Æ ligature) as the Sub-mark.**

The figure carries the feeling and Æ carries the name. That's the same split as Disney's castle and its "D". Æ is built on Michroma's own stem and bar numbers, so it reads as part of the wordmark rather than a bolt-on, and it's the furthest of the three from Auctus's angular green "A". Two usage rules come with it:

- Below 24px (favicon, tab), use the Simplified figure, because Æ's 7.8u bars thin to hairlines.
- Keep the prism (C) as the in-app glyph for the three worlds, not as a brand mark.

Use B's idea in motion only: the end card is the period leaping up to become the figure's head.

## Logo ×4 (base set, built from the v1 mark)

| Slot | File | Source | Why |
|---|---|---|---|
| Primary | `svg/base-1-primary.svg` | = v1 `logo-tagline.svg` | Full lockup: figure, ALT. EGO, Chasing Greatness. For end cards, splash and posters. Drop the tagline under 160px wide. |
| Secondary | `svg/base-2-secondary.svg` | = v1 `logo.svg` | Horizontal lockup for nav, headers and the X banner. 96px wide minimum. |
| Simplified | `svg/base-3-simplified.svg` | **new** | The figure cut from about 190 nodes to 20: thicker hands, one swept leg form, a bigger head that still floats free. It holds at 16px and over busy photos, where v1 breaks into specks. |
| Sub-mark | `svg/base-4-submark-reach.svg` | **new** | "The Reach": head, rising arms, and the torso ending in the leg sweep, which keeps it asymmetric and off the crucifix read. It's the only sub-mark built purely from v1, and I rank it last because it reads as a generic wellness "joy" pictogram. |

## Three other directions for the Sub-mark / Primary

| | Sub-mark | Primary | Idea | Risk |
|---|---|---|---|---|
| **A: Æ ligature** (recommended) | `svg/alt-a-ae-submark.svg` | `svg/alt-a-ae-primary.svg` | The name as one letter. The A's right leg becomes the E's stem. Stem 9.38u, bars 7.81u, cap 75u: Michroma's own measurements. | Æ is a common glyph, so it's ownable only in this exact cut. Thin below 24px. |
| **B: the period** | `svg/alt-b-period-submark.svg` | `svg/alt-b-period-primary.svg` | The "." in "Alt." is the alternate self: Michroma's square period leaves the baseline and lands gold at cap height. The Primary is wordmark-led, and the gold moves from the tagline to the period, so it still appears once. | It's the closest of the three to Auctus's angular A monogram. The gold period is a speck at feed size. A letter plus a dot is generic. |
| **C: the prism** | `svg/alt-c-prism-submark.svg` | `svg/alt-c-prism-primary.svg` | One identity, three worlds. Astra is the left facet, Brotherhood the right, and Higher-Self the base. The apex leans right so it moves rather than sits. It echoes the PRISM codename. | There's no person in it. Triangle and pyramid marks are a crowded category. It has the strongest silhouette at 16px. |

**SVG conventions:** every file has a `viewBox`. The foreground is `fill="currentColor"`, and the accent is `class="ae-accent"` (default gold `#E8B84B`). Inlined in HTML, `color` sets the mark and `.ae-accent{fill:…}` sets the accent. Through `<img>`, currentColor renders black, so use the PNGs, as with v1.

**PNGs (`png/`):** each SVG has three renders:
- `-paper.png`: paper on transparent, for dark backgrounds.
- `-ink.png`: ink on transparent, for light backgrounds, with gold dropped to `#7E5E17`.
- `-on-ink.png`: a preview on ink.

Lockups render 1024 wide and marks 512. The five marks also get an `-appicon-1024.png` (mark at 56% on ink, with a violet glow behind it and never inside it, per BRAND.md).

## Colour ×4 (ratified tokens only, no new hue family)

| Slot | Token | Hex | Why this shade |
|---|---|---|---|
| Primary | Violet | `#9D7FFF` | Light and luminous rather than royal. On ink it glows, so it reads as aspiration (the self you could become) rather than authority. `#6B4FE8` (Violet deep) is its shade on paper and for pressed states. |
| Accent | Gold | `#E8B84B` | A muted metallic gold, not a yellow: yellow reads cheap or as a warning, and this reads earned. Use it once per composition. On paper it's `#7E5E17`. |
| Neutral | Paper | `#F2EFFA` | Cool lavender white. Auctus is warm cream `#ECE7DA`, so the cool cast is half of what keeps the brands apart. It's the default mark colour. |
| Dark | Ink | `#0B0A12` | Violet-tinted black, so the glow bleeds in instead of looking pasted on. Auctus ink is warm `#0D0D0B`. |

Cyan `#6FE2FF` stays as a UI-only signal colour outside the four and is never used for the mark, per BRAND.md.

**Contrast (WCAG 2.x, computed in `src/build.mjs` and written to `src/contrast.json`):**

| Pair | Ratio | Result |
|---|---|---|
| paper on ink | 17.35:1 | AAA |
| violet on ink | 6.48:1 | AA (AAA large) |
| gold on ink | 10.68:1 | AAA |
| cyan on ink | 13.13:1 | AAA |
| violet deep on ink | 3.67:1 | large text and graphics only |
| violet deep on paper | 4.73:1 | AA |
| violet on paper | 2.68:1 | fails, decoration only |
| gold on paper | 1.62:1 | fails, which is why gold drops to `#7E5E17` |
| gold deep `#7E5E17` on paper | 5.29:1 | AA |

`#7E5E17` is the one new value. It replaces the kit's `#B8862A` tagline-on-paper shade, which I didn't measure here; check it before relying on it.

## Font ×4

| Role | Face | Why |
|---|---|---|
| Display | **Michroma** (OFL) | Wide and machined: driven without being a gym poster. It has one weight, so it's for the wordmark, headlines and reel cards, in caps at +0.16em. |
| Body | **Inter Tight** 400/500 (OFL) | Tight enough to sit beside Michroma, and quiet. Captions, landing copy, and the tagline at +0.42em. |
| UI (proposed) | **Inter** (OFL) | The same skeleton as Inter Tight with normal spacing, which reads better at 11–14px. Use tabular figures (`tnum`) so XP, levels and streaks don't jitter. The app uses Inter Tight for UI today, so this is a change for Kenneth to approve. |
| Fallback | `-apple-system, "Segoe UI", Roboto, Arial, sans-serif` | For email, Canva and borrowed laptops. The wordmark is never retyped in a fallback face; place it as an image. |

Flag: the app's `--display` token is still **Fraunces**, which is also Auctus's display serif. That's the biggest cross-brand leak I found. I'd move in-app display to Michroma or Inter Tight 500.

## Logo animation: "the dot that leapt" (reel end card)

The card is 1080×1920, 3.4s at 30fps (102 frames). It's live in `SHEET.html` (with a replay button), and `png/end-card-storyboard.png` holds six static frames for Pagani or CapCut.

| Time | Frames | Keyframe |
|---|---|---|
| 0.00–0.30s | f0–9 | A gold square appears at the wordmark period's position. Opacity 0→1, ease-out. |
| 0.30–0.85s | f9–26 | The leap. The dot squashes to 120×80% on take-off, arcs about 60u above the straight path, and rounds from square to circle (rx 0→r) as it turns from gold to paper. It lands as the figure's head. Easing `cubic-bezier(.3,0,.2,1)`. |
| 0.70–1.25s | f21–38 | The body radiates out from the head (a circular mask from 0% to 150%), so the arms land before the legs sweep. |
| 1.10–1.65s | f33–50 | ALT. EGO wipes in from left to right. The period fades back in at 1.55–1.75s: the dot comes home. |
| 1.60–2.20s | f48–66 | Chasing Greatness rises 4u and fades in, gold. Gold appears once in the final frame. |
| 2.30–2.70s | f69–81 | LINK IN BIO in Michroma, 80% paper (end cards say Link in bio, never the URL). Hold to 3.40s. |

For a 15s brand reel, scale all times by 0.6 to get a 2.0s card. No audio cue is specified. It ties the period (B), the figure (v1) and the gold into one motion, so it works whichever sub-mark you pick.

## Ad format ×4 / Brand photo ×4

Mock tiles for 9:16, 1:1, 3:4 and 16:9 are in `SHEET.html`. Their copy is the product's own three-worlds line ("Know yourself. Build yourself. Prove yourself."), plus one hook marked as placeholder copy.

No brand photos exist yet, and none are faked. The sheet carries four shot briefs (Hero, Tagline, Product, Texture), each tagged with its production path:
- Hero is the founder leap session already specified in BRAND.md, the same shoot as the mark trace. `raw: founder`
- Texture plates can be generated with Cloudflare FLUX. `gen: flux`

## Rebuild

```
node os/altego/brand-system/src/build.mjs     # SVGs + 35 PNGs + contrast.json  (sharp only)
node os/altego/brand-system/src/sheet.mjs <inter-latin.woff2>   # SHEET.html + storyboard
```

`marks.mjs` holds the hand-authored geometry. Sharp is borrowed read-only from `Alt.-Ego-/node_modules`, and no browser is used. Inter isn't on this box: the woff2 came from fonts.gstatic.com (Inter v20, latin subset, OFL) and is embedded in the sheet.

## Not verified

- `SHEET.html` was **not opened in a browser** (free RAM was about 0.7 GB, so no Chrome). The tags balance and there are no external references. Every PNG and the storyboard were rendered and checked by eye. The CSS animation uses SVG `rx` and individual `translate`/`scale` properties: fine in current Chrome, Firefox and Safari, untested here.
- None of these marks has had a trademark search. Æ and triangle marks especially need one before they go on merch.

## Kenneth decides

1. **Which sub-mark:** A (recommended), B, C, or the base Reach.
2. **UI font:** Inter for UI, or stay all Inter Tight.
3. **Fraunces leak:** move the in-app display face off Fraunces (shared with Auctus).
4. **Promotion:** once picked, the chosen SVGs get copied into `Alt.-Ego-/assets/brand/` and `BRAND.md` is updated. That's a separate, explicit step, not done here.
