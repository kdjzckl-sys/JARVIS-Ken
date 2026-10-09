// Reel 3: "each archetype as a gym split" (hook #8, STRATEGY.md v2, lane L1). 2026-10-07.
// 15.0s, 1080x1920@30 = 450 frames. Frames are piped straight into ffmpeg (C: is near full: no PNGs on disk).
// Run: node build/render.mjs   -> out/picture.mp4 (silent). Then: bash build/audio.sh && bash build/mux.sh
import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.dirname(HERE);
const ALTEGO = process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/Alt.-Ego-';
const BRAND = path.join(ALTEGO, 'assets/brand');
const { chromium } = createRequire(path.join(ALTEGO, 'server/package.json'))('playwright');
const FFMPEG = process.env.FFMPEG || 'ffmpeg';
const ONLY = process.env.ONLY ? process.env.ONLY.split(',').map(Number) : null; // stills for review

// Timeline (frames). Hook 0-35, 12 cards x 32 = 36-419, end 420-449.
const FPS = 30, HOOK = 36, CARD = 32, N = 450;
// Order = most relatable first to hold retention. Lines <= 6 words (one beat to read).
const CARDS = [
  ['Sage', 'Read 40 studies. Hasn’t lifted yet.'],
  ['Rebel', 'Curls in the squat rack.'],
  ['Creator', 'New program every Monday.'],
  ['Caregiver', 'Spots everyone. Skips own sets.'],
  ['Sovereign', 'Same program since 2019. Logs everything.'],
  ['Explorer', 'Different gym every week. Day passes.'],
  ['Warrior', 'No rest days. Deloads are quitting.'],
  ['Jester', 'Two-hour arm day. Mostly talking.'],
  ['Hero', 'Tests a new max every session.'],
  ['Lover', 'Only trains with a partner.'],
  ['Magician', 'Cold plunge, breathwork, somehow still strong.'],
  ['Innocent', 'Still thinks crunches burn belly fat.'],
];
const ACCENTS = ['#8B7CF6', '#5CC8E0', '#E3B65C']; // ratified violet / cyan / gold

const mark = (() => {
  const s = fs.readFileSync(path.join(BRAND, 'logo-mark.svg'), 'utf8');
  return { vb: s.match(/viewBox="([^"]+)"/)[1],
           inner: s.replace(/^[\s\S]*?<svg[^>]*>/, '').replace(/<\/svg>\s*$/, '').replace(/<title>[\s\S]*?<\/title>/, '') };
})();
const F = pathToFileURL(path.join(BRAND, 'source')).href;

const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:'Mi';src:url('${F}/Michroma-Regular.ttf')}
@font-face{font-family:'IT';font-weight:500;src:url('${F}/InterTight-500.ttf')}
@font-face{font-family:'IT';font-weight:400;src:url('${F}/InterTight-400.ttf')}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#06070b}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 900px 1100px at 50% 44%,rgba(108,84,214,.30),rgba(6,7,11,0) 70%),#06070b}
#grain{position:absolute;inset:0;opacity:.05;background-image:repeating-linear-gradient(0deg,#fff 0 1px,transparent 1px 3px)}
.layer{position:absolute;left:0;right:0;top:0;bottom:0;display:none}
/* IG safe area: text kept inside y 330-1450 and x 90-990 (buttons on the right, caption at the bottom) */
#hook .k{position:absolute;top:640px;width:100%;text-align:center;font:400 54px/1 'Mi';letter-spacing:.08em;color:#fff}
#hook .t{position:absolute;top:740px;width:100%;text-align:center;font:500 112px/1.05 'IT';color:#fff;letter-spacing:-.01em}
#hook .s{position:absolute;top:1010px;width:100%;text-align:center;font:400 40px/1 'IT';color:rgba(255,255,255,.55)}
#card .n{position:absolute;top:470px;width:100%;text-align:center;font:400 34px/1 'Mi';letter-spacing:.18em;color:rgba(255,255,255,.45)}
#card .a{position:absolute;top:690px;width:100%;text-align:center;font:400 104px/1 'Mi';letter-spacing:.04em;color:#fff;white-space:nowrap}
#card .r{position:absolute;top:850px;left:50%;width:120px;height:4px;margin-left:-60px;border-radius:2px}
#card .l{position:absolute;top:920px;left:110px;right:110px;text-align:center;font:500 66px/1.18 'IT';color:#fff}
#end .q{position:absolute;top:600px;width:100%;text-align:center;font:400 62px/1.3 'Mi';letter-spacing:.06em;color:#fff}
#end svg{position:absolute;top:880px;left:50%;width:200px;margin-left:-100px;fill:#fff;color:#fff}
#end svg *{fill:#fff !important}
#end .w{position:absolute;top:1180px;width:100%;text-align:center;font:400 48px/1 'Mi';letter-spacing:.12em;color:#fff}
#end .u{position:absolute;top:1260px;width:100%;text-align:center;font:400 38px/1 'IT';color:rgba(255,255,255,.6)}
</style></head><body><div id="bg"></div>
<div id="hook" class="layer"><div class="k">EACH ARCHETYPE</div><div class="t">as a gym split</div><div class="s">which one are you?</div></div>
<div id="card" class="layer"><div class="n"></div><div class="a"></div><div class="r"></div><div class="l"></div></div>
<div id="end" class="layer"><div class="q">WHICH ONE<br>ARE YOU?</div>
<svg viewBox="${mark.vb}">${mark.inner}</svg><div class="w">ALT. EGO</div><div class="u">find yours, link in bio</div></div>
<div id="grain"></div></body></html>`;

function frameState(f) {
  if (f < HOOK) return { L: 'hook', p: f / 8 };
  if (f >= HOOK + CARD * CARDS.length) return { L: 'end', p: (f - (HOOK + CARD * CARDS.length)) / 8 };
  const i = Math.floor((f - HOOK) / CARD), k = (f - HOOK) % CARD;
  return { L: 'card', i, p: k / 5 };
}

function apply(st, CARDS, ACCENTS) {
  const ease = (x) => 1 - Math.pow(1 - Math.min(Math.max(x, 0), 1), 3);
  for (const id of ['hook', 'card', 'end']) document.getElementById(id).style.display = id === st.L ? 'block' : 'none';
  const e = ease(st.p);
  if (st.L === 'hook') {
    // The hook must read in frame 0: words start fully visible, only a 1.0->1.0 subtle settle.
    document.querySelector('#hook .t').style.transform = `scale(${1.04 - 0.04 * e})`;
  } else if (st.L === 'card') {
    const [name, line] = CARDS[st.i];
    const c = document.getElementById('card');
    c.querySelector('.n').textContent = String(st.i + 1).padStart(2, '0') + ' / 12';
    const a = c.querySelector('.a'); a.textContent = name.toUpperCase();
    a.style.fontSize = name.length > 8 ? '92px' : '104px';
    a.style.transform = `translateY(${(1 - e) * 26}px)`; a.style.opacity = String(0.25 + 0.75 * e);
    const r = c.querySelector('.r'); r.style.background = ACCENTS[st.i % 3]; r.style.width = `${40 + 80 * e}px`; r.style.marginLeft = `${-(40 + 80 * e) / 2}px`;
    const l = c.querySelector('.l'); l.textContent = line; l.style.opacity = '1';
  } else {
    document.querySelector('#end svg').style.transform = `scale(${0.92 + 0.08 * e})`;
  }
}

const tmp = path.join(ROOT, 'build', '_page.html');
fs.writeFileSync(tmp, html);   // file:// page so file:// fonts load (setContent can't)
const browser = await chromium.launch({ args: ['--disk-cache-size=1'] });
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
await page.goto(pathToFileURL(tmp).href);
await page.evaluate(() => Promise.all(["40px 'Mi'", "500 40px 'IT'", "400 40px 'IT'"].map((f) => document.fonts.load(f))));
const ok = await page.evaluate(() => ['Mi', 'IT'].every((f) => document.fonts.check(`40px '${f}'`)));
if (!ok) { console.error('FONTS NOT LOADED'); process.exit(2); }

if (ONLY) {
  for (const f of ONLY) {
    await page.evaluate(([st, C, A]) => (0, eval)(`(${A.fn})`)(st, C, A.acc), [frameState(f), CARDS, { fn: apply.toString(), acc: ACCENTS }]);
    await page.screenshot({ path: path.join(ROOT, 'out', `still_f${String(f).padStart(3, '0')}.png`) });
  }
  await browser.close(); fs.unlinkSync(tmp); console.log('stills', ONLY.join(',')); process.exit(0);
}

const out = path.join(ROOT, 'out', 'picture.mp4');
const ff = spawn(FFMPEG, ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-',
  '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', String(FPS), out], { stdio: ['pipe', 'inherit', 'inherit'] });
for (let f = 0; f < N; f++) {
  await page.evaluate(([st, C, A]) => (0, eval)(`(${A.fn})`)(st, C, A.acc), [frameState(f), CARDS, { fn: apply.toString(), acc: ACCENTS }]);
  const buf = await page.screenshot({ type: 'png' });
  if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r));
  if (f % 90 === 0) console.log('frame', f);
}
ff.stdin.end();
await new Promise((r) => ff.on('close', r));
await browser.close(); fs.unlinkSync(tmp);
console.log('wrote', out);
