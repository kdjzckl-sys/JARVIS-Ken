// Optical spacing for the ALT. EGO wordmark in Michroma. Measures the whitespace between each letter pair
// (per-row gap, clamped to a depth so open shapes like L and T don't count as infinite) and returns the
// per-pair adjustment, in em, that brings every pair to the median. build.js applies these when outlining.
// Run: node os/altego/brand-lab/font-lab/kern.mjs
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
const HERE = path.dirname(fileURLToPath(import.meta.url));
const { chromium } = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json')('playwright');
const TRACK = Number(process.argv[2] || 0.16), STRENGTH = 0.7;
const b = await chromium.launch(); const p = await b.newPage();
const b64 = fs.readFileSync(path.join(HERE, 'Michroma-Regular.ttf')).toString('base64'); // about:blank can't fetch file://, so load from bytes
await p.evaluate(async (b64) => { const f = new FontFace('M', `url(data:font/ttf;base64,${b64})`); await f.load(); document.fonts.add(f); }, b64);
const r = await p.evaluate(({ TRACK, STRENGTH }) => {
  const cv = document.createElement('canvas'), c = cv.getContext('2d', { willReadFrequently: true }); const S = 300;
  c.font = `${S}px M`; const cap = c.measureText('H').actualBoundingBoxAscent;
  function mask(ch) { c.font = `${S}px M`; const w = Math.ceil(c.measureText(ch).width) + 40; cv.width = w; cv.height = Math.ceil(cap) + 20; c.font = `${S}px M`;
    c.fillText(ch, 20, Math.ceil(cap) + 10); const d = c.getImageData(0, 0, cv.width, cv.height).data, H = cv.height;
    const L = [], R = []; for (let y = 10; y < H - 10; y++) { let l = -1, rr = -1; for (let x = 0; x < w; x++) if (d[(y * w + x) * 4 + 3] > 127) { if (l < 0) l = x; rr = x; } L.push(l < 0 ? null : l - 20); R.push(rr < 0 ? null : rr - 20); }
    return { L, R, adv: c.measureText(ch).width }; }
  const pairs = [['A', 'L'], ['L', 'T'], ['T', '.'], ['E', 'G'], ['G', 'O']], depth = 0.30 * cap, out = {};
  for (const [a, z] of pairs) { const A = mask(a), Z = mask(z); let tot = 0, n = 0;
    for (let y = 0; y < A.R.length; y++) { const rA = A.R[y] == null ? null : A.adv - A.R[y], lZ = Z.L[y]; // whitespace right of a + left of z
      const g = Math.min(depth, (rA == null ? depth : rA) + (lZ == null ? depth : lZ)) + TRACK * S; tot += g; n++; }
    out[a + z] = tot / n / S; }
  const vals = Object.values(out).sort((x, y) => x - y), med = vals[Math.floor(vals.length / 2)];
  const adj = {}; for (const k in out) adj[k] = +((med - out[k]) * STRENGTH).toFixed(3);
  const cv0 = arr => { const m = arr.reduce((s, v) => s + v, 0) / arr.length; return Math.sqrt(arr.reduce((s, v) => s + (v - m) ** 2, 0) / arr.length) / m; };
  const after = Object.keys(out).map(k => out[k] + adj[k]);
  return { gaps: out, adj, cvBefore: cv0(Object.values(out)), cvAfter: cv0(after) };
}, { TRACK, STRENGTH });
await b.close();
console.log(JSON.stringify(r, null, 1));
