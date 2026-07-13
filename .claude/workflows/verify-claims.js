/**
 * verify-claims  —  JARVIS Workflow-tool script  (the verify-by-default primitive)
 * ------------------------------------------------------------------
 * Adversarial verification. Takes a set of load-bearing claims (or a brief to
 * extract them from) and, for EACH claim, spawns N independent skeptics whose
 * only job is to REFUTE it. A claim survives only if it does NOT draw a majority
 * of refutations. This is the reusable version of the find -> verify -> synthesize
 * shape that deal-deep-dive already runs by hand: call it from any research/intel
 * workflow before Kenneth acts on the output, or run it standalone on a brief.
 *
 * WHY: single-vote agents assert; nobody refutes. That is exactly the
 * "weak verification -> incomplete/plausible-but-wrong work declared done"
 * failure mode (see the false-green .tsbuildinfo gate). This makes refutation
 * the default gate on claims that carry money or reputation.
 *
 * INVOCATION (inline, from another workflow):
 *   const v = await workflow('verify-claims', { brief_path: mercedes.brief_path, context: 'Auctus lead' });
 *   // or with explicit claims:
 *   const v = await workflow('verify-claims', { claims: ['Acme did $40M rev in 2025', ...] });
 *
 * INVOCATION (standalone, Workflow tool):
 *   Workflow({ name: 'verify-claims', args: { brief_path: 'JARVIS/wiki/raw/agents/ford/2026-07-12-foo.md' } })
 *
 * ARGS:
 *   claims          string[]  explicit claims to verify (skips extraction)
 *   brief_path      string    a brief to extract load-bearing claims from (used if claims omitted)
 *   context         string    optional framing passed to every refuter
 *   votersPerClaim  number    skeptics per claim (default 3)
 *
 * RETURNS: { total, confirmed:[{claim,refutes,of,verdicts}], refuted:[...] }
 * FAIL-CLOSED: on a tie or thin evidence the refuter defaults to refuted=true,
 * so an unverifiable claim lands in `refuted`, never silently in `confirmed`.
 */

export const meta = {
  name: 'verify-claims',
  description: 'Adversarially verify load-bearing claims — N skeptics refute each; majority-refute kills it',
  phases: [
    { title: 'extract', detail: 'pull load-bearing claims from the brief (skipped if claims passed)' },
    { title: 'verify', detail: 'N independent refuters per claim; majority-refute = killed' },
  ],
};

const CLAIMS = {
  type: 'object',
  properties: { claims: { type: 'array', items: { type: 'string' } } },
  required: ['claims'],
};

const VERDICT = {
  type: 'object',
  properties: {
    refuted:    { type: 'boolean', description: 'true = the claim is wrong, misleading, outdated, or unsupportable' },
    confidence: { type: 'number',  description: '0-100 confidence in the refuted verdict' },
    reason:     { type: 'string',  description: 'one sentence: the single strongest point for/against' },
    sources:    { type: 'array', items: { type: 'string' }, description: 'URLs or citations consulted' },
  },
  required: ['refuted', 'reason'],
};

const voters = (args && args.votersPerClaim) || 3;
const ctx = (args && args.context) ? String(args.context) : '';
let claims = (args && Array.isArray(args.claims)) ? args.claims.slice() : [];

// ── PHASE 1 — extract load-bearing claims (only if none were passed) ─────────
phase('extract');
if (!claims.length && args && args.brief_path) {
  const ex = await agent(
    `Read the brief at ${args.brief_path} in full. Extract every LOAD-BEARING factual claim — ` +
      `the ones a decision would actually rest on: numbers, named entities, causal assertions, ` +
      `market/competitive facts. Ignore hedges, opinions, and restated context. Return each as ` +
      `one self-contained sentence (a refuter must be able to check it without the rest of the brief).`,
    { label: 'extract-claims', phase: 'extract', schema: CLAIMS }
  );
  claims = (ex && ex.claims) || [];
}
if (!claims.length) {
  throw new Error('verify-claims: nothing to verify — pass args.claims[] or args.brief_path.');
}
log(`verify-claims: verifying ${claims.length} claim(s) with ${voters} refuter(s) each.`);

// ── PHASE 2 — adversarial refutation, per claim, in parallel ─────────────────
phase('verify');
const results = await pipeline(
  claims,
  (claim) => parallel(Array.from({ length: voters }, (_, i) => () =>
    agent(
      `You are an adversarial fact-checker. Your job is to REFUTE the claim below, not to confirm it. ` +
        `Search for disconfirming evidence, contradicting sources, or reasons it is wrong, misleading, ` +
        `outdated, or unsupportable. ${ctx ? 'Context: ' + ctx + '. ' : ''}` +
        `CLAIM: "${claim}". ` +
        `Only set refuted=false if, after a genuine attempt, you cannot refute it AND independent sources ` +
        `positively support it. Default to refuted=true when evidence is thin, single-source, or you are ` +
        `uncertain — an unverifiable claim is not a confirmed one. Cite what you consulted.`,
      { label: `refute:${claim.slice(0, 40)}#${i + 1}`, phase: 'verify', schema: VERDICT }
    )
  )).then(votes => {
    const v = votes.filter(Boolean);
    const refutes = v.filter(x => x.refuted).length;
    // fail-closed: if every voter errored (v.length === 0) treat as killed
    const killed = v.length === 0 ? true : refutes > v.length / 2;
    return { claim, killed, refutes, of: v.length, verdicts: v };
  })
);

const flat = results.filter(Boolean);
const refuted = flat.filter(r => r.killed);
const confirmed = flat.filter(r => !r.killed);
log(`verify-claims: ${confirmed.length} survived, ${refuted.length} refuted (of ${flat.length}).`);

return {
  workflow: 'verify-claims',
  total: flat.length,
  confirmed: confirmed.map(({ claim, refutes, of, verdicts }) => ({ claim, refutes, of, verdicts })),
  refuted:   refuted.map(({ claim, refutes, of, verdicts }) => ({ claim, refutes, of, verdicts })),
};
