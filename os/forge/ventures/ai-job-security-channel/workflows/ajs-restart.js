export const meta = {
  name: 'ajs-restart',
  description: 'AI job-security channel restart: research the skills AI is changing, pick 5, produce the pilot teaching episode t01',
  phases: [
    { title: 'Research', detail: 'skills AI is changing; what people want to learn; how to teach it faceless' },
    { title: 'Pick', detail: '5 skills with three-level step plans + FORMAT.md' },
    { title: 'Pilot', detail: 'episode t01: data, real AI runs, script, scenes.json, 2 clips' },
    { title: 'Judge', detail: 'accuracy, beginner-followable, cold-viewer clip test; one fix round' },
  ],
}

const V = 'os/forge/ventures/ai-job-security-channel'
const ENV = `
CONTEXT (read before acting)
- Repo root: C:/Users/lionelke/Downloads/JARVIS (Windows; use py -3 for Python, node for JS). Venture dir: ${V}.
- You may write ONLY inside ${V}/ (and your own %TEMP% scratch dirs). Never edit kernel files (compass.md, decisions/, routing/), other ventures, or the shelved v1 episodes ${V}/episodes/ep01..ep05.
- THE CHANNEL (Kenneth's own correction, verbatim): "go back to the start and research jobs/skills etc that are being affected by ai, produce videos that show how to do it manually step by step and step by step with ai and AI handling most of it and you understand what it does".
  So every episode TEACHES one skill that AI is changing, in three levels:
    Level 1 BY HAND, step by step: the viewer learns the skill itself.
    Level 2 WITH AI, step by step: the viewer still drives; AI helps at each step (exact prompts, and what to do with each answer).
    Level 3 AI DOES MOST OF IT: one delegation; the viewer understands what the AI did by mapping its work back to the Level 1 steps. Checking comes from that understanding; it is NOT gotcha theatre.
  v1 got this wrong (it centred "the AI got it wrong, here's how I caught it"). Read ${V}/BRIEF.md (section "Correction 2026-11-06 PM"). Do not repeat v1's framing.
- Audience: workers and students whose jobs or skills AI is changing, beginners in the skill. Goal: they keep or get better jobs because they can do the skill, use AI on it, and supervise AI doing it.
- HONESTY: every factual claim carries a source URL and a status tag (FETCHED = you opened the primary page; SEARCH-ONLY = seen only in a search result; MEASURED = computed by us with code). Never invent a statistic, a quote, or a source. No claims that jobs will vanish or that any job is safe. AI output shown on screen must come from a REAL run, recorded verbatim. Inputs are synthetic (made-up company and people) and disclosed; public cases may be cited with sources.
- RESOURCES (the box is short on RAM): before any \`claude -p\` call or any node command, run from the repo root \`py -3 -I os/forge/bench/preflight.py --json\`; proceed only on verdict GO or DEGRADED; on HOLD wait 60 s and retry, up to 20 minutes, then stop and report. Never run next build, vitest, or a Remotion render. The only allowed make.mjs mode is --dry-run.
- Nothing posts, sends, signs up, or creates an account.
`

const RESEARCH_SCHEMA = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    findings: { type: 'array', items: { type: 'string' } },
    gaps: { type: 'array', items: { type: 'string' } },
  },
  required: ['file', 'findings'],
}

phase('Research')
const [skills, teach] = await parallel([
  () => agent(`${ENV}
TASK: Research which JOBS and SKILLS AI is changing most right now, by evidence, to choose what this channel teaches.
Start from the v1 research (${V}/research/labor-evidence.md and task-inventory.md): re-verify, update and extend it. Do NOT keep its ranking: v1 scored "how often AI fails", which is the wrong lens.
Look for the newest primary sources (2025-2026), e.g. Anthropic Economic Index reports (task-level AI usage by occupation), Microsoft Research "Working with AI" (AI applicability by occupation, 2025), OpenAI GDPval, Stanford Digital Economy Lab "Canaries in the Coal Mine" (entry-level employment in exposed jobs), WEF Future of Jobs 2025 (fastest-growing/declining skills), ILO generative-AI exposure update, BLS projections that cite AI, Indeed Hiring Lab / PwC AI Jobs Barometer / Lightcast on AI skills in postings. Use WebSearch and WebFetch; open primary pages where you can.
Output a ranked list of at least 15 concrete, teachable SKILLS (a skill = a task a person does at work that ends in a deliverable, e.g. "reconcile a bank statement", "build a pivot-table sales summary", "write a job-ready resume bullet set", "clean a messy customer list", "draft a policy-based support reply", "summarize a meeting into action items", "write a SQL query for a report"). For each: which occupations do it and their headcount, how AI is changing it (with source + status tag), and whether a beginner can learn it.
Write ${V}/research/restart/skills-exposure.md (create the folder). Every number tagged and sourced. Return the file path, your top findings (one line each, with the source), and gaps.`, { label: 'research:skills', phase: 'Research', schema: RESEARCH_SCHEMA }),
  () => agent(`${ENV}
TASK: Research (a) what people are actively trying to LEARN as AI changes their work, and (b) how the best channels TEACH a skill step by step, so this faceless channel's episodes are easy to follow and worth watching.
(a) Learning demand: YouTube and Google search demand for "how to <skill>" and "<skill> with AI/ChatGPT/Copilot" (YouTube autocomplete, Google Trends where you can reach them), Coursera Job Skills / LinkedIn "Skills on the Rise" / Microsoft Work Trend Index / similar 2025-2026 reports. Start from ${V}/research/demand-and-channels.md and update it.
(b) Teaching format: study step-by-step tutorial channels (manual-skill channels such as Leila Gharani, ExcelIsFun, Kevin Stratvert; AI-workflow channels such as Jeff Su, Tina Huang, Futurepedia, and others you find). What structure keeps viewers (cold open showing the result, chapters, numbered steps, practice files), typical lengths, and what nobody does yet (a progression from by-hand to AI-assisted to AI-delegated that keeps the viewer able to supervise the AI). Also: YouTube's current monetization rules on AI voice / faceless / "inauthentic content" (2025 update) and what makes a faceless tutorial channel clearly original.
Write ${V}/research/restart/learning-and-format.md. Return the file path, findings (one line each, with source), and gaps.`, { label: 'research:learn+format', phase: 'Research', schema: RESEARCH_SCHEMA }),
])
log(`research done: ${[skills, teach].filter(Boolean).length}/2`)

phase('Pick')
const EP_SCHEMA = {
  type: 'object',
  properties: {
    plan_file: { type: 'string' },
    format_file: { type: 'string' },
    episodes: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: { type: 'string' },
          skill: { type: 'string' },
          who_for: { type: 'string' },
          deliverable: { type: 'string' },
          tools: { type: 'string' },
          why: { type: 'string' },
        },
        required: ['id', 'skill', 'who_for', 'deliverable', 'why'],
      },
    },
    questions_for_kenneth: { type: 'array', items: { type: 'string' } },
  },
  required: ['plan_file', 'format_file', 'episodes'],
}
const pick = await agent(`${ENV}
TASK: Choose the channel's first 5 episodes and write the episode format.
Read: ${V}/research/restart/skills-exposure.md, ${V}/research/restart/learning-and-format.md, the v1 research files for reference, and ${V}/BRIEF.md.
Research returns (may be partial): ${JSON.stringify([skills, teach])}
1. Score 10-12 candidate skills on: evidence AI is changing the skill (sourced), learning demand, a beginner can learn Level 1 in 4-6 minutes of video, Level 3 is genuinely possible today with a general AI assistant, it can be shown with synthetic data and common tools (Excel or Google Sheets, a chat AI, an AI that can run code on files), and the 5 together span different job families. Show the scores; say which weights are judgment.
2. Pick 5 and order them; t01 is the pilot (the clearest, broadest-audience, most visual one).
3. For each pick write: who it is for (job titles), the deliverable the viewer ends with, Level 1 numbered steps (6-10), Level 2 numbered steps with the exact prompt for each AI-assisted step and what the viewer does with the answer, Level 3 the single delegation prompt plus the expected AI steps mapped to the Level 1 step numbers, and the one-line "why this keeps you employable" grounded in a sourced fact.
4. Write ${V}/PLAN.md (the 5 episodes) and ${V}/FORMAT.md: the episode template (cold open showing the finished deliverable plus "by the end you'll be able to..."; Level 1; Level 2; Level 3 with a "what the AI did, step by step" map; recap; target 10-14 min), the on-screen conventions for the renderer (scene kinds available: title_card, motion_text, spreadsheet, chat, checklist, compare, source_card — see ${V}/contracts/scene.schema.json; pass "manual" = Level 1, "ai" = Level 2, "both" = Level 3), and the standalone clip rule: a viewer who never saw the channel knows the task and the payoff within 5 seconds; each clip teaches one concrete thing.
Episode ids are t01..t05. Return the file paths, the 5 episodes, and any question only Kenneth can answer.`, { label: 'pick:5-episodes', phase: 'Pick', schema: EP_SCHEMA })
if (!pick || !pick.episodes || !pick.episodes.length) { log('pick failed; stopping'); return { skills, teach, pick } }
const pilot = pick.episodes[0]
log(`pilot t01: ${pilot.skill}`)

phase('Pilot')
const BUILD_SCHEMA = {
  type: 'object',
  properties: {
    files: { type: 'array', items: { type: 'string' } },
    planned_minutes: { type: 'number' },
    ai_runs: { type: 'number' },
    dry_runs_pass: { type: 'boolean' },
    clip_titles: { type: 'array', items: { type: 'string' } },
    issues: { type: 'array', items: { type: 'string' } },
  },
  required: ['files', 'dry_runs_pass', 'issues'],
}
const BUILD_RULES = `
PRODUCTION RULES for episode t01 (folder ${V}/episodes/t01/):
1. DATA: a seeded, deterministic Python script (data/make_data.py) writes the synthetic inputs. Compute the Level 1 answer key with code (manual-key.md) so every number on screen is MEASURED.
2. REAL AI RUNS ONLY. Pin model claude-opus-5-5. Run every prompt with \`claude -p --model claude-opus-5-5\` from a fresh EMPTY temp dir outside the repo, so no repo instructions leak in.
   - Level 2: one run per AI-assisted step, the exact prompt from PLAN.md (adjust only if needed, and record the final prompt).
   - Level 3: one delegation run. If it needs files, use a fresh temp dir holding ONLY the synthetic inputs, limit tools (e.g. --allowedTools "Read,Write,Edit,Bash(python:*),Bash(py:*)"), save the full transcript (--output-format stream-json --verbose > file), and copy what it produced into episodes/t01/ai-output/. Compare its result to the answer key WITH CODE.
   - Lock: wrap each claude -p call in a mkdir lock at %LOCALAPPDATA%/jarvis/ajs-ai-run.lock (if mkdir fails, wait 30 s and retry; rmdir after, even on failure). Preflight first (see RESOURCES).
   - Record every prompt and output verbatim with timestamp and duration in ai-run.md. If the AI makes a mistake, show it honestly and teach how Level 1 knowledge spots it, but the episode's centre is the teaching, not the mistake.
3. script.md: the full narration, section by section, 10-14 minutes, plain words for a beginner. Follow ${V}/FORMAT.md. Level 1 and Level 2 are numbered steps a viewer can follow with the practice file. Level 3 ends with "what the AI did, step by step", mapped to the Level 1 step numbers.
4. scenes.json: conform to ${V}/contracts/scene.schema.json (read it first; look at ${V}/episodes/ep02/scenes.json as a shape example only, not as content). Use checklist as the step list (items flip todo to pass as steps complete), spreadsheet for sheet states, chat for real prompts and outputs (verbatim; trim only with "[...]"), compare for before/after, source_card for any statistic. On-screen text short and big: clips render at phone size.
5. Two clips in scenes.json "clips" (n 1 and 2), inline sections, 30-45 s of narration each (about 75-110 words). Standalone rule: someone who never saw the channel knows the task and the payoff within 5 seconds, and each clip teaches one concrete thing (e.g. "the 4 steps to do X by hand", "the one prompt that does X", "what the AI actually did when I asked it to X").
6. Validate from ${V}: \`node render/make.mjs t01 --dry-run\`, \`node render/make.mjs t01 --clip 1 --dry-run\`, \`node render/make.mjs t01 --clip 2 --dry-run\`. All must pass (preflight first).
7. NOTES.md: any renderer element you needed but did not have, and any open question for Kenneth.`
let build = await agent(`${ENV}
TASK: Produce the PILOT teaching episode t01 end to end (no video render).
Read ${V}/PLAN.md (episode t01) and ${V}/FORMAT.md first.
Pilot from the plan: ${JSON.stringify(pilot)}
${BUILD_RULES}
Return the files written, planned minutes (from the dry-run), the number of real AI runs, whether all three dry-runs pass, the two clip titles, and issues.`, { label: 'pilot:t01-build', phase: 'Pilot', schema: BUILD_SCHEMA })

phase('Judge')
const VERDICT_SCHEMA = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['PASS', 'FAIL'] },
    accuracy: { type: 'array', items: { type: 'string' } },
    teaching: { type: 'array', items: { type: 'string' } },
    clips_cold_viewer: { type: 'array', items: { type: 'string' } },
    must_fix: { type: 'array', items: { type: 'string' } },
  },
  required: ['verdict', 'must_fix'],
}
const JUDGE = `${ENV}
TASK: Judge pilot episode t01 (${V}/episodes/t01/) with fresh eyes. You did not write it. Default to FAIL on anything you cannot verify.
1. ACCURACY: recompute every number on screen with code from the data files; every chat element's text must appear verbatim in ai-run.md; every statistic has a source_card whose URL you can open; nothing is invented.
2. TEACHING: could a beginner reproduce Level 1 with the practice data by following the numbered steps alone? Does Level 2 give the exact prompts and say what to do with each answer? Does Level 3 explain what the AI did, step by step, in terms of the Level 1 steps? Is it the channel Kenneth asked for (teaching in three levels), not v1's gotcha framing?
3. COLD-VIEWER CLIP TEST: for each clip, read ONLY that clip's narration and on-screen text. Can you say the task and what you will learn within the first 5 seconds? If not, FAIL that clip.
4. FORMAT: run the three dry-runs (preflight first) and confirm 10-14 planned minutes.
Return PASS or FAIL, findings per area, and a concrete must_fix list (empty if PASS).`
let verdict = await agent(JUDGE, { label: 'judge:t01', phase: 'Judge', schema: VERDICT_SCHEMA })
let fixed = null
if (verdict && verdict.verdict === 'FAIL' && verdict.must_fix && verdict.must_fix.length) {
  log(`judge FAIL: ${verdict.must_fix.length} must-fix; one fix round`)
  fixed = await agent(`${ENV}
TASK: Fix pilot episode t01 (${V}/episodes/t01/) against this judge's must-fix list, then re-run the three dry-runs.
Must fix: ${JSON.stringify(verdict.must_fix)}
${BUILD_RULES}
Do not re-run AI prompts unless a fix requires it; if you do, record the new run verbatim. Return as before.`, { label: 'pilot:t01-fix', phase: 'Judge', schema: BUILD_SCHEMA })
  verdict = await agent(JUDGE, { label: 'judge:t01-recheck', phase: 'Judge', schema: VERDICT_SCHEMA })
}
return { research: [skills, teach], pick, build, fixed, verdict }
