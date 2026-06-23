/**
 * deal-deep-dive.js — JARVIS Workflow
 * ------------------------------------------------------------------
 * Named-target deep deal / research workflow.
 *
 * Given a specific company or person, this runs PARALLEL deep research
 * (mercedes for the company/industry + Auctus-fit angle, ford for general
 * background/decision-makers), then has dyno VERIFY + SYNTHESIZE the two
 * briefs into a single account dossier and DRAFT a first-touch outreach
 * angle (email + LinkedIn note). This is the deep companion to /deep and
 * /dispatch, but scoped to one named target with an outbound angle attached.
 * Use it for ad-hoc Auctus deals or M&A-style target work.
 *
 * Agents chained: mercedes, ford  (parallel research)  ->  dyno (synthesis + draft)
 * Phases: parallel deep research -> verify + synthesize dossier -> draft first-touch (DRAFT-ONLY)
 *
 * DRAFT-ONLY GUARANTEE:
 *   dyno here ONLY drafts the first-touch. No channel agent (cruise/apex/
 *   spark/extro) is invoked, nothing is sent or posted, and no browser is
 *   driven. The LinkedIn note is explicitly marked "manual send only, never
 *   headless" — LinkedIn automation is account-ban risk and stays interactive.
 *
 * INVOCATION (via the Workflow tool):
 *   Workflow({
 *     name: 'deal-deep-dive',
 *     args: {
 *       target: 'Acme Logistics',                       // required
 *       context: 'Warm intro via the Acquisition Network deal list; ops-heavy mid-market'  // optional
 *     }
 *   })
 *
 * Returns: the path to dyno's synthesized account-dossier brief.
 * ------------------------------------------------------------------
 */

export const meta = {
  name: 'deal-deep-dive',
  description: 'Deep dive on a named company/person -> dossier + draft-only outreach angle',
  args: {
    target: {
      type: 'string',
      required: true,
      description: 'Company or person name'
    },
    context: {
      type: 'string',
      required: false,
      description: 'Why this target / what Kenneth wants'
    }
  },
  phases: [
    'parallel deep research (mercedes + ford)',
    'verify + synthesize dossier (dyno)',
    'draft first-touch — draft-only (dyno)'
  ]
};

export default async function (ctx) {
  // ---- Guard ---------------------------------------------------------
  if (!ctx.args.target) {
    throw new Error('deal-deep-dive: args.target is required (the named company or person to dig into).');
  }

  const target = ctx.args.target;
  const extra = ctx.args.context || '';

  log(`deal-deep-dive: starting deep dive on "${target}".`);

  // ====================================================================
  // PHASE 1 — Parallel deep research (true barrier: both must land
  // before dyno can verify/synthesize, so parallel() is correct here).
  // ====================================================================
  phase('parallel deep research');

  const [mercedes, ford] = await parallel([
    agent(
      `Autonomous mode. Deep-dive ${target} for Auctus: their industry, ops/AI gaps, where Auctus could plug in. ${extra}. Write your brief.`,
      {
        label: 'mercedes-company-angle',
        phase: 'parallel deep research',
        agentType: 'mercedes',
        engine: 'claude'
      }
    ),
    agent(
      `Personal research mode. Background dossier on ${target}: who they are, recent moves, public signals, decision-makers. Cited. Write your brief to JARVIS/wiki/raw/agents/ford/.`,
      {
        label: 'ford-background',
        phase: 'parallel deep research',
        agentType: 'ford',
        engine: 'claude'
      }
    )
  ]);

  log(`Phase 1 complete. mercedes brief: ${mercedes.brief_path} | ford brief: ${ford.brief_path}`);

  // ====================================================================
  // PHASE 2 — Verify + synthesize dossier, then DRAFT first-touch.
  // dyno reads BOTH briefs (mercedes via context_brief, ford passed as an
  // explicit "also Read:" path) and produces ONE account dossier + drafts.
  // DRAFT-ONLY: dyno drafts; it does not send, post, or drive a browser.
  // ====================================================================
  phase('verify + synthesize dossier + draft first-touch');

  const dossier = await agent(
    `Verify and synthesize the two ATTACHED briefs on ${target} into one account dossier: confirmed facts vs unverified, ICP fit, the real referral path if any, and the single best first-touch angle. Then DRAFT (do NOT send) a first-touch email + a LinkedIn note in Kenneth's voice — mark the LinkedIn note 'manual send only, never headless'. Also Read: ${ford.brief_path}. Write your brief.`,
    {
      label: 'dyno-dossier-and-draft',
      phase: 'verify + synthesize dossier + draft first-touch',
      agentType: 'dyno',
      engine: 'claude',
      context_brief: mercedes.brief_path
    }
  );

  log(`deal-deep-dive: dossier + draft-only first-touch complete -> ${dossier.brief_path}`);

  return dossier.brief_path;
}
