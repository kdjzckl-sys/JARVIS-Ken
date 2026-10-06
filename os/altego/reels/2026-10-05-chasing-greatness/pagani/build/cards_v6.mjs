// Chasing Greatness v6 cards (Kenneth 2026-10-06): v5 timing, new type.
//  * "Chasing Greatness" title in a cursive script (default Dancing Script 700; TITLE_FONT=Yellowtail|Kaushan|Instrument).
//  * Every card before the logo ("Chase / your own / greatness") + "LINK IN BIO" in Michroma, the brand wordmark face.
//  F180-F209 drawn over the v5 picture frames (PIC_DIR); F210 "CHASE / GREATNESS"; F225+ "YOUR OWN" pops in between.
// Run:  FREEZE_STILL=<abs png of v5 F209> node .../pagani/build/cards_v6.mjs
// Writes cards_v6/title_script_WHITE_overlay.png, cards_v6/cover_*.png, seq_v6/f0180..f0359.png (opaque).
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
const SCRIPTS = { Dancing: ['DancingScript%5Bwght%5D.ttf', 700], Yellowtail: ['Yellowtail-Regular.ttf', 400],
                  Kaushan: ['KaushanScript-Regular.ttf', 400], Instrument: ['InstrumentSerif-Italic.ttf', 400] };
const TF = process.env.TITLE_FONT || 'Dancing';
const [SCRIPT_FILE, SCRIPT_W] = SCRIPTS[TF];
const SCRIPT = pathToFileURL(path.join(HERE, 'fonts')).href + '/' + SCRIPT_FILE;
const TSTYLE = `font-family:'Script';font-style:normal;font-weight:${SCRIPT_W};letter-spacing:0;line-height:1.0;`;
const MSTYLE = `font-family:'Mi';font-style:normal;font-weight:400;letter-spacing:0.06em;text-transform:uppercase;`;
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
@font-face{font-family:'Script';src:url('${SCRIPT}')}
@font-face{font-family:'Mi';src:url('${FONT}/Michroma-Regular.ttf')}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:${W}px;height:${H}px;overflow:hidden}
.stage{position:relative;width:${W}px;height:${H}px}
.pm{transform-origin:50% 55%}
.h{position:absolute;left:0;right:0;text-align:center;font-family:'ITI',sans-serif;font-style:italic;
   letter-spacing:-0.02em;line-height:1.02;white-space:nowrap}
.url{position:absolute;left:0;right:0;text-align:center;font-family:'ITI',sans-serif;font-style:italic;font-weight:650;
     font-size:60px;letter-spacing:0.0em}
.tag{position:absolute;left:0;right:0;text-align:center;font-family:'Inter Tight',sans-serif;font-weight:500;
     font-size:40px;letter-spacing:0.30em;text-indent:0.30em}
`;

// Lines fitted so the widest = maxw, block centred on (540, 960): dead centre on both axes.
function headline(lines, { color, weight = 640, shadow = false, opacity = 1, maxw = MAXW, extra = '' } = {}) {
  const html = lines.map(l => `<div>${l}</div>`).join('');
  const sh = shadow ? 'text-shadow:0 3px 36px rgba(0,0,0,.50),0 1px 6px rgba(0,0,0,.40);' : '';
  return `<div class="h" data-fit="${maxw}" style="color:${color};font-weight:${weight};opacity:${opacity};${sh}${extra}">${html}</div>`;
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
<body><div class="stage">${body}</div><script>Promise.all([document.fonts.load("italic 640 40px ITI"),document.fonts.load("500 30px 'Inter Tight'"),document.fonts.load("40px Script"),document.fonts.load("40px Mi")]).then(()=>document.fonts.ready).then(()=>{${FIT_JS};${POP_JS};document.body.dataset.ready=1})</script></body></html>`;

const TITLE = ['Chasing', 'Greatness'];
// "own" carries the accent by weight only: regular weight F210-F224, heavy from F225 (one beat later).
const CHASE = own => ['Chase', `your <span style="font-weight:${own}">own</span>`, 'greatness'];


// Pop card: lines laid out from the FINAL three-line fit, so "Chase greatness" and the full line share one size.
// p = slide-apart progress, s = pop progress (back-out overshoot), mo = middle-line opacity.
const backOut = t => { const c1 = 2.0, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); };
function popCard(p, s, mo, o) {
  const pe = ease(p), sc = 0.5 + 0.5 * backOut(s);
  return `<div class="pop" data-p="${pe}" style="opacity:${o}">
    <div class="h pl" style="${MSTYLE}color:${C.ink}">Chase</div>
    <div class="h pl pm" style="${MSTYLE}color:${C.ink};opacity:${mo};transform:scale(${sc})">Your own</div>
    <div class="h pl" style="${MSTYLE}color:${C.ink}">Greatness</div></div>`;
}
const POP_JS = `for (const el of document.querySelectorAll('.pop')) {
  const ls = [...el.children]; for (const l of ls) l.style.fontSize = '200px';
  const widest = Math.max(...ls.map(c => { const r = document.createRange(); r.selectNodeContents(c); return r.getBoundingClientRect().width; }));
  const fs = 200 * ${MAXW} / widest, lh = fs * 1.55, p = +el.dataset.p;
  const ys = [960 - lh / 2 - p * lh / 2, 960, 960 + lh / 2 + p * lh / 2];
  ls.forEach((l, i) => { l.style.fontSize = fs + 'px'; l.style.top = (ys[i] - l.getBoundingClientRect().height / 2) + 'px'; }); }`;

// F180-F209 overlay: paper alpha + title that turns white -> ink with it.
const smooth = t => { t = clamp01(t); return t * t * (3 - 2 * t); };
const PIC_DIR = process.env.PIC_DIR || path.join(ROOT, 'v5/frames');
function handoff(f) {
  const bg = pathToFileURL(path.join(PIC_DIR, `f${String(f).padStart(4, '0')}.png`)).href;
  const a = smooth((f - 182) / 25);                       // paper: 0 at F182 -> 1 at F207
  const c = smooth((a - 0.3) / 0.4);                       // title colour flips through the middle of the dissolve
  const mix = (x, y) => Math.round(x + (y - x) * c);
  const col = `rgb(${mix(255, 11)},${mix(255, 10)},${mix(255, 18)})`;
  const sh = (1 - c) * 0.5;
  return `<img src="${bg}" style="position:absolute;inset:0;width:${W}px;height:${H}px">` +
    `<div style="position:absolute;inset:0;background:${C.paperBg};opacity:${a}"></div>` +
    `<div class="h" data-fit="${MAXW}" style="${TSTYLE}color:${col};text-shadow:0 3px 36px rgba(0,0,0,${sh}),0 1px 6px rgba(0,0,0,${sh * 0.8})"><div>Chasing</div><div>Greatness</div></div>`;
}

function frame(f) {
  let body = '';
  if (f >= 210 && f <= 290) {
    const o = f <= 284 ? 1 : 1 - clamp01((f - 284) / 6);
    body += popCard(clamp01((f - 225) / 7), clamp01((f - 226) / 8), clamp01((f - 226) / 3), o);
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
    body += `<div class="url" style="top:${URL_Y}px;opacity:${u};color:${C.ink};${MSTYLE}font-size:30px;letter-spacing:0.28em;text-indent:0.28em">Link in bio</div>`;
  }
  return page(body, C.paperBg);
}

async function shot(pg, html, out, transparent = false) {
  const tmp = path.join(HERE, '_render_v6.html');
  fs.writeFileSync(tmp, html);
  await pg.goto(pathToFileURL(tmp).href, { waitUntil: 'load' });
  await pg.waitForSelector('body[data-ready]');
  const ok = await pg.evaluate(() => document.fonts.check("40px Script") && document.fonts.check("40px Mi") && [...document.images].every(i => i.naturalWidth > 0));
  if (!ok) throw new Error(`font or image failed to load for ${out}`);
  await pg.screenshot({ path: out, omitBackground: transparent, clip: { x: 0, y: 0, width: W, height: H } });
}

const browser = await chromium.launch();
const pg = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
const CARDS = path.join(ROOT, 'cards_v6'), SEQ = path.join(ROOT, 'seq_v6');
for (const d of [CARDS, SEQ]) fs.mkdirSync(d, { recursive: true });
const TITLE_EXTRA = { extra: TSTYLE };
await shot(pg, page(headline(TITLE, { color: C.white, shadow: true, ...TITLE_EXTRA }), 'transparent'), path.join(CARDS, `title_script-${TF}_WHITE_overlay.png`), true);
const COVER_BG = pathToFileURL(path.join(PIC_DIR, 'f0180.png')).href;
await shot(pg, page(`<img src="${COVER_BG}" style="position:absolute;inset:0;width:${W}px;height:${H}px">
  <div style="position:absolute;inset:0;background:rgba(11,10,18,.30)"></div>${headline(TITLE, { color: C.white, shadow: true, ...TITLE_EXTRA })}`, C.paperBg),
  path.join(CARDS, `cover_F180_chasing-greatness_script-${TF}.png`));
for (let f = 180; f <= 209; f++) await shot(pg, page(handoff(f), C.paperBg), path.join(SEQ, `f${String(f).padStart(4, '0')}.png`));
for (let f = 210; f <= 359; f++) await shot(pg, frame(f), path.join(SEQ, `f${String(f).padStart(4, '0')}.png`));
for (const f of [195, 210, 230, 240, 359]) fs.copyFileSync(path.join(SEQ, `f${String(f).padStart(4, '0')}.png`), path.join(CARDS, `F${f}.png`));
fs.rmSync(path.join(HERE, '_render_v6.html'), { force: true });
await browser.close();
console.log(`v6 (${TF}): seq_v6 F180-F359 + cards_v6 title/cover/stills`);
