---
description: Draft a ready-to-review reel — agent writes the spec, Remotion renders it, it lands in the cockpit review queue for approve / feedback. Never auto-posts.
---

# /reel [auctus|altego] [topic]

The overnight reel loop's draft step. Turn a topic into a posting-ready vertical
reel that lands in the `/reels` cockpit pane, where Kenneth watches it and either
makes it live or sends feedback for another crack. Drafting only — nothing posts
to LinkedIn or Instagram automatically (account-ban risk; the human is the
publish button).

The agent's only job is to emit a valid **reel spec** (the JSON contract in
`jarvis-reels/src/schema.ts`). `enqueue.mjs` does everything else — render, queue
folder, status — so the output is deterministic, not hand-assembled.

## Read

- The brand context:
  - **auctus** → `areas/auctus/state.md`; voice = ops-exec, quantified, problem-first. Drafting agent: `aston`.
  - **altego** → `areas/alt-ego/state.md`, `areas/alt-ego/marketing-stack.md` (the free-first, no-Higgsfield, faceless hard rules are binding), the reveal→plan→PROVE wedge. Drafting agents: `ferrari` (concept) → `midas` (spec).
- `feedback_content_visual_defaults` discipline: premium/cinematic/minimal, dark, ultra-concise finance-native copy, faceless. The template already enforces the visual; the copy must match.
- If a `[topic]` is a path to an existing ferrari/midas/aston brief, use it as the concept — don't regenerate.

## Steps

1. Resolve brand + topic. If brand is missing, infer from the topic or ask once. If topic is thin or off-wedge, push back before drafting weak content.
2. Dispatch the brand's agent (aston, or ferrari→midas) with the **spec contract**: emit ONLY a JSON object matching `jarvis-reels/src/schema.ts` —
   - `brand`: "auctus" | "altego"
   - `hook`: the scroll-stopper (one line, ≤ ~9 words)
   - `cards`: 1–6 items, each `{ text, sub?, imagePrompt? }` — one idea per card; `imagePrompt` is an optional free background still (cinematic/dark/minimal subject, no text in the image, no real people's faces)
   - `outro`: closing line / CTA
   - `caption`: the post caption in Kenneth's voice
   - `hashtags`: 3–6, on-platform
   Honor the stack rules: faceless, no Higgsfield, commercial-safe. Copy is finance-native and tight — no hype, no emoji-spam.
3. Save the spec to a temp file and enqueue + render it:
   ```bash
   node jarvis-reels/enqueue.mjs <spec.json> --platforms=linkedin,instagram
   ```
   This renders the MP4 and writes `areas/reels/queue/<id>/{spec.json, reel.mp4, status.json}` with status `rendered`.
4. Report to Kenneth: the reel `id`, the hook, and that it's waiting in the `/reels` pane to watch → approve or send feedback. One line, no wall of text.

## Rules

- Drafting only. Never post, never claim a reel was published. "Make it live" is Kenneth's manual step from the review pane.
- One reel per run unless asked for a set. Don't pad cards to hit 6 — 3 tight cards beats 6 loose ones.
- Honor the Alt. Ego marketing-stack hard rules verbatim (faceless, no Higgsfield, commercial-safe imagery, no synthetic founder face/voice).
- If `enqueue.mjs` reports `render_failed`, surface that — don't pretend a reel is ready.
- Don't store cadence/schedule here — JARVIS is not a task manager. The reel is content; when to post is Kenneth's call from the pane.
- A feedback round (status `changes_requested` in the pane) re-enters at step 2 with the feedback note as added direction — same agent, another crack.
