/**
 * competitive-intel-sweep  —  JARVIS Workflow-tool script
 * ------------------------------------------------------------------------
 * On-demand competitive-intel sweep that keeps BOTH fleet steers fed by
 * CURRENT competitor deltas instead of stale briefs.
 *
 *   PHASE 1 (parallel barrier): two competitor scans at once
 *     - spotter -> Auctus competitive-intel brief (Sureflow/Sean Purvis + peer)
 *     - bugatti -> Alt.Ego consumer-AI / persona / creator competitor brief
 *   PHASE 2 (synthesis): chairman reads compass + both north-star ramps + BOTH
 *     fresh briefs -> ONE combined gap-to-ramp read (per business: the biggest
 *     competitive delta + the one fleet steer to close it this week).
 *
 * INTERNAL ONLY. No outbound. Read PUBLIC competitor surfaces only — never
 * contact, message, or post at a competitor. Single chairman call to respect the
 * $2 chairman sub-budget. Chairman must NOT edit compass.md / memory.md /
 * decisions/ (hard rule).
 *
 * INVOCATION:
 *   Workflow({ name: 'competitive-intel-sweep' })
 *   Workflow({ name: 'competitive-intel-sweep', args: {
 *     auctusPeer: 'Relevance AI',  // override spotter's rotating peer this run
 *     altegoPeer: 'BeReal',        // optional named Alt.Ego peer to prioritize
 *     focus: 'pricing'             // optional lens to bias both scans
 *   }})
 */

export const meta = {
  name: 'competitive-intel-sweep',
  description: 'Spotter + Bugatti competitor scans -> Chairman combined gap-to-ramp read',
  phases: [
    { title: 'scans', detail: 'spotter (Auctus) + bugatti (Alt.Ego) in parallel' },
    { title: 'synthesis', detail: 'chairman combined gap-to-ramp read' },
  ],
};

const BRIEF = {
  type: 'object',
  properties: {
    brief_path: { type: 'string', description: 'repo-relative path to the brief this agent wrote' },
    summary: { type: 'string', description: 'one-line summary of the top finding' },
  },
  required: ['brief_path', 'summary'],
};

const auctusPeer = (args && args.auctusPeer) ? String(args.auctusPeer) : 'the current rotating peer';
const altegoPeer = (args && args.altegoPeer) ? String(args.altegoPeer) : '';
const focusLens = (args && args.focus) ? ` Bias this scan toward: ${String(args.focus)}.` : '';

// ── PHASE 1 — PARALLEL SCANS (barrier — chairman needs both) ────────────────
phase('scans');
log('Dispatching spotter (Auctus) + bugatti (Alt.Ego) competitor scans in parallel.');

const [spotterBrief, bugattiBrief] = await parallel([
  () => agent(
    `Autonomous mode. Auctus competitive-intel scan, INTERNAL ONLY. Diff Sureflow / Sean Purvis ` +
      `(standing target) plus ${auctusPeer}: offers, pricing, packaging, positioning, distribution ` +
      `tactics. Sort findings into 3 buckets — (1) threat, (2) tactic-to-steal, (3) market signal. ` +
      `Read only PUBLIC surfaces (sites, public posts, pricing pages). NEVER contact, message, DM, ` +
      `or engage a competitor.${focusLens} Write your brief and return its path.`,
    { label: 'spotter-auctus-scan', phase: 'scans', agentType: 'spotter', schema: BRIEF }
  ),
  () => agent(
    `Autonomous mode. Alt.Ego competitive-intel scan, INTERNAL ONLY. Consumer-AI / persona / ` +
      `creator / gamified self-dev competitor scan for Alt.Ego${altegoPeer ? `, prioritizing ${altegoPeer}` : ''}. ` +
      `Surface (1) threats to the wedge and (2) tactics-to-steal (hooks, formats, onboarding, ` +
      `retention loops, distribution). Read only PUBLIC surfaces. NEVER contact or engage a ` +
      `competitor.${focusLens} Write your brief and return its path.`,
    { label: 'bugatti-altego-scan', phase: 'scans', agentType: 'bugatti', schema: BRIEF }
  ),
]);

const spotterPath = spotterBrief && spotterBrief.brief_path;
const bugattiPath = bugattiBrief && bugattiBrief.brief_path;
log(`Scans landed. Auctus: ${spotterPath} | Alt.Ego: ${bugattiPath}`);

// ── PHASE 2 — CHAIRMAN SYNTHESIS (single call -> respects $2 sub-budget) ─────
phase('synthesis');
log('Handing both fresh briefs to chairman for a combined gap-to-ramp read.');

const chairman = await agent(
  `Read compass.md plus BOTH north-star ramps: Auctus = qualified discovery calls/week ` +
    `(areas/auctus/lambo/ KPI board); Alt.Ego = content reach/week (areas/alt-ego/ reach log). ` +
    `Then read the TWO fresh competitor briefs in full — Auctus: ${spotterPath} ; Alt.Ego: ${bugattiPath}. ` +
    `Produce ONE combined gap-to-ramp read. For EACH business state: the single biggest competitive ` +
    `delta vs. where we are on the ramp, and the ONE fleet steer to close it THIS week (Auctus fleet ` +
    `= mercedes/bmw/aston/spotter + outbound; Alt.Ego fleet = bugatti/ferrari/midas/pagani). ` +
    `INTERNAL ONLY — draft a recommendation; do NOT trigger outbound, post, or send. Do NOT edit ` +
    `compass.md, memory.md, or anything under decisions/. Write your read and return its path.`,
  { label: 'chairman-combined-read', phase: 'synthesis', agentType: 'chairman', schema: BRIEF }
);

const readPath = chairman && chairman.brief_path;
log(`Combined gap-to-ramp read ready: ${readPath}`);

return {
  workflow: 'competitive-intel-sweep',
  internal_only: true,
  spotterBrief: spotterPath,
  bugattiBrief: bugattiPath,
  read: readPath,
};
