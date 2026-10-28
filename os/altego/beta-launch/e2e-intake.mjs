// Full new-user journey for Alt. Ego: entry -> [birth -> chart -> reconfirm | P2: none] -> prompts -> dilemmas
// -> reveal -> worlds picker -> each world.
//
// LOCAL (no DB):  node e2e-intake.mjs [base=http://localhost:3077] [chromium|webkit]
// PROD (signed in, real DB):
//   E2E_PROD=1 DATABASE_URL=<neon main> AUTH_SESSION_SECRET=<render value> \
//     node e2e-intake.mjs https://altego-backend.onrender.com [chromium|webkit]
//   Creates a throwaway @smoke.invalid user through a REAL magic link (/auth/callback), runs the
//   journey, checks the profile row, signs in again from a fresh browser (a second device), then
//   deletes the user. /api/events is blocked so test runs never enter the beta funnel.
import { createRequire } from 'node:module';
import crypto from 'node:crypto';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const pw = require('playwright');

const base = (process.argv[2] || 'http://localhost:3077').replace(/\/+$/, '');
const engine = process.argv[3] || 'chromium';
const PROD = process.env.E2E_PROD === '1';
const OUT = 'C:/Users/lionelke/Downloads/JARVIS/os/altego/beta-launch/';
const tag = (PROD ? 'prod-' : '') + engine;
const device = () => (engine === 'webkit' ? { ...pw.devices['iPhone 13'] } : { viewport: { width: 390, height: 844 } });

// Runs in the page: centers the element, then reports whether it ends up clear of the fixed
// mobile tab bar, plus the scroll container that ran out of room and which screen is active.
const tabbarDiag = sel => {
  const s = document.querySelector(sel), bar = document.querySelector('.mobile-tabbar');
  if (!s) return 'missing';
  // html has scroll-behavior: smooth; an animated scroll would be measured mid-flight.
  s.scrollIntoView({ block: 'center', behavior: 'instant' });
  const r = s.getBoundingClientRect();
  // A bar inside a display:none ancestor still computes display:flex but has a 0x0 rect.
  const barOn = !!bar && getComputedStyle(bar).display !== 'none' && bar.getBoundingClientRect().height > 0;
  const bt = barOn ? bar.getBoundingClientRect().top : innerHeight;
  let sc = s.parentElement;
  while (sc && sc !== document.documentElement && !/(auto|scroll)/.test(getComputedStyle(sc).overflowY)) sc = sc.parentElement;
  sc = sc || document.scrollingElement;
  const pb = el => el ? getComputedStyle(el).paddingBottom : null;
  return { bottom: Math.round(r.bottom), tabbarTop: Math.round(bt), barOn, clear: r.bottom <= bt, innerHeight,
    screen: (document.querySelector('.screen.active') || {}).id || null,
    scroller: (sc.id || sc.className || sc.tagName).toString().slice(0, 40), scrollTop: Math.round(sc.scrollTop),
    maxScroll: sc.scrollHeight - sc.clientHeight, scrollerPadBottom: pb(sc),
    appShellPad: pb(document.getElementById('app-shell')), inAppShell: !!s.closest('#app-shell'),
    win: { scrollY: Math.round(scrollY), max: document.documentElement.scrollHeight - innerHeight },
    chain: (() => { const o = []; let e = s.parentElement; while (e && e !== document.body && o.length < 12) {
      const cs = getComputedStyle(e), rr = e.getBoundingClientRect();
      if (cs.position !== 'static' || cs.overflowY !== 'visible' || cs.height.indexOf('px') > 0 && e.id)
        o.push([(e.id || e.className || e.tagName).toString().slice(0, 28), cs.position, cs.overflowY, Math.round(rr.top), Math.round(rr.bottom), cs.paddingBottom].join(' '));
      e = e.parentElement; } return o; })() };
};

const b = await pw[engine].launch();
const p = await (await b.newContext(device())).newPage();
const errs = [];
const cerr = [];
p.on('pageerror', e => errs.push((e.stack || e.message).split(String.fromCharCode(10)).slice(0, 4).join(' | ')));
p.on('console', m => { if (m.type() === 'error' && !/api\/events|Failed to load resource/.test(m.text())) cerr.push(m.text().slice(0, 160)); });
// Events never leave the test, but we keep the payloads so the fit-check label can be asserted.
const sentEvents = [];
await p.route('**/api/events', r => { try { const b = r.request().postData(); if (b) sentEvents.push(b); } catch (e) {} return r.abort(); });

let db, email, signIn;
if (PROD) {
  const pg = require('pg');
  db = new pg.Client({ connectionString: process.env.DATABASE_URL, ssl: { rejectUnauthorized: true } });
  await db.connect();
  email = 'e2e-' + crypto.randomBytes(5).toString('hex') + '@smoke.invalid';
  signIn = async (page) => {
    const jti = crypto.randomBytes(18).toString('base64url');
    const exp = Date.now() + 20 * 60000;
    await db.query('insert into auth_magic_links (jti, email, expires_at) values ($1,$2,to_timestamp($3/1000.0))', [jti, email, exp]);
    const body = Buffer.from(JSON.stringify({ t: 'ml', email, jti, exp })).toString('base64url');
    const tok = 'v1.' + body + '.' + crypto.createHmac('sha256', process.env.AUTH_SESSION_SECRET).update(body).digest('base64url');
    await page.goto(base + '/auth/callback?token=' + encodeURIComponent(tok), { waitUntil: 'networkidle' });
    await page.click('button');
    await page.waitForURL(/alt-ego-app/, { timeout: 20000 });
    await page.waitForTimeout(3500);
  };
  console.log('test user', email);
}

try {
  if (PROD) await signIn(p);
  else {
    await p.goto(base + '/app', { waitUntil: 'networkidle' });
    await p.evaluate(() => { const g = document.getElementById('auth-gate'); if (g) g.classList.remove('shown'); });
  }
  console.log('start', JSON.stringify(await p.evaluate(() => ({
    screen: (document.querySelector('.screen.active') || {}).id,
    gate: document.getElementById('auth-gate').classList.contains('shown'),
    devControlsVisible: [...document.querySelectorAll('.dev-only')].some(e => e.offsetParent !== null),
  }))));

  // Birth step typed like a person (WebKit ignores the DOM value setter on the geo lookup).
  // Birth-first builds show the form right after Begin Initiation; GTM P2 (birth optional)
  // builds go straight to the prompts and offer birth after the reveal (tested below).
  // BIRTH_UNKNOWN=1 ticks "I don't know my birth time" + "I don't know where I was born"
  // instead of typing them (the rebuild 2026-10-28 honest paths: noon, solar houses).
  const UNKNOWN = process.env.BIRTH_UNKNOWN === '1';
  const fillBirth = async (submitText) => {
    if (await p.$('#dobMonth')) {
      // Split birth step (rebuild 2026-10-28): date pane -> time pane -> place pane.
      const cont = sel => p.click(`.birth-pane[data-pane="${sel}"] button[type=submit]`);
      await p.fill('#dobMonth', '06'); await p.fill('#dobDay', '15'); await p.fill('#dobYear', '2006');
      await cont(1); await p.waitForSelector('.birth-pane[data-pane="2"]:not([hidden])', { timeout: 5000 });
      if (UNKNOWN) await p.click('#birth-time-unknown');
      else { await p.fill('#rawTime', '14:30'); await cont(2); }
      await p.waitForSelector('.birth-pane[data-pane="3"]:not([hidden])', { timeout: 5000 });
      if (UNKNOWN) await p.click('#birth-place-unknown');
      else {
        await p.fill('#rawPlaceText', 'New York');
        await p.waitForSelector('#birthplace-results .geo-item', { timeout: 15000 });
        await p.click('#birthplace-results .geo-item');
        await cont(3);
      }
      await p.waitForTimeout(1500);
      return;
    }
    await p.fill('input[name=rawName]', 'Test User');
    await p.fill('input[name=rawDate]', '2006-06-15');
    await p.fill('input[name=rawTime]', '14:30');
    await p.fill('#rawPlaceText', 'New York');
    await p.waitForSelector('#birthplace-results .geo-item', { timeout: 15000 });
    await p.click('#birthplace-results .geo-item');
    await p.click('text=' + submitText); await p.waitForTimeout(1500);
  };
  await p.click('text=Begin Initiation'); await p.waitForTimeout(800);
  const birthFirst = await p.evaluate(() => (document.querySelector('.screen.active') || {}).id === 'intake');
  console.log('flow', birthFirst ? 'birth-first' : 'birth-optional (P2)', UNKNOWN ? '(time+place unknown)' : '');
  if (birthFirst) {
    await p.screenshot({ path: OUT + 'e2e-' + tag + '-birth.png' });
    await fillBirth('See my chart');
    // The report comes up after the ~6s "Reading your chart" animation.
    const rep = await p.waitForSelector('#phase1-reveal.active', { timeout: 30000 }).catch(() => null);
    const r = await p.evaluate(() => {
      const c = ENGINE.store.get(ENGINE.KEYS.chart) || {};
      return { screen: (document.querySelector('.screen.active') || {}).id,
        source: c.source, house: (c.computedSettings || {}).houseSystem, asc: (c.placements || []).some(x => x.planet === 'ascendant'),
        ascConf: (c.confidenceMetadata || {}).ascendant, tg: (ENGINE.store.get(ENGINE.KEYS.traitGraph) || {}).source,
        sections: document.querySelectorAll('#phase1-reveal .ctr-section').length,
        startingRead: (document.querySelector('#p1r-archetype .p1r-arch-name') || {}).innerText || null,
        err: (document.getElementById('intake-errors') || {}).hidden === false ? document.getElementById('intake-errors').innerText : null };
    });
    console.log('BIRTH_FIRST_REPORT', JSON.stringify({ reached: !!rep, ...r }));
    await p.screenshot({ path: OUT + 'e2e-' + tag + '-report.png' });
  }

  // Generic driver: fill what is visible, pick a choice, press the forward button.
  const FWD = /^(begin|continue|next|submit|confirm|reveal|see|finish|done|i'?m ready|start|enter|proceed|lock|save|that'?s me|yes|compute|calculate|initiate|show|open|go|accept|keep|this is|it fits|correct|onward)/i;
  let last = '', same = 0;
  for (let i = 0; i < 900; i++) {
    const st = await p.evaluate((fwdSrc) => {
      const FWD = new RegExp(fwdSrc, 'i');
      const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && !e.closest('[hidden]'); };
      const scr = document.querySelector('.screen.active'); const id = scr ? scr.id : 'none';
      if (id === 'reveal' || id === 'scoring-error' || id === 'worlds') return { id, done: true };
      const root = scr || document.body;
      const set = (el, v) => { const proto = el.tagName === 'TEXTAREA' ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype; Object.getOwnPropertyDescriptor(proto, 'value').set.call(el, v); el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); };
      const acted = [];
      for (const el of root.querySelectorAll('input, textarea, select')) {
        if (!vis(el) || el.disabled) continue;
        const t = (el.type || '').toLowerCase();
        if (el.tagName === 'SELECT') { if (el.selectedIndex <= 0 && el.options.length > 1) { el.selectedIndex = 1; el.dispatchEvent(new Event('change', { bubbles: true })); acted.push('select'); } continue; }
        if (t === 'radio') { if (el.name && !root.querySelector(`input[name="${el.name}"]:checked`)) { el.click(); acted.push('radio'); } continue; }
        if (t === 'checkbox') continue;
        if (t === 'range') { set(el, String(Math.round((+el.min + +el.max) / 2) + 1)); acted.push('range'); continue; }
        if (el.value) continue;
        if (t === 'date') set(el, '2006-06-15');
        else if (t === 'time') set(el, '14:30');
        else if (t === 'number') set(el, '5');
        else set(el, 'I keep my promises when someone is watching, and I drift when nobody is. I want to train hard and build something real.');
        acted.push(t || el.tagName);
      }
      const opts = [...root.querySelectorAll('button, [role=button], .option, .choice, [data-value], [data-choice]')].filter(vis);
      const isChoice = e => /option|choice|card|pill|answer|chip|tile|dilemma|scale|likert/i.test(e.className + ' ' + (e.getAttribute('data-value') !== null ? 'option' : ''));
      const isSel = e => /selected|active|chosen|is-on/i.test(e.className) || e.getAttribute('aria-pressed') === 'true';
      const choice = opts.find(e => !FWD.test((e.innerText || '').trim()) && isChoice(e) && !isSel(e));
      if (choice && !opts.some(e => isChoice(e) && isSel(e))) { choice.click(); return { id, acted: [...acted, 'choice:' + (choice.innerText || '').trim().slice(0, 40)] }; }
      const fwd = opts.filter(e => !e.disabled && FWD.test((e.innerText || e.getAttribute('aria-label') || '').trim()));
      const btn = fwd[fwd.length - 1];
      if (btn) { const q = (root.innerText || '').slice(0, 120); btn.scrollIntoView(); btn.click(); return { id, acted, clicked: (btn.innerText || '').trim().slice(0, 30), q }; }
      return { id, acted, stuck: true, text: (root.innerText || '').slice(0, 200) };
    }, FWD.source);
    if (st.done) { console.log('REACHED', st.id, 'after', i, 'steps'); break; }
    const sig = JSON.stringify(st);
    same = sig === last ? same + 1 : 0; last = sig;
    if (same > 12) { console.log('STUCK', sig.slice(0, 300)); break; }
    await p.waitForTimeout(250);
    if (st.acted && st.acted.length && !st.clicked) await p.waitForTimeout(700);
  }

  // ---- Reveal ----------------------------------------------------------
  await p.waitForTimeout(9000);
  const reveal = await p.evaluate(() => ({ screen: (document.querySelector('.screen.active') || {}).id, archetype: (document.querySelector('.reveal-archetype') || {}).innerText,
    shift: (document.getElementById('reveal-shift') || {}).hidden === false ? document.getElementById('reveal-shift').innerText : null }));
  console.log('REVEAL', JSON.stringify(reveal));
  await p.screenshot({ path: OUT + 'e2e-' + tag + '-reveal.png' });

  // ---- Birth-first: "View your Origin Report" from the reveal. Nothing re-scored. ----
  const unlockBtn = await p.$('#origin-unlock:not([hidden]) .origin-unlock-btn');
  const unlockText = unlockBtn ? (await unlockBtn.innerText()).trim() : '';
  if (unlockBtn && /^view/i.test(unlockText)) {
    const before = await p.evaluate(() => state && state.archetype && (state.archetype.primaryKey + '/' + state.archetype.secondaryKey));
    await unlockBtn.scrollIntoViewIfNeeded(); await unlockBtn.click(); await p.waitForTimeout(1200);
    const onReport = await p.evaluate(() => (document.querySelector('.screen.active') || {}).id);
    const cont = await p.waitForSelector('#phase1-reveal button[onclick="confirmPhase1()"]', { state: 'visible', timeout: 15000 }).catch(() => null);
    if (cont) { await cont.scrollIntoViewIfNeeded(); await cont.click({ timeout: 8000 }).catch(e => console.log('CLICKFAIL', e.message.split('\n')[0])); await p.waitForTimeout(2000); }
    const after = await p.evaluate(() => state && state.archetype && (state.archetype.primaryKey + '/' + state.archetype.secondaryKey));
    const back = await p.evaluate(() => ({ screen: (document.querySelector('.screen.active') || {}).id, sessionState: (ENGINE.store.get(ENGINE.KEYS.session) || {}).state }));
    console.log('VIEW_REPORT', JSON.stringify({ onReport, back, archetypeBefore: before, archetypeAfter: after, unchanged: before === after }));
    if (back.screen !== 'reveal') { await p.evaluate(() => window.showScreen && showScreen('reveal')); await p.waitForTimeout(1500); }
  } else if (unlockBtn) {
  // ---- P2: opt-in birth after the reveal. Archetype must NOT change. ----
    const before = await p.evaluate(() => state && state.archetype && (state.archetype.primaryKey + '/' + state.archetype.secondaryKey));
    await unlockBtn.scrollIntoViewIfNeeded(); await unlockBtn.click(); await p.waitForTimeout(800);
    await fillBirth('Unlock my Origin Report');
    const u = await p.evaluate(() => ({ screen: (document.querySelector('.screen.active') || {}).id,
      chart: !!(ENGINE.store.get(ENGINE.KEYS.chart) || {}).placements, tg: (ENGINE.store.get(ENGINE.KEYS.traitGraph) || {}).source,
      err: (document.getElementById('intake-errors') || {}).hidden === false ? document.getElementById('intake-errors').innerText : null }));
    await p.screenshot({ path: OUT + 'e2e-' + tag + '-unlock.png' });
    // Continue on the report returns to where the user came from (originUnlockReturn).
    // The report plays a "Reading your chart" animation first; wait for the real button.
    const cont = await p.waitForSelector('#phase1-reveal button[onclick="confirmPhase1()"]', { state: 'visible', timeout: 45000 }).catch(() => null);
    await p.screenshot({ path: OUT + 'e2e-' + tag + '-unlock-report.png' });
    if (cont) {
      await cont.scrollIntoViewIfNeeded();
      console.log('UNLOCK_CONTINUE_TABBAR', JSON.stringify(await p.evaluate(tabbarDiag, '#phase1-reveal button[onclick="confirmPhase1()"]')));
      await cont.click({ timeout: 8000 }).catch(e => console.log('CLICKFAIL', e.message.split('\n')[0]));
      await p.waitForTimeout(2500);
    } else console.log('UNLOCK report Continue never became visible');
    const after = await p.evaluate(() => state && state.archetype && (state.archetype.primaryKey + '/' + state.archetype.secondaryKey));
    const back = await p.evaluate(() => ({ screen: (document.querySelector('.screen.active') || {}).id, unlockHidden: document.getElementById('origin-unlock').hidden }));
    console.log('UNLOCK', JSON.stringify({ ...u, back, archetypeBefore: before, archetypeAfter: after, unchanged: before === after }));
    if (back.screen !== 'reveal') { await p.evaluate(() => window.showScreen && showScreen('reveal')); await p.waitForTimeout(1500); }
  } else console.log('UNLOCK', 'no unlock button (birth-first build or chart already present)');

  // ---- Worlds: Enter your worlds -> picker -> tap Enter -> each tab -------
  // Button only: the hidden #auth-save-note ("...enter your worlds...") also matches a text= selector.
  const enter = await p.$('button:has-text("Enter Your Worlds")');
  if (enter) { await enter.scrollIntoViewIfNeeded(); await enter.click(); await p.waitForTimeout(3000); }
  // Guest run (GTM 2026-10-21): a signed-out run gets the save gate here instead of the
  // worlds. Record it, then continue as a saved account so the worlds checks still run.
  // A signed-in run (E2E_PROD) never sees it.
  const saveGate = await p.evaluate(() => { const g = document.getElementById('auth-gate'); return !!(g && g.classList.contains('shown') && g.classList.contains('saving')); });
  console.log('SAVE_GATE', JSON.stringify({ shown: saveGate }));
  if (saveGate) {
    await p.evaluate(() => { closeSaveGate(); localStorage.setItem('altego.owner', 'e2e-user'); sessionStorage.removeItem('altego_guest'); showWorldSelect(); });
    await p.waitForTimeout(3000);
  }
  await p.screenshot({ path: OUT + 'e2e-' + tag + '-world-picker.png' });
  const pick = await p.$('#worlds >> text=/^\\s*enter\\s*→?\\s*$/i');
  if (pick) { await pick.scrollIntoViewIfNeeded(); await pick.click(); await p.waitForTimeout(3000); }
  // ---- Fit check (post-reveal label card on Home): Fits / Sort of / Not me x3, Send ----
  const fit = { shown: false, sent: false, label: null };
  await p.evaluate(() => window.switchWorld && window.switchWorld('home'));
  await p.waitForTimeout(2000);
  fit.dom = await p.evaluate(() => { const b = document.getElementById('fit-check'); if (!b) return 'missing';
    const anc = []; let e = b; while (e && e !== document.body) { const cs = getComputedStyle(e); if (e.hidden || cs.display === 'none' || cs.visibility === 'hidden') anc.push((e.id || e.className || e.tagName).toString().slice(0, 40)); e = e.parentElement; }
    return { hidden: b.hidden, hiddenAncestors: anc }; });
  const fcBox = await p.$('#fit-check:visible');
  if (fcBox) {
    fit.shown = true;
    await fcBox.scrollIntoViewIfNeeded();
    await p.screenshot({ path: OUT + 'e2e-' + tag + '-fit-check.png' });
    const rows = await p.$$('#fit-check .fit-check-row');
    const vals = ['Fits', 'Sort of', 'Not me'];
    for (let i = 0; i < rows.length; i++) { const b = await rows[i].$(`.fit-check-choice:text-is("${vals[i % 3]}")`); if (b) await b.click(); }
    const send = await p.$('#fit-check-send:not([disabled])');
    // Playwright only scrolls until the button is in the viewport, which can leave it under the
    // fixed mobile tab bar. Measure whether the page can scroll it CLEAR of the bar (a real
    // user scrolls further), then center it and tap.
    fit.sendClearOfTabbar = await p.evaluate(tabbarDiag, '#fit-check-send');
    if (send) { await send.click(); await p.waitForTimeout(800); fit.sent = true; }
    fit.status = await p.evaluate(() => (document.getElementById('fit-check-status') || {}).textContent || '');
    await p.evaluate(() => window.AE && window.AE.flush && window.AE.flush(false)); // batch flushes every 4s otherwise
    await p.waitForTimeout(800);
    const hit = sentEvents.find(b => b.includes('fit_check_submit'));
    if (hit) { try { const j = JSON.parse(hit); const ev = (j.events || [j]).find(e => (e.name || e.event) === 'fit_check_submit'); fit.label = ev ? (ev.props || ev.data || ev) : 'unparsed'; } catch (e) { fit.label = 'unparsed'; } }
    await p.waitForTimeout(2000);
    fit.hiddenAfter = await p.evaluate(() => { const b = document.getElementById('fit-check'); return !b || b.hidden; });
  }
  console.log('FIT_CHECK', JSON.stringify(fit));
  const worlds = {};
  for (const w of ['home', 'astra', 'higher', 'brotherhood']) {
    const tab = await p.$(`.mobile-tab[data-world="${w}"]:visible, .app-tab[data-world="${w}"]:visible`);
    if (tab) await tab.click(); else await p.evaluate(x => window.switchWorld && window.switchWorld(x), w);
    await p.waitForTimeout(2500);
    worlds[w] = await p.evaluate(() => {
      const shell = document.querySelector('#app-shell');
      const wc = [...document.querySelectorAll('.world-content')].find(e => e.offsetParent !== null);
      const t = ((wc || shell || document.body).innerText || '').replace(/\s+/g, ' ').trim();
      return { viaTab: true, shellVisible: !!shell && getComputedStyle(shell).display !== 'none', chars: t.length, head: t.slice(0, 110) };
    });
    worlds[w].viaTab = !!tab;
    await p.screenshot({ path: OUT + 'e2e-' + tag + '-world-' + w + '.png' });
  }
  console.log('WORLDS', JSON.stringify(worlds));

  // ---- What a brand-new user actually sees (demo-data / hexagon / report / logo checks) ----
  const checks = await p.evaluate(() => {
    const txt = s => ((document.querySelector(s) || {}).innerText || '').replace(/\s+/g, ' ').trim();
    const out = {};
    out.revealLogo = (document.querySelector('#reveal .reveal-sigil use') || {}).getAttribute ? document.querySelector('#reveal .reveal-sigil use').getAttribute('href') : null;
    out.home = { greeting: txt('.home-greeting'), phase: txt('#home-pathway-phase'), actions: txt('#home-actions-count'), commitments: txt('#home-commitment-count'), circleMeta: txt('[data-world="home"] .snapshot-card:nth-child(4) .snapshot-meta') };
    out.hexState = window.state && state.hexagon;
    out.hexSeed = window.state && state.hexagonSeed;
    if (window.goTo) goTo('higher', 'hexagon');
    if (window.switchHigherScreen) switchHigherScreen('hexagon');
    out.hexShown = [...document.querySelectorAll('.hex-stat-value')].map(e => e.textContent.trim());
    out.actions = (window.state && state.actions || []).map(a => a.text);
    out.commitmentsList = (window.state && state.commitments || []).map(c => c.text);
    if (window.renderBrotherhoodRoll) renderBrotherhoodRoll();
    out.bh = { why: txt('#bh-scope-why'), season: txt('#bh-season'), dock: txt('#bh-dock'), roll: txt('#bh-rank-list').slice(0, 120), carry: txt('#bh-carry-list').slice(0, 120) };
    if (window.renderHouseFeed) renderHouseFeed();
    out.feed = txt('#hf-list').slice(0, 160);
    if (window.switchAstraScreen) { switchWorld && switchWorld('astra'); switchAstraScreen('report'); }
    out.report = { sections: document.querySelectorAll('#astra-report-sections .ctr-section').length, head: txt('#astra-report-sections').slice(0, 100) };
    const st = document.querySelector('.world-subnav-tab[data-astra="mentor"]');
    out.settingsTabVisible = !!st && st.offsetParent !== null;
    const bodyTxt = document.body.innerText;
    out.fakeNames = ['Leo S.', 'Marcus', 'Aurelius', 'James logged', 'Iron Throne — 47', '47 men', 'Council Sun 7pm', '7:42am'].filter(n => bodyTxt.indexOf(n) >= 0);
    return out;
  });
  console.log('CHECKS', JSON.stringify(checks, null, 1));

  // ---- Catalogs (Google Sheets -> import-catalogs.mjs -> /assets/data/catalogs) ----
  await p.waitForFunction(() => window.aeCatalogItems && aeCatalogItems('gym').length && aeCatalogItems('hobbies').length, null, { timeout: 15000 }).catch(() => {});
  const cat = await p.evaluate(() => {
    const out = { hobbiesLoaded: aeCatalogItems('hobbies').length, gymLoaded: aeCatalogItems('gym').length };
    goTo('higher', 'hobbies'); if (window.switchHigherScreen) switchHigherScreen('hobbies');
    renderHigherHobbies();
    out.datalist = document.querySelectorAll('#hobby-catalog option').length;
    const before = Object.assign({}, state.hexagon);
    document.getElementById('hobby-input').value = 'guitar';
    addHobby();
    const hs = ENGINE.getHigher('hobbies') || [];
    const g = hs[hs.length - 1];
    out.addedHobby = g && { name: g.name, practiceTarget: g.practiceTarget, milestone: g.milestone, axis: g.axis };
    if (g) checkInHobby(g.id);
    out.hexSkillBefore = before.skill; out.hexSkillAfter = state.hexagon.skill;
    out.hobbyCard = ((document.querySelector('#hs-hobbies-list .hobby-meta:last-of-type') || document.querySelector('#hs-hobbies-list')) || {}).innerText;
    const plans = {};
    [['beginner', 'gym', 'Build muscle mass', ''], ['intermediate', 'home', 'Get leaner / lose body fat', ''], ['advanced', 'bodyweight', 'Sport-specific performance', 'basketball']].forEach(([lvl, eq, goal, sport]) => {
      const plan = _clientRuleGymPlan({ goal, daysPerWeek: '5', sport, level: lvl, equipment: eq });
      attachGymExercises(plan, { goal, level: lvl, equipment: eq, sport });
      plans[lvl + '/' + eq] = plan.week.filter(d => !d.rest).map(d => d.target + ': ' + (d.exercises || []).map(x => x.name + ' ' + x.rx).join(', '));
    });
    out.plans = plans;
    goTo('higher', 'gym'); if (window.switchHigherScreen) switchHigherScreen('gym');
    document.getElementById('gym-level').value = 'intermediate';
    document.getElementById('gym-equipment').value = 'gym';
    generateTrainingPlan();
    return out;
  });
  await p.waitForTimeout(2500);
  cat.sessionsRendered = await p.evaluate(() => ({ days: document.querySelectorAll('#hs-gym-sessions .gym-session').length, exercises: document.querySelectorAll('#hs-gym-sessions .gym-ex-list li').length, todayOpen: !!document.querySelector('#hs-gym-sessions .gym-session.today[open]') }));
  console.log('CATALOGS', JSON.stringify(cat, null, 1));
  await p.screenshot({ path: OUT + 'e2e-' + tag + '-gym-sessions.png' });
  // The checks above switch worlds synchronously; wait out the world crossfade or the
  // shot catches two screens half-faded on top of each other.
  await p.waitForTimeout(1500);
  if (await p.$('.world-content[data-world="astra"]')) await p.screenshot({ path: OUT + 'e2e-' + tag + '-astra-report.png' });
  await p.evaluate(() => { window.goTo && goTo('higher', 'hexagon'); });
  await p.waitForTimeout(1500);
  await p.screenshot({ path: OUT + 'e2e-' + tag + '-hexagon.png' });
  await p.evaluate(() => { window.goTo && goTo('brotherhood', 'roll'); });
  await p.waitForTimeout(1500);
  await p.screenshot({ path: OUT + 'e2e-' + tag + '-brotherhood-after.png' });
  console.log('ERRORS console', JSON.stringify(cerr.slice(0, 5)), 'page', JSON.stringify(errs.slice(0, 5)));

  if (PROD) {
    await p.waitForTimeout(4000);
    const row = (await db.query(
      `select p.archetype, p.onboarding_complete, p.pathway_phase, length(p.data::text) as data_len, p.updated_at
         from profiles p join users u on u.id = p.user_id where lower(u.email) = lower($1)`, [email])).rows[0];
    console.log('DB PROFILE', JSON.stringify(row || null));
    const p2 = await (await b.newContext(device())).newPage();
    await p2.route('**/api/events', r => r.abort());
    await signIn(p2);
    await p2.waitForTimeout(3000);
    console.log('SECOND DEVICE', JSON.stringify(await p2.evaluate(() => ({
      screen: (document.querySelector('.screen.active') || {}).id,
      text: (document.body.innerText || '').replace(/\s+/g, ' ').slice(0, 140),
    }))));
    await p2.screenshot({ path: OUT + 'e2e-' + tag + '-second-device.png' });
  }
} finally {
  if (PROD) {
    await db.query('delete from users where lower(email) = lower($1)', [email]);
    await db.query('delete from auth_magic_links where lower(email) = lower($1)', [email]);
    const left = (await db.query('select count(*)::int as n from users where lower(email) = lower($1)', [email])).rows[0].n;
    console.log('CLEANUP test users left:', left);
    await db.end();
  }
  await b.close();
}
