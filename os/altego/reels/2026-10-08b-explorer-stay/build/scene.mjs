// Reel: "you're an Explorer if you've moved to three cities in your head this month" (identity, Higher-Self / pathway).
// Format change from 10-08: the LONG one (22s). Hook, three cards, then a 7-step ladder of the Explorer's real pathway
// phases (The Free: Departure ... Freedom, from the live engine) ticking one per 0.9s, then a closing card.
// Night sky that warms toward dawn as the phases climb (dark only at the start, so it isn't a dark-grade reel all the way).
// reveal_line, shadow (the Lost Wanderer), pathway (The Free), pathway_desc and House motto are verbatim from ARCHETYPES.
import { END_HTML } from './common.mjs';

export const SEGS = [['hook', 105], ['card', 78], ['card', 78], ['card', 78],
  ['ph', 27], ['ph', 27], ['ph', 27], ['ph', 27], ['ph', 27], ['ph', 27], ['ph', 27],
  ['fin', 72], ['end', 60]]; // 660f = 22.0s

export const DATA = {
  cards: [
    ['THE EXPLORER', 'You belong to the road.'],
    ['THE SHADOW · THE LOST WANDERER', 'Motion is also how you avoid the work of arriving anywhere.'],
    ['YOUR PATHWAY · THE FREE', 'The hard work is choosing to stay long enough to be changed.'],
  ],
  phases: ['Departure', 'Discovery', 'Challenge', 'Loss', 'Return', 'Arrival', 'Freedom'],
};

export const css = `
:root{--bg:#070a12}
#sky{position:absolute;inset:0;background:linear-gradient(180deg,#060912 0%,#0b1222 55%,#141a2c 100%)}
#sun{position:absolute;left:-200px;right:-200px;top:1250px;height:1300px;border-radius:50%;
  background:radial-gradient(ellipse at 50% 30%,rgba(255,196,120,.95),rgba(232,140,90,.55) 30%,rgba(120,80,140,0) 62%);opacity:0}
#stars{position:absolute;inset:0}
#stars i{position:absolute;width:3px;height:3px;border-radius:50%;background:#fff}
#hook .hw{top:640px}
#txt{position:absolute;inset:0;display:none}
#txt .kick{position:absolute;top:470px;left:90px;right:90px;text-align:center;color:#E3B65C;font-size:26px;letter-spacing:.14em;white-space:nowrap}
#txt .l{position:absolute;top:540px;left:100px;right:100px;text-align:center;font:500 70px/1.18 'IT';color:#fff}
#lad{position:absolute;left:250px;top:760px;width:600px;display:none}
.st{position:relative;height:88px}
.st b{position:absolute;left:0;top:18px;width:34px;height:34px;border-radius:50%;border:3px solid rgba(255,255,255,.35);background:transparent}
.st span{position:absolute;left:70px;top:12px;font:500 46px/1 'IT';color:rgba(255,255,255,.55);white-space:nowrap;text-shadow:0 2px 14px rgba(0,0,0,.45)}
.st em{font:400 24px/1 'Mi';letter-spacing:.12em;color:#E3B65C;margin-left:18px;font-style:normal;opacity:0}
.st:not(:last-child):after{content:'';position:absolute;left:16px;top:56px;width:3px;height:44px;background:rgba(255,255,255,.18)}
.st.done b{background:#fff;border-color:#fff}
.st.done span{color:rgba(255,255,255,.9)}
.st.cur b{background:#E3B65C;border-color:#E3B65C;box-shadow:0 0 30px rgba(227,182,92,.8)}
.st.cur span{color:#fff}
#end{color:#fff;background:#0b1020}
`;

// deterministic star field (no Math.random so every frame/rebuild matches)
const stars = Array.from({ length: 70 }, (_, i) => {
  const x = (i * 137.5) % 1080, y = (i * 263.1) % 1250, o = 0.25 + ((i * 7) % 10) / 16;
  return `<i style="left:${x.toFixed(0)}px;top:${y.toFixed(0)}px;opacity:${o.toFixed(2)}"></i>`;
}).join('');
const steps = DATA.phases.map((p, i) => `<div class="st" id="p${i}"><b></b><span>${p}<em>${i < 2 ? '×100' : ''}</em></span></div>`).join('');

export const body = `<div id="sky"></div><div id="stars">${stars}</div><div id="sun"></div>
<div id="txt"><div class="kick"></div><div class="l"></div></div>
<div id="lad">${steps}</div>
<div id="hook" class="layer"><div class="hw"><span class="cap">you’re an Explorer if you’ve moved to three cities in your head this month and unpacked in none.</span></div></div>
${END_HTML('Move toward what calls.<br>Then stay.')}`;

export function apply(st, D) {
  show(st.id === 'hook' || st.id === 'end' ? st.id : '__none');
  const txt = document.getElementById('txt'), lad = document.getElementById('lad');
  const kick = txt.querySelector('.kick'), l = txt.querySelector('.l');
  // dawn progress: 0 through the cards, rises across the 7 phases, full by the closing card
  const phaseIdx = st.id === 'ph' ? st.s - 4 : -1;
  let dawn = 0;
  if (st.id === 'ph') dawn = (phaseIdx + st.p) / 7;
  if (st.id === 'fin' || st.id === 'end') dawn = 1;
  const sun = document.getElementById('sun');
  sun.style.opacity = String(0.15 + 0.85 * dawn);
  sun.style.transform = `translateY(${-200 * dawn}px)`;
  document.getElementById('stars').style.opacity = String(1 - 0.8 * dawn);
  txt.style.display = st.id === 'card' || st.id === 'ph' || st.id === 'fin' ? 'block' : 'none';
  lad.style.display = st.id === 'ph' || st.id === 'fin' ? 'block' : 'none';
  l.style.fontSize = '';
  if (st.id === 'card') {
    const [k, line] = D.cards[st.s - 1];
    kick.textContent = k; l.textContent = line;
    l.style.transform = `translateY(${(1 - E(st.k / 6)) * 20}px)`;
  } else if (st.id === 'ph') {
    kick.textContent = 'SEVEN PHASES';
    l.textContent = 'You’ve done the first two a hundred times.';
    l.style.fontSize = '58px';
    l.style.transform = 'none';
  } else if (st.id === 'fin') {
    kick.textContent = 'PHASE THREE';
    l.textContent = 'This time, stay for the part where it gets hard.';
    l.style.fontSize = '58px';
    l.style.transform = `translateY(${(1 - E(st.k / 6)) * 20}px)`;
  }
  if (st.id === 'ph' || st.id === 'fin') {
    const cur = st.id === 'fin' ? 2 : phaseIdx;
    D.phases.forEach((_, i) => {
      const el = document.getElementById('p' + i);
      el.className = 'st' + (st.id === 'fin' ? (i === 2 ? ' cur' : i < 2 ? ' done' : '') : (i < cur ? ' done' : i === cur ? ' cur' : ''));
      el.querySelector('em').style.opacity = (st.id === 'fin' || cur >= 2) ? '1' : '0';
    });
    if (st.id === 'ph') document.getElementById('p' + cur).style.transform = `scale(${1 + 0.06 * (1 - E(st.k / 8))})`;
    else D.phases.forEach((_, i) => { document.getElementById('p' + i).style.transform = 'none'; });
  }
  if (st.id === 'end') document.querySelector('#end .endmk').style.transform = `scale(${0.92 + 0.08 * E(st.k / 10)})`;
}
