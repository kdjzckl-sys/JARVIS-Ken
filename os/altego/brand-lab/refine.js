// Alt. Ego logo refinement (Apple clarity pass). Keeps the SAME mark path and the
// SAME wordmark glyph outlines; only changes proportion, alignment and small-size weight.
//   node os/altego/brand-lab/refine.js            -> writes candidates + review sheet
// Outputs (into the Alt.-Ego- repo, assets/brand/):
//   logo-compact.svg     horizontal lockup for nav/footer (caps 44% of mark height)
//   logo-mark-small.svg  optical small-size mark (<=32px): +stroke so legs/hands survive
// and os/altego/brand-lab/review-<date>.png comparing current vs refined at real sizes.
const fs = require('fs');
const path = require('path');
const { createRequire } = require('module');
const req = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const sharp = req('sharp');

const BRAND = 'C:/Users/lionelke/Downloads/Alt.-Ego-/assets/brand';
const read = f => fs.readFileSync(path.join(BRAND, f), 'utf8');
const paths = svg => [...svg.matchAll(/<path([^>]*?)\sd="([^"]+)"/g)].map(m => ({ attrs: m[1], d: m[2] }));

const logo = read('logo.svg');
const [markP, wordP] = paths(logo);
const wt = wordP.attrs.match(/translate\(([-\d.]+) ([-\d.]+)\) scale\(([-\d.]+)\)/);
const [wtx, wty, ws] = wt.slice(1).map(Number);

// Bounding box of a path in its own units (control points are a safe superset for M/L/Q/C).
function bbox(d) {
  const n = d.match(/-?\d*\.?\d+(?:e-?\d+)?/gi).map(Number);
  const xs = [], ys = [];
  for (let i = 0; i + 1 < n.length; i += 2) { xs.push(n[i]); ys.push(n[i + 1]); }
  return { x0: Math.min(...xs), x1: Math.max(...xs), y0: Math.min(...ys), y1: Math.max(...ys) };
}
const wb = bbox(wordP.d);                 // word glyph space: baseline y=0, caps negative
const mb = bbox(markP.d);                 // mark in 0..100 box
const capH = wb.y1 - wb.y0, wordW = wb.x1 - wb.x0;

// --- Compact lockup -------------------------------------------------------
// Mark occupies its real ink box (crop the 3-unit pad). Caps = 44% of the ink
// height, cap-centre aligned to the ARM LINE optical centre rather than the box
// centre: the figure's mass (head + arms) sits in its top ~40%, so centring caps
// on the box centre made the word read as sitting low beside the legs.
const inkH = mb.y1 - mb.y0, inkW = mb.x1 - mb.x0;
const CAP_RATIO = 0.44;
const s = (inkH * CAP_RATIO) / capH;
const gap = inkH * 0.20;
const armLineY = mb.y0 + inkH * 0.36;     // optical centre of head+arms mass
const wordX = inkW + gap - wb.x0 * s;
const wordY = armLineY - mb.y0 + (capH * s) / 2 - wb.y1 * s;
const W = +(inkW + gap + wordW * s).toFixed(2), H = +inkH.toFixed(2);
const compact = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="Alt. Ego">
  <title>Alt. Ego</title>
  <path fill="currentColor" transform="translate(${(-mb.x0).toFixed(2)} ${(-mb.y0).toFixed(2)})" d="${markP.d}"/>
  <path fill="currentColor" transform="translate(${wordX.toFixed(2)} ${wordY.toFixed(2)}) scale(${s.toFixed(4)})" d="${wordP.d}"/>
</svg>
`;

// --- Optical small-size mark ---------------------------------------------
// Apple ships optical sizes (SF Pro Text vs Display, symbol weights). At <=32px the
// two-leg slit and the hand tips fall under one pixel. A same-colour round-join
// stroke adds ~2 units of weight everywhere, closes the leg slit into one tapered
// form, and keeps the floating head (the head gap is wider than the stroke).
const small = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="-3 -3 106 106" role="img" aria-label="Alt. Ego">
  <title>Alt. Ego</title>
  <path fill="currentColor" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round" d="${markP.d}"/>
</svg>
`;

fs.writeFileSync(path.join(BRAND, 'logo-compact.svg'), compact);
fs.writeFileSync(path.join(BRAND, 'logo-mark-small.svg'), small);

// --- Review sheet --------------------------------------------------------
const paper = '#F2EFFA', ink = '#0B0A12';
const tint = (svg, c) => svg.replace(/currentColor/g, c);
const png = (svg, h) => sharp(Buffer.from(tint(svg, paper)), { density: 600 }).resize({ height: h }).png().toBuffer();
const markOnly = read('logo-mark.svg');
(async () => {
  const rows = [
    ['Nav lockup @24px', [[logo, 24], [compact, 24]]],
    ['Nav lockup @32px', [[logo, 32], [compact, 32]]],
    ['Mark @16px', [[markOnly, 16], [small, 16]]],
    ['Mark @24px', [[markOnly, 24], [small, 24]]],
    ['Mark @32px', [[markOnly, 32], [small, 32]]],
  ];
  const comps = []; let y = 70;
  const label = (t, x, yy, sz = 15, fill = '#8b8d98') => ({ input: Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="420" height="24"><text x="0" y="17" font-family="Inter, Arial" font-size="${sz}" fill="${fill}">${t}</text></svg>`), left: x, top: yy });
  comps.push(label('CURRENT', 260, 24, 16, '#F2EFFA'), label('REFINED', 640, 24, 16, '#F2EFFA'));
  for (const [name, pair] of rows) {
    comps.push(label(name, 24, y + 4));
    for (let i = 0; i < 2; i++) {
      const [svg, h] = pair[i];
      // render at true pixel size, then upscale 3x nearest-neighbour so the pixel grid is visible
      const buf = await png(svg, h);
      const meta = await sharp(buf).metadata();
      const big = await sharp(buf).resize({ width: meta.width * 3, kernel: 'nearest' }).toBuffer();
      comps.push({ input: big, left: 260 + i * 380, top: y });
    }
    y += Math.max(...pair.map(p => p[1])) * 3 + 36;
  }
  const out = path.join(__dirname, `review-${new Date().toISOString().slice(0, 10)}.png`);
  await sharp({ create: { width: 1060, height: y + 20, channels: 3, background: ink } }).composite(comps).png().toFile(out);
  console.log(JSON.stringify({ compact: { W, H, capPctOfMark: CAP_RATIO, oldCapPct: +((capH * ws) / 100).toFixed(2) }, out }));
})();
