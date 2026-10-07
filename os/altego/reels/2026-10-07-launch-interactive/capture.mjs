// Records the REAL Alt. Ego app being used (local, no DB, events blocked) for the interactive launch video.
//   node capture.mjs [base=http://localhost:3077]   ->  capture.mp4 (780x1688 @30, phone 390x844 at 2x) + markers.json
// A person-paced run: types the birth step, scrolls the chart, types one prompt, taps one dilemma,
// then fast-forwards (recording paused) to the reveal and records the reveal animation, scrolls it,
// and walks the worlds (Astra Origin Report, Higher-Self, Brotherhood) with smooth wheel scrolling.
// Frames: each CDP screencast frame (sent only when the page repaints) is written to frames/ with its recorded time;
// ffmpeg encodes AFTER the browser closes (concat demuxer, exact durations). Run 1/2 encoded live and ffmpeg fell behind
// (backlog 710 frames in Node memory on a starved box -> OOM, no moov atom). Nothing is buffered in memory now.
import { createRequire } from 'node:module';
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const pw = require('playwright');
const HERE = path.dirname(fileURLToPath(import.meta.url));
const base = (process.argv[2] || 'http://localhost:3077').replace(/\/+$/, '');
const FF = 'C:/Users/lionelke/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-8.1.1-full_build/bin/ffmpeg.exe';
const W = 780, H = 1688, FPS = 30;
const sleep = ms => new Promise(r => setTimeout(r, ms));
const FR = path.join(HERE, 'frames');
fs.rmSync(FR, { recursive: true, force: true }); fs.mkdirSync(FR);

const b = await pw.chromium.launch({ args: ['--disk-cache-size=1'] });
const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, hasTouch: false });
const p = await ctx.newPage();
await p.route('**/api/events', r => r.abort());
const cdp = await ctx.newCDPSession(p);

let recording = false, recStart = 0, recBank = 0, latest = null;
const frames = [];                                    // { f, t } in recorded seconds
const markers = [];
const recTime = () => recBank + (recording ? (Date.now() - recStart) / 1000 : 0);
const save = buf => { const f = String(frames.length).padStart(6, '0') + '.jpg'; fs.writeFileSync(path.join(FR, f), buf); frames.push({ f, t: recTime() }); };
cdp.on('Page.screencastFrame', async ({ data, sessionId }) => {
  latest = Buffer.from(data, 'base64');
  if (recording) save(latest);
  try { await cdp.send('Page.screencastFrameAck', { sessionId }); } catch {}
});
// On resume, re-emit the current screen at once (the screencast only sends a frame on the next repaint).
const rec = on => {
  if (on && !recording) { recStart = Date.now(); recording = true; if (latest) save(latest); }
  else if (!on && recording) { recBank += (Date.now() - recStart) / 1000; recording = false; }
};
// Each mark logs how long the previous segment really took, so a slow box shows up mid-run.
let lastMark = 0;
const mark = name => {
  const t = recTime(); markers.push({ name, frame: Math.floor(t * FPS), t: +t.toFixed(3) });
  console.log('mark', name, t.toFixed(2), 'seg', (t - lastMark).toFixed(1) + 's', 'frames', frames.length);
  lastMark = t;
};

// Tap ripple so the viewer sees where a finger went (real pointer events only).
await p.addInitScript(() => {
  addEventListener('pointerdown', e => {
    if (!e.isTrusted || (!e.clientX && !e.clientY)) return;
    const d = document.createElement('div');
    d.style.cssText = `position:fixed;left:${e.clientX - 22}px;top:${e.clientY - 22}px;width:44px;height:44px;border-radius:50%;` +
      'background:rgba(243,240,233,.28);border:2px solid rgba(243,240,233,.7);pointer-events:none;z-index:2147483647;' +
      'transition:transform .45s ease-out,opacity .45s ease-out;transform:scale(.6)';
    document.documentElement.appendChild(d);
    requestAnimationFrame(() => { d.style.transform = 'scale(1.4)'; d.style.opacity = '0'; });
    setTimeout(() => d.remove(), 600);
  }, true);
});

async function glide(px, ms, x = 195, y = 520) {
  await p.mouse.move(x, y);
  const steps = Math.max(1, Math.round(ms / 16));
  for (let i = 0; i < steps; i++) {
    const k = (1 - Math.cos(Math.PI * (i + 1) / steps)) / 2 - (1 - Math.cos(Math.PI * i / steps)) / 2; // eased step
    await p.mouse.wheel(0, px * k);
    await sleep(16);
  }
}
async function tap(locator) { const el = typeof locator === 'string' ? p.locator(locator).first() : locator; await el.scrollIntoViewIfNeeded(); await sleep(250); await el.click(); }

// Same generic intake driver as beta-launch/e2e-intake.mjs: one step per call.
const FWD = /^(begin|continue|next|submit|confirm|reveal|see|finish|done|i'?m ready|start|enter|proceed|lock|save|that'?s me|yes|compute|calculate|initiate|show|open|go|accept|keep|this is|it fits|correct|onward)/i;
const step = () => p.evaluate((fwdSrc) => {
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
  return { id, acted, stuck: true };
}, FWD.source);
const screenId = () => p.evaluate(() => (document.querySelector('.screen.active') || {}).id);

try {
  await p.goto(base + '/app', { waitUntil: 'networkidle' });
  await p.evaluate(() => { const g = document.getElementById('auth-gate'); if (g) g.classList.remove('shown'); });
  await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 92, maxWidth: W, maxHeight: H });
  await sleep(1200);

  // ---- 1. Entry ---------------------------------------------------------
  rec(true); mark('entry');
  await sleep(1600);
  await tap('text=Begin Initiation'); await sleep(900);

  // ---- 2. Birth step, typed like a person ---------------------------------
  mark('birth');
  await p.click('input[name=rawName]'); await p.keyboard.type('Alex', { delay: 110 });
  await sleep(300);
  await p.fill('input[name=rawDate]', '2006-06-15'); await sleep(350);
  await p.fill('input[name=rawTime]', '14:30'); await sleep(350);
  await p.click('#rawPlaceText'); await p.keyboard.type('New York', { delay: 90 });
  await p.waitForSelector('#birthplace-results .geo-item', { timeout: 15000 }); await sleep(500);
  await tap('#birthplace-results .geo-item'); await sleep(500);
  await tap('text=See My Chart'); await sleep(1600);
  mark('chart');
  await glide(900, 2600); await sleep(700); await glide(700, 2000); await sleep(800);

  // ---- 3. One prompt typed, one dilemma tapped (then fast-forward) --------
  rec(false);
  for (let i = 0; i < 40; i++) {                       // advance to the first free-text prompt
    const has = await p.evaluate(() => { const s = document.querySelector('.screen.active'); const t = s && [...s.querySelectorAll('textarea')].find(e => e.offsetParent && !e.value); return !!t; });
    if (has) break; await step(); await sleep(300);
  }
  await sleep(600); rec(true); mark('prompt');
  await sleep(900);
  const ta = p.locator('.screen.active textarea:visible').first();
  await ta.click(); await p.keyboard.type('I keep promises to other people and break the ones I make to myself.', { delay: 38 });
  await sleep(900);
  rec(false);
  for (let i = 0; i < 400; i++) {                      // advance to the first dilemma (choice cards, no textarea)
    const kind = await p.evaluate(() => { const s = document.querySelector('.screen.active'); if (!s) return ''; const txt = s.innerText || ''; return /dilemma|would you|choose/i.test(txt) && !s.querySelector('textarea:not([hidden])') ? 'dilemma' : ''; });
    if (kind) break; const st = await step(); if (st.done) break; await sleep(250);
  }
  await sleep(700); rec(true); mark('dilemma');
  await sleep(1700);
  const card = p.locator('.screen.active .option:visible, .screen.active .choice:visible, .screen.active [data-value]:visible').first();
  if (await card.count()) { await card.hover(); await sleep(400); await card.click(); }
  await sleep(1300);
  rec(false);

  // ---- 4. Fast-forward to the reveal, record the reveal animation ---------
  for (let i = 0; i < 900; i++) { const st = await step(); if (st.done) break; await sleep(200); }
  rec(true); mark('reveal');
  await sleep(9000);                                  // the reveal fades in over ~5s, then the plate settles
  mark('reveal-scroll');
  await glide(700, 2200); await sleep(900); await glide(800, 2400); await sleep(900); await glide(900, 2400); await sleep(700);
  const enter = p.locator('text=/enter your worlds/i').first();
  if (await enter.count()) { await tap(enter); } await sleep(2600);

  // ---- 5. Worlds ----------------------------------------------------------
  mark('worlds');
  await glide(500, 1800); await sleep(700);
  const pick = p.locator('#worlds >> text=/^\\s*enter\\s*→?\\s*$/i').first();
  if (await pick.count()) await tap(pick);
  await sleep(2600);
  const tab = async w => { const t = p.locator(`.mobile-tab[data-world="${w}"]:visible`).first(); if (await t.count()) await tap(t); else await p.evaluate(x => window.switchWorld && window.switchWorld(x), w); await sleep(1800); };
  mark('astra'); await tab('astra');
  const rep = p.locator('text=/^\\s*origin report\\s*$/i').first();
  if (await rep.count()) { await tap(rep); await sleep(1500); }
  await glide(900, 2600); await sleep(700); await glide(900, 2600); await sleep(700);
  mark('higher'); await tab('higher');
  await glide(700, 2200); await sleep(600);
  const hex = p.locator('text=/^\\s*hexagon\\s*$/i').first();
  if (await hex.count()) { await tap(hex); await sleep(1500); await glide(600, 2000); await sleep(600); }
  mark('brotherhood'); await tab('brotherhood');
  await glide(800, 2600); await sleep(1200);
  mark('end');
} finally {
  const total = recTime(); rec(false);
  try { await cdp.send('Page.stopScreencast'); } catch {}
  await b.close();                                    // free the browser's RAM before encoding
  fs.writeFileSync(path.join(HERE, 'markers.json'), JSON.stringify({ fps: FPS, w: W, h: H, seconds: +total.toFixed(3), frames: Math.round(total * FPS), unique: frames.length, markers }, null, 1));
  if (frames.length) {
    // concat list: each unique frame holds until the next one's recorded time
    const lines = ['ffconcat version 1.0'];
    frames.forEach((fr, i) => { const end = i + 1 < frames.length ? frames[i + 1].t : total; lines.push(`file '${fr.f}'`, `duration ${Math.max(0.001, end - fr.t).toFixed(4)}`); });
    lines.push(`file '${frames[frames.length - 1].f}'`);
    fs.writeFileSync(path.join(FR, 'list.ffconcat'), lines.join('\n'));
    console.log('encoding', frames.length, 'unique frames,', total.toFixed(1), 's');
    const r = spawnSync(FF, ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', path.join(FR, 'list.ffconcat'),
      '-vf', `fps=${FPS},scale=${W}:${H}:flags=lanczos,format=yuv420p`, '-c:v', 'libx264', '-preset', 'medium', '-crf', '16',
      '-movflags', '+faststart', path.join(HERE, 'capture.mp4')], { stdio: 'inherit' });
    console.log(r.status === 0 ? 'encoded capture.mp4' : 'ENCODE FAILED ' + r.status + ' (frames/ kept; rerun the ffmpeg line)');
  }
  console.log('seconds', total.toFixed(1), 'unique', frames.length);
}
