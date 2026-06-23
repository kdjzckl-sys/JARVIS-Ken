/**
 * competitive-intel-sweep
 * ------------------------------------------------------------------------
 * On-demand competitive-intel sweep that keeps BOTH fleet steers fed by
 * CURRENT competitor deltas instead of stale briefs.
 *
 *   PHASE 1 (parallel barrier): two competitor scans run at the same time
 *     - spotter  -> Auctus competitive-intel brief (Sureflow/Sean Purvis +
 *                   the rotating peer)
 *     - bugatti  -> Alt.Ego consumer-AI / persona / creator competitor brief
 *
 *   PHASE 2 (synthesis): chairman reads compass + both north-star ramps +
 *     BOTH fresh briefs and produces ONE combined gap-to-ramp read: per
 *     business, the single biggest competitive delta and the one fleet
 *     steer to close it this week.
 *
 * Why it compounds: Auctus north-star (qualified discovery calls/week) and
 * Alt.Ego north-star (content reach/week) are both steered off the Chairman's
 * read. This workflow guarantees that read is grounded in today's competitor
 * surface, not last week's.
 *
 * INTERNAL ONLY. No outbound. Read public competitor surfaces only — never
 * contact, message, or post at a competitor. Single chairman call to respect
 * the $2 chairman sub-budget. Chairman must NOT edit compass.md / memory.md /
 * decisions/ (hard rule).
 *
 * INVOCATION
 *   Workflow({ name: 'competitive-intel-sweep' })
 *
 *   Optional args:
 *   Workflow({ name: 'competitive-intel-sweep', args: {
 *     auctusPeer: 'Relevance AI',   // override spotter's rotating peer this run
 *     altegoPeer: 'BeReal',         // optional named Alt.Ego peer to prioritize
 *     focus: 'pricing'              // optional lens to bias both scans
 *   }})
 *
 * Returns: { ok, spotterBrief, bugattiBrief, read } where `read` is the
 * Chairman combined gap-to-ramp brief path.
 */

export const meta = {
  name: 'competitive-intel-sweep',
  description: 'Spotter + Bugatti competitor scans -> Chairman combined gap-to-ramp read',
  phases: ['parallel competitor scans', 'chairman synthesis read'],
  args: {}
};

export default async function ({ agent, parallel, phase, log, args = {} }) {
  const auctusPeer = args.auctusPeer ? String(args.auctusPeer) : 'the current rotating peer';
  const altegoPeer = args.altegoPeer ? String(args.altegoPeer) : '';
  const focusLens = args.focus
    ? ` Bias this scan toward: ${String(args.focus)}.`
    : '';

  // ---- PHASE 1: parallel competitor scans (true barrier — chairman needs both) ----
  phase('parallel competitor scans');
  log('Dispatching spotter (Auctus) + bugatti (Alt.Ego) competitor scans in parallel.');

  const [spotterBrief, bugattiBrief] = await parallel([
    agent(
      [
        'Autonomous mode. Auctus competitive-intel scan, INTERNAL ONLY.',
        `Diff Sureflow / Sean Purvis (standing target) plus ${auctusPeer}: offers, pricing, packaging, positioning, distribution tactics.`,
        'Sort findings into 3 buckets: (1) threat, (2) tactic-to-steal, (3) market signal.',
        'Read only PUBLIC surfaces (sites, public posts, pricing pages). Never contact, message, DM, or otherwise engage a competitor. Draft-only, internal-only — this never leaves the building.',
        focusLens.trim(),
        'Write your brief to your standard agent brief path and return that path.'
      ].filter(Boolean).join(' '),
      { label: 'spotter-auctus-scan', phase: 'parallel competitor scans', agentType: 'spotter', engine: 'claude' }
    ),
    agent(
      [
        'Autonomous mode. Alt.Ego competitive-intel scan, INTERNAL ONLY.',
        `Consumer-AI / persona / creator / gamified self-dev competitor scan for Alt.Ego${altegoPeer ? `, prioritizing ${altegoPeer}` : ''}.`,
        'Surface (1) threats to the wedge and (2) tactics-to-steal (hooks, formats, onboarding, retention loops, distribution).',
        'Read only PUBLIC surfaces. Never contact or engage a competitor. Draft-only, internal-only.',
        focusLens.trim(),
        'Write your brief to your standard agent brief path and return that path.'
      ].filter(Boolean).join(' '),
      { label: 'bugatti-altego-scan', phase: 'parallel competitor scans', agentType: 'bugatti', engine: 'claude' }
    )
  ]);

  const spotterPath = (spotterBrief && spotterBrief.brief_path) || spotterBrief;
  const bugattiPath = (bugattiBrief && bugattiBrief.brief_path) || bugattiBrief;
  log(`Scans landed. Auctus brief: ${spotterPath} | Alt.Ego brief: ${bugattiPath}`);

  // ---- PHASE 2: chairman synthesis (single call -> respects $2 chairman sub-budget) ----
  phase('chairman synthesis read');
  log('Handing both fresh briefs to chairman for a combined gap-to-ramp read.');

  const chairman = await agent(
    [
      'Read compass.md plus BOTH north-star ramps:',
      'Auctus = qualified discovery calls/week (areas/auctus/lambo/ KPI board);',
      'Alt.Ego = content reach/week (areas/alt-ego/ reach log).',
      'Then read the TWO attached competitor briefs:',
      `the Auctus brief is provided as your context_brief, and the Alt.Ego brief is here — also Read: ${bugattiPath}`,
      '(Read both fully before writing.)',
      'Produce ONE combined gap-to-ramp read. For EACH business state: the single biggest competitive delta vs. where we are on the ramp, and the ONE fleet steer to close it THIS week (Auctus fleet = mercedes/bmw/aston/spotter + outbound; Alt.Ego fleet = bugatti/ferrari/midas/pagani).',
      'Internal-only. Draft a recommendation — do NOT trigger outbound, do NOT post, do NOT send.',
      'Do NOT edit compass.md, memory.md, or anything under decisions/. Write your read to your standard brief path and return it.'
    ].join(' '),
    {
      label: 'chairman-combined-read',
      phase: 'chairman synthesis read',
      agentType: 'chairman',
      engine: 'claude',
      context_brief: spotterPath
    }
  );

  const readPath = (chairman && chairman.brief_path) || chairman;
  log(`Combined gap-to-ramp read ready: ${readPath}`);

  return {
    ok: true,
    spotterBrief: spotterPath,
    bugattiBrief: bugattiPath,
    read: readPath
  };
}
