// Local QA render of the Slides deck: each project/slides/<id>.html at 1920x1080, real fonts,
// /_blob ids mapped back to the local files they were uploaded from. Screenshots at 0.5x.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const { chromium } = require('playwright');

const ROOT = process.argv[2];               // deck folder (contains project/)
const OUT = process.argv[3];                // output folder for PNGs
const J = 'file:///C:/Users/lionelke/Downloads/JARVIS/';
const BLOBS = {
  'ea049ccd4d84b4ddfc3aadf3d95a9142': J + 'os/altego/brand-system/png/base-1-primary-paper.png',
  'd8fcf5e1aed633f85ee2ba68a4393910': J + 'os/altego/brand-system/png/base-3-simplified-paper.png',
  'a07df5bf4419cdd8fd097c4b83170f41': J + 'os/altego/beta-launch/e2e-prod-chromium-reveal.png',
  'ee9f0a9745654991f5c0eb834834983b': J + 'os/altego/beta-launch/e2e-prod-chromium-hexagon.png',
  '7ae4e4151eeffb661f32b3c95b05f95a': J + 'os/altego/beta-launch/e2e-prod-chromium-world-home.png',
  '1b98aadf72f8f40bc35257f45e02726c': 'file:///C:/Users/lionelke/AppData/Local/Temp/claude/C--Users-lionelke-Downloads-JARVIS/4b43a906-ff01-4aa2-8a3f-8a3bd17cf11f/scratchpad/cards/card-ink.png',
};
const deck = JSON.parse(fs.readFileSync(path.join(ROOT, 'project/deck.json'), 'utf8'));
const css = `*{margin:0;padding:0;box-sizing:border-box}
body{background:#333}
section{width:1920px;height:1080px;position:relative;overflow:hidden}
h1{font-size:96px;font-weight:600;line-height:1.1}h2{font-size:64px;font-weight:600;line-height:1.15}h3{font-size:44px;font-weight:600;line-height:1.2}p{font-size:32px;line-height:1.4}
table{border-collapse:collapse;width:100%}td,th{padding:.35em .6em;text-align:left;border-top:1px solid #2A2638}th{font-weight:600}
x-shape{display:block}x-shape[kind="arrow-right"]{clip-path:polygon(0 30%,60% 30%,60% 0,100% 50%,60% 100%,60% 70%,0 70%)}`;
const fonts = Object.values(deck.faces).map(f => `<link rel="stylesheet" href="${f.href}">`).join('');
fs.mkdirSync(OUT, { recursive: true });
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 0.5 });
for (const id of deck.order) {
  let html = fs.readFileSync(path.join(ROOT, 'project/slides', id + '.html'), 'utf8');
  html = html.replace(/\/_blob\/([0-9a-f]{32})/g, (m, b) => BLOBS[b] || m)
             .replace(/<aside>[\s\S]*?<\/aside>/, '');
  // data-crop "Z X% Y%" -> object-position (zoom ignored in this preview)
  html = html.replace(/data-crop="[\d.]+ ([\d.]+%) ([\d.]+%)" style="/g, (m, x, y) => `style="object-position:${x} ${y};`);
  const tmp = path.join(OUT, '_' + id + '.html');
  fs.writeFileSync(tmp, `<!doctype html><html><head><meta charset="utf-8">${fonts}<style>${css}</style></head><body>${html}</body></html>`);
  await page.goto('file:///' + tmp.split(path.sep).join('/'), { waitUntil: 'load', timeout: 90000 });
  await page.evaluate(async () => { for (const f of ['Michroma', 'Inter Tight']) { await document.fonts.load(`32px "${f}"`); await document.fonts.load(`500 32px "${f}"`); await document.fonts.load(`600 32px "${f}"`); } });
  // overflow audit: any text element whose content box spills past the slide's safe area
  const issues = await page.evaluate(() => {
    const out = [];
    for (const el of document.querySelectorAll('section h1,section h2,section h3,section p,section table,section img')) {
      const r = el.getBoundingClientRect();
      if (r.bottom > 1080 - 40 || r.right > 1920 - 100 || r.left < 100) out.push(`${el.tagName} "${(el.textContent || el.alt || '').slice(0, 40)}" box=${Math.round(r.left)},${Math.round(r.top)}-${Math.round(r.right)},${Math.round(r.bottom)}`);
      if (el.scrollWidth > el.clientWidth + 2 && el.tagName !== 'IMG') out.push(`${el.tagName} hscroll "${(el.textContent || '').slice(0, 40)}"`);
    }
    return out;
  });
  await page.locator('section').first().screenshot({ path: path.join(OUT, id + '.png') });
  console.log(id.padEnd(12), issues.length ? 'ISSUES: ' + issues.join(' | ') : 'ok');
}
await browser.close();
