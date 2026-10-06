// Alt. Ego mark figure lab: build the leap figure from a skeleton with real proportions, add human
// definition one feature at a time, measure every variant at the sizes the mark actually ships at, rank, render.
// Run: node os/altego/brand-lab/figure-lab/lab.mjs
// Deterministic geometry + pixel measurement in headless Chromium. No model calls. Taste is Kenneth's; this narrows the field.
// These are stand-ins. BRAND.md's final mark is still a trace from a photo of Kenneth.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ALTEGO = process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/Alt.-Ego-';
const { chromium } = createRequire(path.join(ALTEGO, 'server/package.json'))('playwright');
const OUT = path.join(HERE, 'out');
fs.mkdirSync(path.join(OUT, 'svg'), { recursive: true });

// ---------- geometry ----------
const D2R = Math.PI / 180;
const area = pts => pts.reduce((s, p, i) => { const q = pts[(i + 1) % pts.length]; return s + p.x * q.y - q.x * p.y; }, 0) / 2;
const orient = pts => (area(pts) < 0 ? pts.reverse() : pts); // one winding for every subpath => nonzero fill = union

// Tapered capsule: circle a (ra) to circle b (rb) joined by outer tangents.
const FINE = process.env.FIG_FINE ? 4 : 1; // FIG_FINE=1 samples curves 4x finer for the production export
function capsule(a, ra, b, rb, n = 18 * FINE) {
  const dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy), ang = Math.atan2(dy, dx);
  const phi = Math.asin(Math.max(-0.99, Math.min(0.99, (ra - rb) / d)));
  const t1 = ang - (Math.PI / 2 + phi), t2 = ang + (Math.PI / 2 + phi), pts = [];
  for (let i = 0; i <= n; i++) { const t = t1 + (t2 - t1) * i / n; pts.push({ x: b.x + rb * Math.cos(t), y: b.y + rb * Math.sin(t) }); }
  for (let i = 0; i <= n; i++) { const t = t2 + (t1 + 2 * Math.PI - t2) * i / n; pts.push({ x: a.x + ra * Math.cos(t), y: a.y + ra * Math.sin(t) }); }
  return orient(pts);
}
const chain = (nodes) => nodes.slice(0, -1).map((n, i) => capsule(n.p, n.r, nodes[i + 1].p, nodes[i + 1].r));
const circle = (c, r, n = 40 * FINE) => orient(Array.from({ length: n }, (_, i) => ({ x: c.x + r * Math.cos(2 * Math.PI * i / n), y: c.y + r * Math.sin(2 * Math.PI * i / n) })));
function catmull(pts, seg = 6) {
  const out = [];
  for (let i = 0; i < pts.length - 1; i++) {
    const p0 = pts[Math.max(0, i - 1)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(pts.length - 1, i + 2)];
    for (let s = 0; s < seg; s++) {
      const t = s / seg, t2 = t * t, t3 = t2 * t;
      const f = k => 0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2 + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3);
      out.push({ x: f('x'), y: f('y') });
    }
  }
  out.push(pts[pts.length - 1]); return out;
}
const P = (x, y) => ({ x, y });
const along = (a, deg, len) => P(a.x + len * Math.cos(deg * D2R), a.y - len * Math.sin(deg * D2R)); // deg above +x axis
const mirror = p => P(100 - p.x, p.y);

// Proportions in head units (Loomis heroic male, ~7.75 heads). Head r = 5.6 before fit.
const BASE = {
  head: 'float', armDeg: 20, elbow: 0, hands: true, torso: 'v', legs: 'together', bow: 2, shoulderHW: 10.4, waistHW: 7.2,
};
function figure(o) {
  const v = { ...BASE, ...o }, H = 5.6, top = 6.5, cy = top + H, sy = 22.2;
  const bowX = y => (y > 40 ? v.bow * Math.pow((y - 40) / 54, 1.5) : 0);
  const B = p => P(p.x + bowX(p.y), p.y);
  const parts = [], meta = {};
  // head + neck
  parts.push(circle(P(50, cy), H));
  if (v.head === 'neck') parts.push(capsule(P(50, cy + H - 1.2), 2.3, P(50, sy + 1.5), 2.6));
  // torso (right half, then mirrored)
  const sw = v.shoulderHW, chestY = sy + 7, waistY = 41, hipY = 48.5, crotchY = 51.5;
  const half = v.torso === 'v'
    // armpit eases into the chest (no shelf); hips meet the thigh's outer line (4.3 + 4.6 = 8.9) so there's no bump
    ? [P(50, sy - 1.6), P(53, sy - 1.5), P(50 + sw * 0.62, sy - 0.7), P(50 + sw, sy + 0.9), P(50 + sw - 1.3, sy + 5.6), P(50 + sw * 0.8, chestY + 1.5),
       P(50 + v.waistHW, waistY), P(50 + 8.5, hipY - 0.5), P(50 + 8.8, hipY + 1.2), P(50 + 7, hipY + 3.2), P(50 + 3.5, crotchY + 0.2), P(50, crotchY + 0.3)]
    : [P(50, sy - 1.6), P(53, sy - 1.5), P(50 + sw * 0.62, sy - 0.7), P(50 + sw, sy + 0.9), P(50 + sw - 1.5, sy + 6), P(50 + 6.6, chestY + 4),
       P(50 + 6.6, waistY), P(50 + 6.4, hipY), P(50 + 5, hipY + 3.5), P(50.8, crotchY + 2), P(50, crotchY + 2.3)];
  const r = catmull(half);
  parts.push(orient([...r, ...r.slice(1, -1).reverse().map(mirror)].map(B)));
  // arms (built on the right, mirrored)
  const J = P(50 + sw - 1.2, sy + 1.2), Lu = 16.8, Lf = 14, Lh = 8.2;
  const fa = v.armDeg + v.elbow, el = along(J, v.armDeg, Lu), wr = along(el, fa, Lf);
  const arm = [];
  arm.push(...chain([{ p: J, r: 3.3 }, { p: along(J, v.armDeg, Lu * 0.35), r: 2.75 }, { p: el, r: 2.0 }]));
  if (v.hands) {
    const hd = fa + 3, tip = along(wr, hd, Lh);
    arm.push(...chain([{ p: el, r: 2.0 }, { p: along(el, fa, Lf * 0.3), r: 2.25 }, { p: wr, r: 1.2 }, { p: along(wr, hd, Lh * 0.45), r: 1.9 }, { p: tip, r: 0.8 }]));
    arm.push(capsule(along(wr, hd, Lh * 0.2), 0.9, along(along(wr, hd, Lh * 0.2), hd + 42, Lh * 0.42), 0.55)); // thumb, palm open
    Object.assign(meta, { el, wr, tip });
  } else {
    const tip = along(wr, fa, Lh);
    arm.push(...chain([{ p: el, r: 2.0 }, { p: wr, r: 1.5 }, { p: tip, r: 0.7 }]));
    Object.assign(meta, { el, wr, tip });
  }
  arm.forEach(a => parts.push(a, orient(a.map(mirror))));
  // legs
  const leg = (h, k, c, a, t) => chain([{ p: B(h), r: 4.6 }, { p: B(k), r: 2.7 }, { p: B(c), r: 2.8 }, { p: B(a), r: 1.25 }, { p: B(t), r: 0.45 }]);
  const L = {
    fused: () => chain([{ p: B(P(50, hipY)), r: 7 }, { p: B(P(50, 71)), r: 4 }, { p: B(P(50, 77)), r: 3.9 }, { p: B(P(50, 89)), r: 1.8 }, { p: B(P(50, 94.5)), r: 0.5 }]),
    together: () => [...leg(P(54.3, hipY + .5), P(53.2, 71), P(53.1, 77), P(52.3, 89), P(51.9, 94.5)), ...leg(P(45.7, hipY + .5), P(46.8, 71), P(46.9, 77), P(47.7, 89), P(48.1, 94.5))],
    scissor: () => [...leg(P(54.3, hipY + .5), P(53.4, 71), P(53.2, 77), P(52.4, 89), P(52, 94.5)), ...leg(P(45.7, hipY + .5), P(43.4, 69.5), P(41.6, 75), P(37.6, 82.5), P(35.2, 86.6))],
    split: () => [...leg(P(54.3, hipY + .5), P(56.5, 71), P(57.2, 77), P(59, 89), P(60.2, 94)), ...leg(P(45.7, hipY + .5), P(43.5, 71), P(42.8, 77), P(41, 89), P(39.8, 94))],
  };
  parts.push(...L[v.legs]());
  // fit: same envelope as the current mark (~88 tall / ~94 wide), centred
  const all = parts.flat(); const x0 = Math.min(...all.map(p => p.x)), x1 = Math.max(...all.map(p => p.x)), y0 = Math.min(...all.map(p => p.y)), y1 = Math.max(...all.map(p => p.y));
  const s = Math.min(88 / (y1 - y0), 94 / (x1 - x0)), ox = 50 - (x0 + x1) / 2 * s, oy = 50 - (y0 + y1) / 2 * s;
  const T = p => P(p.x * s + ox, p.y * s + oy);
  const d = parts.map(pts => 'M' + pts.map(T).map(p => p.x.toFixed(FINE > 1 ? 3 : 2) + ' ' + p.y.toFixed(FINE > 1 ? 3 : 2)).join('L') + 'Z').join('');
  const hR = H * s, figH = (y1 - y0) * s, Jt = T(J);
  return {
    d, opts: v,
    axis: { el: T(meta.el), wr: T(meta.wr), tip: T(meta.tip) },
    rows: { chestY: T(P(0, chestY)).y, waistY: T(P(0, waistY)).y, crotchY: T(P(0, crotchY)).y, toeY: oy + y1 * s },
    anat: { heads: figH / (2 * hR), shoulders: 2 * (Jt.x - 50 + 3.3 * s) / (2 * hR), waistToShoulder: v.waistHW / (sw + 2.1),
            legFrac: (oy + y1 * s - T(P(0, crotchY)).y) / figH, armFrac: (Math.hypot(T(meta.tip).x - Jt.x, T(meta.tip).y - Jt.y) + 3.3 * s) / figH },
    joints: (v.elbow >= 5 ? 0.5 : 0) + (v.legs === 'scissor' ? 0.5 : v.legs === 'split' ? 0.25 : 0),
  };
}

// ---------- the field ----------
const CUR_D = fs.readFileSync(path.join(ALTEGO, 'assets/brand/source/d-c-lean.txt'), 'utf8').trim();
const VARIANTS = [
  { id: 'current', name: 'Current (v0)', note: 'blade arms, fused legs', fig: {
      d: CUR_D, opts: { armDeg: 20, head: 'float' }, axis: { el: P(74, 20.5), wr: P(89.5, 11.7), tip: P(96, 8.6) },
      rows: { chestY: 33, waistY: 46, crotchY: 57.2, toeY: 93.6 },
      // measured off d-c-lean.txt by hand: head r 6.1, top 6.4, toe 93.6, shoulders 36.6-64.1, waist 44.6-58.5 at y45, notch 57.2
      anat: { heads: 87.2 / 12.2, shoulders: 27.5 / 12.2, waistToShoulder: 13.9 / 27.5, legFrac: 36.4 / 87.2, armFrac: 37.7 / 87.2 }, joints: 0 } },
  { id: 'h1', name: 'Hands', note: 'open hands + thumb, legs still fused', o: { legs: 'fused', torso: 'flat' } },
  { id: 'h2', name: 'Hands + V-torso', note: 'chest, waist, hips', o: { legs: 'fused' } },
  { id: 'h3', name: 'Two legs', note: 'hands, V-torso, legs together', o: {} },
  { id: 'h4', name: 'Two legs + elbows', note: 'soft elbow bend', o: { elbow: 9 } },
  { id: 'h5', name: 'Scissor kick', note: 'one knee bent: the leap', o: { elbow: 9, legs: 'scissor' } },
  { id: 'h6', name: 'Split', note: 'legs in an inverted V', o: { elbow: 9, legs: 'split' } },
  { id: 'h7', name: 'Scissor + high arms', note: 'arms 32° instead of 20°', o: { elbow: 9, legs: 'scissor', armDeg: 32 } },
  { id: 'h8', name: 'Scissor + athletic', note: 'wider shoulders, tighter waist', o: { elbow: 9, legs: 'scissor', shoulderHW: 11.4, waistHW: 6.4 } },
  { id: 'h9', name: 'Scissor + neck', note: 'head joined, no float', o: { elbow: 9, legs: 'scissor', head: 'neck' } },
  { id: 'h10', name: 'Split + neck', note: 'head joined', o: { elbow: 9, legs: 'split', head: 'neck' } },
  { id: 'h11', name: 'Two legs + high arms', note: 'arms 32°, legs together', o: { elbow: 9, armDeg: 32 } },
  { id: 'h12', name: 'Swept legs', note: 'legs together, swept into an arc', o: { elbow: 9, bow: 9 } },
  { id: 'h13', name: 'Swept + athletic', note: 'arc + wider shoulders, tighter waist', o: { elbow: 9, bow: 9, shoulderHW: 11.4, waistHW: 6.4 } },
  { id: 'h14', name: 'Swept + neck', note: 'arc, head joined', o: { elbow: 9, bow: 9, head: 'neck' } },
];
VARIANTS.forEach(v => { if (!v.fig) v.fig = figure(v.o); fs.writeFileSync(path.join(OUT, 'svg', v.id + '.svg'),
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="Alt. Ego"><path fill="currentColor" d="${v.fig.d}"/></svg>\n`); });

// ---------- measure ----------
const browser = await chromium.launch();
const page = await browser.newPage();
const M = await page.evaluate((VS) => {
  function raster(d, S) {
    const cv = document.createElement('canvas'); cv.width = cv.height = S; const c = cv.getContext('2d', { willReadFrequently: true });
    c.scale(S / 100, S / 100); c.fill(new Path2D(d));
    const px = c.getImageData(0, 0, S, S).data, a = new Float32Array(S * S); for (let i = 0; i < a.length; i++) a[i] = px[i * 4 + 3] / 255; return a;
  }
  const at = (a, S, x, y) => (x < 0 || y < 0 || x >= S || y >= S) ? 0 : a[Math.floor(y) * S + Math.floor(x)];
  function width(a, S, p, n) { let w = 0; for (const sg of [1, -1]) for (let t = 0; t < S; t += 0.25) { if (at(a, S, p.x + sg * n.x * t, p.y + sg * n.y * t) > 0.5) w += 0.25; else break; } return w; }
  function zoneWidths(a, S, A, Bp, t0, t1) {
    const k = S / 100, dx = Bp.x - A.x, dy = Bp.y - A.y, L = Math.hypot(dx, dy), n = { x: -dy / L, y: dx / L }, out = [];
    for (let t = t0; t <= t1 + 1e-9; t += (t1 - t0) / 8) out.push(width(a, S, { x: (A.x + dx * t) * k, y: (A.y + dy * t) * k }, n));
    return out;
  }
  function comps(a, S) {
    const seen = new Uint8Array(S * S); let n = 0;
    for (let i = 0; i < S * S; i++) if (a[i] > 0.5 && !seen[i]) { n++; const st = [i]; seen[i] = 1;
      while (st.length) { const j = st.pop(), x = j % S, y = (j / S) | 0;
        for (let oy = -1; oy <= 1; oy++) for (let ox = -1; ox <= 1; ox++) { const X = x + ox, Y = y + oy; if (X < 0 || Y < 0 || X >= S || Y >= S) continue; const q = Y * S + X; if (a[q] > 0.5 && !seen[q]) { seen[q] = 1; st.push(q); } } } }
    return n;
  }
  const ghost = a => { let g = 0, t = 0; for (const v of a) { t += v; if (v > 0.12 && v < 0.55) g += v; } return g / t; };
  function runsInRow(a, S, y) { let n = 0, on = false; for (let x = 0; x < S; x++) { const v = a[y * S + x] > 0.5; if (v && !on) n++; on = v; } return n; }
  function centerRun(a, S, y) { const c = S >> 1; let l = c, r = c; if (a[y * S + c] <= 0.5) return 0; while (l > 0 && a[y * S + l - 1] > 0.5) l--; while (r < S - 1 && a[y * S + r + 1] > 0.5) r++; return r - l + 1; }
  return VS.map(({ id, fig }) => {
    const a64 = raster(fig.d, 64), a128 = raster(fig.d, 128), a32 = raster(fig.d, 32), a16 = raster(fig.d, 16);
    const wrist = zoneWidths(a64, 64, fig.axis.el, fig.axis.wr, 0.6, 0.95), hand = zoneWidths(a64, 64, fig.axis.wr, fig.axis.tip, 0.25, 0.7);
    const minW = Math.min(...wrist.filter(w => w > 0)), maxH = Math.max(...hand);
    const k = 0.64; let split = 0, rows = 0;
    for (let y = Math.ceil((fig.rows.crotchY + 4) * k); y <= Math.floor((fig.rows.toeY - 3) * k); y++) { rows++; if (runsInRow(a64, 64, y) >= 2) split++; }
    const chest = centerRun(a128, 128, Math.round(fig.rows.chestY * 1.28)), waist = centerRun(a128, 128, Math.round(fig.rows.waistY * 1.28));
    // mirror about the figure's own centre of mass, not the canvas centre
    let sx = 0, sm = 0; for (let y = 0; y < 64; y++) for (let x = 0; x < 64; x++) { sx += a64[y * 64 + x] * (x + .5); sm += a64[y * 64 + x]; }
    const cx = sx / sm; let I = 0, U = 0;
    for (let y = 0; y < 64; y++) for (let x = 0; x < 64; x++) { const p = a64[y * 64 + x] > .5, q = at(a64, 64, 2 * cx - x - 1, y) > .5; I += p && q; U += p || q; }
    return { id, handFlare: maxH / minW, handPx: maxH - minW, legSplit: rows ? split / rows : 0, waistRatio: waist / chest,
             asym: 1 - I / U, comps32: comps(a32, 32), comps16: comps(a16, 16), ghost16: ghost(a16), ghost32: ghost(a32) };
  });
}, VARIANTS.map(v => ({ id: v.id, fig: v.fig })));

// ---------- score ----------
// Canon: Loomis heroic male. Height 7.75 heads, shoulders 2.2 heads, waist 0.6 of shoulders, legs 0.47 of height, arm 0.44 of height.
const CANON = { heads: 7.75, shoulders: 2.2, waistToShoulder: 0.6, legFrac: 0.47, armFrac: 0.44 };
const R = VARIANTS.map(v => {
  const m = M.find(x => x.id === v.id), an = v.fig.anat;
  const err = Object.keys(CANON).reduce((s, k) => s + Math.abs(an[k] - CANON[k]) / CANON[k], 0) / 5;
  const hands = Math.min(1, Math.max(0, (m.handFlare - 1) / 0.8)) * (m.handPx >= 0.5 ? 1 : 0.5);
  const legs = Math.min(1, m.legSplit / 0.6), waist = Math.min(1, Math.max(0, (1 - m.waistRatio) / 0.45));
  return { ...v, m, anatErr: err, anatomy: Math.max(0, 1 - 2 * err),
    feat: { hands, legs, waist, joints: v.fig.joints }, articulation: (hands + legs + waist + v.fig.joints) / 4,
    safety: Math.min(1, ((v.fig.opts.armDeg ?? 20) >= 15 ? 0.5 : 0) + Math.min(0.5, m.asym / 0.1 * 0.5)) };
});
const mm = k => { const v = R.map(r => r.m[k]), lo = Math.min(...v), hi = Math.max(...v); return r => (hi === lo ? 1 : 1 - (r.m[k] - lo) / (hi - lo)); };
const g16 = mm('ghost16'), g32 = mm('ghost32');
R.forEach(r => {
  r.small = (0.6 * g16(r) + 0.4 * g32(r)) * (r.m.comps32 > 2 ? 0.8 : 1);
  r.score = 100 * (0.35 * r.articulation + 0.25 * r.anatomy + 0.25 * r.small + 0.15 * r.safety);
  r.flags = [];
  if (r.m.comps32 > 2) r.flags.push(`breaks into ${r.m.comps32} pieces at 32px`);
  if (r.m.ghost16 > 0.45) r.flags.push('mostly half-tone at 16px');
  if (r.m.asym < 0.03) r.flags.push('near-symmetric: crucifix risk');
  if (r.feat.hands < 0.5) r.flags.push('no readable hands at 64px');
});
R.sort((a, b) => b.score - a.score);
fs.writeFileSync(path.join(OUT, 'results.json'), JSON.stringify(R.map(({ fig, ...r }) => ({ ...r, anat: fig.anat })), null, 1));

// ---------- renders ----------
const svg = (d, fill = '#F2EFFA', st = '') => `<svg viewBox="0 0 100 100" style="display:block;${st}"><path fill="${fill}" d="${d}"/></svg>`;
const px = (d, S, zoom, fill = '#F2EFFA', bg = '#0B0A12') => `<canvas width="${S}" height="${S}" data-d="${d}" data-fill="${fill}" data-bg="${bg}" style="width:${S * zoom}px;height:${S * zoom}px;image-rendering:pixelated;display:block"></canvas>`;
const FONT = 'Geologica', FW = 300, CAP = 0.7; // font-lab winner, shown in context; swap if Kenneth picks another
const head = `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geologica:wght@300;400&family=Inter+Tight:wght@400;500&display=block">`;
const CSS = `*{margin:0;padding:0;box-sizing:border-box}body{background:#0A0A0F;color:#F2EFFA;font-family:'Inter Tight',sans-serif;-webkit-font-smoothing:antialiased}
.k{font-size:12px;letter-spacing:.32em;color:#E8B84B}.h1{font-size:56px;font-weight:500;margin-top:12px;letter-spacing:.02em}.sub{margin-top:10px;font-size:12px;letter-spacing:.28em;color:rgba(242,239,250,.5)}
.meta{font-size:11px;letter-spacing:.04em;color:rgba(242,239,250,.6);margin-top:8px;line-height:1.55}.lab{font-size:10px;letter-spacing:.2em;color:rgba(242,239,250,.4);margin-top:6px}`;
const PIX = `<script>document.querySelectorAll('canvas[data-d]').forEach(cv=>{const c=cv.getContext('2d'),S=cv.width;c.fillStyle=cv.dataset.bg;c.fillRect(0,0,S,S);c.scale(S/100,S/100);c.fillStyle=cv.dataset.fill;c.fill(new Path2D(cv.dataset.d));});</script>`;
const doc = body => `<!doctype html><html><head><meta charset="utf-8">${head}<style>${CSS}</style></head><body>${body}${PIX}</body></html>`;
async function shot(html, file, width) {
  const f = path.join(OUT, '_r.html'); fs.writeFileSync(f, html);
  const ctx = await browser.newContext({ viewport: { width, height: 800 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage(); await p.goto(pathToFileURL(f).href); await p.waitForLoadState('networkidle');
  await p.evaluate(() => document.fonts.ready);
  try { await p.screenshot({ path: path.join(OUT, file), fullPage: true }); } catch (e) { console.warn(`skipped ${file}: file is open elsewhere (${e.code})`); }
  await ctx.close();
}
const pct = x => (x * 100).toFixed(0) + '%';

await shot(doc(`<div style="width:1400px;padding:56px 40px">
  <div class="k">FIGURE LAB · ${R.length} VARIANTS · RANKED BY MEASUREMENT</div><div class="h1">MORE HUMAN</div>
  <div class="sub">BUILT FROM A SKELETON · LOOMIS PROPORTIONS · 16 AND 32 SHOWN AT TRUE PIXELS, MAGNIFIED</div>
  <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:18px;margin-top:36px">
  ${R.map((r, i) => `<div style="border:1px solid #23222C;border-radius:4px;padding:16px;background:#0B0A12">
    ${svg(r.fig.d, '#F2EFFA', 'width:100%;height:200px')}
    <div style="display:flex;gap:14px;align-items:flex-end;margin-top:12px">
      <div>${px(r.fig.d, 32, 3)}<div class="lab">32PX ×3</div></div><div>${px(r.fig.d, 16, 6)}<div class="lab">16PX ×6</div></div>
      <div>${svg(r.fig.d, '#F2EFFA', 'width:32px;height:32px')}<div class="lab">32 ACTUAL</div></div></div>
    <div class="meta"><b style="color:#F2EFFA;font-size:13px">${i + 1}. ${r.name}</b> · ${r.score.toFixed(0)}<br>${r.note}<br>
    articulation ${pct(r.articulation)} · anatomy ${pct(r.anatomy)} · small-size ${pct(r.small)}${r.flags.length ? '<br><span style="color:#E8B84B">' + r.flags.join(' · ') + '</span>' : ''}</div></div>`).join('')}
  </div></div>`), 'figure-lab-01-field.png', 1400);

const lockup = (d, mh) => `<div style="background:#0B0A12;display:flex;flex-direction:column;align-items:center;padding:${mh * .28}px ${mh * .2}px">
  ${svg(d, '#F2EFFA', `height:${mh}px;width:${mh}px`)}
  <div style="margin-top:${mh * .16}px;font-family:'${FONT}';font-weight:${FW};font-size:${.19 * mh / CAP}px;letter-spacing:.3em;margin-right:-.3em;line-height:1;white-space:nowrap">ALT. EGO</div>
  <div style="margin-top:${mh * .07}px;font-family:'${FONT}';font-weight:400;font-size:${.07 * mh / CAP}px;letter-spacing:.42em;margin-right:-.42em;color:#E8B84B;line-height:1;white-space:nowrap">CHASING GREATNESS</div></div>`;
const cur = R.find(r => r.id === 'current'), fin = R.filter(r => r.id !== 'current').slice(0, 4);
await shot(doc(`<div style="width:1400px;padding:56px 40px">
  <div class="k">FIGURE LAB · FINALISTS IN USE</div><div class="h1">TOP FOUR vs CURRENT</div>
  <div class="sub">STACKED LOCKUP (WORDMARK IN ${FONT.toUpperCase()} ${FW}, THE FONT-LAB LEADER) · APP ICON · AVATAR · FAVICON ON LIGHT AND DARK TABS</div>
  ${[cur, ...fin].map((r, i) => `<div style="display:grid;grid-template-columns:330px 1fr;gap:30px;align-items:center;border-top:1px solid #23222C;padding:26px 0">
    <div style="border-radius:4px;overflow:hidden">${lockup(r.fig.d, 150)}</div>
    <div><div style="font-size:22px;font-weight:500">${i === 0 ? 'CURRENT' : i + '. ' + r.name} <span style="font-size:13px;color:rgba(242,239,250,.5)">${r.note} · score ${r.score.toFixed(0)}</span></div>
      <div class="meta">hands ${pct(r.feat.hands)} · leg split ${pct(r.m.legSplit)} of leg rows · waist ${pct(r.m.waistRatio)} of chest · joints ${pct(r.feat.joints)} · proportion error ${pct(r.anatErr)} vs canon · ${r.m.comps32} piece(s) at 32px · 16px half-tone ${pct(r.m.ghost16)}${r.flags.length ? '<br><span style="color:#E8B84B">' + r.flags.join(' · ') + '</span>' : ''}</div>
      <div style="display:flex;align-items:flex-end;gap:24px;margin-top:16px">
        <div><div style="width:120px;height:120px;border-radius:27px;background:#0B0A12;border:1px solid #23222C;display:grid;place-items:center">${svg(r.fig.d, '#F2EFFA', 'width:88px;height:88px')}</div><div class="lab">APP ICON 120</div></div>
        <div><div style="width:60px;height:60px;border-radius:14px;background:#0B0A12;border:1px solid #23222C;display:grid;place-items:center">${svg(r.fig.d, '#F2EFFA', 'width:44px;height:44px')}</div><div class="lab">60</div></div>
        <div><div style="width:110px;height:110px;border-radius:50%;background:radial-gradient(circle at 50% 45%,#2a1f55,#0B0A12 70%);display:grid;place-items:center">${svg(r.fig.d, '#F2EFFA', 'width:76px;height:76px')}</div><div class="lab">AVATAR</div></div>
        <div><div style="display:flex;gap:8px">${px(r.fig.d, 32, 2, '#9D7FFF', '#FFFFFF')}${px(r.fig.d, 32, 2, '#9D7FFF', '#202124')}</div><div class="lab">FAVICON 32 ×2</div></div>
        <div><div style="display:flex;gap:8px">${px(r.fig.d, 16, 4, '#9D7FFF', '#FFFFFF')}${px(r.fig.d, 16, 4, '#9D7FFF', '#202124')}</div><div class="lab">16 ×4</div></div>
        <div><div style="background:#F2EFFA;padding:14px 18px;border-radius:4px">${svg(r.fig.d, '#0B0A12', 'width:70px;height:70px')}</div><div class="lab">INK ON PAPER</div></div>
      </div></div></div>`).join('')}
</div>`), 'figure-lab-02-finalists.png', 1400);
await browser.close();
fs.rmSync(path.join(OUT, '_r.html'), { force: true });

console.log('rank id       name                    score artic anat small safe | hands legSplit waist joints comps32 ghost16 asym');
R.forEach((r, i) => console.log(`${String(i + 1).padStart(2)}  ${r.id.padEnd(8)} ${r.name.padEnd(22)} ${r.score.toFixed(1).padStart(6)} ${pct(r.articulation).padStart(5)} ${pct(r.anatomy).padStart(4)} ${pct(r.small).padStart(5)} ${pct(r.safety).padStart(4)} | ${pct(r.feat.hands).padStart(5)} ${pct(r.m.legSplit).padStart(8)} ${pct(r.m.waistRatio).padStart(5)} ${pct(r.feat.joints).padStart(6)} ${String(r.m.comps32).padStart(7)} ${pct(r.m.ghost16).padStart(7)} ${pct(r.m.asym).padStart(4)}  ${r.flags.join('; ')}`));
