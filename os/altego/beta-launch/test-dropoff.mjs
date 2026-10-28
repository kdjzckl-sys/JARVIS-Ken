// Test drop-off regression (rebuild 2026-10-28, E2): TEST_CONFIG defaults, starter
// phrases (neutral: zero scoring signal), Skip this one, honest counters, resume after
// reload (prompts + dilemmas), early-stop events, an all-skipped run reaching the reveal.
// Usage: node os/altego/beta-launch/test-dropoff.mjs [base=http://localhost:3078]
// Local only. /api/events is answered in-page (nothing is sent), so props can be read.
import { createRequire } from 'node:module';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const { chromium } = require('playwright');

const base = process.argv[2] || 'http://localhost:3078';
if (/alt-ego\.org|onrender\.com/.test(base)) { console.error('refusing to run against prod'); process.exit(2); }
const shotDir = process.env.SHOTS || '';
const results = [];
const ok = (name, pass, detail) => { results.push(pass); console.log(`${pass ? 'PASS' : 'FAIL'}  ${name}${detail ? '  ' + detail : ''}`); };

let ORDER = [];   // the prompt order the page reports (T3), so later checks follow the config
const browser = await chromium.launch();
async function fresh(viewport = { width: 375, height: 667 }) {
  const ctx = await browser.newContext({ viewport });
  // This box runs other seats' sims at 100% CPU: a 30s networkidle has timed out
  // there with nothing wrong in the app. Longer waits, same assertions.
  ctx.setDefaultNavigationTimeout(90000);
  ctx.setDefaultTimeout(45000);
  const page = await ctx.newPage();
  const errors = [], events = [];
  page.on('pageerror', e => errors.push(String(e)));
  await page.route('**/api/events', async route => {
    try { const b = JSON.parse(route.request().postData() || '{}'); (b.events || []).forEach(e => events.push(e)); } catch (_e) {}
    await route.fulfill({ status: 204, body: '' });
  });
  return { ctx, page, errors, events };
}
const flush = page => page.evaluate(() => window.AE && AE.flush(false));
const counter = page => page.evaluate(() => document.getElementById('q-counter').textContent);
// Birth-first builds (rebuild 2026-10-28 integration, E3): ?start=1 opens the birth step,
// so walk it the way guest-flow T1 does (date, both "I don't know", report Continue, one
// check) before the first prompt. On a test-first build #q-textarea shows directly.
const walkBirthIfShown = async page => {
  const birthFirst = await page.evaluate(() => document.getElementById('intake').classList.contains('active'));
  if (!birthFirst) return false;
  await page.fill('#dobMonth', '3'); await page.fill('#dobDay', '9'); await page.fill('#dobYear', '2004');
  await page.click('.birth-pane[data-pane="1"] button[type=submit]');
  await page.click('#birth-time-unknown');
  await page.click('#birth-place-unknown');
  await (await page.waitForSelector('#p1r-continue', { state: 'visible', timeout: 45000 })).click();
  await page.waitForSelector('#reconfirm.active', { timeout: 10000 });
  await page.click('[data-rc="yes"]');
  return true;
};
const startTest = async page => {
  await page.goto(base + '/app?start=1', { waitUntil: 'load' });
  await page.waitForSelector('#intake.active, #q-textarea', { state: 'visible', timeout: 45000 });
  await walkBirthIfShown(page);
  await page.waitForSelector('#q-textarea', { state: 'visible', timeout: 45000 });
};
const answers = page => page.evaluate(() => (ENGINE.store.get(ENGINE.KEYS.phase2Answers) || []).map(a => [a.promptId, a.wordCount]));
const typeAndContinue = async (page, words) => {
  await page.fill('#q-textarea', words);
  await page.click('#q-submit');
  await page.waitForTimeout(450);
};

try {
  // T1: config defaults = the live 10-22 test.
  {
    const { ctx, page, errors } = await fresh();
    await startTest(page);
    const c = await page.evaluate(async () => {
      await ENGINE.loadPhilosophy(); await ENGINE.loadShadowItems();
      return {
        v: TEST_CONFIG.version, prompts: TEST_CONFIG.prompts, cp: _earlyStopCfg().checkpoints, m: _earlyStopCfg().theta, pr: _earlyStopCfg().promise,
        order: testPrompts().map(p => p.id).join(','), live: ENGINE.PHASE2_PROMPTS.map(p => p.id).join(','),
        nd: testPhilItems(ENGINE.getPhil()).length, allD: ENGINE.getPhil().items.length,
        ns: testShadowItems(ENGINE.getShadowItems()).length, allS: ENGINE.getShadowItems().items.length
      };
    });
    // Two known defaults: live (prompts null = shipped order) and R3's reorder.
    const EXPECT = { 'live-2026-10-22': 'p8,p2,p3,p4,p5,p6,p7,p1', 'r3-2026-10-28': 'p8,p6,p3,p4,p5,p7,p2,p1', 'r3-prior-2026-10-28': 'p8,p6,p3,p4,p5,p7,p2,p1' };
    ok(`T1 default prompts = ${c.v} order (all 8)`, EXPECT[c.v] === c.order && (c.v !== 'live-2026-10-22' || (c.prompts === null && c.order === c.live)), `${c.v}: ${c.order}`);
    // Early stop per config version: r3-prior = R3 FINAL at P = 1 (theta 1.0 hit units,
    // 98.25% lower bank -> promise on); older versions = theta 0.4 (98.8%).
    if (/^r3-prior/.test(c.v)) ok(`T1 ${c.v} early stop = [8,12,16] @ 1.0, promise on (98.25%)`, JSON.stringify(c.cp) === '[8,12,16]' && c.m === 1.0 && c.pr === true, JSON.stringify(c));
    else ok('T1 default early stop = [8,12,16] @ 0.4, promise on (98.8%)', JSON.stringify(c.cp) === '[8,12,16]' && c.m === 0.4 && c.pr === true);
    // The promise copy follows sameAsFull: >= 0.98 shows it, < 0.98 hides it.
    const pc = await page.evaluate(() => {
      const es = TEST_CONFIG.dilemmas.earlyStop, keep = es.sameAsFull;
      const read = () => { state.phil = state.phil || { active: true, index: 8, answers: {} }; showScreen('assessment'); renderPhilLocked(8); state.phil.earlyOffered = null;
        return document.getElementById('q-text').textContent + ' | ' + document.querySelector('.q-phil-intro').textContent; };
      es.sameAsFull = 0.99; const hi = read();
      es.sameAsFull = 0.97; const lo = read();
      es.sameAsFull = keep;
      return { hi, lo };
    });
    ok('T1 promise copy only at >= 98% same-as-finishing', /rarely changes the result/.test(pc.hi) && !/rarely changes|locked in/.test(pc.lo), JSON.stringify(pc));
    ok('T1 default = every dilemma and shadow item', c.nd === c.allD && c.nd === 20 && c.ns === c.allS && c.ns === 8, `${c.nd}/${c.allD} ${c.ns}/${c.allS}`);
    ok('T1 no page errors', errors.length === 0, errors.slice(0, 2).join(' | '));
    await ctx.close();
  }

  // T2: every starter phrase carries zero signal (all 8 prompts answered with starters only).
  {
    const { ctx, page } = await fresh();
    await startTest(page);
    const r = await page.evaluate(() => {
      const bad = [];
      Object.entries(PROMPT_STARTERS).forEach(([pid, list]) => list.forEach(s => {
        ENGINE.store.del(ENGINE.KEYS.phase2Answers);
        ENGINE.captureAnswer(pid, s + 'x');   // one neutral token so the answer isn't empty
        const o = ENGINE.runScoringPipeline();
        const ex = ENGINE.store.get(ENGINE.KEYS.phase2Extraction) || {};
        const sum = m => Object.values(m || {}).reduce((t, v) => t + v, 0);
        const hits = sum(ex.archetypeUpdates) + sum(ex.dimensionUpdates) + sum(ex.shadowUpdates) + (ex.motives || []).length + (ex.conflicts || []).length;
        if (!o || !o.ok || hits !== 0) bad.push(pid + ':' + s.trim() + ' hits=' + hits);
      }));
      return { bad, n: Object.values(PROMPT_STARTERS).reduce((t, l) => t + l.length, 0) };
    });
    ok(`T2 all ${r.n} starters add zero keyword/marker/motive signal`, r.bad.length === 0, r.bad.join(' | '));
    await ctx.close();
  }

  // T3: prompt 1 UI: starters, starter alone can't submit, skip, counters, events.
  const { ctx, page, errors, events } = await fresh();
  await startTest(page);
  {
    const ui = await page.evaluate(() => ({
      chips: [...document.querySelectorAll('.q-starter')].map(b => b.textContent),
      skip: !!document.querySelector('.q-skip'),
      placeholder: document.getElementById('q-textarea').placeholder,
      counter: document.getElementById('q-counter').textContent
    }));
    ok('T3 prompt 1 shows 3 starters + Skip', ui.chips.length === 3 && ui.skip, JSON.stringify(ui.chips));
    ok('T3 keeps "One honest sentence is enough"', /One honest sentence is enough/.test(ui.placeholder));
    ok('T3 counter = section name, no total', ui.counter === 'Written\nShort is fine', JSON.stringify(ui.counter));
    ok('T3 no pip bar on the written part', await page.evaluate(() => document.getElementById('q-progress').children.length === 0));
    if (shotDir) await page.screenshot({ path: shotDir + '/prompt1-375x667.png' });
    // T3b: on a 375x667 phone, Continue and Skip are on screen without scrolling.
    const fold = await page.evaluate(() => {
      const b = r => { const x = document.querySelector(r); return x ? Math.round(x.getBoundingClientRect().bottom) : 9999; };
      return { cont: b('#q-submit'), skip: b('.q-skip'), h: innerHeight };
    });
    ok('T3b 375x667: Continue + Skip above the fold', fold.cont <= fold.h && fold.skip <= fold.h, JSON.stringify(fold));
    await page.click('.q-starter >> nth=0');
    const s1 = await page.evaluate(() => ({ v: document.getElementById('q-textarea').value, dis: document.getElementById('q-submit').disabled, hidden: document.querySelector('.q-starters').hidden }));
    ok('T3 starter seeds the box, submit stays disabled', s1.v === 'With people who ' && s1.dis && s1.hidden, JSON.stringify(s1));
    await page.type('#q-textarea', 'get it');
    if (shotDir) await page.screenshot({ path: shotDir + '/prompt1-starter-375x667.png' });
    ok('T3 two own words enable Continue', !(await page.evaluate(() => document.getElementById('q-submit').disabled)));
    await page.click('#q-submit'); await page.waitForTimeout(450);
    ok('T3 advanced to question 2', (await counter(page)) === 'Written\n1 done', JSON.stringify(await counter(page)));
    await page.click('.q-skip'); await page.waitForTimeout(450);
    ok('T3 skip advanced to question 3', (await counter(page)) === 'Written\n2 done');
    const a = await answers(page);
    ORDER = await page.evaluate(() => testPrompts().map(p => p.id));
    ok(`T3 stored ${ORDER[0]} (5 words) + ${ORDER[1]} empty`, JSON.stringify(a) === JSON.stringify([[ORDER[0], 5], [ORDER[1], 0]]), JSON.stringify(a));
    await flush(page); await page.waitForTimeout(300);
    const subs = events.filter(e => e.name === 'intake_step_submit').map(e => [e.step, e.props]);
    const p1 = subs.find(s => s[0] === 'p1'), p2 = subs.find(s => s[0] === 'p2');
    ok('T3 event p1: starter 1, words 5, kind prompt', p1 && p1[1].starter === 1 && p1[1].words === 5 && p1[1].kind === 'prompt', JSON.stringify(p1));    ok('T3 event p2: skipped, words 0', p2 && p2[1].skipped === true && p2[1].words === 0, JSON.stringify(p2));
    ok('T3 no free text in any event prop', !events.some(e => /get it|people who/.test(JSON.stringify(e.props || {}))));
  }

  // T4: resume mid-prompts: draft kept, same prompt, no duplicate answers.
  {
    await page.fill('#q-textarea', 'half typed answer here');
    await page.waitForTimeout(150);
    events.length = 0;
    await page.reload({ waitUntil: 'load' });
    await page.waitForSelector('#q-textarea', { state: 'visible', timeout: 45000 });
    const s = await page.evaluate(() => ({ active: [...document.querySelectorAll('.screen.active')].map(e => e.id), v: document.getElementById('q-textarea').value, c: document.getElementById('q-counter').textContent }));
    const qt = await page.evaluate(i => document.getElementById('q-text').textContent === ENGINE.PHASE2_PROMPTS.find(p => p.id === i).text, ORDER[2]);
    ok('T4 reload lands on question 3, not the entry', s.active.includes('assessment') && s.c === 'Written\n2 done' && qt, JSON.stringify([s.active, s.c]));
    ok('T4 unsent draft restored', s.v === 'half typed answer here');
    ok('T4 earlier answers kept, no duplicates', JSON.stringify(await answers(page)) === JSON.stringify([[ORDER[0], 5], [ORDER[1], 0]]));
    await flush(page); await page.waitForTimeout(300);
    const res = events.find(e => e.name === 'test_resume');
    ok('T4 test_resume {prompt, 3, reload}', res && res.props.kind === 'prompt' && res.props.idx === 3 && res.props.from === 'reload', JSON.stringify(res && res.props));
    await page.click('#q-submit'); await page.waitForTimeout(450);
    for (let i = 4; i <= 8; i++) await typeAndContinue(page, 'plain words here ' + i);
    await page.waitForSelector('.q-phil-intro', { timeout: 10000 });
    const intro = await page.evaluate(() => ({ c: document.getElementById('q-counter').textContent, t: document.querySelector('.q-phil-intro').textContent }));
    ok('T4 dilemma intro: no count, early stop said', intro.c === 'Quick choices\nWritten part done' && /^Quick choices that stop early once your read is clear\./.test(intro.t) && !/[0-9]/.test(intro.t), JSON.stringify(intro));
    ok('T4 8 answers, one per prompt', (await answers(page)).length === 8);
    ok('T4 resume marker off after the last prompt', await page.evaluate(() => state.promptsActive === false));
  }

  // T5: dilemma counters + resume mid-dilemmas.
  {
    await page.click('.q-submit'); await page.waitForTimeout(300);
    ok('T5 choice 1: "can stop early", no total, no pips', (await counter(page)) === 'Quick choices\ncan stop early' && await page.evaluate(() => document.getElementById('q-progress').children.length === 0), JSON.stringify(await counter(page)));
    for (let k = 0; k < 3; k++) { await page.click('.q-option >> nth=0'); await page.waitForTimeout(350); }
    events.length = 0;
    await page.reload({ waitUntil: 'load' });
    await page.waitForSelector('.q-option', { timeout: 45000 });
    ok('T5 reload resumes at choice 4', (await counter(page)) === 'Quick choices\n3 done · can stop early', JSON.stringify(await counter(page)));
    await flush(page); await page.waitForTimeout(300);
    const res = events.find(e => e.name === 'test_resume');
    ok('T5 test_resume {dilemma, 4, reload}', res && res.props.kind === 'dilemma' && res.props.idx === 4 && res.props.from === 'reload', JSON.stringify(res && res.props));
  }

  // T6: early-stop offer + choice are events now; declining drops "up to".
  {
    events.length = 0;
    await page.evaluate(() => { state.phil.index = 8; renderPhilLocked(8); });
    await page.click('text=Keep going'); await page.waitForTimeout(300);
    await flush(page); await page.waitForTimeout(300);
    const v = events.find(e => e.name === 'early_stop_view'), ch = events.find(e => e.name === 'early_stop_choice');
    ok('T6 early_stop_view {at: 8}', v && v.props.at === 8, JSON.stringify(v && v.props));
    ok('T6 early_stop_choice {at: 8, keep}', ch && ch.props.at === 8 && ch.props.choice === 'keep', JSON.stringify(ch && ch.props));
    ok('T6 after declining: plain count, no early-stop promise', (await counter(page)) === 'Quick choices\n8 done', JSON.stringify(await counter(page)));
    ok('T3-T6 no page errors', errors.length === 0, errors.slice(0, 2).join(' | '));
  }
  await ctx.close();

  // T7: skip all 8 written prompts -> dilemmas + shadow by tapping -> a real reveal, no crash.
  {
    const { ctx, page, errors } = await fresh({ width: 390, height: 844 });
    await startTest(page);
    for (let i = 1; i <= 8; i++) { await page.click('.q-skip'); await page.waitForTimeout(350); }
    await page.waitForSelector('.q-phil-intro', { timeout: 10000 });
    await page.click('.q-submit'); await page.waitForTimeout(300);
    for (let guard = 0; guard < 40; guard++) {
      const where = await page.evaluate(() => ({ reveal: document.getElementById('reveal').classList.contains('active'), see: !![...document.querySelectorAll('#q-options button')].find(b => b.textContent === 'See it now'), opt: !!document.querySelector('#assessment.active .q-option') }));
      if (where.reveal) break;
      if (where.see) await page.click('text=Keep going');
      else if (where.opt) await page.click('.q-option >> nth=0');
      await page.waitForTimeout(350);
    }
    await page.waitForTimeout(1500);
    const r = await page.evaluate(() => ({ reveal: document.getElementById('reveal').classList.contains('active'), arch: !!(state.archetype && state.archetype.primaryKey), n: (ENGINE.store.get(ENGINE.KEYS.phase2Answers) || []).length, words: (ENGINE.store.get(ENGINE.KEYS.phase2Answers) || []).reduce((t, a) => t + a.wordCount, 0), conf: (ENGINE.store.get(ENGINE.KEYS.phase2Extraction) || {}).confidence }));
    ok('T7 all-skipped run reaches a reveal with an archetype', r.reveal && r.arch, JSON.stringify(r));
    ok('T7 8 empty answers, confidence low (no fake confident read)', r.n === 8 && r.words === 0 && r.conf === 'low', JSON.stringify(r));
    ok('T7 no page errors', errors.length === 0, errors.slice(0, 2).join(' | '));
    await ctx.close();
  }

  // T8: TEST_CONFIG.sections = dilemmas first (R2: open with taps). No early-stop promise
  // (the probe needs written answers), prompts second, shadow last, a real reveal.
  {
    const { ctx, page, errors } = await fresh({ width: 390, height: 844 });
    await page.goto(base + '/app', { waitUntil: 'load' });
    await page.waitForFunction(() => typeof TEST_CONFIG === 'object' && typeof goToIntake === 'function');
    await page.evaluate(() => { TEST_CONFIG.sections = ['dilemmas', 'prompts', 'shadow']; goToIntake(); });
    await page.waitForSelector('#intake.active, .q-phil-intro', { timeout: 45000 });
    await walkBirthIfShown(page);   // birth-first builds: birth -> report -> check, then the test
    await page.waitForSelector('.q-phil-intro', { timeout: 45000 });
    const intro = await page.evaluate(() => ({ c: document.getElementById('q-counter').textContent, h: document.getElementById('q-text').textContent, t: document.querySelector('.q-phil-intro').textContent }));
    ok('T8 opens with taps, no early-stop promise', intro.h === 'Start with quick taps.' && intro.c === 'Quick choices' && /^Quick choices\. No right answers/.test(intro.t), JSON.stringify(intro));
    await page.click('.q-submit'); await page.waitForTimeout(300);
    let saw = 0;
    for (let k = 0; k < 20; k++) {
      if (await page.isVisible('text=See it now')) saw++;
      await page.click('.q-option >> nth=0'); await page.waitForTimeout(250);
    }
    ok('T8 no early-stop offer without written answers', saw === 0);
    await page.waitForSelector('#q-textarea', { state: 'visible', timeout: 8000 });
    ok('T8 prompts come second', (await counter(page)) === 'Written\nShort is fine', JSON.stringify(await counter(page)));
    for (let i = 1; i <= 8; i++) await typeAndContinue(page, 'plain honest words ' + i);
    for (let guard = 0; guard < 14; guard++) {
      if (await page.evaluate(() => document.getElementById('reveal').classList.contains('active'))) break;
      if (await page.isVisible('#assessment .q-option')) await page.click('.q-option >> nth=0');
      await page.waitForTimeout(350);
    }
    await page.waitForTimeout(1500);
    const r = await page.evaluate(() => ({ reveal: document.getElementById('reveal').classList.contains('active'), arch: !!(state.archetype && state.archetype.primaryKey), phil: !!ENGINE.store.get(ENGINE.KEYS.philProfile), n: (ENGINE.store.get(ENGINE.KEYS.phase2Answers) || []).length }));
    ok('T8 reaches the reveal with dilemmas + 8 answers scored', r.reveal && r.arch && r.phil && r.n === 8, JSON.stringify(r));
    ok('T8 no page errors', errors.length === 0, errors.slice(0, 2).join(' | '));
    await ctx.close();
  }
} finally {
  await browser.close();
}
const failed = results.filter(p => !p).length;
console.log(`\n${results.length - failed}/${results.length} passed`);
process.exit(failed ? 1 : 0);
