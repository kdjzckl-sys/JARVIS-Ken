// LIVE end-to-end of the reel funnel as an Instagram in-app visitor, events NOT blocked.
// Lands on /?h=<hook>&via=<test tag>, taps the hero CTA, runs the whole guest intake to the reveal,
// taps "Enter Your Worlds" (expects the save gate + in-app note), flushes analytics, then reads
// GET /api/events/via and /api/events/funnel to prove landing -> start -> finish registered.
// Writes ONE test browser into the prod funnel under a test-* tag: subtract it from readouts.
//   node os/altego/beta-launch/live-ig-funnel.mjs [tag=test-ep998] [hook=quit] [chromium|webkit]
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const pw = require('playwright');

const BASE = 'https://www.alt-ego.org';
const tag = process.argv[2] || 'test-ep998';
const hook = process.argv[3] || 'quit';
const engine = process.argv[4] || 'chromium';
if (!/^test-ep\d{1,3}$/.test(tag)) { console.error('tag must be test-epN'); process.exit(2); }
const env = readFileSync('C:/Users/lionelke/Downloads/Alt.-Ego-/server/.env', 'utf8');
const TOKEN = ((env.match(/^ADMIN_TOKEN=(.*)$/m) || [])[1] || '').trim().replace(/^["']|["']$/g, '');
if (!TOKEN) { console.error('ADMIN_TOKEN missing'); process.exit(1); }
const IG_UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Instagram 340.0.0.0';

const getJ = async path => { const r = await fetch(BASE + path, { headers: { 'x-admin-token': TOKEN } }); if (!r.ok) throw new Error(path + ' ' + r.status); return r.json(); };
const viaRow = async () => ((await getJ('/api/events/via?days=1')).rows || []).find(x => x.via === tag) || { landed: 0, cta: 0, intake_start: 0, intake_complete: 0 };
const funnel1 = async () => { const j = await getJ('/api/events/funnel?days=1'); const by = {}; for (const row of j.funnel) if (!row.step) by[row.name] = (by[row.name] || 0) + row.people; return by; };

const before = { via: await viaRow(), funnel: await funnel1() };
const b = await pw[engine].launch();
const ctx = await b.newContext({ userAgent: IG_UA, viewport: { width: 390, height: 844 }, isMobile: engine === 'chromium' ? true : undefined, hasTouch: true });
const sent = [], resp = [], errs = [];
// DRY=1: events are answered locally (204) and never reach prod; for debugging the driver.
const DRY = process.env.DRY === '1';
if (DRY) await ctx.route('**/api/events', r => { sent.push(r.request().postData() || ''); return r.fulfill({ status: 204, body: '' }); });
const p = await ctx.newPage();
p.on('pageerror', e => errs.push(String(e).slice(0, 160)));
p.on('request', rq => { if (!DRY &&/\/api\/events$/.test(rq.url()) && rq.method() === 'POST') sent.push(rq.postData() || ''); });
p.on('response', r => { if (/\/api\/events$/.test(r.url())) resp.push(r.status()); });
const out = { tag, hook, engine };
try {
  await p.goto(`${BASE}/?h=${hook}&via=${tag}`, { waitUntil: 'networkidle' });
  out.headline = ((await p.evaluate(() => (document.querySelector('.hero h1') || {}).innerText)) || '').replace(/\s+/g, ' ');
  await p.click('[data-ae-cta="hero"]');
  await p.waitForURL(/\/app|alt-ego-app/, { timeout: 20000 });
  await p.waitForSelector('#q-textarea', { state: 'visible', timeout: 25000 }).catch(() => {});
  out.atPrompt1 = await p.evaluate(() => ({ gate: document.getElementById('auth-gate').classList.contains('shown'), guest: !!sessionStorage.getItem('altego_guest'), screen: (document.querySelector('.screen.active') || {}).id }));

  const FWD = /^(begin|continue|next|submit|confirm|reveal|see|finish|done|i'?m ready|start|enter|proceed|lock|save|that'?s me|yes|compute|calculate|initiate|show|open|go|accept|keep|this is|it fits|correct|onward)/i;
  let last = '', same = 0, steps = 0;
  for (; steps < 900; steps++) {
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
        if (t === 'date') set(el, '2006-06-15'); else if (t === 'time') set(el, '14:30'); else if (t === 'number') set(el, '5');
        else set(el, 'I keep my promises when someone is watching, and I drift when nobody is. I want to train hard and build something real.');
        acted.push(t || el.tagName);
      }
      const opts = [...root.querySelectorAll('button, [role=button], .option, .choice, [data-value], [data-choice]')].filter(vis);
      const isChoice = e => /option|choice|card|pill|answer|chip|tile|dilemma|scale|likert/i.test(e.className + ' ' + (e.getAttribute('data-value') !== null ? 'option' : ''));
      const isSel = e => /selected|active|chosen|is-on/i.test(e.className) || e.getAttribute('aria-pressed') === 'true';
      const choice = opts.find(e => !FWD.test((e.innerText || '').trim()) && isChoice(e) && !isSel(e));
      if (choice && !opts.some(e => isChoice(e) && isSel(e))) { choice.click(); return { id, acted: [...acted, 'choice'] }; }
      const fwd = opts.filter(e => !e.disabled && FWD.test((e.innerText || e.getAttribute('aria-label') || '').trim()));
      const btn = fwd[fwd.length - 1];
      if (btn) { btn.scrollIntoView(); btn.click(); return { id, acted, clicked: (btn.innerText || '').trim().slice(0, 30) }; }
      return { id, acted, stuck: true, text: (root.innerText || '').slice(0, 200) };
    }, FWD.source);
    if (st.done) { out.reached = st.id; break; }
    const sig = JSON.stringify(st); same = sig === last ? same + 1 : 0; last = sig;
    if (same > 12) { out.stuck = sig.slice(0, 300);
      out.stuckDom = await p.evaluate(() => { const scr = document.querySelector('.screen.active'); const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden'; };
        return { text: (scr.innerText || '').replace(/\s+/g, ' ').slice(0, 400), buttons: [...scr.querySelectorAll('button,[role=button],[data-value]')].filter(vis).map(e => (e.className + '|' + (e.innerText || '').trim()).slice(0, 70)).slice(0, 25) }; });
      await p.screenshot({ path: 'C:/Users/lionelke/Downloads/JARVIS/os/altego/beta-launch/live-ig-stuck.png' });
      break; }
    await p.waitForTimeout(Number(process.env.PACE_MS || 250));   // PACE_MS=1200 ~ a human tap cadence
    if (st.acted && st.acted.length && !st.clicked) await p.waitForTimeout(700);
  }
  out.steps = steps;
  await p.waitForTimeout(9000);
  out.reveal = await p.evaluate(() => ({ screen: (document.querySelector('.screen.active') || {}).id, archetype: ((document.querySelector('.reveal-archetype') || {}).innerText || '').slice(0, 40) }));
  console.error('reveal', JSON.stringify(out.reveal), 'steps', steps, out.stuck || '');
  // Several "Enter Your Worlds" buttons exist in the DOM; only the reveal's is visible.
  const enter = p.locator('button:visible', { hasText: 'Enter Your Worlds' }).first();
  out.enterVisible = await enter.count() > 0;
  if (out.enterVisible) { await enter.scrollIntoViewIfNeeded({ timeout: 10000 }).catch(() => {}); await enter.click({ timeout: 10000 }).catch(e => { out.enterErr = String(e).slice(0, 120); }); await p.waitForTimeout(2500); }
  out.saveGate = await p.evaluate(() => { const g = document.getElementById('auth-gate'); const n = document.getElementById('auth-save-note');
    return { shown: !!(g && g.classList.contains('shown') && g.classList.contains('saving')), inAppNote: !!(n && n.offsetParent), noteText: n ? (n.innerText || '').slice(0, 140) : null }; });
  await p.evaluate(() => window.AE && window.AE.flush && window.AE.flush(false));
  await p.waitForTimeout(5000);
} finally { await b.close(); }

const names = new Set();
for (const s of sent) { try { const j = JSON.parse(s); for (const e of (j.events || [j])) names.add(e.name + (e.step ? ':' + e.step : '')); } catch {} }
const pick = ['landing_view', 'landing_cta_click', 'app_view', 'guest_start', 'intake_start', 'intake_complete', 'save_gate_view', 'gate_view'];
out.emitted = pick.filter(n => [...names].includes(n));
out.landingCarriedVia = sent.some(s => s.includes('"landing_view"') && s.includes(`"via":"${tag}"`));
out.postStatuses = [...new Set(resp)];
out.pageErrors = errs;
await new Promise(r => setTimeout(r, 3000));
const after = { via: await viaRow(), funnel: await funnel1() };
out.viaBefore = before.via; out.viaAfter = after.via;
out.funnelDelta = Object.fromEntries(pick.map(k => [k, (after.funnel[k] || 0) - (before.funnel[k] || 0)]));
out.ok = out.landingCarriedVia && after.via.landed === before.via.landed + 1 && after.via.intake_start === before.via.intake_start + 1 && after.via.intake_complete === before.via.intake_complete + 1;
console.log(JSON.stringify(out, null, 1));
process.exit(out.ok ? 0 : 3);
