/**
 * altego-content-pipeline  —  JARVIS Workflow-tool script
 * ----------------------------------------------------------------------------
 * Alt. Ego content pipeline, run ON DEMAND and SEQUENTIALLY off the FINISHED
 * Midas shot-list — NOT the one-hop ferrari fan-out the live daemon does.
 *
 * Chain:  ferrari (strategy) -> midas (posting-ready content) -> pagani (visuals)
 *
 * WHY SEQUENTIAL (the gap this fixes):
 *   The live daemon chain (ferrari -> midas + pagani) fans pagani off FERRARI's
 *   concept, so pagani's visuals are built before Midas turns the concept into a
 *   real shot-list. Here pagani works off Midas's FINISHED brief, so the design
 *   assets match the actual shots / on-screen text / INSERTs that will ship.
 *
 * RELATION TO THE WATCHER:
 *   On-demand companion to the new midas-brief -> pagani watcher. The WATCHER
 *   handles the automatic case (pagani wakes when a Midas brief lands). THIS
 *   WORKFLOW is the "run the whole content chain NOW for competitor X" case.
 *
 * FREE STACK (per memory — do NOT change): images = Cloudflare FLUX.1-schnell (Pollinations licence-rejected 2026-08-22);
 *   video = manual Colab-LTX. NO Higgsfield, no paid generators. Faceless,
 *   premium / cinematic / minimal, dark.
 *
 * DRAFT-ONLY: every agent writes a brief / shot-list / asset set. Nothing posts,
 *   sends, schedules, or auto-publishes. Kenneth posts manually.
 *
 * INVOCATION:
 *   Workflow({ name: 'altego-content-pipeline' })
 *   Workflow({ name: 'altego-content-pipeline', args: { competitor: '@somehandle' } })
 * If `competitor` is omitted, ferrari picks the next in its queue.
 */

export const meta = {
  name: 'altego-content-pipeline',
  description: 'Ferrari -> Midas -> Pagani sequential content pipeline, free stack, draft-only',
  phases: [
    { title: 'strategy', detail: 'ferrari decodes competitor -> content concepts' },
    { title: 'content', detail: 'midas executes concepts into posting-ready shot-list' },
    { title: 'visuals', detail: 'pagani produces assets off the finished shot-list' },
  ],
};

const BRIEF = {
  type: 'object',
  properties: {
    brief_path: { type: 'string', description: 'repo-relative path to the brief this agent wrote' },
    summary: { type: 'string', description: 'one-line summary of what was produced' },
  },
  required: ['brief_path', 'summary'],
};

const competitor = (args && args.competitor) || 'the next competitor in queue';

// ── PHASE 1 — STRATEGY (ferrari) ────────────────────────────────────────────
phase('strategy');
log(`Ferrari: decoding ${competitor} -> Alt.Ego content concepts (free stack, draft-only)`);

const strategy = await agent(
  `Autonomous mode. Live-ingest ${competitor}, decode the playbook, and draft Alt.Ego content ` +
    `concepts. House style: premium / cinematic / minimal, dark, faceless (no selfies, no ` +
    `talking-head). Ultra-concise, identity-intelligence voice. These are concepts for Midas to ` +
    `execute into posting-ready content — not the final shot-list. Draft-only: nothing posts. ` +
    `Write your brief and return its path.`,
  { label: 'ferrari-strategy', phase: 'strategy', agentType: 'ferrari', schema: BRIEF }
);
log(`Ferrari concepts: ${strategy.brief_path}`);

// ── PHASE 2 — CONTENT (midas) ───────────────────────────────────────────────
phase('content');
log('Midas: executing Ferrari strategy into posting-ready content (FREE stack)');

const content = await agent(
  `Read the Ferrari strategy at ${strategy.brief_path}. Execute it into posting-ready content ` +
    `across Instagram / TikTok / YouTube Shorts / X / Reddit, using the approved FREE stack: ` +
    `Cloudflare FLUX.1-schnell for images, manual Colab-LTX for video — NO Higgsfield, no paid ` +
    `generators. Faceless, premium / cinematic / minimal, dark. Produce a COMPLETE shot-list per ` +
    `platform with on-screen text and INSERTs — no placeholders, no "TBD", posting-ready in one ` +
    `pass. Draft-only: Kenneth posts manually. Write your brief and return its path.`,
  { label: 'midas-content', phase: 'content', agentType: 'midas', schema: BRIEF }
);
log(`Midas shot-list: ${content.brief_path}`);

// ── PHASE 3 — VISUALS (pagani) ──────────────────────────────────────────────
phase('visuals');
log('Pagani: producing design assets off Midas FINISHED shot-list (Canva path)');

const visuals = await agent(
  `Assist Midas: read the FINISHED Midas shot-list at ${content.brief_path} and produce the ` +
    `design / visual assets via the Canva path — thumbnails, carousel frames, cover art — matching ` +
    `the exact shots, on-screen text, and INSERTs in the brief. Faceless, dark, premium / ` +
    `cinematic / minimal. Stay on the FREE stack (no Higgsfield, no paid generators). Draft-only: ` +
    `deliver assets for Kenneth to review and post manually. Write your brief and return its path.`,
  { label: 'pagani-visuals', phase: 'visuals', agentType: 'pagani', schema: BRIEF }
);
log('Content chain complete — 3 draft briefs ready for Kenneth.');

return {
  workflow: 'altego-content-pipeline',
  competitor,
  draft_only: true,
  strategy: strategy.brief_path,
  content: content.brief_path,
  visuals: visuals.brief_path,
};
