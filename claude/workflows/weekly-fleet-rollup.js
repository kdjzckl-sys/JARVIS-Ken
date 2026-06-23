/**
 * weekly-fleet-rollup
 * ---------------------------------------------------------------------------
 * On-demand weekly fleet rollup.
 *
 * Runs BOTH chiefs in parallel — rolls (Auctus fleet: mercedes/bmw/aston/lambo)
 * and maybach (Alt.Ego fleet: bugatti/ferrari/midas/pagani) — each producing one
 * weekly rollup brief, then hands both rollups to chairman for a top-of-week
 * synthesis: per-business top-3 themes + the concrete queue reorders / gap-fill
 * dispatches needed to close the gap to each north-star ramp.
 *
 * This is the ON-DEMAND companion to the Sunday 18:00 (rolls) / 18:30 (maybach)
 * chief crons. Use it mid-week, or to recover a missed Sunday rollup.
 *
 *   !!! DO NOT CRON-REGISTER THIS WORKFLOW. !!!
 * The two chiefs already run on Sunday cron. Scheduling this would double-run
 * them — the exact foot-gun the agent-bus map calls out. This is the manual
 * "do the rollup now" path only.
 *
 * Phases:
 *   1. parallel chief rollups   (rolls  ||  maybach)   <- true barrier
 *   2. chairman week-ahead synthesis (reads both rollups + both ramps)
 *
 * Draft-only: chairman is internal synthesis. No agent here sends, posts, or
 * auto-publishes anything. No edits to compass.md / memory.md / decisions/.
 *
 * Invoke:
 *   Workflow({ name: 'weekly-fleet-rollup', args: {} })
 *
 * Returns: { rolls_brief, maybach_brief, chairman_brief } — all three paths.
 * ---------------------------------------------------------------------------
 */

export const meta = {
  name: 'weekly-fleet-rollup',
  description: 'Rolls + Maybach chief rollups -> Chairman week-ahead',
  phases: [
    'parallel chief rollups (rolls || maybach)',
    'chairman week-ahead synthesis',
  ],
  args: {},
};

export default async function ({ agent, parallel, phase, log }) {
  // ---- PHASE 1: parallel chief rollups (true barrier — both must land) ----
  phase('parallel chief rollups');
  log('Dispatching both chiefs in parallel: rolls (Auctus) + maybach (Alt.Ego)');

  const [rolls, maybach] = await parallel([
    agent(
      'Autonomous mode. QA + synthesize + steer the Auctus fleet ' +
        '(mercedes/bmw/aston/lambo) for the week just ended. ' +
        'North-star: qualified discovery calls/week. ' +
        'Produce one weekly rollup brief.',
      { label: 'rolls', phase: 'parallel chief rollups', agentType: 'rolls', engine: 'claude' }
    ),
    agent(
      'Autonomous mode. QA + synthesize + steer the Alt.Ego fleet ' +
        '(bugatti/ferrari/midas/pagani) for the week just ended. ' +
        'North-star: content reach/week. ' +
        'Produce one weekly rollup brief.',
      { label: 'maybach', phase: 'parallel chief rollups', agentType: 'maybach', engine: 'claude' }
    ),
  ]);

  log('Rolls rollup:   ' + rolls.brief_path);
  log('Maybach rollup: ' + maybach.brief_path);

  // ---- PHASE 2: chairman week-ahead synthesis ----
  phase('chairman week-ahead synthesis');
  log('Handing both rollups to chairman for the week-ahead synthesis');

  const chairman = await agent(
    'Read compass + the two ATTACHED chief rollups + both north-star ramps. ' +
      'Primary rollup is attached as your context brief (Rolls / Auctus). ' +
      'ALSO Read this second rollup (Maybach / Alt.Ego): ' +
      maybach.brief_path +
      '. ' +
      'Produce the week-ahead: per business, the top 3 themes and the concrete ' +
      'queue reorder / gap-fill dispatches to close the gap to ramp ' +
      '(Auctus north-star = qualified discovery calls/week; ' +
      'Alt.Ego north-star = content reach/week). ' +
      'Internal only — draft-only, nothing sends or posts. ' +
      'Do NOT edit compass.md / memory.md / decisions/.',
    {
      label: 'chairman',
      phase: 'chairman week-ahead synthesis',
      agentType: 'chairman',
      engine: 'claude',
      context_brief: rolls.brief_path,
    }
  );

  log('Chairman week-ahead: ' + chairman.brief_path);

  return {
    rolls_brief: rolls.brief_path,
    maybach_brief: maybach.brief_path,
    chairman_brief: chairman.brief_path,
  };
}
