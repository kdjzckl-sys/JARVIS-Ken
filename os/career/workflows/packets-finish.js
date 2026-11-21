export const meta = {
  name: 'outcry-packets-finish',
  description: 'Finish owed application packets: adversarial claims review of drafted-but-unreviewed packets, then build and review owed ones. The target list comes from role-file frontmatter (wfloop computes it in code). Drafts only; Kenneth submits every one',
  whenToUse: 'Scheduled by os/forge/wfloop (loop outcry-packets-finish) or by hand with explicit lists. Catches what the S&T and jobs sweeps leave behind: their packet step skips class-year misses and anything past its cap',
  phases: [
    { title: 'Review', detail: 'claims traced to the attached resume PDF, fixed in place (hunter, opus high)' },
    { title: 'Build', detail: 'owed packets per ROLE-SPEC (hunter, sonnet high), then the same review (opus high)' },
  ],
}
// args: { today, review: [slug], build: [{ slug, note? }], max_parallel?: 3 }
// Built from the 2026-11-21 inline run (13 packets, 0 holds): finders cheap, judges dear.
const A = args || {}
const TODAY = A.today
if (!TODAY) throw new Error('pass args.today')
const REVIEW_SLUGS = A.review || []
const BUILD = (A.build || []).map(b => typeof b === 'string' ? { slug: b, note: '' } : b)
if (!REVIEW_SLUGS.length && !BUILD.length) return { ready: [], hold: [], failed: [], note: 'nothing owed' }
const MAXP = A.max_parallel || 3
async function par(thunks) {
  const out = new Array(thunks.length).fill(null)
  let next = 0
  const worker = async () => { while (next < thunks.length) { const k = next++; try { out[k] = await thunks[k]() } catch (e) { out[k] = null } } }
  await Promise.all(Array.from({ length: Math.min(MAXP, thunks.length) }, worker))
  return out
}
const REVIEW = {
  type: 'object',
  properties: { slug: { type: 'string' }, claims_checked: { type: 'number' }, fixed: { type: 'array', items: { type: 'string' } }, verdict: { type: 'string', enum: ['clean', 'fixed', 'hold'] }, hold_reason: { type: 'string' }, ats: { type: 'string', description: 'ATS result if it was pending, else "not pending"' } },
  required: ['slug', 'claims_checked', 'fixed', 'verdict'],
}
const PACKET = {
  type: 'object',
  properties: { slug: { type: 'string' }, packet_path: { type: 'string' }, resume_pdf: { type: 'string' }, claims: { type: 'array', items: { type: 'string' } } },
  required: ['slug', 'packet_path', 'resume_pdf', 'claims'],
}
const HARD = 'Kenneth submits every application himself: never open, log into or touch a portal, never create an account. Edit only the role file named. Never fake a graduation date: his is May 2029; apply-regardless-of-class-year means the real date goes on the form. Never spawn claude processes; do the work in this agent.'
const review = slug => agent(`Adversarial claims review of the packet in areas/career/roles/${slug}.md (its "## Packet" section; the resume PDF to attach is named there). Extract every claim about Kenneth and trace each to the TEXT of that PDF (read it with pypdf; variants drop entries). Any claim not literally supported: fix it in place in the role file (cut it or restate it in the PDF's words) and list it. Packets have rounded claims past the resume on six sweeps running; assume this one does until shown otherwise.
If the role file shows the ATS check as pending, run the checker in bin/resume/ (read its usage first) on that PDF and record the result in the role file.
On clean or fixed, set reviewed: "${TODAY}" in the frontmatter. Verdict hold (with hold_reason) only when a fix needs Kenneth's input. ${HARD}`,
  { agentType: 'hunter', model: 'opus', effort: 'high', label: `review:${slug}`, phase: 'Review', schema: REVIEW })

phase('Review')
const reviewed = await par(REVIEW_SLUGS.map(s => () => review(s)))
phase('Build')
const built = await par(BUILD.map(({ slug, note }) => async () => {
  const p = await agent(`Build a complete, ready-to-submit packet for role file areas/career/roles/${slug}.md per areas/career/ROLE-SPEC.md: resume variant, tailored bullets, short-answer bank, cover letter if the program asks, and the availability line. Re-read the posting first-party first and confirm it is still open, its close date and every question it asks; if it closed, set status: closed with a dated log line and stop. ${note || ''}
Every claim about Kenneth must appear in the TEXT of the resume PDF you attach (read it with pypdf; variants drop entries). Never round a number or scope past it. Set packet: drafted in the frontmatter. ${HARD}`,
    { agentType: 'hunter', model: 'sonnet', effort: 'high', label: `packet:${slug}`, phase: 'Build', schema: PACKET })
  if (!p) return { slug, verdict: 'build_failed' }
  const r = await review(slug)
  return r ? { ...r, built: true } : { slug, verdict: 'review_failed', built: true }
}))
const all = [...reviewed.map((r, k) => r || { slug: REVIEW_SLUGS[k], verdict: 'review_failed' }), ...built.map((r, k) => r || { slug: BUILD[k].slug, verdict: 'build_failed' })]
const failed = all.filter(r => /failed/.test(r.verdict)).map(r => r.slug)
if (failed.length) log(`${failed.length} packet(s) failed: ${failed.join(', ')}`)
return {
  ready: all.filter(r => r.verdict === 'clean' || r.verdict === 'fixed').map(r => ({ slug: r.slug, verdict: r.verdict, claims: r.claims_checked, fixed: (r.fixed || []).length, built: !!r.built })),
  hold: all.filter(r => r.verdict === 'hold').map(r => ({ slug: r.slug, why: r.hold_reason })),
  failed,
}
