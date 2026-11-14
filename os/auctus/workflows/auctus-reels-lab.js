/**
 * auctus-reels-lab  (TORQUE / auctus OS)  Workflow-tool script
 * ----------------------------------------------------------------------------
 * Kenneth, 2026-11-13: "I want the marketing agents to study, reverse engineer, test, create saas videos on
 * instragram reels its suppose to draw them in, create a workflow around this".
 *
 * Loop:  STUDY (what makes SaaS / B2B reels pull) -> REVERSE-ENGINEER (pattern library)
 *        -> CREATE (Auctus reel scripts + shot lists on the best patterns) -> QA (claims, voice, rules)
 *        ... TORQUE renders the passing specs (bin/auctus/reels/reel.py); Kenneth approves, posts by hand, fills results.csv ...
 *        -> LEARN (score each pattern on real results, pick the next champion/challengers)
 *
 * Front door + rules: os/auctus/content/reels-lab/README.md. Every file this writes is under that folder.
 *
 * HARD RULES (in every prompt):
 *   - Draft-only. Nothing posts, schedules or DMs. Kenneth posts each reel by hand and logs it.
 *   - Study is logged-out public reading only. No IG login, no scraping behind a login wall, no automated
 *     IG actions (account risk, same as LinkedIn). A 403/429 is a "no": skip it, never route around it.
 *   - No invented numbers. Every view count, stat or claim is quoted as displayed, with URL and date.
 *   - Real product UI only (Keel, lead engine, diagnostics), demo data labeled as demo. No invented UI.
 *   - Voice: real people talking (house "host" voice), nothing that reads like AI. Faceless by default.
 *
 * INVOCATION (Kenneth opts in; needs >=1.5 GB free RAM for agent launches):
 *   Workflow({ scriptPath: 'os/auctus/workflows/auctus-reels-lab.js' })                       // full: study -> create
 *   Workflow({ scriptPath: 'os/auctus/workflows/auctus-reels-lab.js', args: { count: 3 } })   // reels per batch
 *   Workflow({ scriptPath: 'os/auctus/workflows/auctus-reels-lab.js', args: { mode: 'learn' } })  // after posting
 *   Workflow({ scriptPath: 'os/auctus/workflows/auctus-reels-lab.js', args: { mode: 'create' } }) // skip study, reuse library
 */

export const meta = {
  name: 'auctus-reels-lab',
  description: 'Study, reverse-engineer, create and learn from Auctus SaaS Instagram Reels (draft-only, Kenneth posts)',
  phases: [
    { title: 'Study', detail: 'spotter + aston read what makes SaaS / B2B reels pull, logged-out only' },
    { title: 'Reverse', detail: 'aston turns findings into pattern-library entries' },
    { title: 'Create', detail: 'aston writes reel scripts and shot lists on the best patterns' },
    { title: 'QA', detail: 'rolls checks claims, voice and rules; fails go back once' },
    { title: 'Learn', detail: 'aston scores posted reels from results.csv and sets the next batch' },
  ],
};

const LAB = 'os/auctus/content/reels-lab';
const mode = (args && args.mode) || 'full';
const count = Math.max(1, Math.min(6, Number((args && args.count) || 3)));
const day = new Date().toISOString().slice(0, 10);
const RUN = `${LAB}/runs/${day}`;

const RULES =
  `HARD RULES. Draft-only: nothing posts, schedules or DMs; Kenneth posts by hand. ` +
  `Study is logged-out public reading only (web pages, public profile/reel pages, articles, transcripts); ` +
  `no Instagram login, nothing behind a login wall, no automated Instagram actions. A 403/429 means skip it, never retry another way. ` +
  `No invented numbers: quote every view count or stat exactly as displayed, with its URL and the date you read it; if a number is not visible, write "not visible". ` +
  `Auctus visuals are REAL product UI only (see ${LAB}/assets.md), demo data labeled as demo, no invented UI or metrics. ` +
  `Voice: how a real person talks, contractions and short lines, nothing that reads like AI; faceless by default. ` +
  `Read ${LAB}/README.md first. Write only under ${LAB}/.`;

const OUT = {
  type: 'object',
  properties: {
    path: { type: 'string', description: 'repo-relative path of the file you wrote' },
    summary: { type: 'string', description: 'two lines max: what you found or made' },
    count: { type: 'number', description: 'how many records / scripts the file holds' },
  },
  required: ['path', 'summary', 'count'],
};
const QA = {
  type: 'object',
  properties: {
    path: { type: 'string' },
    pass: { type: 'array', items: { type: 'string' }, description: 'reel ids that pass' },
    fail: { type: 'array', items: { type: 'object', properties: { id: { type: 'string' }, fix: { type: 'string' } }, required: ['id', 'fix'] } },
  },
  required: ['path', 'pass', 'fail'],
};

if (mode === 'full') {
  // ── STUDY: three angles in parallel ─────────────────────────────────────────
  phase('Study');
  const STREAMS = [
    ['competitors', 'spotter',
      `Study the Instagram Reels of agencies and consultancies that sell AI automation / AI ops to small and mid-size businesses ` +
      `(start from your own competitor list and Sean Purvis / Sureflow, then peers you can verify). For each account read the 10-20 most recent public reels you can see.`],
    ['saas', 'aston',
      `Study Instagram Reels from B2B SaaS companies and founders whose reels clearly outperform their own account average ` +
      `(an "outlier" = views well above that account's typical reel, judged only from numbers that are visible). Product demos, before/after workflows, founder explainers.`],
    ['buyer', 'aston',
      `Study what owners of small professional firms (title agencies, CPA firms, law firms, property managers, brokerages, trades) watch and share on Instagram about running the business: ` +
      `operations pain, admin time, hiring, AI tools. Find reels aimed at them that pull, and say what in the reel speaks to an owner, not a consumer.`],
  ];
  const study = await parallel(STREAMS.map(([key, type, task]) => () =>
    agent(`${task}\n\nFor every reel you keep, record: account, URL, date read, visible views/likes/comments (or "not visible"), ` +
      `length, the hook (exact first line or first on-screen text, and what happens in the first 1.5 s), the beat structure with rough timestamps, ` +
      `on-screen text style, audio (voice / music / trend), the CTA, and one line on WHY it works for this audience, tied to evidence. ` +
      `Keep 12-25 reels. Write them as a JSON array to ${RUN}/study-${key}.json and a short readable summary to ${RUN}/study-${key}.md. ${RULES}`,
      { label: `study:${key}`, phase: 'Study', agentType: type, schema: OUT })));
  log(`study: ${study.filter(Boolean).map(s => `${s.count} from ${s.path}`).join(' | ')}`);

  // ── REVERSE-ENGINEER: one library ───────────────────────────────────────────
  phase('Reverse');
  const lib = await agent(
    `Reverse-engineer the study files in ${RUN}/ (study-*.json) into the Auctus reel PATTERN LIBRARY at ${LAB}/patterns.json. ` +
    `Merge with what is already there; never delete a pattern that has results, only update it. A pattern is a reusable recipe: ` +
    `id, name, hook type and an example hook, beat structure with timings (for 15-45 s at 9:16), on-screen text rules, audio, CTA, ` +
    `best-fit Auctus product (Keel / lead engine / diagnostics), the evidence (which reels, how many, their visible numbers) and status ` +
    `("untested", or keep existing results). Rank untested patterns by strength of evidence for an OWNER audience, not consumer virality. ` +
    `Also write ${RUN}/patterns-update.md: what's new, what changed, the top 5 to test next and why. ${RULES}`,
    { label: 'reverse:library', phase: 'Reverse', agentType: 'aston', schema: OUT });
  log(`library: ${lib && lib.summary}`);
}

if (mode === 'full' || mode === 'create') {
  // ── CREATE: scripts on champion + challengers ───────────────────────────────
  phase('Create');
  const made = await agent(
    `Write ${count} Auctus Instagram Reel scripts from ${LAB}/patterns.json. Use the current champion pattern (highest scored with results) ` +
    `for 1 reel if one exists, and the top untested patterns for the rest, changing ONE thing per challenger (usually the hook) so results can be compared. ` +
    `Each reel: id (${day}-<slug>), pattern id, the hypothesis it tests and the one metric it targets, 9:16 at 15-45 s, ` +
    `a hook that lands in the first 1.5 s, a spoken voiceover written the way people talk (house "host" voice, AI, no face), ` +
    `a shot list that uses ONLY the real screens listed in ${LAB}/assets.md (name the exact file or capture for each shot), burned-in captions, ` +
    `the caption (short, plain, no hashtag walls, at most 3 hashtags), and the CTA: the free 20-minute call, "link's in the bio" ` +
    `(the bio is the only clickable link on Instagram; it is shared by every reel with utm_campaign=ig-reels, so per-reel attribution comes from Insights). ` +
    `Call hours if mentioned: weekday afternoons and Saturdays. No pricing in reels. Every spoken or on-screen claim needs a source line in a claim sheet. ` +
    `Write one file per reel to ${RUN}/reels/<id>.md (script, hypothesis, claim sheet) AND a render spec ${LAB}/specs/<id>.json in the exact ` +
    `format of bin/auctus/reels/README.md (scenes with vo text; shots with a real src from ${LAB}/screens/ plus a crop or a report anchor; ` +
    `headlines of 7 words or fewer; an end card; caption; claims). Validate every spec with ` +
    `"py -3.14 bin/auctus/reels/reel.py ${LAB}/specs/<id>.json validate" and fix every ERROR. Do NOT run the vo, check, frames or build stages: ` +
    `TORQUE renders. List the spec paths in ${RUN}/render-queue.json. ${RULES}`,
    { label: 'create:scripts', phase: 'Create', agentType: 'aston', schema: OUT });
  log(`created: ${made && made.summary}`);

  // ── QA: skeptical pass, one fix round ──────────────────────────────────────
  phase('QA');
  const qaPrompt = (extra) =>
    `QA the reel scripts in ${RUN}/reels/. Check each one against: (1) every claim and number has a real source and nothing is invented; ` +
    `(2) every shot names a real file from ${LAB}/assets.md, with no invented UI, and its spec in ${LAB}/specs/ passes the validate command;(3) the voiceover sounds like a person talking and nothing reads like AI ` +
    `(run python bin/outbound/human_voice.py on the caption text if useful); (4) the hook lands in the first 1.5 s; (5) the CTA and UTM are right and there is no pricing; ` +
    `(6) it would make the owner of a small professional firm stop scrolling, judged as that owner, not as a marketer. ` +
    `Write ${RUN}/qa.md with pass/fail per reel and the exact fix for each fail. ${extra} ${RULES}`;
  let qa = await agent(qaPrompt(''), { label: 'qa:round1', phase: 'QA', agentType: 'rolls', schema: QA });
  if (qa && qa.fail && qa.fail.length) {
    await agent(`Apply these QA fixes to the reel files in ${RUN}/reels/ and to the matching specs in ${LAB}/specs/ (re-validate them): ` +
      JSON.stringify(qa.fail) + ` ${RULES}`, { label: 'create:fixes', phase: 'QA', agentType: 'aston', schema: OUT });
    qa = await agent(qaPrompt('This is the second and final round; anything still failing is HELD, not shipped.'),
      { label: 'qa:round2', phase: 'QA', agentType: 'rolls', schema: QA });
  }
  log(`QA: pass ${qa ? qa.pass.length : 0}, held ${qa ? qa.fail.length : 0}`);
  return { run: RUN, pass: qa ? qa.pass : [], held: qa ? qa.fail : [], next: 'TORQUE renders each passing spec: py -3.14 bin/auctus/reels/reel.py <spec>. Kenneth approves and posts by hand, then fills results.csv' };
}

if (mode === 'learn') {
  // ── LEARN: score real results, set the next batch ───────────────────────────
  phase('Learn');
  const learned = await agent(
    `Score the posted Auctus reels. Read ${LAB}/results.csv (Kenneth fills it from Instagram Insights at 72 h; if the Instagram connector ` +
    `has a token, you may also read instagram_media_insights, read-only) and the posted log. Join each reel to its pattern via the reel file in ${LAB}/runs/*/reels/. ` +
    `For each pattern compute, per 1,000 reach: 3-second holds or average watch time (whichever is present), shares, saves, profile visits, link taps, DMs, ` +
    `and calls booked (from results.csv calls_booked; the UTM campaign is the reel id). Small numbers: say so, and never call a winner on one reel. ` +
    `Decision rule: a challenger replaces the champion only if it beats it on the target metric in two batches. ` +
    `Update the scores and status in ${LAB}/patterns.json, and write ${LAB}/learn-${day}.md: what won, what lost, the next batch (champion + 2 challengers), ` +
    `and progress against the kill condition in the README. ${RULES}`,
    { label: 'learn:score', phase: 'Learn', agentType: 'aston', schema: OUT });
  log(`learn: ${learned && learned.summary}`);
  return { learn: learned };
}
