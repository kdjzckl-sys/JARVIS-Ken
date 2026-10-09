// Reel: "four kinds of people who still haven't started. which one are you?" (identity / list-quiz, Astra).
// Format change from 10-08: a numbered LIST that builds row by row (past rows dim, future rows hidden), then all four
// lit with a "comment your number" beat. Archetype names are the live engine's (Sage, Rebel, Explorer, Innocent);
// each line is a plain-language version of that archetype's shadow_watch, not a new claim about users.
// LIGHT grade (PLAYBOOK rule #4: dark grade 0.37x).
import { END_HTML } from './common.mjs';

export const SEGS = [['hook', 105], ['row', 72], ['row', 72], ['row', 72], ['row', 72], ['all', 75], ['end', 72]]; // 540f = 18.0s

export const DATA = {
  rows: [
    ['THE SAGE', 'Has read three books about it. Hasn’t started.'],
    ['THE REBEL', 'Was about to start. Then someone told them to.'],
    ['THE EXPLORER', 'New plan every Monday. Never reaches week three.'],
    ['THE INNOCENT', 'Sure it’ll work out. Hasn’t checked.'],
  ],
};

export const css = `
:root{--bg:#EEEAE2}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 900px 1100px at 50% 40%,#F7F4EE,#E6E1D7 80%)}
#hook .hw{top:640px}
#hook .cap{background:#111015;color:#fff}
#list{position:absolute;inset:0;display:none}
#list .hd{position:absolute;top:350px;width:100%;text-align:center;font:400 28px/1 'Mi';letter-spacing:.22em;color:#5B4BC4}
.r{position:absolute;left:90px;right:90px;height:190px}
.r .n{position:absolute;left:0;top:6px;width:96px;height:96px;border-radius:50%;background:#5B4BC4;color:#fff;
  font:400 44px/96px 'Mi';text-align:center}
.r .a{position:absolute;left:128px;top:10px;font:400 34px/1 'Mi';letter-spacing:.12em;color:#5B4BC4}
.r .l{position:absolute;left:128px;right:0;top:62px;font:500 50px/1.18 'IT';color:#1a1820}
#cta{position:absolute;top:1300px;left:90px;right:90px;text-align:center;display:none}
#cta span{font:500 52px/1.5 'IT';background:#111015;color:#fff;padding:5px 20px;border-radius:14px;
  -webkit-box-decoration-break:clone;box-decoration-break:clone}
#end{color:#1a1820;background:#EEEAE2}
`;

const rows = DATA.rows.map(([a, l], i) =>
  `<div class="r" id="r${i}" style="top:${430 + i * 215}px"><div class="n">${i + 1}</div><div class="a">${a}</div><div class="l">${l}</div></div>`).join('');

export const body = `<div id="bg"></div>
<div id="list"><div class="hd">ASTRA · WHICH ONE ARE YOU</div>${rows}<div id="cta"><span>comment your number. tag your 3.</span></div></div>
<div id="hook" class="layer"><div class="hw"><span class="cap">four kinds of people who still haven’t started. which one are you? pick before the last card.</span></div></div>
${END_HTML('Find out which one you are.<br>Not which one you’d pick.')}`;

export function apply(st, D) {
  show(st.id === 'end' ? 'end' : st.id === 'hook' ? 'hook' : '__none');
  const list = document.getElementById('list');
  const inList = st.id === 'row' || st.id === 'all';
  list.style.display = inList ? 'block' : 'none';
  if (!inList) return;
  const cur = st.id === 'row' ? st.s - 1 : 4; // row segments are SEGS[1..4]
  for (let i = 0; i < 4; i++) {
    const r = document.getElementById('r' + i);
    if (st.id === 'all') { r.style.visibility = 'visible'; r.style.opacity = '1'; r.style.transform = 'none'; continue; }
    r.style.visibility = i <= cur ? 'visible' : 'hidden';
    r.style.opacity = i < cur ? '0.28' : '1';
    r.style.transform = i === cur ? `translateX(${-(1 - E(st.k / 7)) * 36}px)` : 'none';
  }
  const cta = document.getElementById('cta');
  cta.style.display = st.id === 'all' ? 'block' : 'none';
  if (st.id === 'all') cta.style.transform = `translateY(${(1 - E(st.k / 8)) * 24}px)`;
}
