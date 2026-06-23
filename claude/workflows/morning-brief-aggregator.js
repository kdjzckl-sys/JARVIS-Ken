/**
 * morning-brief-aggregator
 * ------------------------------------------------------------------
 * Roll up every overnight agent brief into ONE ranked morning digest so
 * Kenneth reads a single synthesized note instead of N scattered briefs.
 * Keeps the main thread clean (CLAUDE.md rules 3/4) and surfaces what
 * actually changed across the fleet overnight, ranked by north-star
 * relevance (Auctus: qualified calls/week; Alt.Ego: content reach/week).
 *
 * SHAPE
 *   - Single synthesis dispatch, NOT a fan-out. Chairman is the executive
 *     synthesizer; engine:'claude' so it has Read/Bash to enumerate the
 *     brief files itself.
 *   - Phases: collect overnight briefs -> synthesize digest.
 *
 * INVOCATION
 *   Workflow({ name: 'morning-brief-aggregator' })
 *   Workflow({ name: 'morning-brief-aggregator', args: { since_hours: 24 } })
 *
 * ARGS
 *   since_hours  number  (optional, default 18)  Look-back window, in hours,
 *                        for which briefs count as "fresh / overnight".
 *
 * OUTPUT
 *   Returns the path to the written digest:
 *     JARVIS/wiki/raw/agents/chairman/morning-digest-<date>.md
 *   and appends a one-line pointer to inbox.md.
 *
 * COST / CAPS
 *   - Single agent call. Read-only synthesis: enumerates + reads briefs,
 *     writes ONE digest + one inbox pointer. Does NOT re-dispatch agents.
 *   - Fits under chairman's $2 sub-budget if run instead of / alongside the
 *     daily steer. If run SEPARATELY from the daily, it draws the shared $30
 *     pool unless given chairman's $2 carve-out in the cron registry.
 *
 * DRAFT-ONLY / HARD RULES
 *   - Internal note only. No send/post/auto-publish anywhere.
 *   - Never edits compass.md / memory.md / decisions/.
 *   - Never re-dispatches any downstream agent (read-only synthesis pass).
 *
 * cron_additions (for a future 06:00 wake-up; register via bin/agents/install-cron.ps1):
 *   Intended to be invoked by /morning, or by a 06:00 daily task that runs
 *   AFTER the overnight fleet (mercedes/bmw/aston/bugatti/ferrari/midas/
 *   pagani/ford/kenny/vision/spotter + outbound drafts) has landed its briefs.
 *   If added as its own cron entry, carve out chairman's $2 sub-budget so it
 *   does not eat the shared $30 daily pool.
 */

export const meta = {
  name: 'morning-brief-aggregator',
  description: 'Roll up overnight agent briefs into one ranked digest',
  phases: ['collect overnight briefs', 'synthesize digest'],
  args: {
    since_hours: {
      type: 'number',
      required: false,
      default: 18,
      description: 'Look-back window (hours) for fresh overnight briefs',
    },
  },
};

export default async function ({ agent, phase, log, args }) {
  const sinceHours = (args && args.since_hours) || 18;

  log(`morning-brief-aggregator: collecting briefs from the last ${sinceHours}h`);

  phase('collect overnight briefs');
  phase('synthesize digest');

  const result = await agent(
    `Morning aggregator mode (read-only synthesis, NOT the daily steer).

Enumerate every brief .md file under JARVIS/wiki/raw/agents/*/ that was modified in the last ${sinceHours} hours. Use Bash/glob to find them, e.g.:
  find JARVIS/wiki/raw/agents -type f -name '*.md' -mmin -${sinceHours * 60}
Cover these agent folders: mercedes, bmw, aston, bugatti, ferrari, midas, pagani, ford, kenny, vision, spotter, dyno, cruise, apex, paddock, spark.

For each fresh brief, READ it and extract the 1-2 highest-signal deltas (what actually changed or what is newly actionable). Skip stale or empty files. Do not invent content for agents that produced nothing — just omit them.

Produce ONE digest, sectioned by business:
  ## Auctus            (research/outbound — rank by: qualified calls/week)
  ## Alt.Ego           (content/build — rank by: content reach/week)
  ## Personal + Markets (ford / kenny / vision)
Each item is ONE line. Within each section, rank by north-star relevance (the metric named for that section). Lead with the items that move the north-star most.

End with a 3-line section:
  ## What needs Kenneth today
  - <up to 3 lines, only things that require Kenneth's decision or action today>

WRITE the digest to JARVIS/wiki/raw/agents/chairman/morning-digest-<date>.md (use the date already present in JARVIS/journal/daily as today's date; do NOT call Date.now() or new Date() — read the latest daily-note filename instead, format YYYY-MM-DD). Then append exactly ONE line to inbox.md pointing at the digest, e.g.:
  - [morning-digest] JARVIS/wiki/raw/agents/chairman/morning-digest-<date>.md — overnight fleet rollup

HARD RULES:
  - Internal only. No send / post / publish. Draft-only.
  - Do NOT edit compass.md, memory.md, or anything under decisions/.
  - Do NOT re-dispatch, escalate, or trigger any other agent. This is a pure read-and-synthesize pass.
  - This is the aggregator, NOT the daily steer — do not overwrite or duplicate the daily Chairman read.

Return the absolute/repo-relative path to the digest file you wrote.`,
    {
      label: 'synthesize-morning-digest',
      phase: 'synthesize digest',
      agentType: 'chairman',
      engine: 'claude',
    }
  );

  log('morning-brief-aggregator: digest synthesized');

  return {
    digest_path: (result && (result.digest_path || result.path || result.output)) || result,
    since_hours: sinceHours,
    note:
      'Read-only synthesis. One digest written to wiki/raw/agents/chairman/ + one inbox pointer. ' +
      'No agents re-dispatched; nothing sent. If run as its own cron, carve out chairman\'s $2 sub-budget.',
  };
}
