# jarvis-reels — the overnight reel factory

Remotion vertical-reel templates, rendered **headless on this box** (no GPU, no
cost, no third party) from an agent-authored spec. This is the render keystone
of the draft → preview → approve-or-iterate loop: agents draft a spec overnight,
this turns it into an MP4 you watch in the cockpit, you approve or send feedback.

## The contract: a reel spec

The drafting agents (`aston` for Auctus, `ferrari`/`midas` for Alt. Ego) emit one
JSON spec per reel. That's the whole interface — see `src/schema.ts` for the
authoritative shape and `specs/` for examples.

```json
{
  "brand": "auctus | altego",
  "template": "points | stat | quote",
  "hook": "the scroll-stopper opening line",

  "cards": [                                 // template: points
    { "text": "one idea", "sub": "optional supporting line", "imagePrompt": "optional free still" }
  ],
  "stat":  { "value": "9 hours", "label": "what it means", "source": "optional" },   // template: stat
  "quote": { "text": "the POV line", "attribution": "optional byline" },              // template: quote

  "outro": "closing line / CTA",
  "kicker": "optional persistent bottom tag (handle / category)",
  "secondsPerCard": 2.6,
  "music": "brand | none",
  "caption": "(for the posting step — ignored by the renderer)",
  "hashtags": ["#..."]
}
```

**Three templates**, one schema — `template` picks the layout (defaults to
`points` if omitted, so old specs still render):

- `points` — numbered listicle cards (1–6). Uses `cards`.
- `stat` — one big-number punch. Uses `stat` (`value` + `label`).
- `quote` — a quote / POV line. Uses `quote` (`text` + `attribution`).

Brand picks palette + wordmark **+ display font**: Auctus renders in **Fraunces**
(editorial serif), Alt. Ego in **Space Grotesk** (technical grotesk); both use
**Inter** for subs/kickers. Fonts are bundled locally (`public/fonts/`) and loaded
race-free, so no frame renders in a fallback face.

**Audio** (`music: "brand"`, the default): a brand-mood ambient bed spans the reel
with soft head/tail fades, and a subtle riser hits each scene transition. Beds live
in `public/audio/` (synthesized on-box with ffmpeg — free, no licensing). Set
`music: "none"` for a silent render. Drop a licensed track in later by swapping the
bed file.

**Transitions**: scenes fade-and-slide through a persistent background (a clean
dip between cards) rather than hard-cutting. `image`/`imagePrompt` stills crossfade
with a slow Ken-Burns push. `imagePrompt` on a card / stat / quote is baked to a
Cloudflare Workers AI FLUX.1-schnell still (Apache-2.0, commercial-safe) before render,
cached by prompt hash in `%LOCALAPPDATA%\jarvis\reels-stills` (see `stills.mjs`); fail-soft
to the gradient. Pollinations was rejected on licence grounds (2026-08-22) and is not a fallback.

## Render one

```bash
node render.mjs specs/sample-auctus.json             # points  → out/sample-auctus.mp4
node render.mjs specs/sample-auctus-stat.json         # stat
node render.mjs specs/sample-altego-quote.json        # quote
node render.mjs specs/sample-altego.json out/x.mp4    # explicit output path
```

Output is 1080×1920 H.264 MP4 — what LinkedIn and Instagram both accept directly.
Duration is computed from the spec (intro + cards + outro), so you don't set it.

## Preview / tweak the template

```bash
npm run studio     # Remotion Studio — live-edit props, scrub the timeline
```

## Why Remotion (not Canva / a paid API)

Free, open-source, GPU-free, renders via headless Chromium on-box, and it's
React/TS — Kenneth's stack — so agents author reels as code and the templates
are version-controlled and on-brand. Tradeoff: motion-graphics / text-over-b-roll
reels, not AI-generated cinematic clips. For faceless finance + identity content,
that's the format anyway.

## Where it sits in the loop

1. agent drafts `specs/<brand>-<slug>.json` (overnight)
2. `node render.mjs` → `out/<slug>.mp4`  ← **you are here**
3. jarvis-ui review pane: watch → Approve / Send feedback (task #4)
4. Approve → publish handoff: LinkedIn pre-filled, IG file-to-phone (task #5)

Publishing is **semi-manual by design** — no unattended posting to LinkedIn or
Instagram (account-ban risk). The human is the publish button.
