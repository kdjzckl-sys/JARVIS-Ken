import { createRequire } from 'node:module';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const { chromium } = require('playwright'); const sharp = require('sharp');
const base = process.argv[2] || 'https://altego-backend.onrender.com', tag = process.argv[3] || 'tail';
const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 1 });
const p = await ctx.newPage(); await p.route('**/api/events', r => r.abort());
await p.goto(base + '/', { waitUntil: 'networkidle' });
const H = await p.evaluate(() => document.documentElement.scrollHeight); const files = [];
for (let y = 0, i = 0; y < H; y += 844, i++) { await p.evaluate(y => { document.documentElement.style.scrollBehavior = 'auto'; scrollTo(0, y); }, y); await p.waitForTimeout(700); const f = `${tag}-${i}.png`; await p.screenshot({ path: f }); files.push(f); }
await b.close();
const cols = files.length, W = 260, h = Math.round(844 * W / 390);
const tiles = await Promise.all(files.map(f => sharp(f).resize({ width: W }).toBuffer()));
const per = Math.ceil(cols / 2);
await sharp({ create: { width: per * (W + 8), height: 2 * (h + 8), channels: 3, background: '#333' } })
  .composite(tiles.map((t, i) => ({ input: t, left: (i % per) * (W + 8), top: Math.floor(i / per) * (h + 8) }))).png().toFile(`${tag}-sheet.png`);
console.log(H, files.length);
