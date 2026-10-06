// Chasing Greatness v3 cards = v2 editorial cards + stronger title shadow + 2x tagline and URL on the end card.
// (v2 header follows)
// Chasing Greatness v2 "editorial" cards (Kenneth 2026-10-06; reference = vetted.cv Vibiz launch edit):
// light paper ground, black brand figure, true-italic sentence-case type, no purple, no glow.
// Run:  FREEZE_STILL=<abs freeze png> SEQ_DIR=<abs dir> COVER_NAME=<file.png> node .../pagani/build/cards_v3.mjs
// Logo = the LIVE Alt.-Ego- SVGs inlined verbatim (currentColor -> ink). Italic = Inter Tight Italic (OFL,
// build/fonts/, from google/fonts). Michroma has no italic and is never slanted.
// Writes cards_v2/*.png and seq_v2/fNNNN.png (F210-F359) + cover/cover_..._REAL_v2.png. Timing = midas beat sheet.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.dirname(HERE);
const ALTEGO = process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/Alt.-Ego-';
const BRAND = path.join(ALTEGO, 'assets/brand');
const { chromium } = createRequire(path.join(ALTEGO, 'server/package.json'))('playwright');

const C = { paperBg: '#F4F3F0', ink: '#0B0A12', grey: '#6E6C72', white: '#FFFFFF' };
const W = 1080, H = 1920;
const ITALIC = pathToFileURL(path.join(HERE, 'fonts/InterTight-Italic-VF.ttf')).href;
const FONT = pathToFileURL(path.join(BRAND, 'source')).href;
const FREEZE = pathToFileURL(process.env.FREEZE_STILL || path.join(ROOT, 'frames_real_v2/sprint/hold_12.png')).href;

function load(name) {
  const s = fs.readFileSync(path.join(BRAND, name), 'utf8');
  return { vb: s.match(/viewBox="([^"]+)"/)[1],
           inner: s.replace(/^[\s\S]*?<svg[^>]*>/, '').replace(/<\/svg>\s*$/, '').replace(/<title>[\s\S]*?<\/title>/, '') };
}
const MARK = load('logo-mark.svg');
const LOCK = load('logo-tagline.svg');   // path1 mark, path2 ALT. EGO (Michroma outlines), path3 tagline

// Lockup: same geometry as v1 so the morph lands where the end card expects it.
const LOCK_W = 460, K = LOCK_W / 205.4, LOCK_H = 218 * K;
const LOCK_X = (W - LOCK_W) / 2, LOCK_Y = 640;
const MARK_BOX = { x: LOCK_X + 27.71 * K, y: LOCK_Y + 6 * K, s: 150 * K };
const TAG_Y = LOCK_Y + 190.84 * K + 30;                      // live tagline (2x the lockup's outlined one)
const URL_Y = LOCK_Y + LOCK_H + 96;
const MAXW = 760;                         // safe zone: centred at x540, right edge stays < 930

const ease = t => 1 - Math.pow(1 - Math.min(Math.max(t, 0), 1), 3);
const clamp01 = t => Math.min(Math.max(t, 0), 1);

const CSS = `
@font-face{font-family:'ITI';src:url('${ITALIC}') format('truetype');font-style:italic;font-weight:100 900}
@font-face{font-family:'Inter Tight';font-weight:500;src:url('${FONT}/InterTight-500.ttf')}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:${W}px;height:${H}px;overflow:hidden}
.stage{position:relative;width:${W}px;height:${H}px}
.h{position:absolute;left:0;right:0;text-align:center;font-family:'ITI',sans-serif;font-style:italic;
   letter-spacing:-0.02em;line-height:1.02;white-space:nowrap}
.url{position:absolute;left:0;right:0;text-align:center;font-family:'ITI',sans-serif;font-style:italic;font-weight:650;
     font-size:60px;letter-spacing:0.0em}
.tag{position:absolute;left:0;right:0;text-align:center;font-family:'Inter Tight',sans-serif;font-weight:500;
     font-size:40px;letter-spacing:0.30em;text-indent:0.30em}
`;

// Lines fitted so the widest = maxw, block centred on (540, 960): dead centre on both axes.
function headline(lines, { color, weight = 640, shadow = false, opacity = 1, maxw = MAXW } = {}) {
  const html = lines.map(l => `<div>${l}</div>`).join('');
  const sh = shadow ? 'text-shadow:0 3px 36px rgba(0,0,0,.50),0 1px 6px rgba(0,0,0,.40);' : '';
  return `<div class="h" data-fit="${maxw}" style="color:${color};font-weight:${weight};opacity:${opacity};${sh}">${html}</div>`;
}
const FIT_JS = `for (const el of document.querySelectorAll('[data-fit]')) {
  el.style.fontSize = '200px';
  const widest = Math.max(...[...el.children].map(c => { const r = document.createRange(); r.selectNodeContents(c); return r.getBoundingClientRect().width; }));
  el.style.fontSize = (200 * (+el.dataset.fit) / widest) + 'px';
  const b = el.getBoundingClientRect(); el.style.top = (960 - b.height / 2) + 'px'; }`;

const lockup = (o = 1, scale = 1, color = C.ink, tag = C.grey) =>
  `<div style="position:absolute;left:${LOCK_X}px;top:${LOCK_Y}px;width:${LOCK_W}px;height:${LOCK_H}px;opacity:${o};
     transform:scale(${scale});transform-origin:50% 30%">
   <style>.lk path:nth-of-type(1){display:none} .lk path:nth-of-type(3){display:none}</style>
   <svg class="lk" viewBox="${LOCK.vb}" style="width:100%;height:100%;display:block;color:${color}">${LOCK.inner}</svg></div>
   <div class="tag" style="top:${TAG_Y}px;opacity:${o};color:${tag}">CHASING GREATNESS</div>`;
const mark = (x, y, s, o = 1, color = C.ink) =>
  `<svg viewBox="${MARK.vb}" style="position:absolute;left:${x}px;top:${y}px;width:${s}px;height:${s}px;opacity:${o};color:${color}">${MARK.inner}</svg>`;

const page = (body, bg) => `<!doctype html><html><head><meta charset="utf-8"><style>${CSS}body{background:${bg}}</style></head>
<body><div class="stage">${body}</div><script>Promise.all([document.fonts.load("italic 640 40px ITI"),document.fonts.load("500 30px 'Inter Tight'")]).then(()=>document.fonts.ready).then(()=>{${FIT_JS};document.body.dataset.ready=1})</script></body></html>`;

const TITLE = ['Chasing', 'Greatness'];
// "own" carries the accent by weight only: regular weight F210-F224, heavy from F225 (one beat later).
const CHASE = own => ['Chase', `your <span style="font-weight:${own}">own</span>`, 'greatness'];

function frame(f) {
  let body = '';
  if (f >= 210 && f <= 290) {
    const o = f <= 284 ? 1 : 1 - clamp01((f - 284) / 6);
    body += headline(CHASE(f >= 225 ? 900 : 560), { color: C.ink, weight: 560, opacity: o });
  }
  if (f >= 285 && f <= 299) {                 // Bolt's freeze dissolves; the black figure resolves out of him
    const si = clamp01((f - 285) / 3) * (1 - clamp01((f - 291) / 6));
    const z = 1 + 0.08 * ease((f - 285) / 14);
    body += `<img src="${FREEZE}" style="position:absolute;inset:0;width:${W}px;height:${H}px;opacity:${si};transform:scale(${z});transform-origin:50% 45%">`;
    const t = ease((f - 289) / 10), mo = clamp01((f - 289) / 6);
    const s0 = 860, x0 = (W - s0) / 2, y0 = 900 - s0 / 2;
    const s = s0 + (MARK_BOX.s - s0) * t, x = x0 + (MARK_BOX.x - x0) * t, y = y0 + (MARK_BOX.y - y0) * t;
    if (mo > 0) body += mark(x, y, s, mo);
  }
  if (f >= 300) {                              // white end card: black figure, ALT. EGO, grey tagline, url
    const t = ease((f - 300) / 10);
    body += mark(MARK_BOX.x, MARK_BOX.y, MARK_BOX.s);
    body += lockup(t, 1.02 - 0.02 * t);
    const u = clamp01((f - 315) / 8);
    body += `<div class="url" style="top:${URL_Y}px;opacity:${u};color:${C.ink}">www.alt-ego.org</div>`;
  }
  return page(body, C.paperBg);
}

async function shot(pg, html, out, transparent = false) {
  const tmp = path.join(HERE, '_render_v3.html');
  fs.writeFileSync(tmp, html);
  await pg.goto(pathToFileURL(tmp).href, { waitUntil: 'load' });
  await pg.waitForSelector('body[data-ready]');
  const ok = await pg.evaluate(() => document.fonts.check("italic 640 40px ITI") && [...document.images].every(i => i.naturalWidth > 0));
  if (!ok) throw new Error(`font or image failed to load for ${out}`);
  await pg.screenshot({ path: out, omitBackground: transparent, clip: { x: 0, y: 0, width: W, height: H } });
}

const browser = await chromium.launch();
const pg = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
const CARDS = path.join(ROOT, 'cards_v3'), SEQ = process.env.SEQ_DIR || path.join(ROOT, 'seq_v3'), COVER = path.join(ROOT, 'cover');
for (const d of [CARDS, SEQ, COVER]) fs.mkdirSync(d, { recursive: true });

// Title overlays: white (over footage, F0-F194) and ink (over the paper after the F195 drop, F195-F209).
await shot(pg, page(headline(TITLE, { color: C.white, shadow: true }), 'transparent'), path.join(CARDS, 'title_chasing-greatness_italic_WHITE_overlay.png'), true);
await shot(pg, page(headline(TITLE, { color: C.ink }), 'transparent'), path.join(CARDS, 'title_chasing-greatness_italic_INK_overlay.png'), true);
await shot(pg, page(headline(CHASE(560), { color: C.ink, weight: 560 }), C.paperBg), path.join(CARDS, 'chase-your-own-greatness_A_F210-224.png'));
await shot(pg, page(headline(CHASE(900), { color: C.ink, weight: 560 }), C.paperBg), path.join(CARDS, 'chase-your-own-greatness_B_F225-284_own-heavy.png'));
await shot(pg, frame(359), path.join(CARDS, 'endcard_LIGHT_final_F359.png'));
// Dark variant of the end card (same layout, paper figure on ink), kept as a file, not used in the v2 cut.
await shot(pg, page(mark(MARK_BOX.x, MARK_BOX.y, MARK_BOX.s, 1, '#F2EFFA') + lockup(1, 1, '#F2EFFA', '#9A97A3') +
  `<div class="url" style="top:${URL_Y}px;color:#F2EFFA">www.alt-ego.org</div>`, '#06070b'), path.join(CARDS, 'endcard_DARK_final.png'));
for (let f = 210; f <= 359; f++) await shot(pg, frame(f), path.join(SEQ, `f${String(f).padStart(4, '0')}.png`));
// Cover: graded freeze, lightly darkened so the white italic holds at grid size, title dead centre.
await shot(pg, page(`<img src="${FREEZE}" style="position:absolute;inset:0;width:${W}px;height:${H}px">
  <div style="position:absolute;inset:0;background:rgba(11,10,18,${process.env.COVER_DIM ?? '.30'})"></div>${headline(TITLE, { color: C.white, shadow: true })}`, C.paperBg),
  path.join(COVER, process.env.COVER_NAME || 'cover_F180_freeze_chasing-greatness_REAL_v3.png'));
fs.rmSync(path.join(HERE, '_render_v3.html'), { force: true });
await browser.close();
console.log('v2 cards, seq_v2 F210-F359, cover written');
