// Reel: "every group chat has a Sage and an Innocent" (identity / PAIR-contrast, Brotherhood / Houses).
// Format change from 10-08: split screen. Top half = Sage (cool), bottom half = Innocent (warm), same beat side by side.
// Shadows (the Cynic / the Naive), House names and mottos are the live engine's (ARCHETYPES in alt-ego-app.html).
// LIGHT grade (PLAYBOOK rule #4).
import { END_HTML } from './common.mjs';

export const SEGS = [['hook', 105], ['card', 84], ['card', 84], ['card', 84], ['card', 84], ['end', 69]]; // 510f = 17.0s

export const DATA = {
  cards: [
    ['THE PLAN', 'Already found four reasons it won’t work.', 'Already told everyone it’s happening.'],
    ['DAY 3', 'Right about every problem. Hasn’t started.', 'Missed two days. Hasn’t noticed.'],
    ['THE SHADOW', 'The Cynic. Uses clarity as a weapon.', 'The Naive. Stays positive so they don’t have to look.'],
    ['BROTHERHOOD · THE HOUSES', 'House of the Open Eye.<br>See clearly. Speak truly.', 'House of the First Light.<br>Stay open. Stay strong.'],
  ],
};

export const css = `
:root{--bg:#EEEAE2}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 900px 1100px at 50% 40%,#F7F4EE,#E6E1D7 80%)}
#hook .hw{top:640px}
#hook .cap{background:#111015;color:#fff}
#top,#bot{position:absolute;left:0;right:0;height:960px;overflow:hidden}
#top{top:0;background:linear-gradient(180deg,#E3EEF1,#EEF4F5)}
#bot{top:960px;background:linear-gradient(180deg,#F7F0E2,#EFE5D2)}
.who{position:absolute;left:90px;right:90px;text-align:center;font:400 34px/1 'Mi';letter-spacing:.16em}
.ln{position:absolute;left:90px;right:90px;text-align:center;font:500 62px/1.18 'IT';color:#1a1820}
#top .who{top:520px;color:#1F7F96}
#top .ln{top:580px}
#bot .who{top:110px;color:#9A6B12}
#bot .ln{top:170px}
#pill{position:absolute;top:928px;left:50%;transform:translateX(-50%);background:#111015;color:#fff;font:400 28px/1 'Mi';
  letter-spacing:.18em;padding:18px 30px;border-radius:40px;white-space:nowrap}
#end{color:#1a1820;background:#EEEAE2}
`;

export const body = `<div id="bg"></div>
<div id="card" class="layer">
  <div id="top"><div class="who">THE SAGE</div><div class="ln" id="lt"></div></div>
  <div id="bot"><div class="who">THE INNOCENT</div><div class="ln" id="lb"></div></div>
  <div id="pill"></div>
</div>
<div id="hook" class="layer"><div class="hw"><span class="cap">every group chat has a Sage and an Innocent. one says it won’t work. one says it can’t fail.</span></div></div>
${END_HTML('Every group chat needs both.<br>Tag yours.')}`;

export function apply(st, D) {
  show(st.id);
  if (st.id === 'card') {
    const i = st.s - 1, [pill, a, b] = D.cards[i];
    document.getElementById('pill').textContent = pill;
    const lt = document.getElementById('lt'), lb = document.getElementById('lb');
    lt.innerHTML = a; lb.innerHTML = b;
    // top lands first, bottom answers 8 frames later
    lt.style.transform = `translateX(${-(1 - E(st.k / 7)) * 60}px)`;
    lt.style.opacity = String(C(st.k / 4));
    lb.style.transform = `translateX(${(1 - E((st.k - 8) / 7)) * 60}px)`;
    lb.style.opacity = String(C((st.k - 8) / 4));
  } else if (st.id === 'end') {
    document.querySelector('#end .endmk').style.transform = `scale(${0.92 + 0.08 * E(st.k / 10)})`;
  }
}
