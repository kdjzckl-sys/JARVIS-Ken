/**
 * auctus-outbound-pipeline
 * ------------------------------------------------------------------------
 * On-demand, full Auctus research -> draft-outbound pipeline in ONE verified
 * pass. Mirrors the staggered weekly cron+bus spine, but runs the whole thing
 * NOW so Kenneth doesn't have to wait for the spread-out weekly schedule.
 *
 * Flow (4 phases):
 *   1. RESEARCH        mercedes  -> industry AI/ops gap brief
 *   2. SOURCE + COPY   bmw + aston (PARALLEL barrier off the same brief)
 *                        bmw   -> verified-ish target list + named DMs
 *                        aston -> ops-buyer outreach hooks/angles (email + LI copy)
 *   3. VERIFY + ROUTE  dyno     -> verify each lead, route to the channels it clears
 *   4. CHANNEL DRAFTS  cruise + apex + paddock + spark (PARALLEL)
 *                        cruise  -> cold-email sequences
 *                        apex    -> LinkedIn connection requests + first-touch DMs (DRAFT ONLY)
 *                        paddock -> ask-for-intro / referral messages
 *                        spark   -> SMS (ONLY where prior consent is logged)
 *
 * Output: a complete, approval-ready outreach queue (a set of brief files under
 * JARVIS/wiki/raw/agents/<agent>/). Maximizes qualified-discovery-calls/week.
 *
 * ====================  CRITICAL CONSTRAINTS  ============================
 * DRAFT-ONLY, END TO END. This workflow:
 *   - NEVER calls any send/post/publish tool.
 *   - NEVER drives a browser. apex's LinkedIn output is a DRAFT for Kenneth to
 *     send manually from LinkedIn himself (no headless / scheduled LinkedIn —
 *     account-ban risk). The workflow drafts; the human performs the social act.
 *   - spark only drafts SMS for leads with LOGGED prior consent (DNC + consent
 *     gate enforced upstream by dyno; spark must re-assert it).
 * Send authority lives at the send verb, which this workflow never invokes.
 * This is the manual "run the whole thing now" path — it does NOT replace the
 * cron registry (bin/agents/registry.ps1) or the agent_bus.py CHAINS.
 * ========================================================================
 *
 * INVOCATION (via the Workflow tool):
 *   Workflow({ name: 'auctus-outbound-pipeline' })
 *   Workflow({ name: 'auctus-outbound-pipeline', args: { industry: 'commercial HVAC' } })
 *
 * If `industry` is omitted, mercedes picks the industry-of-the-week itself.
 */

export const meta = {
  name: 'auctus-outbound-pipeline',
  description: 'Full Auctus sourced-lead -> channel-draft pipeline, draft-only',
  phases: ['research', 'source+copy', 'verify+route', 'channel-drafts'],
  args: {
    industry: {
      type: 'string',
      required: false,
      description: 'Override the industry-of-the-week; if omitted mercedes picks it',
    },
  },
};

export default async function (ctx) {
  const { agent, parallel, phase, log } = ctx;
  const industry = (ctx.args && ctx.args.industry) || 'the industry of the week';

  // ---------------------------------------------------------------------
  // PHASE 1 — RESEARCH (mercedes)
  // Surface the highest-leverage AI/ops gaps for Auctus in the target industry.
  // ---------------------------------------------------------------------
  await phase('research');
  log(`Phase 1: mercedes researching ${industry}`);

  const research = await agent(
    `Autonomous mode. Surface the highest-leverage AI/ops gaps in ${industry} ` +
      `for Auctus. Write your brief to JARVIS/wiki/raw/agents/mercedes/.`,
    {
      label: 'mercedes-industry-brief',
      phase: 'research',
      agentType: 'mercedes',
      engine: 'claude',
    }
  );
  const researchBriefPath = research.brief_path;
  log(`Mercedes brief: ${researchBriefPath}`);

  // ---------------------------------------------------------------------
  // PHASE 2 — SOURCE + COPY (bmw || aston)  [true barrier: both read the brief]
  //   bmw   -> target list + named decision-makers
  //   aston -> outreach hooks/angles (email + LinkedIn copy) -- DRAFT ONLY
  // ---------------------------------------------------------------------
  await phase('source+copy');
  log('Phase 2: bmw (sourcing) + aston (copy) in parallel off the Mercedes brief');

  const [leads, hooks] = await parallel([
    agent(
      `Autonomous mode. From the attached Mercedes brief build a target list + ` +
        `named decision-makers (ICP, role, email pattern, social handle, ` +
        `referral path, phone if public). Cap MaxTurns ~20. Write your brief.`,
      {
        label: 'bmw-target-list',
        phase: 'source+copy',
        agentType: 'bmw',
        engine: 'claude',
        context_brief: researchBriefPath,
      }
    ),
    agent(
      `Autonomous mode. From the attached Mercedes brief draft ops-buyer outreach ` +
        `hooks/angles (email + LinkedIn copy). NEVER auto-send, never headless ` +
        `LinkedIn. Write your brief.`,
      {
        label: 'aston-hooks',
        phase: 'source+copy',
        agentType: 'aston',
        engine: 'claude',
        context_brief: researchBriefPath,
      }
    ),
  ]);
  const leadsBriefPath = leads.brief_path;
  const hooksBriefPath = hooks.brief_path;
  log(`BMW leads: ${leadsBriefPath} | Aston hooks: ${hooksBriefPath}`);

  // ---------------------------------------------------------------------
  // PHASE 3 — VERIFY + ROUTE (dyno)
  // Verify each lead and route each cleared lead to the channels it clears.
  // dyno is the routing gate; it NEVER sends outreach itself.
  // ---------------------------------------------------------------------
  await phase('verify+route');
  log('Phase 3: dyno verifying + routing the BMW batch');

  const routing = await agent(
    'Verify each lead in the attached BMW batch (ICP fit, email deliverability, ' +
      'social-identity match, referral path real, phone valid, DNC + SMS consent) ' +
      'and route each cleared lead to the channels it clears. Write a routing ' +
      'record. NEVER send outreach yourself.',
    {
      label: 'dyno-routing',
      phase: 'verify+route',
      agentType: 'dyno',
      engine: 'claude',
      context_brief: leadsBriefPath,
    }
  );
  const routingBriefPath = routing.brief_path;
  log(`Dyno routing record: ${routingBriefPath}`);

  // ---------------------------------------------------------------------
  // PHASE 4 — CHANNEL DRAFTS (cruise || apex || paddock || spark) [parallel]
  // Each drafter reads the Dyno routing record; cruise+apex also get Aston's
  // tested hooks so the copy is grounded. Task strings mirror agent_bus.py
  // _CHAINS['dyno']. EVERY channel is DRAFT-ONLY. apex = manual-send LinkedIn
  // draft (no browser, no headless). spark = consent-gated SMS only.
  // ---------------------------------------------------------------------
  await phase('channel-drafts');
  log('Phase 4: cruise + apex + paddock + spark drafting per-channel (draft-only)');

  const [cruiseDraft, apexDraft, paddockDraft, sparkDraft] = await parallel([
    agent(
      'Draft cold-email sequences for the cleared, email-routed leads in the ' +
        'attached Dyno routing record. Use the tested hooks/angles from the ' +
        'attached Aston copy brief. Draft only — NEVER auto-send. Write your brief.',
      {
        label: 'cruise-email-sequences',
        phase: 'channel-drafts',
        agentType: 'cruise',
        engine: 'claude',
        context_brief: routingBriefPath,
        extra_briefs: [hooksBriefPath],
      }
    ),
    agent(
      'Draft LinkedIn connection requests + first-touch DMs for the cleared, ' +
        'social-routed leads in the attached Dyno routing record. Use the tested ' +
        'hooks from the attached Aston copy brief. NEVER auto-send, never headless ' +
        'LinkedIn — this is a DRAFT for Kenneth to send manually from LinkedIn. ' +
        'Write your brief.',
      {
        label: 'apex-linkedin-drafts',
        phase: 'channel-drafts',
        agentType: 'apex',
        engine: 'claude',
        interactive: true, // social action is manual; workflow never drives the browser
        context_brief: routingBriefPath,
        extra_briefs: [hooksBriefPath],
      }
    ),
    agent(
      'Draft ask-for-intro / referral messages for the cleared, referral-routed ' +
        'leads in the attached Dyno routing record. Draft only — NEVER auto-send. ' +
        'Write your brief.',
      {
        label: 'paddock-intro-asks',
        phase: 'channel-drafts',
        agentType: 'paddock',
        engine: 'claude',
        context_brief: routingBriefPath,
      }
    ),
    agent(
      'Draft SMS messages ONLY for leads in the attached Dyno routing record that ' +
        'have logged prior SMS consent (skip anyone without consent or on the DNC ' +
        'list). Draft only — NEVER auto-send. Write your brief.',
      {
        label: 'spark-sms-drafts',
        phase: 'channel-drafts',
        agentType: 'spark',
        engine: 'claude',
        context_brief: routingBriefPath,
      }
    ),
  ]);

  // ---------------------------------------------------------------------
  // SUMMARY — every brief_path produced, approval-ready queue.
  // ---------------------------------------------------------------------
  const summary = {
    workflow: 'auctus-outbound-pipeline',
    industry,
    draft_only: true,
    research_brief: researchBriefPath,
    leads_brief: leadsBriefPath,
    hooks_brief: hooksBriefPath,
    routing_brief: routingBriefPath,
    channel_drafts: {
      cruise_email: cruiseDraft.brief_path,
      apex_linkedin: apexDraft.brief_path, // manual-send draft only
      paddock_referral: paddockDraft.brief_path,
      spark_sms: sparkDraft.brief_path, // consent-gated
    },
  };

  log('Pipeline complete — approval-ready outreach queue assembled (draft-only).');
  return summary;
}
