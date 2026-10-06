// Copy the generated logo SVGs into the inline <symbol>s of the landing (index.html) and app (alt-ego-app.html),
// and update the aspect-ratios the CSS hardcodes. Run after Alt.-Ego-/assets/brand/source/build.js and refine.js.
// Run: node os/altego/brand-lab/splice-symbols.mjs
import fs from 'node:fs';
import path from 'node:path';
const ROOT = process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/Alt.-Ego-';
const B = f => fs.readFileSync(path.join(ROOT, 'assets/brand', f), 'utf8');
const parts = svg => ({ vb: svg.match(/viewBox="([^"]+)"/)[1], inner: [...svg.matchAll(/<path[^>]*\/>/g)].map(m => m[0]).join('') });
const SYM = { 'ae-lockup': parts(B('logo-compact.svg')), 'ae-stacked': parts(B('logo-stacked.svg')), 'ae-mark': parts(B('logo-mark-small.svg')) };
const ratio = vb => { const [, , w, h] = vb.split(/\s+/); return `${w} / ${h}`; };
for (const file of ['index.html', 'alt-ego-app.html']) {
  const f = path.join(ROOT, file); let s = fs.readFileSync(f, 'utf8'); const before = s;
  for (const [id, { vb, inner }] of Object.entries(SYM)) {
    const re = new RegExp(String.raw`<symbol id="${id}" viewBox="([^"]+)">[\s\S]*?</symbol>`);
    const m = s.match(re); if (!m) throw new Error(`${file}: no <symbol id="${id}">`);
    const oldVb = m[1];
    s = s.replace(re, `<symbol id="${id}" viewBox="${vb}">${inner}</symbol>`);
    s = s.split(`viewBox="${oldVb}"`).join(`viewBox="${vb}"`);          // the <svg><use></svg> callers
    if (id !== 'ae-mark') s = s.split(`aspect-ratio: ${ratio(oldVb)}`).join(`aspect-ratio: ${ratio(vb)}`);
  }
  fs.writeFileSync(f, s);
  console.log(file, before === s ? 'unchanged' : 'updated', Object.fromEntries(Object.entries(SYM).map(([k, v]) => [k, v.vb])));
}
