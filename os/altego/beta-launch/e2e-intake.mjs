// Drives a full intake -> reveal on a LOCAL Alt. Ego server (no DB). Generic: on each
// step it fills what is visible and presses the forward button. Logs where it gets stuck.
//   node os/altego/beta-launch/e2e-intake.mjs [base]
import { createRequire } from 'node:module';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const pw = require('playwright'); const engine = process.argv[3] || 'chromium'; const chromium = pw[engine];
const base = process.argv[2] || 'http://localhost:3077';
const b = await chromium.launch();
const ctx = await b.newContext(engine === 'webkit' ? { ...pw.devices['iPhone 13'] } : { viewport: { width: 390, height: 844 } });
const p = await ctx.newPage();
const errs = []; p.on('pageerror', e => errs.push(e.message));
await p.route('**/api/events', r => r.abort());
await p.goto(base + '/app', { waitUntil: 'networkidle' });
await p.evaluate(() => { const g = document.getElementById('auth-gate'); if (g) g.classList.remove('shown'); });
// Birth step typed like a person (WebKit ignores the DOM value setter on the geo lookup).
await p.click('text=Begin Initiation'); await p.waitForTimeout(800);
await p.fill('input[name=rawName]', 'Test User'); await p.fill('input[name=rawDate]', '2006-06-15'); await p.fill('input[name=rawTime]', '14:30');
await p.fill('#rawPlaceText', 'New York'); await p.waitForSelector('#birthplace-results .geo-item', { timeout: 15000 }); await p.click('#birthplace-results .geo-item');
await p.click('text=Compute My Field'); await p.waitForTimeout(1500);
const FWD = /^(begin|continue|next|submit|confirm|reveal|see|finish|done|i'?m ready|start|enter|proceed|lock|save|that'?s me|yes|compute|calculate|initiate|show|open|go|accept|keep|this is|it fits|correct|onward)/i;
let last = '', same = 0, trail = [];
for (let i = 0; i < 900; i++) {
  const st = await p.evaluate(async (fwdSrc) => {
    const FWD = new RegExp(fwdSrc, 'i');
    const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && !e.closest('[hidden]'); };
    const scr = document.querySelector('.screen.active'); const id = scr ? scr.id : 'none';
    if (id === 'reveal' || id === 'scoring-error' || id === 'worlds') return { id, done: true };
    const root = scr || document.body;
    const set = (el, v) => { const proto = el.tagName === 'TEXTAREA' ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype; Object.getOwnPropertyDescriptor(proto, 'value').set.call(el, v); el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); };
    let acted = [];
    for (const el of root.querySelectorAll('input, textarea, select')) {
      if (!vis(el) || el.disabled) continue;
      const t = (el.type || '').toLowerCase();
      if (el.tagName === 'SELECT') { if (el.selectedIndex <= 0 && el.options.length > 1) { el.selectedIndex = 1; el.dispatchEvent(new Event('change', { bubbles: true })); acted.push('select'); } continue; }
      if (t === 'radio') { const name = el.name; if (name && !root.querySelector(`input[name="${name}"]:checked`)) { el.click(); acted.push('radio'); } continue; }
      if (t === 'checkbox') continue;
      if (t === 'range') { set(el, String(Math.round((+el.min + +el.max) / 2) + 1)); acted.push('range'); continue; }
      if (el.value) continue;
      if (t === 'date') set(el, '2006-06-15');
      else if (t === 'time') set(el, '14:30');
      else if (t === 'email') set(el, 'e2e@example.invalid');
      else if (t === 'number') set(el, '5');
      else if (/place|city|birth|location|geo/i.test(el.id + el.name + el.placeholder)) { set(el, 'New York'); }
      else if (/name/i.test(el.id + el.name + el.placeholder)) set(el, 'Test');
      else set(el, 'I keep my promises when someone is watching, and I drift when nobody is. I want to train hard and build something real.');
      acted.push(t || el.tagName);
    }
    // choose an unselected option-like button if the step has choices
    const opts = [...root.querySelectorAll('button, [role=button], .option, .choice, [data-value], [data-choice], .geo-item')].filter(vis);
    const geo = opts.find(e => e.classList.contains('geo-item'));
    if (geo) { geo.click(); return { id, acted: [...acted, 'geo'] }; }
    const choice = opts.find(e => !FWD.test((e.innerText || '').trim()) && /option|choice|card|pill|answer|chip|tile|dilemma|scale|likert/i.test(e.className + ' ' + (e.getAttribute('data-value') !== null ? 'option' : '')) && !/selected|active|chosen|is-on/i.test(e.className) && e.getAttribute('aria-pressed') !== 'true');
    const selectedAny = opts.some(e => /selected|active|chosen|is-on/i.test(e.className) && /option|choice|card|pill|answer|chip|tile|dilemma|scale|likert/i.test(e.className));
    if (choice && !selectedAny) { choice.click(); return { id, acted: [...acted, 'choice:' + (choice.innerText || '').trim().slice(0, 30)] }; }
    const fwd = opts.filter(e => !e.disabled && FWD.test((e.innerText || e.getAttribute('aria-label') || '').trim()));
    const btn = fwd[fwd.length - 1];
    if (btn) { const q = (root.innerText || '').replace(/s+/g,' ').slice(0, 120); btn.scrollIntoView(); btn.click(); return { id, acted, clicked: (btn.innerText || '').trim().slice(0, 30), q }; }
    return { id, acted, stuck: true, buttons: opts.map(e => (e.innerText || e.className).trim().slice(0, 25)).slice(0, 15), text: (root.innerText || '').slice(0, 300) };
  }, FWD.source);
  if (st.done) { trail.push(st.id); console.log('REACHED', st.id, 'after', i, 'steps'); break; }
  const sig = JSON.stringify(st);
  same = sig === last ? same + 1 : 0; last = sig;
  if (i % 10 === 0 || st.stuck || same > 2) console.log(i, JSON.stringify(st).slice(0, 400));
  if (same > 8) { console.log('STUCK'); break; }
  await p.waitForTimeout(st.acted && st.acted.some(a => a === 'geo' || /place/.test(a)) ? 900 : 250);
  if (st.acted && st.acted.includes('text') && !st.clicked) await p.waitForTimeout(700);
}
await p.waitForTimeout(9000);
for (let k = 0; k < 3; k++) { await p.screenshot({ path: 'C:/Users/lionelke/Downloads/JARVIS/os/altego/beta-launch/e2e-' + engine + '-reveal-' + k + '.png' }); await p.evaluate(() => { const s = document.querySelector(".screen.active") || document.scrollingElement; s.scrollBy(0, 700); window.scrollBy(0, 700); }); await p.waitForTimeout(1500); }
const final = await p.evaluate(() => ({ screen: (document.querySelector('.screen.active') || {}).id, archetype: (document.querySelector('.reveal-archetype') || {}).innerText }));
console.log('FINAL', JSON.stringify(final), 'pageErrors', errs.slice(0, 5));
await p.screenshot({ path: 'C:/Users/lionelke/Downloads/JARVIS/os/altego/beta-launch/e2e-final.png' });
await b.close();
