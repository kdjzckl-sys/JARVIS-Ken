// Guest-run regression (GTM 2026-10-21): test first, sign in to save.
// Usage: node os/altego/beta-launch/guest-flow.mjs [base=http://localhost:3077]
// Needs a local server (SERVE_STATIC=1). Never point this at prod: it writes localStorage only,
// but the claim test calls applyProfileToState in-page.
import { createRequire } from 'node:module';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const { chromium } = require('playwright');

const base = process.argv[2] || 'http://localhost:3077';
if (/alt-ego\.org|onrender\.com/.test(base)) { console.error('refusing to run against prod'); process.exit(2); }
const IG_UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Instagram 340.0.0.0 (iPhone14,5; iOS 17_5; en_US)';
const results = [];
const ok = (name, pass, detail) => { results.push({ name, pass, detail }); console.log(`${pass ? 'PASS' : 'FAIL'}  ${name}${detail ? '  ' + detail : ''}`); };

const browser = await chromium.launch();
async function fresh(opts = {}) {
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, ...opts });
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  return { ctx, page, errors };
}
// The app boots auth + profile fetches after load; give them up to 15 s to go quiet,
// but never hard-fail on networkidle (a loaded box may never reach it: 2026-10-28).
const settle = async page => { try { await page.waitForLoadState('networkidle', { timeout: 15000 }); } catch (_e) {} await page.waitForTimeout(800); };
const snap = page => page.evaluate(() => ({
  gate: document.getElementById('auth-gate').classList.contains('shown'),
  owner: localStorage.getItem('altego.owner'),
  nonce: sessionStorage.getItem('altego_guest'),
  url: location.pathname + location.search,
  q: !!document.querySelector('#q-textarea') && getComputedStyle(document.querySelector('#q-textarea')).display !== 'none' && !!document.querySelector('#q-textarea').offsetParent,
  entry: document.getElementById('entry').classList.contains('active'),
  keys: Object.keys(localStorage).filter(k => k.startsWith('altego.')),
}));

try {
  // T1: a new visitor from the landing CTA lands on the birth step (birth-first,
  // rebuild 2026-10-28; the birth-optional build opened prompt 1), no gate. Birth
  // with both "I don't know" ticks -> report -> one check -> prompt 1.
  {
    const { ctx, page, errors } = await fresh();
    await page.goto(base + '/app?start=1', { waitUntil: 'load', timeout: 60000 }); await settle(page);
    await page.waitForSelector('#intake.active, #q-textarea', { state: 'visible', timeout: 12000 }).catch(() => {});
    const s = await snap(page);
    const birthFirst = await page.evaluate(() => document.getElementById('intake').classList.contains('active'));
    ok('T1 new visitor: no sign-in gate', !s.gate, JSON.stringify({ gate: s.gate }));
    ok('T1 tagged as this tab\'s guest', !!s.nonce && s.owner === 'guest:' + s.nonce);
    ok('T1 ?start=1 opens the birth step (or prompt 1 on a birth-optional build)', birthFirst || s.q, `url=${s.url}`);
    ok('T1 start param scrubbed', !/start=1/.test(s.url));
    if (birthFirst) {
      await page.fill('#dobMonth', '3'); await page.fill('#dobDay', '9'); await page.fill('#dobYear', '2004');
      await page.click('.birth-pane[data-pane="1"] button[type=submit]');
      await page.click('#birth-time-unknown');
      await page.click('#birth-place-unknown');
      const cont = await page.waitForSelector('#p1r-continue', { state: 'visible', timeout: 30000 }).catch(() => null);
      if (cont) { await cont.click(); await page.waitForSelector('#reconfirm.active', { timeout: 5000 }).catch(() => {}); await page.click('[data-rc="yes"]').catch(() => {}); }
      await page.waitForSelector('#q-textarea', { state: 'visible', timeout: 15000 }).catch(() => {});
      const s2 = await snap(page);
      const k = await page.evaluate(() => ({ chart: !!localStorage.getItem('altego.chartObject'), owner: localStorage.getItem('altego.owner') }));
      ok('T1 birth (time+place unknown) -> report -> check -> prompt 1', !!cont && s2.q, JSON.stringify({ cont: !!cont, q: s2.q }));
      ok('T1 guest chart kept locally under altego.*', k.chart && k.owner === 'guest:' + s.nonce, JSON.stringify(k));
    }
    ok('T1 no page errors', errors.length === 0, errors.slice(0, 2).join(' | '));
    await ctx.close();
  }
  // T1b: /app without ?start shows the entry splash, still no gate.
  {
    const { ctx, page } = await fresh();
    await page.goto(base + '/app', { waitUntil: 'load', timeout: 60000 }); await settle(page);
    await page.waitForTimeout(2000);
    const s = await snap(page);
    ok('T1b plain /app: entry screen, no gate', !s.gate && s.entry);
    await ctx.close();
  }
  // T2: a returning account (real owner id, lapsed session) keeps the gate and its local state.
  {
    const { ctx, page } = await fresh();
    await page.goto(base + '/privacy');
    await page.evaluate(() => { localStorage.setItem('altego.owner', 'user-123'); localStorage.setItem('altego.identity', '{"k":"A-private"}'); });
    await page.goto(base + '/app', { waitUntil: 'load', timeout: 60000 }); await settle(page);
    await page.waitForTimeout(2000);
    const s = await snap(page);
    const guestBtn = await page.isVisible('#auth-guest-btn');
    ok('T2 returning account: gate shown', s.gate);
    ok('T2 returning account: local state untouched', s.keys.includes('altego.identity') && s.owner === 'user-123');
    ok('T2 gate offers "take the test first"', guestBtn);
    // T3: that button wipes the other account's leftovers before the guest answers anything.
    await page.click('#auth-guest-btn');
    await settle(page); await page.waitForTimeout(2000);
    const s3 = await snap(page);
    ok('T3 guest button: A\'s local state wiped', !s3.keys.includes('altego.identity'));
    ok('T3 guest button: now a guest run, gate gone', !s3.gate && !!s3.nonce && s3.owner === 'guest:' + s3.nonce);
    await ctx.close();
  }
  // T4: a stale guest from another tab is wiped, never inherited.
  {
    const { ctx, page } = await fresh();
    await page.goto(base + '/privacy');
    await page.evaluate(() => { localStorage.setItem('altego.owner', 'guest:deadbeef'); localStorage.setItem('altego.identity', '{"k":"B-private"}'); });
    await page.goto(base + '/app', { waitUntil: 'load', timeout: 60000 }); await settle(page);
    await page.waitForTimeout(2500);
    const s = await snap(page);
    ok('T4 stale guest: answers wiped', !s.keys.includes('altego.identity'));
    ok('T4 stale guest: new nonce', s.owner !== 'guest:deadbeef' && s.owner === 'guest:' + s.nonce);
    await ctx.close();
  }
  // T5: Instagram in-app browser gets told to open in a real browser on the save gate.
  {
    const { ctx, page } = await fresh({ userAgent: IG_UA });
    await page.goto(base + '/app', { waitUntil: 'load', timeout: 60000 }); await settle(page);
    await page.waitForTimeout(2000);
    await page.evaluate(() => openSaveGate());
    const inapp = await page.isVisible('#auth-inapp-note');
    const later = await page.isVisible('#auth-notnow-btn');
    const note = await page.isVisible('#auth-save-note');
    const guestHidden = !(await page.isVisible('#auth-guest-btn'));
    ok('T5 save gate: in-app note + Not now + save copy', inapp && later && note && guestHidden);
    await page.click('#auth-notnow-btn');
    const s = await snap(page);
    ok('T5 Not now closes the gate', !s.gate);
    await ctx.close();
  }
  // T6: claim rules (unit, in page).
  {
    const { ctx, page } = await fresh();
    await page.goto(base + '/app', { waitUntil: 'load', timeout: 60000 }); await settle(page);
    await page.waitForTimeout(2000);
    const claimed = await page.evaluate(() => {
      localStorage.setItem('altego.identity', '{"k":"guest-answers"}');
      sessionStorage.setItem('altego_save_intent', String(Date.now()));   // set by gateSignInGoogle in real use
      const r = applyProfileToState({ userId: 'u-new', data: null, onboardingComplete: false, archetype: null });
      return { r, owner: localStorage.getItem('altego.owner'), nonce: sessionStorage.getItem('altego_guest'), kept: localStorage.getItem('altego.identity') };
    });
    ok('T6 same tab + empty account: claimed', claimed.r === 'claimed' && claimed.owner === 'u-new' && !claimed.nonce && !!claimed.kept, JSON.stringify(claimed));
    await ctx.close();
  }
  for (const [label, prof] of [
    ['account with saved data', { userId: 'u-old', data: { state: { archetype: { key: 'sage' } } } }],
    ['account with only an archetype column', { userId: 'u-old2', data: null, archetype: 'sage' }],
  ]) {
    const { ctx, page } = await fresh();
    await page.goto(base + '/app', { waitUntil: 'load', timeout: 60000 }); await settle(page);
    await page.waitForTimeout(2000);
    let r = null;
    // Intent IS set, so only the account-not-empty rule can stop the claim.
    try { r = await page.evaluate(p => { localStorage.setItem('altego.identity', '{"k":"guest-answers"}'); sessionStorage.setItem('altego_save_intent', String(Date.now())); return applyProfileToState(p); }, prof); }
    catch (_e) { r = 'handoff(reloaded)'; }
    await settle(page); await page.waitForTimeout(1500);
    const after = await page.evaluate(() => ({ owner: localStorage.getItem('altego.owner'), kept: localStorage.getItem('altego.identity') }));
    ok(`T6 ${label}: not claimed, guest answers wiped`, String(r).startsWith('handoff') && !after.kept, JSON.stringify({ r, ...after }));
    await ctx.close();
  }
  {
    // ultron P1-1: a session that arrives without this tab choosing to save (planted token,
    // deep link) can't claim, even in the right tab with an empty account.
    const { ctx, page } = await fresh();
    await page.goto(base + '/app', { waitUntil: 'load', timeout: 60000 }); await settle(page);
    await page.waitForTimeout(2000);
    let r = null;
    try { r = await page.evaluate(() => { sessionStorage.removeItem('altego_save_intent'); localStorage.setItem('altego.identity', '{"k":"x"}'); return applyProfileToState({ userId: 'attacker', data: null }); }); }
    catch (_e) { r = 'handoff(reloaded)'; }
    ok('T6 no save intent: not claimed', String(r).startsWith('handoff'), String(r));
    await ctx.close();
  }
  {
    // Stale intent (>15 min) can't claim either.
    const { ctx, page } = await fresh();
    await page.goto(base + '/app', { waitUntil: 'load', timeout: 60000 }); await settle(page);
    await page.waitForTimeout(2000);
    let r = null;
    try { r = await page.evaluate(() => { sessionStorage.setItem('altego_save_intent', String(Date.now() - 16 * 60 * 1000)); localStorage.setItem('altego.identity', '{"k":"x"}'); return applyProfileToState({ userId: 'u-late', data: null }); }); }
    catch (_e) { r = 'handoff(reloaded)'; }
    ok('T6 stale save intent: not claimed', String(r).startsWith('handoff'), String(r));
    await ctx.close();
  }
  {
    // ultron P2-1: no Account link for a guest; a reload after the reveal shows the reveal, not the worlds.
    const { ctx, page, errors } = await fresh();
    await page.goto(base + '/app', { waitUntil: 'load', timeout: 60000 }); await settle(page);
    await page.waitForTimeout(2000);
    const acct = await page.evaluate(() => document.getElementById('sign-out-link').classList.contains('shown'));
    ok('T7 guest: no Account link', !acct);
    await page.evaluate(() => {
      const s = JSON.parse(sessionStorage.getItem('altego_state') || '{}');
      s.archetype = { primaryKey: 'sage', secondaryKey: 'hero', primary: 'The Sage', primaryShortName: 'Sage', secondary: 'The Hero', shadow: 'The Know-It-All', pathway: 'Test Path', pathwayLine: 'test line', essence: 'test essence' };
      sessionStorage.setItem('altego_state', JSON.stringify(s));
    });
    await page.reload({ waitUntil: 'load', timeout: 60000 }); await settle(page);
    await page.waitForTimeout(2500);
    const s = await page.evaluate(() => ({ active: [...document.querySelectorAll('.screen.active')].map(e => e.id), shell: document.getElementById('app-shell').classList.contains('active'), name: (document.getElementById('reveal-archetype-name') || {}).textContent }));
    ok('T8 guest reload after reveal: reveal, not worlds', s.active.includes('reveal') && !s.shell && s.name === 'Sage', JSON.stringify(s));
    await page.evaluate(() => enterApp('home'));
    const gate = await page.evaluate(() => { const g = document.getElementById('auth-gate'); return g.classList.contains('shown') && g.classList.contains('saving'); });
    ok('T8 enterApp as guest opens the save gate', gate);
    ok('T8 no page errors', errors.length === 0, errors.slice(0, 2).join(' | '));
    await ctx.close();
  }
  {
    // Another tab's guest (nonce absent in THIS tab) can't claim.
    const { ctx, page } = await fresh();
    await page.goto(base + '/app', { waitUntil: 'load', timeout: 60000 }); await settle(page);
    await page.waitForTimeout(2000);
    let r = null;
    try { r = await page.evaluate(() => { sessionStorage.removeItem('altego_guest'); localStorage.setItem('altego.identity', '{"k":"x"}'); return applyProfileToState({ userId: 'u-new2', data: null }); }); }
    catch (_e) { r = 'handoff(reloaded)'; }
    ok('T6 other tab: not claimed', String(r).startsWith('handoff'), String(r));
    await ctx.close();
  }
} finally {
  await browser.close();
}
const failed = results.filter(r => !r.pass).length;
console.log(`\n${results.length - failed}/${results.length} passed`);
process.exit(failed ? 1 : 0);
