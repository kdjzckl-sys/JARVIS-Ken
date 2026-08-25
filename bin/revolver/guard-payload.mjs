#!/usr/bin/env node
/**
 * Egress guard, callable from outside Node.
 *
 * Reads a payload on stdin, prints one JSON verdict on stdout, exits 0 when the
 * payload is clean and 2 when it is not.
 *
 * Why this exists: until 2026-08-23 lib/guard.mjs was wired into ONE caller --
 * bin/revolver, which is staged, unratified and holds no keys. The lane that
 * actually carries traffic is jarvis-voice -> Hermes -> a third-party provider,
 * and it had no egress screening at all. Not a weak guard on the live lane: no
 * guard. This shim exists so the Python dispatcher can reuse the same rules
 * rather than growing a second, drifting copy of them.
 *
 * The identity denylist (lib/denylist.mjs, Ultron P1-1) is built here and merged
 * with the static terms, so the live lane gets the prospect names too.
 *
 * Usage:
 *   echo "<payload>" | node bin/revolver/guard-payload.mjs [--max-chars N]
 *
 * Exit codes:
 *   0  clean         (warnings may still be present -- check .warnings)
 *   2  blocked       (.findings names the rules)
 *   3  internal error (treat as blocked; a guard that errors open is not a guard)
 */

import * as guard from './lib/guard.mjs';
import * as deny from './lib/denylist.mjs';
import { REPO_ROOT } from './lib/keys.mjs';

function readStdin() {
  return new Promise((resolve, reject) => {
    let buf = '';
    process.stdin.setEncoding('utf8');
    process.stdin.on('data', (d) => { buf += d; });
    process.stdin.on('end', () => resolve(buf));
    process.stdin.on('error', reject);
  });
}

async function main() {
  const argv = process.argv.slice(2);
  const maxIdx = argv.indexOf('--max-chars');
  const maxChars = maxIdx >= 0 ? Number(argv[maxIdx + 1]) : undefined;

  const payload = await readStdin();

  // A denylist that failed to build is a THINNER guard, and silently thinning
  // the guard is the failure this whole file exists to prevent. Surface it.
  let terms = [];
  let denyProblems = [];
  try {
    const d = deny.identityTerms({ repoRoot: REPO_ROOT });
    terms = d.terms;
    denyProblems = d.problems;
  } catch (e) {
    denyProblems = ['denylist build threw: ' + e.message];
  }

  const opts = { identityTerms: terms };
  if (Number.isFinite(maxChars)) opts.maxChars = maxChars;

  const v = guard.scan(payload, opts);
  const verdict = {
    ok: v.ok,
    chars: v.chars,
    findings: v.findings,
    warnings: v.warnings,
    denylistTerms: terms.length,
    denylistProblems: denyProblems,
  };
  process.stdout.write(JSON.stringify(verdict));
  process.exit(v.ok ? 0 : 2);
}

main().catch((e) => {
  process.stdout.write(JSON.stringify({
    ok: false,
    findings: [{ rule: 'guard.shim', why: 'guard shim failed: ' + e.message, line: 0, view: 'literal', excerpt: '' }],
    warnings: [],
    denylistTerms: 0,
    denylistProblems: [],
  }));
  process.exit(3);
});
