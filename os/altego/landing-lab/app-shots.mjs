import { createRequire } from 'node:module';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const { chromium } = require('playwright'); const sharp = require('sharp');
const base = process.argv[2] || 'http://localhost:3077';
const b = await chromium.launch(); const out = [];
for (const [w, h] of [[390, 844], [1440, 900]]) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
  const p = await ctx.newPage(); await p.route('**/api/events', r => r.abort());
  await p.goto(base + '/', { waitUntil: 'networkidle' }); await p.waitForTimeout(2800);
  await p.screenshot({ path: `land-${w}.png` }); out.push(`land-${w}.png`);
  await p.goto(base + '/app', { waitUntil: 'networkidle' }); await p.waitForTimeout(1500);
  await p.evaluate(() => { const g = document.getElementById('auth-gate'); g.classList.add('shown'); g.classList.remove('checking'); });
  await p.waitForTimeout(400); await p.screenshot({ path: `gate-${w}.png` }); out.push(`gate-${w}.png`);
  await p.evaluate(() => { document.getElementById('auth-gate').classList.remove('shown'); });
  await p.waitForTimeout(600); await p.screenshot({ path: `entry-${w}.png` }); out.push(`entry-${w}.png`);
  await ctx.close();
}
await b.close();
const tiles = await Promise.all(out.map(f => sharp(f).resize({ height: 600, width: 600, fit: 'contain', background: '#333' }).toBuffer()));
await sharp({ create: { width: 3 * 608, height: 2 * 608, channels: 3, background: '#333' } }).composite(tiles.map((t, i) => ({ input: t, left: (i % 3) * 608, top: Math.floor(i / 3) * 608 }))).png().toFile('screens-sheet.png');
console.log('ok');
