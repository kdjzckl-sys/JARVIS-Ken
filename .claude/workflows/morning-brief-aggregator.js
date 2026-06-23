/**
 * morning-brief-aggregator  —  JARVIS Workflow-tool script
 * ------------------------------------------------------------------
 * Roll up every overnight agent brief into ONE ranked morning digest so Kenneth
 * reads a single synthesized note instead of N scattered briefs. Keeps the main
 * thread clean (CLAUDE.md rules 3/4) and surfaces what actually changed across
 * the fleet overnight, ranked by north-star relevance (Auctus: qualified
 * calls/week; Alt.Ego: content reach/week).
 *
 * SHAPE: a single chairman synthesis dispatch (NOT a fan-out). The chairman
 * subagent has Read/Bash to enumerate the brief files itself, reads them, and
 * writes one digest + one inbox pointer. It does NOT re-dispatch any agent.
 *
 * INVOCATION:
 *   Workflow({ name: 'morning-brief-aggregator' })
 *   Workflow({ name: 'morning-brief-aggregator', args: { since_hours: 24 } })
 *
 * OUTPUT: path to JARVIS/wiki/raw/agents/chairman/morning-digest-<date>.md,
 *   plus a one-line pointer appended to inbox.md.
 *
 * DRAFT-ONLY / HARD RULES: internal note only; no send/post/publish; never edits
 *   compass.md / memory.md / decisions/; never re-dispatches a downstream agent.
 *
 * Intended for /morning or a 06:00 daily task that runs AFTER the overnight fleet
 * has landed its briefs. If cron-registered separately, carve out chairman's $2
 * sub-budget so it does not eat the shared $30 daily pool.
 */

export const meta = {
  name: 'morning-brief-aggregator',
  description: 'Roll up overnight agent briefs into one ranked digest',
  phases: [{ title: 'synthesize', detail: 'chairman enumerates + reads + writes one digest' }],
};

const DIGEST = {
  type: 'object',
  properties: {
    digest_path: { type: 'string', description: 'repo-relative path to the digest written' },
    briefs_rolled: { type: 'number', description: 'how many fresh briefs were folded in' },
  },
  required: ['digest_path'],
};

const sinceHours = (args && args.since_hours) || 18;
const sinceMinutes = sinceHours * 60;
log(`morning-brief-aggregator: collecting briefs from the last ${sinceHours}h`);

phase('synthesize');

const result = await agent(
  `Morning aggregator mode (read-only synthesis, NOT the daily steer).

Enumerate every brief .md under JARVIS/wiki/raw/agents/*/ modified in the last ${sinceHours} hours. Use Bash, e.g.:
  find JARVIS/wiki/raw/agents -type f -name '*.md' -mmin -${sinceMinutes}
Cover these folders: mercedes, bmw, aston, bugatti, ferrari, midas, pagani, ford, kenny, vision, spotter, dyno, cruise, apex, paddock, spark.

For each fresh brief, READ it and extract the 1-2 highest-signal deltas (what changed or is newly actionable). Skip stale/empty files. Do NOT invent content for agents that produced nothing — omit them.

Produce ONE digest, sectioned by business:
  ## Auctus             (research/outbound — rank by: qualified calls/week)
  ## Alt.Ego            (content/build — rank by: content reach/week)
  ## Personal + Markets (ford / kenny / vision)
Each item is ONE line; within each section rank by the named north-star, leading with what moves it most.
End with:
  ## What needs Kenneth today
  - <up to 3 lines, only things that need Kenneth's decision or action today>

WRITE the digest to JARVIS/wiki/raw/agents/chairman/morning-digest-<date>.md (use today's date as YYYY-MM-DD — get it from \`date +%F\` or the latest filename in JARVIS/journal/daily). Then append exactly ONE line to inbox.md pointing at it, e.g.:
  - [morning-digest] JARVIS/wiki/raw/agents/chairman/morning-digest-<date>.md — overnight fleet rollup

HARD RULES: internal only, no send/post/publish, draft-only. Do NOT edit compass.md, memory.md, or anything under decisions/. Do NOT re-dispatch, escalate, or trigger any agent. This is the aggregator, NOT the daily steer — do not overwrite or duplicate the daily Chairman read.

Return digest_path (the repo-relative path you wrote) and briefs_rolled (count of fresh briefs folded in).`,
  { label: 'synthesize-morning-digest', phase: 'synthesize', agentType: 'chairman', schema: DIGEST }
);

log(`morning-brief-aggregator: digest at ${result && result.digest_path}`);

return {
  workflow: 'morning-brief-aggregator',
  since_hours: sinceHours,
  digest_path: result && result.digest_path,
  briefs_rolled: result && result.briefs_rolled,
  note: 'Read-only synthesis. One digest + one inbox pointer. No agents re-dispatched; nothing sent.',
};
