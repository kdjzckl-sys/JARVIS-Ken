/* Mutation test for the recipe test plans: does each plan actually bite?
 *
 * A green harness run proves a recipe meets its plan. It does not prove the
 * plan asserts anything meaningful. This writes broken copies of each recipe
 * (mutants) to a temp folder and runs the harness on them. Every mutant whose
 * mutation touches code the plan exercises must FAIL. A mutant that passes is
 * a hole in that recipe's plan.
 *
 * Mutations (applied only inside <script> blocks, never to the test plan):
 *   no-escape : the string 'Escape' in key handlers becomes 'Escape_' (Escape stops working)
 *   no-focus  : every `.focus(` call becomes `.blur(` (focus management breaks)
 *   no-aria   : setAttribute('aria-*' ...) calls are dropped (state stops being exposed)
 *
 * Usage: node .claude/skills/ui-libraries/recipes/mutate.mjs [--engines chromium]
 */
import { readFileSync, writeFileSync, mkdirSync, readdirSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import path from 'node:path';
import os from 'node:os';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const OUT = path.join(os.tmpdir(), 'ui-libraries-mutants');
mkdirSync(OUT, { recursive: true });
const engines = process.argv.includes('--engines') ? process.argv[process.argv.indexOf('--engines') + 1] : 'chromium';

const MUTATIONS = {
  'no-escape': (js) => js.replace(/(['"])Escape\1/g, "$1Escape_$1"),
  'no-focus': (js) => js.replace(/\.focus\(/g, '.blur('),
  'no-aria': (js) => js.replace(/\.setAttribute\(\s*(['"])aria-[a-z]+\1\s*,[^;]*?\);?/g, 'void 0;'),
};

/* Mutate script bodies only; leave <script type="application/json" id="recipe-test"> alone. */
function mutate(html, fn) {
  return html.replace(/<script(?![^>]*application\/json)([^>]*)>([\s\S]*?)<\/script>/g, (m, attrs, body) => `<script${attrs}>${fn(body)}</script>`);
}

/* Optional filter: pass recipe basenames (e.g. dialog.html sheet.html) to mutate only those,
   so a RAM-constrained box can run the suite in chunks. */
const only = process.argv.slice(2).filter((a) => a.endsWith('.html')).map((a) => path.basename(a));
const recipes = readdirSync(HERE).filter((f) => f.endsWith('.html') && (!only.length || only.includes(f))).sort();
const rows = [];
for (const r of recipes) {
  const src = readFileSync(path.join(HERE, r), 'utf8');
  for (const [name, fn] of Object.entries(MUTATIONS)) {
    const mutated = mutate(src, fn);
    if (mutated === src) { rows.push([r, name, 'n/a (mutation changed nothing)']); continue; }
    const f = path.join(OUT, `${r.replace('.html', '')}--${name}.html`);
    writeFileSync(f, mutated);
    /* Run normal first, then --floor. Native platform behavior (dialog cancel, popover
       light-dismiss) can make a JS mutation invisible on modern engines; the iOS 15
       path is where the JS is the only implementation, so the mutant must die there. */
    let caught = false, why = '', where = '';
    for (const extra of [[], ['--floor']]) {
      const res = spawnSync(process.execPath, [path.join(HERE, 'run.mjs'), '--engines', engines, ...extra, f], { encoding: 'utf8', timeout: 240000 });
      if (res.status !== 0) {
        caught = true; where = extra.length ? ' [floor]' : '';
        why = (res.stdout.split('\n').find((l) => /step \d+:|console:|<48px/.test(l)) || '').trim().slice(0, 100);
        break;
      }
    }
    rows.push([r, name, caught ? `CAUGHT${where}  ${why}` : 'SURVIVED (plan does not test this)']);
  }
}
for (const [r, n, v] of rows) console.log(`${r.padEnd(26)} ${n.padEnd(10)} ${v}`);
const survived = rows.filter((x) => x[2].startsWith('SURVIVED')).length;
const applicable = rows.filter((x) => !x[2].startsWith('n/a')).length;
console.log(`${applicable - survived}/${applicable} mutants caught.`);
process.exit(survived ? 1 : 0);
