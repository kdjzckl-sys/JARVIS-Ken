# Alt. Ego brand kit: how the logos and mockups get made

One command rebuilds everything:

```
node os/altego/brand-lab/kit/build.mjs
```

About 75 seconds. Output lands in `os/altego/brand-lab/kit/out/` and is copied to `Downloads/altego-brand/`.

## The chain

1. **The mark is code, not a picture.** The leap figure is one hand-drawn bezier path in `Alt.-Ego-/assets/brand/source/d-c-lean.txt`. `node build.js` in that folder turns it into the SVGs (`logo-mark.svg`, `logo.svg`, `logo-tagline.svg`, `logo-compact.svg`), with the wordmark set in Inter Tight and converted to outlines. Those SVGs are the source of truth. Every file below is drawn from them, so nothing drifts.
2. **The kit reads those SVGs inline and recolours them.** The SVGs use `currentColor`, so one file gives you paper, ink, violet or gold. The tagline (third path in the stacked lockup) is coloured separately: gold `#E8B84B` on dark, `#B8862A` on paper.
3. **Each asset is an HTML page rendered to PNG** by headless Chromium (Playwright, borrowed from the app's `server/node_modules`). Mockup sheets render at 2x. Transparent assets use an omitted background.
4. **Mockups are drawn, not photographed.** Garments are flat SVG shapes with the logo dropped into a print box, and phones are CSS frames. That's why they rebuild in seconds and never need a stock photo licence. For photo-real merch, take the transparent PNGs into a free mockup template (Canva, or Placeit for paid).

Same pattern as Unity Trendsetters (`render-04.sh`: SVG → HTML → headless Chrome → PNG/PDF), with Playwright in place of the raw `chrome --screenshot` flag.

## What comes out

| Folder | Files | Use |
|---|---|---|
| `logos/` | stacked lockup on ink / paper / glow / transparent (paper + ink), horizontal lockup (paper + ink transparent, on ink), mark in paper / ink / violet / gold, avatars (ink, glow, paper, violet), app icon | Anything that needs the logo |
| `social/` | LinkedIn banner 1584×396, X header 1500×500, IG story 1080×1920, IG post 1080×1350, link preview 1200×630 | Upload as-is |
| `mockups/` | 00 the mark (board), 01 apparel, 02 Instagram, 03 in the hand (phone), 04 in the wild (LinkedIn, link preview, business card) | Showing people the brand |
| `altego-brand-kit.pdf` | All five sheets | Sending the whole thing |

## Changing things

- **New mark** (e.g. the trace from a photo of Kenneth, per BRAND.md): replace the path in `source/d-c-lean.txt`, run `node build.js` there, then rerun this kit. Every logo, avatar and mockup updates.
- **New colour or copy:** tokens sit in `C` at the top of `build.mjs`; copy lives inline in each sheet.
- **New mockup:** add an entry to `SHEETS` (or `SOCIAL` for a sized asset) in `build.mjs`.

## Rules the kit follows (from BRAND.md)

Gold appears once per composition, on the tagline. Clear space is one head diameter. The stacked lockup is never under 160px wide. The figure stays a flat fill, and the glow goes behind it, never inside it. No counts or follower numbers are invented on the Instagram mock.
