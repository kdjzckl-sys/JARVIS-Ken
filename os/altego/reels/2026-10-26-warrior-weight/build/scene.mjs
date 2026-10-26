// 2026-10-26 stock-footage archetype reels (Hero / Warrior / Lover). One scene for all three, driven by build/reel.json.
// Structure (450f = 15.0s): HOOK over real stock footage (native caption, frame 1) -> archetype card -> shadow card ->
// end card (House + motto in Fraunces, mark, ALT. EGO / CHASING GREATNESS). Cards and end stay in the os/altego/reels
// family look (paper grade, Michroma kicker, Inter Tight line). Archetype essence, shadow, House and motto are verbatim
// or close paraphrase from ARCHETYPES in the live app (altego-wt/funnel/alt-ego-app.html). Footage: Mixkit Stock Video
// Free License (commercial use, no attribution), natural colour kept (reel-lab R-05), no grain (R-03).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { END_HTML } from './common.mjs';

const R = JSON.parse(fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), 'reel.json'), 'utf8'));

export const SEGS = [['hook', 195], ['card', 75], ['card', 75], ['end', 105]]; // 450f = 15.0s
export const FOOTAGE = { seg: 'hook', frames: 195 };
export const DATA = { cards: R.cards };
export const SFX = [];

export const css = `
:root{--bg:${R.paper};--acc:${R.accent}}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 900px 1100px at 50% 40%,${R.paper_hi},${R.paper} 80%)}
#ft{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;display:none}
#shade{position:absolute;left:0;right:0;top:0;height:900px;background:linear-gradient(rgba(11,10,18,${R.shade}),rgba(11,10,18,0));display:none}
#hook .hw{top:${R.hook_top}px}
#hook .cap{background:${R.cap_bg};color:${R.cap_fg}}
#card .kick{position:absolute;top:640px;width:100%;text-align:center;color:var(--acc);font-size:28px;letter-spacing:.16em;white-space:nowrap}
#card .l{position:absolute;top:720px;left:100px;right:100px;text-align:center;font:500 74px/1.16 'IT';color:#1a1820}
#end{color:#1a1820;background:${R.paper}}
#end .endq{top:560px}
#end .hk{color:var(--acc)}
#end em{font-size:92px;line-height:1.05}
`;

export const body = `<div id="bg"></div><img id="ft" alt=""><div id="shade"></div>
<div id="card" class="layer"><div class="kick"></div><div class="l"></div></div>
<div id="hook" class="layer"><div class="hw"><span class="cap">${R.hook}</span></div></div>
${END_HTML(`<span class="hk">${R.house}</span><em>${R.motto}</em>`, R.end_sub)}`;

export function apply(st, D) {
  show(st.id);
  const onHook = st.id === 'hook';
  document.getElementById('ft').style.display = onHook ? 'block' : 'none';
  document.getElementById('shade').style.display = onHook ? 'block' : 'none';
  if (st.id === 'card') {
    const [k, l] = D.cards[st.s - 1];
    const c = document.getElementById('card');
    c.querySelector('.kick').textContent = k;
    const le = c.querySelector('.l'); le.innerHTML = l; le.style.transform = `translateY(${(1 - E(st.k / 6)) * 20}px)`;
  } else if (st.id === 'end') {
    document.querySelector('#end .endmk').style.transform = `scale(${0.92 + 0.08 * E(st.k / 10)})`;
  }
}
