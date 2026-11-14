export const meta = {
  name: 'auctus-reel-watch-lab',
  description: 'Watch reels and editing breakdowns, study and verify what makes reels eye-popping, then apply it to Auctus AI-consultancy reels (draft-only)',
  whenToUse: 'When Auctus needs to learn what makes short-form video stop the scroll, from real videos, and turn it into renderer upgrades and new reel specs.',
  phases: [
    { title: 'Scout', detail: '4 lanes find public videos: craft tutorials, SaaS outliers, AI-consultancy competitors, what owners watch' },
    { title: 'Watch', detail: 'agents run watch.py, look at hook filmstrips and shot frames, read transcripts, write breakdowns' },
    { title: 'Study', detail: 'merge every breakdown into a technique library and a reel formula' },
    { title: 'Verify', detail: 'one skeptic per top technique tries to refute it against the breakdown evidence' },
    { title: 'Design', detail: 'renderer v2 feature spec for the surviving techniques' },
    { title: 'Apply', detail: 'new Auctus AI-consultancy reel specs built on the survivors' },
    { title: 'QA', detail: 'rolls checks claims, rules and framing; one fix round' },
  ],
}

const A = args || {}
const day = A.day || 'undated'
const LAB = 'os/auctus/content/reels-lab'
const RUN = `${LAB}/runs/${day}-watch`
const MAXV = A.maxVideos || 32
const TOPV = A.verifyTop || 12

const RULES = ' RULES: Draft-only; nothing is posted, scheduled, liked, followed or DMed. Logged-out public pages only: no Instagram/TikTok login, no cookies, ' +
  'nothing behind a login wall; a 403, 429, login prompt or removed video is a "no": record it and move on, never route around it. ' +
  'No invented numbers or URLs: quote views/likes/followers exactly as displayed (or "not visible"), and only list a URL you actually saw in a search result or page. ' +
  'Third-party videos are studied, not copied: describe techniques in your own words; quotes at most 15 words, with a timestamp. ' +
  'Auctus Systems & Ops is an AI consultancy for owner-run businesses (positioning: os/auctus/positioning/2026-11-13-ai-consultancy.md). ' +
  'Auctus reels are faceless, use only real Auctus product screens (os/auctus/content/reels-lab/assets.md), the house "host" AI voice talking like a person, no pricing.'

const VIDEO = { type: 'object', properties: {
  url: { type: 'string' }, platform: { type: 'string' }, title: { type: 'string' }, creator: { type: 'string' },
  kind: { type: 'string', enum: ['tutorial', 'example'] }, why: { type: 'string' }, displayed_numbers: { type: 'string' },
}, required: ['url', 'kind', 'why'] }
const SCOUT = { type: 'object', properties: { videos: { type: 'array', items: VIDEO }, notes: { type: 'string' } }, required: ['videos'] }

const BREAK = { type: 'object', properties: { videos: { type: 'array', items: { type: 'object', properties: {
  url: { type: 'string' }, id: { type: 'string' }, status: { type: 'string', enum: ['ok', 'skipped', 'busy', 'failed'] },
  reason: { type: 'string' }, kind: { type: 'string' }, lane: { type: 'string' }, title: { type: 'string' }, creator: { type: 'string' },
  numbers: { type: 'string' }, hook: { type: 'string' }, beats: { type: 'string' }, pacing: { type: 'string' },
  techniques: { type: 'array', items: { type: 'object', properties: {
    name: { type: 'string' }, at: { type: 'string' }, what: { type: 'string' }, why_it_works: { type: 'string' } }, required: ['name', 'what'] } },
  taught_rules: { type: 'array', items: { type: 'object', properties: {
    rule: { type: 'string' }, at: { type: 'string' }, quote: { type: 'string' } }, required: ['rule'] } },
  cta: { type: 'string' }, replicable: { type: 'string' }, eye_pop: { type: 'number' }, file: { type: 'string' },
}, required: ['url', 'status'] } } }, required: ['videos'] }

const TECH = { type: 'object', properties: {
  techniques: { type: 'array', items: { type: 'object', properties: {
    id: { type: 'string' }, name: { type: 'string' }, what: { type: 'string' }, mechanism: { type: 'string' },
    evidence: { type: 'array', items: { type: 'string' } }, examples: { type: 'number' }, tutorials: { type: 'number' },
    implement: { type: 'string' }, effort: { type: 'string', enum: ['S', 'M', 'L'] }, compatible: { type: 'boolean' },
    priority: { type: 'number' } }, required: ['id', 'name', 'what', 'evidence', 'priority'] } },
  anti_patterns: { type: 'array', items: { type: 'string' } }, formula: { type: 'string' }, files: { type: 'array', items: { type: 'string' } },
}, required: ['techniques', 'formula'] }

const VERDICT = { type: 'object', properties: {
  id: { type: 'string' }, refuted: { type: 'boolean' }, reason: { type: 'string' }, checked: { type: 'array', items: { type: 'string' } },
}, required: ['id', 'refuted', 'reason'] }
const OUT = { type: 'object', properties: { summary: { type: 'string' }, files: { type: 'array', items: { type: 'string' } } }, required: ['summary'] }
const QA = { type: 'object', properties: {
  pass: { type: 'array', items: { type: 'string' } },
  fail: { type: 'array', items: { type: 'object', properties: { id: { type: 'string' }, issue: { type: 'string' }, fix: { type: 'string' } }, required: ['id', 'issue'] } },
}, required: ['pass', 'fail'] }

// ── SCOUT ────────────────────────────────────────────────────────────────────
phase('Scout')
const scoutBase = 'Use WebSearch (and WebFetch on public pages) to find public videos. Prefer YouTube (Shorts and regular) and TikTok: our watcher ' +
  '(bin/auctus/reels/watch.py, logged-out yt-dlp) can open those; Instagram usually walls logged-out readers, so list an Instagram reel only if nothing else shows the same thing. ' +
  'Tutorials may run up to 25 minutes; examples should be short-form (under 3 minutes). For each video give the exact URL, platform, title, creator, ' +
  'kind (tutorial = teaches how to make reels/edits; example = a reel to study), why it belongs, and the numbers exactly as displayed. '
const LANES = [
  { key: 'craft', agentType: 'aston', n: 10, prompt: 'LANE craft: tutorials and frame-by-frame breakdowns by working short-form editors and creators on making reels that stop the scroll and hold it: ' +
    'hooks in the first second, retention editing, pattern interrupts, kinetic captions and text animation, zoom punch-ins, motion graphics for screen recordings, ' +
    'sound design and SFX hits, pacing. Favor editors who show their timeline over generic advice listicles. Also include 2-3 breakdowns of SaaS/product demo video editing specifically.' },
  { key: 'saas', agentType: 'aston', n: 10, prompt: 'LANE saas: outlier product and B2B software short-form videos: demo reels, feature launches, "watch this tool do X" clips from software companies ' +
    'or software creators, where the displayed views are far above that account\'s norm (say so only if you saw the account\'s other numbers). Faceless screen-led ones are the most useful to us.' },
  { key: 'consultancy', agentType: 'spotter', n: 8, prompt: 'LANE consultancy: short-form videos from AI consultancies, AI automation agencies and AI-ops operators that sell to small and mid-market businesses ' +
    '(include Sean Purvis / Sureflow if public, and rotating peers). Pick the ones that pull best by displayed numbers, plus 1-2 typical ones for contrast.' },
  { key: 'buyer', agentType: 'aston', n: 8, prompt: 'LANE buyer: short-form videos that owners of small professional firms (title and settlement, CPA, law, insurance, property management, trades) actually watch ' +
    'about running the business, operations, hiring, admin time, or AI for small business, with strong displayed numbers. What do they stop for?' },
]
const scouted = await parallel(LANES.map(l => () => agent(
  `${l.prompt} Find ${l.n} to ${l.n + 4} videos. ${scoutBase}${RULES}`,
  { label: `scout:${l.key}`, phase: 'Scout', agentType: l.agentType, schema: SCOUT })
  .then(r => (r && r.videos ? r.videos : []).map(v => ({ ...v, lane: l.key })))))

// dedup + interleave lanes so every lane gets watched (a genuine cross-item barrier)
const keyOf = u => String(u || '').trim().replace(/[?&](si|feature|utm_[a-z]+|pp|t)=[^&]*/g, '').replace(/[?&]$/, '').replace(/\/$/, '').toLowerCase()
const seen = new Set()
const byLane = scouted.filter(Boolean).map(list => list.filter(v => {
  const k = keyOf(v.url)
  if (!k.startsWith('http') || seen.has(k)) return false
  seen.add(k)
  return true
}))
const order = []
for (let i = 0; order.length < seen.size && i < 40; i++) byLane.forEach(list => { if (list[i]) order.push(list[i]) })
const queue = order.slice(0, MAXV)
log(`scouted ${seen.size} unique videos across ${byLane.length} lanes; watching ${queue.length}` +
  (order.length > queue.length ? ` (dropped ${order.length - queue.length} past the ${MAXV} cap: ${order.slice(MAXV).map(v => v.lane).join(', ')})` : ''))

// ── WATCH ────────────────────────────────────────────────────────────────────
phase('Watch')
const batches = []
for (let i = 0; i < queue.length; i += 3) batches.push(queue.slice(i, i + 3))
const watchPrompt = b =>
  `Watch and break down these ${b.length} videos. For EACH one, run: py -3.14 bin/auctus/reels/watch.py "<url>"  (it prints JSON; output lands in ${LAB}/watch/<id>/). ` +
  `Exit 3 = skipped (login wall / 403 / 429 / removed): record status "skipped" with the reason and move on, never retry with cookies or a login. ` +
  `Exit 4 = box busy: wait about 60 s and try once more, then record "busy". If it prints "already watched", use the existing files. ` +
  `For each video that worked: read watch.json and transcript.txt, then LOOK at hook.png (frames at 0.0-3.0 s) and shots.png (one frame per shot) with the Read tool: they are images. ` +
  `Describe what a viewer actually sees and hears: the first frame, the first words, what happens in the first 1.5 s, the beats with timestamps, cut rate and shot length (from pacing), ` +
  `how text sits on screen (size, position, animation), motion moves (zoom punch-ins, pans, whips, masks, highlights, cursor), screen-recording treatment, audio (voice pace, music, SFX), ` +
  `the CTA, and for tutorials the rules the creator teaches (with timestamps). List each eye-popping technique you can SEE or HEAR, with its timestamp. ` +
  `Say how replicable each is in a faceless reel made from real product screens with ffmpeg + Playwright (yes / partly / no and how). Score eye_pop 1-5 with a reason. ` +
  `Write one breakdown per video to ${RUN}/watch/<id>.md and return the structured result. Videos:\n` +
  b.map((v, j) => `${j + 1}. [${v.lane}/${v.kind}] ${v.url}  (${v.title || ''} / ${v.creator || ''}; displayed: ${v.displayed_numbers || 'n/a'}; why: ${v.why})`).join('\n') + RULES
const watched = (await pipeline(batches,
  (b, _o, i) => agent(watchPrompt(b), { label: `watch:${i + 1}/${batches.length}`, phase: 'Watch', agentType: 'aston', schema: BREAK })
    .then(r => (r && r.videos ? r.videos : []).map(v => ({ ...v, lane: v.lane || (b.find(x => keyOf(x.url) === keyOf(v.url)) || {}).lane })))
)).filter(Boolean).flat()
const ok = watched.filter(v => v.status === 'ok')
log(`watched ${ok.length} of ${queue.length}; skipped ${watched.filter(v => v.status === 'skipped').length}, busy/failed ${watched.filter(v => v.status === 'busy' || v.status === 'failed').length}`)
if (!ok.length) return { run: RUN, watched, note: 'nothing could be watched; see statuses' }

// ── STUDY ────────────────────────────────────────────────────────────────────
phase('Study')
const digest = ok.map(v => `- ${v.id || v.url} [${v.lane}/${v.kind}] eye_pop ${v.eye_pop ?? '?'} | ${v.numbers || ''} | hook: ${String(v.hook || '').slice(0, 220)} | ` +
  `pacing: ${String(v.pacing || '').slice(0, 140)} | techniques: ${(v.techniques || []).map(t => `${t.name}@${t.at || '?'}`).join('; ')} | ` +
  `rules: ${(v.taught_rules || []).map(t => t.rule).join('; ').slice(0, 300)} | file: ${v.file || ''}`).join('\n')
const study = await agent(
  `You have ${ok.length} watched-video breakdowns (files in ${RUN}/watch/). Digest:\n${digest}\n\n` +
  `Read the breakdown files you need, then build the technique library for EYE-POPPING reels. A technique counts when it shows up in real examples (especially the outliers) ` +
  `and is not only claimed in a tutorial; record both counts. For each: id (kebab), name, what it is in one plain sentence, the mechanism (why attention stays: pattern interrupt, open loop, ` +
  `contrast, motion onset, face/eyes, etc.), evidence (video ids + timestamps), examples count, tutorials count, how to implement it in OUR renderer (bin/auctus/reels/reel.py: ` +
  `ffmpeg + Playwright frames, real product screens, faceless, host voice), effort S/M/L, compatible with faceless real-UI reels (true/false), priority 1-100. ` +
  `Also: anti-patterns (what the low performers did), and a reel FORMULA: second-by-second beat sheet for a 20-35 s Auctus reel. ` +
  `Write ${LAB}/techniques.json (merge with any existing entries, never wipe), ${RUN}/playbook.md (the eye-popping reel playbook, plain English, with the evidence), ` +
  `and add any hook/structure PATTERNS you found to ${LAB}/patterns.json (merge, keep its existing schema if entries exist).${RULES}`,
  { label: 'study:library', phase: 'Study', agentType: 'aston', schema: TECH })
const techs = (study && study.techniques ? study.techniques : []).slice().sort((a, b) => (b.priority || 0) - (a.priority || 0))
log(`library: ${techs.length} techniques; verifying the top ${Math.min(TOPV, techs.length)}`)

// ── VERIFY ───────────────────────────────────────────────────────────────────
phase('Verify')
const top = techs.slice(0, TOPV)
const verdicts = await parallel(top.map(t => () => agent(
  `Try to REFUTE this reel technique: "${t.name}" (${t.id}): ${t.what}. Claimed evidence: ${(t.evidence || []).join('; ')}. ` +
  `Open the cited breakdown files in ${RUN}/watch/ and the matching ${LAB}/watch/<id>/watch.json (and look at hook.png / shots.png where the claim is visual). ` +
  `Refute it if: the cited evidence is not actually in those files; it appears only in tutorial advice and not in any watched example; it shows up in low performers as much as in outliers; ` +
  `or it cannot work in a faceless reel built from real product screens. Default to refuted=true when the evidence you can check does not support it. ` +
  `Return id "${t.id}", refuted, a one-paragraph reason, and the files you checked.${RULES}`,
  { label: `verify:${t.id}`, phase: 'Verify', agentType: 'rolls', schema: VERDICT })))
const vmap = {}
verdicts.filter(Boolean).forEach(v => { vmap[v.id] = v })
const survivors = top.filter(t => vmap[t.id] && !vmap[t.id].refuted)
const killed = top.filter(t => vmap[t.id] && vmap[t.id].refuted).map(t => ({ id: t.id, reason: vmap[t.id].reason }))
const unchecked = top.filter(t => !vmap[t.id]).map(t => t.id)
log(`verified: ${survivors.length} survive, ${killed.length} refuted${unchecked.length ? `, ${unchecked.length} unchecked (agent lost): ${unchecked.join(', ')}` : ''}`)

// ── DESIGN ───────────────────────────────────────────────────────────────────
phase('Design')
const survText = survivors.map(t => `- ${t.id}: ${t.name}. ${t.what} Implement: ${t.implement || '?'} (effort ${t.effort || '?'})`).join('\n')
const design = await agent(
  `Design renderer v2 for the techniques that survived adversarial verification:\n${survText}\n\nRefuted (do not build): ${killed.map(k => k.id).join(', ') || 'none'}.\n` +
  `Read bin/auctus/reels/reel.py and bin/auctus/reels/README.md (the spec format and the 1080x1920 layout). Write ${RUN}/renderer-v2.md: for each feature, the new spec fields ` +
  `(backward compatible: every existing spec must render the same), exactly how to build it in this code (ffmpeg filter graph, Playwright frame composition, ASS caption tags), ` +
  `the effort, which technique it serves, and how to verify it (what to look for in a frame grab). Rank by impact per hour of build. Do NOT edit reel.py: TORQUE builds it.${RULES}`,
  { label: 'design:renderer-v2', phase: 'Design', agentType: 'aston', schema: OUT })

// ── APPLY ────────────────────────────────────────────────────────────────────
phase('Apply')
const apply = await agent(
  `Apply what won. Write 3 new Auctus reel specs that use the surviving techniques and the formula from ${RUN}/playbook.md, framed as an AI consultancy ` +
  `(os/auctus/positioning/2026-11-13-ai-consultancy.md). Ideas to cover: the revenue a slow reply leaks (the site now has a revenue-leak and time-savings calculator at auctussystemsops.com/#calculator), ` +
  `Keel drafting the decisions in an owner's inbox, and the diagnostic that finds the days in a sales cycle. ` +
  `Each spec goes to ${LAB}/specs/<id>.json in the format of bin/auctus/reels/README.md (ids start with "w1-"), using only screens in ${LAB}/screens/ (see ${LAB}/assets.md). ` +
  `Where a technique needs a renderer v2 feature from ${RUN}/renderer-v2.md, add the new fields as designed plus "requires": [feature names]; unknown fields are ignored by v1. ` +
  `Every spoken or on-screen claim goes in "claims" with its evidence; demo numbers are never presented as results; the hook lands in the first 1.5 s; CTA = free 20-minute call, link in bio. ` +
  `Validate each with: py -3.14 bin/auctus/reels/reel.py ${LAB}/specs/<id>.json validate (fix every ERROR). Do NOT run vo/check/frames/build. ` +
  `Write ${RUN}/reels.md explaining which technique each beat uses and why.${RULES}`,
  { label: 'apply:specs', phase: 'Apply', agentType: 'aston', schema: OUT })

// ── QA ───────────────────────────────────────────────────────────────────────
phase('QA')
const qaPrompt = extra =>
  `QA the new w1-* reel specs in ${LAB}/specs/ against: (1) every claim has real evidence and no demo number is presented as a result; (2) every shot uses a real file in ${LAB}/screens/; ` +
  `(3) the spoken lines sound like a person talking, nothing reads like AI; (4) the hook lands in 1.5 s and would stop the owner of a small professional firm, judged as that owner; ` +
  `(5) framing matches os/auctus/positioning/2026-11-13-ai-consultancy.md, no pricing, CTA right; (6) the spec validates (py -3.14 bin/auctus/reels/reel.py <spec> validate); ` +
  `(7) each technique it claims to use is one that survived verification (${survivors.map(t => t.id).join(', ') || 'none'}). Write ${RUN}/qa.md. ${extra}${RULES}`
let qa = await agent(qaPrompt(''), { label: 'qa:round1', phase: 'QA', agentType: 'rolls', schema: QA })
if (qa && qa.fail && qa.fail.length) {
  await agent(`Apply these QA fixes to the w1-* specs in ${LAB}/specs/ and re-validate each: ${JSON.stringify(qa.fail)}${RULES}`,
    { label: 'apply:fixes', phase: 'QA', agentType: 'aston', schema: OUT })
  qa = await agent(qaPrompt('Second and final round: anything still failing is HELD, not rendered.'), { label: 'qa:round2', phase: 'QA', agentType: 'rolls', schema: QA })
}

return {
  run: RUN,
  watched: { ok: ok.length, total: queue.length, skipped: watched.filter(v => v.status !== 'ok').map(v => ({ url: v.url, status: v.status, reason: v.reason })) },
  top_videos: ok.slice().sort((a, b) => (b.eye_pop || 0) - (a.eye_pop || 0)).slice(0, 8).map(v => ({ id: v.id, lane: v.lane, eye_pop: v.eye_pop, numbers: v.numbers, hook: v.hook })),
  survivors: survivors.map(t => ({ id: t.id, name: t.name, effort: t.effort, priority: t.priority })),
  refuted: killed,
  formula: study && study.formula,
  design: design && design.summary,
  apply: apply && apply.summary,
  qa_pass: qa ? qa.pass : [], qa_held: qa ? qa.fail : [],
}
