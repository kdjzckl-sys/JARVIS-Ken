// W6 early stop regression (E-1, 2026-10-22). Local only.
// Usage: node os/altego/beta-launch/early-stop.mjs [base=http://localhost:3077]
import { createRequire } from 'node:module';
import * as BANK from '../benchmark/bank.mjs';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const { chromium } = require('playwright');
const base = process.argv[2] || 'http://localhost:3077';
if (/alt-ego\.org|onrender\.com/.test(base)) { console.error('refusing to run against prod'); process.exit(2); }

const results = [];
const ok = (n, p, d) => { results.push(p); console.log(`${p ? 'PASS' : 'FAIL'}  ${n}${d ? '  ' + d : ''}`); };
const browser = await chromium.launch();
// 'load' + an explicit wait for the functions under test: a 30 s networkidle timed out on a
// busy box with nothing wrong in the app (E3 2026-10-28; E1/E2 hit the same in their suites).
async function setup(page, typeKey, consistent) {
  await page.goto(base + '/app', { waitUntil: 'load', timeout: 90000 });
  await page.waitForFunction(() => typeof ENGINE === 'object' && typeof _earlyStopReady === 'function');
  return page.evaluate(async ([T, onSentences, consistent]) => {
    const P = await ENGINE.loadPhilosophy();
    goToIntake();                                   // fresh session, neutral graph, like a real start
    // Birth-first builds (rebuild 2026-10-28) stop at the birth step without a trait
    // graph: build the no-chart one so the probe can score (no-op on older builds).
    if (!ENGINE.store.get(ENGINE.KEYS.traitGraph)) ENGINE.buildTraitGraph();
    ENGINE.PHASE2_PROMPTS.forEach((pr, i) => ENGINE.captureAnswer(pr.id, onSentences[i % onSentences.length]));
    // first 8 dilemmas: on-type option (consistent) or the first option (arbitrary)
    const answers = {};
    P.items.slice(0, 8).forEach(it => {
      if (!consistent) { answers[it.id] = it.options[it.options.length - 1].id; return; }
      const sc = it.options.map(o => Object.entries(o.keys || {}).reduce((s, [f, w]) => s + w * ((P.map.affinity[f] || {})[T] || 0), 0));
      answers[it.id] = it.options[sc.indexOf(Math.max(...sc))].id;
    });
    state.phil = { active: true, index: 8, answers };
    return P.items.length;
  }, [typeKey, BANK.ON[typeKey], consistent]);
}
try {
  // A clear-signal user: offered at 8, and the probe leaves every ENGINE key untouched.
  {
    const page = await (await browser.newContext()).newPage();
    const errors = []; page.on('pageerror', e => errors.push(String(e)));
    await setup(page, 'sage', true);
    const r = await page.evaluate(() => {
      const keys = Object.values(ENGINE.KEYS);
      const before = JSON.stringify(keys.map(k => localStorage.getItem(k)));
      const margin = _probeMargin(state.phil.answers);
      const after = JSON.stringify(keys.map(k => localStorage.getItem(k)));
      return { margin, untouched: before === after, ready: _earlyStopReady(8) };
    });
    ok('clear user: probe margin computed', typeof r.margin === 'number' && r.margin >= 0, `margin ${r.margin && r.margin.toFixed(3)}`);
    ok('probe leaves every ENGINE key byte-identical', r.untouched);
    ok('clear user: offered at checkpoint 8', r.ready === true);
    await page.evaluate(() => { showScreen('assessment'); renderPhilLocked(8); });
    const panel = await page.evaluate(() => ({ text: document.getElementById('q-text').textContent, btns: [...document.querySelectorAll('#q-options button')].map(b => b.textContent) }));
    ok('locked panel shows', panel.text === 'Your read is locked in.' && panel.btns.includes('See it now') && panel.btns.includes('Keep going'), JSON.stringify(panel));
    ok('not offered twice at the same checkpoint', await page.evaluate(() => _earlyStopReady(8)) === false);
    await page.click('text=See it now');
    await page.waitForTimeout(1500);
    const after = await page.evaluate(() => ({ philDone: !!(state.phil && state.phil.done), shadow: !!state.shadowq, active: [...document.querySelectorAll('.screen.active')].map(e => e.id), profile: !!ENGINE.store.get(ENGINE.KEYS.philProfile) }));
    ok('See it now: dilemmas finished, phil profile committed, on to the shadow round', after.philDone && after.profile && after.shadow, JSON.stringify(after));
    ok('no page errors', errors.length === 0, errors.slice(0, 2).join(' | '));
  }
  // Keep going: never asked again.
  {
    const page = await (await browser.newContext()).newPage();
    await setup(page, 'warrior', true);
    await page.evaluate(() => { showScreen('assessment'); renderPhilLocked(8); });
    await page.click('text=Keep going');
    const r = await page.evaluate(() => ({ declined: state.phil.earlyDeclined, at12: _earlyStopReady(12), at16: _earlyStopReady(16), counter: document.getElementById('q-counter').textContent }));
    ok('Keep going: back to choice 9, never offered again', r.declined === true && !r.at12 && !r.at16 && /Choice 9|(^|\D)8 done$/.test(r.counter), JSON.stringify(r));
  }
  // Only at checkpoints.
  {
    const page = await (await browser.newContext()).newPage();
    await setup(page, 'sage', true);
    const r = await page.evaluate(() => [7, 9, 10, 20].map(k => _earlyStopReady(k)));
    ok('never offered off-checkpoint (7, 9, 10, 20)', r.every(x => x === false), JSON.stringify(r));
  }
  // A no-signal user (neutral text, arbitrary picks) CAN be offered: the engine's default pick
  // gives a big margin. The panel's promise is that the RESULT won't change, so check exactly
  // that: the pick at 8 equals the pick after all 20 (sim: 99.2% / 100% for no-signal users).
  {
    const page = await (await browser.newContext()).newPage();
    await page.goto(base + '/app', { waitUntil: 'load', timeout: 90000 });
    await page.waitForFunction(() => typeof _earlyStopReady === 'function');
    const r = await page.evaluate(async (neutral) => {
      const P = await ENGINE.loadPhilosophy();
      goToIntake();
      if (!ENGINE.store.get(ENGINE.KEYS.traitGraph)) ENGINE.buildTraitGraph();   // birth-first builds: see setup()
      ENGINE.PHASE2_PROMPTS.forEach((pr, i) => ENGINE.captureAnswer(pr.id, neutral[i % neutral.length]));
      const all = {}; P.items.forEach((it, i) => { all[it.id] = it.options[i % it.options.length].id; });
      const first8 = {}; P.items.slice(0, 8).forEach(it => { first8[it.id] = all[it.id]; });
      const pick = a => { ENGINE.commitPhilosophy(a); return ENGINE.runScoringPipeline().scoreCard.selectedPrimary; };
      state.phil = { active: true, index: 8, answers: first8 };
      const ready = _earlyStopReady(8);
      return { ready, early: pick(first8), full: pick(all) };
    }, BANK.NEUTRAL);
    ok('no-signal user: if offered, the early result equals the full-test result', !r.ready || r.early === r.full, JSON.stringify(r));
  }
  // Birth-first with a REAL chart in the trait graph (E3 2026-10-28): the probe reads the
  // engine's own margin (ENGINE.scoreMargin, hits in prior mode, chart term included) and
  // the offer fires exactly when it reaches TEST_CONFIG's theta. Skipped on builds with no
  // TEST_CONFIG / scoreMargin (pre-rebuild).
  {
    const page = await (await browser.newContext()).newPage();
    const errors = []; page.on('pageerror', e => errors.push(String(e)));
    await setup(page, 'warrior', true);
    const r = await page.evaluate(() => {
      if (typeof TEST_CONFIG !== 'object' || typeof ENGINE.scoreMargin !== 'function') return { skip: true };
      const raw = { rawName: '', rawDate: '1994-06-21', rawTime: '14:30', birthTimeConfidence: 'exact', rawPlaceText: 'Newark, NJ' };
      const res = ENGINE.intakeBirth(raw, { canonical: 'Newark, NJ', lat: 40.74, lon: -74.17, tz: 'America/New_York' });
      if (res && res.ok === false) return { err: 'intake' };
      ENGINE.computeChart(); ENGINE.buildTraitGraph();
      const tg = ENGINE.store.get(ENGINE.KEYS.traitGraph);
      const margin = _probeMargin(state.phil.answers);
      const theta = TEST_CONFIG.dilemmas.earlyStop.theta;
      ENGINE.commitPhilosophy(state.phil.answers);
      const sc = ENGINE.runScoringPipeline().scoreCard;
      return { source: tg && tg.source, mode: sc.scoreMode, margin, direct: ENGINE.scoreMargin(sc), theta, ready: _earlyStopReady(8) };
    });
    if (r.skip) ok('chart-on probe (skipped: pre-rebuild build)', true);
    else {
      ok('chart-on: trait graph carries the chart', r.source === 'chart', JSON.stringify(r));
      ok('chart-on: probe margin == ENGINE.scoreMargin of the same answers', typeof r.margin === 'number' && Math.abs(r.margin - r.direct) < 1e-9, JSON.stringify(r));
      ok('chart-on: offer fires iff margin >= TEST_CONFIG theta', r.ready === (r.margin >= r.theta), JSON.stringify(r));
      ok('chart-on: no page errors', errors.length === 0, errors.slice(0, 2).join(' | '));
    }
  }
} finally { await browser.close(); }
const failed = results.filter(x => !x).length;
console.log(`\n${results.length - failed}/${results.length} passed`);
process.exit(failed ? 1 : 0);
