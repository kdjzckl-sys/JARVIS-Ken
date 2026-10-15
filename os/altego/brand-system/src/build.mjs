// Alt. Ego brand-system proposal: one command builds every SVG + PNG in ../svg and ../png.
//   node os/altego/brand-system/src/build.mjs
// Renders with sharp (librsvg) borrowed READ-ONLY from Alt.-Ego-/node_modules. No browser.
// Never writes into Alt.-Ego-; the v1 paths are read from there and re-composed here.
import { createRequire } from 'node:module';
import { writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import * as M from './marks.mjs';

const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/package.json');
const sharp = require('sharp');
const { C } = M;
const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const SVG_DIR = join(ROOT, 'svg');
const PNG_DIR = join(ROOT, 'png');
mkdirSync(SVG_DIR, { recursive: true });
mkdirSync(PNG_DIR, { recursive: true });

const f = (n) => +n.toFixed(2);
const doc = (vbW, vbH, title, body) =>
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${f(vbW)} ${f(vbH)}" role="img" aria-label="${title}">\n` +
  `  <title>${title}</title>\n${body}\n</svg>\n`;
const p = (d, extra = '') => `  <path fill="currentColor"${extra} d="${d}"/>`;
const accent = (d, extra = '') => `  <path class="ae-accent" fill="${C.gold}"${extra} d="${d}"/>`;

// Wordmark + tagline block, same scale and spacing as v1 logo-tagline.svg.
// base = wordmark baseline. Wordmark caps are 19.44u tall, block is 205.4u wide.
function wordBlock(base, { goldPeriod = false, tagline = true, taglineGold = true } = {}) {
  const t = `translate(9.19 ${f(base)}) scale(0.2592)`;
  const out = [];
  if (goldPeriod) {
    out.push(p(M.WORD_NO_PERIOD, ` transform="${t}"`));
    out.push(accent(M.WORD_PERIOD, ` transform="${t}"`));
  } else out.push(p(M.WORD_D, ` transform="${t}"`));
  if (tagline) {
    const tt = ` transform="translate(19.35 ${f(base + 19.03)}) scale(0.1000)"`;
    out.push(taglineGold ? accent(M.LINE_D, tt) : p(M.LINE_D, ` fill-opacity="0.72"${tt}`));
  }
  return out.join('\n');
}

// Stacked lockup: glyph (any group in its own units, bbox given) above the word block.
function stacked(title, glyph, bbox, markH, opts = {}) {
  const s = markH / bbox.h;
  const top = 10;
  const tx = 102.7 - (bbox.x + bbox.w / 2) * s;
  const ty = top - bbox.y * s;
  const base = top + markH + (opts.gap ?? 26) + 19.44;
  const h = base + 19.03 + 9;
  return doc(205.4, h, title, `  <g transform="translate(${f(tx)} ${f(ty)}) scale(${f(s)})">\n${glyph}\n  </g>\n` + wordBlock(base, opts));
}

// ---------------- the SVG set ----------------
const AE_S = 0.737;
const AE_SUB = p(M.AE_D, ` transform="translate(${f(50 - ((3.13 + 122.5) / 2) * AE_S)} ${f(50 + 37.5 * AE_S)}) scale(${AE_S})"`);
const AD_S = 0.74, DOT = 9.38 * 1.7 * AD_S;
const ADOT_SUB =
  p(M.A_D, ` transform="translate(4 77.75) scale(${AD_S})"`) + '\n' +
  `  <rect class="ae-accent" fill="${C.gold}" x="${f(4 + (103.13 + 6) * AD_S)}" y="${f(77.75 - 75 * AD_S)}" width="${f(DOT)}" height="${f(DOT)}"/>`;
const PRISM_G = [M.PRISM.astra, M.PRISM.brotherhood, M.PRISM.higher].map((d) => p(d)).join('\n');

const FILES = {
  // base set: built from the v1 leap figure
  'base-1-primary': doc(205.4, 218, 'Alt. Ego: Chasing Greatness',
    p(M.MARK_D, ' transform="translate(27.71 6) scale(1.500)"') + '\n' + wordBlock(190.84)),
  'base-2-secondary': doc(390.7, 100, 'Alt. Ego',
    p(M.MARK_D) + '\n' + p(M.WORD_D, ' transform="translate(114.80 64.40) scale(0.3840)"')),
  'base-3-simplified': doc(100, 100, 'Alt. Ego', p(M.SIMPLIFIED_BODY) + '\n' + p(M.SIMPLIFIED_HEAD)),
  'base-4-submark-reach': doc(100, 100, 'Alt. Ego', p(M.REACH_BODY) + '\n' + p(M.REACH_HEAD)),
  // Alt A: AE ligature
  'alt-a-ae-submark': doc(100, 100, 'Alt. Ego', AE_SUB),
  'alt-a-ae-primary': stacked('Alt. Ego: Chasing Greatness', p(M.AE_D), { x: 3.13, y: -75, w: 119.37, h: 75 }, 70),
  // Alt B: the period
  'alt-b-period-submark': doc(100, 100, 'Alt. Ego', ADOT_SUB),
  'alt-b-period-primary': doc(205.4, 58, 'Alt. Ego: Chasing Greatness', wordBlock(29.44, { goldPeriod: true, taglineGold: false })),
  // Alt C: prism / three worlds
  'alt-c-prism-submark': doc(100, 100, 'Alt. Ego', PRISM_G),
  'alt-c-prism-primary': stacked('Alt. Ego: Chasing Greatness', PRISM_G, { x: 2.6, y: 3.8, w: 95.8, h: 89.8 }, 84),
};

for (const [name, svg] of Object.entries(FILES)) writeFileSync(join(SVG_DIR, `${name}.svg`), svg);
console.log(`svg: ${Object.keys(FILES).length} files`);

// ---------------- PNG renders (sequential, small) ----------------
function recolor(svg, fg, acc) {
  return svg.replaceAll('currentColor', fg).replaceAll(`fill="${C.gold}"`, `fill="${acc}"`);
}
function sized(svg, w) {
  const [, vw, vh] = svg.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
  const h = Math.round((w * vh) / vw);
  return { svg: svg.replace('<svg ', `<svg width="${w}" height="${h}" `), w, h };
}
async function png(svg, out, { width, fg, acc, bg, pad = 0 }) {
  const s = sized(recolor(svg, fg, acc), width);
  let img = sharp(Buffer.from(s.svg));
  if (bg || pad) {
    const W = s.w + pad * 2, H = s.h + pad * 2;
    img = sharp({ create: { width: W, height: H, channels: 4, background: bg || { r: 0, g: 0, b: 0, alpha: 0 } } })
      .composite([{ input: await sharp(Buffer.from(s.svg)).png().toBuffer(), left: pad, top: pad }]);
  }
  await img.png().toFile(join(PNG_DIR, out));
}
// App-icon tile: mark at 56% on ink with the violet->cyan glow BEHIND it (BRAND.md allows >256px).
async function appIcon(svg, out) {
  const N = 1024, m = Math.round(N * 0.56);
  const glow = `<svg xmlns="http://www.w3.org/2000/svg" width="${N}" height="${N}"><defs><radialGradient id="g" cx="50%" cy="46%" r="52%">` +
    `<stop offset="0" stop-color="${C.violet}" stop-opacity="0.34"/><stop offset="0.55" stop-color="${C.violetDeep}" stop-opacity="0.12"/>` +
    `<stop offset="1" stop-color="${C.ink}" stop-opacity="0"/></radialGradient></defs>` +
    `<rect width="100%" height="100%" fill="${C.ink}"/><rect width="100%" height="100%" fill="url(#g)"/></svg>`;
  const mark = await sharp(Buffer.from(sized(recolor(svg, C.paper, C.gold), m).svg)).png().toBuffer();
  await sharp(Buffer.from(glow)).composite([{ input: mark, gravity: 'center' }]).png().toFile(join(PNG_DIR, out));
}

const lockups = ['base-1-primary', 'base-2-secondary', 'alt-a-ae-primary', 'alt-b-period-primary', 'alt-c-prism-primary'];
const marks = ['base-3-simplified', 'base-4-submark-reach', 'alt-a-ae-submark', 'alt-b-period-submark', 'alt-c-prism-submark'];
let n = 0;
for (const k of [...lockups, ...marks]) {
  const w = lockups.includes(k) ? 1024 : 512;
  await png(FILES[k], `${k}-paper.png`, { width: w, fg: C.paper, acc: C.gold }); n++;
  await png(FILES[k], `${k}-ink.png`, { width: w, fg: C.ink, acc: C.goldDeep }); n++;
  await png(FILES[k], `${k}-on-ink.png`, { width: w, fg: C.paper, acc: C.gold, bg: C.ink, pad: Math.round(w * 0.12) }); n++;
}
for (const k of marks) { await appIcon(FILES[k], `${k}-appicon-1024.png`); n++; }
console.log(`png: ${n} files`);

// ---------------- contrast (WCAG 2.x relative luminance) ----------------
const lum = (hex) => {
  const c = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255)
    .map((v) => (v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4));
  return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
};
export const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((m, n) => n - m); return (x + 0.05) / (y + 0.05); };
const pairs = [
  ['paper', 'ink'], ['violet', 'ink'], ['gold', 'ink'], ['cyan', 'ink'], ['violetDeep', 'ink'],
  ['ink', 'paper'], ['violetDeep', 'paper'], ['violet', 'paper'], ['gold', 'paper'], ['goldDeep', 'paper'], ['ink', 'violet'], ['ink', 'gold'],
];
const rows = pairs.map(([a, b]) => ({ fg: a, bg: b, hexFg: C[a], hexBg: C[b], ratio: +ratio(C[a], C[b]).toFixed(2) }));
writeFileSync(join(ROOT, 'src', 'contrast.json'), JSON.stringify(rows, null, 2) + '\n');
for (const r of rows) console.log(`${r.fg.padEnd(10)} on ${r.bg.padEnd(7)} ${r.ratio}:1`);
