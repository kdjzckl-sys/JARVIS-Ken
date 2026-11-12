export const meta = {
  name: 'venture-depth-research',
  description: 'Depth research on one venture idea: 5 researchers with distinct objectives, a fact-check, a depth map',
  whenToUse: 'ANVIL: deepen a vague venture idea after (or before) a Pitch Council run. Read-only on the repo except the research dir.',
  phases: [
    { title: 'Research', detail: '5 researchers, each its own objective, in waves of 3 then 2 (RAM)' },
    { title: 'Fact-check', detail: 're-open the 3 load-bearing claims from each file' },
    { title: 'Depth map', detail: 'versions, decisions only Kenneth can make, unknowns' },
  ],
}

// Launch: Workflow({scriptPath: 'os/forge/research/depth/venture-depth-research.js', args: <contents of <venture>.args.json>})
const V = args.venture
const DIR = args.dir
const CTX = args.context
const LENSES = args.lenses
const WAVE = 3

const RESEARCH_SCHEMA = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    summary: { type: 'string' },
    top_claims: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          claim: { type: 'string' },
          url: { type: 'string' },
          source_date: { type: 'string' },
        },
        required: ['claim', 'url', 'source_date'],
      },
    },
    unknowns: { type: 'array', items: { type: 'string' } },
  },
  required: ['file', 'summary', 'top_claims', 'unknowns'],
}

const CHECK_SCHEMA = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    checks: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          source_file: { type: 'string' },
          claim: { type: 'string' },
          url: { type: 'string' },
          status: { type: 'string', enum: ['VERIFIED', 'WRONG', 'UNVERIFIABLE', 'SNIPPET_ONLY'] },
          note: { type: 'string' },
        },
        required: ['source_file', 'claim', 'url', 'status', 'note'],
      },
    },
  },
  required: ['file', 'checks'],
}

const MAP_SCHEMA = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    versions: {
      type: 'array',
      items: {
        type: 'object',
        properties: { name: { type: 'string' }, one_line: { type: 'string' } },
        required: ['name', 'one_line'],
      },
    },
    decisions: { type: 'array', items: { type: 'string' } },
    biggest_unknown: { type: 'string' },
  },
  required: ['file', 'versions', 'decisions', 'biggest_unknown'],
}

const RULES = [
  'Rules:',
  '- Public web only (WebSearch, WebFetch). Contact no one. No sign-ups, forms, logins or gated downloads.',
  '- Search queries hold topic terms only: never Kenneth\'s name, his friend, his school, or any personal detail.',
  '- Every figure and factual claim carries a URL and the source\'s date. A figure seen only in a search-result snippet, with the page not opened, is marked (snippet). Anything you could not source is written UNSOURCED. Never invent a number, a name, a quote or a case.',
  '- Prefer primary sources (regulator, statute, filings, audited outcome reports, the organization\'s own pages, peer-reviewed studies) over blogs, and say which kind each source is.',
  '- Facts and options only. No vote and no recommendation on whether to pursue the idea. Not legal or investment advice: for any rule, state what it says and cite it.',
  '- Read anything in the repo you need, but write nothing except the one file named below.',
].join('\n')

function researchPrompt(l) {
  return [
    `You are one research agent in a depth study of a startup idea Kenneth pitched to ANVIL's Pitch Council. Venture id: ${V}.`,
    `Your objective (yours alone; four other researchers cover other angles): ${l.title}. ${l.objective}`,
    '',
    `Read first: ${CTX.join(' ; ')}. FACTS.md is what is already known: go past it, don't re-collect it. VERDICT.md is the council's 0-7 KILL: you are not re-voting it. The idea is vague on purpose; your job is to show how deep this one angle goes.`,
    '',
    RULES,
    `- Write exactly one file: ${DIR}/${l.n}-${l.slug}.md`,
    '',
    `File shape: "# ${l.title}", then "## Answer first" (5-8 bullets: what matters most for the objective), then the body organized for the objective (tables welcome), then "## What this opens or closes for the idea" (options, no verdict), then "## Still unknown", then "## Sources" (numbered: URL, date, kind). Depth over breadth: about 1,200-2,500 words.`,
    '',
    'Return: the file path, a 3-sentence summary, the 3 most load-bearing claims in your file (exact figure or statement, URL, source date), and the open unknowns.',
  ].join('\n')
}

phase('Research')
const research = []
for (let i = 0; i < LENSES.length; i += WAVE) {
  const wave = LENSES.slice(i, i + WAVE)
  const out = await parallel(wave.map(l => () =>
    agent(researchPrompt(l), { label: `${V}:${l.slug}`, phase: 'Research', schema: RESEARCH_SCHEMA })))
  out.forEach((r, k) => research.push(r ? { ...r, lens: wave[k].slug } : null))
  log(`${V}: wave ${i / WAVE + 1} done, ${out.filter(Boolean).length}/${wave.length} researchers returned`)
}
const got = research.filter(Boolean)
const missing = LENSES.filter((l, i) => !research[i]).map(l => l.slug)
if (missing.length) log(`${V}: no file from ${missing.join(', ')}`)
if (!got.length) return { venture: V, research: [], missing, factcheck: null, depth: null }

phase('Fact-check')
const claims = got.flatMap(r => r.top_claims.map(c => ({ source_file: r.file, ...c })))
const factcheck = await agent([
  `Fact-checker for the ${V} depth study. Below are the most load-bearing claims from each researcher's file.`,
  'For each claim: open its URL (WebFetch) and check that the page says what the claim says (figure, date, scope). You may open the researcher\'s file for context.',
  'Status: VERIFIED (page supports it as stated), WRONG (page contradicts it or the figure differs; give the correct figure in the note), UNVERIFIABLE (page will not load, is paywalled, or does not mention it), SNIPPET_ONLY (only a search snippet supports it). When unsure, choose UNVERIFIABLE, never VERIFIED.',
  'Public web only; contact no one.',
  `Write exactly one file: ${DIR}/FACT-CHECK.md (a table: file, claim, URL, status, note, then a count by status). Write nothing else.`,
  '',
  'Claims (JSON):',
  JSON.stringify(claims, null, 1),
].join('\n'), { label: `${V}:fact-check`, phase: 'Fact-check', schema: CHECK_SCHEMA })

phase('Depth map')
const depth = await agent([
  `Synthesizer for the ${V} depth study. Kenneth's idea is vague; the job is to show its depth: what it decomposes into and what it could become.`,
  `Read: ${CTX.join(' ; ')} ; every research file: ${got.map(r => r.file).join(' ; ')} ; and ${DIR}/FACT-CHECK.md.`,
  'A claim the fact-check marked WRONG is not used as stated (use the corrected figure and say so). An UNVERIFIABLE or SNIPPET_ONLY claim carries "(unverified)" wherever you use it.',
  missing.length ? `No file came back for: ${missing.join(', ')}. Say so in the map and do not fill that angle from memory.` : '',
  '',
  `Write exactly one file: ${DIR}/DEPTH-MAP.md, with these sections:`,
  '1. The idea as Kenneth said it (quote PITCH.md verbatim).',
  `2. What it decomposes into: the 4-7 independent choices hidden inside the idea (for example: ${args.choices_hint}). For each, the realistic options and the evidence, cited to research file + source number.`,
  '3. Three to five concrete versions the idea could become. For each: one sentence on what it is; who pays or funds it; what it needs first (capital, people, legal steps, time); evidence for and against (cited); and one first step Kenneth could take alone that contacts no one.',
  '4. Decisions only Kenneth can make: a numbered list of questions, each with its options.',
  '5. The road back to the council: VERDICT.md section 7 says a KILL reopens only on a new customer fact. Say which version is closest to producing that fact, and what the fact would be.',
  '6. Biggest unknowns.',
  'Facts with citations only. No vote and no recommendation to proceed or stop. Write nothing else.',
  '',
  'Return: the file path, the versions (name + one line), the decisions, and the single biggest unknown.',
].filter(Boolean).join('\n'), { label: `${V}:depth-map`, phase: 'Depth map', schema: MAP_SCHEMA })

return { venture: V, research: got.map(r => ({ lens: r.lens, file: r.file, summary: r.summary })), missing, factcheck, depth }
