/**
 * auctus-outbound-pipeline  —  JARVIS Workflow-tool script
 * ------------------------------------------------------------------------
 * On-demand, full Auctus research -> draft-outbound pipeline in ONE verified
 * pass. Mirrors the staggered weekly cron+bus spine, but runs the whole thing
 * NOW so Kenneth doesn't have to wait for the spread-out weekly schedule.
 *
 * Flow (4 phases):
 *   1. research      mercedes  -> industry AI/ops gap brief
 *   2. source+copy   bmw + aston (PARALLEL off the same brief)
 *                      bmw   -> verified target list + named decision-makers
 *                      aston -> ops-buyer outreach hooks/angles (email + LI copy)
 *   3. verify+route  dyno     -> verify each lead, route to channels it clears
 *   4. channel-drafts cruise + apex + paddock + spark (PARALLEL, DRAFT-ONLY)
 *
 * Output: an approval-ready outreach queue (brief files under
 * JARVIS/wiki/raw/agents/<agent>/). Maximizes qualified-discovery-calls/week.
 *
 * ====================  CRITICAL CONSTRAINTS  ============================
 * DRAFT-ONLY, END TO END. This workflow NEVER calls a send/post/publish tool
 * and NEVER drives a browser. apex's LinkedIn output is a DRAFT for Kenneth to
 * send manually (no headless/scheduled LinkedIn — account-ban risk). spark only
 * drafts SMS for leads with LOGGED prior consent. Send authority lives at the
 * send verb, which this workflow never invokes. This is the manual "run it now"
 * path — it does NOT replace the cron registry or the agent_bus.py CHAINS.
 * ========================================================================
 *
 * INVOCATION:
 *   Workflow({ name: 'auctus-outbound-pipeline' })
 *   Workflow({ name: 'auctus-outbound-pipeline', args: { industry: 'commercial HVAC' } })
 * If `industry` is omitted, mercedes picks the industry-of-the-week itself.
 */

export const meta = {
  name: 'auctus-outbound-pipeline',
  description: 'Full Auctus sourced-lead -> channel-draft pipeline, draft-only',
  phases: [
    { title: 'research', detail: 'mercedes — industry AI/ops gap brief' },
    { title: 'source+copy', detail: 'bmw target list + aston outreach copy (parallel)' },
    { title: 'verify+route', detail: 'dyno verifies + routes each lead' },
    { title: 'channel-drafts', detail: 'cruise/apex/paddock/spark draft per channel' },
  ],
};

// Every JARVIS agent writes a brief and returns its path; this schema forces
// that path back so the next phase can hand it forward as context.
const BRIEF = {
  type: 'object',
  properties: {
    brief_path: { type: 'string', description: 'repo-relative path to the brief this agent wrote' },
    summary: { type: 'string', description: 'one-line summary of what was produced' },
  },
  required: ['brief_path', 'summary'],
};

const industry = (args && args.industry) || 'the industry of the week';

// ── PHASE 1 — RESEARCH (mercedes) ───────────────────────────────────────────
phase('research');
log(`Phase 1: mercedes researching ${industry}`);

const research = await agent(
  `Autonomous mode. Surface the highest-leverage AI/ops gaps in ${industry} for Auctus. ` +
    `Write your brief to JARVIS/wiki/raw/agents/mercedes/ and return its repo-relative path.`,
  { label: 'mercedes-industry-brief', phase: 'research', agentType: 'mercedes', schema: BRIEF }
);
log(`Mercedes brief: ${research.brief_path}`);

// ── PHASE 2 — SOURCE + COPY (bmw || aston) ──────────────────────────────────
// True barrier: both read the Mercedes brief; dyno needs the lead list before it routes.
phase('source+copy');
log('Phase 2: bmw (sourcing) + aston (copy) in parallel off the Mercedes brief');

const [leads, hooks] = await parallel([
  () => agent(
    `Autonomous mode. Read the Mercedes brief at ${research.brief_path}. From it, build a ` +
      `target list + named decision-makers (ICP, role, email pattern, social handle, referral ` +
      `path, phone if public). Verify before you write a row — never pad or fabricate a contact. ` +
      `Write your brief and return its path.`,
    { label: 'bmw-target-list', phase: 'source+copy', agentType: 'bmw', schema: BRIEF }
  ),
  () => agent(
    `Autonomous mode. Read the Mercedes brief at ${research.brief_path}. Draft ops-buyer outreach ` +
      `hooks/angles (email + LinkedIn copy) for ops-heavy small/mid-market execs. NEVER auto-send, ` +
      `never headless LinkedIn. Write your brief and return its path.`,
    { label: 'aston-hooks', phase: 'source+copy', agentType: 'aston', schema: BRIEF }
  ),
]);
log(`BMW leads: ${leads && leads.brief_path} | Aston hooks: ${hooks && hooks.brief_path}`);

// ── PHASE 3 — VERIFY + ROUTE (dyno) ─────────────────────────────────────────
phase('verify+route');
log('Phase 3: dyno verifying + routing the BMW batch');

const routing = await agent(
  `Read the BMW lead batch at ${leads && leads.brief_path}. Verify each lead (ICP fit, email ` +
    `deliverability, social-identity match, referral path real, phone valid, DNC + SMS consent) ` +
    `and route each cleared lead to the channels it clears. Write a routing record and return its ` +
    `path. NEVER send outreach yourself.`,
  { label: 'dyno-routing', phase: 'verify+route', agentType: 'dyno', schema: BRIEF }
);
log(`Dyno routing record: ${routing.brief_path}`);

// ── PHASE 4 — CHANNEL DRAFTS (cruise || apex || paddock || spark) ────────────
// Each reads the dyno routing record; cruise+apex also read aston's hooks.
// EVERY channel is DRAFT-ONLY. apex = manual-send LinkedIn draft (no browser).
// spark = consent-gated SMS only.
phase('channel-drafts');
log('Phase 4: cruise + apex + paddock + spark drafting per-channel (draft-only)');

const hooksPath = hooks && hooks.brief_path;
const routePath = routing.brief_path;

const channels = await parallel([
  () => agent(
    `Read the dyno routing record at ${routePath} and the tested hooks at ${hooksPath}. Draft ` +
      `cold-email sequences for the cleared, email-routed leads. Draft only — NEVER auto-send. ` +
      `Write your brief and return its path.`,
    { label: 'cruise-email', phase: 'channel-drafts', agentType: 'cruise', schema: BRIEF }
  ),
  () => agent(
    `Read the dyno routing record at ${routePath} and the tested hooks at ${hooksPath}. Draft ` +
      `LinkedIn connection requests + first-touch DMs for the cleared, social-routed leads. NEVER ` +
      `auto-send, NEVER headless LinkedIn — this is a DRAFT for Kenneth to send MANUALLY from ` +
      `LinkedIn. Write your brief and return its path.`,
    { label: 'apex-linkedin', phase: 'channel-drafts', agentType: 'apex', schema: BRIEF }
  ),
  () => agent(
    `Read the dyno routing record at ${routePath}. Draft ask-for-intro / referral messages for ` +
      `the cleared, referral-routed leads (a real mutual must exist — never fabricate a ` +
      `relationship). Draft only — NEVER auto-send. Write your brief and return its path.`,
    { label: 'paddock-intros', phase: 'channel-drafts', agentType: 'paddock', schema: BRIEF }
  ),
  () => agent(
    `Read the dyno routing record at ${routePath}. Draft SMS messages ONLY for leads with logged ` +
      `prior SMS consent (skip anyone without consent or on the DNC list). Draft only — NEVER ` +
      `auto-send. Write your brief and return its path.`,
    { label: 'spark-sms', phase: 'channel-drafts', agentType: 'spark', schema: BRIEF }
  ),
]);

const [cruiseDraft, apexDraft, paddockDraft, sparkDraft] = channels;

log('Pipeline complete — approval-ready outreach queue assembled (draft-only).');

return {
  workflow: 'auctus-outbound-pipeline',
  industry,
  draft_only: true,
  research_brief: research.brief_path,
  leads_brief: leads && leads.brief_path,
  hooks_brief: hooksPath,
  routing_brief: routePath,
  channel_drafts: {
    cruise_email: cruiseDraft && cruiseDraft.brief_path,
    apex_linkedin: apexDraft && apexDraft.brief_path, // manual-send draft only
    paddock_referral: paddockDraft && paddockDraft.brief_path,
    spark_sms: sparkDraft && sparkDraft.brief_path, // consent-gated
  },
};
