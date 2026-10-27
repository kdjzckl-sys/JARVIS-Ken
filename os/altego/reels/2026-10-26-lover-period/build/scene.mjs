// 2026-10-26 stock-footage archetype reels (Hero / Warrior / Lover). One scene for all three, driven by build/reel.json.
// Structure (450f = 15.0s): HOOK over real stock footage (native caption, frame 1) -> archetype card -> shadow card ->
// end card (House + motto in Fraunces, mark, ALT. EGO / CHASING GREATNESS). Archetype essence, shadow, House and motto
// are verbatim or close paraphrase from ARCHETYPES in the live app (altego-wt/funnel/alt-ego-app.html). Footage: Mixkit
// Stock Video Free License (commercial use, no attribution).
//
// 2026-10-27 LOOK SWITCH (Kenneth: "I like the visuals, make it more dramatic"). REEL_LOOK=paper|drama, else reel.json
// "look", else paper. The paper look is byte-for-byte the 10-26 reel Kenneth approved.
//   drama = footage: slow push-in that accelerates into the cut + contrast + vignette + a dip in the last 12 frames.
//           Natural colour is KEPT (reel-lab R-05) and there is NO grain/duotone (R-03).
//           cut:  2-frame white flash on the kick into card 1.
//           cards/end: ink ground with a breathing accent glow, white type that lands from blur+scale, slow drift.
// The hook caption is unchanged in both looks: native per-line pills, fully on screen from frame 1 (PLAYBOOK rule #6).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { END_HTML } from './common.mjs';

const R = JSON.parse(fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), 'reel.json'), 'utf8'));
export const LOOK = (process.env.REEL_LOOK || R.look || 'paper') === 'drama' ? 'drama' : 'paper';
const DR = R.drama || {};

// Hook length: drama cuts on the peak of the footage's motion (reel.json drama.hook_frames), paper keeps 195 (6.5s).
// Hero 10-27: 147f, so the flash lands as the runner fills the frame, before she exits and before the NIKE wordmark
// on her leggings shows (f155+). The footage.sh cut is still 195 frames; the extra frames go unused.
const HF = LOOK === 'drama' && DR.hook_frames ? DR.hook_frames : 195;
export const SEGS = [['hook', HF], ['card', 75], ['card', 75], ['end', 105]]; // paper: 450f = 15.0s
export const FOOTAGE = { seg: 'hook', frames: HF };
export const DATA = { cards: R.cards, look: LOOK };
export const SFX = [];

const PAPER_CSS = `
:root{--bg:${R.paper};--acc:${R.accent}}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 900px 1100px at 50% 40%,${R.paper_hi},${R.paper} 80%)}
#ft{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;display:none}
#shade{position:absolute;left:0;right:0;top:0;height:900px;background:linear-gradient(rgba(11,10,18,${R.shade}),rgba(11,10,18,0));display:none}
#vig,#flash,#glow{display:none}
#hook .hw{top:${R.hook_top}px}
#hook .cap{background:${R.cap_bg};color:${R.cap_fg}}
#card .kick{position:absolute;top:640px;width:100%;text-align:center;color:var(--acc);font-size:28px;letter-spacing:.16em;white-space:nowrap}
#card .l{position:absolute;top:720px;left:100px;right:100px;text-align:center;font:500 74px/1.16 'IT';color:#1a1820}
#end{color:#1a1820;background:${R.paper}}
#end .endq{top:560px}
#end .hk{color:var(--acc)}
#end em{font-size:92px;line-height:1.05}
`;

const INK = DR.ink || '#08070D', ACC = DR.accent || '#C9A24A', GLOW = DR.glow || ACC;
const DRAMA_CSS = `
:root{--bg:${INK};--acc:${ACC}}
#bg{position:absolute;inset:0;background:${INK}}
#glow{position:absolute;left:-300px;right:-300px;top:260px;height:1200px;display:none;
  background:radial-gradient(ellipse 520px 420px at 50% 50%,${GLOW},transparent 72%)}
#ft{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;display:none;transform-origin:50% ${DR.push_y || 45}%}
#shade{position:absolute;inset:0;display:none;background:linear-gradient(rgba(5,4,10,.42),rgba(5,4,10,0) 30%,rgba(5,4,10,0) 62%,rgba(5,4,10,.55))}
#vig{position:absolute;inset:0;display:none;background:radial-gradient(ellipse 760px 1180px at 50% 46%,transparent 52%,rgba(0,0,0,.62))}
#flash{position:absolute;inset:0;background:#fff;display:none;z-index:9}
#hook .hw{top:${R.hook_top}px}
#hook .cap{background:${R.cap_bg};color:${R.cap_fg};box-shadow:0 10px 40px rgba(0,0,0,.35)}
#card{z-index:2}
#card .kick{position:absolute;top:640px;width:100%;text-align:center;color:var(--acc);font-size:28px;letter-spacing:.22em;white-space:nowrap}
#card .l{position:absolute;top:720px;left:90px;right:90px;text-align:center;font:500 80px/1.14 'IT';color:#F4F2F8;
  text-shadow:0 0 60px rgba(0,0,0,.6)}
#end{color:#F4F2F8;background:transparent;z-index:2}
#end .endq{top:540px}
#end .hk{color:var(--acc)}
#end em{font-size:104px;line-height:1.04}
#end .endmk{color:var(--acc);filter:drop-shadow(0 0 28px ${GLOW})}
#end .endu{opacity:.7}
`;

export const css = LOOK === 'drama' ? DRAMA_CSS : PAPER_CSS;

export const body = `<div id="bg"></div><div id="glow"></div><img id="ft" alt=""><div id="shade"></div><div id="vig"></div>
<div id="card" class="layer"><div class="kick"></div><div class="l"></div></div>
<div id="hook" class="layer"><div class="hw"><span class="cap">${R.hook}</span></div></div>
${END_HTML(`<span class="hk">${R.house}</span><em>${R.motto}</em>`, R.end_sub)}<div id="flash"></div>`;

export function apply(st, D) {
  show(st.id);
  const drama = D.look === 'drama';
  const onHook = st.id === 'hook';
  const $ = (id) => document.getElementById(id);
  $('ft').style.display = onHook ? 'block' : 'none';
  $('shade').style.display = onHook ? 'block' : 'none';
  if (drama) {
    $('vig').style.display = onHook ? 'block' : 'none';
    $('glow').style.display = onHook ? 'none' : 'block';
    // Flash: 2 frames full, gone by frame 5 of card 1 (the kick lands on the cut).
    const fl = $('flash');
    if (st.id === 'card' && st.s === 1 && st.k < 5) { fl.style.display = 'block'; fl.style.opacity = String(st.k < 2 ? 0.92 : 0.92 * (1 - (st.k - 1) / 4)); }
    else fl.style.display = 'none';
  }
  if (onHook && drama) {
    // Push-in 1.00 -> 1.07 over the hook, then +0.06 in the last 12 frames (accelerates into the cut).
    const n = st.n, k = st.k, tail = Math.max(0, k - (n - 12)) / 12;
    const sc = 1 + 0.07 * (k / n) + 0.06 * tail * tail;
    const dip = 1 - 0.35 * tail * tail;
    const ft = $('ft');
    ft.style.transform = `scale(${sc.toFixed(4)})`;
    ft.style.filter = `contrast(1.2) brightness(${(0.97 * dip).toFixed(3)}) saturate(1.08)`;
  }
  if (st.id === 'card') {
    const [k, l] = D.cards[st.s - 1];
    const c = $('card');
    c.querySelector('.kick').textContent = k;
    const le = c.querySelector('.l'); le.innerHTML = l;
    if (drama) {
      // Line lands from blur + 1.10 scale over 9 frames, then drifts to 1.03. Kicker tracks in from .5em.
      const a = E(st.k / 9);
      le.style.transform = `scale(${(1.10 - 0.10 * a + 0.03 * st.p).toFixed(4)})`;
      le.style.filter = `blur(${((1 - a) * 10).toFixed(2)}px)`;
      le.style.opacity = String(C(st.k / 5));
      const kk = c.querySelector('.kick');
      kk.style.letterSpacing = `${(0.5 - 0.28 * E(st.k / 14)).toFixed(3)}em`;
      kk.style.opacity = String(C((st.k - 3) / 8));
      // Glow breathes; the shadow card sits darker and lower.
      const g = $('glow');
      const shadow = st.s === 2;
      g.style.opacity = String((shadow ? 0.28 : 0.5) * (0.85 + 0.15 * Math.sin(st.k / 9)));
      g.style.transform = `translateY(${shadow ? 140 : 0}px) scale(${(1 + 0.08 * st.p).toFixed(3)})`;
      le.style.color = shadow ? '#CFCBD8' : '#F4F2F8';
    } else {
      le.style.transform = `translateY(${(1 - E(st.k / 6)) * 20}px)`;
    }
  } else if (st.id === 'end') {
    const mk = document.querySelector('#end .endmk');
    if (drama) {
      const a = E(st.k / 14);
      mk.style.transform = `scale(${(0.82 + 0.18 * a).toFixed(4)})`;
      mk.style.opacity = String(C(st.k / 8));
      const q = document.querySelector('#end .endq');
      q.style.filter = `blur(${((1 - E(st.k / 10)) * 8).toFixed(2)}px)`;
      q.style.opacity = String(C(st.k / 6));
      const g = $('glow');
      g.style.opacity = String(0.3 + 0.25 * a);  // centred on the mark (endmk top 860 + ~95)
      g.style.transform = `translateY(95px) scale(${(0.7 + 0.2 * a).toFixed(3)})`;
    } else {
      mk.style.transform = `scale(${0.92 + 0.08 * E(st.k / 10)})`;
    }
  }
}
