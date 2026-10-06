// Alt. Ego wordmark font lab v2: a deliberately DIVERSE field (10 genres). v1's 30 even sans converged at +0.30em caps; Kenneth: 'they all look identical'.
// Measure ~30 free (OFL) typefaces against the leap mark, rank, render finalists.
// Run: node os/altego/brand-lab/font-lab/lab2.mjs
// Deterministic pixel measurements in headless Chromium. No model calls. Taste is Kenneth's; this narrows the field.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ALTEGO = process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/Alt.-Ego-';
const { chromium } = createRequire(path.join(ALTEGO, 'server/package.json'))('playwright');
const OUT = path.join(HERE, 'out2');
fs.mkdirSync(OUT, { recursive: true });

// [family, weights available, style tag]
const FONTS = [ // [family, weights, genre, tracking em]
  ['Inter Tight', [500], 'baseline', 0.30],
  ['Bebas Neue', [400], 'condensed display', 0.14], ['Anton', [400], 'condensed display', 0.12], ['Big Shoulders Display', [500, 600, 700, 800], 'condensed display', 0.16], ['Oswald', [400, 500, 600], 'condensed display', 0.16],
  ['Syncopate', [400, 700], 'extended', 0.14], ['Michroma', [400], 'extended', 0.14], ['Krona One', [400], 'extended', 0.12], ['Unbounded', [500, 700, 800], 'extended', 0.10],
  ['Playfair Display', [500, 600, 700, 800], 'didone', 0.18], ['DM Serif Display', [400], 'didone', 0.16], ['Abril Fatface', [400], 'didone', 0.12], ['Gloock', [400], 'didone', 0.16],
  ['Cinzel', [500, 600, 700, 800], 'inscriptional', 0.22], ['Marcellus SC', [400], 'inscriptional', 0.22], ['Forum', [400], 'inscriptional', 0.24],
  ['Zilla Slab', [500, 600, 700], 'slab', 0.18], ['Arvo', [400, 700], 'slab', 0.18], ['Roboto Slab', [500, 600, 700, 800], 'slab', 0.18],
  ['Orbitron', [500, 600, 700, 800], 'techno', 0.16], ['Audiowide', [400], 'techno', 0.14], ['Chakra Petch', [500, 600, 700], 'techno', 0.20], ['Saira Stencil One', [400], 'techno', 0.16],
  ['Archivo Black', [400], 'heavy grotesk', 0.14], ['Bricolage Grotesque', [500, 600, 700, 800], 'heavy grotesk', 0.16], ['Familjen Grotesk', [500, 600, 700], 'heavy grotesk', 0.18],
  ['Rubik Mono One', [400], 'brutalist', 0.10], ['Dela Gothic One', [400], 'brutalist', 0.10], ['Righteous', [400], 'brutalist', 0.16],
  ['Space Mono', [400, 700], 'mono', 0.14], ['JetBrains Mono', [500, 600, 700, 800], 'mono', 0.12],
  ['Instrument Serif', [400], 'editorial serif', 0.20], ['Young Serif', [400], 'editorial serif', 0.18], ['Fraunces', [600, 700, 800, 900], 'editorial serif', 0.16],
];
const cssUrl = 'https://fonts.googleapis.com/css2?' + FONTS.map(([f, w]) =>
  'family=' + f.replace(/ /g, '+') + (w.length > 1 || w[0] !== 400 ? ':wght@' + w.join(';') : '')).join('&') + '&display=block';

const markSvg = fs.readFileSync(path.join(HERE, '../figure-lab/out/svg/h8.svg'), 'utf8')
  .replace(/<title>[\s\S]*?<\/title>/, '').replace('<svg ', '<svg style="color:#F2EFFA;display:block;height:100%;width:auto" ');

// Lockup geometry taken from the current stacked lockup: wordmark cap = 0.19 x mark height, tagline cap = 0.07.
const CAP_RATIO = 0.19, TAG_RATIO = 0.07, TRACK = 0.30, TAG_TRACK = 0.42;
const TARGET_STROKE = 0.13; // stem / cap height. ~0.10 regular, ~0.12-0.14 medium. Medium caps hold at small sizes without fighting the mark.

const head = `<link rel="stylesheet" href="${cssUrl}">`;
const PAGE = `<!doctype html><html><head><meta charset="utf-8">${head}</head><body></body></html>`;

const browser = await chromium.launch();
const page = await browser.newPage();
fs.writeFileSync(path.join(OUT, '_m.html'), PAGE);
await page.goto(pathToFileURL(path.join(OUT, '_m.html')).href);
await page.waitForLoadState('networkidle');

const results = await page.evaluate(async ({ FONTS, TARGET_STROKE, TRACK }) => {
  for (const [f, ws] of FONTS) for (const w of ws) await document.fonts.load(`${w} 100px "${f}"`);
  await document.fonts.ready;
  const cv = document.createElement('canvas'); const ctx = cv.getContext('2d', { willReadFrequently: true });

  function render(text, font, sizePx, trackEm = 0, W = null, H = null) {
    ctx.font = font.replace('SIZE', sizePx + 'px'); ctx.letterSpacing = (trackEm * sizePx) + 'px';
    const m = ctx.measureText(text);
    cv.width = W || Math.ceil(m.width + sizePx); cv.height = H || Math.ceil(sizePx * 1.6);
    ctx.font = font.replace('SIZE', sizePx + 'px'); ctx.letterSpacing = (trackEm * sizePx) + 'px';
    ctx.clearRect(0, 0, cv.width, cv.height); ctx.fillStyle = '#000'; ctx.textBaseline = 'alphabetic';
    ctx.fillText(text, sizePx * 0.3, Math.round(sizePx * 1.2));
    const d = ctx.getImageData(0, 0, cv.width, cv.height).data; const a = new Float32Array(cv.width * cv.height);
    for (let i = 0; i < a.length; i++) a[i] = d[i * 4 + 3] / 255;
    return { a, w: cv.width, h: cv.height };
  }
  const capOf = (fam, wt) => { ctx.font = `${wt} 100px "${fam}"`; return ctx.measureText('H').actualBoundingBoxAscent / 100; };
  function stroke(fam, wt, capPx = 200) {
    const fs_ = capPx / capOf(fam, wt); const { a, w, h } = render('ALTEGO', `${wt} SIZE "${fam}"`, fs_, 0.3);
    let area = 0, per = 0;
    for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) { const i = y * w + x; if (a[i] > .5) { area++; if (a[i - 1] <= .5 || a[i + 1] <= .5 || a[i - w] <= .5 || a[i + w] <= .5) per++; } }
    return (area / (per / 2)) / capPx;
  }
  function crisp(fam, wt, capPx, tr = TRACK) {
    const { a } = render('ALT. EGO', `${wt} SIZE "${fam}"`, capPx / capOf(fam, wt), tr);
    let tot = 0, hi = 0; for (const v of a) { tot += v; if (v >= .6) hi += v; } return hi / tot;
  }
  function bboxNorm(ch, font, N = 64) {
    const { a, w, h } = render(ch, font, 160);
    let x0 = w, x1 = 0, y0 = h, y1 = 0;
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (a[y * w + x] > .5) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
    const out = new Uint8Array(N * N); const bw = x1 - x0 + 1, bh = y1 - y0 + 1;
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const sx = x0 + Math.floor(i * bw / N), sy = y0 + Math.floor(j * bh / N); out[j * N + i] = a[sy * w + sx] > .5 ? 1 : 0; }
    return out;
  }
  const iou = (p, q) => { let I = 0, U = 0; for (let i = 0; i < p.length; i++) { I += p[i] & q[i]; U += p[i] | q[i]; } return I / U; };
  function goDistinct(fam, wt, capPx = 9) {
    const fs_ = capPx / capOf(fam, wt);
    const G = render('G', `${wt} SIZE "${fam}"`, fs_, 0, 40, 30).a, O = render('O', `${wt} SIZE "${fam}"`, fs_, 0, 40, 30).a;
    let d = 0, s = 0; for (let i = 0; i < G.length; i++) { d += Math.abs(G[i] - O[i]); s += Math.max(G[i], O[i]); } return d / s;
  }
  function rhythm(fam, wt, TRACK) {
    const capPx = 200, fs_ = capPx / capOf(fam, wt); const cvs = [];
    for (const word of ['ALT', 'EGO']) {
      const { a, w, h } = render(word, `${wt} SIZE "${fam}"`, fs_, TRACK);
      const col = []; for (let x = 0; x < w; x++) { let s = 0; for (let y = 0; y < h; y++) s += a[y * w + x] > .5; col.push(s > 0); }
      const runs = []; let st = -1; col.forEach((c, x) => { if (c && st < 0) st = x; if (!c && st >= 0) { runs.push([st, x - 1]); st = -1; } });
      for (let k = 0; k + 1 < runs.length; k++) {
        let tot = 0, n = 0;
        for (let y = 0; y < h; y++) {
          let r = -1, l = -1;
          for (let x = runs[k][1]; x >= runs[k][0]; x--) if (a[y * w + x] > .5) { r = x; break; }
          for (let x = runs[k + 1][0]; x <= runs[k + 1][1]; x++) if (a[y * w + x] > .5) { l = x; break; }
          if (r >= 0 && l >= 0) { tot += l - r; n++; }
        }
        if (n) cvs.push(tot / n);
      }
    }
    const m = cvs.reduce((p, c) => p + c, 0) / cvs.length; const sd = Math.sqrt(cvs.reduce((p, c) => p + (c - m) ** 2, 0) / cvs.length);
    return { cv: sd / m, pairs: cvs.length };
  }
  function contrast(fam, wt) {
    const capPx = 200, { a, w, h } = render('O', `${wt} SIZE "${fam}"`, capPx / capOf(fam, wt));
    let x0 = w, x1 = 0, y0 = h, y1 = 0;
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (a[y * w + x] > .5) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
    const my = Math.round((y0 + y1) / 2), mx = Math.round((x0 + x1) / 2); let side = 0, top = 0;
    for (let x = x0; x < w && a[my * w + x] > .5; x++) side++; for (let y = y0; y < h && a[y * w + mx] > .5; y++) top++;
    return side / Math.max(top, 1);
  }
  const LET = ['A', 'L', 'T', 'E', 'G', 'O'];
  const ref = {
    inter: LET.map(c => bboxNorm(c, '500 SIZE "Inter Tight"')),
    arial: LET.map(c => bboxNorm(c, '400 SIZE Arial')),
  };
  const out = [];
  for (const [fam, ws, tag, tr] of FONTS) {
    const loaded = document.fonts.check(`${ws[0]} 20px "${fam}"`);
    const per = ws.map(wt => ({ wt, s: stroke(fam, wt) }));
    const best = per.reduce((p, c) => Math.abs(c.s - TARGET_STROKE) < Math.abs(p.s - TARGET_STROKE) ? c : p);
    const wt = best.wt; // baseline = the weight that ships, not the matcher's pick
    const mine = LET.map(c => bboxNorm(c, `${wt} SIZE "${fam}"`));
    const simI = mine.reduce((p, g, i) => p + iou(g, ref.inter[i]), 0) / LET.length;
    const simA = mine.reduce((p, g, i) => p + iou(g, ref.arial[i]), 0) / LET.length;
    out.push({
      family: fam, style: tag, loaded, weight: wt, capRatio: capOf(fam, wt),
      stroke: per.find(p => p.wt === wt).s, weightFit: 1 - Math.min(1, Math.abs(per.find(p => p.wt === wt).s - TARGET_STROKE) / TARGET_STROKE),
      crispWord: crisp(fam, wt, 9, tr), track: tr, mine, crispTag: crisp(fam, Math.min(...ws.filter(x => x >= 400).concat(ws)), 6, 0.42),
      goDistinct: goDistinct(fam, wt), rhythmCV: rhythm(fam, wt, tr).cv, contrast: contrast(fam, wt),
      simInter: simI, simArial: simA, ownability: fam === 'Inter Tight' ? 0 : 1 - Math.max(simI, simA),
      strokeByWeight: per,
    });
  }
  // distinctness: mean glyph IoU to nearest other font in the field (lower IoU = more its own look)
  for (const r of out) { let best = 0; for (const q of out) if (q !== r) { const v = r.mine.reduce((p, g, i) => p + iou(g, q.mine[i]), 0) / LET.length; if (v > best) best = v; } r.nearest = best; }
  out.forEach(r => { r.distinct = 1 - Math.max(r.simInter, r.nearest * 0.85); delete r.mine; });
  return out;
}, { FONTS, TARGET_STROKE, TRACK });

// ---- score: min-max normalise each metric across the field, weighted sum ----
const W = { crisp: 0.25, rhythm: 0.15, distinct: 0.35, go: 0.15, weightFit: 0.10 };
const norm = (k, invert = false) => { const v = results.map(r => r[k]); const lo = Math.min(...v), hi = Math.max(...v);
  results.forEach(r => { const n = hi === lo ? 1 : (r[k] - lo) / (hi - lo); r['n_' + k] = invert ? 1 - n : n; }); };
results.forEach(r => { r.crisp = 0.7 * r.crispWord + 0.3 * r.crispTag; });
norm('crisp'); norm('rhythmCV', true); norm('distinct'); norm('goDistinct'); norm('weightFit');
const q25 = (k) => { const v = results.map(r => r[k]).sort((a, b) => a - b); return v[Math.floor(v.length * 0.25)]; };
const TAG_FLOOR = q25('crispTag');
results.forEach(r => {
  r.score = 100 * (W.crisp * r.n_crisp + W.rhythm * r.n_rhythmCV + W.distinct * r.n_distinct + W.go * r.n_goDistinct + W.weightFit * r.n_weightFit);
  r.flags = [];
  if (r.contrast > 1.6) r.flags.push('high stroke contrast: hairlines thin out under 32px');
  if (r.crispTag <= TAG_FLOOR) r.flags.push('tagline smears at 6px cap (bottom quartile)');
  if (r.goDistinct < 0.12) r.flags.push('G and O close at small size');
  if (r.weightFit < 0.6) r.flags.push('no weight near medium (only ' + r.strokeByWeight.map(s => s.wt).join('/') + ')');
  if (!r.loaded) r.flags.push('FONT DID NOT LOAD: metrics invalid');
  // The wordmark cap is ~9px in the 160px minimum lockup: hairlines that vanish there are a defect, not a style.
  r.rawScore = r.score;
  if (r.contrast > 1.6) r.score *= 0.7;
  if (r.flags.some(f => f.startsWith('tagline'))) r.score *= 0.9;
  if (r.weightFit < 0.6) r.score *= 0.85;
});
results.sort((a, b) => b.score - a.score);
fs.writeFileSync(path.join(OUT, 'results.json'), JSON.stringify(results, null, 1));

// ---- renders ----
const lockup = (r, { markH = 150, bg = '#0B0A12', track = r.track } = {}) => {
  const fsW = (CAP_RATIO * markH) / r.capRatio, fsT = (TAG_RATIO * markH) / r.capRatio;
  return `<div style="background:${bg};display:flex;flex-direction:column;align-items:center;justify-content:center;padding:${markH * 0.28}px ${markH * 0.2}px">
    <div style="height:${markH}px">${markSvg}</div>
    <div style="margin-top:${markH * 0.16}px;font-family:'${r.family}';font-weight:${r.weight};font-size:${fsW}px;letter-spacing:${track}em;margin-right:-${track}em;color:#F2EFFA;line-height:1;white-space:nowrap">ALT. EGO</div>
    <div style="margin-top:${markH * 0.07}px;font-family:'${r.family}';font-weight:${Math.max(400, Math.min(r.weight, 500))};font-size:${fsT}px;letter-spacing:${TAG_TRACK}em;margin-right:-${TAG_TRACK}em;color:#E8B84B;line-height:1;white-space:nowrap">CHASING GREATNESS</div></div>`;
};
const horiz = (r, h, bg = '#0B0A12') => `<div style="background:${bg};display:inline-flex;align-items:center;gap:${h * 0.35}px;padding:${h * 0.3}px ${h * 0.4}px"><div style="height:${h}px">${markSvg}</div><div style="font-family:'${r.family}';font-weight:${r.weight};font-size:${(0.42 * h) / r.capRatio}px;letter-spacing:${r.track}em;color:#F2EFFA;white-space:nowrap">ALT. EGO</div></div>`;
const CSS = `*{margin:0;padding:0;box-sizing:border-box}body{background:#0A0A0F;color:#F2EFFA;font-family:'Inter Tight',sans-serif;-webkit-font-smoothing:antialiased}
.k{font-size:12px;letter-spacing:.32em;color:#E8B84B}.h1{font-size:56px;font-weight:500;margin-top:12px;letter-spacing:.02em}.sub{margin-top:10px;font-size:12px;letter-spacing:.28em;color:rgba(242,239,250,.5)}
.lab{font-size:11px;letter-spacing:.28em;color:rgba(242,239,250,.45);margin:36px 0 14px}.meta{font-size:11px;letter-spacing:.06em;color:rgba(242,239,250,.6);margin-top:8px;line-height:1.5}`;
const doc = body => `<!doctype html><html><head><meta charset="utf-8">${head}<style>${CSS}</style></head><body>${body}</body></html>`;

async function shot(html, file, width) {
  const f = path.join(OUT, '_r.html'); fs.writeFileSync(f, html);
  const ctx = await browser.newContext({ viewport: { width, height: 800 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage(); await p.goto(pathToFileURL(f).href); await p.waitForLoadState('networkidle');
  await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: path.join(OUT, file), fullPage: true }); await ctx.close();
}

// sheet 1: the field grouped by genre, each with a big specimen so the differences are visible
const GENRES = [...new Set(FONTS.map(f => f[2]))];
await shot(doc(`<div style="width:1400px;padding:56px 40px">
  <div class="k">FONT LAB v2 · ${results.length} TYPEFACES · ${GENRES.length - 1} GENRES</div><div class="h1">PICK A DIRECTION FIRST</div>
  <div class="sub">MARK = FIGURE-LAB LEADER (SCISSOR + ATHLETIC) · TRACKING SET PER GENRE · NUMBER = SCORE (DISTINCTNESS-LED)</div>
  ${GENRES.map(g => `<div style="margin-top:40px;border-top:1px solid #23222C;padding-top:18px"><div class="k" style="color:rgba(242,239,250,.55)">${g.toUpperCase()}</div>
    <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:14px">
    ${results.filter(r => r.style === g).map(r => `<div style="border:1px solid #23222C;border-radius:4px;overflow:hidden;background:#0B0A12">
      <div style="padding:22px 16px 10px;text-align:center;font-family:'${r.family}';font-weight:${r.weight};font-size:${Math.min(26 / r.capRatio, 260 / (r.capRatio * 6.2 * (1 + r.track)))}px;letter-spacing:${r.track}em;margin-right:-${r.track}em;line-height:1;white-space:nowrap">ALT. EGO</div>
      ${lockup(r, { markH: 70 })}
      <div class="meta" style="padding:0 12px 12px"><b style="color:#F2EFFA">${r.family}</b> ${r.weight} · ${r.score.toFixed(0)}${r.flags.length ? '<br><span style="color:#E8B84B">' + r.flags[0] + '</span>' : ''}</div></div>`).join('')}
    </div></div>`).join('')}
</div>`), 'font-lab2-01-field.png', 1400);

// sheet 2: finalists (top 6, current always shown for comparison)
const cur = results.find(r => r.family === 'Inter Tight'); cur.style = 'baseline';
const ok = r => r.family !== 'Inter Tight' && !r.flags.some(f => f.startsWith('FONT') || f.startsWith('high stroke'));
const fin = []; for (const r of results.filter(ok)) if (!fin.some(f => f.style === r.style) && fin.length < 6) fin.push(r);
const wild = results.find(r => r.flags.some(f => f.startsWith('high stroke')) && !fin.includes(r));
if (wild) { wild.wildcard = true; fin.push(wild); }
await shot(doc(`<div style="width:1400px;padding:56px 40px">
  <div class="k">FONT LAB · FINALISTS</div><div class="h1">BEST OF SIX GENRES vs CURRENT</div>
  <div class="sub">LARGE · 160PX MINIMUM LOCKUP · 96PX HORIZONTAL · TRACKING +0.30 vs +0.18</div>
  ${[cur, ...fin].map((r, i) => `
  <div style="display:grid;grid-template-columns:420px 1fr;gap:28px;align-items:center;border-top:1px solid #23222C;padding:26px 0">
    <div style="border-radius:4px;overflow:hidden">${lockup(r, { markH: 170 })}</div>
    <div>
      <div style="font-size:22px;font-weight:500">${i === 0 ? 'CURRENT · ' : r.wildcard ? 'WILDCARD (fails small size) · ' : i + '. '}${r.family} <span style="font-size:13px;color:rgba(242,239,250,.5)">${r.weight} · ${r.style} · score ${r.score.toFixed(0)}</span></div>
      <div class="meta">small-size crispness ${(r.crisp * 100).toFixed(0)}% · spacing evenness CV ${r.rhythmCV.toFixed(2)} · G/O distinct ${(r.goDistinct * 100).toFixed(0)}% · distinct ${(r.distinct * 100).toFixed(0)}% · stroke ${(r.stroke * 100).toFixed(1)}% of cap${r.flags.length ? '<br><span style="color:#E8B84B">' + r.flags.join(' · ') + '</span>' : ''}</div>
      <div style="display:flex;align-items:flex-end;gap:26px;margin-top:18px">
        <div><div style="width:160px;border-radius:3px;overflow:hidden">${lockup(r, { markH: 46 })}</div><div class="meta">160px</div></div>
        <div><div style="border-radius:3px;overflow:hidden">${horiz(r, 22)}</div><div class="meta">96px horizontal</div></div>
        <div><div style="border-radius:3px;overflow:hidden;background:#F2EFFA;padding:10px 16px;font-family:'${r.family}';font-weight:${r.weight};font-size:${28 / r.capRatio}px;letter-spacing:.18em;color:#0B0A12">ALT. EGO</div><div class="meta">+0.18em on paper</div></div>
      </div>
    </div>
  </div>`).join('')}
</div>`), 'font-lab2-02-finalists.png', 1400);
await browser.close();
for (const f of ['_m.html', '_r.html']) fs.rmSync(path.join(OUT, f), { force: true });

console.log('rank family                 wt  score crisp rhythmCV  G/O dist  stroke genre / flags');
results.forEach((r, i) => console.log(`${String(i + 1).padStart(2)}  ${r.family.padEnd(20)} ${r.weight} ${r.score.toFixed(1).padStart(6)} ${(r.crisp * 100).toFixed(0).padStart(5)} ${r.rhythmCV.toFixed(3).padStart(8)} ${(r.goDistinct * 100).toFixed(0).padStart(4)} ${(r.distinct * 100).toFixed(0).padStart(4)} ${(r.stroke * 100).toFixed(1).padStart(6)} ${r.style}${r.flags.length ? ' | ' + r.flags.join('; ') : ''}`));
