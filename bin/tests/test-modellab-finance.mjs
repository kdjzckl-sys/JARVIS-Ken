// Tests for the modellab finance family: the `number` grader and the battery's finance answers. No network.
//   node bin/tests/test-modellab-finance.mjs
//   GRADE_MJS=<mutated copy> node bin/tests/test-modellab-finance.mjs      (mutant runs)
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const lab = path.resolve(here, '..', 'modellab');
const G = await import(pathToFileURL(process.env.GRADE_MJS || path.join(lab, 'lib', 'grade.mjs')).href);
const battery = JSON.parse(fs.readFileSync(path.join(lab, 'evals', 'battery.json'), 'utf8'));
const task = (id) => battery.tasks.find((x) => x.id === id);

let pass = 0, fail = 0;
function t(name, fn) {
  try { fn(); pass++; console.log('ok   ' + name); } catch (e) { fail++; console.log('FAIL ' + name + '\n     ' + e.message); }
}
const ok = (id, text) => G.grade(task(id), text).pass;

t('lastNumber reads money the way models write it', () => {
  assert.equal(G.lastNumber('$50,000'), 50000);
  assert.equal(G.lastNumber('10,000,000'), 10000000);
  assert.equal(G.lastNumber('−600,000'), -600000);   // unicode minus
  assert.equal(G.lastNumber('-$600,000'), -600000);
  assert.equal(G.lastNumber('4.56.'), 4.56);
  assert.equal(G.lastNumber('50k'), 50000);
  assert.equal(G.lastNumber('1.2m'), 1200000);
  assert.equal(G.lastNumber('The answer is 200.'), 200);
  assert.equal(G.lastNumber('no digits here'), null);
});

t('lastNumber takes the LAST number, so shown working ends on the answer', () => {
  assert.equal(G.lastNumber('6.5 x 0.0001 x 10,000,000 = 6,500'), 6500);
  assert.equal(G.lastNumber('4.56 more or less'), 4.56);              // "m" inside a word is not millions
});

t('convexity: the 10x slip the Interview Desk made FAILS, the right answer passes', () => {
  assert.equal(ok('finance.convexity', '5,000'), false);
  assert.equal(ok('finance.convexity', '$5000'), false);
  assert.equal(ok('finance.convexity', '500000'), false);
  assert.equal(ok('finance.convexity', '50,000'), true);
  assert.equal(ok('finance.convexity', '$50,000'), true);
  assert.equal(ok('finance.convexity', '50000.00'), true);
});

t('convexity total: the sign is graded', () => {
  assert.equal(ok('finance.convexity_total', '-600,000'), true);
  assert.equal(ok('finance.convexity_total', '−$600,000'), true);
  assert.equal(ok('finance.convexity_total', '600,000'), false);       // a loss reported as a gain
  assert.equal(ok('finance.convexity_total', '-650,000'), false);      // forgot the convexity add-back
  assert.equal(ok('finance.convexity_total', '-700,000'), false);      // subtracted it instead
});

t('dv01, put-call parity and expected value hold their tolerances', () => {
  assert.equal(ok('finance.dv01', '6,500'), true);
  assert.equal(ok('finance.dv01', '650'), false);
  assert.equal(ok('finance.dv01', '65,000'), false);
  assert.equal(ok('finance.put_call_parity', '4.56'), true);
  assert.equal(ok('finance.put_call_parity', '4.5615'), true);
  assert.equal(ok('finance.put_call_parity', '4.58'), false);
  assert.equal(ok('finance.put_call_parity', '2.00'), false);          // ignored discounting: 7 - 50 + 50 - 5
  assert.equal(ok('finance.expected_value', '200'), true);
  assert.equal(ok('finance.expected_value', '$200.00'), true);
  assert.equal(ok('finance.expected_value', '420'), false);
  assert.equal(ok('finance.expected_value', '-200'), false);
});

t('no number at all fails with a reason', () => {
  const r = G.grade(task('finance.dv01'), 'I cannot compute that.');
  assert.equal(r.pass, false);
  assert.match(r.detail, /no number/);
});

t('battery answers recomputed from the formulas (a typo in the battery fails here)', () => {
  const P = 10_000_000, D = 6.5, C = 100, dy = 0.01;
  assert.equal(task('finance.dv01').expect.value, P * D * 0.0001);
  assert.ok(Math.abs(task('finance.convexity').expect.value - 0.5 * C * dy ** 2 * P) < 1e-6);
  assert.ok(Math.abs(task('finance.convexity_total').expect.value - (-D * dy * P + 0.5 * C * dy ** 2 * P)) < 1e-6);
  const put = 7 - 50 + 50 * Math.exp(-0.05 * 1);
  assert.equal(task('finance.put_call_parity').expect.value, Math.round(put * 100) / 100);
  assert.ok(Math.abs(task('finance.expected_value').expect.value - (0.35 * 1200 - 0.55 * 400)) < 1e-9);
});

t('finance prompts stay public and synthetic (no names, no firms, no repo paths)', () => {
  for (const x of battery.tasks.filter((y) => y.family === 'finance')) {
    assert.doesNotMatch(x.prompt, /Kenneth|Auctus|Seton|JARVIS|[A-Z]:\\|\/Users\//, x.id);
    assert.equal(x.expect.type, 'number', x.id);
    assert.ok(x.max_tokens >= 1024, `${x.id}: thinking models need room or they return empty`);
  }
});

console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
