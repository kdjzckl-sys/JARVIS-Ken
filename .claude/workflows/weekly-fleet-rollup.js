/**
 * weekly-fleet-rollup  —  JARVIS Workflow-tool script
 * ---------------------------------------------------------------------------
 * On-demand weekly fleet rollup. Runs BOTH chiefs in parallel — rolls (Auctus:
 * mercedes/bmw/aston/lambo) and maybach (Alt.Ego: bugatti/ferrari/midas/pagani)
 * — each producing one weekly rollup, then hands both to chairman for a
 * top-of-week synthesis: per-business top-3 themes + concrete queue reorders /
 * gap-fill dispatches to close the gap to each north-star ramp.
 *
 * On-demand companion to the Sunday 18:00 (rolls) / 18:30 (maybach) chief crons.
 * Use it mid-week, or to recover a missed Sunday rollup.
 *
 *   !!! DO NOT CRON-REGISTER THIS WORKFLOW. !!!
 * The two chiefs already run on Sunday cron; scheduling this would double-run
 * them — the exact foot-gun the agent-bus map calls out. Manual path only.
 *
 * Draft-only: chairman is internal synthesis. Nothing sends, posts, or
 * auto-publishes. No edits to compass.md / memory.md / decisions/.
 *
 * INVOCATION:
 *   Workflow({ name: 'weekly-fleet-rollup' })
 */

export const meta = {
  name: 'weekly-fleet-rollup',
  description: 'Rolls + Maybach chief rollups -> Chairman week-ahead',
  phases: [
    { title: 'chief-rollups', detail: 'rolls (Auctus) + maybach (Alt.Ego) in parallel' },
    { title: 'week-ahead', detail: 'chairman synthesis across both rollups' },
  ],
};

const BRIEF = {
  type: 'object',
  properties: {
    brief_path: { type: 'string', description: 'repo-relative path to the rollup this chief wrote' },
    summary: { type: 'string', description: 'one-line summary of the rollup' },
  },
  required: ['brief_path', 'summary'],
};

// ── PHASE 1 — PARALLEL CHIEF ROLLUPS (barrier — both must land) ──────────────
phase('chief-rollups');
log('Dispatching both chiefs in parallel: rolls (Auctus) + maybach (Alt.Ego)');

const [rolls, maybach] = await parallel([
  () => agent(
    `Autonomous mode. QA + synthesize + steer the Auctus fleet (mercedes/bmw/aston/lambo) for the ` +
      `week just ended. North-star: qualified discovery calls/week. Produce one weekly rollup brief ` +
      `and return its path.`,
    { label: 'rolls', phase: 'chief-rollups', agentType: 'rolls', schema: BRIEF }
  ),
  () => agent(
    `Autonomous mode. QA + synthesize + steer the Alt.Ego fleet (bugatti/ferrari/midas/pagani) for ` +
      `the week just ended. North-star: content reach/week. Produce one weekly rollup brief and ` +
      `return its path.`,
    { label: 'maybach', phase: 'chief-rollups', agentType: 'maybach', schema: BRIEF }
  ),
]);
log(`Rolls rollup: ${rolls && rolls.brief_path} | Maybach rollup: ${maybach && maybach.brief_path}`);

// ── PHASE 2 — CHAIRMAN WEEK-AHEAD SYNTHESIS ─────────────────────────────────
phase('week-ahead');
log('Handing both rollups to chairman for the week-ahead synthesis');

const chairman = await agent(
  `Read compass.md + both north-star ramps + the TWO chief rollups in full — Rolls/Auctus: ` +
    `${rolls && rolls.brief_path} ; Maybach/Alt.Ego: ${maybach && maybach.brief_path}. Produce the ` +
    `week-ahead: per business, the top 3 themes and the concrete queue reorder / gap-fill dispatches ` +
    `to close the gap to ramp (Auctus = qualified discovery calls/week; Alt.Ego = content reach/week). ` +
    `Internal only — draft-only, nothing sends or posts. Do NOT edit compass.md / memory.md / ` +
    `decisions/. Write your read and return its path.`,
  { label: 'chairman', phase: 'week-ahead', agentType: 'chairman', schema: BRIEF }
);
log(`Chairman week-ahead: ${chairman && chairman.brief_path}`);

return {
  workflow: 'weekly-fleet-rollup',
  draft_only: true,
  rolls_brief: rolls && rolls.brief_path,
  maybach_brief: maybach && maybach.brief_path,
  chairman_brief: chairman && chairman.brief_path,
};
