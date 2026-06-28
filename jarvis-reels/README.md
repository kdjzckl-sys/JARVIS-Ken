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
  "hook": "the scroll-stopper opening line",
  "cards": [
    { "text": "one idea", "sub": "optional supporting line", "image": "optional still URL" }
  ],
  "outro": "closing line / CTA",
  "secondsPerCard": 2.6,
  "caption": "(for the posting step — ignored by the renderer)",
  "hashtags": ["#..."]
}
```

`cards` is 1–6 items. `image` is an optional background still (e.g. a free
Pollinations URL — see task #2). Brand picks the palette + wordmark; both are
dark / premium-minimal per Kenneth's locked visual defaults.

## Render one

```bash
node render.mjs specs/sample-auctus.json            # → out/sample-auctus.mp4
node render.mjs specs/sample-altego.json out/x.mp4  # explicit output path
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
