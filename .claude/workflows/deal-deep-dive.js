/**
 * deal-deep-dive  —  JARVIS Workflow-tool script
 * ------------------------------------------------------------------
 * Named-target deep deal / research workflow. Given a specific company or
 * person, runs PARALLEL deep research (mercedes for the company/industry +
 * Auctus-fit angle, ford for general background/decision-makers), then has dyno
 * VERIFY + SYNTHESIZE the two briefs into a single account dossier and DRAFT a
 * first-touch outreach angle (email + LinkedIn note). The deep companion to
 * /deep and /dispatch, scoped to one named target with an outbound angle.
 *
 * DRAFT-ONLY: dyno here ONLY drafts the first-touch. No channel agent is
 * invoked, nothing is sent or posted, no browser is driven. The LinkedIn note is
 * explicitly marked "manual send only, never headless" — LinkedIn automation is
 * account-ban risk and stays interactive.
 *
 * INVOCATION:
 *   Workflow({ name: 'deal-deep-dive', args: {
 *     target: 'Acme Logistics',                       // required
 *     context: 'Warm intro via the Acquisition Network deal list; ops-heavy mid-market'  // optional
 *   }})
 */

export const meta = {
  name: 'deal-deep-dive',
  description: 'Deep dive on a named company/person -> dossier + draft-only outreach angle',
  phases: [
    { title: 'research', detail: 'mercedes + ford deep research in parallel' },
    { title: 'dossier', detail: 'dyno verifies, synthesizes, drafts first-touch (draft-only)' },
  ],
};

const BRIEF = {
  type: 'object',
  properties: {
    brief_path: { type: 'string', description: 'repo-relative path to the brief this agent wrote' },
    summary: { type: 'string', description: 'one-line summary' },
  },
  required: ['brief_path', 'summary'],
};

const target = args && args.target;
if (!target) {
  throw new Error('deal-deep-dive: args.target is required (the named company or person to dig into).');
}
const extra = (args && args.context) || '';
log(`deal-deep-dive: starting deep dive on "${target}".`);

// ── PHASE 1 — PARALLEL DEEP RESEARCH (barrier — dyno needs both) ─────────────
phase('research');

const [mercedes, ford] = await parallel([
  () => agent(
    `Autonomous mode. Deep-dive ${target} for Auctus: their industry, ops/AI gaps, and where ` +
      `Auctus could plug in. ${extra}. Write your brief and return its path.`,
    { label: 'mercedes-company-angle', phase: 'research', agentType: 'mercedes', schema: BRIEF }
  ),
  () => agent(
    `Personal research mode. Background dossier on ${target}: who they are, recent moves, public ` +
      `signals, decision-makers. Cited. Write your brief to JARVIS/wiki/raw/agents/ford/ and return ` +
      `its path.`,
    { label: 'ford-background', phase: 'research', agentType: 'ford', schema: BRIEF }
  ),
]);
log(`Phase 1 complete. mercedes: ${mercedes && mercedes.brief_path} | ford: ${ford && ford.brief_path}`);

// ── PHASE 2 — VERIFY + SYNTHESIZE + DRAFT (dyno, draft-only) ─────────────────
phase('dossier');

const dossier = await agent(
  `Read the two briefs on ${target} in full — mercedes: ${mercedes && mercedes.brief_path} ; ford: ` +
    `${ford && ford.brief_path}. Verify and synthesize them into one account dossier: confirmed facts ` +
    `vs unverified, ICP fit, the real referral path if any, and the single best first-touch angle. ` +
    `Then DRAFT (do NOT send) a first-touch email + a LinkedIn note in Kenneth's voice — mark the ` +
    `LinkedIn note 'manual send only, never headless'. Write your brief and return its path.`,
  { label: 'dyno-dossier-and-draft', phase: 'dossier', agentType: 'dyno', schema: BRIEF }
);
log(`deal-deep-dive: dossier + draft-only first-touch complete -> ${dossier && dossier.brief_path}`);

return {
  workflow: 'deal-deep-dive',
  target,
  draft_only: true,
  mercedes_brief: mercedes && mercedes.brief_path,
  ford_brief: ford && ford.brief_path,
  dossier_brief: dossier && dossier.brief_path,
};
