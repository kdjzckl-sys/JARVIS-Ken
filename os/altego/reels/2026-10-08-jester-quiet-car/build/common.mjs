// Shared timeline + page shell for the 2026-10-08 reel batch (same file in each reel folder, so each folder builds alone).
// 15.0s @30fps = 450 frames. Hook 0-104 (3.5s, 15+ words readable in frame 0), 4 cards x 72f (2.4s each,
// PLAYBOOK rule #2: median shot 2.0-3.5s), end card 393-449 (1.9s). Hard cuts between segments (PLAYBOOK lever 6).
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

export const FPS = 30, N = 450, HOOK = 105, CARD = 72, NC = 4, END0 = HOOK + CARD * NC; // 393
export const ALTEGO = process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/Alt.-Ego-';
export const BRAND = path.join(ALTEGO, 'assets/brand');
// Segment boundaries in seconds, for audio.py (kicks land on the cuts).
export const CUTS = [0, ...Array.from({ length: NC }, (_, i) => (HOOK + CARD * i) / FPS), END0 / FPS];

export function timeline(f) {
  if (f < HOOK) return { L: 'hook', k: f, p: f / HOOK, f };
  if (f >= END0) return { L: 'end', k: f - END0, p: (f - END0) / (N - END0), f };
  const i = Math.floor((f - HOOK) / CARD), k = (f - HOOK) % CARD;
  return { L: 'card', i, k, p: k / CARD, f };
}

const mark = (() => {
  const s = fs.readFileSync(path.join(BRAND, 'logo-mark.svg'), 'utf8');
  return { vb: s.match(/viewBox="([^"]+)"/)[1],
           inner: s.replace(/^[\s\S]*?<svg[^>]*>/, '').replace(/<\/svg>\s*$/, '').replace(/<title>[\s\S]*?<\/title>/, '') };
})();
export const MARK = (cls = 'mk') => `<svg class="${cls}" viewBox="${mark.vb}">${mark.inner}</svg>`;

const F = pathToFileURL(path.join(BRAND, 'source')).href;
// IG safe area: copy stays inside y 330-1450, x 90-990.
const BASE = `
@font-face{font-family:'Mi';src:url('${F}/Michroma-Regular.ttf')}
@font-face{font-family:'IT';font-weight:500;src:url('${F}/InterTight-500.ttf')}
@font-face{font-family:'IT';font-weight:400;src:url('${F}/InterTight-400.ttf')}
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
