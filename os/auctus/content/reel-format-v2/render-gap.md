# Render gap: can jarvis-reels render v2 from spec.json alone?

aston for TORQUE, 2026-10-21. This is a read-only review of `jarvis-reels/` (forge owns it); nothing in it was edited. TORQUE routes the change list to ANVIL.

## Answer

**Partly. The renderer can fix the pace from the spec today, but it can't fix the look.**

- **The pace (the "too fast" complaint): yes, from the spec today.** Set `secondsPerCard` to 4.8 and keep cards to 9 words or fewer, the hook to 5 or fewer, and the outro to 3 or fewer. Turn on `hardCut` for every card, set `music` to `"none"`, and leave out `imagePrompt` and `kicker`. The spec at `hvac-tuneup.v2lite.spec.json` does all of this. It comes to 882 frames (29.4 s) by `durationInFramesFor()`, and every scene clears the v2 floor. I did not render it: the box had 0.75 GB of free RAM against the 1 GB render gate.
- **The look (the "too AI" complaint): no, not without code.** Word rise, karaoke, background drift, the gold-on-blue palette, Inter, the 01-05 numbering, the progress bar, the typed "AUCTUS." wordmark, the outro fade, the IG safe-zone constants and the type sizes are all hard-coded. No spec field reaches them.
- **Formats A and B (founder on camera and screen recording)** need a caption-track template the renderer doesn't have. Until ANVIL builds one, edit A and B by hand in Instagram Edits or CapCut. Of everything in this list, A and B are what least need a renderer: they're filmed.

## What a spec can and can't control today

| v2 rule | Spec field today | Status |
|---|---|---|
| Card hold ≥ 0.5 s + words ÷ 2.5 | `secondsPerCard` (zod min 1.5, **max 5**; `schema.ts` line 117), one value for every card | Spec can do it, up to 9 words per card. There's no per-card hold, so short cards get the long hold too. |
| Hook readable | none. `INTRO_SECONDS = 3.0` is fixed (`schema.ts` 158), and `readableSeconds()` is never applied to the hook | Limited: the hook must be ≤ 5 words |
| Outro readable | `outroSeconds()` floors the outro at 250 wpm only (`schema.ts` 248) | Limited: the outro must be ≤ 3 words |
| Reading rate 150 wpm | none. `READ_WPM = 250` (`schema.ts` 186) | Code change |
| Hard cuts, no slide | `hardCut` per card, stat or quote (`schema.ts` 60) | Spec can do it for body scenes. The **outro always fades in** (`Reel.tsx` 81, `SceneWrap` with no hardCut), and the last card fades out into it. |
| No word rise | none. `RisingText` springs every word up 40 px (`shared.tsx` 387, 416) | Code change |
| No karaoke | none. `karaoke` is hard-coded on cards (`templates.tsx` 96) and the stat label (148) | Partial workaround: `scrim: 0` on a card raises the dim floor from 0.42 to 0.84 (`templates.tsx` 103). It doesn't work on the stat label. |
| No background motion | none. The gradient scales 1.04 → 1.12 (`shared.tsx` 49) | Code change. Leaving out `imagePrompt` avoids the Ken Burns still (`shared.tsx` 120). |
| No whoosh or pad | `music: "none"` (`schema.ts` 118) | Spec can do it, but it's all or nothing: no field keeps a bed and drops the risers (`Reel.tsx` 94). |
| Ledger palette (Ink, Paper, Signal Green) | none. `BRANDS.auctus` is gold `#C8A45C` on `#0A0E14` (`schema.ts` 166-173) | Code change |
| Instrument Sans + JetBrains Mono | none. `fonts.ts` loads Fraunces 600, Space Grotesk 700 and Inter 500 only | Code change |
| Logo on the cover and the end card, no corner bug | none. `Chrome` prints the text "AUCTUS." on every frame (`shared.tsx` 232-247). `Outro` prints the wordmark again (`templates.tsx` 225-236). | Code change |
| No progress bar, no kicker | `kicker` can be left out; the progress bar can't (`shared.tsx` 266-285) | Partial |
| No "01-05" index | none (`templates.tsx` 75-86) | Code change |
| Type ≥ 48 px, v2 scale | none. Hook 100, card 80, sub 40, stat label 62, outro 74, kicker 24, wordmark 28 | Code change |
| IG safe zone 270 / 670 / 230 | none. `SAFE_TOP 130`, `SAFE_BOTTOM 400`, `SAFE_RIGHT 200` (`shared.tsx` 36-38) | Code change |
| Captions timed to speech (A, B) | none. `video` plus `scrim` can put a clip behind a card (`schema.ts` 35-59), but the text is a centered card, not a caption track | New template |

## Change list for ANVIL

Each change is **additive and opt-in**, so the 300+ queued Auctus and Alt. Ego specs render byte-for-byte as they do now. Gate on: `durationInFramesFor(spec)` equals the ffprobe frame count for one old spec and one v2 spec, a full decode shows 0 errors (`ffmpeg -v error -i out.mp4 -f null -`), and `bin/reels/audit.py` still reports the same "FULLY READABLE" count on the existing queue.

1. **`schema.ts`: a motion switch.** Add `motion: z.enum(["rise","still"]).default("rise")`. Under `"still"`: (a) `RisingText` renders every word at full opacity from frame 0, with no translate and no karaoke; (b) `SceneWrap` does no slide, and its in/out edge is a hard cut unless `dissolveFrames` says otherwise; (c) `Background` doesn't scale; (d) `ImageLayer` does no Ken Burns. Pass `spec.motion` down through `Reel.tsx` to `Intro`, `PointsCard`, `StatScene`, `QuoteScene`, `Outro` and `Background`.
2. **`schema.ts`: per-spec reading rate and find time.** Add `readWpm: z.number().min(120).max(250).default(250)` and `findSeconds: z.number().min(0).max(1).default(0)`. `readableSeconds()` becomes `words / readWpm * 60 + DEAD_SECONDS + findSeconds`. Under `motion: "still"`, `DEAD_SECONDS` is 0 (nothing animates in) plus `dissolveFrames / FPS`. A v2 spec sets `readWpm: 150, findSeconds: 0.5`.
3. **`schema.ts` and `Reel.tsx`: grow the hook.** Use `readableSeconds(spec.hook, INTRO_SECONDS)` in **both** `durationInFramesFor()` (`schema.ts` 254) and `introF` (`Reel.tsx` 33). They must stay in lockstep, or the scene track under- or over-fills the composition (the comment at `Reel.tsx` 49-52 warns about exactly this).
4. **`schema.ts`: holds.** Raise `secondsPerCard` from max 5 to max 8 (`MAX_CARD_SECONDS` is already 8). Add an optional per-card `seconds` that overrides it, so a 5-word card isn't held as long as a 9-word one.
5. **`schema.ts` and `fonts.ts`: a new brand key `auctus-ledger`.** Use a new key, not an edit to `auctus`, because Kenneth hasn't ratified the brand direction yet (brand-system README, "What Kenneth decides", items 1, 2 and 5). Colors: `bg #0D0D0B`, `bgSoft #0D0D0B` (flat), `accent #16B36A`, `text #ECE7DA`, `muted #A8A396` (7.73:1 on Ink). Display font Fraunces. Body **Instrument Sans** 500/600, mono **JetBrains Mono** 500, all SIL OFL 1.1 from google/fonts `ofl/`; add the woff2 files to `public/fonts/` and to `FACES`. `bodyStack` becomes per-brand. Add `"auctus-ledger"` to the `brand` enum and to `DISPLAY`. Retiring gold on `auctus` itself waits for Kenneth's call on README item 2.
6. **`shared.tsx`: chrome modes.** Add `chrome: z.enum(["full","none","cover-logo"]).default("full")`. `"cover-logo"` draws the Ledger simplified lockup SVG (copy `os/auctus/brand-system/logos/ledger/svg/auctus-ledger-simplified-on-dark.svg` to `public/brand/`) at 160 px wide, x 65 / y 300, for the first scene only. It draws no progress bar and no wordmark text on other frames. `"none"` draws nothing.
7. **`templates.tsx`: the Ledger end card.** Add `endcard: z.enum(["wordmark","ledger"]).default("wordmark")`. `"ledger"` replaces `Outro`'s wordmark block with the brand-system end card, built from `os/auctus/brand-system/logos/ledger/endcard-parts.json` using the frame table in the brand-system README (the rule draws over frames 6-32, "Auctus" rises over 18-41, SYSTEMS & OPS fades in over 36-53, the URL over 57-71). Hold to frame 90 (3.0 s), with `Easing.bezier(.65,0,.35,1)` and `(.2,.7,.2,1)` as specified. This is the only animated element a `"still"` reel keeps.
8. **`templates.tsx`: index numbers.** Add `numbered: z.boolean().default(true)`. When it's false, `PointsCard` skips the "01" block (lines 75-86).
9. **`templates.tsx`: a type scale for `motion: "still"`.** Hook 96, card 84, sub 56 (Instrument Sans 500), outro 84, minimum 48 anywhere. Line-height 1.08. The sub moves to the muted color.
10. **`shared.tsx`: safe-zone constants per spec.** Add `safeZone: z.enum(["legacy","ig2026"]).default("legacy")`. `"ig2026"` is top 270, bottom 670, right 230, left 65. `LeftPad` and `Chrome` read the active set. The figures are secondhand (widely published, unconfirmed against Meta's own page), so keep them in one place, as the existing comment at `shared.tsx` 32-34 already says.
11. **`schema.ts` and `Reel.tsx`: audio split.** Add `"bed"` to the `music` enum: `"bed"` plays the pad with no `TransitionSfx`. A v2 reel uses `"none"`. This is for completeness, so nobody keeps the risers just to keep a bed.
12. **New template `"talk"`, for A and B: lowest priority.** A full-bleed `video` with no scrim and no Ken Burns, a `captions: [{ from: number, to: number, text: string }]` track (or a `.srt` path under `public/`), and an optional top-band `label` with `from`/`to`. Captions use Instrument Sans 600 at 60 px, Paper on an Ink box at 80%, centered at y 1180, each event ≥ 0.83 s. The track ends on the Ledger end card. Add `"talk"` to `render.mjs` template validation (lines 49-57). **Build this only if Kenneth wants A and B to go through the factory.** Hand-editing in Instagram Edits or CapCut works today and is how every account in `format-v2.md` does it.
13. **Not v2, but found while reading. `fonts.ts` lines 37-42:** `delayRender` was removed, so any frame rendered before `FontFace.load()` resolves is drawn in the fallback stack (Times New Roman for Fraunces). The README still says loading is "race-free". Neither 10-09 render I sampled showed it at 1 fps, but frame 0 is the hook, so a fallback-font first frame is the worst place for it. Worth one frame-0 check per v2 render. Also, `FACES` loads only Inter 500, while the index number and outro wordmark ask for 700, so those are synthesized bold.

## A v2 spec once 1-11 land (same HVAC script)

```json
{
  "brand": "auctus-ledger",
  "template": "points",
  "motion": "still",
  "readWpm": 150,
  "findSeconds": 0.5,
  "chrome": "cover-logo",
  "endcard": "ledger",
  "numbered": false,
  "safeZone": "ig2026",
  "music": "none",
  "hook": "Heating season. Who's unbooked?",
  "cards": [
    { "text": "Sold an agreement with a fall visit?" },
    { "text": "Somebody has to book it." },
    { "text": "The check: agreement says visit. Calendar says nothing." },
    { "text": "Then text them before they call you." },
    { "text": "DM me “tuneup”. Free 20-minute call, link in bio." }
  ],
  "outro": "Fridays and Saturdays."
}
```

With change 2, the holds compute as 0.5 s + words ÷ 2.5, so 2.5 to 4.1 s per card. That puts the reel at about 21 s plus the 3.0 s end card (about 24 s), inside the 16-30 s window.

## The other two reels from the diagnosis

- **au3a's render is corrupt** (1,383 decode errors). Re-render it before anyone posts it; under v2 it should be rewritten anyway.
- The 12 shortlisted queue specs in `areas/reels/queue/` (PRISM's, walled for TORQUE) still carry the invented-client captions. Anything re-rendered or re-posted from those specs brings them back. This needs a PRISM brief, not ANVIL.
