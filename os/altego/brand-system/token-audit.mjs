#!/usr/bin/env node
// Alt. Ego token audit: computed-style drift on the four reviewer-path screens.
// Class C, no model, no network beyond the page you point it at. Read-only.
//
//   node os/altego/brand-system/token-audit.mjs [base] [--json]
//     base defaults to http://127.0.0.1:3078 (serve a worktree root: python -m http.server 3078)
//
// For each screen (#entry, #assessment, #reveal) it calls the app's own showScreen(id),
// walks every VISIBLE element under that screen and collects computed font-size,
// border-radius, box-shadow, backdrop-filter, color and background-color. It reports
// the distinct-value counts against the TOKENS-v1 acceptance bars and lists offenders.
// The Origin Card is drawn on <canvas>; its tokens are audited in code (TOKENS-v1 §5), not here.
import { createRequire } from 'node:module';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const { chromium } = require('playwright');

const args = process.argv.slice(2);
const BASE = (args.find(a => !a.startsWith('--')) || 'http://127.0.0.1:3078').replace(/\/+$/, '');
const JSON_OUT = args.includes('--json');
const SCREENS = ['entry', 'assessment', 'reveal'];
// TOKENS-v1 palette (hex, lowercase) + allowed alphas of fg/line handled by rgb match below.
const PALETTE = ['#0b0a12', '#13111e', '#1b1830', '#f2effa', '#9d7fff', '#6b4fe8', '#6fe2ff', '#e8b84b', '#7e5e17'];
const BARS = { fontSizes: 7, radii: 3, blurs: 1, glows: 0, sparkles: 0, minFontPx: 12 };

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
await page.goto(BASE + '/alt-ego-app.html', { waitUntil: 'networkidle' });
const report = {};
for (const id of SCREENS) {
  const r = await page.evaluate((id) => {
    if (typeof window.showScreen === 'function') window.showScreen(id);
    const root = document.getElementById(id);
    if (!root) return { missing: true };
    const hex = (c) => {
      const m = c && c.match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
      if (!m) return null;
      const a = m[4] === undefined ? 1 : +m[4];
      if (a === 0) return null;
      return '#' + [m[1], m[2], m[3]].map(v => (+v).toString(16).padStart(2, '0')).join('') + (a < 1 ? '@' + a : '');
    };
    const out = { fontSizes: {}, radii: {}, blurs: {}, glows: [], colors: {}, sparkles: 0, tiny: [] };
    const els = [root, ...root.querySelectorAll('*')];
    for (const el of els) {
      const b = el.getBoundingClientRect();
      const cs = getComputedStyle(el);
      if (b.width === 0 || b.height === 0 || cs.visibility === 'hidden' || cs.display === 'none') continue;
      const ownText = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
      if (ownText) {
        out.fontSizes[cs.fontSize] = (out.fontSizes[cs.fontSize] || 0) + 1;
        if (parseFloat(cs.fontSize) < 12) out.tiny.push(cs.fontSize + ' "' + el.textContent.trim().slice(0, 30) + '"');
        const c = hex(cs.color); if (c) out.colors[c] = (out.colors[c] || 0) + 1;
        if (el.textContent.includes('\u2726')) out.sparkles++;
      }
      const br = cs.borderRadius;
      if (br && br !== '0px') out.radii[br] = (out.radii[br] || 0) + 1;
      if (cs.backdropFilter && cs.backdropFilter !== 'none') out.blurs[cs.backdropFilter] = (out.blurs[cs.backdropFilter] || 0) + 1;
      // box-shadow AND text-shadow (2026-10-19: a text bloom on the reveal name passed the box-only check)
      for (const bs of [cs.boxShadow, cs.textShadow]) if (bs && bs !== 'none') {
        // a glow = any shadow layer with 0 x and 0 y offset and a blur > 0 (not inset focus rings)
        for (const layer of bs.split(/,(?![^(]*\))/)) {
          const nums = layer.replace(/rgba?\([^)]*\)/, '').trim().split(/\s+/).filter(t => /px$/.test(t)).map(parseFloat);
          if (!/inset/.test(layer) && nums.length >= 3 && nums[0] === 0 && nums[1] === 0 && nums[2] > 0) {
            out.glows.push((el.id ? '#' + el.id : el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.split(' ')[0] : '')) + ' ' + layer.trim());
          }
        }
      }
      const bg = hex(cs.backgroundColor); if (bg) out.colors[bg] = (out.colors[bg] || 0) + 1;
    }
    return out;
  }, id);
  report[id] = r;
}
await browser.close();

if (JSON_OUT) { console.log(JSON.stringify(report, null, 1)); process.exit(0); }
let fail = 0;
const line = (ok, s) => { if (!ok) fail++; console.log((ok ? '  PASS ' : '  FAIL ') + s); };
for (const [id, r] of Object.entries(report)) {
  console.log(`\n#${id}`);
  if (r.missing) { console.log('  MISSING screen'); fail++; continue; }
  const fs = Object.keys(r.fontSizes), rad = Object.keys(r.radii).filter(v => v !== '50%'), bl = Object.keys(r.blurs);
  const off = Object.keys(r.colors).filter(c => !PALETTE.includes(c.split('@')[0]));
  line(fs.length <= BARS.fontSizes, `font sizes ${fs.length} (bar <= ${BARS.fontSizes}): ${fs.sort((a, b) => parseFloat(a) - parseFloat(b)).join(' ')}`);
  line(r.tiny.length === 0, `text under ${BARS.minFontPx}px: ${r.tiny.length}${r.tiny.length ? ' e.g. ' + r.tiny.slice(0, 3).join(' | ') : ''}`);
  line(rad.length <= BARS.radii, `radii ${rad.length} (bar <= ${BARS.radii}, circles exempt): ${rad.join(' ')}`);
  line(bl.length <= BARS.blurs, `blur materials ${bl.length} (bar <= ${BARS.blurs}): ${bl.join(' | ')}`);
  line(r.glows.length === 0, `glows ${r.glows.length} (bar 0)${r.glows.length ? ': ' + r.glows.slice(0, 3).join(' | ') : ''}`);
  line(r.sparkles === 0, `sparkle glyphs ${r.sparkles} (bar 0)`);
  line(off.length === 0, `off-palette colors ${off.length}${off.length ? ': ' + off.slice(0, 8).join(' ') : ''}`);
}
console.log(`\n${fail ? 'FAIL' : 'PASS'}: ${fail} check(s) over the bar. Bars from os/altego/brand-system/TOKENS-v1.md.`);
process.exit(fail ? 1 : 0);
