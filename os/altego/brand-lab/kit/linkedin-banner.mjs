// LinkedIn profile banner 1584x396 (mark + Michroma ALT. EGO), clear of the profile photo + mobile side crop.
// Run: node os/altego/brand-lab/kit/linkedin-banner.mjs -> out/social/altego-linkedin-banner-v2-1584x396.png (+ safe-zone preview)
import fs from 'node:fs'; import path from 'node:path';
import { createRequire } from 'node:module'; import { fileURLToPath, pathToFileURL } from 'node:url';
const HERE = path.dirname(fileURLToPath(import.meta.url));
const ALTEGO = process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/Alt.-Ego-';
const BRAND = path.join(ALTEGO, 'assets/brand');
const OUT = path.join(HERE, 'out/social'); fs.mkdirSync(OUT, { recursive: true });
const { chromium } = createRequire(path.join(ALTEGO, 'server/package.json'))('playwright');
const C = { ink: '#0B0A12', paper: '#F2EFFA', gold: '#E8B84B' };
const s = fs.readFileSync(path.join(BRAND, 'logo.svg'), 'utf8');
const vb = s.match(/viewBox="([^"]+)"/)[1];
const inner = s.replace(/^[\s\S]*?<svg[^>]*>/, '').replace(/<\/svg>\s*$/, '').replace(/<title>[\s\S]*?<\/title>/, '');
const font = (n) => 'data:font/ttf;base64,' + fs.readFileSync(path.join(BRAND, 'source', n)).toString('base64'); // file:// is blocked from setContent

// ---- NYC skyline (vector, hand-built): back = generic towers, front = icons + mid-rise. Baseline y=396.
const Y = 396;
let seed = 20261006; const rnd = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648);
const rect = (x, w, h) => `M${x} ${Y}V${Y - h}H${x + w}V${Y}Z`;
const poly = (pts) => 'M' + pts.map(([x, y]) => `${x} ${y}`).join('L') + 'Z';
function band(x0, x1, hMin, hMax, avoid = []) {
  let d = '', x = x0;
  while (x < x1) {
    const w = 18 + rnd() * 34; let h = hMin + rnd() * (hMax - hMin);
    for (const [a, b, cap] of avoid) if (x + w > a && x < b) h = Math.min(h, cap);
    d += rect(x, w, h);
    if (rnd() < 0.25) d += rect(x + w * 0.3, w * 0.4, h + 8 + rnd() * 14); // setback crown
    if (rnd() < 0.08) d += rect(x + w / 2 - 1, 2, h + 30); // antenna
    x += w + (rnd() < 0.3 ? 4 : 0);
  }
  return d;
}
const esb = (c) => rect(c - 24, 48, 118) + rect(c - 17, 34, 150) + rect(c - 11, 22, 172) + rect(c - 7, 14, 186)
  + rect(c - 3, 6, 208) + rect(c - 1, 2, 250);
const chrysler = (c) => rect(c - 18, 36, 140) + rect(c - 14, 28, 154)
  + poly([[c - 12, Y - 154], [c - 12, Y - 166], [c - 8, Y - 178], [c - 4, Y - 188], [c, Y - 194], [c + 4, Y - 188], [c + 8, Y - 178], [c + 12, Y - 166], [c + 12, Y - 154]])
  + poly([[c - 1.6, Y - 192], [c, Y - 232], [c + 1.6, Y - 192]]);
const wtc = (c) => rect(c - 26, 52, 70) + poly([[c - 26, Y - 70], [c - 12, Y - 250], [c + 12, Y - 250], [c + 26, Y - 70]])
  + rect(c - 10, 20, 256) + rect(c - 1.2, 2.4, 312);
const park432 = (c) => rect(c - 9, 18, 150);
// keep everything under the text block (x 800-1420 must stay below y ~ 236)
const TEXT = [[790, 1425, 150]], LOGO = [[395, 740, 150]];
const back = band(0, 1584, 40, 120, [...TEXT, ...LOGO]);
const front = band(0, 1584, 20, 78, [...TEXT, ...LOGO]) + chrysler(300) + esb(768) + wtc(1500) + park432(1180) + rect(1080, 30, 128) + rect(560, 26, 132);
const skyline = `<svg width="1584" height="396" viewBox="0 0 1584 396" style="position:absolute;inset:0">
<defs>
 <linearGradient id="fb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9D7FFF" stop-opacity=".07"/><stop offset="1" stop-color="#9D7FFF" stop-opacity=".02"/></linearGradient>
 <linearGradient id="ff" x1="0" y1="0" x2="0" y2="1"><stop offset=".35" stop-color="#B9A6FF" stop-opacity=".20"/><stop offset="1" stop-color="#9D7FFF" stop-opacity=".05"/></linearGradient>
 <linearGradient id="hz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6FE2FF" stop-opacity="0"/><stop offset="1" stop-color="#6FE2FF" stop-opacity=".06"/></linearGradient>
</defs>
<rect x="0" y="250" width="1584" height="146" fill="url(#hz)"/>
<path d="${back}" fill="url(#fb)"/><path d="${front}" fill="url(#ff)"/></svg>`;
const html = `<!doctype html><html><head><style>
@font-face{font-family:'Inter Tight';font-weight:400;src:url('${font('InterTight-400.ttf')}')}
@font-face{font-family:'Inter Tight';font-weight:500;src:url('${font('InterTight-500.ttf')}')}
*{margin:0;padding:0;box-sizing:border-box}body{font-family:'Inter Tight',sans-serif;-webkit-font-smoothing:antialiased}
</style></head><body>
<div style="width:1584px;height:396px;background:radial-gradient(40% 95% at 32% 45%,rgba(157,127,255,.30),transparent 70%),radial-gradient(40% 80% at 82% 55%,rgba(111,226,255,.10),transparent 70%),${C.ink};
 display:flex;align-items:center;justify-content:space-between;padding:0 170px 30px 400px;position:relative">
  ${skyline}
  <svg viewBox="${vb}" style="color:${C.paper};width:330px;display:block;flex:none;position:relative">${inner}</svg>
  <div style="text-align:right;color:${C.paper};position:relative">
    <div style="font-size:31px;font-weight:500;white-space:nowrap">Know yourself. Build yourself. Prove yourself.</div>
    <div style="margin-top:16px;font-size:18px;letter-spacing:.42em;margin-right:-.42em;color:${C.gold}">CHASING GREATNESS</div>
  </div>
</div></body></html>`;
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1584, height: 396 } });
await p.setContent(html); await p.evaluate(() => document.fonts.ready); const fams = await p.evaluate(() => [...document.fonts].filter(f => f.status === 'loaded').length); if (fams < 2) throw new Error('Inter Tight did not load');
const f = path.join(OUT, 'altego-linkedin-banner-v2-1584x396.png'); await p.screenshot({ path: f });
// safe-zone preview: desktop profile photo (~300px circle, bottom-left, overlapping the bottom edge) + mobile side crop (~10% each side)
const b64 = fs.readFileSync(f).toString('base64');
await p.setViewportSize({ width: 1584, height: 560 });
await p.setContent(`<body style="margin:0;background:#f3f2ef;position:relative">
<img src="data:image/png;base64,${b64}" style="display:block">
<div style="position:absolute;left:60px;top:230px;width:300px;height:300px;border-radius:50%;background:#9a9a9a;border:8px solid #fff"></div>
<div style="position:absolute;left:0;top:0;width:158px;height:396px;background:rgba(255,0,0,.18)"></div>
<div style="position:absolute;right:0;top:0;width:158px;height:396px;background:rgba(255,0,0,.18)"></div>
</body>`);
await p.screenshot({ path: path.join(OUT, 'altego-linkedin-banner-v2-preview.png') });
await b.close(); console.log(f);
