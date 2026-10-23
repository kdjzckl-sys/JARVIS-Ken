// B-roll for the founder reels (ep24 shot 3, ep41): a human-paced phone-sized screen recording of
// the LIVE site, landing -> "Start free" -> first question -> a typed answer -> two quick picks.
// /api/events is answered locally, so the recording never enters the funnel.
//   node os/altego/reels/2026-10-22-founder-broll/record.mjs [hook=quit]
// Output: raw/*.webm (Playwright) -> broll-start-test_1080x1920.mp4 (ffmpeg, 30fps, H.264).
import { createRequire } from 'node:module';
import { mkdirSync, rmSync, writeFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const { chromium } = require('playwright');

const DIR = 'C:/Users/lionelke/Downloads/JARVIS/os/altego/reels/2026-10-22-founder-broll/';
const hook = process.argv[2] || 'quit';
rmSync(DIR + 'raw', { recursive: true, force: true }); mkdirSync(DIR + 'raw', { recursive: true });
const IG_UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148';
const b = await chromium.launch();
// Playwright's recordVideo draws at CSS size (432x768 in a corner), so frames come from CDP
// screencast instead: device pixels (432x768 @2.5 = 1080x1920), timestamped, re-timed by ffmpeg.
const ctx = await b.newContext({ userAgent: IG_UA, viewport: { width: 432, height: 768 }, deviceScaleFactor: 2.5, isMobile: true, hasTouch: true });
await ctx.route('**/api/events', r => r.fulfill({ status: 204, body: '' }));
const p = await ctx.newPage();
const wait = ms => p.waitForTimeout(ms);
const frames = [];
let cdp;
try {
  await p.goto(`https://www.alt-ego.org/?h=${hook}`, { waitUntil: 'networkidle' });
  await wait(800);   // fonts + first paint settle before recording starts
  cdp = await ctx.newCDPSession(p);
  cdp.on('Page.screencastFrame', async f => {
    frames.push({ t: f.metadata.timestamp, data: f.data });
    try { await cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }); } catch {}
  });
  await cdp.send('Page.startScreencast', { format: 'png', maxWidth: 1080, maxHeight: 1920, everyNthFrame: 1 });
  await wait(2800);
  await p.mouse.wheel(0, 260); await wait(1400); await p.mouse.wheel(0, -260); await wait(900);
  await p.tap('[data-ae-cta="hero"]');
  await p.waitForSelector('#q-textarea', { state: 'visible', timeout: 25000 });
  await wait(1500);
  await p.tap('#q-textarea');
  await p.keyboard.type('training before sunrise, when nobody is watching', { delay: 70 });
  await wait(1200);
  const fwd = p.locator('.screen.active button:visible', { hasText: /^(next|continue|submit)/i }).last();
  if (await fwd.count()) { await fwd.tap(); await wait(1800); }
  for (let i = 0; i < 2; i++) {
    const opt = p.locator('.screen.active .q-option:visible').first();
    if (!(await opt.count())) break;
    await wait(1400); await opt.tap(); await wait(1600);
  }
  await wait(1200);
  if (cdp) await cdp.send('Page.stopScreencast').catch(() => {});
} finally { await ctx.close(); await b.close(); }
// Screencast only emits on change, so each frame holds until the next one (concat demuxer durations).
const lines = [];
frames.forEach((f, i) => {
  const name = `raw/f${String(i).padStart(5, '0')}.png`;
  writeFileSync(DIR + name, Buffer.from(f.data, 'base64'));
  const dur = i + 1 < frames.length ? frames[i + 1].t - f.t : 1.0;
  lines.push(`file '${name}'`, `duration ${Math.max(dur, 0.001).toFixed(4)}`);
});
lines.push(`file 'raw/f${String(frames.length - 1).padStart(5, '0')}.png'`);
writeFileSync(DIR + 'raw/list.txt', lines.join('\n').replace(/raw\//g, ''));
const out = DIR + 'broll-start-test_1080x1920.mp4';
execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', DIR + 'raw/list.txt', '-vf', 'scale=1080:1920:flags=lanczos,fps=30,format=yuv420p', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-movflags', '+faststart', '-an', out]);
console.log('wrote', out, frames.length, 'frames', frames.length ? (frames.at(-1).t - frames[0].t).toFixed(1) + 's' : '');
