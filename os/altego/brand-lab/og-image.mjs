// Link-preview card (og:image) for alt-ego.org: 1200x630, stacked lockup on #06070b, gold tagline.
// Run: node os/altego/brand-lab/og-image.mjs   (after the brand build; writes Alt.-Ego-/assets/brand/og-image.png)
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
const ROOT = process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/Alt.-Ego-';
const { chromium } = createRequire(path.join(ROOT, 'server/package.json'))('playwright');
const svg = fs.readFileSync(path.join(ROOT, 'assets/brand/logo-tagline.svg'), 'utf8')
  .replace(/<title>[\s\S]*?<\/title>/, '').replace('<svg ', '<svg class="lk" ');
const html = `<!doctype html><html><head><style>*{margin:0}html,body{width:1200px;height:630px;background:#06070b}
.c{width:1200px;height:630px;display:grid;place-items:center;background:radial-gradient(42% 58% at 50% 40%,rgba(157,127,255,.20),rgba(111,226,255,.05) 55%,transparent 75%),#06070b}
.lk{height:500px;width:auto;color:#F2EFFA}.lk path:nth-of-type(3){fill:#E8B84B;fill-opacity:1}</style></head><body><div class="c">${svg}</div></body></html>`;
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
await p.setContent(html); await p.screenshot({ path: path.join(ROOT, 'assets/brand/og-image.png') }); await b.close();
console.log('wrote', path.join(ROOT, 'assets/brand/og-image.png'));
