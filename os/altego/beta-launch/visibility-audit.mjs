// Visibility audit of the Alt. Ego test flow (entry -> birth -> origin report -> reconfirm ->
// 8 prompts -> 20 dilemmas -> reveal) at phone sizes. MEASURES, does not eyeball
// (.claude/skills/webview-ui): at every step it records, for the ACTIVE screen only:
//   hscroll   page wider than the viewport (sideways scroll)
//   offscreen visible text/control sticking out past the left/right edge
//   clipped   text cut by its own box (overflow hidden + scroll size > client size)
//   tiny      rendered text under 12px
//   contrast  text below WCAG AA vs. its nearest solid background (unknown over images/gradients)
//   ghost     text still painted at <15% opacity after the screen settled (stuck fade-in)
//   fwd       the forward button cannot be scrolled into view, is covered, or is < 44px tall
//   choice    an answer option < 44px tall or covered
//   inputzoom input/select/textarea font < 16px (iOS Safari zooms the page on focus)
//
// LOCAL only (no DB):  node visibility-audit.mjs [base=http://localhost:3077]
// Output: console summary + os/altego/beta-launch/vis/<profile>/NN-<screen>.png + vis/report.json
// NOT covered (on-device unverified): software keyboard overlap, safe-area insets, real iOS fonts.
import { createRequire } from 'node:module';
import fs from 'node:fs';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const pw = require('playwright');

const base = (process.argv[2] || 'http://localhost:3077').replace(/\/+$/, '');
const ONLY = process.argv[3] || '';
const OUT = 'C:/Users/lionelke/Downloads/JARVIS/os/altego/beta-launch/vis/';
const PROFILES = [
  { name: 'android-360x740', engine: 'chromium', ctx: { viewport: { width: 360, height: 740 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 } },
  { name: 'iphoneSE-375x667', engine: 'chromium', ctx: { viewport: { width: 375, height: 667 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 } },
  { name: 'phone-414x896', engine: 'chromium', ctx: { viewport: { width: 414, height: 896 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 } },
  { name: 'iphone13-webkit', engine: 'webkit', ctx: null },
].filter(p => !ONLY || p.name.includes(ONLY));

const FWD = /^(begin|continue|next|submit|confirm|reveal|see|finish|done|i'?m ready|start|enter|proceed|lock|save|that'?s me|yes|compute|calculate|initiate|show|open|go|accept|keep|this is|it fits|correct|onward)/i;

// Runs in the page. Measures the active screen; returns issues.
const AUDIT = (fwdSrc) => new Promise(res => requestAnimationFrame(() => requestAnimationFrame(() => {
  const FWD = new RegExp(fwdSrc, 'i');
  const vw = innerWidth, vh = innerHeight;
  const scr = document.querySelector('.screen.active');
  const root = scr || document.body;
  const id = scr ? scr.id : 'none';
  const issues = [];
  const add = (kind, el, detail) => issues.push({ kind, sel: desc(el), text: el ? (el.innerText || el.value || el.placeholder || '').replace(/\s+/g, ' ').trim().slice(0, 70) : '', detail });
  function desc(el) { if (!el || !el.tagName) return ''; let s = el.tagName.toLowerCase(); if (el.id) s += '#' + el.id; else if (el.classList.length) s += '.' + [...el.classList].slice(0, 2).join('.'); return s; }
  const shown = el => { if (el.closest('[hidden]')) return false; const s = getComputedStyle(el); if (s.display === 'none' || s.visibility === 'hidden') return false; const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const effOpacity = el => { let o = 1; for (let e = el; e && e.nodeType === 1; e = e.parentElement) o *= parseFloat(getComputedStyle(e).opacity || '1'); return o; };
  const parseRGB = c => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const v = m[1].split(/[ ,/]+/).filter(Boolean).map(Number); return { r: v[0], g: v[1], b: v[2], a: v.length > 3 ? v[3] : 1 }; };
  const lum = ({ r, g, b }) => { const f = x => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const bgOf = el => { for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const s = getComputedStyle(e); if (s.backgroundImage && s.backgroundImage !== 'none') return null; const c = parseRGB(s.backgroundColor); if (c && c.a > 0.85) return c; } const b = parseRGB(getComputedStyle(document.body).backgroundColor); return b && b.a > 0.85 ? b : { r: 5, g: 5, b: 16, a: 1 }; };

  if (document.documentElement.scrollWidth > vw + 1) issues.push({ kind: 'hscroll', sel: 'html', text: '', detail: document.documentElement.scrollWidth + 'px > ' + vw });

  // text-bearing leaves
  const leaves = [...root.querySelectorAll('*')].filter(el => shown(el) && [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 1));
  for (const el of leaves) {
    const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
    if (r.right > vw + 1 || r.left < -1) add('offscreen', el, `x ${Math.round(r.left)}..${Math.round(r.right)} of ${vw}`);
    const ox = s.overflowX, oy = s.overflowY;
    if ((/(hidden|clip)/.test(ox) && el.scrollWidth > el.clientWidth + 1) || (/(hidden|clip)/.test(oy) && el.scrollHeight > el.clientHeight + 2) || (s.textOverflow === 'ellipsis' && el.scrollWidth > el.clientWidth + 1)) add('clipped', el, `${el.scrollWidth}x${el.scrollHeight} in ${el.clientWidth}x${el.clientHeight}`);
    const fs = parseFloat(s.fontSize);
    if (fs < 12) add('tiny', el, fs + 'px');
    const op = effOpacity(el);
    if (op < 0.15) { add('ghost', el, 'opacity ' + op.toFixed(2)); continue; }
    const fg = parseRGB(s.color); const bg = bgOf(el);
    if (fg && bg) {
      const a = (fg.a == null ? 1 : fg.a) * op;
      const mix = { r: fg.r * a + bg.r * (1 - a), g: fg.g * a + bg.g * (1 - a), b: fg.b * a + bg.b * (1 - a) };
      const L1 = lum(mix), L2 = lum(bg); const ratio = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
      const large = fs >= 24 || (fs >= 18.66 && parseInt(s.fontWeight, 10) >= 700);
      if (ratio < (large ? 3 : 4.5)) add('contrast', el, ratio.toFixed(2) + ':1 at ' + fs + 'px');
    }
  }
  // overlap: pinned elements (position fixed/absolute: progress strip, Feedback tab) whose
  // box intersects text or controls they don't contain. Added after the first run missed
  // both collisions that the screenshots showed.
  const pinned = [...document.querySelectorAll('.phase-indicator, .ae-fb-tab, [class*="fixed"], [class*="sticky"]')].filter(e => shown(e) && /fixed|absolute|sticky/.test(getComputedStyle(e).position));
  const targets = [...leaves, ...root.querySelectorAll('input, textarea, select, button')].filter(shown);
  for (const pe of pinned) {
    const a = pe.getBoundingClientRect();
    for (const t of targets) {
      if (pe.contains(t) || t.contains(pe)) continue;
      const b = t.getBoundingClientRect();
      const w = Math.min(a.right, b.right) - Math.max(a.left, b.left), h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (w > 2 && h > 2) add('overlap', t, 'under ' + desc(pe) + ' by ' + Math.round(w) + 'x' + Math.round(h) + 'px');
    }
  }
  // inputs
  for (const el of root.querySelectorAll('input, textarea, select')) {
    if (!shown(el) || el.type === 'hidden' || el.type === 'radio' || el.type === 'checkbox') continue;
    const fs = parseFloat(getComputedStyle(el).fontSize);
    if (fs < 16) add('inputzoom', el, fs + 'px');
    const r = el.getBoundingClientRect(); if (r.right > vw + 1 || r.left < -1) add('offscreen', el, `x ${Math.round(r.left)}..${Math.round(r.right)} of ${vw}`);
  }
  // controls: forward + choices
  const ctrls = [...root.querySelectorAll('button, [role=button], .option, .choice, [data-value], [data-choice]')].filter(shown);
  const reach = el => { el.scrollIntoView({ block: 'center', inline: 'nearest' }); const r = el.getBoundingClientRect(); const inView = r.top >= -1 && r.bottom <= vh + 1 && r.left >= -1 && r.right <= vw + 1; const cx = Math.min(vw - 1, Math.max(0, r.left + r.width / 2)), cy = Math.min(vh - 1, Math.max(0, r.top + r.height / 2)); const hit = document.elementFromPoint(cx, cy); const ok = !!hit && (hit === el || el.contains(hit) || hit.contains(el)); return { r, inView, ok, hit }; };
  const fwd = ctrls.filter(e => !e.disabled && FWD.test((e.innerText || e.getAttribute('aria-label') || '').trim()));
  const isChoice = e => /option|choice|card|pill|answer|chip|tile|dilemma|scale|likert/i.test(e.className + ' ' + (e.getAttribute('data-value') !== null ? 'option' : ''));
  const y0 = scrollY;
  for (const el of fwd) {
    const { r, inView, ok, hit } = reach(el);
    if (!inView) add('fwd', el, 'cannot be scrolled fully into view: ' + Math.round(r.top) + '..' + Math.round(r.bottom) + ' of ' + vh);
    else if (!ok) add('fwd', el, 'covered by ' + desc(hit));
    if (r.height < 44) add('fwd', el, 'height ' + Math.round(r.height) + 'px');
  }
  for (const el of ctrls.filter(e => isChoice(e) && !fwd.includes(e))) {
    const { r, inView, ok, hit } = reach(el);
    if (!inView) add('choice', el, 'not reachable: ' + Math.round(r.top) + '..' + Math.round(r.bottom) + ' of ' + vh);
    else if (!ok) add('choice', el, 'covered by ' + desc(hit));
    if (r.height < 44) add('choice', el, 'height ' + Math.round(r.height) + 'px');
  }
  scrollTo(0, y0);
  const counter = (root.querySelector('#q-counter, #rc-counter, .q-counter') || {}).innerText || '';
  res({ id, counter: counter.trim(), issues });
})));

const DRIVE = (fwdSrc) => {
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
  if (choice && !opts.some(e => isChoice(e) && isSel(e))) { const c = (root.querySelector('#q-counter, #rc-counter') || {}).innerText || ''; choice.click(); return { id, c, acted: [...acted, 'choice'] }; }
  const fwd = opts.filter(e => !e.disabled && FWD.test((e.innerText || e.getAttribute('aria-label') || '').trim()));
  const btn = fwd[fwd.length - 1];
  if (btn) { btn.scrollIntoView(); btn.click(); return { id, acted, clicked: (btn.innerText || '').trim().slice(0, 30) }; }
  return { id, acted, stuck: true };
};

const report = {};
for (const prof of PROFILES) {
  const dir = OUT + prof.name + '/'; fs.mkdirSync(dir, { recursive: true });
  for (const f of fs.readdirSync(dir)) fs.unlinkSync(dir + f);
  const b = await pw[prof.engine].launch();
  const ctx = await b.newContext(prof.ctx || { ...pw.devices['iPhone 13'] });
  const p = await ctx.newPage();
  await p.route('**/api/events', r => r.abort());
  const seen = new Map(); let shot = 0;
  const audit = async (label) => {
    await p.waitForTimeout(900); // let fades settle before judging opacity
    const a = await p.evaluate(AUDIT, FWD.source);
    const key = a.id + (a.counter ? ' ' + a.counter : '') + (label ? ' ' + label : '');
    if (!seen.has(key)) {
      seen.set(key, a.issues);
      shot++; await p.screenshot({ path: dir + String(shot).padStart(2, '0') + '-' + key.replace(/[^a-z0-9]+/gi, '_').slice(0, 50) + '.png' });
    }
  };
  try {
    await p.goto(base + '/app', { waitUntil: 'networkidle' });
    await p.evaluate(() => { const g = document.getElementById('auth-gate'); if (g) g.classList.remove('shown'); });
    await audit();
    await p.click('text=Begin Initiation'); await p.waitForTimeout(800);
    await audit('empty');
    await p.fill('input[name=rawName]', 'Test User');
    await p.fill('input[name=rawDate]', '2006-06-15');
    await p.fill('input[name=rawTime]', '14:30');
    await p.fill('#rawPlaceText', 'New York');
    await p.waitForSelector('#birthplace-results .geo-item', { timeout: 15000 });
    await audit('geo-open');
    await p.click('#birthplace-results .geo-item');
    await p.click('text=See My Chart'); await p.waitForTimeout(1500);
    let last = '', same = 0;
    for (let i = 0; i < 900; i++) {
      const id = await p.evaluate(() => (document.querySelector('.screen.active') || {}).id);
      // Loader screens auto-advance; wait them out instead of counting them as stuck.
      if (['phase1', 'phase2'].includes(id)) { await p.waitForTimeout(1000); same = 0; continue; }
      // The reveal fades in over ~5s; it is measured once, settled, as 'final' below.
      if (id !== 'reveal' && id !== 'worlds' && id !== 'scoring-error') await audit();
      const st = await p.evaluate(DRIVE, FWD.source);
      if (st.done) break;
      const sig = JSON.stringify(st); same = sig === last ? same + 1 : 0; last = sig;
      if (same > 12) { console.log(prof.name, 'STUCK', sig.slice(0, 200)); break; }
      await p.waitForTimeout(250);
      if (st.acted && st.acted.length && !st.clicked) await p.waitForTimeout(700);
    }
    await p.waitForTimeout(9000);
    await audit('final');
    // Reveal fade-ins: what state are the animations actually in?
    const anim = await p.evaluate(() => ['.reveal-meta', '.reveal-pathway', '.reveal-cta', '#reveal-philosophy', '.reveal-essence'].map(s => {
      const el = document.querySelector(s); if (!el) return [s, 'missing'];
      const cs = getComputedStyle(el);
      return [s, { opacity: cs.opacity, display: cs.display, anims: el.getAnimations().map(a => ({ name: a.animationName, state: a.playState, t: Math.round(a.currentTime || 0) })), screenActive: !!el.closest('.screen.active') }];
    }));
    console.log(prof.name, 'REVEAL-ANIM', JSON.stringify(anim));
    await p.evaluate(() => { const r = document.getElementById('reveal'); if (r) r.scrollTop = r.scrollHeight; window.scrollTo(0, document.body.scrollHeight); });
    await p.waitForTimeout(1500);
    await p.screenshot({ path: dir + '99-reveal-bottom.png' });
  } catch (e) { console.log(prof.name, 'ERROR', e.message.slice(0, 200)); }
  await b.close();
  // collapse: kind -> unique (sel|text|detail) with the screens it appeared on
  const agg = {};
  for (const [screen, iss] of seen) for (const it of iss) {
    const k = it.kind + ' | ' + it.sel + ' | ' + it.text + ' | ' + it.detail;
    (agg[k] = agg[k] || new Set()).add(screen.split(' ')[0]);
  }
  report[prof.name] = { screens: seen.size, issues: Object.fromEntries(Object.entries(agg).map(([k, v]) => [k, [...v]])) };
  const byKind = {}; for (const k of Object.keys(agg)) { const kind = k.split(' | ')[0]; byKind[kind] = (byKind[kind] || 0) + 1; }
  console.log(prof.name, 'screens', seen.size, 'issue kinds', JSON.stringify(byKind));
}
fs.writeFileSync(OUT + 'report.json', JSON.stringify(report, null, 1));
console.log('report ->', OUT + 'report.json');
