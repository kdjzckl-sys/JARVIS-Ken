// Tests for bin/modellab/scout.mjs pure helpers. No network, no files written.
//   node bin/tests/test-modellab-scout.mjs
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const lab = path.resolve(here, '..', 'modellab');
const S = await import(pathToFileURL(path.join(lab, 'scout.mjs')).href);

let pass = 0, fail = 0;
function t(name, fn) {
  try { fn(); pass++; console.log('ok   ' + name); } catch (e) { fail++; console.log('FAIL ' + name + '\n     ' + e.message); }
}

const isOpen = S.compileOpenWeight(JSON.parse(fs.readFileSync(path.join(lab, 'open-weight.json'), 'utf8')));

t('open-weight: published-weight chat families count', () => {
  for (const id of ['google/gemma-4-31b-it', 'openai/gpt-oss-20b', 'nvidia/nemotron-3.5-lightning-30b-a3b',
    'meta/llama-3.3-70b-instruct', 'qwen/qwen3-235b-a22b', 'deepseek-ai/deepseek-v4-pro-0813', 'moonshotai/kimi-k3',
    'mistral-small-latest', 'gpt-oss-120b', 'llama3.1-8b']) assert.ok(isOpen(id), id);
});
t('open-weight: closed models do not count', () => {
  for (const id of ['gemini-3.5-flash-lite', 'mistral-medium-latest', 'mistral-large-latest', 'magistral-medium-latest'])
    assert.ok(!isOpen(id), id);
});
t('open-weight: non-chat ids are excluded even from open labs', () => {
  for (const id of ['nvidia/nv-embedqa-e5-v5', 'meta/llama-guard-4-12b', 'nvidia/llama-3.2-nv-rerankqa-1b-v2', 'meta/llama-3.2-90b-vision-instruct'])
    assert.ok(!isOpen(id), id);
});

const route = (body) => `const NVIDIA_URL = "https://integrate.api.nvidia.com/v1/chat/completions";\n${body}`;
t('cockpit: env override wins over the code default', () => {
  const c = S.parseCockpitConsumers([{ rel: '/api/a', text: route('const NVIDIA_MODEL = process.env.NVIDIA_A_MODEL || "meta/llama-3.3-70b-instruct";') }],
    'NVIDIA_API_KEY=nvapi-SECRET\nNVIDIA_A_MODEL=google/gemma-4-31b-it\n');
  assert.equal(c.length, 1);
  assert.equal(c[0].model, 'google/gemma-4-31b-it');
  assert.equal(c[0].source, '.env.local');
});
t('cockpit: missing override falls back to the code default', () => {
  const c = S.parseCockpitConsumers([{ rel: '/api/b', text: route('const NVIDIA_MODEL = process.env.NVIDIA_B_MODEL || "meta/llama-3.3-70b-instruct";') }], '');
  assert.equal(c[0].model, 'meta/llama-3.3-70b-instruct');
  assert.equal(c[0].source, 'code default');
});
t('cockpit: never carries a key value anywhere in its output', () => {
  const c = S.parseCockpitConsumers([{ rel: '/api/a', text: route('const NVIDIA_MODEL = process.env.NVIDIA_API_KEY || "x/y";') }],
    'NVIDIA_API_KEY=nvapi-SECRET\n');
  assert.ok(!JSON.stringify(c).includes('SECRET'));
});
t('cockpit: routes that do not call NVIDIA are ignored', () => {
  const c = S.parseCockpitConsumers([{ rel: '/api/c', text: 'const MODEL = process.env.X_MODEL || "claude-x";' }], '');
  assert.equal(c.length, 0);
});

t('mirror: reads the agents block and stops at the next top-level key', () => {
  const m = S.parseVoiceMirror('foo: 1\nagents:\n  bmw:\n    provider: gemini\n    model: gemini-3.5-flash-lite\n  nissan:\n    provider: custom\n    model: mistral-large-latest\norchestrator:\n  x:\n    model: nope\n');
  assert.deepEqual(Object.keys(m), ['bmw', 'nissan']);
  assert.equal(m.nissan.model, 'mistral-large-latest');
});

t('diff: added and removed', () => {
  assert.deepEqual(S.diffIds(['a', 'b'], ['b', 'c']), { added: ['c'], removed: ['a'] });
});

t('detScores: the latest run wins, and errored calls are not wrong answers', () => {
  const s = S.detScores([
    { stamp: '2026-08-30', rows: [{ provider: 'n', model: 'm', graded: 'deterministic', ok: true, pass: false }] },
    { stamp: '2026-08-31', rows: [
      { provider: 'n', model: 'm', graded: 'deterministic', ok: true, pass: true },
      { provider: 'n', model: 'm', graded: 'deterministic', ok: false, pass: false },   // 429: excluded
      { provider: 'n', model: 'm', graded: 'judged', ok: true, pass: false } ] },
  ]);
  assert.equal(s.get('n:m').det_pass, 1);
  assert.equal(s.get('n:m').det_n, 1);
});

const P = (model, kind, pinned = true) => ({ provider: 'nvidia', model, kind, alive: kind === 'ok', pinned });
t('confirm: gone is broken at once', () => {
  assert.equal(S.confirmBroken([P('a', 'gone')], []).length, 1);
});
t('confirm: a 429 is never broken', () => {
  assert.equal(S.confirmBroken([P('a', 'rate_limited')], [P('a', 'rate_limited')]).length, 0);
});
t('confirm: a first hang is suspect, a repeated hang is broken', () => {
  assert.equal(S.confirmBroken([P('a', 'hang')], []).length, 0);
  assert.equal(S.confirmBroken([P('a', 'hang')], [P('a', 'hang')]).length, 1);
});
t('confirm: yesterday rate-limited + today hang is a FIRST failure, not a repeat', () => {
  assert.equal(S.confirmBroken([P('a', 'hang')], [P('a', 'rate_limited')]).length, 0);
});
t('confirm: an unpinned candidate never raises an alert', () => {
  assert.equal(S.confirmBroken([P('a', 'gone', false)], []).length, 0);
});

t('rank: benched beats unbenched, then faster wins; closed and dead are dropped', () => {
  const probes = [
    { provider: 'nvidia', model: 'google/gemma-4-31b-it', alive: true, ms: 1500, roles: [] },
    { provider: 'nvidia', model: 'openai/gpt-oss-20b', alive: true, ms: 900, roles: [] },
    { provider: 'nvidia', model: 'qwen/qwen3-x', alive: true, ms: 400, roles: [] },
    { provider: 'gemini', model: 'gemini-3.5-flash-lite', alive: true, ms: 100, roles: [] },
    { provider: 'nvidia', model: 'moonshotai/kimi-k3', alive: false, ms: 50, roles: [] },
  ];
  const scores = new Map([['nvidia:openai/gpt-oss-20b', { det_pass: 0.8, det_n: 9, stamp: 's' }]]);
  const r = S.rankAlive(probes, scores, isOpen).map((x) => x.model);
  assert.deepEqual(r, ['openai/gpt-oss-20b', 'qwen/qwen3-x', 'google/gemma-4-31b-it']);
});

t('fingerprint: order-independent, so an unchanged break does not re-alert', () => {
  assert.equal(S.fingerprint([P('b', 'gone'), P('a', 'hang')]), S.fingerprint([P('a', 'hang'), P('b', 'gone')]));
  assert.notEqual(S.fingerprint([P('a', 'gone')]), S.fingerprint([P('a', 'hang')]));
});

console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
