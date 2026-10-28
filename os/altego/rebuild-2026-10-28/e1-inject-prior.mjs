// E1 (rebuild 2026-10-28): write prior-constants.json into alt-ego-app.html at the
// /*__PRIOR_CONSTANTS__*/ marker (or replace a previously injected block, so a refit
// of the constants is one command). P is NOT taken from the JSON (R3's 0.25): the app
// uses CHART_PRIOR_STRENGTH (Kenneth: P = 1); D comes from the JSON (4).
// Usage: node os/altego/rebuild-2026-10-28/e1-inject-prior.mjs [appRoot=C:/Users/lionelke/Downloads/altego-wt/birth]
import fs from 'node:fs';
const ROOT = (process.argv[2] || 'C:/Users/lionelke/Downloads/altego-wt/birth').replace(/\/$/, '');
const app = ROOT + '/alt-ego-app.html';
const c = JSON.parse(fs.readFileSync(new URL('./prior-constants.json', import.meta.url), 'utf8'));
const model = { source: 'prior-constants.json (' + c.generatedBy + ', timeKnownShare ' + c.timeKnownShare + ')',
  D: c.D, normalise: 'zscore', MU: c.MU, SD: c.SD, KW0: c.KW0, C0: c.C0, PH0: c.PH0 };
for (const k of c.archetypeOrder) for (const t of ['MU', 'SD', 'KW0']) if (typeof model[t][k] !== 'number') throw new Error(t + ' missing ' + k);
for (let K = 1; K <= 20; K++) if (!model.PH0[K]) throw new Error('PH0 missing K=' + K);
const lit = '/*__PRIOR_CONSTANTS__*/' + JSON.stringify(model) + '/*__END_PRIOR_CONSTANTS__*/';
let html = fs.readFileSync(app, 'utf8');
const re = /\/\*__PRIOR_CONSTANTS__\*\/[\s\S]*?(\/\*__END_PRIOR_CONSTANTS__\*\/|null)/;
if (!re.test(html)) throw new Error('marker not found');
html = html.replace(re, () => lit);
fs.writeFileSync(app, html);
console.log('injected', lit.length, 'chars; D', model.D, 'C0', model.C0);
