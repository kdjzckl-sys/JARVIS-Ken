// ============================================================================
// altego-content-pipeline.js  —  JARVIS Workflow tool script
// ----------------------------------------------------------------------------
// Alt. Ego content pipeline, run ON DEMAND and SEQUENTIALLY off the FINISHED
// Midas shot-list — NOT the one-hop ferrari fan-out the live daemon does.
//
// Chain:  ferrari (strategy)  ->  midas (posting-ready content)  ->  pagani (visuals)
// Phases: strategy            ->  content execution             ->  visual/video assets
//
// WHY SEQUENTIAL (the gap this fixes):
//   The live daemon chain (ferrari -> midas + pagani) fans pagani out off
//   FERRARI's concept, so pagani's visuals are built before Midas has turned
//   the concept into an actual shot-list. Here pagani works off Midas's
//   FINISHED brief (content.brief_path), so the design assets match the real
//   shots / on-screen text / INSERTs that will ship.
//
// RELATION TO THE WATCHER:
//   This is the on-demand companion to the new midas-brief -> pagani watcher
//   (the cron_additions item). The WATCHER handles the AUTOMATIC case — pagani
//   wakes when a Midas brief lands. THIS WORKFLOW is the "run the whole content
//   chain NOW for competitor X" case, end to end, in one pass.
//
// FREE STACK (per memory — do NOT change):
//   images = Pollinations / Cloudflare (free)
//   video  = manual Colab-LTX (no GPU on this box)
//   NO Higgsfield. NO paid generators. Faceless. premium / cinematic / minimal, dark.
//
// DRAFT-ONLY:
//   Every agent writes a brief / shot-list / asset set for Kenneth to review.
//   Nothing posts, sends, schedules, or auto-publishes. Kenneth posts manually.
//
// INVOCATION:
//   Workflow({ name: 'altego-content-pipeline' })
//   Workflow({ name: 'altego-content-pipeline', args: { competitor: '@somehandle' } })
//
// ARGS:
//   competitor (string, optional) — competitor/persona to decode this run.
//                                    Default = next in ferrari's queue.
//
// RETURNS:
//   { strategy, content, visuals } — brief_path for each phase's output.
// ============================================================================

export const meta = {
  name: 'altego-content-pipeline',
  description: 'Ferrari -> Midas -> Pagani sequential content pipeline, free stack, draft-only',
  phases: ['strategy', 'content execution', 'visual/video assets'],
  args: {
    competitor: {
      type: 'string',
      required: false,
      description: 'Competitor/persona to decode this run; default = next in ferrari queue',
    },
  },
};

export default async function (ctx) {
  const competitor = ctx.args.competitor || 'the next competitor in queue';

  // ---- Phase 1: strategy --------------------------------------------------
  phase('strategy');
  log(`Ferrari: decoding ${competitor} -> Alt.Ego content concepts (free stack, draft-only)`);

  const strategy = await agent(
    `Autonomous mode. Live-ingest ${competitor}, decode the playbook, and draft Alt.Ego ` +
    `content concepts. House style: premium / cinematic / minimal, dark, faceless ` +
    `(no selfies, no talking-head). Ultra-concise, identity-intelligence voice. ` +
    `These are concepts for Midas to execute into posting-ready content — not the ` +
    `final shot-list. Draft-only: nothing posts; Kenneth posts manually. Write your brief.`,
    {
      label: 'ferrari-strategy',
      phase: 'strategy',
      agentType: 'ferrari',
      // engine omitted on purpose -> Ferrari auto-selects.
    }
  );

  // ---- Phase 2: content execution ----------------------------------------
  phase('content execution');
  log('Midas: executing Ferrari strategy into posting-ready content (FREE stack)');

  const content = await agent(
    `Execute the attached Ferrari strategy into posting-ready content across ` +
    `Instagram / TikTok / YouTube Shorts / X / Reddit, using the approved FREE stack: ` +
    `Pollinations / Cloudflare for images, manual Colab-LTX for video — NO Higgsfield, ` +
    `no paid generators. Faceless, premium / cinematic / minimal, dark. ` +
    `Produce a COMPLETE shot-list per platform with on-screen text and INSERTs — no ` +
    `placeholders, no "TBD". Posting-ready in one pass. Draft-only: Kenneth posts ` +
    `manually. Write your brief.`,
    {
      label: 'midas-content',
      phase: 'content execution',
      agentType: 'midas',
      context_brief: strategy.brief_path,
    }
  );

  // ---- Phase 3: visual/video assets --------------------------------------
  phase('visual/video assets');
  log('Pagani: producing design assets off Midas FINISHED shot-list (Canva path)');

  const visuals = await agent(
    `Assist Midas: produce the design / visual assets for the attached FINISHED Midas ` +
    `shot-list via the Canva path — thumbnails, carousel frames, cover art — matching ` +
    `the exact shots, on-screen text, and INSERTs in the brief. Faceless, dark, premium / ` +
    `cinematic / minimal. Stay on the FREE stack (no Higgsfield, no paid generators). ` +
    `Draft-only: deliver assets for Kenneth to review and post manually. Write your brief.`,
    {
      label: 'pagani-visuals',
      phase: 'visual/video assets',
      agentType: 'pagani',
      context_brief: content.brief_path,
    }
  );

  log('Content chain complete — 3 draft briefs ready for Kenneth.');

  return {
    strategy: strategy.brief_path,
    content: content.brief_path,
    visuals: visuals.brief_path,
  };
}
