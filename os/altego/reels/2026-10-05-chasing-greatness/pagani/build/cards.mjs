// Chasing Greatness: text cards, leap, end card and cover, rendered on-box from the LIVE brand files.
// Run:  node os/altego/reels/2026-10-05-chasing-greatness/pagani/build/cards.mjs
// Reads Alt.-Ego-/assets/brand (logo-mark.svg, logo-tagline.svg, Michroma + Inter Tight in source/).
// Never redraws the logo: the SVG paths are inlined verbatim and only recoloured via currentColor.
// Timing = midas/beat-sheet.md (30fps). Writes cards/*.png and seq/fNNNN.png for F210-F359.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.dirname(HERE);
const ALTEGO = process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/Alt.-Ego-';
const BRAND = path.join(ALTEGO, 'assets/brand');
const { chromium } = createRequire(path.join(ALTEGO, 'server/package.json'))('playwright');

const C = { bg: '#06070b', paper: '#F2EFFA', violet: '#9D7FFF', cyan: '#6FE2FF', gold: '#E8B84B' };
const W = 1080, H = 1920;
const FONT = pathToFileURL(path.join(BRAND, 'source')).href;

function load(name) {
  const s = fs.readFileSync(path.join(BRAND, name), 'utf8');
  return { vb: s.match(/viewBox="([^"]+)"/)[1],
           inner: s.replace(/^[\s\S]*?<svg[^>]*>/, '').replace(/<\/svg>\s*$/, '').replace(/<title>[\s\S]*?<\/title>/, '') };
}
const MARK = load('logo-mark.svg');      // 0 0 100 100
const LOCK = load('logo-tagline.svg');   // 0 0 205.4 218 ; path1 = mark (translate 27.71 6, scale 1.5)

// ---- layout (all inside the IG safe zone: x 0-930, y 250-1520) ----
const LOCK_W = 520, K = LOCK_W / 205.4, LOCK_H = 218 * K;
const LOCK_X = (W - LOCK_W) / 2, LOCK_Y = 560;             // lockup spans y 560-1112
const MARK_BOX = { x: LOCK_X + 27.71 * K, y: LOCK_Y + 6 * K, s: 150 * K };
const URL_Y = 1200;                                         // baseline area, well above 1520
const TITLE_MAXW = 720;                                     // midas: max 760, centred x540 y960

// The athlete still the figure morphs out of. Default = stock fallback freeze; Kenneth's cut: FREEZE_STILL=<his F180 frame>.
const FREEZE = pathToFileURL(process.env.FREEZE_STILL || path.join(ROOT, 'frames/sprint/hold_12.png')).href;
const ease = t => 1 - Math.pow(1 - Math.min(Math.max(t, 0), 1), 3);
const clamp01 = t => Math.min(Math.max(t, 0), 1);

const CSS = `
@font-face{font-family:'Michroma';src:url('${FONT}/Michroma-Regular.ttf')}
@font-face{font-family:'Inter Tight';font-weight:400;src:url('${FONT}/InterTight-400.ttf')}
@font-face{font-family:'Inter Tight';font-weight:500;src:url('${FONT}/InterTight-500.ttf')}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:${W}px;height:${H}px;overflow:hidden}
.stage{position:relative;width:${W}px;height:${H}px}
.h{position:absolute;left:0;right:0;text-align:center;font-family:'Michroma',sans-serif;color:${C.paper};
   letter-spacing:.06em;line-height:1.30;white-space:nowrap}
.h span{display:inline-block}
.url{position:absolute;left:0;right:0;text-align:center;font-family:'Inter Tight',sans-serif;font-weight:400;
     font-size:34px;letter-spacing:.14em;color:${C.paper}}
.glow{position:absolute;inset:0;background:radial-gradient(38% 24% at 50% 33%,rgba(157,127,255,.30),rgba(111,226,255,.08) 60%,transparent 80%)}
`;

// Fit a 2-line Michroma headline so its widest line = TITLE_MAXW, centred on (540, cy).
function headline(lines, cy, { ownColor = C.paper, opacity = 1 } = {}) {
  const html = lines.map(l => `<div>${l.replace('OWN', `<span class="own" style="color:${ownColor}">OWN</span>`)}</div>`).join('');
  return `<div class="h" data-fit="${TITLE_MAXW}" data-cy="${cy}" style="opacity:${opacity}">${html}</div>`;
}
const FIT_JS = `for (const el of document.querySelectorAll('[data-fit]')) {
  let fs = 200; el.style.fontSize = fs + 'px';
  const widest = () => Math.max(...[...el.children].map(c => { const r = document.createRange(); r.selectNodeContents(c); return r.getBoundingClientRect().width; }));
  fs = fs * (+el.dataset.fit) / widest(); el.style.fontSize = fs + 'px';
  el.style.top = (+el.dataset.cy - el.getBoundingClientRect().height / 2) + 'px'; }`;

const lockup = (o = 1, scale = 1, showMark = true) =>
  `<div style="position:absolute;left:${LOCK_X}px;top:${LOCK_Y}px;width:${LOCK_W}px;height:${LOCK_H}px;opacity:${o};
     transform:scale(${scale});transform-origin:50% 30%">
   <style>.lk path:nth-of-type(1){${showMark ? '' : 'display:none'}} .lk path:nth-of-type(3){fill:${C.gold};fill-opacity:1}</style>
   <svg class="lk" viewBox="${LOCK.vb}" style="width:100%;height:100%;display:block;color:${C.paper}">${LOCK.inner}</svg></div>`;
const mark = (x, y, s, o = 1) =>
  `<svg viewBox="${MARK.vb}" style="position:absolute;left:${x}px;top:${y}px;width:${s}px;height:${s}px;opacity:${o};color:${C.paper}">${MARK.inner}</svg>`;

const page = (body, bg) => `<!doctype html><html><head><meta charset="utf-8"><style>${CSS}body{background:${bg}}</style></head>
<body><div class="stage">${body}</div><script>Promise.all([document.fonts.load("40px Michroma"),document.fonts.load("400 34px 'Inter Tight'")]).then(()=>document.fonts.ready).then(()=>{${FIT_JS};document.body.dataset.ready=1})</script></body></html>`;

// ---- the cards section, frame by frame (F210-F359) ----
function frame(f) {
  let body = '';
  if (f >= 210 && f <= 290) {                       // CHASE YOUR OWN GREATNESS
    const own = f >= 225 ? C.violet : C.paper;       // OWN goes violet one beat later
    const o = f <= 284 ? 1 : 1 - clamp01((f - 284) / 6);   // clears F285-F290
    body += headline(['CHASE YOUR OWN', 'GREATNESS'], 960, { ownColor: own, opacity: o });
  }
  if (f >= 285 && f <= 299) {                       // frozen sprinter -> brand figure (Kenneth 2026-10-05: no leap shot)
    // The freeze still returns under the clearing text, pushes in, and dissolves while the mark
    // resolves out of the athlete's body and travels into its end-card position by F299.
    const si = clamp01((f - 285) / 3) * (1 - clamp01((f - 291) / 6));     // still: in F285-288, out F291-297
    const z = 1 + 0.08 * ease((f - 285) / 14);
    body += `<img src="${FREEZE}" style="position:absolute;inset:0;width:${W}px;height:${H}px;opacity:${si};
      transform:scale(${z});transform-origin:50% 55%">`;
    const t = ease((f - 289) / 10);                                         // mark: F289-F299
    const mo = clamp01((f - 289) / 6);
    const s0 = 860, x0 = (W - s0) / 2, y0 = 1010 - s0 / 2;                  // body-sized, over the athlete
    const s = s0 + (MARK_BOX.s - s0) * t, x = x0 + (MARK_BOX.x - x0) * t, y = y0 + (MARK_BOX.y - y0) * t;
    if (mo > 0) body += mark(x, y, s, mo);
  }
  if (f >= 300) {                                   // end card: lockup settles by F310, URL from F315
    const t = ease((f - 300) / 10);
    body += `<div class="glow" style="opacity:${t}"></div>`;
    body += mark(MARK_BOX.x, MARK_BOX.y, MARK_BOX.s);              // continuity from the leap
    body += lockup(t, 1.03 - 0.03 * t, false);                     // wordmark + gold tagline settle in
    const u = clamp01((f - 315) / 8) * 0.8;
    body += `<div class="url" style="top:${URL_Y}px;opacity:${u}">www.alt-ego.org</div>`;
  }
  return page(body, C.bg);
}

async function shot(pg, html, out, transparent = false) {
  // setContent runs on about:blank, which cannot load file:// fonts or images, so go through a file.
  const tmp = path.join(HERE, '_render.html');
  fs.writeFileSync(tmp, html);
  await pg.goto(pathToFileURL(tmp).href, { waitUntil: 'load' });
  await pg.waitForSelector('body[data-ready]');
  const ok = await pg.evaluate(() => document.fonts.check("40px Michroma") && [...document.images].every(i => i.naturalWidth > 0));
  if (!ok) throw new Error(`font or image failed to load for ${out}`);
  await pg.screenshot({ path: out, omitBackground: transparent, clip: { x: 0, y: 0, width: W, height: H } });
}

const browser = await chromium.launch();
const pg = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
// VARIANT=real: only re-render what depends on the freeze still (morph frames F285-F299 + cover) into
// seq_real/ and cover/..._REAL.png, so the stock fallback's files are never overwritten.
const REAL = process.env.VARIANT === 'real';
const CARDS = path.join(ROOT, 'cards'), SEQ = path.join(ROOT, REAL ? 'seq_real' : 'seq'), COVER = path.join(ROOT, 'cover');
for (const d of [CARDS, SEQ, COVER]) fs.mkdirSync(d, { recursive: true });
if (REAL) {
  for (let f = 285; f <= 299; f++) await shot(pg, frame(f), path.join(SEQ, `f${String(f).padStart(4, '0')}.png`));
  await shot(pg, page(`<img src="${FREEZE}" style="position:absolute;inset:0;width:${W}px;height:${H}px">
    <div style="position:absolute;inset:0;background:rgba(6,7,11,.40)"></div>${headline(['CHASING', 'GREATNESS'], 960)}`, C.bg),
    path.join(COVER, 'cover_F180_freeze_chasing-greatness_REAL.png'));
  await browser.close();
  console.log('real variant: seq_real F285-F299 + REAL cover written');
  process.exit(0);
}

// 1. CHASING GREATNESS overlay (transparent) + a preview on ink
await shot(pg, page(headline(['CHASING', 'GREATNESS'], 960), 'transparent'), path.join(CARDS, 'title_chasing-greatness_overlay.png'), true);
await shot(pg, page(headline(['CHASING', 'GREATNESS'], 960), C.bg), path.join(CARDS, 'title_chasing-greatness_on-bg_preview.png'));
// 2. CHASE YOUR OWN GREATNESS: state A (F210-224, all paper) and B (F225+, OWN violet); opaque + transparent
for (const [tag, own] of [['A_F210-224_all-white', C.paper], ['B_F225-284_own-violet', C.violet]]) {
  await shot(pg, page(headline(['CHASE YOUR OWN', 'GREATNESS'], 960, { ownColor: own }), C.bg), path.join(CARDS, `chase-your-own-greatness_${tag}.png`));
  await shot(pg, page(headline(['CHASE YOUR OWN', 'GREATNESS'], 960, { ownColor: own }), 'transparent'), path.join(CARDS, `chase-your-own-greatness_${tag}_overlay.png`), true);
}
// 3. End card final state (the frame it holds on)
await shot(pg, frame(359), path.join(CARDS, 'endcard_final_F359.png'));
// 4. Every frame F210-F359 for the cards section
for (let f = 210; f <= 359; f++) await shot(pg, frame(f), path.join(SEQ, `f${String(f).padStart(4, '0')}.png`));
// 5. Cover: freeze still (sprint hold 12), athlete darkened ~40% under the title, title inside the 1080x1440 box
const still = pathToFileURL(path.join(ROOT, 'frames/sprint/hold_12.png')).href;
await shot(pg, page(`<img src="${still}" style="position:absolute;inset:0;width:${W}px;height:${H}px">
  <div style="position:absolute;inset:0;background:rgba(6,7,11,.40)"></div>${headline(['CHASING', 'GREATNESS'], 960)}`, C.bg),
  path.join(COVER, 'cover_F180_freeze_chasing-greatness.png'));
await browser.close();
console.log('cards, seq F210-F359 and cover written');
