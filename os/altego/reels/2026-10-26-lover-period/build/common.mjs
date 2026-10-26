// Shared timeline + page shell for the 2026-10-08b reel batch (same file in each reel folder, so each folder builds alone).
// Reused 2026-10-14 for the angle reels (A sage / B magician / C caregiver). Only change: Fraunces ('FR', the app's
// --display serif, SIL OFL, kept in os/altego/reels/_fonts/) for archetype names, House mottos and end lines.
// Generalized from the 2026-10-08 batch: each scene.mjs exports SEGS = [[id, frames], ...] instead of the fixed
// hook + 4 cards + end layout, so a reel can be a list, a pair, a chat or a 22s pathway. Hard cuts between segments.
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL, fileURLToPath } from 'node:url';

export const FPS = 30;
export const ALTEGO = process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/Alt.-Ego-';
export const BRAND = path.join(ALTEGO, 'assets/brand');

// SEGS -> { N, CUTS (seconds, segment starts after 0, plus the end), timeline(f) }.
// timeline(f) = { s: segment index, id, k: frame within segment, n: segment length, p: k/n, f }
export function makeTimeline(SEGS) {
  const starts = []; let acc = 0;
  for (const [, n] of SEGS) { starts.push(acc); acc += n; }
  const N = acc;
  const CUTS = starts.slice(1).map((s) => s / FPS);
  const timeline = (f) => {
    let s = SEGS.length - 1;
    while (s > 0 && f < starts[s]) s--;
    const [id, n] = SEGS[s], k = f - starts[s];
    return { s, id, k, n, p: k / n, f };
  };
  return { N, CUTS, timeline, starts };
}

const mark = (() => {
  const s = fs.readFileSync(path.join(BRAND, 'logo-mark.svg'), 'utf8');
  return { vb: s.match(/viewBox="([^"]+)"/)[1],
           inner: s.replace(/^[\s\S]*?<svg[^>]*>/, '').replace(/<\/svg>\s*$/, '').replace(/<title>[\s\S]*?<\/title>/, '') };
})();
export const MARK = (cls = 'mk') => `<svg class="${cls}" viewBox="${mark.vb}">${mark.inner}</svg>`;

const F = pathToFileURL(path.join(BRAND, 'source')).href;
const FRD = pathToFileURL(path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../_fonts')).href;
// IG safe area: copy stays inside y 330-1450, x 90-990.
const BASE = `
@font-face{font-family:'Mi';src:url('${F}/Michroma-Regular.ttf')}
@font-face{font-family:'IT';font-weight:500;src:url('${F}/InterTight-500.ttf')}
@font-face{font-family:'IT';font-weight:400;src:url('${F}/InterTight-400.ttf')}
@font-face{font-family:'FR';font-style:normal;font-weight:300 700;src:url('${FRD}/Fraunces-VF.ttf')}
@font-face{font-family:'FR';font-style:italic;font-weight:300 700;src:url('${FRD}/Fraunces-Italic-VF.ttf')}
.endq em,.serif{font-family:'FR';font-style:italic;font-weight:400;font-variation-settings:'opsz' 96,'SOFT' 50}
.endq .hk{display:block;font:400 26px/1 'Mi';letter-spacing:.16em;margin-bottom:34px}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--bg)}
.layer{position:absolute;inset:0;display:none}
/* Hook = platform-native caption (PLAYBOOK rule #6), per-line boxes like the TikTok/IG text tool. */
.hw{position:absolute;left:90px;right:90px;text-align:center}
.cap{font:500 56px/1.56 'IT';background:#fff;color:#0b0b10;padding:5px 20px;border-radius:14px;
  -webkit-box-decoration-break:clone;box-decoration-break:clone}
.kick{font:400 30px/1 'Mi';letter-spacing:.2em}
.mk *{fill:currentColor !important}
.endq{position:absolute;left:110px;right:110px;top:560px;text-align:center;font:500 62px/1.22 'IT'}
.endmk{position:absolute;top:860px;left:50%;width:190px;margin-left:-95px}
.endw{position:absolute;top:1150px;width:100%;text-align:center;font:400 46px/1 'Mi';letter-spacing:.12em}
.ends{position:absolute;top:1222px;width:100%;text-align:center;font:400 30px/1 'Mi';letter-spacing:.3em;opacity:.62}
.endu{position:absolute;top:1300px;width:100%;text-align:center;font:400 36px/1 'IT';opacity:.6}
`;
export const END_HTML = (line, sub = 'take the free read, link in bio') =>
  `<div id="end" class="layer"><div class="endq">${line}</div>${MARK('mk endmk')}
   <div class="endw">ALT. EGO</div><div class="ends">CHASING GREATNESS</div><div class="endu">${sub}</div></div>`;

const LIB = `<script>
window.E=x=>1-Math.pow(1-Math.min(Math.max(x,0),1),3);
window.C=x=>Math.min(Math.max(x,0),1);
window.show=id=>{for(const el of document.querySelectorAll('.layer'))el.style.display=el.id===id?'block':'none'};
</script>`;

export const pageHtml = (css, body) =>
  `<!doctype html><html><head><meta charset="utf-8"><style>${BASE}${css}</style>${LIB}</head><body>${body}</body></html>`;
