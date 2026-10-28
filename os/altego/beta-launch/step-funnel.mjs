#!/usr/bin/env node
// Per-screen drop-off readout (rebuild 2026-10-28, seat E3). Class C: no model.
// Reads GET /api/events/steps (admin): people, not events; test traffic excluded
// by default (app_view demo, props.debug, landing via=test-epN).
//
//   node os/altego/beta-launch/step-funnel.mjs [--base URL] [--days 7 | --from YYYY-MM-DD --to YYYY-MM-DD]
//        [--via any|untagged|tagged|kenneth-ep41|card:sage] [--include-test] [--save out.json] [--json]
//   node os/altego/beta-launch/step-funnel.mjs --fixture saved.json      (render a saved response, offline)
//   node os/altego/beta-launch/step-funnel.mjs --selftest                (offline fixture test)
//   node os/altego/beta-launch/step-funnel.mjs --selftest-live --base http://127.0.0.1:3079
//        posts synthetic events (per-event anonId), reads the stored ROWS back from the
//        DB named by DATABASE_URL (must be the smoke branch, refuses prod), checks the
//        endpoint deltas, then deletes its own rows. A 204 is never taken as proof.
//
// Token: ALTEGO_ADMIN_TOKEN, else ADMIN_TOKEN from Alt.-Ego-/server/.env. Never printed.
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { randomBytes } from 'node:crypto';
import { createRequire } from 'node:module';

const ENV_PATH = 'C:/Users/lionelke/Downloads/Alt.-Ego-/server/.env';
const PROD_HOST_MARK = 'ep-wild-dew';   // prod Neon endpoint: the live self-test refuses it
const args = process.argv.slice(2);
const has = (k) => args.includes(k);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 && args[i + 1] ? args[i + 1] : d; };

// Canonical screen order. Birth-first flow: aligning/birth/chart/rc* come before p1;
// in the test-first flow they are simply empty rows (or post-reveal for birth/chart).
export const ORDER = [
  'birth', 'birth_time', 'birth_place', 'chart', 'reconfirm', 'rc1', 'rc2', 'rc3', 'aligning',
  ...Array.from({ length: 8 }, (_v, i) => 'p' + (i + 1)),
  'ph0', ...Array.from({ length: 20 }, (_v, i) => 'ph' + (i + 1)),
  ...Array.from({ length: 8 }, (_v, i) => 'sh' + (i + 1)),
  'reveal'
];
const STAGES = ['landing_view', 'landing_cta_click', 'app_view', 'gate_view', 'guest_start', 'intake_start',
  'intake_birth_submit', 'intake_birth_error', 'chart_computed', 'early_stop_view', 'early_stop_choice',
  'test_resume', 'reveal_view', 'save_gate_view', 'signin_request', 'signin_complete', 'intake_complete'];

function envVal(name) {
  try {
    const env = readFileSync(ENV_PATH, 'utf8');
    return ((env.match(new RegExp('^' + name + '=(.*)$', 'm')) || [])[1] || '').trim().replace(/^["']|["']$/g, '');
  } catch (_e) { return ''; }
}
const pct = (a, b) => (b ? Math.round((100 * a) / b) + '%' : '-');
const pad = (s, n) => String(s).padStart(n);

// ---- render (pure: data in, lines out) ---------------------------------------
export function render(j) {
  const out = [];
  const stage = Object.fromEntries((j.stages || []).map(r => [r.name, r.people]));
  const starters = stage.intake_start || 0;
  const landing = stage.landing_view || 0;
  out.push(`range ${j.range && j.range.from} -> ${j.range && j.range.to}   via=${j.via}   people=${j.people}   excluded test browsers=${j.excluded_people}${j.include_test ? '   (TEST TRAFFIC INCLUDED)' : ''}`);
  out.push('');
  out.push('STAGES (distinct browsers)            people  of landing  of starters');
  for (const n of STAGES) {
    if (stage[n] === undefined) continue;
    out.push(`  ${n.padEnd(34)} ${pad(stage[n], 6)}  ${pad(pct(stage[n], landing), 9)}  ${pad(pct(stage[n], starters), 11)}`);
  }
  if ((j.breakdowns || []).length) {
    out.push('');
    out.push('SPLITS');
    for (const b of j.breakdowns) out.push(`  ${b.name.padEnd(20)} ${String(b.value).padEnd(14)} ${pad(b.people, 5)}`);
  }
  const byStep = Object.fromEntries((j.steps || []).map(r => [r.step, r]));
  out.push('');
  out.push('SCREENS        viewed  submit  skipped  left here  still in (of starters)  median s');
  let rows = 0;
  for (const s of ORDER) {
    const r = byStep[s];
    if (!r || !(r.viewed || r.submitted || r.left_here)) continue;
    rows++;
    const med = r.median_ms == null ? '-' : (r.median_ms / 1000).toFixed(r.median_ms < 10000 ? 1 : 0);
    out.push(`  ${s.padEnd(10)} ${pad(r.viewed, 7)} ${pad(r.submitted, 7)} ${pad(r.skipped || 0, 8)} ${pad(r.left_here || 0, 10)} ${pad(pct(r.viewed, starters), 23)} ${pad(med, 9)}`);
  }
  if (!rows) out.push('  (no intake screens in range)');
  const leaks = (j.steps || []).filter(r => r.left_here > 0).sort((a, b) => b.left_here - a.left_here).slice(0, 3);
  const leftTotal = (j.steps || []).reduce((a, r) => a + (r.left_here || 0), 0);
  out.push('');
  out.push(`left inside the intake (never reached reveal): ${leftTotal}` + (leaks.length
    ? `   biggest: ${leaks.map(r => `${r.step} ${r.left_here}`).join(', ')}` : ''));
  if (starters && starters < 20) out.push(`n warning: ${starters} starters. One person moves any rate by ${Math.round(100 / starters)} points.`);
  return out;
}

// ---- offline selftest ----------------------------------------------------------
function selftest() {
  const fx = {
    ok: true, range: { from: '2026-10-21T04:00:00Z', to: '2026-10-29T04:00:00Z', days: null }, via: 'any',
    include_test: false, people: 10, excluded_people: 3,
    stages: [{ name: 'landing_view', people: 10 }, { name: 'intake_start', people: 5 }, { name: 'reveal_view', people: 2 },
      { name: 'early_stop_choice', people: 2 }],
    breakdowns: [{ name: 'early_stop_choice', value: 'see', people: 1 }, { name: 'early_stop_choice', value: 'keep', people: 1 }],
    steps: [
      { step: 'p2', viewed: 3, submitted: 2, skipped: 0, abandoned: 0, resumed: 0, median_ms: 21000, left_here: 1 },
      { step: 'birth', viewed: 5, submitted: 4, skipped: 0, abandoned: 1, resumed: 0, median_ms: 113000, left_here: 1 },
      { step: 'p1', viewed: 4, submitted: 3, skipped: 0, abandoned: 2, resumed: 0, median_ms: 40000, left_here: 1 },
      { step: 'ph13', viewed: 0, submitted: 0, skipped: 0, abandoned: 0, resumed: 0, median_ms: null, left_here: 0 }
    ]
  };
  const lines = render(fx);
  const txt = lines.join('\n');
  let fail = 0;
  const check = (name, cond) => { console.log((cond ? 'PASS ' : 'FAIL ') + name); if (!cond) fail++; };
  const screenLines = lines.filter(l => /^  (birth|p1|p2|ph13) /.test(l));
  check('screens in canonical order (birth before p1 before p2)', screenLines.map(l => l.trim().split(/\s+/)[0]).join(',') === 'birth,p1,p2');
  check('empty screen rows hidden (ph13)', !/^\s+ph13 /m.test(txt));
  check('still-in is viewed / starters (birth 5/5 = 100%)', /birth\s+5\s+4\s+0\s+1\s+100%/.test(txt));
  check('median shown in seconds (birth 113)', /birth.*\s113$/m.test(txt));
  check('left-here total + biggest leaks', /never reached reveal\): 3/.test(txt) && /biggest: /.test(txt));
  check('stage share of landing (reveal 2/10 = 20%)', /reveal_view\s+2\s+20%\s+40%/.test(txt));
  check('splits printed', /early_stop_choice\s+see\s+1/.test(txt));
  check('n warning under 20 starters', /n warning: 5 starters/.test(txt));
  check('excluded count printed', /excluded test browsers=3/.test(txt));
  const empty = render({ ok: true, range: {}, via: 'any', people: 0, excluded_people: 0, stages: [], steps: [], breakdowns: [] }).join('\n');
  check('empty range renders without throwing', /no intake screens in range/.test(empty));
  console.log(`\n${10 - fail}/10 passed`);
  process.exit(fail ? 1 : 0);
}

// ---- live selftest: post -> stored rows -> endpoint deltas -> cleanup ---------------
async function selftestLive(BASE, TOKEN) {
  const DB = (process.env.DATABASE_URL || envVal('DATABASE_URL')).trim();
  if (!DB) { console.error('DATABASE_URL needed (smoke branch) to read stored rows.'); process.exit(1); }
  if (DB.includes(PROD_HOST_MARK)) { console.error('Refusing: DATABASE_URL is the PROD endpoint.'); process.exit(1); }
  if (!/^http:\/\/(127\.0\.0\.1|localhost):\d+$/.test(BASE)) { console.error('--selftest-live only runs against a local server.'); process.exit(1); }
  const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
  const pg = require('pg');
  const client = new pg.Client({ connectionString: DB, ssl: { rejectUnauthorized: true } });
  await client.connect();
  const nonce = 'e3st' + randomBytes(4).toString('hex');
  const id = (k) => `${nonce}-${k}`;
  // jsonb stores keys in its own order: compare key-sorted.
  const canon = o => JSON.stringify(Object.keys(o || {}).sort().reduce((a, k) => { a[k] = o[k]; return a; }, {}));
  let fail = 0;
  const check = (name, cond, extra) => { console.log((cond ? 'PASS ' : 'FAIL ') + name + (cond || !extra ? '' : '   got: ' + extra)); if (!cond) fail++; };
  const q = async (days) => {
    const today = new Date().toLocaleDateString('en-CA', { timeZone: 'America/New_York' });
    const r = await fetch(`${BASE}/api/events/steps?from=${today}&to=${today}&include_test=1`, { headers: { 'x-admin-token': TOKEN } });
    if (!r.ok) throw new Error('steps HTTP ' + r.status);
    return r.json();
  };
  const ev = (anon, name, step, props, t) => ({ name, anonId: anon, sessionId: anon + '-s', step, props: props || {}, path: '/app', ts: t });
  try {
    // Contract checks on the endpoint itself.
    const noTok = await fetch(`${BASE}/api/events/steps`);
    check('steps without token is refused', noTok.status === 403 || noTok.status === 401, noTok.status);
    const badDate = await fetch(`${BASE}/api/events/steps?from=2026-02-30`, { headers: { 'x-admin-token': TOKEN } });
    check('bad date -> 400', badDate.status === 400, badDate.status);
    const badVia = await fetch(`${BASE}/api/events/steps?via=evil'--`, { headers: { 'x-admin-token': TOKEN } });
    check('bad via -> 400', badVia.status === 400, badVia.status);

    const before = await q();
    const t0 = Date.now();
    let t = t0;
    const T = () => (t += 1000);
    const A = id('a'), B = id('b'), C = id('c'), D = id('d');
    const batch = [
      // A: tagged landing, birth-first, birth ok, chart, p1 done, quits at p2
      ev(A, 'landing_view', null, { ref: 'direct', via: 'test-ep990' }, T()),
      ev(A, 'landing_cta_click', null, {}, T()),
      ev(A, 'app_view', null, { demo: false }, T()),
      ev(A, 'intake_start', null, { flow: 'birth_first', variant: 'e3-selftest' }, T()),
      ev(A, 'intake_step_view', 'birth', { from: 'start' }, T()),
      ev(A, 'intake_birth_submit', null, { birth_time: 'unknown', has_place: true, date: '2006-04-12', place: 'Newark, NJ' }, T()),
      ev(A, 'intake_step_submit', 'birth', { ms: 90000 }, T()),
      ev(A, 'chart_computed', null, { source: 'astronomy-engine', birth_time: 'unknown' }, T()),
      ev(A, 'intake_step_view', 'chart', {}, T()),
      ev(A, 'intake_step_submit', 'chart', { ms: 30000 }, T()),
      ev(A, 'intake_step_view', 'p1', { index: 1 }, T()),
      ev(A, 'intake_step_submit', 'p1', { words: 6, ms: 40000, answer: 'I feel most like myself when I lift' }, T()),
      ev(A, 'intake_step_view', 'p2', { index: 2 }, T()),
      ev(A, 'intake_abandon', 'p2', { ms: 15000 }, T()),
      // B: aligning, birth error, leaves at birth
      ev(B, 'app_view', null, { demo: false }, T()),
      ev(B, 'intake_start', null, { flow: 'birth_first' }, T()),
      ev(B, 'intake_step_view', 'aligning', {}, T()),
      ev(B, 'intake_step_submit', 'aligning', { ms: 4000 }, T()),
      ev(B, 'intake_step_view', 'birth', { from: 'start' }, T()),
      ev(B, 'intake_birth_error', null, { code: 'place_unresolved', message: 'Nowhereville' }, T()),
      // C: test-first, early stop at 8, reveal, save gate, Google sign-in
      ev(C, 'app_view', null, { demo: false }, T()),
      ev(C, 'intake_start', null, { flow: 'test_first' }, T()),
      ev(C, 'intake_step_view', 'p1', { index: 1 }, T()),
      ev(C, 'intake_step_submit', 'p1', { words: 9, ms: 20000 }, T()),
      ev(C, 'intake_step_view', 'ph8', { index: 8, item: 'ph_trolley' }, T()),
      ev(C, 'intake_step_submit', 'ph8', { choice: 'b', ms: 9000 }, T()),
      ev(C, 'early_stop_view', null, { at: 8, margin: 0.52 }, T()),
      ev(C, 'early_stop_choice', null, { choice: 'see', at: 8 }, T()),
      ev(C, 'reveal_view', 'reveal', { primary: 'sage', shadow: 'cynic' }, T()),
      ev(C, 'save_gate_view', null, { inapp: true }, T()),
      ev(C, 'signin_request', null, { method: 'google', ok: true, email: 'someone@example.com' }, T()),
      ev(C, 'signin_complete', null, { method: 'google' }, T()),
      // D: resume (valid) + resume with a bad step (dropped) + an unknown name (dropped)
      ev(D, 'test_resume', null, { kind: 'prompt', idx: 3, from: 'reload' }, T()),
      ev(D, 'test_resume', null, { kind: 'prompt', idx: 99, from: 'reload' }, T()),
      ev(D, 'totally_made_up', null, {}, T())
    ];
    const r1 = await fetch(`${BASE}/api/events`, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ events: batch }) });
    check('POST /api/events -> 204', r1.status === 204, r1.status);
    // A top-level anonId with none per event must store nothing (the 10-08 trap).
    const r2 = await fetch(`${BASE}/api/events`, { method: 'POST', headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ anonId: id('top'), events: [{ name: 'app_view', props: {} }] }) });
    check('top-level anonId POST still 204 (silent)', r2.status === 204, r2.status);

    // Writes happen after the 204: poll the table, never trust the status.
    let rows = [];
    for (let i = 0; i < 20; i++) {
      rows = (await client.query('select name, step, props, anon_id from public.events where anon_id like $1 order by client_ts', [nonce + '-%'])).rows;
      if (rows.length >= 32) break;
      await new Promise(r => setTimeout(r, 500));
    }
    const by = (anon, name, step) => rows.filter(r => r.anon_id === anon && r.name === name && (step === undefined || r.step === step));
    check('stored row count = 33 valid events (2 dropped)', rows.length === 33, rows.length);
    check('top-level anonId stored nothing', !rows.some(r => r.anon_id === id('top')));
    check('unknown event name dropped', by(D, 'totally_made_up').length === 0);
    check('resume with invalid step dropped, valid kept', by(D, 'test_resume').length === 1 && by(D, 'test_resume')[0].step === 'p3');
    const bs = by(A, 'intake_birth_submit')[0];
    check('birth submit stored WITHOUT date/place', bs && canon(bs.props) === canon({ birth_time: 'unknown', has_place: true }), bs && JSON.stringify(bs.props));
    const p1 = by(A, 'intake_step_submit', 'p1')[0];
    check('p1 submit stored WITHOUT the answer text', p1 && !('answer' in p1.props) && p1.props.words === 6, p1 && JSON.stringify(p1.props));
    const be = by(B, 'intake_birth_error')[0];
    check('birth error stored code only', be && canon(be.props) === canon({ code: 'place_unresolved' }), be && JSON.stringify(be.props));
    const sr = by(C, 'signin_request')[0];
    check('signin_request stored method/ok, no email', sr && canon(sr.props) === canon({ method: 'google', ok: true }), sr && JSON.stringify(sr.props));
    const es = by(C, 'early_stop_view')[0];
    check('early_stop_view stored at only', es && canon(es.props) === canon({ at: 8 }), es && JSON.stringify(es.props));
    check('aligning + chart steps stored', by(B, 'intake_step_view', 'aligning').length === 1 && by(A, 'intake_step_view', 'chart').length === 1);
    const lv = by(A, 'landing_view')[0];
    check('landing via kept (test source)', lv && lv.props.via === 'test-ep990');

    // Endpoint deltas (include_test=1 because A carries a test-* via).
    const after = await q();
    const st = (j, n) => ((j.stages || []).find(r => r.name === n) || {}).people || 0;
    const stp = (j, s, k) => ((j.steps || []).find(r => r.step === s) || {})[k] || 0;
    const sp = (j, n, v) => ((j.breakdowns || []).find(r => r.name === n && r.value === v) || {}).people || 0;
    check('intake_start +3', st(after, 'intake_start') - st(before, 'intake_start') === 3, st(after, 'intake_start') - st(before, 'intake_start'));
    check('birth_first split +2', sp(after, 'intake_start', 'birth_first') - sp(before, 'intake_start', 'birth_first') === 2);
    check('early stop split see +1', sp(after, 'early_stop_choice', 'see') - sp(before, 'early_stop_choice', 'see') === 1);
    check('signin_complete google +1', sp(after, 'signin_complete', 'google') - sp(before, 'signin_complete', 'google') === 1);
    check('left_here p2 +1 (A)', stp(after, 'p2', 'left_here') - stp(before, 'p2', 'left_here') === 1);
    check('left_here birth +1 (B)', stp(after, 'birth', 'left_here') - stp(before, 'birth', 'left_here') === 1);
    check('C reached reveal: not counted at ph8', stp(after, 'ph8', 'left_here') - stp(before, 'ph8', 'left_here') === 0);
    check('p1 median present', after.steps.some(r => r.step === 'p1' && r.median_ms > 0));
    // Default (test traffic excluded) must not see A: via=test-ep990 excludes it.
    const today = new Date().toLocaleDateString('en-CA', { timeZone: 'America/New_York' });
    const tagged = await (await fetch(`${BASE}/api/events/steps?from=${today}&to=${today}&via=test-ep990&include_test=1`, { headers: { 'x-admin-token': TOKEN } })).json();
    check('via=test-ep990 scopes to A only (1 landing)', st(tagged, 'landing_view') >= 1 && st(tagged, 'intake_start') >= 1 && stp(tagged, 'p2', 'left_here') >= 1);
    const noTest = await (await fetch(`${BASE}/api/events/steps?from=${today}&to=${today}&via=test-ep990`, { headers: { 'x-admin-token': TOKEN } })).json();
    check('default excludes test-via browsers', noTest.people === 0, noTest.people);
    console.log('\n' + render(after).slice(0, 4).join('\n'));
  } finally {
    const del = await client.query('delete from public.events where anon_id like $1', [nonce + '-%']);
    console.log(`\ncleanup: deleted ${del.rowCount} self-test rows (${nonce}-*)`);
    await client.end();
  }
  console.log(fail ? `\n${fail} FAILED` : '\nALL PASS');
  process.exit(fail ? 1 : 0);
}

// ---- main ------------------------------------------------------------------
if (has('--selftest')) selftest();
else {
  const BASE = opt('--base', 'https://www.alt-ego.org').replace(/\/+$/, '');
  const TOKEN = (process.env.ALTEGO_ADMIN_TOKEN || envVal('ADMIN_TOKEN')).trim();
  if (has('--fixture')) {
    const p = opt('--fixture');
    if (!p || !existsSync(p)) { console.error('fixture not found'); process.exit(1); }
    console.log(render(JSON.parse(readFileSync(p, 'utf8'))).join('\n'));
  } else if (!TOKEN) {
    console.error('Set ALTEGO_ADMIN_TOKEN or keep ADMIN_TOKEN in Alt.-Ego-/server/.env.'); process.exit(1);
  } else if (has('--selftest-live')) {
    await selftestLive(BASE, TOKEN);
  } else {
    const qs = new URLSearchParams();
    if (opt('--from')) qs.set('from', opt('--from'));
    if (opt('--to')) qs.set('to', opt('--to'));
    if (!opt('--from')) qs.set('days', opt('--days', '7'));
    qs.set('via', opt('--via', 'any'));
    if (has('--include-test')) qs.set('include_test', '1');
    const r = await fetch(`${BASE}/api/events/steps?${qs}`, { headers: { 'x-admin-token': TOKEN } });
    if (!r.ok) { console.error(`steps HTTP ${r.status}${r.status === 404 ? ' (endpoint not deployed on this server yet)' : ''}`); process.exit(2); }
    const j = await r.json();
    if (opt('--save')) writeFileSync(opt('--save'), JSON.stringify(j, null, 2));
    if (has('--json')) console.log(JSON.stringify(j, null, 2));
    else console.log(render(j).join('\n'));
  }
}
