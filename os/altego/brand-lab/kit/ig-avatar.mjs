// Instagram profile picture: mark + ALT. EGO wordmark (Michroma, outlined in logo-stacked.svg), circle-safe.
// Run: node os/altego/brand-lab/kit/ig-avatar.mjs  -> out/social/altego-ig-avatar-*.png (+ preview sheet)
import fs from 'node:fs'; import path from 'node:path';
import { createRequire } from 'node:module'; import { fileURLToPath } from 'node:url';
const HERE = path.dirname(fileURLToPath(import.meta.url));
const ALTEGO = process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/Alt.-Ego-';
const OUT = path.join(HERE, 'out/social'); fs.mkdirSync(OUT, { recursive: true });
const { chromium } = createRequire(path.join(ALTEGO, 'server/package.json'))('playwright');
const C = { ink: '#0B0A12', paper: '#F2EFFA' };
const s = fs.readFileSync(path.join(ALTEGO, 'assets/brand/logo-stacked.svg'), 'utf8');
const vb = s.match(/viewBox="([^"]+)"/)[1];
const inner = s.replace(/^[\s\S]*?<svg[^>]*>/, '').replace(/<\/svg>\s*$/, '').replace(/<title>[\s\S]*?<\/title>/, '');
const logo = (color, w) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${vb}" style="color:${color};display:block;width:${w}px;height:auto">${inner}</svg>`;
const glow = `radial-gradient(60% 60% at 50% 42%,rgba(157,127,255,.32),rgba(111,226,255,.10) 55%,transparent 75%),${C.ink}`;
// inscribed square of a 1080 circle = 764; logo is ~square, 700 keeps every corner inside the crop
const V = [
  { name: 'glow', bg: glow, color: C.paper },
  { name: 'ink', bg: C.ink, color: C.paper },
  { name: 'paper', bg: C.paper, color: C.ink },
];
const html = (v) => `<!doctype html><html><body style="margin:0"><div style="width:1080px;height:1080px;background:${v.bg};display:flex;align-items:center;justify-content:center">${logo(v.color, 700)}</div></body></html>`;
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1080 } });
const files = [];
for (const v of V) { await p.setContent(html(v)); const f = path.join(OUT, `altego-ig-avatar-${v.name}-1080.png`); await p.screenshot({ path: f }); files.push([v.name, f]); }
// preview: how IG shows it (circle at 320 / 150 / 110 / 56 px)
const imgs = files.map(([n, f]) => `<div style="display:flex;gap:28px;align-items:center;margin:24px">${[320,150,110,56].map(d=>`<img src="data:image/png;base64,${fs.readFileSync(f).toString('base64')}" style="width:${d}px;height:${d}px;border-radius:50%">`).join('')}<span style="color:#888;font:16px sans-serif">${n}</span></div>`).join('');
await p.setViewportSize({ width: 900, height: 1150 });
await p.setContent(`<body style="margin:0;background:#fff">${imgs}</body>`);
await p.screenshot({ path: path.join(OUT, 'altego-ig-avatar-preview.png'), fullPage: true });
await b.close(); console.log(files.map(f => f[1]).join('\n'));
