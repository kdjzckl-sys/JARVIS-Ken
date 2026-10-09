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
2. **Pick the template**, then dispatch the brand's agent (aston, or ferrari→midas) with the **spec contract**: emit ONLY a JSON object matching `jarvis-reels/src/schema.ts`. There are three templates — choose the one the topic actually wants, don't default to `points` out of habit:
   - **`points`** — a list of related beats (problems, steps, reasons). The workhorse. Use when the idea is 2–4 parallel points.
   - **`stat`** — one number that lands hard (a cost, a multiple, a loss). Use when a single figure IS the hook. Best-in-class for Auctus ROI/waste framings.
   - **`quote`** — one POV/belief line held on screen. Use for identity/philosophy beats — Alt. Ego's native shape.

   Common fields (all templates):
   - `brand`: "auctus" | "altego"
   - `template`: "points" | "stat" | "quote"
   - `hook`: the scroll-stopper (one line, ≤ ~9 words) — shown first on every template
   - `outro`: closing line / CTA
   - `kicker` (optional): a short persistent bottom tag — a handle, category, or the venture name (e.g. `"Auctus Systems & Ops"`, `"Astra · Higher-Self · Brotherhood"`). Keep it short; it rides under every scene.
   - `caption`: the post caption in Kenneth's voice
   - `hashtags`: 3–6, on-platform
   - `music` (optional, default `"brand"`): leave default for a scored reel; set `"none"` only if Kenneth asked for silent.

   Template-specific payload — include ONLY the one for your chosen `template`:
   - `points` → `cards`: 1–4 items (max 6), each `{ text, sub?, imagePrompt? }` — one idea per card. Don't pad; 3 tight cards beat 6 loose ones.
   - `stat` → `stat`: `{ value, label, source? }` — `value` is the big figure/phrase (e.g. `"9 hours"`, `"3×"`); `label` is what it means; `source` is an optional small attribution.
   - `quote` → `quote`: `{ text, attribution? }` — `text` is the line; `attribution` is who/what (e.g. `"Alt. Ego"`).

   `imagePrompt` (on any card / stat / quote) is an optional free background still — cinematic/dark/minimal subject, **no text in the image, no real people's faces**; it's baked to a Cloudflare FLUX.1-schnell still before render, fail-soft to the brand gradient. Honor the stack rules: faceless, no Higgsfield, commercial-safe. Copy is finance-native and tight — no hype, no emoji-spam. Typography is set by the template (Auctus = Fraunces serif, Alt. Ego = Space Grotesk) — don't fight it in copy.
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
- Provenance before polish. A `stat` value must trace to a repo file or a citation in `source`; the same figure attached to unrelated verticals is a fabrication tell. The provenance pass comes before any hook or readability pass.
- The outro/CTA must fit its scene at the reading ceiling. If the brand spec lengthens mandated text, the renderer's scene duration is a code change — check the intro and outro constants, not only the scene loop.
- Restructure brand copy, never regex-rewrite it. Automated caption fixes change structure only and assert zero words changed; a fix that needs different words goes back to the drafting agent.
- If `enqueue.mjs` reports `render_failed`, surface that — don't pretend a reel is ready.
- Don't store cadence/schedule here — JARVIS is not a task manager. The reel is content; when to post is Kenneth's call from the pane.
- A feedback round (status `changes_requested` in the pane) re-enters at step 2 with the feedback note as added direction — same agent, another crack.
