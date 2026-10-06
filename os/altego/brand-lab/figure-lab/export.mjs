// Production export of a figure-lab variant: union every limb/torso polygon into one outline,
// simplify (Ramer-Douglas-Peucker), write the mark source the brand build reads.
// Run: FIG_FINE=1 node lab.mjs && node export.mjs h13
// polygon-clipping@0.15.7 (MIT, pure JS) lives OUTSIDE the repo; point GEO_LIB at its folder.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
const HERE = path.dirname(fileURLToPath(import.meta.url));
const id = process.argv[2] || 'h13', TOL = 0.035;
const GEO = process.env.GEO_LIB; if (!GEO) throw new Error('set GEO_LIB to a folder with polygon-clipping@0.15.7 installed');
const pc = createRequire(path.join(GEO, 'package.json'))('polygon-clipping');
const svg = fs.readFileSync(path.join(HERE, 'out/svg', id + '.svg'), 'utf8');
const d = svg.match(/ d="([^"]+)"/)[1];
const rings = d.split('Z').filter(Boolean).map(s => s.replace(/^M/, '').split('L').map(p => p.trim().split(/\s+/).map(Number)));
const polys = rings.map(r => [[...r, r[0]]]);
const U = pc.union(...polys);
function rdp(pts, eps) {
  if (pts.length < 3) return pts;
  const [a, b] = [pts[0], pts[pts.length - 1]]; let idx = 0, max = 0;
  for (let i = 1; i < pts.length - 1; i++) {
    const p = pts[i], dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1e-9;
    const dist = Math.abs(dy * p[0] - dx * p[1] + b[0] * a[1] - b[1] * a[0]) / L; if (dist > max) { max = dist; idx = i; }
  }
  return max > eps ? [...rdp(pts.slice(0, idx + 1), eps).slice(0, -1), ...rdp(pts.slice(idx), eps)] : [a, b];
}
const f = n => (Math.round(n * 100) / 100).toString();
let out = '', npts = 0;
for (const poly of U) for (const ring of poly) {
  const open = ring.slice(0, -1); let s = 0; // split the closed ring at its farthest-apart point pair for a stable RDP
  const far = open.reduce((bi, p, i) => (Math.hypot(p[0] - open[0][0], p[1] - open[0][1]) > Math.hypot(open[bi][0] - open[0][0], open[bi][1] - open[0][1]) ? i : bi), 0);
  const simp = [...rdp(open.slice(0, far + 1), TOL).slice(0, -1), ...rdp([...open.slice(far), open[0]], TOL).slice(0, -1)];
  npts += simp.length; out += 'M' + simp.map(p => f(p[0]) + ' ' + f(p[1])).join('L') + 'Z';
}
fs.writeFileSync(path.join(HERE, 'out', id + '-prod.txt'), out);
fs.writeFileSync(path.join(HERE, 'out', id + '-prod.svg'), `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><path fill="currentColor" d="${out}"/></svg>\n`);
console.log(`${id}: ${rings.length} parts -> ${U.length} shapes, ${npts} points, ${out.length} bytes`);
