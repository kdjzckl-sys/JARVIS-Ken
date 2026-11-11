export const meta = {
  name: 'outcry-resume-tailor',
  description: 'Tailor one-page resumes to job postings from Kenneth\'s existing approved resume text: per-posting tailor, one serialized Word build, independent claims check',
  whenToUse: 'Kenneth pastes or names job postings and wants a resume tailored to each (Kenneth 11-11: "create me resumes for each of these job postings and it should be based on resumes that I already have"). Save each posting to os/career/postings/<date>/<slug>.md first.',
  phases: [
    { title: 'Tailor', detail: 'one agent per posting: pick the base page, new read order, existing text only' },
    { title: 'Build', detail: 'one agent, serialized: make_all.TAILORED + bullet_check + fit_one (Word COM) + ats_check' },
    { title: 'Verify', detail: 'every line on every PDF traced back to content.py; top asks vs read order' },
  ],
}

// args: { today: 'YYYY-MM-DD', postings: [{ slug, file, fn, label }], max_parallel?: 2 }
//   fn    = python function name for make_all.py (snake_case, must not exist yet)
//   label = output file suffix: "Lionel, Kenneth Resume - <label>.docx/.pdf"
const A = args || {}
const P = Array.isArray(A.postings) ? A.postings : []
if (!A.today || !P.length) throw new Error('pass args.today and args.postings [{slug, file, fn, label}]')
const MAXP = A.max_parallel || 2
// the box runs near its memory floor: cap concurrent agents; a failed thunk resolves to null like parallel()
async function par(thunks) {
  const out = new Array(thunks.length).fill(null)
  let next = 0
  const worker = async () => { while (next < thunks.length) { const k = next++; try { out[k] = await thunks[k]() } catch (e) { out[k] = null } } }
  await Promise.all(Array.from({ length: Math.min(MAXP, thunks.length) }, worker))
  return out
}

const TAILOR = {
  type: 'object',
  properties: {
    slug: { type: 'string' }, fn: { type: 'string' }, label: { type: 'string' },
    base_variant: { type: 'string' },
    python_source: { type: 'string', description: 'the complete def <fn>(pt=FIT_DEFAULT, drop=(...)) with docstring, ready to paste into make_all.py' },
    skills_constant: { type: 'object', properties: { name: { type: 'string' }, python: { type: 'string' } }, description: 'optional SKILLS_* reselection for content.py; omit if the base SKILLS line is used' },
    order: { type: 'array', items: { type: 'string' }, description: 'sections and entries top to bottom, e.g. "Professional Experience: ACQ deep"' },
    covers: { type: 'array', items: { type: 'object', properties: { ask: { type: 'string' }, evidence: { type: 'string' } }, required: ['ask', 'evidence'] } },
    gaps: { type: 'array', items: { type: 'string' }, description: 'posting asks the page cannot support without new claims' },
    eligibility: { type: 'object', properties: { verdict: { type: 'string', enum: ['yes', 'no', 'unclear'] }, text: { type: 'string' } }, required: ['verdict', 'text'] },
    flags: { type: 'array', items: { type: 'string' } },
  },
  required: ['slug', 'fn', 'label', 'base_variant', 'python_source', 'order', 'covers', 'gaps', 'eligibility', 'flags'],
}
const BUILD = {
  type: 'object',
  properties: {
    pages: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          slug: { type: 'string' }, fn: { type: 'string' }, pdf: { type: 'string' },
          pt: { type: 'number' }, slack_in: { type: 'number' }, fit_runs: { type: 'number' },
          drop_final: { type: 'array', items: { type: 'string' } },
          skills_constant_added: { type: 'boolean' },
          ats: { type: 'string', description: 'pass / fail with reason / not run with reason' },
          status: { type: 'string', enum: ['built', 'overflow', 'not_built', 'error'] },
          note: { type: 'string' },
        },
        required: ['slug', 'fn', 'status'],
      },
    },
  },
  required: ['pages'],
}
const VERIFY = {
  type: 'object',
  properties: {
    results: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          slug: { type: 'string' }, pdf: { type: 'string' }, one_page: { type: 'boolean' },
          untraced_lines: { type: 'array', items: { type: 'string' } },
          top_asks: { type: 'array', items: { type: 'object', properties: { ask: { type: 'string' }, where: { type: 'string' } }, required: ['ask', 'where'] } },
          verdict: { type: 'string', enum: ['clean', 'hold'] },
          note: { type: 'string' },
        },
        required: ['slug', 'one_page', 'untraced_lines', 'verdict'],
      },
    },
  },
  required: ['results'],
}

const tailorPrompt = p => `Tailor a one-page resume page for the job posting in ${p.file} (slug ${p.slug}).
Read bin/resume/README.md, bin/resume/content.py and bin/resume/make_all.py. The seven VARIANTS are the base pages; the TAILORED one-offs (buyside_pe, strategy, rbc_conduit, evercore_isi) are the precedent for exactly this job: copy their shape and docstring style.
WRITE NOTHING to disk. Return the Python source of ONE new function named ${p.fn}(pt=FIT_DEFAULT, drop=(...)) that composes the page and saves to os.path.join(OUT, "Lionel, Kenneth Resume - ${p.label}.docx").
Hard rules:
- SAME APPROVED TEXT, NEW READ ORDER. Every bullet list is an existing C.<KEY>_B[...] list (a slice of one is fine) and every meta an existing C.<KEY>. No new sentence, number, title, date, skill, language or tool. The one allowed addition is an optional SKILLS reselection (skills_constant): a new content.py constant that re-orders or subsets tokens already present in existing SKILLS_* lines. Never invent a skill to match the posting.
- Every entry keeps at least two bullets (bullet_check.py fails a one-bullet entry).
- Pick the base page whose read order is closest to this reader, then reorder for what the posting asks first. Markets/S&T pages keep MARKETS' employer-first shape (Kenneth 09-21).
- Blocks the fitter may need to drop go behind \`if "x" not in drop\`, and the default drop tuple holds the lowest-weight ones, as in the precedents.
- Docstring: base page, the posting in one line with today's date ${A.today} and "Kenneth 11-11: create me resumes for each of these job postings", numbered changes against the base with the reason each matches the posting, what is OFF by default, and which block to add back first if the fitter reports white.
- If the posting REQUIRES something the page cannot support (a language, a GPA above 3.8, a license, a grad window he is outside), it goes in gaps or flags, never on the page. GPA on every page stays "Expected 3.8" (Kenneth 11-04).
Also return: the order top to bottom, which posting asks the page covers and with which entry, honest gaps, eligibility with the verbatim text, and flags (pay under $20/hr, grad window, transcript or anything only Kenneth can supply).`

phase('Tailor')
const tailored = (await par(P.map(p => () =>
  agent(tailorPrompt(p), { label: `tailor:${p.slug}`, phase: 'Tailor', effort: 'high', schema: TAILOR })))).filter(Boolean)
if (tailored.length < P.length) log(`${P.length - tailored.length} posting(s) failed to tailor; they are not built`)
if (!tailored.length) return { pages: [], note: 'no posting tailored' }

// Barrier on purpose: every page edits the same make_all.py and needs Word COM, which cannot run twice at once.
phase('Build')
const built = await agent(`You are the build step for ${tailored.length} tailored resume pages. They share bin/resume/make_all.py and Word COM, so do them ONE AT A TIME in the order given.
For each page:
1. skills_constant, if present: confirm every token already appears in an existing SKILLS_* line in bin/resume/content.py. If yes, add the constant next to the other SKILLS_* constants with a one-line comment ("reselection only, Kenneth 11-11 tailoring"). If any token is new, do not add it and switch the function to the base page's SKILLS line.
2. Insert the function into make_all.py directly above the "# Tailored one-off pages" comment and add it to the TAILORED dict. Touch no other function.
3. Run \`py -3 bin/resume/bullet_check.py\`. On failure, fix only the new function.
4. Before every Word launch, read commit charge (ctypes kernel32.GlobalMemoryStatusEx). If commit is 94% or more, wait 60 s and recheck, up to 10 minutes, then stop and mark the remaining pages not_built. Word COM dies near 96% commit.
5. Run \`py -3 bin/resume/fit_one.py <fn>\`. OVERFLOW: move the lowest-weight remaining block into the default drop tuple and rerun. Slack note (too much white): try \`--add <block>\` with the first OFF block the docstring names; if it still fits one page, make it default (remove it from drop). At most 3 fit runs per page.
6. Read bin/resume/ats_check.py usage, run it on the new PDF if it takes a path, and record the result.
Never hand-edit a .docx, never change content.py text, never change another page. Report the PDF path, fitted pt, bottom slack, fit runs, final drop tuple and ats result per page.
Pages (JSON): ${JSON.stringify(tailored.map(t => ({ slug: t.slug, fn: t.fn, label: t.label, base: t.base_variant, skills_constant: t.skills_constant || null, python_source: t.python_source })))}`,
  { label: 'build', phase: 'Build', effort: 'medium', schema: BUILD })
const pages = ((built && built.pages) || [])
const ok = pages.filter(p => p.status === 'built' && p.pdf)
if (pages.length < tailored.length) log(`build reported ${pages.length} of ${tailored.length} pages`)
pages.filter(p => p.status !== 'built').forEach(p => log(`${p.slug}: ${p.status}${p.note ? ' - ' + p.note : ''}`))

phase('Verify')
const verified = ok.length ? await agent(`Adversarially verify ${ok.length} tailored resume PDFs. Assume each one carries a line that is not in the approved text until you have shown otherwise.
For each page:
1. Extract the PDF text with pypdf. Write a small deterministic script in your own scratch space that normalizes whitespace, line-wrap hyphens and smart quotes, then checks that every bullet and every entry line on the page traces to text in bin/resume/content.py. Report every line that does not trace, verbatim.
2. Confirm one page, the contact line matches content.py CONTACT, and the GPA reads "Expected GPA: 3.8 / 4.0".
3. Read the posting file. Name its top 3 asks and where each lands on the page (section and position). A page that buries the posting's first ask is a note, not a hold.
4. A posting requirement the page cannot support is a note. Never fix it by adding a claim.
Do NOT edit content.py, make_all.py or any page. A line that does not trace = verdict hold.
Pages (JSON): ${JSON.stringify(ok.map(p => { const t = tailored.find(x => x.slug === p.slug) || {}; const src = P.find(x => x.slug === p.slug) || {}; return { slug: p.slug, pdf: p.pdf, posting: src.file, order: t.order } }))}`,
  { label: 'verify', phase: 'Verify', effort: 'high', schema: VERIFY }) : null
const V = (verified && verified.results) || []

return {
  pages: tailored.map(t => {
    const b = pages.find(p => p.slug === t.slug) || {}
    const v = V.find(r => r.slug === t.slug) || {}
    return {
      slug: t.slug, label: t.label, base: t.base_variant, pdf: b.pdf || null, status: b.status || 'not_built',
      pt: b.pt, slack_in: b.slack_in, ats: b.ats, verdict: v.verdict || 'unverified', untraced: v.untraced_lines || [],
      top_asks: v.top_asks || [], eligibility: t.eligibility, flags: t.flags, gaps: t.gaps, order: t.order,
    }
  }),
}
