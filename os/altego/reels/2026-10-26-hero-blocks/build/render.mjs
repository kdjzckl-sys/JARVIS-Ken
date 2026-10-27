// Render engine for the 2026-10-08b batch. Pipes Playwright PNG screenshots straight into ffmpeg (no frames on disk).
// Run from the reel folder: node build/render.mjs -> out/picture.mp4 (silent) + out/timeline.json (for audio.py)
// Stills for review: ONLY=0,150,420 node build/render.mjs -> out/still_fNNN.png
import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';
import * as S from './scene.mjs';
import { makeTimeline, FPS, ALTEGO, pageHtml } from './common.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.dirname(HERE);
const { chromium } = createRequire(path.join(ALTEGO, 'server/package.json'))('playwright');
const FFMPEG = process.env.FFMPEG || 'ffmpeg';
const ONLY = process.env.ONLY ? process.env.ONLY.split(',').map(Number) : null;
const { N, CUTS, timeline } = makeTimeline(S.SEGS);
fs.mkdirSync(path.join(ROOT, 'out'), { recursive: true });
fs.writeFileSync(path.join(ROOT, 'out', 'timeline.json'), JSON.stringify({ fps: FPS, frames: N, dur: N / FPS, cuts: CUTS, extra: S.SFX || [] }));

const tmp = path.join(HERE, '_page.html');
fs.writeFileSync(tmp, pageHtml(S.css, S.body)); // file:// page so file:// fonts load (setContent can't)
// 10-14: CHROMIUM=<path to headless_shell.exe> overrides the bundled browser (the 1187 build the server's playwright
// pins had been removed from ms-playwright; the 1234 headless shell renders the same page).
const browser = await chromium.launch({ args: ['--disk-cache-size=1'], ...(process.env.CHROMIUM ? { executablePath: process.env.CHROMIUM } : {}) });
try {
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto(pathToFileURL(tmp).href);
  // fonts.ready resolves before an unused face is fetched: load each face explicitly, then check.
  const FACES = ["40px 'Mi'", "500 40px 'IT'", "400 40px 'IT'", "400 40px 'FR'", "italic 400 40px 'FR'"]; // 10-14: + Fraunces
  await page.evaluate((fs_) => Promise.all(fs_.map((f) => document.fonts.load(f))), FACES);
  const ok = await page.evaluate((fs_) => fs_.every((f) => document.fonts.check(f)), FACES);
  if (!ok) { console.error('FONTS NOT LOADED'); process.exit(2); }
  await page.evaluate(([fn, D]) => { window.__apply = (0, eval)(`(${fn})`); window.__D = D; }, [S.apply.toString(), S.DATA]);
  // 10-26: footage layer. Segments listed in S.FOOTAGE ({ seg: 'hook' }) show out/footage/fNNNN.jpg (frame k+1, written by
  // build/footage.sh at 1080x1920/30fps) in <img id="ft">. Each frame waits for decode, so the render is frame-exact.
  const FT = path.join(ROOT, 'out', 'footage');
  const ftSrc = (st) => (S.FOOTAGE && st.id === S.FOOTAGE.seg)
    ? pathToFileURL(path.join(FT, `f${String(Math.min(st.k + 1, S.FOOTAGE.frames)).padStart(4, '0')}.jpg`)).href : null;
  const draw = (f) => { const st = timeline(f); return page.evaluate(async ([st, src]) => {
    window.__apply(st, window.__D);
    if (src) { const im = document.getElementById('ft'); if (im.dataset.src !== src) { im.src = src; im.dataset.src = src; await im.decode(); } }
  }, [st, ftSrc(st)]); };

  if (ONLY) {
    for (const f of ONLY) { await draw(f); await page.screenshot({ path: path.join(ROOT, 'out', `still_f${String(f).padStart(3, '0')}${S.LOOK === 'drama' ? '-drama' : ''}.png`) }); }
    console.log('stills', ONLY.join(','));
  } else {
    const out = path.join(ROOT, 'out', 'picture.mp4');
    const ff = spawn(FFMPEG, ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-',
      '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', String(FPS), out], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = 0; f < N; f++) {
      await draw(f);
      const buf = await page.screenshot({ type: 'png' });
      if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r));
      if (f % 150 === 0) console.log('frame', f, '/', N);
    }
    ff.stdin.end();
    const code = await new Promise((r) => ff.on('close', r));
    if (code !== 0) { console.error('ffmpeg exit', code); process.exit(3); }
    console.log('wrote', out, `${N} frames`);
  }
} finally {
  await browser.close(); try { fs.unlinkSync(tmp); } catch {}
}
