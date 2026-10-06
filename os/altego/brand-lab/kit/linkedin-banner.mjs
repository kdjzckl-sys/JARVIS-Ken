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
const html = `<!doctype html><html><head><style>
@font-face{font-family:'Inter Tight';font-weight:400;src:url('${font('InterTight-400.ttf')}')}
@font-face{font-family:'Inter Tight';font-weight:500;src:url('${font('InterTight-500.ttf')}')}
*{margin:0;padding:0;box-sizing:border-box}body{font-family:'Inter Tight',sans-serif;-webkit-font-smoothing:antialiased}
</style></head><body>
<div style="width:1584px;height:396px;background:radial-gradient(40% 95% at 32% 45%,rgba(157,127,255,.30),transparent 70%),radial-gradient(40% 80% at 82% 55%,rgba(111,226,255,.10),transparent 70%),${C.ink};
 display:flex;align-items:center;justify-content:space-between;padding:0 170px 40px 400px">
  <svg viewBox="${vb}" style="color:${C.paper};width:330px;display:block;flex:none">${inner}</svg>
  <div style="text-align:right;color:${C.paper}">
    <div style="font-size:31px;font-weight:500;white-space:nowrap">Know yourself. Build yourself. Prove yourself.</div>
    <div style="margin-top:16px;font-size:18px;letter-spacing:.42em;margin-right:-.42em;color:${C.gold}">CHASING GREATNESS</div>
    <div style="margin-top:22px;font-size:20px;color:rgba(242,239,250,.6)">www.alt-ego.org</div>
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
